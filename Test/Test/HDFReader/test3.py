import sys, re, traceback
from pathlib import Path
from typing import Dict, List, Tuple, Optional

import numpy as np
import h5py

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QSplitter,
    QPushButton, QFileDialog, QGroupBox, QFormLayout, QComboBox, QCheckBox,
    QLabel, QTextEdit
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

import pyvista as pv
from pyvistaqt import QtInteractor


# ---------------- Basic containers ----------------

class MeshData:
    def __init__(self):
        self.nodes: Dict[int, Tuple[float, float, float]] = {}
        self.elements: Dict[str, Dict[int, List[int]]] = {}  # type -> {elem_id: [node_ids]}

    def add_node(self, nid: int, x: float, y: float, z: float):
        self.nodes[nid] = (x, y, z)

    def add_element(self, etype: str, eid: int, node_ids: List[int]):
        self.elements.setdefault(etype, {})[eid] = node_ids

    def node_ids(self):
        return set(self.nodes.keys())

    def element_ids(self):
        s = set()
        for _, es in self.elements.items():
            s |= set(es.keys())
        return s

    def stats(self) -> str:
        lines = [f"Nodes: {len(self.nodes)}"]
        for t, es in self.elements.items():
            lines.append(f"{t}: {len(es)} elems")
        return "\n".join(lines)


class ResultData:
    """result_sets[name] = {'ids': np[int], 'values': np[*,C] or (N,), 'components': [str]}"""
    def __init__(self): self.result_sets: Dict[str, Dict] = {}
    def names(self): return list(self.result_sets.keys())
    def components(self, name): return self.result_sets.get(name, {}).get('components', [])
    def add(self, name, ids, values, components):  # ids: 1D int; values: 1D or 2D
        self.result_sets[name] = {
            'ids': np.asarray(ids, dtype=int),
            'values': np.asarray(values, dtype=float),
            'components': list(components)
        }
    def data(self, name, comp_index=0):
        rs = self.result_sets.get(name)
        if not rs: return None, None
        ids, vals = rs['ids'], rs['values']
        if vals.ndim == 1: return ids, vals
        if 0 <= comp_index < vals.shape[1]: return ids, vals[:, comp_index]
        return ids, vals[:, 0]


# ---------------- Parsers ----------------

class DatFileParser:
    @staticmethod
    def parse(path: str) -> MeshData:
        md = MeshData()
        txt = Path(path).read_text(errors="ignore")

        # $COOR block
        coor_m = re.search(r'\$COOR\s*\n(.*?)(?=\$|\Z)', txt, re.DOTALL | re.IGNORECASE)
        if coor_m:
            block = coor_m.group(1)
            pat = re.compile(r'^\s*(\d+)\s+([-+]?\d*\.?\d+(?:[Ee][-+]?\d+)?)\s+([-+]?\d*\.?\d+(?:[Ee][-+]?\d+)?)\s+([-+]?\d*\.?\d+(?:[Ee][-+]?\d+)?)\s*$')
            for line in block.strip().splitlines():
                m = pat.match(line.strip())
                if m:
                    nid = int(m.group(1)); x,y,z = map(float, m.groups()[1:])
                    md.add_node(nid, x, y, z)

        # $ELEMENT TYPE = ...
        for m in re.finditer(r'\$ELEMENT\s+TYPE\s*=\s*([A-Za-z0-9_]+).*?\n(.*?)(?=\$|\Z)', txt, re.DOTALL | re.IGNORECASE):
            etype = m.group(1).strip()
            section = m.group(2)
            current_id = None; current_nodes: List[int] = []
            for line in [ln.strip() for ln in section.strip().splitlines() if ln.strip()]:
                if line.startswith('&'):
                    current_nodes.extend([int(t) for t in line[1:].split() if t.isdigit()])
                    continue
                if current_id is not None and current_nodes:
                    md.add_element(etype, current_id, current_nodes)
                parts = line.split()
                if parts and parts[0].isdigit():
                    current_id = int(parts[0])
                    current_nodes = [int(t) for t in parts[1:] if t.isdigit()]
            if current_id is not None and current_nodes:
                md.add_element(etype, current_id, current_nodes)

        return md


class HDF5ResultParser:
    @staticmethod
    def parse(path: str) -> ResultData:
        rd = ResultData()
        with h5py.File(path, 'r') as f:
            HDF5ResultParser._walk(f, rd, "")
        return rd

    @staticmethod
    def _walk(group, rd: ResultData, path: str):
        for k in group.keys():
            item = group[k]
            cur = f"{path}/{k}" if path else k

            # Skip XYDATA groups by name or attr
            if isinstance(item, h5py.Group):
                gtype = item.attrs.get('type', b'')
                if isinstance(gtype, bytes): gtype = gtype.decode(errors='ignore')
                if gtype == 'XYDATA' or cur.upper().startswith("XYDATA TYPE"):
                    continue

                has_rowdes = '.RowDes' in item or 'RowDes' in item
                cols = [n for n in item.keys() if str(n).lower().startswith('column')]
                if has_rowdes and cols:
                    HDF5ResultParser._extract(item, rd, cur)
                else:
                    HDF5ResultParser._walk(item, rd, cur)

    @staticmethod
    def _extract(g, rd: ResultData, name: str):
        # RowDes
        row = g['.RowDes'][:] if '.RowDes' in g else g['RowDes'][:]
        if row.ndim > 1: row = row[:, 0]
        ids = row.astype(int)

        # collect Column* (each can be N, N×1, or N×k)
        keys = sorted([k for k in g.keys() if str(k).lower().startswith('column')],
                      key=lambda s: int(re.sub(r'\D+', '', s) or '0'))
        cols: List[np.ndarray] = []
        for ck in keys:
            arr = g[ck][:]
            if arr.ndim == 1:
                cols.append(arr)
            elif arr.ndim == 2:
                if arr.shape[1] == 1:
                    cols.append(arr[:, 0])
                else:
                    # split each column as a component
                    for j in range(arr.shape[1]):
                        cols.append(arr[:, j])
            else:
                cols.append(arr.reshape(arr.shape[0], -1)[:, 0])

        # align
        n = min([len(ids)] + [len(c) for c in cols])
        ids = ids[:n]
        cols = [c[:n] for c in cols]
        if len(cols) == 1:
            values = cols[0]
            comps = ['Magnitude']
        else:
            values = np.column_stack(cols)
            # guess simple names for 3/6 components
            if values.shape[1] == 3:
                comps = ['X', 'Y', 'Z']
            elif values.shape[1] == 6:
                comps = ['xx', 'yy', 'zz', 'xy', 'yz', 'xz']
            else:
                comps = [f"C{i+1}" for i in range(values.shape[1])]

        clean = name.strip('/').replace('/', '_')
        text = g.attrs.get('Text')
        try:
            if isinstance(text, np.ndarray) and text.size > 0:
                t0 = text[0]
                if isinstance(t0, bytes): t0 = t0.decode(errors='ignore')
                clean = f"{clean} ({t0})"
        except Exception:
            pass

        rd.add(clean, ids, values, comps)


# -------------- Visualization core ----------------

class MeshViewer:
    def __init__(self, plotter: pv.Plotter):
        self.plotter = plotter
        self.mesh: Optional[MeshData] = None
        self.results: Optional[ResultData] = None

    @staticmethod
    def _vtk_type(etype: str, n: int):
        e = (etype or "").upper()
        d = {
            'HEXE8': pv.CellType.HEXAHEDRON, 'HEX8': pv.CellType.HEXAHEDRON, 'HEXA8': pv.CellType.HEXAHEDRON, 'C3D8': pv.CellType.HEXAHEDRON,
            'TET4': pv.CellType.TETRA, 'C3D4': pv.CellType.TETRA,
            'PENTA6': pv.CellType.WEDGE, 'WEDGE6': pv.CellType.WEDGE, 'C3D6': pv.CellType.WEDGE,
            'PYRAM5': pv.CellType.PYRAMID, 'PYRAMID5': pv.CellType.PYRAMID, 'C3D5': pv.CellType.PYRAMID,
            'QUAD4': pv.CellType.QUAD, 'S4': pv.CellType.QUAD,
            'TRI3': pv.CellType.TRIANGLE, 'S3': pv.CellType.TRIANGLE,
            'LINE2': pv.CellType.LINE, 'BAR2': pv.CellType.LINE, 'B31': pv.CellType.LINE,
        }
        if e in d: return d[e]
        return {8: pv.CellType.HEXAHEDRON, 6: pv.CellType.WEDGE, 5: pv.CellType.PYRAMID,
                4: pv.CellType.TETRA, 3: pv.CellType.TRIANGLE, 2: pv.CellType.LINE}.get(n, None)

    def set_mesh(self, mesh: MeshData): self.mesh = mesh
    def set_results(self, rd: ResultData): self.results = rd

    def _build_grid_for_type(self, etype: str, elems: Dict[int, List[int]], nodes: Dict[int, Tuple[float,float,float]]):
        if not elems: return None
        used = sorted({nid for lst in elems.values() for nid in lst})
        nid_to_pi = {nid: i for i, nid in enumerate(used)}
        points = np.array([nodes.get(nid, (0.0,0.0,0.0)) for nid in used], dtype=float)

        # determine vtk type
        first = next(iter(elems.values()))
        vtk_t = self._vtk_type(etype, len(first))
        if vtk_t is None: return None

        # deterministic element order
        eids = sorted(elems.keys())
        cells = []
        cell_types = []
        for eid in eids:
            ids = elems[eid]
            local = [nid_to_pi[n] for n in ids]
            cells.append(len(local)); cells.extend(local); cell_types.append(vtk_t)

        grid = pv.UnstructuredGrid(np.array(cells, dtype=np.int64),
                                   np.array(cell_types, dtype=np.uint8),
                                   points)
        grid.field_data['node_id_order'] = np.array(used, dtype=np.int64)
        grid.field_data['element_id_order'] = np.array(eids, dtype=np.int64)
        return grid

    def draw_mesh_only(self):
        if not self.mesh: return
        self.plotter.clear()
        for et, es in self.mesh.elements.items():
            ug = self._build_grid_for_type(et, es, self.mesh.nodes)
            if ug is None: continue
            self.plotter.add_mesh(ug, color='lightblue', show_edges=True, edge_color='black', opacity=1.0)
        self.plotter.add_axes(); self.plotter.reset_camera()

    def map_and_add(self, ug: pv.UnstructuredGrid, ids: np.ndarray, vals: np.ndarray, label: str):
        # detect point vs cell
        node_order = ug.field_data.get('node_id_order')
        elem_order = ug.field_data.get('element_id_order')
        node_set = set(node_order.ravel().astype(int)) if node_order is not None else set()
        elem_set = set(elem_order.ravel().astype(int)) if elem_order is not None else set()
        node_hits = sum(1 for k in ids if k in node_set)
        elem_hits = sum(1 for k in ids if k in elem_set)
        target = 'point' if node_hits >= elem_hits else 'cell'

        if target == 'point':
            order = node_order.ravel().astype(int)
            scal = np.zeros(order.size, float)
            rm = dict(zip(ids.tolist(), vals.tolist()))
            m = 0
            for i, nid in enumerate(order):
                if nid in rm: scal[i] = rm[nid]; m += 1
            ug.point_data['results'] = scal
            self.plotter.add_mesh(ug, scalars='results', preference='point', show_scalar_bar=True,
                                  show_edges=True, edge_color='black', opacity=1.0, label=label)
            print(f"Mapped {m}/{order.size} point values -> {label}")
        else:
            order = elem_order.ravel().astype(int)
            scal = np.zeros(order.size, float)
            rm = dict(zip(ids.tolist(), vals.tolist()))
            m = 0
            for i, eid in enumerate(order):
                if eid in rm: scal[i] = rm[eid]; m += 1
            ug.cell_data['results'] = scal
            self.plotter.add_mesh(ug, scalars='results', preference='cell', show_scalar_bar=True,
                                  show_edges=True, edge_color='black', opacity=1.0, label=label)
            print(f"Mapped {m}/{order.size} cell values -> {label}")

    def draw_with_result(self, name: str, comp_index: int = 0):
        if not (self.mesh and self.results): return
        ids, vals = self.results.data(name, comp_index)
        if ids is None: return
        self.plotter.clear()
        for et, es in self.mesh.elements.items():
            ug = self._build_grid_for_type(et, es, self.mesh.nodes)
            if ug is None: continue
            self.map_and_add(ug, ids, vals, f"{et} - {name}")
        self.plotter.add_axes(); self.plotter.reset_camera()


# -------------- UI --------------

class Main(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Simple Mesh + HDF Viewer")
        self.resize(1400, 900)

        self.mesh: Optional[MeshData] = None
        self.results: Optional[ResultData] = None

        central = QWidget(); self.setCentralWidget(central)
        main = QHBoxLayout(central)
        split = QSplitter(Qt.Horizontal); main.addWidget(split)

        # Left controls
        left = QWidget(); split.addWidget(left)
        lv = QVBoxLayout(left)

        # File ops
        fg = QGroupBox("Files"); fl = QVBoxLayout(fg)
        self.btn_dat = QPushButton("Load .dat"); self.btn_dat.clicked.connect(self.load_dat)
        self.btn_hdf = QPushButton("Load .hdf5"); self.btn_hdf.clicked.connect(self.load_hdf)
        fl.addWidget(self.btn_dat); fl.addWidget(self.btn_hdf)
        lv.addWidget(fg)

        # Results
        rg = QGroupBox("Results"); rl = QFormLayout(rg)
        self.cb_show = QCheckBox("Show results"); self.cb_show.stateChanged.connect(self.update_view)
        self.cmb_res = QComboBox(); self.cmb_res.currentTextChanged.connect(self.result_changed)
        self.cmb_comp = QComboBox(); self.cmb_comp.currentIndexChanged.connect(self.update_view)
        rl.addRow(self.cb_show)
        rl.addRow("Result:", self.cmb_res)
        rl.addRow("Component:", self.cmb_comp)
        lv.addWidget(rg)

        # Info
        ig = QGroupBox("Info"); il = QVBoxLayout(ig)
        self.info = QTextEdit(); self.info.setReadOnly(True); self.info.setFont(QFont("Courier", 9))
        il.addWidget(self.info); lv.addWidget(ig)
        lv.addStretch()

        # Right plot
        right = QWidget(); split.addWidget(right)
        rv = QVBoxLayout(right)
        self.plotter = QtInteractor(right)
        rv.addWidget(self.plotter.interactor)

        self.viewer = MeshViewer(self.plotter)
        split.setSizes([420, 980])
        self.statusBar().showMessage("Ready")

    # --- actions ---
    def load_dat(self):
        path, _ = QFileDialog.getOpenFileName(self, "Open .dat", "", "DAT files (*.dat);;All files (*)")
        if not path: return
        try:
            self.statusBar().showMessage("Loading .dat ...")
            self.mesh = DatFileParser.parse(path)
            self.viewer.set_mesh(self.mesh)
            self.viewer.draw_mesh_only()
            self.update_info()
            self.statusBar().showMessage(f"Loaded mesh: {Path(path).name}")
        except Exception as e:
            traceback.print_exc()
            self.statusBar().showMessage(f"DAT error: {e}")

    def load_hdf(self):
        path, _ = QFileDialog.getOpenFileName(self, "Open HDF5", "", "HDF5 files (*.hdf5 *.h5 *.hdf);;All files (*)")
        if not path: return
        try:
            self.statusBar().showMessage("Parsing HDF5 ...")
            rd = HDF5ResultParser.parse(path)
            self.results = rd
            self.viewer.set_results(rd)
            self.cmb_res.clear(); self.cmb_comp.clear()
            names = rd.names(); self.cmb_res.addItems(names)
            if names:
                self.result_changed(names[0])
            self.update_info()
            self.statusBar().showMessage(f"Loaded results: {Path(path).name}")
        except Exception as e:
            traceback.print_exc()
            self.statusBar().showMessage(f"HDF5 error: {e}")

    def result_changed(self, name: str):
        self.cmb_comp.clear()
        if not (self.results and name): return
        self.cmb_comp.addItems(self.results.components(name))
        self.update_view()

    def update_view(self):
        if not self.mesh:
            return
        if self.cb_show.isChecked() and self.results and self.cmb_res.currentText():
            self.viewer.draw_with_result(self.cmb_res.currentText(), self.cmb_comp.currentIndex())
        else:
            self.viewer.draw_mesh_only()

    def update_info(self):
        parts = []
        if self.mesh:
            parts += ["MESH:", self.mesh.stats(), ""]
        if self.results:
            parts += ["RESULT SETS:"]
            for n in self.results.names()[:10]:
                comps = ", ".join(self.results.components(n)[:6])
                parts.append(f"• {n} [{comps or '1 comp.'}]")
            if len(self.results.names()) > 10:
                parts.append("... (more)")
        self.info.setPlainText("\n".join(parts))


def main():
    app = QApplication(sys.argv)
    win = Main()
    win.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
