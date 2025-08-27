import sys
import os
import numpy as np
import re
from PySide6.QtWidgets import (QApplication, QMainWindow, QVBoxLayout, 
                               QHBoxLayout, QWidget, QPushButton, QFileDialog,
                               QLabel, QStatusBar, QComboBox, QGroupBox,
                               QSlider, QCheckBox, QDoubleSpinBox, QSpinBox,
                               QMessageBox, QProgressDialog)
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
        self.nodes = {}
        self.elements = {}
        self.element_types = {}
        
        with open(file_path, 'r') as file:
            lines = file.readlines()
        
        # Parse the file
        i = 0
        while i < len(lines):
            line = lines[i].strip()
            
            # Look for coordinate section
            if line.startswith('$COOR'):
                i += 1
                i = self._read_coordinates(lines, i)
            
            # Look for element section
            elif line.startswith('$ELEMENT'):
                i = self._read_elements(lines, i)
            
            else:
                i += 1
        
        return self._create_pyvista_mesh()
    
    def _read_coordinates(self, lines, start_idx):
        """Read coordinate data"""
        i = start_idx
        while i < len(lines):
            line = lines[i].strip()
            
            # Check for end of coordinate section
            if line.startswith('$') or line == '':
                if line.startswith('$') and not line.startswith('$COOR'):
                    break
                i += 1
                continue
            
            # Skip comments
            if line.startswith('!'):
                i += 1
                continue
            
            # Parse coordinate line
            try:
                parts = line.split()
                if len(parts) >= 4:
                    node_id = int(parts[0])
                    x = float(parts[1])
                    y = float(parts[2])
                    z = float(parts[3])
                    self.nodes[node_id] = [x, y, z]
            except (ValueError, IndexError):
                pass  # Skip malformed lines
            
            i += 1
        
        return i
    
    def _read_elements(self, lines, start_idx):
        """Read element data"""
        current_element_type = None
        i = start_idx
        
        while i < len(lines):
            line = lines[i].strip()
            
            # Check for end of element section or new section
            if line.startswith('$END') or (line.startswith('$') and not line.startswith('$ELEMENT')):
                if line.startswith('$END'):
                    i += 1
                break
            
            # Skip comments and empty lines
            if line.startswith('!') or line == '':
                i += 1
                continue
            
            # Check for element type definition
            if 'TYPE =' in line:
                type_match = re.search(r'TYPE\s*=\s*(\w+)', line)
                if type_match:
                    current_element_type = type_match.group(1)
                i += 1
                continue
            
            # Parse element connectivity
            if current_element_type:
                try:
                    # Handle multi-line elements (lines ending with &)
                    full_line = line
                    while '&' in full_line and i + 1 < len(lines):
                        i += 1
                        next_line = lines[i].strip()
                        if next_line.startswith('&'):
                            full_line += ' ' + next_line[1:].strip()
                        else:
                            full_line += ' ' + next_line
                    
                    parts = full_line.replace('&', '').split()
                    if len(parts) > 1:
                        element_id = int(parts[0])
                        node_ids = [int(nid) for nid in parts[1:]]
                        self.elements[element_id] = node_ids
                        self.element_types[element_id] = current_element_type
                        
                except (ValueError, IndexError):
                    pass  # Skip malformed lines
            
            i += 1
        
        return i
    
    def _create_pyvista_mesh(self):
        """Create PyVista mesh from parsed data"""
        if not self.nodes or not self.elements:
            raise ValueError("No valid mesh data found in file")
        
        # Create node array
        node_ids = sorted(self.nodes.keys())
        points = np.array([self.nodes[nid] for nid in node_ids])
        
        # Create node ID to index mapping
        node_id_to_idx = {nid: idx for idx, nid in enumerate(node_ids)}
        
        # Create cells array for PyVista
        cells = []
        cell_types = []
        
        for element_id in sorted(self.elements.keys()):
            element_nodes = self.elements[element_id]
            element_type = self.element_types[element_id]
            
            # Map node IDs to indices
            try:
                node_indices = [node_id_to_idx[nid] for nid in element_nodes]
            except KeyError as e:
                print(f"Warning: Node {e} in element {element_id} not found in coordinates")
                continue
            
            # Determine VTK cell type
            vtk_cell_type = self._get_vtk_cell_type(element_type, len(node_indices))
            
            if vtk_cell_type is not None:
                # Add number of points followed by point indices
                cells.extend([len(node_indices)] + node_indices)
                cell_types.append(vtk_cell_type)
        
        if not cells:
            raise ValueError("No valid elements found")
        
        # Create PyVista mesh
        mesh = pv.UnstructuredGrid(cells, cell_types, points)
        
        # Add some metadata
        mesh.field_data['source_file_type'] = 'DAT'
        mesh.field_data['num_nodes'] = len(node_ids)
        mesh.field_data['num_elements'] = len(self.elements)
        
        return mesh
    
    def _get_vtk_cell_type(self, element_type, num_nodes):
        """Map element type to VTK cell type"""
        # VTK cell type constants
        vtk_types = {
            'HEXE8': 12,    # VTK_HEXAHEDRON (8 nodes)
            'TETR4': 10,    # VTK_TETRA (4 nodes)
            'TETR10': 24,   # VTK_QUADRATIC_TETRA (10 nodes)
            'PENT6': 13,    # VTK_WEDGE (6 nodes)
            'PYRA5': 14,    # VTK_PYRAMID (5 nodes)
            'QUAD4': 9,     # VTK_QUAD (4 nodes)
            'QUAD8': 23,    # VTK_QUADRATIC_QUAD (8 nodes)
            'TRIA3': 5,     # VTK_TRIANGLE (3 nodes)
            'TRIA6': 22,    # VTK_QUADRATIC_TRIANGLE (6 nodes)
            'LINE2': 3,     # VTK_LINE (2 nodes)
            'LINE3': 21,    # VTK_QUADRATIC_EDGE (3 nodes)
        }
        
        return vtk_types.get(element_type, None)

class MeshResultsViewer(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Mesh Results Viewer - PyVista + PySide6 + DAT Support")
        self.setGeometry(100, 100, 1400, 900)
        
        # Initialize variables
        self.current_mesh = None
        self.result_arrays = {}
        self.current_result = None
        self.dat_reader = DATMeshReader()
        
        # Setup UI
        self.setup_ui()
        self.setup_menu()
        
        # Status bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)
        self.status_bar.showMessage("Ready - Load a mesh file or create sample data")
        
        # Load sample data on startup
        self.create_sample_data()

    def setup_ui(self):
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QHBoxLayout(central_widget)
        
        # Left panel for controls
        self.setup_control_panel(main_layout)
        
        # Right panel for 3D viewer
        self.setup_3d_viewer(main_layout)

    def setup_control_panel(self, main_layout):
        # Control panel
        control_panel = QWidget()
        control_panel.setMaximumWidth(350)
        control_panel.setMinimumWidth(300)
        control_layout = QVBoxLayout(control_panel)
        
        # File operations group
        file_group = QGroupBox("File Operations")
        file_layout = QVBoxLayout(file_group)
        
        load_mesh_btn = QPushButton("Load Standard Mesh (VTK/VTU/STL)")
        load_mesh_btn.clicked.connect(self.load_mesh_file)
        file_layout.addWidget(load_mesh_btn)
        
        load_dat_btn = QPushButton("Load DAT Mesh File")
        load_dat_btn.clicked.connect(self.load_dat_file)
        file_layout.addWidget(load_dat_btn)
        
        sample_btn = QPushButton("Create Sample Data")
        sample_btn.clicked.connect(self.create_sample_data)
        file_layout.addWidget(sample_btn)
        
        self.file_label = QLabel("Sample data loaded")
        self.file_label.setWordWrap(True)
        file_layout.addWidget(self.file_label)
        
        control_layout.addWidget(file_group)
        
        # Results selection group
        results_group = QGroupBox("Results Visualization")
        results_layout = QVBoxLayout(results_group)
        
        # Result field selection
        results_layout.addWidget(QLabel("Select Result Field:"))
        self.results_combo = QComboBox()
        self.results_combo.currentTextChanged.connect(self.change_result_field)
        results_layout.addWidget(self.results_combo)
        
        # Color map selection
        results_layout.addWidget(QLabel("Color Map:"))
        self.colormap_combo = QComboBox()
        colormaps = ['viridis', 'plasma', 'coolwarm', 'jet', 'rainbow', 'hot', 'cool', 'seismic']
        self.colormap_combo.addItems(colormaps)
        self.colormap_combo.currentTextChanged.connect(self.change_colormap)
        results_layout.addWidget(self.colormap_combo)
        
        # Show colorbar
        self.colorbar_check = QCheckBox("Show Color Bar")
        self.colorbar_check.setChecked(True)
        self.colorbar_check.toggled.connect(self.toggle_colorbar)
        results_layout.addWidget(self.colorbar_check)
        
        # Value range controls
        results_layout.addWidget(QLabel("Value Range:"))
        
        range_layout = QHBoxLayout()
        self.min_spin = QDoubleSpinBox()
        self.min_spin.setDecimals(3)
        self.min_spin.setRange(-999999, 999999)
        self.min_spin.valueChanged.connect(self.update_range)
        range_layout.addWidget(QLabel("Min:"))
        range_layout.addWidget(self.min_spin)
        
        self.max_spin = QDoubleSpinBox()
        self.max_spin.setDecimals(3)
        self.max_spin.setRange(-999999, 999999)
        self.max_spin.valueChanged.connect(self.update_range)
        range_layout.addWidget(QLabel("Max:"))
        range_layout.addWidget(self.max_spin)
        
        results_layout.addLayout(range_layout)
        
        auto_range_btn = QPushButton("Auto Range")
        auto_range_btn.clicked.connect(self.auto_range)
        results_layout.addWidget(auto_range_btn)
        
        control_layout.addWidget(results_group)
        
        # Display options group
        display_group = QGroupBox("Display Options")
        display_layout = QVBoxLayout(display_group)
        
        # Show edges
        self.edges_check = QCheckBox("Show Edges")
        self.edges_check.toggled.connect(self.toggle_edges)
        display_layout.addWidget(self.edges_check)
        
        # Wireframe mode
        self.wireframe_check = QCheckBox("Wireframe Mode")
        self.wireframe_check.toggled.connect(self.toggle_wireframe)
        display_layout.addWidget(self.wireframe_check)
        
        # Opacity
        display_layout.addWidget(QLabel("Opacity:"))
        self.opacity_slider = QSlider(Qt.Horizontal)
        self.opacity_slider.setMinimum(10)
        self.opacity_slider.setMaximum(100)
        self.opacity_slider.setValue(100)
        self.opacity_slider.valueChanged.connect(self.change_opacity)
        display_layout.addWidget(self.opacity_slider)
        
        # Reset view
        reset_btn = QPushButton("Reset View")
        reset_btn.clicked.connect(self.reset_view)
        display_layout.addWidget(reset_btn)
        
        control_layout.addWidget(display_group)
        
        # Mesh info group
        info_group = QGroupBox("Mesh Information")
        info_layout = QVBoxLayout(info_group)
        
        self.info_label = QLabel("No mesh loaded")
        self.info_label.setWordWrap(True)
        info_layout.addWidget(self.info_label)
        
        control_layout.addWidget(info_group)
        
        # Add stretch
        control_layout.addStretch()
        
        main_layout.addWidget(control_panel)

    def setup_3d_viewer(self, main_layout):
        # 3D viewer widget
        viewer_widget = QWidget()
        viewer_layout = QVBoxLayout(viewer_widget)
        
        # PyVista Qt interactor
        self.plotter = QtInteractor(viewer_widget)
        viewer_layout.addWidget(self.plotter.interactor)
        
        # Configure plotter
        self.plotter.set_background('white')
        self.plotter.show_axes()
        
        main_layout.addWidget(viewer_widget)

    def setup_menu(self):
        menubar = self.menuBar()
        
        # File menu
        file_menu = menubar.addMenu('File')
        
        open_action = QAction('Open Standard Mesh File', self)
        open_action.setShortcut('Ctrl+O')
        open_action.triggered.connect(self.load_mesh_file)
        file_menu.addAction(open_action)
        
        open_dat_action = QAction('Open DAT Mesh File', self)
        open_dat_action.setShortcut('Ctrl+D')
        open_dat_action.triggered.connect(self.load_dat_file)
        file_menu.addAction(open_dat_action)
        
        sample_action = QAction('Create Sample Data', self)
        sample_action.triggered.connect(self.create_sample_data)
        file_menu.addAction(sample_action)

    def load_dat_file(self):
        """Load DAT format mesh file"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, 
            "Open DAT Mesh File", 
            "", 
            "DAT Files (*.dat);;All Files (*)"
        )
        
        if file_path:
            try:
                self.status_bar.showMessage("Loading DAT mesh file...")
                QApplication.processEvents()
                
                # Show progress dialog for large files
                progress = QProgressDialog("Parsing DAT file...", "Cancel", 0, 100, self)
                progress.setWindowModality(Qt.WindowModal)
                progress.show()
                QApplication.processEvents()
                
                progress.setValue(25)
                QApplication.processEvents()
                
                # Load DAT mesh
                mesh = self.dat_reader.read_dat_file(file_path)
                
                progress.setValue(75)
                QApplication.processEvents()
                
                # Since DAT files typically don't contain results, create some sample results
                # You can modify this part to load actual results if your DAT files contain them
                self.result_arrays = {}
                
                progress.setValue(100)
                progress.close()
                
                self.display_mesh(mesh)
                self.file_label.setText(f"DAT Loaded: {os.path.basename(file_path)}")
                self.status_bar.showMessage(f"Successfully loaded DAT file: {os.path.basename(file_path)}")
                
            except Exception as e:
                if 'progress' in locals():
                    progress.close()
                QMessageBox.critical(self, "Error Loading DAT File", 
                                   f"Error loading DAT file: {str(e)}")
                self.status_bar.showMessage(f"Error loading DAT file: {str(e)}")

    def create_sample_data(self):
        """Create sample meshed data with multiple result fields"""
        try:
            # Create a sample mesh (sphere with some complexity)
            sphere = pv.Sphere(radius=1.0, phi_resolution=30, theta_resolution=30)
            
            # Add some sample result data
            n_points = sphere.n_points
            
            # Stress results (simulate Von Mises stress)
            np.random.seed(42)  # For reproducible results
            stress = np.random.uniform(0, 100, n_points)
            # Add some pattern - higher stress near certain areas
            coords = sphere.points
            stress += 50 * np.exp(-((coords[:, 0]**2 + coords[:, 1]**2 + coords[:, 2]**2)))
            
            # Temperature results
            temperature = 20 + 80 * (coords[:, 2] + 1) / 2  # Temperature gradient from bottom to top
            temperature += np.random.normal(0, 5, n_points)  # Add some noise
            
            # Displacement magnitude
            displacement = np.sqrt(coords[:, 0]**2 + coords[:, 1]**2) * 0.1
            displacement += np.random.uniform(0, 0.05, n_points)
            
            # Pressure
            pressure = 10 + 5 * np.sin(coords[:, 0] * np.pi) * np.cos(coords[:, 1] * np.pi)
            
            # Add results to mesh
            sphere['Von_Mises_Stress'] = stress
            sphere['Temperature'] = temperature
            sphere['Displacement'] = displacement
            sphere['Pressure'] = pressure
            
            # Store results info
            self.result_arrays = {
                'Von_Mises_Stress': {'units': 'MPa', 'type': 'Stress'},
                'Temperature': {'units': '°C', 'type': 'Thermal'},
                'Displacement': {'units': 'mm', 'type': 'Mechanical'},
                'Pressure': {'units': 'Pa', 'type': 'Loading'}
            }
            
            self.display_mesh(sphere)
            self.file_label.setText("Sample FEA data (Sphere with stress, temperature, displacement, pressure)")
            self.status_bar.showMessage("Sample data created successfully")
            
        except Exception as e:
            self.status_bar.showMessage(f"Error creating sample data: {str(e)}")

    def load_mesh_file(self):
        """Load standard mesh file with results"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, 
            "Open Standard Mesh File", 
            "", 
            "VTK Files (*.vtk *.vtu *.vtp);;STL Files (*.stl);;All Files (*)"
        )
        
        if file_path:
            try:
                self.status_bar.showMessage("Loading mesh file...")
                QApplication.processEvents()
                
                # Load mesh
                mesh = pv.read(file_path)
                
                # Check for result arrays
                self.result_arrays = {}
                for array_name in mesh.array_names:
                    self.result_arrays[array_name] = {'units': '', 'type': 'Data'}
                
                self.display_mesh(mesh)
                self.file_label.setText(f"Standard Loaded: {os.path.basename(file_path)}")
                self.status_bar.showMessage(f"Successfully loaded {os.path.basename(file_path)}")
                
            except Exception as e:
                self.status_bar.showMessage(f"Error loading file: {str(e)}")

    def display_mesh(self, mesh):
        """Display mesh with results"""
        self.current_mesh = mesh
        
        # Update results combo
        self.results_combo.clear()
        self.results_combo.addItem("None (Geometry Only)")
        
        for array_name in self.result_arrays.keys():
            if array_name in mesh.array_names:
                self.results_combo.addItem(array_name)
        
        # Update mesh info
        info_text = f"Points: {mesh.n_points:,}\n"
        info_text += f"Cells: {mesh.n_cells:,}\n"
        info_text += f"Result Fields: {len(self.result_arrays)}\n"
        
        # Add mesh bounds info
        bounds = mesh.bounds
        info_text += f"Bounds:\n"
        info_text += f"  X: [{bounds[0]:.2f}, {bounds[1]:.2f}]\n"
        info_text += f"  Y: [{bounds[2]:.2f}, {bounds[3]:.2f}]\n"
        info_text += f"  Z: [{bounds[4]:.2f}, {bounds[5]:.2f}]"
        
        self.info_label.setText(info_text)
        
        # Display mesh
        self.update_display()
        
        # Set default result if available
        if len(self.result_arrays) > 0:
            first_result = list(self.result_arrays.keys())[0]
            self.results_combo.setCurrentText(first_result)

    def update_display(self):
        """Update the mesh display"""
        if not self.current_mesh:
            return
        
        self.plotter.clear()
        
        # Get current result field
        result_field = self.results_combo.currentText()
        
        if result_field == "None (Geometry Only)" or result_field == "":
            # Show geometry only
            self.plotter.add_mesh(
                self.current_mesh,
                show_edges=self.edges_check.isChecked(),
                style='wireframe' if self.wireframe_check.isChecked() else 'surface',
                opacity=self.opacity_slider.value() / 100.0,
                color='lightblue'
            )
        else:
            # Show with results
            if result_field in self.current_mesh.array_names:
                # Get color range
                clim = [self.min_spin.value(), self.max_spin.value()]
                
                self.plotter.add_mesh(
                    self.current_mesh,
                    scalars=result_field,
                    show_edges=self.edges_check.isChecked(),
                    style='wireframe' if self.wireframe_check.isChecked() else 'surface',
                    opacity=self.opacity_slider.value() / 100.0,
                    cmap=self.colormap_combo.currentText(),
                    clim=clim,
                    show_scalar_bar=self.colorbar_check.isChecked(),
                    scalar_bar_args={'title': f'{result_field}'}
                )
        
        if hasattr(self, '_first_display'):
            pass  # Don't reset camera after first display
        else:
            self.plotter.reset_camera()
            self._first_display = True

    def change_result_field(self, field_name):
        """Change the displayed result field"""
        if field_name and field_name != "None (Geometry Only)" and self.current_mesh:
            if field_name in self.current_mesh.array_names:
                # Update range controls
                data = self.current_mesh[field_name]
                self.min_spin.setValue(float(np.min(data)))
                self.max_spin.setValue(float(np.max(data)))
                
        self.update_display()

    def change_colormap(self):
        """Change colormap"""
        self.update_display()

    def toggle_colorbar(self):
        """Toggle colorbar visibility"""
        self.update_display()

    def toggle_edges(self):
        """Toggle edge visibility"""
        self.update_display()

    def toggle_wireframe(self):
        """Toggle wireframe mode"""
        self.update_display()

    def change_opacity(self):
        """Change opacity"""
        self.update_display()

    def update_range(self):
        """Update color range"""
        self.update_display()

    def auto_range(self):
        """Auto-set the color range"""
        result_field = self.results_combo.currentText()
        if result_field != "None (Geometry Only)" and self.current_mesh:
            if result_field in self.current_mesh.array_names:
                data = self.current_mesh[result_field]
                self.min_spin.setValue(float(np.min(data)))
                self.max_spin.setValue(float(np.max(data)))

    def reset_view(self):
        """Reset camera view"""
        self.plotter.reset_camera()

def main():
    # Check for required libraries
    try:
        import pyvista
        import pyvistaqt
        import numpy
    except ImportError as e:
        print(f"Missing required library: {e}")
        print("Install with: pip install pyvista pyvistaqt numpy")
        return
    
    # Create application
    app = QApplication(sys.argv)
    
    # Create and show main window
    viewer = MeshResultsViewer()
    viewer.show()
    
    print("Enhanced Mesh Results Viewer started!")
    print("- Sample data loaded automatically")
    print("- Load standard mesh files (VTK/VTU/STL)")
    print("- Load DAT format mesh files")
    print("- Try different result fields and color maps")
    
    # Run application
    sys.exit(app.exec())

if __name__ == '__main__':
    main()