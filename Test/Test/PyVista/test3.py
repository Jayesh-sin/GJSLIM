import sys
import os
import numpy as np
import re
from PySide6.QtWidgets import (QApplication, QMainWindow, QVBoxLayout, 
                               QHBoxLayout, QWidget, QPushButton, QFileDialog,
                               QLabel, QStatusBar, QComboBox, QGroupBox,
                               QSlider, QCheckBox, QDoubleSpinBox, QSpinBox,
                               QMessageBox, QProgressDialog, QTextEdit)
from PySide6.QtCore import Qt
from PySide6.QtGui import QAction

import pyvista as pv
from pyvistaqt import QtInteractor

class DATMeshReader:
    """Class to read DAT format mesh files"""
    
    def __init__(self):
        self.nodes = {}
        self.elements = {}
        self.element_types = {}
        
    def read_dat_file(self, file_path):
        """Read DAT format mesh file"""
        print(f"Reading DAT file: {file_path}")
        
        self.nodes = {}
        self.elements = {}
        self.element_types = {}
        
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as file:
                content = file.read()
        except Exception as e:
            raise Exception(f"Could not read file: {e}")
        
        # Split content into lines
        lines = content.split('\n')
        print(f"File has {len(lines)} lines")
        
        # Parse the file
        i = 0
        while i < len(lines):
            line = lines[i].strip()
            
            # Look for coordinate section
            if '$COOR' in line:
                print("Found $COOR section")
                i += 1
                i = self._read_coordinates(lines, i)
                print(f"Read {len(self.nodes)} nodes")
            
            # Look for element section
            elif '$ELEMENT' in line:
                print("Found $ELEMENT section")
                i = self._read_elements(lines, i)
                print(f"Read {len(self.elements)} elements")
            
            else:
                i += 1
        
        print(f"Final: {len(self.nodes)} nodes, {len(self.elements)} elements")
        
        if not self.nodes:
            raise Exception("No nodes found in file")
        if not self.elements:
            raise Exception("No elements found in file")
            
        return self._create_pyvista_mesh()
    
    def _read_coordinates(self, lines, start_idx):
        """Read coordinate data from $COOR section"""
        i = start_idx
        while i < len(lines):
            line = lines[i].strip()
            
            # Stop if we hit another section or end
            if line.startswith('$') and '$COOR' not in line:
                break
                
            # Skip empty lines and comments
            if not line or line.startswith('!'):
                i += 1
                continue
            
            # Try to parse coordinate line
            try:
                # Split line and try to extract node data
                parts = line.split()
                if len(parts) >= 4:
                    # Try to convert to numbers
                    node_id = int(parts[0])
                    x = float(parts[1])
                    y = float(parts[2]) 
                    z = float(parts[3])
                    
                    self.nodes[node_id] = [x, y, z]
                    
            except (ValueError, IndexError):
                # Skip lines that can't be parsed as coordinates
                pass
            
            i += 1
        
        return i
    
    def _read_elements(self, lines, start_idx):
        """Read element data from $ELEMENT section"""
        current_element_type = None
        i = start_idx
        
        while i < len(lines):
            line = lines[i].strip()
            
            # Stop at end or new section
            if line.startswith('$END') or (line.startswith('$') and '$ELEMENT' not in line):
                break
                
            # Skip empty lines and comments
            if not line or line.startswith('!'):
                i += 1
                continue
            
            # Look for element type definition
            if 'TYPE' in line and '=' in line:
                # Extract element type
                if 'HEXE8' in line:
                    current_element_type = 'HEXE8'
                elif 'TETR4' in line:
                    current_element_type = 'TETR4'
                elif 'TETR10' in line:
                    current_element_type = 'TETR10'
                # Add more element types as needed
                
                print(f"Found element type: {current_element_type}")
                i += 1
                continue
            
            # Try to parse element connectivity
            if current_element_type:
                try:
                    # Handle multi-line elements (lines with &)
                    full_line = line
                    line_indices = [i]
                    
                    # Collect continuation lines
                    while '&' in full_line:
                        if i + 1 < len(lines):
                            i += 1
                            next_line = lines[i].strip()
                            line_indices.append(i)
                            
                            if next_line.startswith('&'):
                                # Remove & and add to full line
                                full_line = full_line.replace('&', '') + ' ' + next_line[1:].strip()
                            else:
                                full_line = full_line.replace('&', '') + ' ' + next_line
                        else:
                            break
                    
                    # Clean up the line
                    full_line = full_line.replace('&', '').strip()
                    parts = full_line.split()
                    
                    if len(parts) >= 2:  # At least element ID + some nodes
                        element_id = int(parts[0])
                        node_ids = []
                        
                        # Parse node IDs
                        for j in range(1, len(parts)):
                            try:
                                node_id = int(parts[j])
                                node_ids.append(node_id)
                            except ValueError:
                                continue
                        
                        if node_ids:  # Only add if we have valid nodes
                            self.elements[element_id] = node_ids
                            self.element_types[element_id] = current_element_type
                            
                except (ValueError, IndexError) as e:
                    # Skip malformed element lines
                    pass
            
            i += 1
        
        return i
    
    def _create_pyvista_mesh(self):
        """Create PyVista mesh from parsed data"""
        print("Creating PyVista mesh...")
        
        # Create points array
        node_ids = sorted(self.nodes.keys())
        points = np.array([self.nodes[nid] for nid in node_ids])
        print(f"Points shape: {points.shape}")
        
        # Create node ID to index mapping
        node_id_to_idx = {nid: idx for idx, nid in enumerate(node_ids)}
        
        # Create cells for PyVista
        cells = []
        cell_types = []
        
        valid_elements = 0
        for element_id in sorted(self.elements.keys()):
            element_nodes = self.elements[element_id]
            element_type = self.element_types.get(element_id, 'HEXE8')
            
            # Check if all nodes exist
            valid_nodes = []
            for nid in element_nodes:
                if nid in node_id_to_idx:
                    valid_nodes.append(node_id_to_idx[nid])
                else:
                    print(f"Warning: Node {nid} in element {element_id} not found")
                    break
            
            if len(valid_nodes) == len(element_nodes):
                # Get VTK cell type
                vtk_type = self._get_vtk_cell_type(element_type, len(valid_nodes))
                
                if vtk_type is not None:
                    # Add to cells list
                    cells.extend([len(valid_nodes)] + valid_nodes)
                    cell_types.append(vtk_type)
                    valid_elements += 1
        
        print(f"Created {valid_elements} valid elements")
        
        if not cells:
            raise Exception("No valid elements created")
        
        # Create PyVista UnstructuredGrid
        mesh = pv.UnstructuredGrid(cells, cell_types, points)
        
        print(f"Created mesh with {mesh.n_points} points and {mesh.n_cells} cells")
        return mesh
    
    def _get_vtk_cell_type(self, element_type, num_nodes):
        """Map element type to VTK cell type"""
        # VTK cell type mapping
        type_map = {
            ('HEXE8', 8): 12,   # VTK_HEXAHEDRON
            ('TETR4', 4): 10,   # VTK_TETRA  
            ('TETR10', 10): 24, # VTK_QUADRATIC_TETRA
            ('QUAD4', 4): 9,    # VTK_QUAD
            ('TRIA3', 3): 5,    # VTK_TRIANGLE
        }
        
        return type_map.get((element_type, num_nodes), None)

class MeshViewer(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("DAT Mesh Viewer")
        self.setGeometry(100, 100, 1400, 900)
        
        self.current_mesh = None
        self.dat_reader = DATMeshReader()
        
        self.setup_ui()
        self.setup_menu()
        
        # Status bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("Ready - Load a DAT mesh file")

    def setup_ui(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        
        # Left panel
        self.setup_control_panel(main_layout)
        
        # Right panel - 3D viewer
        self.setup_3d_viewer(main_layout)

    def setup_control_panel(self, main_layout):
        control_panel = QWidget()
        control_panel.setMaximumWidth(350)
        control_layout = QVBoxLayout(control_panel)
        
        # File loading
        file_group = QGroupBox("DAT File")
        file_layout = QVBoxLayout(file_group)
        
        load_dat_btn = QPushButton("Load DAT File")
        load_dat_btn.clicked.connect(self.load_dat_file)
        file_layout.addWidget(load_dat_btn)
        
        self.file_label = QLabel("No file loaded")
        self.file_label.setWordWrap(True)
        file_layout.addWidget(self.file_label)
        
        control_layout.addWidget(file_group)
        
        # Display options
        display_group = QGroupBox("Display Options")
        display_layout = QVBoxLayout(display_group)
        
        self.edges_check = QCheckBox("Show Edges")
        self.edges_check.toggled.connect(self.update_display)
        display_layout.addWidget(self.edges_check)
        
        self.wireframe_check = QCheckBox("Wireframe Mode")
        self.wireframe_check.toggled.connect(self.update_display)
        display_layout.addWidget(self.wireframe_check)
        
        reset_btn = QPushButton("Reset View")
        reset_btn.clicked.connect(self.reset_view)
        display_layout.addWidget(reset_btn)
        
        control_layout.addWidget(display_group)
        
        # Mesh info
        info_group = QGroupBox("Mesh Information")
        info_layout = QVBoxLayout(info_group)
        
        self.info_label = QLabel("No mesh loaded")
        self.info_label.setWordWrap(True)
        info_layout.addWidget(self.info_label)
        
        control_layout.addWidget(info_group)
        
        # Log output
        log_group = QGroupBox("Log")
        log_layout = QVBoxLayout(log_group)
        
        self.log_text = QTextEdit()
        self.log_text.setMaximumHeight(150)
        self.log_text.setReadOnly(True)
        log_layout.addWidget(self.log_text)
        
        control_layout.addWidget(log_group)
        
        control_layout.addStretch()
        main_layout.addWidget(control_panel)

    def setup_3d_viewer(self, main_layout):
        viewer_widget = QWidget()
        viewer_layout = QVBoxLayout(viewer_widget)
        
        self.plotter = QtInteractor(viewer_widget)
        viewer_layout.addWidget(self.plotter.interactor)
        
        self.plotter.set_background('white')
        self.plotter.show_axes()
        
        main_layout.addWidget(viewer_widget)

    def setup_menu(self):
        menubar = self.menuBar()
        file_menu = menubar.addMenu('File')
        
        open_action = QAction('Open DAT File', self)
        open_action.setShortcut('Ctrl+O')
        open_action.triggered.connect(self.load_dat_file)
        file_menu.addAction(open_action)

    def log_message(self, message):
        """Add message to log"""
        self.log_text.append(message)
        print(message)

    def load_dat_file(self):
        """Load DAT format mesh file"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, 
            "Open DAT Mesh File", 
            "", 
            "DAT Files (*.dat);;All Files (*)"
        )
        
        if file_path:
            self.log_text.clear()
            self.log_message(f"Loading DAT file: {os.path.basename(file_path)}")
            
            try:
                self.status_bar.showMessage("Loading DAT mesh file...")
                QApplication.processEvents()
                
                # Load DAT mesh
                mesh = self.dat_reader.read_dat_file(file_path)
                
                self.current_mesh = mesh
                self.display_mesh(mesh)
                
                self.file_label.setText(f"Loaded: {os.path.basename(file_path)}")
                self.status_bar.showMessage(f"Successfully loaded: {os.path.basename(file_path)}")
                self.log_message("DAT file loaded successfully!")
                
            except Exception as e:
                error_msg = f"Error loading DAT file: {str(e)}"
                self.log_message(error_msg)
                QMessageBox.critical(self, "Error Loading DAT File", error_msg)
                self.status_bar.showMessage(f"Error: {str(e)}")

    def display_mesh(self, mesh):
        """Display the mesh"""
        # Update mesh info
        info_text = f"Points: {mesh.n_points:,}\n"
        info_text += f"Cells: {mesh.n_cells:,}\n"
        
        # Add bounds info
        bounds = mesh.bounds
        info_text += f"Bounds:\n"
        info_text += f"  X: [{bounds[0]:.2f}, {bounds[1]:.2f}]\n"
        info_text += f"  Y: [{bounds[2]:.2f}, {bounds[3]:.2f}]\n"
        info_text += f"  Z: [{bounds[4]:.2f}, {bounds[5]:.2f}]"
        
        self.info_label.setText(info_text)
        
        # Display mesh
        self.update_display()

    def update_display(self):
        """Update the mesh display"""
        if not self.current_mesh:
            return
        
        self.plotter.clear()
        
        # Display mesh
        self.plotter.add_mesh(
            self.current_mesh,
            show_edges=self.edges_check.isChecked(),
            style='wireframe' if self.wireframe_check.isChecked() else 'surface',
            color='lightblue'
        )
        
        # Reset camera on first display
        if not hasattr(self, '_first_display'):
            self.plotter.reset_camera()
            self._first_display = True

    def reset_view(self):
        """Reset camera view"""
        if hasattr(self.plotter, 'reset_camera'):
            self.plotter.reset_camera()

def main():
    app = QApplication(sys.argv)
    
    viewer = MeshViewer()
    viewer.show()
    
    print("DAT Mesh Viewer started!")
    print("Click 'Load DAT File' to load your mesh")
    
    sys.exit(app.exec())

if __name__ == '__main__':
    main()