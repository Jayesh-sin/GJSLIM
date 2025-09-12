# modelVis.py — fixed single node/element selection issue
import sys, re, traceback
from pathlib import Path
from typing import Dict, List, Tuple, Optional
import numpy as np
import h5py

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QSplitter,
    QPushButton, QFileDialog, QGroupBox, QFormLayout, QComboBox, QCheckBox,
    QLabel, QTextEdit, QTreeWidget, QTreeWidgetItem, QMenu, QMessageBox,
    QInputDialog, QFrame, QSizePolicy, QBoxLayout
)

from PySide6.QtCore import Qt, QPoint, QTimer
from PySide6.QtGui import QAction
import pyvista as pv
from pyvistaqt import QtInteractor
from pyvista import _vtk

# =======================
# Core data containers
# =======================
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
    def __init__(self):
        self.result_sets: Dict[str, Dict] = {}

    def names(self):
        return list(self.result_sets.keys())

    def components(self, name):
        return self.result_sets.get(name, {}).get('components', [])

    def add(self, name, ids, values, components):  # ids: 1D int; values: 1D or 2D
        self.result_sets[name] = {
            'ids': np.asarray(ids, dtype=int),
            'values': np.asarray(values, dtype=float),
            'components': list(components)
        }

    def data(self, name, comp_index=0):
        rs = self.result_sets.get(name)
        if not rs:
            return None, None
        ids, vals = rs['ids'], rs['values']
        if vals.ndim == 1:
            return ids, vals
        if 0 <= comp_index < vals.shape[1]:
            return ids, vals[:, comp_index]
        return ids, vals[:, 0]

# =======================
# Parsers (DAT & HDF5)
# =======================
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
                    nid = int(m.group(1))
                    x, y, z = map(float, m.groups()[1:])
                    md.add_node(nid, x, y, z)
        # $ELEMENT TYPE = ...
        for m in re.finditer(r'\$ELEMENT\s+TYPE\s*=\s*([A-Za-z0-9_]+).*?\n(.*?)(?=\$|\Z)', txt, re.DOTALL | re.IGNORECASE):
            etype = m.group(1).strip()
            section = m.group(2)
            current_id = None
            current_nodes: List[int] = []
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
            if isinstance(item, h5py.Group):
                gtype = item.attrs.get('type', b'')
                if isinstance(gtype, bytes):
                    gtype = gtype.decode(errors='ignore')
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
        row = g['.RowDes'][:] if '.RowDes' in g else g['RowDes'][:]
        if row.ndim > 1:
            row = row[:, 0]
        ids = row.astype(int)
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
                    for j in range(arr.shape[1]):
                        cols.append(arr[:, j])
            else:
                cols.append(arr.reshape(arr.shape[0], -1)[:, 0])
        n = min([len(ids)] + [len(c) for c in cols])
        ids = ids[:n]
        cols = [c[:n] for c in cols]
        if len(cols) == 1:
            values = cols[0]
            comps = ['Magnitude']
        else:
            values = np.column_stack(cols)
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
                if isinstance(t0, bytes):
                    t0 = t0.decode(errors='ignore')
                clean = f"{clean} ({t0})"
        except Exception:
            pass
        rd.add(clean, ids, values, comps)

# =======================
# Visualization core
# =======================
class MeshViewer:
    """Wraps a pyvista plotter and knows how to draw meshes and map results."""
    def __init__(self, plotter: pv.Plotter):
        self.plotter = plotter
        self.mesh: Optional[MeshData] = None
        self.results: Optional[ResultData] = None
        self.render_mode = "solid"
        self.show_edges = True
        self.current_result_name: Optional[str] = None
        self.current_comp_index: int = 0
        self.bounds = None
        self.clipping_axis = None
        self.clipping_fraction = 0.5
        self.clipping_position = None  # Store clipping plane position
        self.clipping_normal = None   # Store clipping plane normal
        # For node/element highlighting
        self.picking_enabled = True  # Control picking state
        self.selection_mode = "No Selection"
        self.selected_nodes = set()
        self.selected_elements = set()
        self.element_highlight_actors: Dict[int, pv.Actor] = {}
        self.grids: List[pv.UnstructuredGrid] = []
        self.camera_state = None
        # Pickers for points and cells
        self.point_picker = _vtk.vtkPointPicker()
        self.cell_picker = _vtk.vtkCellPicker()
        self.plotter.picker = self.point_picker  # Default to point picker
        # Connect hover and click events
        try:
            self.plotter.iren.add_observer("MouseMoveEvent", self._on_mouse_move)
            self.plotter.iren.add_observer("LeftButtonPressEvent", self._on_mouse_click)
        except Exception:
            pass
    def set_selection_mode(self, mode: str):
        self.selection_mode = mode or "No Selection"
        # Set appropriate picker based on mode
        if "Node" in self.selection_mode:
            self.plotter.picker = self.point_picker
        elif "Element" in self.selection_mode:
            self.plotter.picker = self.cell_picker
        # Clear all selections and their visualizations
        self._clear_highlight(clear_selections=True)
        self.selected_nodes.clear()
        self.selected_elements.clear()
        self.element_highlight_actors.clear()
        self.picking_enabled = (self.selection_mode != "No Selection")
        try:
            self.plotter.render()
        except Exception:
            pass

    def set_mesh(self, mesh: MeshData):
        self.mesh = mesh
        self.bounds = self._compute_bounds()
        self._clear_highlight(clear_selections=True)
        self.camera_state = None
        self.grids = []

    def _compute_bounds(self):
        if not self.mesh or not self.mesh.nodes:
            return [0, 0, 0, 0, 0, 0]
        pts = np.array([p for p in self.mesh.nodes.values()])
        mins = pts.min(axis=0)
        maxs = pts.max(axis=0)
        return [mins[0], maxs[0], mins[1], maxs[1], mins[2], maxs[2]]

    def set_clipping(self, axis):
        self.clipping_axis = axis.lower() if axis else None
        self.clipping_fraction = 0.5
        self.clipping_position = None
        self.clipping_normal = None
        self.redraw_current()

    def update_clipping_position(self, frac):
        self.clipping_fraction = max(0.0, min(1.0, frac))
        self.redraw_current()

    def _apply_clipping(self, ug):
        if not self.clipping_axis or self.bounds is None:
            return ug
        i = {'x': 0, 'y': 1, 'z': 2}[self.clipping_axis]
        minv, maxv = self.bounds[2 * i], self.bounds[2 * i + 1]
        position = minv + (maxv - minv) * self.clipping_fraction
        normal = [0, 0, 0]
        normal[i] = 1.0
        center = [(self.bounds[2 * j] + self.bounds[2 * j + 1]) / 2 for j in range(3)]
        origin = center.copy()
        origin[i] = position
        self.clipping_position = origin
        self.clipping_normal = normal
        clipped = ug.clip(normal=normal, origin=origin, invert=True)
        if 'node_id_order' in ug.field_data:
            orig_points = ug.points
            orig_node_ids = ug.field_data['node_id_order']
            clipped_points = clipped.points
            new_node_ids = []
            for pt in clipped_points:
                distances = np.linalg.norm(orig_points - pt, axis=1)
                closest_idx = np.argmin(distances)
                new_node_ids.append(orig_node_ids[closest_idx])
            clipped.field_data['node_id_order'] = np.array(new_node_ids, dtype=np.int64)
        if 'element_id_order' in ug.field_data:
            clipped.field_data['element_id_order'] = ug.field_data['element_id_order']
        return clipped

    def _style_kwargs(self):
        style = 'wireframe' if str(self.render_mode).lower().startswith('wire') else 'surface'
        if style == 'surface':
            return dict(style='surface',
                        show_edges=bool(self.show_edges),
                        edge_color='black' if self.show_edges else None)
        else:
            return dict(style='wireframe')

    def redraw_current(self):
        try:
            if self.plotter.camera_position is not None:
                self.camera_state = self.plotter.camera_position
        except Exception:
            pass
        if self.current_result_name is None:
            self.draw_mesh_only()
        else:
            self.draw_with_result(self.current_result_name, self.current_comp_index)

    def apply_cross_sections(self):
        self.redraw_current()

    def set_render_mode(self, mode: str):
        self.render_mode = 'wireframe' if str(mode).lower().startswith('wire') else 'solid'
        self.redraw_current()

    def set_show_edges(self, show: bool):
        self.show_edges = bool(show)
        self.redraw_current()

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
            'HEXE20': pv.CellType.QUADRATIC_HEXAHEDRON, 'HEX20': pv.CellType.QUADRATIC_HEXAHEDRON,
            'HEXA20': pv.CellType.QUADRATIC_HEXAHEDRON, 'C3D20': pv.CellType.QUADRATIC_HEXAHEDRON,
        }
        if e in d:
            return d[e]
        return {
            20: pv.CellType.QUADRATIC_HEXAHEDRON,
            8: pv.CellType.HEXAHEDRON,
            6: pv.CellType.WEDGE,
            5: pv.CellType.PYRAMID,
            4: pv.CellType.TETRA,
            3: pv.CellType.TRIANGLE,
            2: pv.CellType.LINE,
        }.get(n, None)

    def set_results(self, rd: ResultData):
        self.results = rd
        self.redraw_current()

    @staticmethod
    def _hex20_reorder_to_vtk(ids: List[int]) -> List[int]:
        if len(ids) != 20:
            return ids
        return ids

    @staticmethod
    def _hex20_fill_missing_mids(ids: List[int], nodes: Dict[int, Tuple[float,float,float]]) -> Dict[int, Tuple[float,float,float]]:
        if len(ids) != 20:
            return nodes
        loc = dict(nodes)
        c = [ids[i] for i in range(8)]
        mids = ids[8:20]
        edge_pairs = [(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4),(0,4),(1,5),(2,6),(3,7)]
        for mid_id, (a,b) in zip(mids, edge_pairs):
            if mid_id not in loc and c[a] in loc and c[b] in loc:
                ax, ay, az = loc[c[a]]
                bx, by, bz = loc[c[b]]
                loc[mid_id] = ((ax+bx)/2.0, (ay+by)/2.0, (az+bz)/2.0)
        return loc

    def _build_grid_for_type(self, etype: str, elems: Dict[int, List[int]], nodes: Dict[int, Tuple[float,float,float]]):
        if not elems:
            return None
        et = (etype or '').upper()
        is_hex20 = et in ('HEXE20','HEX20','HEXA20','C3D20')
        reorder = self._hex20_reorder_to_vtk
        used_set = set()
        fixed_elems: Dict[int, List[int]] = {}
        for eid, nlist in elems.items():
            ids = list(nlist)
            if is_hex20 and len(ids) == 20:
                ids = reorder(ids)
            fixed_elems[eid] = ids
            used_set.update(ids)
        local_nodes = nodes
        if is_hex20:
            if any((nid not in nodes) for nid in used_set):
                local_nodes = dict(nodes)
                for ids in fixed_elems.values():
                    if len(ids) == 20:
                        tmp_nodes = self._hex20_fill_missing_mids(ids, local_nodes)
                        local_nodes.update(tmp_nodes)
        used = sorted(used_set)
        nid_to_pi = {nid: i for i, nid in enumerate(used)}
        points = np.array([local_nodes.get(nid, (0.0,0.0,0.0)) for nid in used], dtype=float)
        first = next(iter(fixed_elems.values()))
        vtk_t = self._vtk_type(etype, len(first))
        if vtk_t is None:
            return None
        eids = sorted(fixed_elems.keys())
        cells = []
        cell_types = []
        for eid in eids:
            ids = fixed_elems[eid]
            if is_hex20 and len(ids) == 20:
                missing = any((nid not in local_nodes) for nid in ids[8:])
                if missing:
                    ids = ids[:8]
                    vtk_t_use = pv.CellType.HEXAHEDRON
                else:
                    vtk_t_use = vtk_t
            else:
                vtk_t_use = vtk_t
            local = [nid_to_pi.get(n, -1) for n in ids]
            if any(i < 0 for i in local):
                continue
            cells.append(len(local))
            cells.extend(local)
            cell_types.append(vtk_t_use)
        grid = pv.UnstructuredGrid(np.array(cells, dtype=np.int64),
                                   np.array(cell_types, dtype=np.uint8),
                                   points)
        grid.field_data['node_id_order'] = np.array(used, dtype=np.int64)
        grid.field_data['element_id_order'] = np.array(eids, dtype=np.int64)
        return grid

    def draw_mesh_only(self):
        if not self.mesh:
            return
        self.current_result_name = None
        self.plotter.clear()
        self._clear_highlight(clear_selections=True)
        self.grids = []
        for et, es in self.mesh.elements.items():
            ug = self._build_grid_for_type(et, es, self.mesh.nodes)
            if ug is None:
                continue
            clipped = self._apply_clipping(ug)
            self.plotter.add_mesh(
                clipped,
                color='lightblue',
                opacity=1.0,
                pickable=True,
                **self._style_kwargs(),
            )
            self.grids.append(clipped)
        self.plotter.add_axes()
        if self.camera_state is None:
            try:
                self.plotter.reset_camera()
            except Exception:
                pass
        else:
            try:
                self.plotter.camera_position = self.camera_state
            except Exception:
                pass
        try:
            self.plotter.render()
        except Exception:
            pass

    def map_and_add(self, ug: pv.UnstructuredGrid, ids: np.ndarray, vals: np.ndarray, label: str):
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
            for i, nid in enumerate(order):
                if nid in rm:
                    scal[i] = rm[nid]
            ug.point_data['results'] = scal
        else:
            order = elem_order.ravel().astype(int)
            scal = np.zeros(order.size, float)
            rm = dict(zip(ids.tolist(), vals.tolist()))
            for i, eid in enumerate(order):
                if eid in rm:
                    scal[i] = rm[eid]
            ug.cell_data['results'] = scal
        clipped = self._apply_clipping(ug)
        self.plotter.add_mesh(
            clipped,
            scalars='results',
            preference=target,
            show_scalar_bar=True,
            opacity=1.0,
            label=label,
            pickable=True,
            **self._style_kwargs(),
        )
        self.grids.append(clipped)

    def draw_with_result(self, name: str, comp_index: int = 0):
        if not (self.mesh and self.results):
            return
        ids, vals = self.results.data(name, comp_index)
        if ids is None:
            return
        self.current_result_name = name
        self.current_comp_index = comp_index
        self.plotter.clear()
        self._clear_highlight(clear_selections=True)
        self.grids = []
        for et, es in self.mesh.elements.items():
            ug = self._build_grid_for_type(et, es, self.mesh.nodes)
            if ug is None:
                continue
            self.map_and_add(ug, ids, vals, f"{et} - {name}")
        self.plotter.add_axes()
        if self.camera_state is None:
            try:
                self.plotter.reset_camera()
            except Exception:
                pass
        else:
            try:
                self.plotter.camera_position = self.camera_state
            except Exception:
                pass
        try:
            self.plotter.render()
        except Exception:
            pass

    def toggle_picking(self, enabled: bool):
        self.picking_enabled = enabled
        if not enabled:
            self._clear_highlight(clear_selections=True)
            self.plotter.render()

    def _on_mouse_move(self, obj, event):
        """Handle mouse move events to highlight (but not select) nodes or elements on hover."""
        if not self.mesh or not self.picking_enabled:
            return
        try:
            pos = obj.GetEventPosition()
            self.plotter.picker.Pick(pos[0], pos[1], 0, self.plotter.renderer)
        except Exception:
            return

        # Clear only hover highlights, preserving selections
        self._clear_highlight(render_after=False, clear_selections=False)

        # Highlight based on selection mode
        if "Node" in self.selection_mode:
            try:
                point_id = self.plotter.picker.GetPointId()
            except Exception:
                point_id = -1
            if point_id >= 0:
                self._highlight_node(point_id)
        elif "Element" in self.selection_mode:
            try:
                cell_id = self.plotter.picker.GetCellId()
            except Exception:
                cell_id = -1
            if cell_id >= 0:
                self._highlight_element(cell_id)

        # Redraw selections to ensure they persist
        self._redraw_selections()

        try:
            self.plotter.render()
        except Exception:
            pass

    def _on_mouse_click(self, obj, event):
        """Handle mouse click events to select nodes or elements, or deselect if clicking outside."""
        if not self.mesh or not self.picking_enabled:
            self._clear_highlight(clear_selections=True)
            self.plotter.render()
            return
        try:
            pos = obj.GetEventPosition()
            self.plotter.picker.Pick(pos[0], pos[1], 0, self.plotter.renderer)
        except Exception:
            self._clear_highlight(clear_selections=True)
            self.plotter.render()
            return

        if "Node" in self.selection_mode:
            try:
                point_id = self.plotter.picker.GetPointId()
            except Exception:
                point_id = -1
            if point_id >= 0:
                self._select_node(point_id)
            else:
                self._clear_highlight(clear_selections=True)
        elif "Element" in self.selection_mode:
            try:
                cell_id = self.plotter.picker.GetCellId()
            except Exception:
                cell_id = -1
            if cell_id >= 0:
                self._select_element(cell_id)
            else:
                self._clear_highlight(clear_selections=True)
        try:
            self.plotter.render()
        except Exception:
            pass

    def _is_point_on_clipping_plane(self, point: Tuple[float, float, float]) -> bool:
        if not self.clipping_axis or self.clipping_position is None or self.clipping_normal is None:
            return True
        point = np.array(point)
        origin = np.array(self.clipping_position)
        normal = np.array(self.clipping_normal)
        distance = abs(np.dot(point - origin, normal))
        tolerance = 1e-4 * (self.bounds[1] - self.bounds[0]) if self.bounds and self.bounds[1] > self.bounds[0] else 1e-4
        return distance < tolerance

    def _highlight_node(self, point_id: int):
        """Highlight the node at the given point ID without selecting it."""
        if point_id < 0 or not self.mesh:
            return
        picked_dataset = self.plotter.picker.GetDataSet()
        if picked_dataset is None:
            return
        node_order = picked_dataset.field_data.get('node_id_order')
        if node_order is None or point_id >= len(node_order):
            return
        node_id = int(node_order[point_id])
        if node_id < 0 or node_id not in self.mesh.nodes:
            return
        if self.clipping_axis and not self._is_point_on_clipping_plane(self.mesh.nodes[node_id]):
            return
        radius = 0.02 * (self.bounds[1] - self.bounds[0]) if self.bounds and self.bounds[1] > self.bounds[0] else 0.1
        try:
            sphere = pv.Sphere(radius=radius, center=self.mesh.nodes[node_id])
            self.plotter.add_mesh(
                sphere,
                color='yellow',
                style='surface',
                pickable=False,
                name='highlight_node'
            )
            self.plotter.add_text(f"Hover Node ID: {node_id}", position='upper_left', font_size=12, name='hover_label')
        except Exception:
            pass
        self.camera_state = self.plotter.camera_position

    def _highlight_element(self, cell_id: int):
        """Highlight element by cell id from the picked dataset without selecting it."""
        if cell_id < 0 or not self.mesh:
            return
        picked_dataset = self.plotter.picker.GetDataSet()
        if picked_dataset is None:
            return
        elem_order = picked_dataset.field_data.get('element_id_order')
        if elem_order is None or cell_id >= len(elem_order):
            return
        eid = int(elem_order[cell_id])
        if eid < 0:
            return
        found = False
        for grid in self.grids:
            elem_order = grid.field_data.get('element_id_order')
            if elem_order is not None:
                cell_idx = np.where(elem_order == eid)[0]
                if len(cell_idx) > 0:
                    sel_cell_id = int(cell_idx[0])
                    cell = grid.extract_cells([sel_cell_id])
                    self.plotter.add_mesh(
                        cell,
                        color='yellow',
                        style='wireframe',
                        line_width=3,
                        pickable=False,
                        name='highlight_elem'
                    )
                    found = True
                    break
        if not found:
            return
        try:
            self.plotter.add_text(f"Hover Element ID: {eid}", position='upper_left', font_size=12, name='hover_label')
        except Exception:
            pass
        self.camera_state = self.plotter.camera_position

    def _select_node(self, point_id: int):
        """Select a node based on point ID, respecting selection mode."""
        if point_id < 0 or not self.mesh:
            return
        picked_dataset = self.plotter.picker.GetDataSet()
        if picked_dataset is None:
            return
        node_order = picked_dataset.field_data.get('node_id_order')
        if node_order is None or point_id >= len(node_order):
            return
        node_id = int(node_order[point_id])
        if node_id < 0 or node_id not in self.mesh.nodes:
            return
        if self.clipping_axis and not self._is_point_on_clipping_plane(self.mesh.nodes[node_id]):
            return
        # Clear previous visualizations and selections for Single Node mode
        if "Single Node" in self.selection_mode:
            self._clear_highlight(clear_selections=True)
            self.selected_nodes.clear()
            self.selected_nodes.add(node_id)
        elif "Multiple Nodes" in self.selection_mode:
            self.selected_nodes.add(node_id)
        # Redraw only the current selections
        self._redraw_selections()
        self.camera_state = self.plotter.camera_position

    def _select_element(self, cell_id: int):
        """Select an element based on cell ID, respecting selection mode."""
        if cell_id < 0 or not self.mesh:
            return
        picked_dataset = self.plotter.picker.GetDataSet()
        if picked_dataset is None:
            return
        elem_order = picked_dataset.field_data.get('element_id_order')
        if elem_order is None or cell_id >= len(elem_order):
            return
        eid = int(elem_order[cell_id])
        if eid < 0:
            return
        # Clear previous visualizations and selections for Single Element mode
        if "Single Element" in self.selection_mode:
            self._clear_highlight(clear_selections=True)
            self.selected_elements.clear()
            self.element_highlight_actors.clear()
            self.selected_elements.add(eid)
        elif "Multiple Elements" in self.selection_mode:
            if len(self.selected_elements) >= 50:
                self._clear_highlight(clear_selections=True)
                self.selected_elements.clear()
                self.element_highlight_actors.clear()
            self.selected_elements.add(eid)
        # Redraw only the current selections
        self._redraw_selections()
        self.camera_state = self.plotter.camera_position

    def _redraw_selections(self):
        """Redraw all selected nodes and elements."""
        radius = 0.02 * (self.bounds[1] - self.bounds[0]) if self.bounds and self.bounds[1] > self.bounds[0] else 0.1
        for nid in self.selected_nodes:
            try:
                sphere = pv.Sphere(radius=radius, center=self.mesh.nodes[nid])
                self.plotter.add_mesh(
                    sphere,
                    color='red',
                    style='surface',
                    pickable=False,
                    name=f'selected_node_{nid}'
                )
            except Exception:
                pass
        if self.selected_nodes:
            try:
                self.plotter.add_text(f"Selected Node ID(s): {', '.join(map(str, sorted(self.selected_nodes)))}", position='upper_left', font_size=12, name='node_label')
            except Exception:
                pass
        for sel_eid in self.selected_elements:
            found = False
            for grid in self.grids:
                elem_order = grid.field_data.get('element_id_order')
                if elem_order is not None:
                    cell_idx = np.where(elem_order == sel_eid)[0]
                    if len(cell_idx) > 0:
                        sel_cell_id = int(cell_idx[0])
                        cell = grid.extract_cells([sel_cell_id])
                        actor = self.plotter.add_mesh(
                            cell,
                            color='red',
                            style='wireframe',
                            line_width=3,
                            pickable=False,
                            name=f'selected_elem_{sel_eid}'
                        )
                        self.element_highlight_actors[sel_eid] = actor
                        found = True
                        break
            if not found:
                pass
        if self.selected_elements:
            label_text = f"Selected Element ID(s): {', '.join(map(str, sorted(self.selected_elements)))}"
            try:
                self.plotter.add_text(label_text, position='upper_right', font_size=12, name='elem_label')
            except Exception:
                pass
        self.camera_state = self.plotter.camera_position

    def _clear_highlight(self, render_after: bool = True, clear_selections: bool = False):
        """Remove highlighted and optionally selected node/element overlays."""
        try:
            # Remove hover labels and actors
            for actor_name in ['hover_label', 'highlight_node', 'highlight_elem']:
                self.plotter.remove_actor(actor_name, render=False)
            # Remove selections if requested
            if clear_selections:
                self.plotter.remove_actor('node_label', render=False)
                self.plotter.remove_actor('elem_label', render=False)
                # Explicitly remove all node and element actors
                for nid in list(self.selected_nodes):
                    self.plotter.remove_actor(f"selected_node_{nid}", render=False)
                for eid in list(self.selected_elements):
                    self.plotter.remove_actor(f"selected_elem_{eid}", render=False)
                    if eid in self.element_highlight_actors:
                        self.plotter.remove_actor(self.element_highlight_actors[eid], render=False)
                self.element_highlight_actors.clear()
                self.selected_nodes.clear()
                self.selected_elements.clear()
            if render_after and self.plotter.renderer.GetActors().GetNumberOfItems() > 0:
                self.camera_state = self.plotter.camera_position
                self.plotter.render()
        except Exception as e:
            print(f"Error clearing highlights: {e}")

# =======================
# Repository for models/results
# =======================
class ModelEntry:
    def __init__(self, name: str, path: str, mesh: MeshData):
        self.name = name
        self.path = path
        self.mesh = mesh
        self.results: Dict[str, ResultData] = {}

    def add_results(self, file_name: str, rd: ResultData):
        self.results[file_name] = rd

    def all_result_names(self) -> List[str]:
        names: List[str] = []
        for fname, rd in self.results.items():
            for n in rd.names():
                names.append(f"{fname} :: {n}")
        return names

class ModelRepository:
    def __init__(self):
        self.models: Dict[str, ModelEntry] = {}

    def add_model(self, name: str, path: str, mesh: MeshData) -> ModelEntry:
        base = name
        i = 1
        while name in self.models:
            i += 1
            name = f"{base} ({i})"
        entry = ModelEntry(name, path, mesh)
        self.models[name] = entry
        return entry

    def remove_model(self, name: str):
        if name in self.models:
            del self.models[name]

    def rename_model(self, old: str, new: str) -> str:
        if old not in self.models:
            return old
        base = new.strip() or old
        name = base
        i = 1
        while name in self.models and name != old:
            i += 1
            name = f"{base} ({i})"
        entry = self.models.pop(old)
        entry.name = name
        self.models[name] = entry
        return name

# =======================
# ModelVisualizer (UI integration)
# =======================
class ModelVisualizer:
    ROLE_KIND = Qt.UserRole + 1
    ROLE_KEY = Qt.UserRole + 2
    ROLE_INFO = Qt.UserRole + 3

    def __init__(self, parent=None):
        self.parent = parent
        self.repo = ModelRepository()
        self.tree: QTreeWidget = getattr(parent, 'treeWidget', None)
        self.btn_add_model: QPushButton = getattr(parent, 'addModel', None)
        self.btn_add_results: QPushButton = getattr(parent, 'addResults', None)
        self.btn_show: QPushButton = getattr(parent, 'showResult', None)
        self.btn_delete: QPushButton = getattr(parent, 'deleteItems', None)
        self.split_host: QWidget = getattr(parent, 'splittedViewFrame', None)
        if self.tree is None or self.split_host is None:
            raise RuntimeError("ModelVisualizer: parent must expose treeWidget and splittedViewFrame")
        try:
            self.tree.setColumnCount(2)
            self.tree.setHeaderLabels(["Name", "Type"])
            self.tree.setSelectionMode(QTreeWidget.ExtendedSelection)
        except Exception:
            pass
        self.tree.setContextMenuPolicy(Qt.CustomContextMenu)
        self.tree.customContextMenuRequested.connect(self._on_tree_context)
        self.tree.itemDoubleClicked.connect(self._on_tree_double_clicked)
        if self.btn_add_model:
            self.btn_add_model.clicked.connect(self._on_add_model)
        if self.btn_add_results:
            self.btn_add_results.clicked.connect(self._on_add_results)
        if self.btn_show:
            self.btn_show.clicked.connect(self._on_show_clicked)
        if self.btn_delete:
            self.btn_delete.clicked.connect(self._on_delete_selected_items)
        self.rbtn_wire = getattr(parent, 'wireFrameRBtn', None)
        self.rbtn_solid = getattr(parent, 'solidRadioBtn', None)
        self.chk_edges = getattr(parent, 'showMeshCheckBox', None)
        if self.rbtn_wire:
            self.rbtn_wire.toggled.connect(lambda checked: checked and self._set_render_mode('wireframe'))
        if self.rbtn_solid:
            self.rbtn_solid.toggled.connect(lambda checked: checked and self._set_render_mode('solid'))
        if self.chk_edges:
            self.chk_edges.toggled.connect(self._set_show_edges)
        self.btn_xy_view = getattr(parent, 'xyView', None)
        self.btn_yx_view = getattr(parent, 'yxView', None)
        self.btn_xz_view = getattr(parent, 'xzView', None)
        self.btn_zx_view = getattr(parent, 'zxView', None)
        self.btn_yz_view = getattr(parent, 'yzView', None)
        self.btn_zy_view = getattr(parent, 'zyView', None)
        self.btn_xyz_view = getattr(parent, 'xyzView', None)
        if self.btn_xy_view:
            self.btn_xy_view.clicked.connect(self._on_xy_view)
        if self.btn_yx_view:
            self.btn_yx_view.clicked.connect(self._on_yx_view)
        if self.btn_xz_view:
            self.btn_xz_view.clicked.connect(self._on_xz_view)
        if self.btn_zx_view:
            self.btn_zx_view.clicked.connect(self._on_zx_view)
        if self.btn_yz_view:
            self.btn_yz_view.clicked.connect(self._on_yz_view)
        if self.btn_zy_view:
            self.btn_zy_view.clicked.connect(self._on_zy_view)
        if self.btn_xyz_view:
            self.btn_xyz_view.clicked.connect(self._on_xyz_view)
        self.rbtn_x_cross = getattr(parent, 'xAxisCrossRbtn', None)
        self.rbtn_y_cross = getattr(parent, 'yAxisCrossRbtn', None)
        self.rbtn_z_cross = getattr(parent, 'radioButton_2', None)
        self.rbtn_none_cross = getattr(parent, 'noneAxisCrossRbtn', None)
        self.scroll_bar = getattr(parent, 'horizontalScrollBar', None)
        if self.rbtn_x_cross:
            self.rbtn_x_cross.toggled.connect(lambda checked: checked and self._set_clipping('x'))
        if self.rbtn_y_cross:
            self.rbtn_y_cross.toggled.connect(lambda checked: checked and self._set_clipping('y'))
        if self.rbtn_z_cross:
            self.rbtn_z_cross.toggled.connect(lambda checked: checked and self._set_clipping('z'))
        if self.rbtn_none_cross:
            self.rbtn_none_cross.toggled.connect(lambda checked: checked and self._set_clipping(None))
        if self.scroll_bar:
            self.scroll_bar.valueChanged.connect(self._on_scroll_changed)
        self.btn_toggle_picking = getattr(parent, 'togglePicking', None)
        if self.btn_toggle_picking:
            self.btn_toggle_picking.clicked.connect(self._on_toggle_picking)
        self.selection_combo: QComboBox = getattr(parent, 'selectionComboBox', None)
        if self.selection_combo:
            self.selection_combo.currentIndexChanged.connect(self._on_selection_mode_changed)
        QTimer.singleShot(0, self._init_viewers)

    def _on_toggle_picking(self):
        if not hasattr(self, 'left_view'):
            return
        picking_enabled = not getattr(self.left_view, 'picking_enabled', True)
        if hasattr(self, 'left_view') and self.left_view:
            self.left_view.toggle_picking(picking_enabled)
        if hasattr(self, 'right_view') and self.right_view:
            self.right_view.toggle_picking(picking_enabled)
        status = "enabled" if picking_enabled else "disabled"
        self._status(f"Picking {status}")
        if self.btn_toggle_picking:
            self.btn_toggle_picking.setText(f"{'Disable' if picking_enabled else 'Enable'} Picking")

    def _on_xy_view(self):
        if not hasattr(self, 'left_view') or not self.left_view or not self.left_view.mesh:
            return
        self.left_plotter.view_xy(negative=False)
        self.left_plotter.reset_camera_clipping_range()
        self.left_view.camera_state = self.left_plotter.camera_position
        self.left_plotter.render()
        if getattr(self, 'right_container', None) and self.right_container.isVisible():
            self.right_plotter.view_xy(negative=False)
            self.right_plotter.reset_camera_clipping_range()
            self.right_view.camera_state = self.right_plotter.camera_position
            self.right_plotter.render()

    def _on_yx_view(self):
        if not hasattr(self, 'left_view') or not self.left_view or not self.left_view.mesh:
            return
        self.left_plotter.view_xy(negative=True)
        self.left_plotter.reset_camera_clipping_range()
        self.left_view.camera_state = self.left_plotter.camera_position
        self.left_plotter.render()
        if getattr(self, 'right_container', None) and self.right_container.isVisible():
            self.right_plotter.view_xy(negative=True)
            self.right_plotter.reset_camera_clipping_range()
            self.right_view.camera_state = self.right_plotter.camera_position
            self.right_plotter.render()

    def _on_xz_view(self):
        if not hasattr(self, 'left_view') or not self.left_view or not self.left_view.mesh:
            return
        self.left_plotter.view_xz(negative=False)
        self.left_plotter.reset_camera_clipping_range()
        self.left_view.camera_state = self.left_plotter.camera_position
        self.left_plotter.render()
        if getattr(self, 'right_container', None) and self.right_container.isVisible():
            self.right_plotter.view_xz(negative=False)
            self.right_plotter.reset_camera_clipping_range()
            self.right_view.camera_state = self.right_plotter.camera_position
            self.right_plotter.render()

    def _on_zx_view(self):
        if not hasattr(self, 'left_view') or not self.left_view or not self.left_view.mesh:
            return
        self.left_plotter.view_xz(negative=True)
        self.left_plotter.reset_camera_clipping_range()
        self.left_view.camera_state = self.left_plotter.camera_position
        self.left_plotter.render()
        if getattr(self, 'right_container', None) and self.right_container.isVisible():
            self.right_plotter.view_xz(negative=True)
            self.right_plotter.reset_camera_clipping_range()
            self.right_view.camera_state = self.right_plotter.camera_position
            self.right_plotter.render()

    def _on_yz_view(self):
        if not hasattr(self, 'left_view') or not self.left_view or not self.left_view.mesh:
            return
        self.left_plotter.view_yz(negative=False)
        self.left_plotter.reset_camera_clipping_range()
        self.left_view.camera_state = self.left_plotter.camera_position
        self.left_plotter.render()
        if getattr(self, 'right_container', None) and self.right_container.isVisible():
            self.right_plotter.view_yz(negative=False)
            self.right_plotter.reset_camera_clipping_range()
            self.right_view.camera_state = self.right_plotter.camera_position
            self.right_plotter.render()

    def _on_zy_view(self):
        if not hasattr(self, 'left_view') or not self.left_view or not self.left_view.mesh:
            return
        self.left_plotter.view_yz(negative=True)
        self.left_plotter.reset_camera_clipping_range()
        self.left_view.camera_state = self.left_plotter.camera_position
        self.left_plotter.render()
        if getattr(self, 'right_container', None) and self.right_container.isVisible():
            self.right_plotter.view_yz(negative=True)
            self.right_plotter.reset_camera_clipping_range()
            self.right_view.camera_state = self.right_plotter.camera_position
            self.right_plotter.render()

    def _on_xyz_view(self):
        if not hasattr(self, 'left_view') or not self.left_view or not self.left_view.mesh:
            return
        self.left_plotter.view_isometric()
        self.left_plotter.reset_camera_clipping_range()
        self.left_view.camera_state = self.left_plotter.camera_position
        self.left_plotter.render()
        if getattr(self, 'right_container', None) and self.right_container.isVisible():
            self.right_plotter.view_isometric()
            self.right_plotter.reset_camera_clipping_range()
            self.right_view.camera_state = self.right_plotter.camera_position
            self.right_plotter.render()

    def _set_clipping(self, axis):
        for view in [getattr(self, 'left_view', None), getattr(self, 'right_view', None)]:
            if view:
                view.set_clipping(axis)

    def _on_scroll_changed(self, value):
        frac = value / 100.0
        for view in [getattr(self, 'left_view', None), getattr(self, 'right_view', None)]:
            if view and view.clipping_axis:
                view.update_clipping_position(frac)

    def _prepare_host_container(self, host: QWidget):
        lay = host.layout()
        if lay is None:
            lay = QVBoxLayout(host)
            lay.setContentsMargins(0, 0, 0, 0)
            lay.setSpacing(0)
        else:
            for i in reversed(range(lay.count())):
                item = lay.itemAt(i)
                w = item.widget()
                if w is not None:
                    lay.removeWidget(w)
                    w.setParent(None)
        host.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        if host.height() < 150:
            host.setMinimumHeight(300)
        host.updateGeometry()
        return lay

    def _init_viewers(self):
        try:
            self.split_host.setAttribute(Qt.WA_NativeWindow, True)
            _ = self.split_host.winId()
        except Exception:
            pass
        if isinstance(self.split_host, QSplitter):
            self.splitter = self.split_host
        else:
            layout = self._prepare_host_container(self.split_host)
            for i in reversed(range(layout.count())):
                w = layout.itemAt(i).widget()
                if isinstance(w, QSplitter):
                    layout.removeWidget(w)
                    w.setParent(None)
            self.splitter = QSplitter(Qt.Horizontal, self.split_host)
            layout.addWidget(self.splitter)
        self.left_container = QWidget()
        left_v = QVBoxLayout(self.left_container)
        left_v.setContentsMargins(0, 0, 0, 0)
        self.left_container.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.left_plotter = QtInteractor(self.left_container)
        left_widget = getattr(self.left_plotter, 'interactor', self.left_plotter)
        left_v.addWidget(left_widget)
        self.left_plotter.set_background('white')
        self.left_plotter.show()
        self.splitter.addWidget(self.left_container)
        self.left_view = MeshViewer(self.left_plotter)
        self.right_container = QWidget()
        right_v = QVBoxLayout(self.right_container)
        right_v.setContentsMargins(0, 0, 0, 0)
        self.right_container.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.right_plotter = QtInteractor(self.right_container)
        right_widget = getattr(self.right_plotter, 'interactor', self.right_plotter)
        right_v.addWidget(right_widget)
        self.right_plotter.set_background('white')
        self.right_plotter.show()
        self.splitter.addWidget(self.right_container)
        self.right_container.setVisible(False)
        self.right_view = MeshViewer(self.right_plotter)
        self.splitter.setSizes([1, 0])
        try:
            parent_layout = self.split_host.parentWidget().layout()
            if isinstance(parent_layout, QBoxLayout):
                idx = parent_layout.indexOf(self.split_host)
                if idx >= 0:
                    parent_layout.setStretch(idx, 1)
        except Exception:
            pass
        QTimer.singleShot(0, self.left_plotter.render)
        try:
            if getattr(self, 'rbtn_wire', None) and self.rbtn_wire.isChecked():
                self._set_render_mode('wireframe')
            elif getattr(self, 'rbtn_solid', None) and self.rbtn_solid.isChecked():
                self._set_render_mode('solid')
            else:
                self._set_render_mode('solid')
            if getattr(self, 'chk_edges', None) is not None:
                self._set_show_edges(self.chk_edges.isChecked())
        except Exception:
            pass
        try:
            if self.selection_combo and hasattr(self, 'left_view'):
                cur_text = self.selection_combo.currentText()
                self.left_view.set_selection_mode(cur_text)
                if hasattr(self, 'right_view'):
                    self.right_view.set_selection_mode(cur_text)
        except Exception:
            pass

    def _activate_split(self, enabled: bool):
        self.right_container.setVisible(enabled)
        if enabled:
            self.splitter.setSizes([1, 1])
        else:
            self.splitter.setSizes([1, 0])

    def _add_model_item(self, model: ModelEntry) -> QTreeWidgetItem:
        it = QTreeWidgetItem([model.name, 'Model'])
        it.setData(0, self.ROLE_KIND, 'model')
        it.setData(0, self.ROLE_KEY, model.name)
        it.setData(0, self.ROLE_INFO, model.path)
        self.tree.addTopLevelItem(it)
        it.setExpanded(True)
        return it

    def _add_result_items(self, parent_item: QTreeWidgetItem, model: ModelEntry, file_name: str, rd: ResultData):
        group = QTreeWidgetItem([Path(file_name).name, 'ResultFile'])
        group.setData(0, self.ROLE_KIND, 'result-file')
        group.setData(0, self.ROLE_KEY, f"{model.name}|{file_name}")
        parent_item.addChild(group)
        for set_name in rd.names():
            child = QTreeWidgetItem([set_name, 'Result'])
            child.setData(0, self.ROLE_KIND, 'result')
            child.setData(0, self.ROLE_KEY, f"{model.name}|{file_name}|{set_name}")
            group.addChild(child)

    def _find_model_item(self, model_name: str) -> Optional[QTreeWidgetItem]:
        for i in range(self.tree.topLevelItemCount()):
            it = self.tree.topLevelItem(i)
            if it.data(0, self.ROLE_KIND) == 'model' and it.data(0, self.ROLE_KEY) == model_name:
                return it
        return None

    def _current_selection(self) -> Optional[QTreeWidgetItem]:
        sel = self.tree.selectedItems()
        return sel[0] if sel else None

    def _on_add_model(self):
        path, _ = QFileDialog.getOpenFileName(self.parent, "Open .dat model", "", "DAT files (*.dat);;All files (*)")
        if not path:
            return
        try:
            mesh = DatFileParser.parse(path)
            display = Path(path).stem
            entry = self.repo.add_model(display, path, mesh)
            item = self._add_model_item(entry)
            if hasattr(self, 'left_view'):
                self.left_view.set_mesh(mesh)
                self.left_view.draw_mesh_only()
                QTimer.singleShot(0, self.left_plotter.render)
            self._status(f"Loaded model: {display}")
            self.tree.setCurrentItem(item)
        except Exception as e:
            traceback.print_exc()
            QMessageBox.critical(self.parent, "DAT error", str(e))

    def _choose_target_model(self) -> Optional[ModelEntry]:
        it = self._current_selection()
        if it and it.data(0, self.ROLE_KIND) in ('model', 'result-file', 'result'):
            while it and it.data(0, self.ROLE_KIND) != 'model':
                it = it.parent()
            if it:
                name = it.data(0, self.ROLE_KEY)
                return self.repo.models.get(name)
        if len(self.repo.models) == 1:
            return next(iter(self.repo.models.values()))
        if not self.repo.models:
            QMessageBox.information(self.parent, "No model", "Please add a model first.")
            return None
        names = list(self.repo.models.keys())
        name, ok = QInputDialog.getItem(self.parent, "Select model", "Attach results to:", names, 0, False)
        if ok and name:
            return self.repo.models.get(name)
        return None

    def _on_add_results(self):
        model = self._choose_target_model()
        if not model:
            return
        paths, _ = QFileDialog.getOpenFileNames(self.parent, "Open HDF5 results", "", "HDF5 files (*.hdf5 *.h5 *.hdf);;All files (*)")
        if not paths:
            return
        try:
            model_item = self._find_model_item(model.name)
            for p in paths:
                rd = HDF5ResultParser.parse(p)
                model.add_results(p, rd)
                self._add_result_items(model_item, model, p, rd)
            model_item.setExpanded(True)
            self._status(f"Added {len(paths)} result file(s) to {model.name}")
        except Exception as e:
            traceback.print_exc()
            QMessageBox.critical(self.parent, "HDF5 error", str(e))

    def _on_show_clicked(self):
        it = self._current_selection()
        if not it:
            QMessageBox.information(self.parent, "Nothing selected", "Pick a model or a result in the tree.")
            return
        self._show_item(it)

    def _on_tree_double_clicked(self, item: QTreeWidgetItem):
        self._show_item(item)

    def _on_tree_context(self, pos: QPoint):
        it = self._current_selection()
        menu = QMenu(self.tree)
        act_show = QAction("Show", menu)
        act_show.triggered.connect(lambda: self._show_item(it))
        act_split = QAction("Split show (compare)", menu)
        act_split.triggered.connect(lambda: self._split_show(it))
        act_del = QAction("Delete", menu)
        act_del.triggered.connect(lambda: self._delete_item(it))
        act_ren = QAction("Rename", menu)
        act_ren.triggered.connect(lambda: self._rename_item(it))
        act_add_res = QAction("Add result to model...", menu)
        act_add_res.triggered.connect(self._on_add_results)
        act_toggle_pick = QAction("Toggle Picking", menu)
        act_toggle_pick.triggered.connect(self._on_toggle_picking)
        kind = it.data(0, self.ROLE_KIND) if it else None
        if kind in ('model', 'result-file', 'result'):
            menu.addAction(act_show)
            menu.addAction(act_split)
            menu.addSeparator()
        if kind == 'model':
            menu.addAction(act_add_res)
            menu.addSeparator()
            menu.addAction(act_ren)
            menu.addAction(act_del)
        elif kind in ('result', 'result-file'):
            menu.addAction(act_del)
        else:
            menu.addAction(act_add_res)
        menu.addSeparator()
        menu.addAction(act_toggle_pick)
        menu.exec(self.tree.viewport().mapToGlobal(pos))

    def _show_item(self, it: QTreeWidgetItem):
        if not it:
            return
        kind = it.data(0, self.ROLE_KIND)
        if kind == 'model':
            model_name = it.data(0, self.ROLE_KEY)
            entry = self.repo.models.get(model_name)
            if not entry:
                return
            if hasattr(self, 'left_view'):
                self.left_view.set_mesh(entry.mesh)
                self.left_view.set_results(None)
                self.left_view.draw_mesh_only()
            self._activate_split(False)
            self._status(f"Showing mesh: {model_name}")
            return
        if kind == 'result':
            model_name, file_path, set_name = it.data(0, self.ROLE_KEY).split('|', 2)
            entry = self.repo.models.get(model_name)
            if not entry:
                return
            rd = entry.results.get(file_path)
            if not rd:
                return
            if hasattr(self, 'left_view'):
                self.left_view.set_mesh(entry.mesh)
                self.left_view.set_results(rd)
                comp_index = 0
                self.left_view.draw_with_result(set_name, comp_index)
            self._activate_split(False)
            self._status(f"Showing: {model_name} -> {Path(file_path).name} / {set_name}")
            return
        if kind == 'result-file':
            while it and it.data(0, self.ROLE_KIND) != 'model':
                it = it.parent()
            if it:
                self._show_item(it)

    def _split_show(self, it: QTreeWidgetItem):
        if not it:
            return
        anchor = it
        while anchor and anchor.data(0, self.ROLE_KIND) != 'model':
            anchor = anchor.parent()
        if not anchor:
            return
        model_name = anchor.data(0, self.ROLE_KEY)
        entry = self.repo.models.get(model_name)
        if not entry:
            return
        result_items: List[QTreeWidgetItem] = []
        def collect(node: QTreeWidgetItem):
            for i in range(node.childCount()):
                ch = node.child(i)
                if ch.data(0, self.ROLE_KIND) == 'result':
                    result_items.append(ch)
                collect(ch)
        collect(anchor)
        if len(result_items) < 2:
            QMessageBox.information(self.parent, "Need two results", "Add at least two results under this model to compare.")
            return
        names = [ri.text(0) for ri in result_items]
        idx1, ok1 = QInputDialog.getItem(self.parent, "Pick first result", "Result A:", names, 0, False)
        if not ok1:
            return
        names2 = [n for n in names if n != idx1]
        idx2, ok2 = QInputDialog.getItem(self.parent, "Pick second result", "Result B:", names2, 0, False)
        if not ok2:
            return
        itemA = next(ri for ri in result_items if ri.text(0) == idx1)
        itemB = next(ri for ri in result_items if ri.text(0) == idx2)
        mA, fA, sA = itemA.data(0, self.ROLE_KEY).split('|', 2)
        rdA = entry.results.get(fA)
        mB, fB, sB = itemB.data(0, self.ROLE_KEY).split('|', 2)
        rdB = entry.results.get(fB)
        if hasattr(self, 'left_view'):
            self.left_view.set_mesh(entry.mesh)
            self.left_view.set_results(rdA)
            self.left_view.draw_with_result(sA, 0)
        if hasattr(self, 'right_view'):
            self.right_view.set_mesh(entry.mesh)
            self.right_view.set_results(rdB)
            self.right_view.draw_with_result(sB, 0)
        self._activate_split(True)
        self._status(f"Split showing: {sA} | {sB}")

    def _delete_item(self, it: QTreeWidgetItem):
        if not it:
            return
        kind = it.data(0, self.ROLE_KIND)
        if kind == 'model':
            name = it.data(0, self.ROLE_KEY)
            if QMessageBox.question(self.parent, "Delete model", f"Remove model '{name}' and all its results?", QMessageBox.Yes | QMessageBox.No) == QMessageBox.Yes:
                self.repo.remove_model(name)
                idx = self.tree.indexOfTopLevelItem(it)
                self.tree.takeTopLevelItem(idx)
                if hasattr(self, 'left_plotter'):
                    try:
                        self.left_plotter.clear()
                    except Exception:
                        pass
                if hasattr(self, 'right_plotter'):
                    try:
                        self.right_plotter.clear()
                    except Exception:
                        pass
                self._activate_split(False)
        elif kind == 'result-file':
            key = it.data(0, self.ROLE_KEY)
            model_name, file_path = key.split('|', 1)
            entry = self.repo.models.get(model_name)
            if entry and file_path in entry.results:
                del entry.results[file_path]
            parent = it.parent()
            if parent:
                parent.removeChild(it)
        elif kind == 'result':
            key = it.data(0, self.ROLE_KEY)
            model_name, file_path, set_name = key.split('|', 2)
            entry = self.repo.models.get(model_name)
            if entry and file_path in entry.results:
                rd = entry.results[file_path]
                if set_name in rd.result_sets:
                    del rd.result_sets[set_name]
            parent = it.parent()
            if parent:
                parent.removeChild(it)

    def _delete_selected_items(self):
        items = self.tree.selectedItems()
        if not items:
            QMessageBox.information(self.parent, "No selection", "Select one or more items to delete.")
            return
        def depth(it: QTreeWidgetItem):
            d = 0
            p = it.parent()
            while p is not None:
                d += 1
                p = p.parent()
            return d
        items_sorted = sorted(items, key=depth, reverse=True)
        for it in items_sorted:
            if it.treeWidget() is None:
                continue
            self._delete_item(it)
        self._status("Deleted selected item(s)")

    def _on_delete_selected_items(self):
        self._delete_selected_items()

    def _rename_item(self, it: QTreeWidgetItem):
        if not it:
            return
        kind = it.data(0, self.ROLE_KIND)
        if kind == 'model':
            old = it.data(0, self.ROLE_KEY)
            new, ok = QInputDialog.getText(self.parent, "Rename model", "New name:", text=old)
            if ok and new:
                final = self.repo.rename_model(old, new)
                it.setText(0, final)
                it.setData(0, self.ROLE_KEY, final)
        elif kind in ('result-file', 'result'):
            old_text = it.text(0)
            new, ok = QInputDialog.getText(self.parent, "Rename", "New name:", text=old_text)
            if ok and new:
                it.setText(0, new)

    def _status(self, msg: str):
        if hasattr(self.parent, 'statusBar') and callable(getattr(self.parent, 'statusBar')):
            try:
                self.parent.statusBar().showMessage(msg, 5000)
            except Exception:
                pass

    def _set_render_mode(self, mode: str):
        if hasattr(self, 'left_view') and self.left_view:
            self.left_view.set_render_mode(mode)
        if hasattr(self, 'right_view') and self.right_view:
            self.right_view.set_render_mode(mode)

    def _set_show_edges(self, show: bool):
        if hasattr(self, 'left_view') and self.left_view:
            self.left_view.set_show_edges(show)
        if hasattr(self, 'right_view') and self.right_view:
            self.right_view.set_show_edges(show)

    def _on_selection_mode_changed(self, index):
        if not hasattr(self, 'left_view'):
            return
        try:
            mode = self.selection_combo.currentText()
        except Exception:
            return
        for view in [getattr(self, 'left_view', None), getattr(self, 'right_view', None)]:
            if view:
                try:
                    view.set_selection_mode(mode)
                    if mode == "No Selection":
                        view._clear_highlight(clear_selections=True, render_after=True)
                except Exception as e:
                    print(f"Error setting selection mode for view: {e}")
        self._status(f"Selection mode changed to: {mode}")