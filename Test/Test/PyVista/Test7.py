import sys
import re
from pathlib import Path
from typing import Dict, List, Tuple, Optional

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QVBoxLayout, QHBoxLayout,
    QPushButton, QFileDialog, QWidget, QTextEdit, QSplitter,
    QLabel, QStatusBar, QMessageBox, QGroupBox, QCheckBox
)
from PySide6.QtCore import Qt, QTimer
from PySide6.QtGui import QFont

import numpy as np
import pyvista as pv
from pyvistaqt import QtInteractor


class MeshData:
    """Class to store and manage mesh data"""

    def __init__(self):
        self.nodes: Dict[int, Tuple[float, float, float]] = {}
        self.elements: Dict[str, Dict[int, List[int]]] = {}

    def add_node(self, node_id: int, x: float, y: float, z: float):
        """Add a node to the mesh"""
        self.nodes[node_id] = (x, y, z)

    def add_element(self, element_type: str, element_id: int, node_ids: List[int]):
        """Add an element to the mesh"""
        if element_type not in self.elements:
            self.elements[element_type] = {}
        self.elements[element_type][element_id] = node_ids

    def get_stats(self) -> str:
        """Get mesh statistics"""
        stats = f"Nodes: {len(self.nodes)}\n"
        for elem_type, elements in self.elements.items():
            stats += f"{elem_type} Elements: {len(elements)}\n"
        return stats


class DatFileParser:
    """Parser for .dat files with mesh data"""

    @staticmethod
    def parse_file(file_path: str) -> MeshData:
        """Parse a .dat file and return MeshData object"""
        mesh_data = MeshData()

        try:
            with open(file_path, 'r') as file:
                content = file.read()

            # Parse coordinates section
            DatFileParser._parse_coordinates(content, mesh_data)

            # Parse elements section
            DatFileParser._parse_elements(content, mesh_data)

        except Exception as e:
            raise Exception(f"Error parsing file: {str(e)}")

        return mesh_data

    @staticmethod
    def _parse_coordinates(content: str, mesh_data: MeshData):
        """Parse the $COOR section"""
        coor_pattern = r'\$COOR\s*\n(.*?)(?=\$|\Z)'
        coor_match = re.search(coor_pattern, content, re.DOTALL)

        if not coor_match:
            return

        coor_section = coor_match.group(1)

        # Match coordinate lines
        coord_pattern = r'^\s*(\d+)\s+([-+]?\d+\.?\d*[Ee]?[-+]?\d*)\s+([-+]?\d+\.?\d*[Ee]?[-+]?\d*)\s+([-+]?\d+\.?\d*[Ee]?[-+]?\d*)'

        for line in coor_section.strip().split('\n'):
            match = re.match(coord_pattern, line.strip())
            if match:
                node_id = int(match.group(1))
                x = float(match.group(2))
                y = float(match.group(3))
                z = float(match.group(4))
                mesh_data.add_node(node_id, x, y, z)

    @staticmethod
    def _parse_elements(content: str, mesh_data: MeshData):
        """Parse element sections"""
        # Find all element type sections
        element_pattern = r'\$ELEMENT TYPE\s*=\s*(\w+).*?\n(.*?)(?=\$|\Z)'

        for match in re.finditer(element_pattern, content, re.DOTALL):
            element_type = match.group(1)
            element_section = match.group(2)

            DatFileParser._parse_element_section(element_section, element_type, mesh_data)

    @staticmethod
    def _parse_element_section(section: str, element_type: str, mesh_data: MeshData):
        """Parse a specific element type section"""
        lines = section.strip().split('\n')
        current_element_id = None
        current_nodes = []

        for line in lines:
            line = line.strip()
            if not line:
                continue

            # Check if line starts with continuation character
            if line.startswith('&'):
                # This is a continuation line
                node_ids = line[1:].strip().split()
                current_nodes.extend([int(nid) for nid in node_ids if nid.isdigit()])
            else:
                # Save previous element if exists
                if current_element_id is not None and current_nodes:
                    mesh_data.add_element(element_type, current_element_id, current_nodes)

                # Start new element
                parts = line.split()
                if parts and parts[0].isdigit():
                    current_element_id = int(parts[0])
                    current_nodes = [int(nid) for nid in parts[1:] if nid.isdigit()]

        # Don't forget the last element
        if current_element_id is not None and current_nodes:
            mesh_data.add_element(element_type, current_element_id, current_nodes)


class MeshVisualizer:
    """Class to handle mesh visualization with PyVista"""

    def __init__(self, plotter: pv.Plotter):
        self.plotter = plotter
        self.mesh_data: Optional[MeshData] = None

    def visualize_mesh(
        self,
        mesh_data: MeshData,
        show_edges: bool = True,
        wireframe: bool = False,
        show_internal: bool = False,
        clip_mesh: bool = False,
        show_individual: bool = False,
        show_nodes: bool = False,
        solid_edges: bool = True,  # NEW: CAD-style shaded + edges
    ):
        """Visualize the mesh data with options"""
        self.mesh_data = mesh_data
        self.plotter.clear()

        if not mesh_data.nodes:
            return

        # Show nodes if requested
        if show_nodes:
            self._add_nodes_to_plot(mesh_data.nodes)

        # Create PyVista mesh for each element type
        for element_type, elements in mesh_data.elements.items():
            if not elements:
                continue

            try:
                if show_individual:
                    # Show each element as a separate object with different colors
                    self._visualize_individual_elements(
                        element_type, elements, mesh_data.nodes,
                        show_edges, wireframe, solid_edges
                    )
                else:
                    # Create unified mesh for all elements of this type
                    pv_mesh = self._create_pyvista_mesh(element_type, elements, mesh_data.nodes)
                    if pv_mesh:
                        self._visualize_unified_mesh(
                            pv_mesh, element_type, len(elements),
                            show_edges, wireframe, show_internal, clip_mesh, solid_edges
                        )
            except Exception as e:
                print(f"Error visualizing {element_type}: {e}")

        # Add coordinate axes
        self.plotter.add_axes()
        self.plotter.reset_camera()

    def _add_nodes_to_plot(self, nodes: Dict[int, Tuple[float, float, float]]):
        """Add nodes as points to the visualization"""
        if not nodes:
            return

        points = np.array(list(nodes.values()))
        point_cloud = pv.PolyData(points)

        self.plotter.add_mesh(
            point_cloud,
            color='red',
            point_size=8,
            render_points_as_spheres=True,
            label="Nodes"
        )

    def _visualize_unified_mesh(
        self, pv_mesh, element_type, num_elements,
        show_edges, wireframe, show_internal, clip_mesh, solid_edges
    ):
        """Visualize unified mesh with various options"""
        mesh_to_plot = pv_mesh

        # Apply clipping to see inside (works with CAD mode too)
        if clip_mesh:
            center = pv_mesh.center
            normal = [1, 0, 0]  # Clip along X-axis
            mesh_to_plot = pv_mesh.clip(normal=normal, origin=center)

        if solid_edges:
            # --- CAD STYLE: solid shading + visible edges (opaque) ---
            self.plotter.add_mesh(
                mesh_to_plot,
                color='peru',            # earthy CAD-like shade; change as you like
                show_edges=True,
                edge_color='black',
                line_width=1.5,
                opacity=1.0,
                smooth_shading=True,
                label=f"{element_type} ({num_elements} elements)"
            )

            if show_internal:
                # Optionally overlay internal edges (wireframe of all edges) faintly
                edges = pv_mesh.extract_all_edges()
                self.plotter.add_mesh(
                    edges,
                    color='black',
                    line_width=0.5,
                    opacity=0.25,
                    label=f"{element_type} Internal Edges"
                )
            return

        # --- NON-CAD paths below (original behaviors) ---
        if show_internal:
            edges = pv_mesh.extract_all_edges()
            self.plotter.add_mesh(
                edges,
                color='blue',
                line_width=2,
                label=f"{element_type} Internal Structure"
            )
            if not wireframe:
                self.plotter.add_mesh(
                    mesh_to_plot,
                    opacity=0.2,
                    color='lightblue',
                    show_edges=False
                )
        else:
            if wireframe:
                self.plotter.add_mesh(
                    mesh_to_plot,
                    style='wireframe',
                    color='blue',
                    line_width=2,
                    label=f"{element_type} ({num_elements} elements)"
                )
            else:
                self.plotter.add_mesh(
                    mesh_to_plot,
                    show_edges=show_edges,
                    opacity=0.8,
                    color='lightblue',
                    edge_color='black',
                    line_width=1,
                    label=f"{element_type} ({num_elements} elements)"
                )

    def _visualize_individual_elements(
        self, element_type, elements, nodes, show_edges, wireframe, solid_edges
    ):
        """Visualize each element individually with different colors"""
        colors = ['red', 'green', 'blue', 'yellow', 'magenta', 'cyan', 'orange', 'purple',
                  'pink', 'brown', 'gray', 'olive', 'navy', 'teal', 'lime', 'maroon']

        max_elements_to_show = 100  # Limit for performance
        element_items = list(elements.items())[:max_elements_to_show]

        print(f"Showing {len(element_items)} individual {element_type} elements")

        for idx, (elem_id, node_list) in enumerate(element_items):
            try:
                single_mesh = self._create_single_element_mesh(element_type, node_list, nodes)
                if single_mesh:
                    color = colors[idx % len(colors)]

                    # Slight shrink to see separation
                    center = single_mesh.center
                    shrunk_mesh = single_mesh.scale(0.9, center)

                    if solid_edges:
                        self.plotter.add_mesh(
                            shrunk_mesh,
                            color=color,
                            show_edges=True,
                            edge_color='black',
                            line_width=1.0,
                            opacity=1.0,
                            smooth_shading=True
                        )
                    elif wireframe:
                        self.plotter.add_mesh(
                            shrunk_mesh,
                            style='wireframe',
                            color=color,
                            line_width=2,
                            opacity=0.8
                        )
                    else:
                        self.plotter.add_mesh(
                            shrunk_mesh,
                            show_edges=show_edges,
                            color=color,
                            opacity=0.7,
                            edge_color='black',
                            line_width=1
                        )
            except Exception as e:
                print(f"Error creating individual element {elem_id}: {e}")
                continue

    def _create_single_element_mesh(
        self, element_type: str, node_list: List[int], nodes: Dict[int, Tuple[float, float, float]]
    ) -> Optional[pv.UnstructuredGrid]:
        """Create PyVista mesh for a single element"""
        # Create node mapping for this single element
        node_mapping = {node_id: idx for idx, node_id in enumerate(node_list)}

        # Create points array
        points = np.zeros((len(node_list), 3))
        for idx, node_id in enumerate(node_list):
            if node_id in nodes:
                points[idx] = nodes[node_id]

        # Get VTK cell type
        def get_vtk_cell_type(element_type: str, num_nodes: int):
            element_type_upper = element_type.upper()

            direct_map = {
                'HEXE8': pv.CellType.HEXAHEDRON,
                'HEX8': pv.CellType.HEXAHEDRON,
                'HEXA8': pv.CellType.HEXAHEDRON,
                'TET4': pv.CellType.TETRA,
                'TETR4': pv.CellType.TETRA,
                'TETRA4': pv.CellType.TETRA,
                'PENTA6': pv.CellType.WEDGE,
                'WEDGE6': pv.CellType.WEDGE,
                'PYRAM5': pv.CellType.PYRAMID,
                'PYRAMID5': pv.CellType.PYRAMID,
                'QUAD4': pv.CellType.QUAD,
                'TRI3': pv.CellType.TRIANGLE,
                'LINE2': pv.CellType.LINE,
                'BAR2': pv.CellType.LINE,
            }

            if element_type_upper in direct_map:
                return direct_map[element_type_upper]

            if num_nodes == 4:
                return pv.CellType.TETRA
            elif num_nodes == 6:
                return pv.CellType.WEDGE
            elif num_nodes == 8:
                return pv.CellType.HEXAHEDRON
            elif num_nodes == 5:
                return pv.CellType.PYRAMID
            elif num_nodes == 3:
                return pv.CellType.TRIANGLE
            elif num_nodes == 2:
                return pv.CellType.LINE
            else:
                return None

        vtk_cell_type = get_vtk_cell_type(element_type, len(node_list))
        if not vtk_cell_type:
            return None

        # Create single cell
        cells = [len(node_list)] + list(range(len(node_list)))
        cell_types = [vtk_cell_type]

        # Create PyVista UnstructuredGrid
        mesh = pv.UnstructuredGrid(cells, cell_types, points)
        return mesh

    def _create_pyvista_mesh(
        self, element_type: str, elements: Dict[int, List[int]],
        nodes: Dict[int, Tuple[float, float, float]]
    ) -> Optional[pv.UnstructuredGrid]:
        """Create PyVista mesh from element data"""
        if not elements:
            return None

        # Get all unique node IDs used by these elements
        used_node_ids = set()
        for node_list in elements.values():
            used_node_ids.update(node_list)

        # Create node mapping
        node_mapping = {node_id: idx for idx, node_id in enumerate(sorted(used_node_ids))}

        # Create points array
        points = np.zeros((len(used_node_ids), 3))
        for node_id, idx in node_mapping.items():
            if node_id in nodes:
                points[idx] = nodes[node_id]

        # Create cells array
        cells = []
        cell_types = []

        # Map element types to VTK cell types based on number of nodes
        def get_vtk_cell_type(element_type: str, num_nodes: int):
            """Get VTK cell type based on element type and number of nodes"""
            element_type_upper = element_type.upper()

            # Direct mapping by name
            direct_map = {
                'HEXE8': pv.CellType.HEXAHEDRON,
                'HEX8': pv.CellType.HEXAHEDRON,
                'HEXA8': pv.CellType.HEXAHEDRON,
                'TET4': pv.CellType.TETRA,
                'TETR4': pv.CellType.TETRA,
                'TETRA4': pv.CellType.TETRA,
                'PENTA6': pv.CellType.WEDGE,
                'WEDGE6': pv.CellType.WEDGE,
                'PYRAM5': pv.CellType.PYRAMID,
                'PYRAMID5': pv.CellType.PYRAMID,
                'QUAD4': pv.CellType.QUAD,
                'TRI3': pv.CellType.TRIANGLE,
                'LINE2': pv.CellType.LINE,
                'BAR2': pv.CellType.LINE,
            }

            if element_type_upper in direct_map:
                return direct_map[element_type_upper]

            # Fallback based on number of nodes
            if num_nodes == 4:
                return pv.CellType.TETRA  # Tetrahedron
            elif num_nodes == 6:
                return pv.CellType.WEDGE  # Wedge/Prism
            elif num_nodes == 8:
                return pv.CellType.HEXAHEDRON  # Hexahedron
            elif num_nodes == 5:
                return pv.CellType.PYRAMID  # Pyramid
            elif num_nodes == 3:
                return pv.CellType.TRIANGLE  # Triangle
            elif num_nodes == 2:
                return pv.CellType.LINE  # Line
            else:
                return None

        # Get VTK cell type for this element type
        sample_element = list(elements.values())[0]  # Get first element to check node count
        vtk_cell_type = get_vtk_cell_type(element_type, len(sample_element))

        if not vtk_cell_type:
            print(f"Warning: Unknown element type {element_type} with {len(sample_element)} nodes")
            return None

        for element_id, node_list in elements.items():
            # Map node IDs to indices
            try:
                cell_nodes = [node_mapping[node_id] for node_id in node_list if node_id in node_mapping]

                if len(cell_nodes) == len(node_list):  # All nodes found
                    cells.extend([len(cell_nodes)] + cell_nodes)
                    cell_types.append(vtk_cell_type)
                else:
                    print(f"Warning: Missing nodes for element {element_id}")
            except KeyError as e:
                print(f"Warning: Node {e} not found for element {element_id}")
                continue

        if not cells:
            return None

        # Create PyVista UnstructuredGrid
        mesh = pv.UnstructuredGrid(cells, cell_types, points)
        return mesh


class MainWindow(QMainWindow):
    """Main application window"""

    def __init__(self):
        super().__init__()
        self.mesh_data: Optional[MeshData] = None
        self.init_ui()

    def init_ui(self):
        """Initialize the user interface"""
        self.setWindowTitle("Mesh Visualization Tool")
        self.setGeometry(100, 100, 1400, 800)

        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Main layout
        main_layout = QHBoxLayout(central_widget)

        # Create splitter for resizable panels
        splitter = QSplitter(Qt.Horizontal)
        main_layout.addWidget(splitter)

        # Left panel for controls and info
        left_panel = self._create_left_panel()
        splitter.addWidget(left_panel)

        # Right panel for 3D visualization
        right_panel = self._create_right_panel()
        splitter.addWidget(right_panel)

        # Set splitter proportions
        splitter.setSizes([400, 1000])

        # Status bar
        self.statusBar().showMessage("Ready")

    def _create_left_panel(self) -> QWidget:
        """Create the left control panel"""
        panel = QWidget()
        layout = QVBoxLayout(panel)

        # File operations group
        file_group = QGroupBox("File Operations")
        file_layout = QVBoxLayout(file_group)

        self.load_button = QPushButton("Load .dat File")
        self.load_button.clicked.connect(self.load_file)
        file_layout.addWidget(self.load_button)

        layout.addWidget(file_group)

        # Mesh info group
        info_group = QGroupBox("Mesh Information")
        info_layout = QVBoxLayout(info_group)

        self.info_text = QTextEdit()
        self.info_text.setReadOnly(True
        )
        self.info_text.setMaximumHeight(150)
        self.info_text.setFont(QFont("Courier", 9))
        info_layout.addWidget(self.info_text)

        layout.addWidget(info_group)

        # Visualization options group
        vis_group = QGroupBox("Visualization Options")
        vis_layout = QVBoxLayout(vis_group)

        # NEW: CAD style toggle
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

        # Add stretch to push everything to the top
        layout.addStretch()

        return panel

    def _create_right_panel(self) -> QWidget:
        """Create the right visualization panel"""
        panel = QWidget()
        layout = QVBoxLayout(panel)

        # PyVista interactor
        self.plotter = QtInteractor(panel)
        layout.addWidget(self.plotter.interactor)

        # Initialize visualizer
        self.visualizer = MeshVisualizer(self.plotter)

        return panel

    def load_file(self):
        """Load a .dat file"""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Open .dat File",
            "",
            "DAT files (*.dat);;All files (*)"
        )

        if not file_path:
            return

        try:
            self.statusBar().showMessage("Loading file...")

            # Parse the file
            self.mesh_data = DatFileParser.parse_file(file_path)

            # Update info display
            self.update_info_display()

            # Visualize the mesh
            self.update_visualization()

            self.statusBar().showMessage(f"Loaded: {Path(file_path).name}")

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load file:\n{str(e)}")
            self.statusBar().showMessage("Error loading file")

    def update_info_display(self):
        """Update the mesh information display"""
        if not self.mesh_data:
            self.info_text.clear()
            return

        info = self.mesh_data.get_stats()
        self.info_text.setPlainText(info)

    def update_visualization(self):
        """Update visualization based on current settings"""
        if not self.mesh_data:
            return

        # Get current settings
        solid_edges = self.solid_edges_cb.isChecked()
        show_edges = self.show_edges_cb.isChecked()
        wireframe = self.show_wireframe_cb.isChecked()
        show_internal = self.show_internal_cb.isChecked()
        clip_mesh = self.clip_mesh_cb.isChecked()
        show_individual = self.show_individual_elements_cb.isChecked()
        show_nodes = self.show_nodes_cb.isChecked()

        # If CAD mode is on, force-disable wireframe internally
        if solid_edges:
            wireframe = False

        # Re-visualize with current settings
        self.visualizer.visualize_mesh(
            self.mesh_data,
            show_edges, wireframe,
            show_internal, clip_mesh,
            show_individual, show_nodes,
            solid_edges
        )


def main():
    """Main application entry point"""
    app = QApplication(sys.argv)

    # Set application properties
    app.setApplicationName("Mesh Visualization Tool")
    app.setApplicationVersion("1.1")

    # Create and show main window
    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()
