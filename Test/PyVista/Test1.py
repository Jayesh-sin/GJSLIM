import sys
import os
import numpy as np
from PySide6.QtWidgets import (QApplication, QMainWindow, QVBoxLayout, 
                               QHBoxLayout, QWidget, QPushButton, QFileDialog,
                               QLabel, QStatusBar, QComboBox, QGroupBox,
                               QSlider, QCheckBox, QDoubleSpinBox, QSpinBox)
from PySide6.QtCore import Qt
from PySide6.QtGui import QAction

import pyvista as pv
from pyvistaqt import QtInteractor

class MeshResultsViewer(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Mesh Results Viewer - PyVista + PySide6")
        self.setGeometry(100, 100, 1400, 900)
        
        # Initialize variables
        self.current_mesh = None
        self.result_arrays = {}
        self.current_result = None
        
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
        
        load_mesh_btn = QPushButton("Load Mesh File (VTK/VTU/STL)")
        load_mesh_btn.clicked.connect(self.load_mesh_file)
        file_layout.addWidget(load_mesh_btn)
        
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
        
        open_action = QAction('Open Mesh File', self)
        open_action.setShortcut('Ctrl+O')
        open_action.triggered.connect(self.load_mesh_file)
        file_menu.addAction(open_action)
        
        sample_action = QAction('Create Sample Data', self)
        sample_action.triggered.connect(self.create_sample_data)
        file_menu.addAction(sample_action)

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
        """Load mesh file with results"""
        file_path, _ = QFileDialog.getOpenFileName(
            self, 
            "Open Mesh File", 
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
                self.file_label.setText(f"Loaded: {os.path.basename(file_path)}")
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
        info_text += f"Result Fields: {len(self.result_arrays)}"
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
    
    print("Mesh Results Viewer started!")
    print("- Sample data loaded automatically")
    print("- Try different result fields and color maps")
    print("- Load your own VTK/VTU files with results")
    
    # Run application
    sys.exit(app.exec())

if __name__ == '__main__':
    main()