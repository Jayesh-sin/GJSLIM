import sys, re, traceback
from pathlib import Path
from typing import Dict, List, Tuple, Optional
import numpy as np
import h5py

from typing import Optional, List, Dict, Tuple
from collections.abc import Iterable  # <-- add this

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QSplitter,
    QPushButton, QFileDialog, QGroupBox, QFormLayout, QComboBox, QCheckBox,
    QLabel, QTextEdit, QTreeWidget, QTreeWidgetItem, QMenu, QMessageBox,
    QInputDialog, QFrame, QSizePolicy, QBoxLayout, QTableWidget, QTableWidgetItem, QTableView
)

from PySide6.QtCore import Qt, QPoint, QTimer
from PySide6.QtGui import QAction, QStandardItemModel, QStandardItem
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
        def __init__(self):
            self.result_sets: Dict[str, Dict] = {}

        def add(self, name: str, ids: np.ndarray, values: np.ndarray, components: List[str]):
            """Add a result set with the given name, IDs, values, and component labels."""
            self.result_sets[name] = {
                'ids': ids,
                'values': values,
                'components': components
            }

        def names(self) -> List[str]:
            """Return a list of result set names."""
            return list(self.result_sets.keys())

        def data(self, name: str, comp_index: int = 0) -> Tuple[Optional[np.ndarray], Optional[np.ndarray]]:
            """Retrieve IDs and values for a given result set name and component index."""
            rs = self.result_sets.get(name)
            if not rs:
                return None, None
            ids, vals = rs['ids'], rs['values']
            if vals.ndim == 1:
                return ids, vals
            if 0 <= comp_index < vals.shape[1]:
                return ids, vals[:, comp_index]
            return ids, vals[:, 0]

        def components(self, name: str) -> List[str]:
            """Return the list of component labels for a given result set."""
            rs = self.result_sets.get(name)
            return rs.get('components', []) if rs else []

        def data(self, name, comp_index=0):
            rs = self.result_sets.get(name)
            if not rs: 
                return None, None  # Now properly indented with 4 spaces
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
                    nid = int(m.group(1)); 
                    x,y,z = map(float, m.groups()[1:])
                    md.add_node(nid, x, y, z)
        # $ELEMENT TYPE = ...
        for m in re.finditer(r'\$ELEMENT\s+TYPE\s*=\s*([A-Za-z0-9_]+).*?\n(.*?)(?=\$|\Z)', txt, re.DOTALL | re.IGNORECASE):
            etype = m.group(1).strip()
            section = m.group(2)
            current_id = None; 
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
    def parse(path: str) -> MeshData.ResultData:  # Changed ResultData to MeshData.ResultData
        rd = MeshData.ResultData()  # Changed ResultData() to MeshData.ResultData()
        with h5py.File(path, 'r') as f:
            HDF5ResultParser._walk(f, rd, "")
        return rd

    @staticmethod
    def _walk(group, rd: MeshData.ResultData, path: str):  # Changed ResultData to MeshData.ResultData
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
    def _extract(g, rd: MeshData.ResultData, name: str):  # Changed ResultData to MeshData.ResultData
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
    """Wraps a pyvista plotter and knows how to draw meshes and map results.
       Now emits a callback with the *currently visible* merged dataset after every redraw.

       Additions:
         - show_field_only(name, comp_index=0): renders entire model colored by that field
         - apply_ratio_safety_filter(...): keeps elements where (C1/C2) < SafetyFactor
             * works with node- or element-based result sets
             * can use manual constants for C1 and/or C2
             * optional aggregation for node->element: 'mean' (default), 'max', 'min'
    """

    def __init__(self, plotter: pv.Plotter):
        self.plotter = plotter
        self.mesh: Optional[MeshData] = None
        self.results: Optional[MeshData.ResultData] = None 
        # Rendering state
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
        self.current_colormap: str = 'viridis'
        self.auto_color_range = True # True = auto, False = manual
        self._clim_min: float | None = None # manual/auto-computed min
        self._clim_max: float | None = None # manual/auto-computed max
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
        
        self.threshold_overlay_enabled = False
        self.show_scalar_bar = True  # <-- default ON
        
        # --------- Visibility mask (per element-id) for Safety mode ----------
        # If None => no masking. Otherwise a set of element IDs to keep.
        self._element_keep_ids: Optional[set[int]] = None
        # ---------------------------------------------------------------------

        # Filter state (value thresholds on 'results')
        self.filter_mode = 'between'   # 'between' | 'above' | 'below' | 'off'
        self.filter_low:  float | None = None
        self.filter_high: float | None = None

        # Track currently visible (post-clipping) pieces as (etype, grid)
        self._last_drawn: list[tuple[str, pv.UnstructuredGrid]] = []

        # Callback fired after each redraw: fn(visible_mesh: pv.DataSet|None, visible_info: dict)
        self.on_redraw = None  # will be called like on_redraw(visible_mesh, visible_info)

    def set_threshold_overlay(self, enabled: bool):
        """Enable/disable the 'threshold overlay' mode and redraw."""
        self.threshold_overlay_enabled = bool(enabled)
        # Overlay hides scalar bars by design
        self.show_scalar_bar = False
        try:
            if hasattr(self.plotter, "scalar_bars") and self.plotter.scalar_bars:
                for key in list(self.plotter.scalar_bars.keys()):
                    try:
                        self.plotter.remove_scalar_bar(key)
                    except Exception:
                        pass
            else:
                self.plotter.remove_scalar_bar()
        except Exception:
            pass
        self.redraw_current()
        
    def _selected_grid_from_ug(self, ug: pv.UnstructuredGrid) -> Optional[pv.UnstructuredGrid]:
        """
        Return the grid (per element type) after applying clipping, Safety mask,
        and the current value filter. Scalars are attached on CELLS to avoid
        point-length mismatches after clipping.
        """
        if ug is None:
            return None

        # 1) Clip
        clipped = self._apply_clipping(ug)
        if clipped is None or int(clipped.n_cells) == 0:
            return None

        # 2) Apply Safety element-ID mask
        clipped = self._apply_element_visibility_mask(clipped)
        if clipped is None or int(clipped.n_cells) == 0:
            return None

        # 3) Attach 'results' as a CELL array (robust to clipping)
        out = clipped
        if self.current_result_name and self.results:
            try:
                elem_vals = self._result_to_element_values(
                    self.current_result_name, self.current_comp_index, aggregate="mean"
                )
            except Exception:
                elem_vals = None

            if elem_vals:
                out = clipped.copy(deep=True)
                eids = out.field_data.get('element_id_order')
                if eids is not None:
                    eids = np.asarray(eids).ravel()
                    n = int(out.n_cells)
                    carr = np.zeros(n, float)
                    for i, eid in enumerate(eids[:n]):
                        carr[i] = float(elem_vals.get(int(eid), 0.0))
                    out.cell_data['results'] = carr
                    if 'results' in out.point_data:
                        del out.point_data['results']

        # 4) Apply value filter (Between / Above / Below).
        #    _apply_result_filter() will map cell->point internally if it needs point scalars.
        out = self._apply_result_filter(out)
        if out is None or int(out.n_cells) == 0:
            return None

        # 5) After filtering, rebuild element_id_order using vtkOriginalCellIds
        try:
            base_eids = np.asarray(clipped.field_data['element_id_order']).ravel()
            if 'vtkOriginalCellIds' in out.cell_data:
                oids = np.asarray(out.cell_data['vtkOriginalCellIds']).astype(int).ravel()
                out.field_data['element_id_order'] = base_eids[oids]
            else:
                # conservative fallback: truncate to new cell count
                n = int(out.n_cells)
                if base_eids.size >= n:
                    out.field_data['element_id_order'] = base_eids[:n]
        except Exception:
            pass

        return out


    def set_show_scalar_bar(self, show: bool):
        """Show/hide the scalar bar and redraw."""
        self.show_scalar_bar = bool(show)
        # If turning OFF, remove any existing scalar bars from this plotter
        try:
            # Newer pyvista has a dict; fall back to single remove if not present
            if hasattr(self.plotter, "scalar_bars") and self.plotter.scalar_bars:
                for key in list(self.plotter.scalar_bars.keys()):
                    try:
                        self.plotter.remove_scalar_bar(key)
                    except Exception:
                        pass
            else:
                # Removes the most-recent scalar bar
                self.plotter.remove_scalar_bar()
        except Exception:
            pass
        self.redraw_current()

    # ---------------------------
    # Redraw callback plumbing
    # ---------------------------
    def set_redraw_callback(self, fn):
        """Register a function(visible_mesh, visible_info) called after every redraw."""
        self.on_redraw = fn

    def _notify_redraw(self):
        if callable(self.on_redraw):
            self.on_redraw(self.visible_merged(), self.visible_info())

    # ---------------------------
    # Public visible summaries
    # ---------------------------
    def _record_drawn(self, etype: str, clipped: pv.UnstructuredGrid):
        if clipped is not None:
            self._last_drawn.append((etype, clipped))

    def visible_merged(self) -> Optional[pv.DataSet]:
        """Merge all *currently visible* (clipped) pieces into one dataset."""
        if not self._last_drawn:
            return None
        parts = [g for _, g in self._last_drawn if g is not None]
        if not parts:
            return None
        try:
            return pv.merge(parts)
        except Exception:
            mb = pv.MultiBlock()
            for i, g in enumerate(parts):
                mb[i] = g
            return mb

    def visible_info(self):
        """Return stats for what's currently visible (after clipping)."""
        if not self._last_drawn:
            return {
                'nodes': 0,
                'elements': 0,
                'element_types': {},
                'result_fields': len(self.results.result_sets) if self.results else 0
            }

        total_nodes = 0
        total_cells = 0
        per_type: dict[str, int] = {}

        for etype, grid in self._last_drawn:
            if grid is None:
                continue
            total_nodes += int(grid.n_points)
            n_cells = int(grid.n_cells)
            total_cells += n_cells
            per_type[etype] = per_type.get(etype, 0) + n_cells

        return {
            'nodes': total_nodes,
            'elements': total_cells,
            'element_types': per_type,
            'result_fields': len(self.results.result_sets) if self.results else 0
        }

    def visible_result_stats(self):
        """
        Stats (min/max/mean/count) for the *visible* data only.
        Chooses point vs cell by whichever has more valid 'results'.
        """
        if not self._last_drawn:
            return None

        vals_point = []
        vals_cell = []

        for _, grid in self._last_drawn:
            if grid is None:
                continue
            if 'results' in grid.point_data and grid.point_data['results'] is not None:
                a = np.asarray(grid.point_data['results']).ravel()
                if a.size:
                    vals_point.append(a)
            if 'results' in grid.cell_data and grid.cell_data['results'] is not None:
                b = np.asarray(grid.cell_data['results']).ravel()
                if b.size:
                    vals_cell.append(b)

        def _clean(cat):
            if not cat:
                return np.array([])
            x = np.concatenate(cat)
            x = x[np.isfinite(x)]
            return x

        vp = _clean(vals_point)
        vc = _clean(vals_cell)

        if vp.size == 0 and vc.size == 0:
            return None

        if vp.size >= vc.size:
            used = vp
            target = "Nodes"
        else:
            used = vc
            target = "Elements"

        comp_list = self.results.components(self.current_result_name) if (self.results and self.current_result_name) else []
        comp_name = (comp_list[self.current_comp_index]
                     if 0 <= self.current_comp_index < len(comp_list) else f"C{self.current_comp_index+1}")

        return {
            "result_name": self.current_result_name or "",
            "component": comp_name,
            "target": target,
            "count": int(used.size),
            "min": float(np.min(used)),
            "max": float(np.max(used)),
            "mean": float(np.mean(used)),
            "colormap": self.current_colormap,
        }

    def current_result_stats(self) -> Optional[Dict[str, object]]:
        """Return stats for the currently shown result (full model, not visibility-clipped)."""
        if not (self.mesh and self.results and self.current_result_name is not None):
            return None

        ids, vals = self.results.data(self.current_result_name, self.current_comp_index)
        if ids is None or vals is None:
            return None

        # Decide whether these ids refer to nodes or elements (same logic as map_and_add)
        node_set = self.mesh.node_ids()
        elem_set = self.mesh.element_ids()
        node_hits = sum(1 for k in ids if k in node_set)
        elem_hits = sum(1 for k in ids if k in elem_set)
        target = 'point' if node_hits >= elem_hits else 'cell'

        # Filter to ids that truly exist on the chosen target
        valid_set = node_set if target == 'point' else elem_set
        mask = np.array([i in valid_set for i in ids], dtype=bool)
        if not mask.any():
            return None

        used = vals[mask]
        used = used[np.isfinite(used)]
        if used.size == 0:
            return None

        comp_list = self.results.components(self.current_result_name) or []
        comp_name = (comp_list[self.current_comp_index]
                     if 0 <= self.current_comp_index < len(comp_list) else f"C{self.current_comp_index+1}")

        return {
            "result_name": self.current_result_name,
            "component": comp_name,
            "target": "Nodes" if target == 'point' else "Elements",
            "count": int(used.size),
            "min": float(np.min(used)),
            "max": float(np.max(used)),
            "mean": float(np.mean(used)),
            "colormap": self.current_colormap,
        }

    def get_mesh_info(self) -> Dict[str, any]:
        """Get mesh statistics for display (full model, not visibility-clipped)."""
        if not self.mesh:
            return {}
        info = {
            'nodes': len(self.mesh.nodes),
            'elements': 0,
            'element_types': {},
            'result_fields': 0
        }
        for etype, elems in self.mesh.elements.items():
            count = len(elems)
            info['elements'] += count
            info['element_types'][etype] = count
        if self.results:
            info['result_fields'] = len(self.results.result_sets)
        return info

    # ---------------------------
    # External controls
    # ---------------------------
    def set_selection_mode(self, mode: str):
        self.selection_mode = mode or "No Selection"

        # Save camera state before changes
        camera_state = None
        try:
            if self.plotter.camera_position is not None:
                camera_state = self.plotter.camera_position
        except Exception:
            pass

        # Switch picker
        if "Node" in self.selection_mode:
            self.plotter.picker = self.point_picker
        elif "Element" in self.selection_mode:
            self.plotter.picker = self.cell_picker

        # Clear selections but DO NOT reset camera
        self._clear_highlight(clear_selections=True)
        self.selected_nodes.clear()
        self.selected_elements.clear()
        self.element_highlight_actors.clear()
        self.picking_enabled = (self.selection_mode != "No Selection")

        try:
            self.plotter.render()
            # Restore camera after render
            if camera_state is not None:
                self.plotter.camera_position = camera_state
                self.plotter.reset_camera_clipping_range()
        except Exception:
            pass

        # View state
        self.highlight_actor = None
        self.last_picked_node = None
        self.picking_enabled = True
        self.pending_point_id = None
        self.highlight_timer = QTimer()
        self.highlight_timer.setSingleShot(True)
        self.highlight_timer.timeout.connect(self._delayed_highlight)

    def set_colormap(self, colormap_name: str):
        self.current_colormap = colormap_name
        self.redraw_current()

    def set_mesh(self, mesh: MeshData):
        self.mesh = mesh
        self.bounds = self._compute_bounds()
        self._clear_highlight(clear_selections=True)
        self.camera_state = None  # Reset camera state when new mesh is set
        self.grids = []
        # clear mask whenever mesh changes
        self._element_keep_ids = None

    def set_results(self, rd: Optional[MeshData.ResultData]):
        self.results = rd
        self.redraw_current()

    # ----- Safety/visibility masks (public API expected by ModelVisualizer) -----
    def clear_visibility_mask(self):
        """Remove any Safety/visibility masking."""
        self._element_keep_ids = None
        self.redraw_current()

    def clear_boolean_mask(self):
        """Alias expected by ModelVisualizer."""
        self.clear_visibility_mask()

    def clear_custom_filters(self):
        """Alias: clear element mask AND value filter."""
        self._element_keep_ids = None
        self.filter_mode, self.filter_low, self.filter_high = 'off', None, None
        self.redraw_current()

    def clear_filter(self):
        """Alias: clear both Safety and range filters."""
        self.clear_custom_filters()

    def set_visibility_mask_by_ids(self, keep_ids: Optional[Iterable[int]]):
        """
        Keep only elements whose *global element IDs* are in keep_ids.
        Pass None to clear the mask.
        """
        if keep_ids is None:
            self._element_keep_ids = None
        else:
            self._element_keep_ids = set(int(i) for i in keep_ids)
        self.redraw_current()

    def apply_boolean_mask(self, mask: np.ndarray):
        """
        Accepts a boolean mask aligned to the *currently drawn* cells (concatenation
        of each clipped grid's element_id_order). Converts it to element IDs and
        installs a visibility mask.
        """
        if mask is None or not len(mask):
            self.clear_visibility_mask()
            return
        # Build the current "visible" element id list in the draw order
        vis_eids: list[int] = []
        for _, grid in self._last_drawn:
            if grid is None:
                continue
            # ensure element_id_order matches the clipped cell ordering
            eids = grid.field_data.get('element_id_order')
            if eids is None:
                continue
            n = int(grid.n_cells)
            eflat = np.asarray(eids).ravel()
            if eflat.size >= n:
                vis_eids.extend([int(x) for x in eflat[:n]])
        m = np.asarray(mask).astype(bool).ravel()
        keep = [eid for ok, eid in zip(m, vis_eids) if ok]
        self.set_visibility_mask_by_ids(keep)

    def set_visibility_mask(self, mask):
        """Alias that accepts either a boolean mask (over visible cells) or iterable of element IDs."""
        if mask is None:
            self.clear_visibility_mask()
            return
        if isinstance(mask, np.ndarray) and mask.dtype == bool:
            self.apply_boolean_mask(mask)
            return
        try:
            ids = list(int(x) for x in mask)
        except Exception:
            ids = None
        if ids is not None:
            self.set_visibility_mask_by_ids(ids)

    def filter_by_mask(self, mask):
        """Alias to set_visibility_mask (kept for compatibility)."""
        self.set_visibility_mask(mask)

    def set_custom_mask(self, mask):
        """Alias to set_visibility_mask (kept for compatibility)."""
        self.set_visibility_mask(mask)

    def keep_cells_where(self, indices: Iterable[int]):
        """
        Compatibility helper used by ModelVisualizer's fallback path:
        given cell indices (w.r.t. the concatenated visible cells across grids),
        convert to element IDs and install a mask.
        """
        idxs = list(int(i) for i in indices)
        if not idxs:
            self.clear_visibility_mask()
            return
        keep_eids: list[int] = []
        offset = 0
        for _, grid in self._last_drawn:
            if grid is None:
                continue
            n = int(grid.n_cells)
            eids = grid.field_data.get('element_id_order')
            if eids is None:
                offset += n
                continue
            eflat = np.asarray(eids).ravel()
            # collect indices that fall in this block
            in_block = [i - offset for i in idxs if offset <= i < offset + n]
            keep_eids.extend(int(eflat[k]) for k in in_block if 0 <= k < n)
            offset += n
        self.set_visibility_mask_by_ids(keep_eids)

    def show_elements_where(self, indices: Iterable[int]):
        """Alias to keep_cells_where (compatibility name)."""
        self.keep_cells_where(indices)
    # ---------------------------------------------------------------------------

    # ---------------------------
    # NEW: Safety ratio filter + "show only field"
    # ---------------------------
    def show_field_only(self, name: str, comp_index: int = 0):
        """
        Render the entire model colored by a single field (e.g., 'Fatigue', 'Temperature', 'Stress').
        Respects clipping and any previously installed visibility mask.
        """
        self.draw_with_result(name, comp_index)

    # --- in class MeshViewer -----------------------------------------------------
    def apply_ratio_safety_filter(
        self,
        c1_name: Optional[str],
        c2_name: Optional[str],
        safety_factor: float,
        c1_comp: int = 0,
        c2_comp: int = 0,
        *,
        c1_constant: float | None = None,
        c2_constant: float | None = None,
        aggregate: str = "mean",
        color_by: Optional[str] = None,
        color_comp: int = 0,
    ):
        """
        Keep elements where 0 < (C1 / C2) < SafetyFactor.
        Works for node- or element-based fields; constants supported.
        Optionally recolor by `color_by` (e.g., C2) after masking.
        """
        if not self.mesh:
            return
        if c1_constant is None and (not self.results or not c1_name):
            return
        if c2_constant is None and (not self.results or not c2_name):
            return

        # Build per-element values
        if c1_constant is not None:
            c1_elem = {eid: float(c1_constant) for eid in self.mesh.element_ids()}
        else:
            c1_elem = self._result_to_element_values(c1_name, c1_comp, aggregate=aggregate)
            if not c1_elem:
                self.set_visibility_mask_by_ids(None)
                return

        if c2_constant is not None:
            c2_elem = {eid: float(c2_constant) for eid in self.mesh.element_ids()}
        else:
            c2_elem = self._result_to_element_values(c2_name, c2_comp, aggregate=aggregate)
            if not c2_elem:
                self.set_visibility_mask_by_ids(None)
                return

        keep: list[int] = []
        sf  = float(safety_factor)
        eps = 1e-12

        for eid in self.mesh.element_ids():
            v1 = c1_elem.get(eid, np.nan)
            v2 = c2_elem.get(eid, np.nan)
            if not np.isfinite(v1) or not np.isfinite(v2):
                continue
            if abs(v2) < eps:
                continue  # avoid div-by-zero
            ratio = v1 / v2
            # STRICT window: 0 < ratio < SF
            if (ratio > 0.0) and (ratio < sf):
                keep.append(int(eid))

        # Install mask and (optionally) recolor
        self.set_visibility_mask_by_ids(keep)

        if color_by:
            try:
                self.draw_with_result(color_by, color_comp)
            except Exception:
                pass

    # ---------------------------
    # Helpers for ratio filter
    # ---------------------------
    def _result_to_element_values(self, name: str, comp_index: int = 0, *, aggregate: str = "mean") -> Optional[Dict[int, float]]:
        """
        Convert a result field (node- or element-based) to an element->value dict.
        If node-based, aggregate node values over each element.
        aggregate: 'mean' | 'max' | 'min'
        """
        if not (self.mesh and self.results and name):
            return None

        ids, vals = self.results.data(name, comp_index)
        if ids is None or vals is None:
            return None

        ids = np.asarray(ids).ravel()
        vals = np.asarray(vals).ravel()
        finite_mask = np.isfinite(vals)
        ids = ids[finite_mask]
        vals = vals[finite_mask]

        node_set = self.mesh.node_ids()
        elem_set = self.mesh.element_ids()
        node_hits = sum(1 for k in ids if k in node_set)
        elem_hits = sum(1 for k in ids if k in elem_set)
        target = 'node' if node_hits >= elem_hits else 'element'

        if target == 'element':
            # Direct map
            out: Dict[int, float] = {}
            for k, v in zip(ids.tolist(), vals.tolist()):
                if k in elem_set:
                    out[int(k)] = float(v)
            return out

        # node-based: aggregate per element
        node_val: Dict[int, float] = {}
        for k, v in zip(ids.tolist(), vals.tolist()):
            if k in node_set:
                node_val[int(k)] = float(v)

        def _agg(seq):
            if not seq:
                return None
            if aggregate == 'max':
                return float(np.max(seq))
            if aggregate == 'min':
                return float(np.min(seq))
            return float(np.mean(seq))

        elem_out: Dict[int, float] = {}
        for _, elems in self.mesh.elements.items():
            for eid, nlist in elems.items():
                vals_here = [node_val[nid] for nid in nlist if nid in node_val and np.isfinite(node_val[nid])]
                v = _agg(vals_here)
                if v is not None and np.isfinite(v):
                    elem_out[int(eid)] = v

        return elem_out or None

    # ---------------------------
    # Value filter (range) and color scaling
    # ---------------------------
    def set_filter(self, mode: str, low: float | None, high: float | None):
        mode = (mode or '').lower()
        if mode not in ('between', 'above', 'below', 'off'):
            mode = 'off'
        self.filter_mode = mode
        self.filter_low  = float(low)  if low  is not None else None
        self.filter_high = float(high) if high is not None else None
        self.redraw_current()

    def _apply_result_filter(self, ds: pv.UnstructuredGrid) -> pv.UnstructuredGrid | None:
        """Keep only cells that have at least one *node* with 'results' inside the chosen range."""
        if ds is None or self.filter_mode == 'off':
            return ds

        # Ensure the scalar exists on points; convert from cell->point if needed
        has_point = 'results' in ds.point_data and ds.point_data['results'] is not None
        work = ds
        if not has_point:
            try:
                work = ds.cell_data_to_point_data()
            except Exception:
                return ds  # fail-open: draw unfiltered if conversion fails

        # Build thresholds
        mode = self.filter_mode
        lo = self.filter_low
        hi = self.filter_high

        try:
            if mode == 'between' and lo is not None and hi is not None:
                # keep values in [lo, hi]
                out = work.threshold(value=[float(lo), float(hi)], scalars='results', preference='point')
            elif mode == 'above' and lo is not None:
                # keep >= lo
                out = work.threshold(value=float(lo), scalars='results', preference='point')
            elif mode == 'below' and hi is not None:
                # keep <= hi  (invert of "above hi")
                out = work.threshold(value=float(hi), scalars='results', preference='point', invert=True)
            else:
                return ds  # incomplete range -> no filtering

            # If threshold eliminated everything, return empty (so nothing is drawn)
            if (hasattr(out, 'n_cells') and int(out.n_cells) == 0) or (hasattr(out, 'n_points') and int(out.n_points) == 0):
                return None
            return out
        except Exception:
            # Any failure -> fail-open
            return ds

    def set_color_range(self, vmin: float | None, vmax: float | None, auto: bool = False):
        """Set/enable color range. If auto=True, vmin/vmax ignored and computed on draw."""
        self.auto_color_range = bool(auto)
        if not auto:
            self._clim_min = float(vmin) if vmin is not None else None
            self._clim_max = float(vmax) if vmax is not None else None
        self.redraw_current()

    def enable_auto_color_range(self):
        self.set_color_range(None, None, auto=True)

    def _current_clim(self):
        """Return (vmin, vmax) for add_mesh(clim=...) or None for PyVista auto."""
        if self.auto_color_range:
            stats = self.visible_result_stats() or self.current_result_stats()
            if stats:
                return float(stats["min"]), float(stats["max"])
            return None
        if self._clim_min is None or self._clim_max is None:
            return None
        if self._clim_min == self._clim_max:
            eps = 1e-12 if self._clim_min == 0 else abs(self._clim_min) * 1e-6
            return self._clim_min - eps, self._clim_max + eps
        return self._clim_min, self._clim_max

    # ---------------------------
    # Clipping
    # ---------------------------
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

        # Perform clip
        clipped = ug.clip(normal=normal, origin=origin, invert=True)

        # --- Propagate ID orders to clipped grid (best-effort) ---
        # Points
        if 'node_id_order' in ug.field_data:
            try:
                if 'vtkOriginalPointIds' in clipped.point_data:
                    oids = np.asarray(clipped.point_data['vtkOriginalPointIds']).astype(int).ravel()
                    base_ids = np.asarray(ug.field_data['node_id_order']).ravel()
                    clipped.field_data['node_id_order'] = base_ids[oids]
                else:
                    # fallback (approximate): nearest mapping as you had before
                    orig_points = ug.points
                    orig_node_ids = ug.field_data['node_id_order']
                    clipped_points = clipped.points
                    new_node_ids = []
                    for pt in clipped_points:
                        distances = np.linalg.norm(orig_points - pt, axis=1)
                        closest_idx = np.argmin(distances)
                        new_node_ids.append(orig_node_ids[closest_idx])
                    clipped.field_data['node_id_order'] = np.array(new_node_ids, dtype=np.int64)
            except Exception:
                pass

        # Cells
        if 'element_id_order' in ug.field_data:
            try:
                base_eids = np.asarray(ug.field_data['element_id_order']).ravel()
                if 'vtkOriginalCellIds' in clipped.cell_data:
                    oids = np.asarray(clipped.cell_data['vtkOriginalCellIds']).astype(int).ravel()
                    if oids.size:
                        clipped.field_data['element_id_order'] = base_eids[oids]
                else:
                    # fallback: truncate to new cell count (order preserved by many filters)
                    n = int(clipped.n_cells)
                    if base_eids.size >= n:
                        clipped.field_data['element_id_order'] = base_eids[:n]
            except Exception:
                pass

        return clipped

    # ---------------------------
    # Render controls
    # ---------------------------
    def redraw_current(self):
        try:
            if self.plotter.camera_position is not None:
                self.camera_state = self.plotter.camera_position
        except Exception:
            pass

        if self.threshold_overlay_enabled:
            # ---- OVERLAY MODE: draw "selected" as RED, "others" as BLUE, no scalar bar ----
            if not self.mesh:
                return
            self.plotter.clear()
            self._clear_highlight()
            self._last_drawn = []
            selected_eids_global = set()

            # First compute the selected piece for each element type; collect EIDs
            per_type_selected = {}
            per_type_full = {}

            for et, es in self.mesh.elements.items():
                ug = self._build_grid_for_type(et, es, self.mesh.nodes)
                if ug is None:
                    continue

                full_clipped = self._apply_clipping(ug)
                if full_clipped is None or int(full_clipped.n_cells) == 0:
                    continue
                per_type_full[et] = full_clipped

                sel = self._selected_grid_from_ug(ug)
                if sel is not None and int(sel.n_cells) > 0:
                    per_type_selected[et] = sel
                    # Collect selected EIDs for complement split
                    eids = sel.field_data.get('element_id_order')
                    if eids is not None:
                        eflat = np.asarray(eids).ravel()
                        n = int(sel.n_cells)
                        selected_eids_global.update(int(x) for x in eflat[:n])

            # Draw complement (others) in BLUE, then selected in RED
            # Complement ignores value filter but respects clipping (by definition) and is global complement of selection.
            for et, full in per_type_full.items():
                try:
                    eids_full = np.asarray(full.field_data.get('element_id_order')).ravel()
                    n = int(full.n_cells)
                    keep_idx = [i for i, eid in enumerate(eids_full[:n]) if int(eid) not in selected_eids_global]
                    if keep_idx:
                        others = full.extract_cells(np.array(keep_idx, dtype=np.int64))
                        if int(others.n_cells) > 0:
                            self.plotter.add_mesh(
                                others,
                                color='blue',
                                opacity=0.35,
                                pickable=True,
                                show_scalar_bar=False,
                                **self._style_kwargs(),
                            )
                            # Track
                            self._record_drawn(et, others)
                except Exception:
                    pass

            for et, sel in per_type_selected.items():
                try:
                    self.plotter.add_mesh(
                        sel,
                        color='red',
                        opacity=1.0,
                        pickable=True,
                        show_scalar_bar=False,
                        **self._style_kwargs(),
                    )
                    self._record_drawn(et, sel)
                except Exception:
                    pass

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
            self._notify_redraw()
            return  # overlay handled

        # ---- NORMAL PATH ----
        if self.current_result_name is None:
            self.draw_mesh_only()
        else:
            self.draw_with_result(self.current_result_name, self.current_comp_index)

        if self.plotter.camera_position is not None:
            self.camera_state = self.plotter.camera_position


    def apply_cross_sections(self):
        self.redraw_current()

    def set_render_mode(self, mode: str):
        self.render_mode = 'wireframe' if str(mode).lower().startswith('wire') else 'solid'
        self.redraw_current()

    def set_show_edges(self, show: bool):
        self.show_edges = bool(show)
        self.redraw_current()

    def _style_kwargs(self):
        style = 'wireframe' if str(self.render_mode).lower().startswith('wire') else 'surface'
        if style == 'surface':
            return dict(style='surface',
                        show_edges=bool(self.show_edges),
                        edge_color='black' if self.show_edges else None)
        else:
            return dict(style='wireframe')

    # ---------------------------
    # Grid building
    # ---------------------------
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

    @staticmethod
    def _hex20_reorder_to_vtk(ids: List[int]) -> List[int]:
        if len(ids) != 20:
            return ids
        return ids  # adjust here if you need a specific ordering

    @staticmethod
    def _hex20_fill_missing_mids(ids: List[int], nodes: Dict[int, Tuple[float, float, float]]) -> Dict[int, Tuple[float, float, float]]:
        if len(ids) != 20:
            return nodes
        loc = dict(nodes)
        c = [ids[i] for i in range(8)]
        mids = ids[8:20]
        edge_pairs = [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4), (0, 4), (1, 5), (2, 6), (3, 7)]
        for mid_id, (a, b) in zip(mids, edge_pairs):
            if mid_id not in loc and c[a] in loc and c[b] in loc:
                ax, ay, az = loc[c[a]]
                bx, by, bz = loc[c[b]]
                loc[mid_id] = ((ax + bx) / 2.0, (ay + by) / 2.0, (az + bz) / 2.0)
        return loc

    def _build_grid_for_type(self, etype: str, elems: Dict[int, List[int]], nodes: Dict[int, Tuple[float, float, float]]):
        if not elems:
            return None
        et = (etype or '').upper()
        is_hex20 = et in ('HEXE20', 'HEX20', 'HEXA20', 'C3D20')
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
        points = np.array([local_nodes.get(nid, (0.0, 0.0, 0.0)) for nid in used], dtype=float)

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

    # ---------------------------
    # Drawing
    # ---------------------------
    def draw_mesh_only(self):
        
        if not self.show_scalar_bar:
            try:
                if hasattr(self.plotter, "scalar_bars") and self.plotter.scalar_bars:
                    for key in list(self.plotter.scalar_bars.keys()):
                        try: self.plotter.remove_scalar_bar(key)
                        except Exception: pass
                else:
                    self.plotter.remove_scalar_bar()
            except Exception:
                pass
            
        if not self.mesh:
            return
        self.current_result_name = None
        self.plotter.clear()
        self._clear_highlight(clear_selections=True)
        self.grids = []
        self._last_drawn = []

        for et, es in self.mesh.elements.items():
            ug = self._build_grid_for_type(et, es, self.mesh.nodes)
            if ug is None:
                continue
            clipped = self._apply_clipping(ug)
            clipped = self._apply_element_visibility_mask(clipped)
            if clipped is None or int(clipped.n_cells) == 0:
                continue
            self.plotter.add_mesh(
                clipped,
                color='lightblue',
                opacity=1.0,
                pickable=True,
                **self._style_kwargs(),
            )
            self.grids.append(clipped)
            self._record_drawn(et, clipped)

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
        self._notify_redraw()

    def _apply_element_visibility_mask(self, grid: pv.UnstructuredGrid) -> Optional[pv.UnstructuredGrid]:
        """Filter grid by self._element_keep_ids (global element IDs)."""
        if self._element_keep_ids is None or grid is None or grid.n_cells == 0:
            return grid
        eids = grid.field_data.get('element_id_order')
        if eids is None:
            return grid
        eids = np.asarray(eids).ravel()
        # Keep indices whose element id is in the keep set
        keep_idx = [i for i, eid in enumerate(eids[:int(grid.n_cells)]) if int(eid) in self._element_keep_ids]
        if not keep_idx:
            return None
        try:
            return grid.extract_cells(np.array(keep_idx, dtype=np.int64))
        except Exception:
            # graceful fallback: nothing
            return None

    def map_and_add(self, ug: pv.UnstructuredGrid, ids: np.ndarray, vals: np.ndarray, label: str, etype: Optional[str] = None):
        # Decide point vs cell mapping
        node_order = ug.field_data.get('node_id_order')
        elem_order = ug.field_data.get('element_id_order')
        node_set = set(node_order.ravel().astype(int)) if node_order is not None else set()
        elem_set = set(elem_order.ravel().astype(int)) if elem_order is not None else set()
        node_hits = sum(1 for k in ids if k in node_set)
        elem_hits = sum(1 for k in ids if k in elem_set)
        target = 'point' if node_hits >= elem_hits else 'cell'

        # Build mapping dict once
        rm = dict(zip(ids.tolist(), vals.tolist()))

        # Fill scalars on the *unclipped* grid
        if target == 'point':
            if node_order is None:
                return  # nothing to map against
            order = node_order.ravel().astype(int)
            scal = np.zeros(order.size, float)
            for i, nid in enumerate(order):
                if nid in rm:
                    scal[i] = rm[nid]
            ug.point_data['results'] = scal
            # make sure no stray cell array with same name exists
            if 'results' in ug.cell_data:
                del ug.cell_data['results']
        else:
            if elem_order is None:
                return
            order = elem_order.ravel().astype(int)
            scal = np.zeros(order.size, float)
            for i, eid in enumerate(order):
                if eid in rm:
                    scal[i] = rm[eid]
            ug.cell_data['results'] = scal
            if 'results' in ug.point_data:
                del ug.point_data['results']

        # Apply clipping (keeps arrays in VTK filters; we propagate ID orders)
        clipped = self._apply_clipping(ug)
        if clipped is None:
            return

        # Apply Safety element mask (by element ids) before value-thresholding
        clipped = self._apply_element_visibility_mask(clipped)
        if clipped is None:
            return

        # Now apply value-based filtering if any
        clipped = self._apply_result_filter(clipped)
        if clipped is None or int(clipped.n_cells) == 0 or int(clipped.n_points) == 0:
            return

        # ---------------- SANITIZE SCALARS ON THE CLIPPED DATASET ----------------
        npt = int(clipped.n_points)
        ncl = int(clipped.n_cells)

        arr_p = clipped.point_data.get('results', None)
        arr_c = clipped.cell_data.get('results', None)

        def _trim_or_drop(arr, want_len):
            if arr is None:
                return None
            a = np.asarray(arr).ravel()
            if a.size == want_len:
                return a
            # if longer (common after clipping/filters), trim; if shorter/empty, drop
            if a.size > want_len and want_len > 0:
                return a[:want_len]
            return None

        fixed_p = _trim_or_drop(arr_p, npt)
        fixed_c = _trim_or_drop(arr_c, ncl)

        pref = target  # 'point' or 'cell' intended earlier

        if pref == 'point':
            if fixed_p is not None:
                clipped.point_data['results'] = fixed_p
                if 'results' in clipped.cell_data:
                    del clipped.cell_data['results']
            elif fixed_c is not None:
                pref = 'cell'
                clipped.cell_data['results'] = fixed_c
                if 'results' in clipped.point_data:
                    del clipped.point_data['results']
            else:
                if 'results' in clipped.point_data:
                    del clipped.point_data['results']
                if 'results' in clipped.cell_data:
                    del clipped.cell_data['results']
        else:  # pref == 'cell'
            if fixed_c is not None:
                clipped.cell_data['results'] = fixed_c
                if 'results' in clipped.point_data:
                    del clipped.point_data['results']
            elif fixed_p is not None:
                pref = 'point'
                clipped.point_data['results'] = fixed_p
                if 'results' in clipped.cell_data:
                    del clipped.cell_data['results']
            else:
                if 'results' in clipped.point_data:
                    del clipped.point_data['results']
                if 'results' in clipped.cell_data:
                    del clipped.cell_data['results']
        # -------------------------------------------------------------------------

        # Determine color limits (if any)
        clim_vals = self._current_clim()  # may be None

        # Build kwargs (only include clim if present)
        draw_kwargs = dict(
            scalars='results',
            preference=pref,
            show_scalar_bar=self.show_scalar_bar,   # <-- add this line
            cmap=self.current_colormap,
            opacity=1.0,
            label=label,
            pickable=True,
            **self._style_kwargs(),
        )
        if clim_vals is not None:
            draw_kwargs['clim'] = clim_vals

        # If there is no valid 'results' array left, drop scalar coloring entirely
        if (pref == 'point' and 'results' not in clipped.point_data) or \
           (pref == 'cell'  and 'results' not in clipped.cell_data):
            draw_kwargs.pop('scalars', None)

        # Final add_mesh with compatibility fallbacks
        try:
            self.plotter.add_mesh(clipped, **draw_kwargs)
        except TypeError as e:
            if 'clim' in draw_kwargs:
                draw_kwargs.pop('clim', None)
                self.plotter.add_mesh(clipped, **draw_kwargs)
            else:
                raise
        except Exception as e:
            # Last-resort diagnostic to help pinpoint issues without crashing
            try:
                import warnings
                warnings.warn(f"add_mesh failed for '{label}': {type(e).__name__}: {e}")
            except Exception:
                pass
            safe_kwargs = {k: v for k, v in draw_kwargs.items() if k not in ('scalars', 'clim')}
            self.plotter.add_mesh(clipped, **safe_kwargs)

        # Track what is visible for stats
        self._record_drawn(etype or label, clipped)

    def draw_with_result(self, name: str, comp_index: int = 0):
        if not (self.mesh and self.results):
            return
        ids, vals = self.results.data(name, comp_index)
        if ids is None:
            return
        self.current_result_name = name
        self.current_comp_index = comp_index

        self.plotter.clear()
        self._clear_highlight()

        self._last_drawn = []  # reset what's visible
        for et, es in self.mesh.elements.items():
            ug = self._build_grid_for_type(et, es, self.mesh.nodes)
            if ug is None:
                continue
            self.map_and_add(ug, ids, vals, f"{et} - {name}", etype=et)

        self.plotter.add_axes()
        if self.camera_state is None:
            self.plotter.reset_camera()
        else:
            self.plotter.camera_position = self.camera_state
        self.plotter.render()
        self._notify_redraw()

    # ---------------------------
    # Picking
    # ---------------------------
    def toggle_picking(self, enabled: bool):
        """Toggle node picking on or off."""
        self.picking_enabled = enabled
        if not enabled:
            self._clear_highlight(clear_selections=True)
            self.plotter.render()

    def _on_mouse_move(self, obj, event):
        """Handle mouse move events to pick nodes on hover."""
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

    def _delayed_highlight(self):
        """Perform highlight after debounce delay."""
        if self.pending_point_id is None:
            return
        point_id = self.pending_point_id
        self.pending_point_id = None
        if point_id >= 0:
            self._highlight_node(point_id)
        else:
            self._clear_highlight()

    def _highlight_node(self, point_id: int):
        """Highlight the node at the given point ID."""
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
        radius = 0.003 * (self.bounds[1] - self.bounds[0]) if self.bounds and self.bounds[1] > self.bounds[0] else 0.1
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
        radius = 0.003 * (self.bounds[1] - self.bounds[0]) if self.bounds and self.bounds[1] > self.bounds[0] else 0.1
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

    # ---------------------------
    # Helper mapping
    # ---------------------------
    def point_to_cell(self, point_array: np.ndarray) -> Optional[np.ndarray]:
        """
        Best-effort mapper: average point values per cell for the currently visible mesh.
        Returns a concatenated per-cell array aligned with the current draw order.
        """
        if not self._last_drawn:
            return None
        out_parts: list[np.ndarray] = []
        for _, grid in self._last_drawn:
            if grid is None or grid.n_points == 0 or grid.n_cells == 0:
                continue
            tmp = grid.copy(deep=True)
            try:
                tmp.point_data['__tmp__'] = np.asarray(point_array)[:int(tmp.n_points)]
                ctmp = tmp.point_data_to_cell_data(pass_point_data=False)
                arr = np.asarray(ctmp.cell_data['__tmp__']).ravel()
                out_parts.append(arr)
            except Exception:
                return None
        if not out_parts:
            return None
        return np.concatenate(out_parts)

# =======================
# Repository for models/results
# =======================
class ModelEntry:
    def __init__(self, name: str, path: str, mesh: MeshData):
        self.name = name
        self.path = path
        self.mesh = mesh
        self.results: Dict[str, ResultData] = {}

    def add_results(self, file_name: str, rd: MeshData.ResultData):  # Changed ResultData to MeshData.ResultData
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


# --- Helper dialog for manual criterion --------------------------------------
from PySide6.QtWidgets import (
    QDialog, QDialogButtonBox, QFormLayout, QLineEdit, QDoubleSpinBox
)

class ManualCriterionDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Manual Criterion")

        self.name_edit = QLineEdit(self)
        self.value_spin = QDoubleSpinBox(self)
        self.value_spin.setRange(-1e12, 1e12)
        self.value_spin.setDecimals(6)
        self.value_spin.setSingleStep(0.1)
        self.value_spin.setValue(1.0)

        form = QFormLayout(self)
        form.addRow("User name:", self.name_edit)
        form.addRow("Constant value:", self.value_spin)

        btns = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel, parent=self)
        btns.accepted.connect(self.accept)
        btns.rejected.connect(self.reject)
        form.addRow(btns)

    @property
    def user_name(self) -> str:
        return self.name_edit.text().strip()

    @property
    def static_value(self) -> float:
        return float(self.value_spin.value())


# --- Modified ModelVisualizer -------------------------------------------------
class ModelVisualizer:
    ROLE_KIND = Qt.UserRole + 1
    ROLE_KEY  = Qt.UserRole + 2
    ROLE_INFO = Qt.UserRole + 3

    def __init__(self, parent=None):
        self.parent = parent
        self.repo = ModelRepository()

        # --- Required hooks from UI ---
        self.tree: QTreeWidget = getattr(parent, 'treeWidget', None)
        self.btn_add_model: QPushButton  = getattr(parent, 'addModel', None)
        self.btn_add_results: QPushButton = getattr(parent, 'addResults', None)
        self.btn_show: QPushButton = getattr(parent, 'showResult', None)
        self.btn_delete: QPushButton = getattr(parent, 'deleteItems', None)
        self.split_host: QWidget = getattr(parent, 'splittedViewFrame', None)
        if self.tree is None or self.split_host is None:
            raise RuntimeError("ModelVisualizer: parent must expose treeWidget and splittedViewFrame")

        # Tree setup
        try:
            self.tree.setColumnCount(2)
            self.tree.setHeaderLabels(["Name", "Type"])
            self.tree.setSelectionMode(QTreeWidget.ExtendedSelection)
        except Exception:
            pass
        self.tree.setContextMenuPolicy(Qt.CustomContextMenu)
        self.tree.customContextMenuRequested.connect(self._on_tree_context)
        self.tree.itemDoubleClicked.connect(self._on_tree_double_clicked)

        # Buttons
        if self.btn_add_model:
            self.btn_add_model.clicked.connect(self._on_add_model)
        if self.btn_add_results:
            self.btn_add_results.clicked.connect(self._on_add_results)
        if self.btn_show:
            self.btn_show.clicked.connect(self._on_show_clicked)
        if self.btn_delete:
            self.btn_delete.clicked.connect(self._on_delete_selected_items)

        # Rendering toggles
        self.rbtn_wire  = getattr(parent, 'wireFrameRBtn', None)
        self.rbtn_solid = getattr(parent, 'solidRadioBtn', None)
        self.chk_edges  = getattr(parent, 'showMeshCheckBox', None)
        if self.rbtn_wire:
            self.rbtn_wire.toggled.connect(lambda checked: checked and self._set_render_mode('wireframe'))
        if self.rbtn_solid:
            self.rbtn_solid.toggled.connect(lambda checked: checked and self._set_render_mode('solid'))
        if self.chk_edges:
            self.chk_edges.toggled.connect(self._set_show_edges)

        self.chk_colorbar = getattr(parent, 'showColotBarCheck', None)  # your checkbox
        if self.chk_colorbar:
            self.chk_colorbar.toggled.connect(self._on_toggle_colorbar)
        # View buttons
        self.btn_xy_view  = getattr(parent, 'xyView', None)
        self.btn_yx_view  = getattr(parent, 'yxView', None)
        self.btn_xz_view  = getattr(parent, 'xzView', None)
        self.btn_zx_view  = getattr(parent, 'zxView', None)
        self.btn_yz_view  = getattr(parent, 'yzView', None)
        self.btn_zy_view  = getattr(parent, 'zyView', None)
        self.btn_xyz_view = getattr(parent, 'xyzView', None)
        if self.btn_xy_view:  self.btn_xy_view.clicked.connect(self._on_xy_view)
        if self.btn_yx_view:  self.btn_yx_view.clicked.connect(self._on_yx_view)
        if self.btn_xz_view:  self.btn_xz_view.clicked.connect(self._on_xz_view)
        if self.btn_zx_view:  self.btn_zx_view.clicked.connect(self._on_zx_view)
        if self.btn_yz_view:  self.btn_yz_view.clicked.connect(self._on_yz_view)
        if self.btn_zy_view:  self.btn_zy_view.clicked.connect(self._on_zy_view)
        if self.btn_xyz_view: self.btn_xyz_view.clicked.connect(self._on_xyz_view)

        # Clipping controls
        self.rbtn_x_cross    = getattr(parent, 'xAxisCrossRbtn', None)
        self.rbtn_y_cross    = getattr(parent, 'yAxisCrossRbtn', None)
        self.rbtn_z_cross    = getattr(parent, 'radioButton_2', None)
        self.rbtn_none_cross = getattr(parent, 'noneAxisCrossRbtn', None)
        self.scroll_bar      = getattr(parent, 'horizontalScrollBar', None)
        if self.rbtn_x_cross:    self.rbtn_x_cross.toggled.connect(lambda checked: checked and self._set_clipping('x'))
        if self.rbtn_y_cross:    self.rbtn_y_cross.toggled.connect(lambda checked: checked and self._set_clipping('y'))
        if self.rbtn_z_cross:    self.rbtn_z_cross.toggled.connect(lambda checked: checked and self._set_clipping('z'))
        if self.rbtn_none_cross: self.rbtn_none_cross.toggled.connect(lambda checked: checked and self._set_clipping(None))
        if self.scroll_bar:      self.scroll_bar.valueChanged.connect(self._on_scroll_changed)

        # Picking toggle
        self.btn_toggle_picking = getattr(parent, 'togglePicking', None)
        if self.btn_toggle_picking:
            self.btn_toggle_picking.clicked.connect(self._on_toggle_picking)

        
        self.chk_threshold = getattr(parent, 'showThresholdCheck', None)
        if self.chk_threshold:
            self.chk_threshold.toggled.connect(self._on_toggle_threshold_overlay)

        # If you also have the colorbar checkbox:
        self.chk_colorbar = getattr(parent, 'showColotBarCheck', None)
                # Optional “visible” UI bits
        self.visible_elements_label: QLabel      = getattr(parent, 'visibleElementsLabel', None)
        self.visible_nodes_label: QLabel         = getattr(parent, 'visibleNodesLabel', None)
        self.visible_table: QTableWidget         = getattr(parent, 'visibleTable', None)

        # Colormap/result combos + info widgets
        self.cmb_cmap: QComboBox         = getattr(parent, 'colorMapsCombo', None)
        self.results_combo: QComboBox    = getattr(parent, 'resultsCombo', None)
        self.info_label: QLabel          = getattr(parent, 'infoLabel', None)
        self.info_table: 'QTableView'    = getattr(parent, 'infoTableView', None)

        # Populate colormap list
        if self.cmb_cmap:
            if self.cmb_cmap.count() == 0:
                self.cmb_cmap.addItems(['viridis','plasma','coolwarm','jet','rainbow','hot','cool','seismic'])
            self.cmb_cmap.currentTextChanged.connect(self._on_colormap_changed)

        if self.results_combo:
            self.results_combo.currentTextChanged.connect(self._on_result_combo_changed)

        # Display text -> (model_name, file_path, set_name)
        self._result_lookup: Dict[str, Tuple[str, str, str]] = {}

        # Color-range UI controls
        self.btn_auto_range: QPushButton = getattr(parent, 'autoRangeBtn', None)
        self.spin_min = getattr(parent, 'limitRangeMin', None)  # QDoubleSpinBox
        self.spin_max = getattr(parent, 'limitRangeMax', None)  # QDoubleSpinBox
        if self.btn_auto_range:
            self.btn_auto_range.clicked.connect(self._on_auto_range)
        if self.spin_min and hasattr(self.spin_min, 'valueChanged'):
            self.spin_min.valueChanged.connect(self._on_manual_range_changed)
        if self.spin_max and hasattr(self.spin_max, 'valueChanged'):
            self.spin_max.valueChanged.connect(self._on_manual_range_changed)

        # -------- Filter UI wiring --------
        self.filter_mode_combo: QComboBox   = getattr(parent, 'filterModeCombo', None)
        self.filter_low_spin  = getattr(parent, 'filterRangeLow', None)   # QDoubleSpinBox
        self.filter_high_spin = getattr(parent, 'filterRangeHigh', None)  # QDoubleSpinBox
        self.criteria1_combo  = getattr(parent, 'criteria1Combo', None)
        self.criteria2_combo  = getattr(parent, 'criteria2Combo', None)
        self.safety_spin      = getattr(parent, 'safetyFactorSpin', None)

        # Track initial ranges per active result
        self._initial_filter_ranges: Dict[str, Tuple[float, float]] = {}
        self._current_result_key: Optional[str] = None
        self._last_filter_mode_text: str = ""

        if self.filter_mode_combo:
            self.filter_mode_combo.currentTextChanged.connect(self._on_filter_mode_changed)
            try:
                self.filter_mode_combo.activated.connect(self._on_filter_mode_activated)  # fires on re-select too
            except Exception:
                pass
        if self.filter_low_spin and hasattr(self.filter_low_spin, 'valueChanged'):
            self.filter_low_spin.valueChanged.connect(self._on_filter_values_changed)
        if self.filter_high_spin and hasattr(self.filter_high_spin, 'valueChanged'):
            self.filter_high_spin.valueChanged.connect(self._on_filter_values_changed)

        # ==== SAFETY MODE ADDITIONS =========================================
        # Registry for user-defined static criteria (name -> np.ndarray per cell)
        self.static_criteria: Dict[str, np.ndarray] = {}
        # Cache of currently available dynamic result names for the active model
        self._dynamic_result_names: List[str] = []
        # Keep full option lists (without "Manual…") so we can rebuild easily
        self._criteria_all_options: List[str] = []

        # Local signals wiring
        if self.criteria1_combo:
            self.criteria1_combo.currentTextChanged.connect(lambda _: self._on_criteria_changed(which=1))
            # NEW: open Manual dialog when selected
            self.criteria1_combo.currentTextChanged.connect(lambda t: self._on_criteria_manual_guard(1, t))
        if self.criteria2_combo:
            self.criteria2_combo.currentTextChanged.connect(lambda _: self._on_criteria_changed(which=2))
            # NEW: open Manual dialog when selected
            self.criteria2_combo.currentTextChanged.connect(lambda t: self._on_criteria_manual_guard(2, t))
        if self.safety_spin and hasattr(self.safety_spin, 'valueChanged'):
            self.safety_spin.valueChanged.connect(lambda *_: self._apply_safety_filter_if_active())
        # ====================================================================

        # Build viewers
        self.selection_combo: QComboBox = getattr(parent, 'selectionComboBox', None)
        if self.selection_combo:
            self.selection_combo.currentIndexChanged.connect(self._on_selection_mode_changed)
        QTimer.singleShot(0, self._init_viewers)

    def _on_toggle_threshold_overlay(self, checked: bool):
        """
        When ON: show filtered elements in RED, others in BLUE, hide colorbar.
        Also uncheck the colorbar checkbox (it has no meaning in this mode).
        When OFF: return to normal rendering.
        """
        # Turn off colorbar UI & viewer flag when overlay is on
        if checked and getattr(self, 'chk_colorbar', None):
            try:
                self.chk_colorbar.blockSignals(True)
                self.chk_colorbar.setChecked(False)
                self.chk_colorbar.blockSignals(False)
            except Exception:
                pass

        # Apply to viewers
        for v in (getattr(self, 'left_view', None),
                getattr(self, 'right_view', None) if getattr(self, 'right_container', None) and self.right_container.isVisible() else None):
            if not v:
                continue
            try:
                v.set_threshold_overlay(bool(checked))
            except Exception:
                pass

        # Render
        try:
            if getattr(self, 'left_plotter', None):
                self.left_plotter.render()
            if getattr(self, 'right_plotter', None) and self.right_container.isVisible():
                self.right_plotter.render()
        except Exception:
            pass

    def _on_toggle_colorbar(self, checked: bool):
        """Checkbox handler to show/hide scalar bar(s)."""
        if getattr(self, 'left_view', None):
            try:
                self.left_view.set_show_scalar_bar(bool(checked))
            except Exception:
                pass
        if getattr(self, 'right_view', None) and getattr(self, 'right_container', None) and self.right_container.isVisible():
            try:
                self.right_view.set_show_scalar_bar(bool(checked))
            except Exception:
                pass
        # Optional UI refresh
        try:
            if getattr(self, 'left_plotter', None):
                self.left_plotter.render()
            if getattr(self, 'right_plotter', None) and self.right_container.isVisible():
                self.right_plotter.render()
        except Exception:
            pass

    def _reset_safety_to_show_all(self):
        """Clear the Safety (element-ID) mask and show all elements again, staying in Safety mode."""
        lv = getattr(self, 'left_view', None)
        rv = getattr(self, 'right_view', None)

        for v in (lv, rv):
            if not v:
                continue
            try:
                # Clear any element-visibility mask (Safety)
                if hasattr(v, 'clear_visibility_mask'):
                    v.clear_visibility_mask()
                # Make sure value filter is off while in Safety
                v.set_filter('off', None, None)
                v.redraw_current()
            except Exception:
                pass

        try:
            if lv:
                self._refresh_visible_tables(lv.visible_merged(), lv.visible_info())
                self._update_info_widgets(lv)
            if getattr(self, 'left_plotter', None):
                self.left_plotter.render()
        except Exception:
            pass

        self._status("Safety: reset to all elements.")



    def _ensure_active_result_for_value_filter(self) -> bool:
        """
        Ensure left_view has an active scalar field so Between/Above/Below can threshold.
        Returns True if a result is active after this call, else False.
        """
        lv = getattr(self, 'left_view', None)
        if lv is None or getattr(lv, 'mesh', None) is None:
            return False

        # Already have an active result?
        if getattr(lv, 'current_result_name', None):
            return True

        # Try current selection in the results combo
        if getattr(self, "results_combo", None) and self.results_combo.currentIndex() > 0:
            disp = self.results_combo.currentText()
            tup = self._result_lookup.get(disp)
            if tup:
                mname, fpath, sname = tup
                entry = self.repo.models.get(mname)
                if entry:
                    rd = entry.results.get(fpath)
                    if rd:
                        lv.set_mesh(entry.mesh)
                        lv.set_results(rd)
                        lv.draw_with_result(sname, 0)
                        self._set_current_result_key(mname, fpath, sname)
                        return True

        # Fallback: pick the first available result under the current model
        it = self._current_selection()
        while it and it.data(0, self.ROLE_KIND) != 'model':
            it = it.parent()
        entry = None
        if it:
            entry = self.repo.models.get(it.data(0, self.ROLE_KEY))
        elif len(self.repo.models) == 1:
            entry = next(iter(self.repo.models.values()))

        if not entry or not entry.results:
            return False

        fpath, rd = next(iter(entry.results.items()))
        names = rd.names()
        if not names:
            return False

        sname = names[0]
        lv.set_mesh(entry.mesh)
        lv.set_results(rd)
        lv.draw_with_result(sname, 0)
        self._set_current_result_key(entry.name, fpath, sname)
        return True



    # ---------------------------------------------------
    # Helpers for UI enable/disable with visible greying
    # ---------------------------------------------------
    def _set_widget_enabled(self, w, enabled: bool):
        if not w:
            return
        w.setEnabled(enabled)
        if not enabled:
            w.setStyleSheet(
                """
                QDoubleSpinBox:disabled { 
                    color: palette(mid); 
                    background: palette(base);
                }
                QComboBox:disabled {
                    color: palette(mid);
                    background: palette(base);
                }
                """
            )
        else:
            w.setStyleSheet("")

    # ---------------------------------------------------
    # Track current result & remember initial (full) range
    # ---------------------------------------------------
    def _set_current_result_key(self, model_name: str, file_path: str, set_name: str):
        self._current_result_key = f"{model_name}|{file_path}|{set_name}"

    def _get_current_result_key(self) -> Optional[str]:
        return self._current_result_key

    def _remember_initial_range_from_stats(self):
        key = self._get_current_result_key()
        if not key:
            return
        stats = None
        if getattr(self, 'left_view', None):
            stats = self.left_view.current_result_stats()
        if stats:
            self._initial_filter_ranges[key] = (float(stats['min']), float(stats['max']))

    # ---------------------------------------------------
    # ==== SAFETY MODE: public helpers ======================================
    def register_static_criterion(self, name: str, values: np.ndarray):
        if not isinstance(values, np.ndarray):
            values = np.asarray(values)
        self.static_criteria[name] = values
        self._refresh_criteria_options()  # will noop if combos are not visible

    def unregister_static_criterion(self, name: str):
        self.static_criteria.pop(name, None)
        self._refresh_criteria_options()
    # =======================================================================

    # ---------------------------------------------------
    # Picking
    # ---------------------------------------------------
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

    # ---------------------------------------------------
    # View orientation
    # ---------------------------------------------------
    def _on_xy_view(self):
        if not getattr(self, 'left_view', None) or not self.left_view.mesh: return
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
        if not getattr(self, 'left_view', None) or not self.left_view.mesh: return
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
        if not getattr(self, 'left_view', None) or not self.left_view.mesh: return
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
        if not getattr(self, 'left_view', None) or not self.left_view.mesh: return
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
        if not getattr(self, 'left_view', None) or not self.left_view.mesh: return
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
        if not getattr(self, 'left_view', None) or not self.left_view.mesh: return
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
        if not getattr(self, 'left_view', None) or not self.left_view.mesh: return
        self.left_plotter.view_isometric()
        self.left_plotter.reset_camera_clipping_range()
        self.left_view.camera_state = self.left_plotter.camera_position
        self.left_plotter.render()
        if getattr(self, 'right_container', None) and self.right_container.isVisible():
            self.right_plotter.view_isometric()
            self.right_plotter.reset_camera_clipping_range()
            self.right_view.camera_state = self.right_plotter.camera_position
            self.right_plotter.render()

    # ---------------------------------------------------
    # Visible labels/table
    # ---------------------------------------------------
    def _refresh_visible_tables(self, mesh: Optional[pv.DataSet], vinfo: Optional[dict] = None):
        nodes_count = 0
        cells_count = 0
        if isinstance(vinfo, dict):
            nodes_count = int(vinfo.get('nodes', 0))
            cells_count = int(vinfo.get('elements', 0))
        else:
            if mesh is not None and hasattr(mesh, 'n_points'): nodes_count = int(mesh.n_points)
            if mesh is not None and hasattr(mesh, 'n_cells'):  cells_count = int(mesh.n_cells)

        if self.visible_elements_label:
            self.visible_elements_label.setText(f"Visible elements: {cells_count}")
        if self.visible_nodes_label:
            self.visible_nodes_label.setText(f"Visible nodes: {nodes_count}")

        if not self.visible_table:
            return

        self.visible_table.setRowCount(0)

        if mesh is not None and isinstance(mesh, pv.MultiBlock):
            try:
                mesh = pv.merge([mesh[i] for i in range(len(mesh)) if mesh[i] is not None])
            except Exception:
                mesh = None

        if mesh is None or not hasattr(mesh, 'n_cells') or int(mesh.n_cells) == 0:
            return

        n_cells = int(mesh.n_cells)

        if 'cell_id' in mesh.cell_data and len(mesh.cell_data['cell_id']) == n_cells:
            ids = np.asarray(mesh.cell_data['cell_id']).ravel()
        else:
            ids = np.arange(n_cells)

        if self.visible_table.columnCount() < 2:
            self.visible_table.setColumnCount(2)
            self.visible_table.setHorizontalHeaderLabels(["Row", "Cell ID"])

        self.visible_table.setRowCount(n_cells)
        for i in range(n_cells):
            self.visible_table.setItem(i, 0, QTableWidgetItem(str(i)))
            self.visible_table.setItem(i, 1, QTableWidgetItem(str(int(ids[i]))))

    # ---------------------------------------------------
    # Colormap / results combo
    # ---------------------------------------------------
    def _on_colormap_changed(self, name: str):
        if hasattr(self, 'left_view') and self.left_view:
            self.left_view.set_colormap(name)
        if hasattr(self, 'right_view') and self.right_view and self.right_container.isVisible():
            self.right_view.set_colormap(name)

    def _on_result_combo_changed(self, text: str):
        if not text or text.startswith("None"):
            it = self._current_selection()
            if not it:
                return
            while it and it.data(0, self.ROLE_KIND) != 'model':
                it = it.parent()
            if not it:
                return
            model_name = it.data(0, self.ROLE_KEY)
            entry = self.repo.models.get(model_name)
            if not entry:
                return
            self.left_view.set_mesh(entry.mesh)
            self.left_view.set_results(None)
            self.left_view.draw_mesh_only()
            self._update_results_combo(entry)
            self._update_info_widgets(self.left_view)
            self._apply_filter_off()

            # SAFETY: refresh dynamic result options
            self._refresh_criteria_options()
            return

        tup = self._result_lookup.get(text)
        if not tup:
            return
        model_name, file_path, set_name = tup
        entry = self.repo.models.get(model_name)
        if not entry:
            return
        rd = entry.results.get(file_path)
        if not rd:
            return

        self.left_view.set_mesh(entry.mesh)
        self.left_view.set_results(rd)
        self.left_view.draw_with_result(set_name, 0)

        self._set_current_result_key(model_name, file_path, set_name)
        self._remember_initial_range_from_stats()

        if getattr(self, 'spin_min', None) and getattr(self, 'spin_max', None):
            stats = self.left_view.visible_result_stats() or self.left_view.current_result_stats()
            if stats:
                self.left_view.enable_auto_color_range()
                self.spin_min.blockSignals(True); self.spin_min.setValue(float(stats['min'])); self.spin_min.blockSignals(False)
                self.spin_max.blockSignals(True); self.spin_max.setValue(float(stats['max'])); self.spin_max.blockSignals(False)

        self._seed_filter_range_from_stats()
        self._apply_current_filter_to_view()
        self._update_info_widgets(self.left_view)

        # SAFETY: refresh dynamic result options
        self._refresh_criteria_options()

    # ---------------------------------------------------
    # Viewers
    # ---------------------------------------------------
    def _prepare_host_container(self, host: QWidget):
        lay = host.layout()
        if lay is None:
            lay = QVBoxLayout(host)
            lay.setContentsMargins(0, 0, 0, 0)
            lay.setSpacing(0)
        else:
            for i in reversed(range(lay.count())):
                w = lay.itemAt(i).widget()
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

        # Left viewer
        self.left_container = QWidget()
        left_v = QVBoxLayout(self.left_container)
        left_v.setContentsMargins(0,0,0,0)
        self.left_container.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.left_plotter = QtInteractor(self.left_container)
        left_widget = getattr(self.left_plotter, 'interactor', self.left_plotter)
        left_v.addWidget(left_widget)
        self.left_plotter.set_background('white')
        self.left_plotter.show()
        self.splitter.addWidget(self.left_container)
        self.left_view = MeshViewer(self.left_plotter)

        # Right viewer (hidden by default)
        self.right_container = QWidget()
        right_v = QVBoxLayout(self.right_container)
        right_v.setContentsMargins(0,0,0,0)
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
        
        if getattr(self, 'filter_mode_combo', None):
            try:
                self._on_filter_mode_changed(self.filter_mode_combo.currentText())
            except Exception:
                pass
            
            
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

        if getattr(self, 'cmb_cmap', None):
            try:
                name = self.cmb_cmap.currentText() or 'viridis'
            except Exception:
                name = 'viridis'
            self._on_colormap_changed(name)

        self.left_view.set_redraw_callback(lambda view_mesh, vinfo: (
            self._refresh_visible_tables(view_mesh, vinfo),
            self._update_info_widgets(self.left_view)
        ))
        self.right_view.set_redraw_callback(lambda view_mesh, vinfo: (
            self._refresh_visible_tables(view_mesh, vinfo) if self.right_container.isVisible() else None,
            self._update_info_widgets(self.right_view)      if self.right_container.isVisible() else None
        ))
        QTimer.singleShot(0, self._apply_default_camera)

    # ---------------------------------------------------
    # Split/compare
    # ---------------------------------------------------
    def _activate_split(self, enabled: bool):
        self.right_container.setVisible(enabled)
        if enabled:
            self.splitter.setSizes([1, 1])
            self._refresh_visible_tables(self.left_view.visible_merged())
            self._refresh_visible_tables(self.right_view.visible_merged())
            self._update_info_widgets(self.left_view)
            self._update_info_widgets(self.right_view)
        else:
            self.splitter.setSizes([1, 0])
            self._refresh_visible_tables(self.left_view.visible_merged())
            self._update_info_widgets(self.left_view)

    # ---------------------------------------------------
    # Clipping + scroll
    # ---------------------------------------------------
    def _set_clipping(self, axis):
        for view in [self.left_view, self.right_view]:
            if view:
                view.set_clipping(axis)

    def _on_scroll_changed(self, value):
        frac = value / 100.0
        for view in [self.left_view, self.right_view]:
            if view and view.clipping_axis:
                view.update_clipping_position(frac)

    # ---------------------------------------------------
    # Repo / tree helpers
    # ---------------------------------------------------
    def _add_model_item(self, model: ModelEntry) -> QTreeWidgetItem:
        it = QTreeWidgetItem([model.name, 'Model'])
        it.setData(0, self.ROLE_KIND, 'model')
        it.setData(0, self.ROLE_KEY,  model.name)
        it.setData(0, self.ROLE_INFO, model.path)
        self.tree.addTopLevelItem(it)
        it.setExpanded(True)
        return it

    def _add_result_items(self, parent_item: QTreeWidgetItem, model: ModelEntry, file_name: str, rd: 'MeshData.ResultData'):
        group = QTreeWidgetItem([Path(file_name).name, 'ResultFile'])
        group.setData(0, self.ROLE_KIND, 'result-file')
        group.setData(0, self.ROLE_KEY,  f"{model.name}|{file_name}")
        parent_item.addChild(group)
        for set_name in rd.names():
            child = QTreeWidgetItem([set_name, 'Result'])
            child.setData(0, self.ROLE_KIND, 'result')
            child.setData(0, self.ROLE_KEY,  f"{model.name}|{file_name}|{set_name}")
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

    # ---------------------------------------------------
    # Actions
    # ---------------------------------------------------
    def _on_add_model(self):
        path, _ = QFileDialog.getOpenFileName(self.parent, "Open .dat model", "", "DAT files (*.dat);;All files (*)")
        if not path: 
            return
        try:
            mesh = DatFileParser.parse(path)
            display = Path(path).stem
            entry = self.repo.add_model(display, path, mesh)
            item = self._add_model_item(entry)

            self.left_view.set_mesh(mesh)
            self.left_view.set_results(None)
            self.left_view.draw_mesh_only()
            QTimer.singleShot(0, self.left_plotter.render)
            self._apply_default_camera()

            self._status(f"Loaded model: {display}")
            self.tree.setCurrentItem(item)

            self._apply_filter_off()
            self._refresh_criteria_options()  # SAFETY refresh
        except Exception as e:
            traceback.print_exc()
            QMessageBox.critical(self.parent, "DAT error", str(e))
    
    def _choose_target_model(self) -> Optional['ModelEntry']:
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
        if not model: return
        paths, _ = QFileDialog.getOpenFileNames(self.parent, "Open HDF5 results", "", "HDF5 files (*.hdf5 *.h5 *.hdf);;All files (*)")
        if not paths: return
        try:
            model_item = self._find_model_item(model.name)
            for p in paths:
                rd = HDF5ResultParser.parse(p)
                model.add_results(p, rd)
                self._add_result_items(model_item, model, p, rd)
            model_item.setExpanded(True)
            self._status(f"Added {len(paths)} result file(s) to {model.name}")
            self._refresh_criteria_options()  # SAFETY refresh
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

        act_show = QAction("Show", menu);                  act_show.triggered.connect(lambda: self._show_item(it))
        act_split = QAction("Split show (compare)", menu); act_split.triggered.connect(lambda: self._split_show(it))
        act_del  = QAction("Delete", menu);                act_del.triggered.connect(lambda: self._delete_item(it))
        act_ren  = QAction("Rename", menu);                act_ren.triggered.connect(lambda: self._rename_item(it))
        act_add_res = QAction("Add result to model...", menu); act_add_res.triggered.connect(self._on_add_results)
        act_toggle_pick = QAction("Toggle Node Picking", menu); act_toggle_pick.triggered.connect(self._on_toggle_picking)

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
        if not it: return
        kind = it.data(0, self.ROLE_KIND)

        if kind == 'model':
            model_name = it.data(0, self.ROLE_KEY)
            entry = self.repo.models.get(model_name)
            if not entry: return
            self.left_view.set_mesh(entry.mesh)
            self.left_view.set_results(None)
            self.left_view.draw_mesh_only()
            self._update_results_combo(entry)
            self._update_info_widgets(self.left_view)
            self._activate_split(False)
            self._status(f"Showing mesh: {model_name}")
            self._apply_filter_off()
            self._refresh_criteria_options()  # SAFETY
            return

        if kind == 'result':
            model_name, file_path, set_name = it.data(0, self.ROLE_KEY).split('|', 2)
            entry = self.repo.models.get(model_name)
            if not entry: return
            rd = entry.results.get(file_path)
            if not rd: return
            self.left_view.set_mesh(entry.mesh)
            self.left_view.set_results(rd)
            self.left_view.draw_with_result(set_name, 0)

            self._set_current_result_key(model_name, file_path, set_name)
            self._remember_initial_range_from_stats()

            if getattr(self, 'spin_min', None) and getattr(self, 'spin_max', None):
                stats = self.left_view.visible_result_stats() or self.left_view.current_result_stats()
                if stats:
                    self.left_view.enable_auto_color_range()
                    self.spin_min.blockSignals(True); self.spin_min.setValue(float(stats['min'])); self.spin_min.blockSignals(False)
                    self.spin_max.blockSignals(True); self.spin_max.setValue(float(stats['max'])); self.spin_max.blockSignals(False)

            self._seed_filter_range_from_stats()
            self._apply_current_filter_to_view()

            self._update_results_combo(entry)
            self._update_info_widgets(self.left_view)
            self._activate_split(False)
            self._status(f"Showing: {model_name} -> {Path(file_path).name} / {set_name}")
            self._refresh_criteria_options()  # SAFETY
            return

        if kind == 'result-file':
            while it and it.data(0, self.ROLE_KIND) != 'model':
                it = it.parent()
            if it:
                self._show_item(it)

    def _split_show(self, it: QTreeWidgetItem):
        if not it: return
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
        if not ok1: return
        names2 = [n for n in names if n != idx1]
        idx2, ok2 = QInputDialog.getItem(self.parent, "Pick second result", "Result B:", names2, 0, False)
        if not ok2: return

        itemA = next(ri for ri in result_items if ri.text(0) == idx1)
        itemB = next(ri for ri in result_items if ri.text(0) == idx2)
        mA, fA, sA = itemA.data(0, self.ROLE_KEY).split('|', 2)
        mB, fB, sB = itemB.data(0, self.ROLE_KEY).split('|', 2)

        rdA = entry.results.get(fA)
        rdB = entry.results.get(fB)
        self.left_view.set_mesh(entry.mesh)
        self.left_view.set_results(rdA)
        self.left_view.draw_with_result(sA, 0)
        self.right_view.set_mesh(entry.mesh)
        self.right_view.set_results(rdB)
        self.right_view.draw_with_result(sB, 0)

        self._seed_filter_range_from_stats()
        self._apply_current_filter_to_view()

        self._activate_split(True)
        self._status(f"Split showing: {sA} | {sB}")

    def _delete_item(self, it: QTreeWidgetItem):
        if not it: return
        kind = it.data(0, self.ROLE_KIND)
        if kind == 'model':
            name = it.data(0, self.ROLE_KEY)
            if QMessageBox.question(self.parent, "Delete model", f"Remove model '{name}' and all its results?", QMessageBox.Yes|QMessageBox.No) == QMessageBox.Yes:
                self.repo.remove_model(name)
                idx = self.tree.indexOfTopLevelItem(it)
                self.tree.takeTopLevelItem(idx)
                self.left_plotter.clear(); self.right_plotter.clear(); self._activate_split(False)
        elif kind == 'result-file':
            key = it.data(0, self.ROLE_KEY)
            model_name, file_path = key.split('|', 1)
            entry = self.repo.models.get(model_name)
            if entry and file_path in entry.results:
                del entry.results[file_path]
            parent = it.parent()
            if parent: parent.removeChild(it)
        elif kind == 'result':
            key = it.data(0, self.ROLE_KEY)
            model_name, file_path, set_name = key.split('|', 2)
            entry = self.repo.models.get(model_name)
            if entry and file_path in entry.results:
                rd = entry.results[file_path]
                if set_name in rd.result_sets:
                    del rd.result_sets[set_name]
            parent = it.parent()
            if parent: parent.removeChild(it)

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
        if not it: return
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

    # ---------------------------------------------------
    # Info widgets
    # ---------------------------------------------------
    def _collect_result_names(self, entry: 'ModelEntry') -> List[Tuple[str,str,str,str]]:
        items = []
        for fpath, rd in entry.results.items():
            base = Path(fpath).name
            for set_name in rd.names():
                disp = f"{base} :: {set_name}"
                items.append((disp, entry.name, fpath, set_name))
        return items

    def _update_results_combo(self, entry: 'ModelEntry'):
        if not self.results_combo:
            return
        self.results_combo.blockSignals(True)
        self.results_combo.clear()
        self.results_combo.addItem("None (Geometry Only)")
        self._result_lookup.clear()

        for disp, mname, fpath, sname in self._collect_result_names(entry):
            self._result_lookup[disp] = (mname, fpath, sname)
            self.results_combo.addItem(disp)

        self.results_combo.blockSignals(False)
        if self.results_combo.count() > 1:
            self.results_combo.setCurrentIndex(1)
        else:
            self.results_combo.setCurrentIndex(0)

    def _update_info_widgets(self, viewer: 'MeshViewer'):
        from PySide6.QtGui import QStandardItemModel, QStandardItem
        from PySide6.QtWidgets import QHeaderView

        if not getattr(self, "info_table", None):
            return

        info = viewer.get_mesh_info() or {}
        nodes = info.get("nodes", 0)
        elems = info.get("elements", 0)
        rfields = info.get("result_fields", 0)
        per_types = sorted((info.get("element_types") or {}).items())

        headers = ["Nodes", "Elements", "Result Fields"]
        values  = [f"{nodes:,}", f"{elems:,}", f"{rfields}"]

        for etype, cnt in per_types:
            headers.append(etype)
            values.append(f"{cnt:,}")

        rstats = getattr(viewer, "visible_result_stats", lambda: None)() or \
                 getattr(viewer, "current_result_stats", lambda: None)()

        if rstats:
            headers += ["Active Result", "Component", "Applied To", "Mapped Count", "Min", "Max", "Mean", "Colormap"]
            values  += [
                rstats["result_name"],
                rstats["component"],
                rstats["target"],
                f"{rstats['count']:,}",
                f"{rstats['min']:.6g}",
                f"{rstats['max']:.6g}",
                f"{rstats['mean']:.6g}",
                rstats.get("colormap", ""),
            ]


        model = QStandardItemModel(1, len(headers), self.info_table)
        model.setHorizontalHeaderLabels(headers)
        for c, v in enumerate(values):
            model.setItem(0, c, QStandardItem(v))
        self.info_table.setModel(model)

        try:
            hdr = self.info_table.horizontalHeader()
            hdr.setSectionResizeMode(QHeaderView.ResizeToContents)
            hdr.setStretchLastSection(True)
        except Exception:
            pass

        if getattr(self, "info_label", None):
            self.info_label.setText(
                f"Points: {nodes:,}\n"
                f"Cells: {elems:,}\n"
                f"Result Fields: {rfields}"
            )

    # ---------------------------------------------------
    # Color range handlers (sync min/max with filter low/high)
    # ---------------------------------------------------
    def _on_auto_range(self):
        if not hasattr(self, 'left_view') or not self.left_view:
            return
        self.left_view.enable_auto_color_range()
        stats = self.left_view.visible_result_stats() or self.left_view.current_result_stats()
        if stats:
            vmin, vmax = float(stats['min']), float(stats['max'])
            if self.spin_min:
                self.spin_min.blockSignals(True); self.spin_min.setValue(vmin); self.spin_min.blockSignals(False)
            if self.spin_max:
                self.spin_max.blockSignals(True); self.spin_max.setValue(vmax); self.spin_max.blockSignals(False)

    def _on_manual_range_changed(self, *args):
        if not (hasattr(self, 'left_view') and self.left_view and self.spin_min and self.spin_max):
            return

        try:
            sender = getattr(self.parent, 'sender', lambda: None)()
        except Exception:
            sender = None

        vmin = float(self.spin_min.value())
        vmax = float(self.spin_max.value())
        if vmin > vmax:
            if sender is self.spin_min:
                vmax = vmin
                self.spin_max.blockSignals(True); self.spin_max.setValue(vmax); self.spin_max.blockSignals(False)
            else:
                vmin = vmax
                self.spin_min.blockSignals(True); self.spin_min.setValue(vmin); self.spin_min.blockSignals(False)

        mode = (self.filter_mode_combo.currentText() if self.filter_mode_combo else '').lower()
        uses_low  = mode in ('between', 'above')
        uses_high = mode in ('between', 'below')

        if uses_low and self.filter_low_spin and sender is self.spin_min:
            self.filter_low_spin.blockSignals(True); self.filter_low_spin.setValue(vmin); self.filter_low_spin.blockSignals(False)
        if uses_high and self.filter_high_spin and sender is self.spin_max:
            self.filter_high_spin.blockSignals(True); self.filter_high_spin.setValue(vmax); self.filter_high_spin.blockSignals(False)

        self.left_view.set_color_range(vmin, vmax, auto=False)
        if getattr(self, 'right_view', None) and self.right_container.isVisible():
            self.right_view.set_color_range(vmin, vmax, auto=False)
        try:
            self.left_plotter.render()
            if self.right_container.isVisible():
                self.right_plotter.render()
        except Exception:
            pass

    # ---------------------------------------------------
    # Filter handlers (explicit-bounds-first logic)
    # ---------------------------------------------------
    def _seed_filter_range_from_stats(self):
        if not (self.filter_low_spin and self.filter_high_spin):
            return
        stats = None
        if getattr(self, 'left_view', None):
            stats = self.left_view.visible_result_stats() or self.left_view.current_result_stats()
        if stats:
            lo, hi = float(stats['min']), float(stats['max'])
            self.filter_low_spin.blockSignals(True);  self.filter_low_spin.setValue(lo);  self.filter_low_spin.blockSignals(False)
            self.filter_high_spin.blockSignals(True); self.filter_high_spin.setValue(hi); self.filter_high_spin.blockSignals(False)

    def _apply_current_filter_to_view(self):
        """
        Apply Between/Above/Below range filters without clearing any active Safety mask.
        If no scalar is active yet, try to activate one.
        """
        mode = (self.filter_mode_combo.currentText() if self.filter_mode_combo else 'between').lower()

        # Safety handled elsewhere
        if mode == 'safety':
            self._apply_safety_filter_if_active()
            return

        lv = getattr(self, 'left_view', None)
        if lv is None:
            return  # viewers not ready yet

        # Make sure a scalar is active; otherwise thresholding does nothing.
        if not self._ensure_active_result_for_value_filter():
            lv.redraw_current()
            return

        lo = float(self.filter_low_spin.value())  if self.filter_low_spin  else None
        hi = float(self.filter_high_spin.value()) if self.filter_high_spin else None

        uses_low  = mode in ('between', 'above')
        uses_high = mode in ('between', 'below')
        if not uses_low:  lo = None
        if not uses_high: hi = None

        lv.set_filter(mode, lo, hi)
        try:
            lv.redraw_current()
        except Exception:
            pass

        # Sync color limits to visible stats
        vmin = vmax = None
        stats = lv.visible_result_stats()
        if uses_low  and lo is not None:  vmin = float(lo)
        elif stats:                       vmin = float(stats['min'])
        if uses_high and hi is not None:  vmax = float(hi)
        elif stats:                       vmax = float(stats['max'])

        if vmin is not None and getattr(self, 'spin_min', None):
            self.spin_min.blockSignals(True); self.spin_min.setValue(vmin); self.spin_min.blockSignals(False)
        if vmax is not None and getattr(self, 'spin_max', None):
            self.spin_max.blockSignals(True); self.spin_max.setValue(vmax); self.spin_max.blockSignals(False)

        try:
            if vmin is not None and vmax is not None:
                lv.set_color_range(vmin, vmax, auto=False)
            if getattr(self, 'left_plotter', None):
                self.left_plotter.render()
        except Exception:
            pass

    def _on_filter_mode_changed(self, text: str):
        mode = (text or '').lower()
        self._last_filter_mode_text = text or ""

        self._set_widget_enabled(self.filter_low_spin,  mode in ('between', 'above'))
        self._set_widget_enabled(self.filter_high_spin, mode in ('between', 'below'))

        safety_on = (mode == 'safety')
        self._set_widget_enabled(self.criteria1_combo, safety_on)
        self._set_widget_enabled(self.criteria2_combo, safety_on)
        self._set_widget_enabled(self.safety_spin,     safety_on)

        if safety_on:
            self._refresh_criteria_options()
            self._apply_safety_filter_if_active()
            return

        self._seed_filter_range_from_stats()
        self._apply_current_filter_to_view()

    def _on_filter_mode_activated(self, *args):
        """
        Called when the user picks an item in the filter-mode combo — even if it's the same one.
        - Re-selecting 'Between' resets low/high to the initial full range (your old behavior).
        - Re-selecting 'Safety' clears the element-ID mask and shows all elements again.
        """
        if not self.filter_mode_combo:
            return

        text = (self.filter_mode_combo.currentText() or "")
        cur  = text.lower()
        last = (self._last_filter_mode_text or "").lower()

        # Re-select 'Between' -> restore initial full range
        if cur == 'between' and last == 'between':
            key = self._get_current_result_key()
            if key and key in getattr(self, '_initial_filter_ranges', {}):
                lo, hi = self._initial_filter_ranges[key]
                if self.filter_low_spin:
                    self.filter_low_spin.blockSignals(True);  self.filter_low_spin.setValue(lo);  self.filter_low_spin.blockSignals(False)
                if self.filter_high_spin:
                    self.filter_high_spin.blockSignals(True); self.filter_high_spin.setValue(hi); self.filter_high_spin.blockSignals(False)
                self._apply_current_filter_to_view()
            self._last_filter_mode_text = text
            return

        # NEW: Re-select 'Safety' -> clear mask and show everything
        if cur == 'safety' and last == 'safety':
            self._reset_safety_to_show_all()
            # keep mode as 'Safety' but with no mask; user can select criteria again if they want
            self._last_filter_mode_text = text
            return

        # Default path (first time picking a mode or switching between modes)
        self._last_filter_mode_text = text
        # For Safety, _on_filter_mode_changed will call _apply_safety_filter_if_active.
        # For others, apply range filter as usual.
        if cur == 'safety':
            self._apply_safety_filter_if_active()
        else:
            self._apply_current_filter_to_view()


    def _on_filter_values_changed(self, *args):
        self._apply_current_filter_to_view()

    def _apply_filter_off(self):
        if getattr(self, 'left_view', None):
            self.left_view.set_filter('off', None, None)
            for meth in ('clear_boolean_mask','clear_visibility_mask','clear_custom_filters','clear_filter'):
                if hasattr(self.left_view, meth):
                    try: getattr(self.left_view, meth)()
                    except Exception: pass
        if getattr(self, 'right_view', None) and self.right_container.isVisible():
            self.right_view.set_filter('off', None, None)
            for meth in ('clear_boolean_mask','clear_visibility_mask','clear_custom_filters','clear_filter'):
                if hasattr(self.right_view, meth):
                    try: getattr(self.right_view, meth)()
                    except Exception: pass

    # ---------------------------------------------------
    # ==== SAFETY MODE: core logic =================================================
    def _refresh_criteria_options(self):
        """Build the union of static criteria + dynamic result names for the current model."""
        if not (self.criteria1_combo and self.criteria2_combo):
            return

        # Dynamic result names: collect unique set names available under the currently shown model
        self._dynamic_result_names = self._gather_dynamic_result_names_for_current_model()

        # Combine (real options only; 'Manual…' appended later)
        base_opts = sorted(set(list(self.static_criteria.keys()) + self._dynamic_result_names))
        self._criteria_all_options = base_opts

        def repopulate(combo: QComboBox, forbidden: Optional[str]=None):
            prev = combo.currentText()
            combo.blockSignals(True)
            combo.clear()
            allowed = [name for name in base_opts if (not forbidden or name != forbidden)]

            if not allowed:
                combo.addItem("(no criteria available)")
                combo.setEnabled(False)
            else:
                combo.setEnabled(True)
                for name in allowed:
                    combo.addItem(name)

            # Always append 'Manual…' at the end
            combo.addItem("Manual…")

            # try to restore previous selection
            if prev and (prev in allowed or prev == "Manual…"):
                idx = combo.findText(prev)
                if idx >= 0:
                    combo.setCurrentIndex(idx)
            else:
                combo.setCurrentIndex(0)
            combo.blockSignals(False)

        # Mutual exclusion (ignore 'Manual…' if it was selected)
        forbid1 = self.criteria2_combo.currentText()
        forbid2 = self.criteria1_combo.currentText()
        if forbid1 == "Manual…":
            forbid1 = None
        if forbid2 == "Manual…":
            forbid2 = None

        repopulate(self.criteria1_combo, forbidden=forbid1)
        repopulate(self.criteria2_combo, forbidden=forbid2)

        # If both ended up equal (and not 'Manual…'), adjust #2
        if self.criteria1_combo.isEnabled() and self.criteria2_combo.isEnabled():
            t1 = self.criteria1_combo.currentText()
            t2 = self.criteria2_combo.currentText()
            if t1 == t2 and t1 != "Manual…" and self.criteria2_combo.count() > 1:
                self.criteria2_combo.blockSignals(True)
                # pick the first different real option
                for i in range(self.criteria2_combo.count()):
                    ti = self.criteria2_combo.itemText(i)
                    if ti not in (t1, "(no criteria available)"):
                        self.criteria2_combo.setCurrentIndex(i)
                        break
                self.criteria2_combo.blockSignals(False)

        # Keep Manual… as last item for both
        self._append_manual_option_if_missing()

    def _on_criteria_changed(self, which: int):
        """Update the opposite combo so the selected item disappears there, then re-apply."""
        if not (self.criteria1_combo and self.criteria2_combo):
            return
        if not (self.criteria1_combo.isEnabled() and self.criteria2_combo.isEnabled()):
            return

        if which == 1:
            chosen = self.criteria1_combo.currentText()
            self._rebuild_combo_excluding(self.criteria2_combo, chosen)
        else:
            chosen = self.criteria2_combo.currentText()
            self._rebuild_combo_excluding(self.criteria1_combo, chosen)

        # If both equal after rebuild (e.g., only one option), try to shift #2.
        if self.criteria1_combo.currentText() == self.criteria2_combo.currentText() and self.criteria2_combo.count() > 1:
            self.criteria2_combo.blockSignals(True)
            self.criteria2_combo.setCurrentIndex(1)
            self.criteria2_combo.blockSignals(False)

        self._apply_safety_filter_if_active()

    def _rebuild_combo_excluding(self, combo: QComboBox, forbidden: Optional[str]):
        cur = combo.currentText()
        combo.blockSignals(True)
        combo.clear()

        # Use the last-built real options; then append Manual…
        allowed = [name for name in self._criteria_all_options if (not forbidden or name != forbidden)]
        if not allowed:
            combo.addItem("(no criteria available)")
            combo.setEnabled(False)
        else:
            combo.setEnabled(True)
            for name in allowed:
                combo.addItem(name)

        combo.addItem("Manual…")

        # try to keep previous if still valid
        if cur and (cur in allowed or cur == "Manual…"):
            idx = combo.findText(cur)
            if idx >= 0:
                combo.setCurrentIndex(idx)
        else:
            combo.setCurrentIndex(0)
        combo.blockSignals(False)

    # --- in class ModelVisualizer -------------------------------------------------
    def _apply_safety_filter_if_active(self):
        """Apply 0 < C1/C2 < SF and keep that element-ID mask in the viewer."""
        if (self.filter_mode_combo is None) or (self.filter_mode_combo.currentText().lower() != 'safety'):
            return
        lv = getattr(self, 'left_view', None)
        if lv is None or getattr(lv, 'mesh', None) is None:
            return

        if not (self.criteria1_combo and self.criteria2_combo and self.safety_spin):
            return

        name1 = (self.criteria1_combo.currentText() or "").strip()
        name2 = (self.criteria2_combo.currentText() or "").strip()
        if (not name1) or (not name2) or "(no criteria" in name1 or "(no criteria" in name2:
            return
        if name1 == "Manual…" or name2 == "Manual…":
            return

        # Convert Manual/static picks to constants; dynamic names stay as names
        const1 = const2 = None
        if hasattr(self, 'static_criteria') and name1 in self.static_criteria:
            a = np.asarray(self.static_criteria[name1]).ravel()
            const1 = float(a[0]) if a.size else None
            name1 = None
        if hasattr(self, 'static_criteria') and name2 in self.static_criteria:
            a = np.asarray(self.static_criteria[name2]).ravel()
            const2 = float(a[0]) if a.size else None
            name2 = None

        # Ensure ResultData includes any dynamic fields we need
        need = [n for n in (name1, name2) if n]
        if need:
            it = self._current_selection()
            while it and it.data(0, self.ROLE_KIND) != 'model':
                it = it.parent()
            entry = None
            if it:
                entry = self.repo.models.get(it.data(0, self.ROLE_KEY))
            elif len(self.repo.models) == 1:
                entry = next(iter(self.repo.models.values()))

            def rd_has_all(rd, names):
                try:
                    return all(n in set(rd.names()) for n in names)
                except Exception:
                    return False

            if entry:
                ok = bool(lv.results and rd_has_all(lv.results, need))
                if not ok:
                    for rd in entry.results.values():
                        if rd_has_all(rd, need):
                            lv.set_results(rd)
                            break
                    else:
                        self._status("Safety: selected criteria are not in the same results file.")
                        return

        # Apply mask; color by C2 if dynamic (else by C1 if dynamic)
        sf = float(self.safety_spin.value())
        color_by = name2 if name2 else (name1 if name1 else None)

        lv.apply_ratio_safety_filter(
            c1_name=name1,
            c2_name=name2,
            safety_factor=sf,
            c1_comp=0,
            c2_comp=0,
            c1_constant=const1,
            c2_constant=const2,
            aggregate="mean",
            color_by=color_by,
            color_comp=0,
        )

        # Refresh UI
        try:
            self._refresh_visible_tables(lv.visible_merged(), lv.visible_info())
            self._update_info_widgets(lv)
            if getattr(self, 'left_plotter', None):
                self.left_plotter.render()
        except Exception:
            pass


    # ---- SAFETY: data access plumbing -------------------------------------
    def _gather_dynamic_result_names_for_current_model(self) -> List[str]:
        names: List[str] = []
        it = self._current_selection()
        if it and it.data(0, self.ROLE_KIND) in ('model', 'result-file', 'result'):
            while it and it.data(0, self.ROLE_KIND) != 'model':
                it = it.parent()
        if not it and len(self.repo.models) == 1:
            m = next(iter(self.repo.models.values()))
            for fpath, rd in m.results.items():
                try:
                    names.extend(list(rd.names()))
                except Exception:
                    pass
            return sorted(set(names))
        if not it:
            return []

        model_name = it.data(0, self.ROLE_KEY)
        entry = self.repo.models.get(model_name)
        if not entry:
            return []

        for fpath, rd in entry.results.items():
            try:
                names.extend(list(rd.names()))
            except Exception:
                pass
        return sorted(set(names))

    def _fetch_criterion_array(self, name: str) -> Optional[np.ndarray]:
        # Static first
        if name in self.static_criteria:
            return self.static_criteria[name]

        # Dynamic: search under current model
        it = self._current_selection()
        if it and it.data(0, self.ROLE_KIND) in ('model', 'result-file', 'result'):
            while it and it.data(0, self.ROLE_KIND) != 'model':
                it = it.parent()
        entry = None
        if it:
            entry = self.repo.models.get(it.data(0, self.ROLE_KEY))
        elif len(self.repo.models) == 1:
            entry = next(iter(self.repo.models.values()))
        if entry is None:
            return None

        for fpath, rd in entry.results.items():
            try:
                if hasattr(rd, 'get_array'):
                    arr = rd.get_array(name)
                    if arr is not None and not callable(arr):
                        return np.asarray(arr)
                rs = getattr(rd, 'result_sets', None)
                if isinstance(rs, dict) and name in rs:
                    candidate = rs[name]
                    if hasattr(candidate, 'values') and not callable(candidate.values):
                        return np.asarray(candidate.values)
                    if hasattr(candidate, 'cell_data') and isinstance(candidate.cell_data, dict):
                        for k in (name, 'values', 'data'):
                            if k in candidate.cell_data and not callable(candidate.cell_data[k]):
                                return np.asarray(candidate.cell_data[k])
                        if len(candidate.cell_data):
                            val = next(iter(candidate.cell_data.values()))
                            if not callable(val):
                                return np.asarray(val)
                if hasattr(rd, 'array_for'):
                    try:
                        arr = rd.array_for(name, on='cells')
                        if arr is not None and not callable(arr):
                            return np.asarray(arr)
                    except Exception:
                        pass
            except Exception:
                pass
        return None

    def _safe_float_array(self, arr_like) -> np.ndarray:
        if arr_like is None:
            raise ValueError("empty array")
        if callable(arr_like):
            raise TypeError("got callable instead of array")
        arr = np.asarray(arr_like)
        if arr.dtype == object:
            flat = []
            for x in arr.ravel():
                if callable(x):
                    raise TypeError("callable element in array")
                flat.append(float(x))
            return np.asarray(flat, dtype=float)
        return arr.astype(float, copy=False).ravel()

    def _map_field_to_cells_if_needed(self, arr: np.ndarray) -> Optional[np.ndarray]:
        try:
            vm = getattr(self, 'left_view', None)
            if vm and hasattr(vm, 'point_to_cell'):
                return np.asarray(vm.point_to_cell(arr))
            mesh = getattr(self, 'left_view', None).visible_merged() if hasattr(self, 'left_view') else None
            if mesh is not None and hasattr(mesh, 'point_data') and hasattr(mesh, 'cell_data'):
                pass
        except Exception:
            pass
        return None

    def _apply_visibility_mask(self, mask: np.ndarray):
        if not hasattr(self, 'left_view') or self.left_view is None:
            return
        tried = False
        for meth in ('apply_boolean_mask', 'set_visibility_mask', 'filter_by_mask', 'set_custom_mask'):
            if hasattr(self.left_view, meth):
                tried = True
                try:
                    getattr(self.left_view, meth)(mask)
                    return
                except Exception:
                    pass
        if not tried:
            for meth in ('show_elements_where', 'keep_cells_where'):
                if hasattr(self.left_view, meth):
                    try:
                        idx = np.where(mask)[0].astype(int)
                        getattr(self.left_view, meth)(idx)
                        return
                    except Exception:
                        pass
        self._status("Safety: viewer does not expose a visibility-mask API; implement _apply_visibility_mask to integrate.")

    # --- NEW: keep 'Manual…' as last option in both combos ------------------
    def _append_manual_option_if_missing(self):
        for combo in (self.criteria1_combo, self.criteria2_combo):
            if combo and combo.count() >= 0:
                if combo.findText("Manual…") < 0:
                    combo.addItem("Manual…")
                # ensure it is last
                idx = combo.findText("Manual…")
                if idx >= 0 and idx != combo.count() - 1:
                    texts = [combo.itemText(i) for i in range(combo.count()) if i != idx]
                    combo.blockSignals(True)
                    combo.clear()
                    for t in texts:
                        combo.addItem(t)
                    combo.addItem("Manual…")
                    combo.blockSignals(False)

    # --- NEW: open dialog and create static array when "Manual…" picked -----
    def _on_criteria_manual_guard(self, which: int, text: str):
        if text != "Manual…":
            return
        dlg = ManualCriterionDialog(getattr(self, 'parent', None))
        if dlg.exec() != QDialog.Accepted or not dlg.user_name:
            combo = self.criteria1_combo if which == 1 else self.criteria2_combo
            if combo and combo.count() > 1:
                combo.blockSignals(True)
                combo.setCurrentIndex(0)
                combo.blockSignals(False)
            return

        new_name = f"Manual:{dlg.user_name}"

        # How many cells?
        n_cells = 0
        try:
            vis = self.left_view.visible_merged()
            n_cells = int(getattr(vis, 'n_cells', 0) or 0)
            if n_cells <= 0 and getattr(self, 'left_view', None) and getattr(self.left_view, 'mesh', None):
                n_cells = int(getattr(self.left_view.mesh, 'n_cells', 0) or 0)
        except Exception:
            pass

        if n_cells <= 0:
            self._status("Manual criterion: no active mesh to size the array.")
            combo = self.criteria1_combo if which == 1 else self.criteria2_combo
            if combo and combo.count() > 1:
                combo.blockSignals(True)
                combo.setCurrentIndex(0)
                combo.blockSignals(False)
            return

        arr = np.full(n_cells, float(dlg.static_value), dtype=float)
        self.register_static_criterion(new_name, arr)

        # Refresh options and keep Manual… last
        self._refresh_criteria_options()
        self._append_manual_option_if_missing()

        # Select the newly created option on the picked combo
        combo = self.criteria1_combo if which == 1 else self.criteria2_combo
        if combo:
            combo.blockSignals(True)
            idx = combo.findText(new_name)
            if idx >= 0:
                combo.setCurrentIndex(idx)
            combo.blockSignals(False)

        self._apply_safety_filter_if_active()
    # =============================================================================

    # ---------------------------------------------------
    # Misc helpers
    # ---------------------------------------------------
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

    def _status(self, msg: str):
        if hasattr(self.parent, 'statusBar') and callable(getattr(self.parent, 'statusBar')):
            try:
                self.parent.statusBar().showMessage(msg, 5000)
            except Exception:
                pass

    def _apply_default_camera(self):
        try:
            self.left_plotter.view_isometric()
            self.left_plotter.reset_camera_clipping_range()
            if hasattr(self, "left_view"):
                self.left_view.camera_state = self.left_plotter.camera_position

            if getattr(self, "right_container", None) and self.right_container.isVisible():
                self.right_plotter.view_isometric()
                self.right_plotter.reset_camera_clipping_range()
                if hasattr(self, "right_view"):
                    self.right_view.camera_state = self.right_plotter.camera_position

            try:
                self.left_plotter.enable_trackball_style()
                self.right_plotter.enable_trackball_style()
            except Exception:
                pass
            getattr(self.left_plotter, 'interactor', self.left_plotter).setFocus()
            self.left_plotter.render()
            if self.right_container.isVisible():
                self.right_plotter.render()
        except Exception:
            pass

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
                    view.set_selection_node(mode)
                    if mode == "No Selection":
                        view._clear_highlight(clear_selections=True, render_after=True)
                except Exception as e:
                    print(f"Error setting selection mode for view: {e}")
        self._status(f"Selection mode changed to: {mode}")
