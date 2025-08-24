import sys
import re
import h5py
from pathlib import Path
from typing import Dict, List, Tuple, Optional, Any
import traceback

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QVBoxLayout, QHBoxLayout,
    QPushButton, QFileDialog, QWidget, QTextEdit, QSplitter,
    QLabel, QMessageBox, QGroupBox, QCheckBox, QComboBox, QFormLayout
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

import numpy as np
import pyvista as pv
from pyvistaqt import QtInteractor


# ------------------------- Result handling -------------------------

class ResultData:
    """Class to store and manage result data from HDF5 files"""
    def __init__(self):
        self.result_sets: Dict[str, Dict] = {}  # result_name -> {node_ids, values, components}
        self.current_result: Optional[str] = None

    def add_result_set(self, name: str, node_ids: List[int], values: np.ndarray, components: List[str]):
        self.result_sets[name] = {
            'node_ids': np.array(node_ids, dtype=int),
            'values': np.asarray(values),
            'components': list(components)
        }

    def get_result_names(self) -> List[str]:
        return list(self.result_sets.keys())

    def get_result_data(self, result_name: str, component_index: int = 0):
        if result_name not in self.result_sets:
            return None, None
        result_set = self.result_sets[result_name]
        node_ids = result_set['node_ids']
        values = result_set['values']
        if values.ndim == 1:
            return node_ids, values
        # vector/tensor components
        if 0 <= component_index < values.shape[1]:
            return node_ids, values[:, component_index]
        return node_ids, values[:, 0]

    def get_components(self, result_name: str) -> List[str]:
        if result_name not in self.result_sets:
            return []
        return self.result_sets[result_name]['components']


class HDF5ResultParser:
    """Parser for HDF5 result files"""

    @staticmethod
    def parse_file(file_path: str) -> ResultData:
        result_data = ResultData()
        try:
            with h5py.File(file_path, 'r') as f:
                print(f"Parsing HDF5 file: {file_path}")
                HDF5ResultParser._parse_hdf5_group(f, result_data, "", 0)
        except Exception as e:
            raise Exception(f"Error parsing HDF5 file: {str(e)}")
        return result_data

    @staticmethod
    def _parse_hdf5_group(group, result_data: ResultData, path: str, depth: int):
        indent = "  " * depth
        print(f"{indent}Exploring group: {path or '/'}")
        for key in group.keys():
            item = group[key]
            current_path = f"{path}/{key}" if path else key
            if isinstance(item, h5py.Group):
                print(f"{indent}  Found group: {key}")
                # Show attrs (useful for debugging)
                for attr_name, attr_value in item.attrs.items():
                    print(f"{indent}    Attr: {attr_name} = {attr_value!r}")
                # Skip XYDATA types
                item_type = item.attrs.get('type', b'')
                if isinstance(item_type, bytes):
                    item_type = item_type.decode(errors='ignore')
                if item_type == 'XYDATA':
                    print(f"{indent}    Skipping XYDATA group")
                    continue

                has_rowdes = 'RowDes' in item
                column_keys = [k for k in item.keys() if k.startswith('Column')]
                print(f"{indent}    Has RowDes: {has_rowdes}, Columns: {len(column_keys)}")

                if has_rowdes and column_keys:
                    HDF5ResultParser._extract_result_from_group(item, result_data, current_path)
                else:
                    HDF5ResultParser._parse_hdf5_group(item, result_data, current_path, depth + 1)
            else:
                try:
                    shape = item.shape
                except Exception:
                    shape = 'N/A'
                print(f"{indent}  Found dataset: {key} (shape: {shape})")

    @staticmethod
    def _extract_result_from_group(group, result_data: ResultData, result_name: str):
        try:
            print(f"    Extracting results from: {result_name}")
            row_des = group['RowDes'][:]
            if row_des.ndim > 1:
                node_ids = row_des[:, 0].astype(int)
            else:
                node_ids = row_des.astype(int)

            column_keys = [k for k in group.keys() if k.startswith('Column')]
            column_keys.sort(key=lambda x: int(re.sub(r'\D+', '', x) or '0'))
            if not column_keys:
                print("      No Column* datasets found; skipping.")
                return

            cols = []
            for col_name in column_keys:
                arr = group[col_name][:]
                # If 2D and second dim==1, squeeze; if larger, flatten rowwise
                if arr.ndim > 1:
                    if arr.shape[1] == 1:
                        arr = arr[:, 0]
                    else:
                        arr = arr.reshape(-1)
                cols.append(np.asarray(arr))

            # align lengths
            minlen = min(len(node_ids), *(len(c) for c in cols))
            node_ids = node_ids[:minlen]
            cols = [c[:minlen] for c in cols]

            if len(cols) == 1:
                values = cols[0]
                components = ['Magnitude']
            else:
                values = np.column_stack(cols)
                components = HDF5ResultParser._guess_component_names(result_name, values.shape[1])

            clean_name = result_name.strip('/').replace('/', '_') or "Result"
            # try to add (Step N)
            parts = clean_name.split('_')
            step_suffix = next((p for p in reversed(parts) if p.isdigit()), None)
            if step_suffix:
                clean_name = clean_name.replace(f"_{step_suffix}", f" (Step {step_suffix})")

            result_data.add_result_set(clean_name, node_ids.tolist(), values, components)
            print(f"      ✓ Added result: {clean_name} | nodes={len(node_ids)}, comps={len(components)}")
        except Exception as e:
            print(f"      ✗ Error extracting result from {result_name}: {e}")
            traceback.print_exc()

    @staticmethod
    def _guess_component_names(result_name: str, num_components: int) -> List[str]:
        name_lower = result_name.lower()
        if 'stress' in name_lower:
            if num_components == 6:
                return ['σx', 'σy', 'σz', 'τxy', 'τyz', 'τxz']
            if num_components == 3:
                return ['σx', 'σy', 'σz']
            if num_components == 1:
                return ['von Mises']
        if 'strain' in name_lower:
            if num_components == 6:
                return ['εx', 'εy', 'εz', 'γxy', 'γyz', 'γxz']
            if num_components == 3:
                return ['εx', 'εy', 'εz']
        if 'displacement' in name_lower or 'disp' in name_lower:
            if num_components == 3:
                return ['Ux', 'Uy', 'Uz']
            if num_components == 1:
                return ['|U|']
        if 'velocity' in name_lower or 'vel' in name_lower:
            if num_components == 3:
                return ['Vx', 'Vy', 'Vz']
        return [f'Component {i+1}' for i in range(num_components)]


# ------------------------- Mesh & .dat parsing -------------------------

class MeshData:
    """Class to store and manage mesh data"""
    def __init__(self):
        self.nodes: Dict[int, Tuple[float, float, float]] = {}
        self.elements: Dict[str, Dict[int, List[int]]] = {}

    def add_node(self, node_id: int, x: float, y: float, z: float):
        self.nodes[node_id] = (x, y, z)

    def add_element(self, element_type: str, element_id: int, node_ids: List[int]):
        if element_type not in self.elements:
            self.elements[element_type] = {}
        self.elements[element_type][element_id] = node_ids

    def get_stats(self) -> str:
        stats = f"Nodes: {len(self.nodes)}\n"
        for elem_type, elements in self.elements.items():
            stats += f"{elem_type} Elements: {len(elements)}\n"
        return stats


class DatFileParser:
    """Parser for .dat files with mesh data"""
    @staticmethod
    def parse_file(file_path: str) -> MeshData:
        mesh_data = MeshData()
        try:
            with open(file_path, 'r') as file:
                content = file.read()
            DatFileParser._parse_coordinates(content, mesh_data)
            DatFileParser._parse_elements(content, mesh_data)
        except Exception as e:
            raise Exception(f"Error parsing file: {str(e)}")
        return mesh_data

    @staticmethod
    def _parse_coordinates(content: str, mesh_data: MeshData):
        coor_pattern = r'\$COOR\s*\n(.*?)(?=\$|\Z)'
        coor_match = re.search(coor_pattern, content, re.DOTALL | re.IGNORECASE)
        if not coor_match:
            return
        coor_section = coor_match.group(1)
        coord_pattern = r'^\s*(\d+)\s+([-+]?\d*\.?\d+(?:[Ee][-+]?\d+)?)\s+([-+]?\d*\.?\d+(?:[Ee][-+]?\d+)?)\s+([-+]?\d*\.?\d+(?:[Ee][-+]?\d+)?)\s*$'
        for line in coor_section.strip().splitlines():
            m = re.match(coord_pattern, line.strip())
            if not m:
                continue
            node_id = int(m.group(1))
            x = float(m.group(2)); y = float(m.group(3)); z = float(m.group(4))
            mesh_data.add_node(node_id, x, y, z)

    @staticmethod
    def _parse_elements(content: str, mesh_data: MeshData):
        element_pattern = r'\$ELEMENT\s+TYPE\s*=\s*([A-Za-z0-9_]+).*?\n(.*?)(?=\$|\Z)'
        for match in re.finditer(element_pattern, content, re.DOTALL | re.IGNORECASE):
            element_type = match.group(1).strip()
            section = match.group(2)
            DatFileParser._parse_element_section(section, element_type, mesh_data)

    @staticmethod
    def _parse_element_section(section: str, element_type: str, mesh_data: MeshData):
        lines = [ln.rstrip() for ln in section.strip().splitlines() if ln.strip()]
        current_element_id = None
        current_nodes: List[int] = []
        for line in lines:
            if line.lstrip().startswith('&'):
                # continuation
                ids = [int(t) for t in line.lstrip()[1:].split() if t.isdigit()]
                current_nodes.extend(ids)
                continue
            # store previous
            if current_element_id is not None and current_nodes:
                mesh_data.add_element(element_type, current_element_id, current_nodes)
            parts = line.split()
            if parts and parts[0].isdigit():
                current_element_id = int(parts[0])
                current_nodes = [int(t) for t in parts[1:] if t.isdigit()]
        # last one
        if current_element_id is not None and current_nodes:
            mesh_data.add_element(element_type, current_element_id, current_nodes)


# ------------------------- Visualization -------------------------

class MeshVisualizer:
    """Class to handle mesh visualization with PyVista"""
    def __init__(self, plotter: pv.Plotter):
        self.plotter = plotter
        self.mesh_data: Optional[MeshData] = None
        self.result_data: Optional[ResultData] = None

    def set_result_data(self, result_data: ResultData):
        self.result_data = result_data

    def visualize_mesh(
        self,
        mesh_data: MeshData,
        show_edges: bool = True,
        wireframe: bool = False,
        show_internal: bool = False,
        clip_mesh: bool = False,
        show_individual: bool = False,
        show_nodes: bool = False,
        solid_edges: bool = True,
        show_results: bool = False,
        result_name: str = "",
        component_index: int = 0,
    ):
        self.mesh_data = mesh_data
        self.plotter.clear()
        if not mesh_data.nodes:
            return

        if show_nodes:
            self._add_nodes_to_plot(mesh_data.nodes)

        for element_type, elements in mesh_data.elements.items():
            if not elements:
                continue
            try:
                if show_individual:
                    self._visualize_individual_elements(
                        element_type, elements, mesh_data.nodes,
                        show_edges, wireframe, solid_edges
                    )
                else:
                    pv_mesh = self._create_pyvista_mesh(element_type, elements, mesh_data.nodes)
                    if pv_mesh is not None:
                        self._visualize_unified_mesh(
                            pv_mesh, element_type, len(elements),
                            show_edges, wireframe, show_internal, clip_mesh, solid_edges,
                            show_results, result_name, component_index
                        )
            except Exception as e:
                print(f"Error visualizing {element_type}: {e}")
                traceback.print_exc()

        self.plotter.add_axes()
        self.plotter.reset_camera()

    def _add_nodes_to_plot(self, nodes: Dict[int, Tuple[float, float, float]]):
        if not nodes:
            return
        points = np.array(list(nodes.values()), dtype=float)
        cloud = pv.PolyData(points)
        self.plotter.add_mesh(
            cloud,
            color='red',
            point_size=8,
            render_points_as_spheres=True,
            label="Nodes"
        )

    def _visualize_unified_mesh(
        self, pv_mesh, element_type, num_elements,
        show_edges, wireframe, show_internal, clip_mesh, solid_edges,
        show_results, result_name, component_index
    ):
        mesh_to_plot = pv_mesh
        if clip_mesh:
            center = pv_mesh.center
            mesh_to_plot = pv_mesh.clip(normal=[1, 0, 0], origin=center)

        scalars = None
        preference = 'point'
        if show_results and self.result_data and result_name:
            mapped = self._map_results_to_mesh(pv_mesh, result_name, component_index)
            if mapped is not None:
                scalars, preference = mapped

        # attach data in the right place
        if scalars is not None:
            if preference == 'cell':
                mesh_to_plot.cell_data['results'] = scalars
            else:
                mesh_to_plot.point_data['results'] = scalars

        kwargs_common = dict(
            show_edges=True if solid_edges else show_edges,
            edge_color='black',
            line_width=1.5 if solid_edges else 1.0,
            opacity=1.0 if solid_edges else 0.8,
            smooth_shading=True if solid_edges else False,
            label=f"{element_type} ({num_elements})" + (f" - {result_name}" if scalars is not None else "")
        )

        if scalars is not None:
            self.plotter.add_mesh(
                mesh_to_plot,
                scalars='results',
                preference=preference,  # <-- critical
                show_scalar_bar=True,
                **kwargs_common
            )
        else:
            self.plotter.add_mesh(
                mesh_to_plot,
                color='peru' if solid_edges else 'lightblue',
                **kwargs_common
            )

        if show_internal:
            edges = pv_mesh.extract_all_edges()
            self.plotter.add_mesh(edges, color='black', line_width=0.5, opacity=0.25,
                                label=f"{element_type} Internal Edges")


    def _map_results_to_mesh(self, pv_mesh, result_name: str, component_index: int):
        """Return (scalars, preference) where preference is 'point' or 'cell'."""
        if not self.result_data or not self.mesh_data:
            return None

        ids, values = self.result_data.get_result_data(result_name, component_index)
        if ids is None or values is None:
            print(f"No result data for {result_name} comp {component_index}")
            return None

        ids = np.asarray(ids, dtype=int)
        val = np.asarray(values).astype(float)

        # Build lookup
        res_map = dict(zip(ids, val))

        # Obtain orders stored with the mesh
        node_order = pv_mesh.field_data.get('node_id_order', None)
        elem_order = pv_mesh.field_data.get('element_id_order', None)

        node_hits = 0
        elem_hits = 0
        node_set = set(node_order.ravel().astype(int)) if node_order is not None else set()
        elem_set = set(elem_order.ravel().astype(int)) if elem_order is not None else set()

        if node_set:
            node_hits = sum(1 for k in ids if k in node_set)
        if elem_set:
            elem_hits = sum(1 for k in ids if k in elem_set)

        target = 'point' if node_hits >= elem_hits else 'cell'
        print(f"  Detected target for '{result_name}': {target} (node_hits={node_hits}, elem_hits={elem_hits})")

        if target == 'point':
            if node_order is None:
                print("Warning: node_id_order missing; mapping may be off.")
                npts = pv_mesh.n_points
                node_order = np.arange(npts, dtype=int)
            order = node_order.ravel().astype(int).tolist()
            scalars = np.zeros(len(order), dtype=float)
            mapped = 0
            for i, nid in enumerate(order):
                if nid in res_map:
                    scalars[i] = float(res_map[nid])
                    mapped += 1
            print(f"  mapped {mapped}/{len(order)} point values")
            return scalars, 'point'

        # cell (element) mapping
        if elem_order is None:
            print("Warning: element_id_order missing; cannot map cell data.")
            return None
        order = elem_order.ravel().astype(int).tolist()
        scalars = np.zeros(len(order), dtype=float)
        mapped = 0
        for i, eid in enumerate(order):
            if eid in res_map:
                scalars[i] = float(res_map[eid])
                mapped += 1
        print(f"  mapped {mapped}/{len(order)} cell values")
        return scalars, 'cell'


    def _visualize_individual_elements(self, element_type, elements, nodes, show_edges, wireframe, solid_edges):
        colors = ['red', 'green', 'blue', 'yellow', 'magenta', 'cyan', 'orange', 'purple',
                  'pink', 'brown', 'gray', 'olive', 'navy', 'teal', 'lime', 'maroon']
        max_elements_to_show = 100
        for idx, (elem_id, node_list) in enumerate(list(elements.items())[:max_elements_to_show]):
            try:
                single_mesh = self._create_single_element_mesh(element_type, node_list, nodes)
                if single_mesh is None:
                    continue
                color = colors[idx % len(colors)]
                # Slight shrink for better separation
                shrunk = single_mesh.scale(0.9, single_mesh.center)
                if solid_edges:
                    self.plotter.add_mesh(shrunk, color=color, show_edges=True, edge_color='black',
                                          line_width=1.0, opacity=1.0, smooth_shading=True)
                elif wireframe:
                    self.plotter.add_mesh(shrunk, style='wireframe', color=color, line_width=2, opacity=0.8)
                else:
                    self.plotter.add_mesh(shrunk, show_edges=show_edges, color=color, opacity=0.7,
                                          edge_color='black', line_width=1)
            except Exception as e:
                print(f"Error creating individual element {elem_id}: {e}")

    @staticmethod
    def _vtk_cell_type(element_type: str, num_nodes: int):
        et = (element_type or "").upper()
        direct_map = {
            'HEXE8': pv.CellType.HEXAHEDRON,
            'HEX8': pv.CellType.HEXAHEDRON,
            'HEXA8': pv.CellType.HEXAHEDRON,
            'C3D8': pv.CellType.HEXAHEDRON,
            'TET4': pv.CellType.TETRA,
            'C3D4': pv.CellType.TETRA,
            'PENTA6': pv.CellType.WEDGE,
            'WEDGE6': pv.CellType.WEDGE,
            'C3D6': pv.CellType.WEDGE,
            'PYRAM5': pv.CellType.PYRAMID,
            'PYRAMID5': pv.CellType.PYRAMID,
            'C3D5': pv.CellType.PYRAMID,
            'QUAD4': pv.CellType.QUAD,
            'S4': pv.CellType.QUAD,
            'TRI3': pv.CellType.TRIANGLE,
            'S3': pv.CellType.TRIANGLE,
            'LINE2': pv.CellType.LINE,
            'BAR2': pv.CellType.LINE,
            'B31': pv.CellType.LINE,
        }
        if et in direct_map:
            return direct_map[et]
        # Fallback by node count
        if num_nodes == 8: return pv.CellType.HEXAHEDRON
        if num_nodes == 6: return pv.CellType.WEDGE
        if num_nodes == 5: return pv.CellType.PYRAMID
        if num_nodes == 4: return pv.CellType.TETRA
        if num_nodes == 3: return pv.CellType.TRIANGLE
        if num_nodes == 2: return pv.CellType.LINE
        return None

    def _create_single_element_mesh(
        self, element_type: str, node_list: List[int],
        nodes: Dict[int, Tuple[float, float, float]]
    ) -> Optional[pv.UnstructuredGrid]:
        """Create a PyVista mesh for a single element"""
        if not node_list:
            return None
        vtk_type = self._vtk_cell_type(element_type, len(node_list))
        if vtk_type is None:
            print(f"Warning: Unknown element type {element_type} with {len(node_list)} nodes")
            return None

        # Build points for just this element
        points = np.zeros((len(node_list), 3), dtype=float)
        for i, nid in enumerate(node_list):
            if nid not in nodes:
                print(f"Warning: Node {nid} missing for element; skipping")
                return None
            points[i] = nodes[nid]

        # single cell connectivity: [n, 0,1,...]
        cells = np.array([len(node_list), *range(len(node_list))], dtype=np.int64)
        cell_types = np.array([vtk_type], dtype=np.uint8)
        mesh = pv.UnstructuredGrid(cells, cell_types, points)
        # Store node id order for mapping (optional but consistent)
        mesh.field_data['node_id_order'] = np.array(node_list, dtype=np.int64)
        return mesh

    def _create_pyvista_mesh(
        self, element_type: str, elements: Dict[int, List[int]],
        nodes: Dict[int, Tuple[float, float, float]]
    ) -> Optional[pv.UnstructuredGrid]:
        if not elements:
            return None

        # Unique node IDs used by THIS element type (deterministic order)
        used_node_ids = set()
        for node_list in elements.values():
            used_node_ids.update(node_list)
        order_ids = sorted(used_node_ids)

        node_mapping = {nid: i for i, nid in enumerate(order_ids)}
        points = np.zeros((len(order_ids), 3), dtype=float)
        for nid, i in node_mapping.items():
            points[i] = nodes.get(nid, (0.0, 0.0, 0.0))

        # VTK cell type from first element
        sample_nodes = next(iter(elements.values()))
        vtk_type = self._vtk_cell_type(element_type, len(sample_nodes))
        if vtk_type is None:
            print(f"Warning: Unknown element type {element_type} with {len(sample_nodes)} nodes")
            return None

        # Sort element IDs for deterministic cell order
        elem_ids_sorted = sorted(elements.keys())

        cells_list: List[int] = []
        cell_types_list: List[int] = []
        for elem_id in elem_ids_sorted:
            node_list = elements[elem_id]
            try:
                local_ids = [node_mapping[nid] for nid in node_list]
            except KeyError as e:
                print(f"Warning: Node {e} missing for element {elem_id}")
                continue
            cells_list.append(len(local_ids))
            cells_list.extend(local_ids)
            cell_types_list.append(vtk_type)

        if not cell_types_list:
            return None

        cells = np.asarray(cells_list, dtype=np.int64)
        cell_types = np.asarray(cell_types_list, dtype=np.uint8)
        mesh = pv.UnstructuredGrid(cells, cell_types, points)

        # Save the exact orders for mapping later
        mesh.field_data['node_id_order'] = np.array(order_ids, dtype=np.int64)
        mesh.field_data['element_id_order'] = np.array(elem_ids_sorted, dtype=np.int64)
        return mesh



# ------------------------- UI -------------------------

class MainWindow(QMainWindow):
    """Main application window"""
    def __init__(self):
        super().__init__()
        self.mesh_data: Optional[MeshData] = None
        self.result_data: Optional[ResultData] = None
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("Mesh Visualization Tool with Results")
        self.setGeometry(100, 100, 1600, 900)

        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QHBoxLayout(central)
        splitter = QSplitter(Qt.Horizontal)
        main_layout.addWidget(splitter)

        left_panel = self._create_left_panel()
        splitter.addWidget(left_panel)

        right_panel = self._create_right_panel()
        splitter.addWidget(right_panel)

        splitter.setSizes([450, 1150])
        self.statusBar().showMessage("Ready")

    def _create_left_panel(self) -> QWidget:
        panel = QWidget()
        layout = QVBoxLayout(panel)

        file_group = QGroupBox("File Operations")
        file_layout = QVBoxLayout(file_group)
        self.load_button = QPushButton("Load .dat File")
        self.load_button.clicked.connect(self.load_dat_file)
        file_layout.addWidget(self.load_button)
        self.load_results_button = QPushButton("Load HDF5 Results")
        self.load_results_button.clicked.connect(self.load_hdf5_file)
        file_layout.addWidget(self.load_results_button)
        layout.addWidget(file_group)

        info_group = QGroupBox("Mesh Information")
        info_layout = QVBoxLayout(info_group)
        self.info_text = QTextEdit()
        self.info_text.setReadOnly(True)
        self.info_text.setMaximumHeight(120)
        self.info_text.setFont(QFont("Courier", 9))
        info_layout.addWidget(self.info_text)
        layout.addWidget(info_group)

        results_group = QGroupBox("Results Visualization")
        results_layout = QFormLayout(results_group)
        self.show_results_cb = QCheckBox("Show Results")
        self.show_results_cb.setChecked(False)
        self.show_results_cb.toggled.connect(self.update_visualization)
        results_layout.addRow(self.show_results_cb)

        self.result_combo = QComboBox()
        self.result_combo.setMinimumWidth(200)
        self.result_combo.currentTextChanged.connect(self.on_result_changed)
        results_layout.addRow("Result Set:", self.result_combo)

        self.component_combo = QComboBox()
        self.component_combo.setMinimumWidth(150)
        self.component_combo.currentIndexChanged.connect(self.update_visualization)
        results_layout.addRow("Component:", self.component_combo)

        self.result_info_label = QLabel("No results loaded")
        self.result_info_label.setFont(QFont("Courier", 8))
        self.result_info_label.setWordWrap(True)
        self.result_info_label.setStyleSheet("QLabel { color: #666; }")
        results_layout.addRow("Info:", self.result_info_label)
        layout.addWidget(results_group)

        vis_group = QGroupBox("Visualization Options")
        vis_layout = QVBoxLayout(vis_group)

        self.solid_edges_cb = QCheckBox("Solid + Edges (CAD)")
        self.solid_edges_cb.setChecked(True)
        self.solid_edges_cb.toggled.connect(self.update_visualization)
        vis_layout.addWidget(self.solid_edges_cb)

        self.show_edges_cb = QCheckBox("Show Edges (non-CAD)")
        self.show_edges_cb.setChecked(True)
        self.show_edges_cb.toggled.connect(self.update_visualization)
        vis_layout.addWidget(self.show_edges_cb)

        self.show_wireframe_cb = QCheckBox("Wireframe Mode")
        self.show_wireframe_cb.toggled.connect(self.update_visualization)
        vis_layout.addWidget(self.show_wireframe_cb)

        self.show_internal_cb = QCheckBox("Show Internal Elements")
        self.show_internal_cb.setChecked(False)
        self.show_internal_cb.toggled.connect(self.update_visualization)
        vis_layout.addWidget(self.show_internal_cb)

        self.clip_mesh_cb = QCheckBox("Clip Mesh (Half View)")
        self.clip_mesh_cb.setChecked(False)
        self.clip_mesh_cb.toggled.connect(self.update_visualization)
        vis_layout.addWidget(self.clip_mesh_cb)

        self.show_individual_elements_cb = QCheckBox("Show Individual Elements")
        self.show_individual_elements_cb.setChecked(False)
        self.show_individual_elements_cb.toggled.connect(self.update_visualization)
        vis_layout.addWidget(self.show_individual_elements_cb)

        self.show_nodes_cb = QCheckBox("Show Nodes")
        self.show_nodes_cb.setChecked(False)
        self.show_nodes_cb.toggled.connect(self.update_visualization)
        vis_layout.addWidget(self.show_nodes_cb)

        layout.addWidget(vis_group)
        layout.addStretch()
        return panel

    def _create_right_panel(self) -> QWidget:
        panel = QWidget()
        layout = QVBoxLayout(panel)
        self.plotter = QtInteractor(panel)
        # Depending on pyvistaqt version, you can also add QWidget directly:
        layout.addWidget(self.plotter.interactor)
        self.visualizer = MeshVisualizer(self.plotter)
        return panel

    # ---------- Actions ----------

    def load_dat_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Open .dat File", "", "DAT files (*.dat);;All files (*)"
        )
        if not file_path:
            return
        try:
            self.statusBar().showMessage("Loading DAT file...")
            self.mesh_data = DatFileParser.parse_file(file_path)
            self.update_info_display()
            self.update_visualization()
            self.statusBar().showMessage(f"Loaded: {Path(file_path).name}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load DAT file:\n{str(e)}")
            self.statusBar().showMessage("Error loading DAT file")
            traceback.print_exc()

    def load_hdf5_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Open HDF5 Results File", "", "HDF5 files (*.hdf5 *.h5);;All files (*)"
        )
        if not file_path:
            return
        try:
            self.statusBar().showMessage("Loading HDF5 results...")
            self.result_data = HDF5ResultParser.parse_file(file_path)
            self.visualizer.set_result_data(self.result_data)
            self.update_result_combo()
            self.update_info_display()
            if self.mesh_data:
                self.update_visualization()
            self.statusBar().showMessage(f"Loaded results: {Path(file_path).name}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load HDF5 file:\n{str(e)}")
            self.statusBar().showMessage("Error loading HDF5 file")
            traceback.print_exc()

    def update_result_combo(self):
        self.result_combo.clear()
        self.component_combo.clear()
        if not self.result_data:
            return
        names = self.result_data.get_result_names()
        self.result_combo.addItems(names)
        if names:
            self.on_result_changed(names[0])

    def on_result_changed(self, result_name: str):
        self.component_combo.clear()
        if not self.result_data or not result_name:
            self.result_info_label.setText("No result selected")
            return
        components = self.result_data.get_components(result_name)
        self.component_combo.addItems(components)
        # info
        rs = self.result_data.result_sets.get(result_name)
        if rs is not None:
            node_count = len(rs['node_ids'])
            values = rs['values']
            vmin, vmax = (np.min(values), np.max(values)) if values.size else (0.0, 0.0)
            info = f"{node_count} nodes, {len(components)} comp.\nRange: {vmin:.2e} to {vmax:.2e}"
            self.result_info_label.setText(info)
        if self.show_results_cb.isChecked():
            self.update_visualization()

    def update_info_display(self):
        parts = []
        if self.mesh_data:
            parts.append("MESH:")
            parts.append(self.mesh_data.get_stats())
        if self.result_data:
            parts.append("\nRESULTS:")
            names = self.result_data.get_result_names()
            for name in names[:5]:
                comps = self.result_data.get_components(name)
                parts.append(f"• {name}: {len(comps)} comp.")
            if len(names) > 5:
                parts.append(f"... and {len(names) - 5} more")
        self.info_text.setPlainText("\n".join(parts))
        if not self.result_data:
            self.result_info_label.setText("No results loaded")

    def update_visualization(self):
        if not self.mesh_data:
            return
        solid_edges = self.solid_edges_cb.isChecked()
        show_edges = self.show_edges_cb.isChecked()
        wireframe = self.show_wireframe_cb.isChecked()
        show_internal = self.show_internal_cb.isChecked()
        clip_mesh = self.clip_mesh_cb.isChecked()
        show_individual = self.show_individual_elements_cb.isChecked()
        show_nodes = self.show_nodes_cb.isChecked()
        show_results = self.show_results_cb.isChecked()

        result_name = self.result_combo.currentText()
        component_index = self.component_combo.currentIndex()

        if solid_edges:
            wireframe = False

        self.visualizer.visualize_mesh(
            self.mesh_data,
            show_edges, wireframe,
            show_internal, clip_mesh,
            show_individual, show_nodes,
            solid_edges, show_results,
            result_name, component_index
        )


def main():
    app = QApplication(sys.argv)
    app.setApplicationName("Mesh Visualization Tool with Results")
    app.setApplicationVersion("2.0")
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
