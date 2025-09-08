import sys
import numpy as np
import pyvista as pv
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QHBoxLayout,
    QVBoxLayout, QCheckBox, QSlider, QLabel, QPushButton,
    QRadioButton, QButtonGroup, QTableView, QHeaderView
)
from PySide6.QtGui import QStandardItemModel, QStandardItem
from PySide6.QtCore import Qt
from pyvistaqt import BackgroundPlotter


class ControlPanel(QWidget):
    def __init__(self, mesh_viewer):
        super().__init__()
        self.mesh_viewer = mesh_viewer
        self.table_model = None
        self.table_view = None
        self.visible_count_label = None
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout()

        # Title
        title_label = QLabel("Cross-Section Controls")
        title_label.setStyleSheet("font-weight: bold; font-size: 14px; margin-bottom: 10px;")
        layout.addWidget(title_label)

        # Axis selection checkboxes
        layout.addWidget(QLabel("Select Axes for Cross-Sectioning:"))

        self.x_checkbox = QCheckBox("X-Axis (YZ plane)")
        self.y_checkbox = QCheckBox("Y-Axis (XZ plane)")
        self.z_checkbox = QCheckBox("Z-Axis (XY plane)")

        self.x_checkbox.stateChanged.connect(self.update_cross_sections)
        self.y_checkbox.stateChanged.connect(self.update_cross_sections)
        self.z_checkbox.stateChanged.connect(self.update_cross_sections)

        layout.addWidget(self.x_checkbox)
        layout.addWidget(self.y_checkbox)
        layout.addWidget(self.z_checkbox)

        # Sliders for cross-section position
        layout.addWidget(QLabel("\nCross-Section Position:"))

        # X-axis slider
        self.x_label = QLabel("X Position: 0.00")
        layout.addWidget(self.x_label)
        self.x_slider = QSlider(Qt.Horizontal)
        self.x_slider.setMinimum(-100)
        self.x_slider.setMaximum(100)
        self.x_slider.setValue(0)
        self.x_slider.valueChanged.connect(lambda v: self.update_position('x', v))
        layout.addWidget(self.x_slider)

        # Y-axis slider
        self.y_label = QLabel("Y Position: 0.00")
        layout.addWidget(self.y_label)
        self.y_slider = QSlider(Qt.Horizontal)
        self.y_slider.setMinimum(-100)
        self.y_slider.setMaximum(100)
        self.y_slider.setValue(0)
        self.y_slider.valueChanged.connect(lambda v: self.update_position('y', v))
        layout.addWidget(self.y_slider)

        # Z-axis slider
        self.z_label = QLabel("Z Position: 0.00")
        layout.addWidget(self.z_label)
        self.z_slider = QSlider(Qt.Horizontal)
        self.z_slider.setMinimum(-100)
        self.z_slider.setMaximum(100)
        self.z_slider.setValue(0)
        self.z_slider.valueChanged.connect(lambda v: self.update_position('z', v))
        layout.addWidget(self.z_slider)

        # -------- Rendering controls --------
        layout.addWidget(QLabel("\nRendering Mode:"))

        # Radio buttons (as requested names)
        self.wireFrameRBtn = QRadioButton("Wireframe")
        self.solidRadioBtn = QRadioButton("Solid")
        self.solidRadioBtn.setChecked(True)  # default

        # Group them to ensure mutual exclusivity
        self.render_group = QButtonGroup(self)
        self.render_group.addButton(self.wireFrameRBtn)
        self.render_group.addButton(self.solidRadioBtn)

        # Checkbox to show/hide mesh edges
        self.showMeshCheckBox = QCheckBox("Show Mesh Edges")
        self.showMeshCheckBox.setChecked(True)

        # Connect signals
        self.wireFrameRBtn.toggled.connect(self.set_render_mode_from_ui)
        self.solidRadioBtn.toggled.connect(self.set_render_mode_from_ui)
        self.showMeshCheckBox.stateChanged.connect(self.toggle_edges)

        layout.addWidget(self.wireFrameRBtn)
        layout.addWidget(self.solidRadioBtn)
        layout.addWidget(self.showMeshCheckBox)
        # -----------------------------------

        # Reset button
        reset_button = QPushButton("Reset View")
        reset_button.clicked.connect(self.reset_view)
        layout.addWidget(reset_button)

        # Instructions
        layout.addWidget(QLabel("\nInstructions:"))
        instructions = QLabel(
            "• Check axes to enable cross-sectioning\n"
            "• Use sliders to move cutting planes\n"
            "• Multiple axes can be selected\n"
            "• Wireframe/Solid to change style\n"
            "• Show Mesh Edges toggles edge overlay (mostly for Solid)\n"
            "• Use mouse to rotate, zoom, and pan\n"
            "• Right-click for camera options"
        )
        instructions.setStyleSheet("font-size: 10px; color: #666;")
        instructions.setWordWrap(True)
        layout.addWidget(instructions)

        # ---- NEW: Visible elements table ----
        self.visible_count_label = QLabel("Visible elements: 0")
        self.visible_count_label.setStyleSheet("font-weight: bold; margin-top: 6px;")
        layout.addWidget(self.visible_count_label)

        self.table_view = QTableView()
        self.table_model = QStandardItemModel(0, 4, self)
        self.table_model.setHorizontalHeaderLabels(["Row", "Cell ID", "Cell Type", "#Points"])
        self.table_view.setModel(self.table_model)
        self.table_view.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        self.table_view.setSelectionBehavior(QTableView.SelectRows)
        self.table_view.setEditTriggers(QTableView.NoEditTriggers)
        self.table_view.setMinimumHeight(200)
        layout.addWidget(self.table_view)
        # -------------------------------------

        layout.addStretch()  # Push everything to the top
        self.setLayout(layout)

        # Styling
        self.setStyleSheet("""
            QWidget {
                background-color: #f5f5f5;
                border: 2px solid #ddd;
                border-radius: 8px;
                padding: 15px;
                margin: 5px;
            }
            QCheckBox, QRadioButton {
                margin: 8px 0;
                font-size: 12px;
                font-weight: bold;
            }
            QCheckBox:checked, QRadioButton:checked {
                color: #2196F3;
            }
            QLabel {
                margin: 3px 0;
                font-size: 11px;
            }
            QSlider {
                margin: 8px 0;
            }
            QSlider::groove:horizontal {
                border: 1px solid #bbb;
                background: white;
                height: 10px;
                border-radius: 4px;
            }
            QSlider::handle:horizontal {
                background: #2196F3;
                border: 1px solid #5c5c5c;
                width: 18px;
                margin: -2px 0;
                border-radius: 3px;
            }
            QPushButton {
                background-color: #2196F3;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: bold;
                margin: 10px 0;
            }
            QPushButton:hover {
                background-color: #1976D2;
            }
            QPushButton:pressed {
                background-color: #0D47A1;
            }
        """)

    def update_cross_sections(self):
        x_enabled = self.x_checkbox.isChecked()
        y_enabled = self.y_checkbox.isChecked()
        z_enabled = self.z_checkbox.isChecked()
        self.mesh_viewer.update_cross_sections(x_enabled, y_enabled, z_enabled)

    def update_position(self, axis, position):
        # Convert slider value (-100 to 100) to mesh coordinate space [-1, 1]
        normalized_pos = position / 100.0

        # Update label
        if axis == 'x':
            self.x_label.setText(f"X Position: {normalized_pos:.2f}")
        elif axis == 'y':
            self.y_label.setText(f"Y Position: {normalized_pos:.2f}")
        elif axis == 'z':
            self.z_label.setText(f"Z Position: {normalized_pos:.2f}")

        self.mesh_viewer.update_cross_section_position(axis, normalized_pos)

    def reset_view(self):
        self.mesh_viewer.reset_camera()

    # --- UI handlers for rendering controls ---
    def set_render_mode_from_ui(self, checked):
        if not checked:
            return
        if self.wireFrameRBtn.isChecked():
            self.mesh_viewer.set_render_mode("wireframe")
        elif self.solidRadioBtn.isChecked():
            self.mesh_viewer.set_render_mode("surface")  # PyVista 'solid' is 'surface'

    def toggle_edges(self, state):
        self.mesh_viewer.set_show_edges(state == Qt.Checked)
    # ------------------------------------------

    # ---- NEW: populate/refresh the table with currently visible elements ----
    def populate_table(self, mesh: pv.DataSet | None):
        # Clear model
        self.table_model.removeRows(0, self.table_model.rowCount())

        if mesh is None or mesh.n_cells == 0:
            self.visible_count_label.setText("Visible elements: 0")
            return

        n_cells = mesh.n_cells

        # Try to fetch original IDs if present; otherwise fallback to sequential
        if 'cell_id' in mesh.cell_data:
            ids = np.asarray(mesh.cell_data['cell_id']).ravel()
            if ids.shape[0] != n_cells:
                ids = np.arange(n_cells)
        else:
            ids = np.arange(n_cells)

        # Cell types (fallback to numeric if name lookup fails)
        try:
            # pv.CellType is available in recent PyVista
            type_names = []
            for t in np.asarray(mesh.celltypes):
                try:
                    type_names.append(pv.CellType(t).name)
                except Exception:
                    type_names.append(str(int(t)))
        except Exception:
            type_names = ["" for _ in range(n_cells)]

        # Number of points per cell
        try:
            # Works for polydata/unstructured grids in PyVista >= 0.43
            # If not available, we’ll leave it blank.
            npts_per_cell = mesh.n_points_per_cell
            if npts_per_cell is None or len(npts_per_cell) != n_cells:
                npts_per_cell = ["" for _ in range(n_cells)]
        except Exception:
            npts_per_cell = ["" for _ in range(n_cells)]

        # Fill model
        for row in range(n_cells):
            items = [
                QStandardItem(str(row)),
                QStandardItem(str(int(ids[row]))),
                QStandardItem(str(type_names[row])),
                QStandardItem(str(npts_per_cell[row])),
            ]
            for it in items:
                it.setEditable(False)
            self.table_model.appendRow(items)

        self.visible_count_label.setText(f"Visible elements: {n_cells}")


class MeshViewer:
    def __init__(self, plotter, on_updated=None):
        self.plotter = plotter
        self.on_updated = on_updated  # callback(mesh) to notify UI

        self.original_mesh = None
        self.current_mesh = None

        # Cross-section states
        self.x_enabled = False
        self.y_enabled = False
        self.z_enabled = False
        self.x_position = 0.0
        self.y_position = 0.0
        self.z_position = 0.0

        # Rendering states
        self.render_mode = "surface"  # 'surface' or 'wireframe'
        self.show_edges = True

        # Create sample mesh
        self.create_sample_mesh()
        self.setup_scene()

        # Initial UI push
        self._notify_updated()

    def create_sample_mesh(self):
        # Try example meshes; fall back to composed primitives
        try:
            mesh = pv.examples.load_bunny().scale(10)
        except Exception:
            try:
                mesh = pv.examples.load_cow().scale(0.5)
            except Exception:
                # Fallback: combine a few primitives
                sphere = pv.Sphere(radius=1.0, theta_resolution=30, phi_resolution=30)
                torus = pv.ParametricTorus(u_res=24, v_res=24).scale(0.5)
                cylinder = pv.Cylinder(radius=0.3, height=1.5, resolution=24).translate([0.5, 0.5, 0])
                cone = pv.Cone(radius=0.4, height=0.8, resolution=24).translate([-0.5, -0.5, 0])
                mesh = sphere + torus + cylinder + cone

        # Ensure we have cell IDs that survive filters
        if mesh.n_cells > 0:
            mesh.cell_data['cell_id'] = np.arange(mesh.n_cells, dtype=np.int64)

        self.original_mesh = mesh
        self.current_mesh = self.original_mesh.copy()

    def setup_scene(self):
        # Clear the plotter and draw
        self.plotter.clear()

        # Add the mesh with styling
        self.plotter.add_mesh(
            self.current_mesh,
            color='lightblue',
            opacity=0.9,
            style=self.render_mode,      # 'surface' or 'wireframe'
            show_edges=self.show_edges,
            edge_color='navy',
            line_width=1,
            smooth_shading=True
        )

        # Axes and background
        self.plotter.add_axes(interactive=True, line_width=5)
        self.plotter.set_background('white')

        # Camera: use valid PyVista shortcut
        self.plotter.camera_position = 'iso'

        # Optional quality improvements
        try:
            self.plotter.enable_anti_aliasing()
        except Exception:
            pass

    def update_cross_sections(self, x_enabled, y_enabled, z_enabled):
        self.x_enabled = x_enabled
        self.y_enabled = y_enabled
        self.z_enabled = z_enabled
        self.apply_cross_sections()

    def update_cross_section_position(self, axis, position):
        if axis == 'x':
            self.x_position = position
        elif axis == 'y':
            self.y_position = position
        elif axis == 'z':
            self.z_position = position
        self.apply_cross_sections()

    # ---- rendering toggles ----
    def set_render_mode(self, mode: str):
        mode = "surface" if mode.lower() in ("solid", "surface") else "wireframe"
        self.render_mode = mode
        self.apply_cross_sections()

    def set_show_edges(self, show: bool):
        self.show_edges = bool(show)
        self.apply_cross_sections()
    # ---------------------------

    def apply_cross_sections(self):
        # Start with the original mesh
        result_mesh = self.original_mesh.copy()

        # Apply cross-sections (invert=False: keep side toward normal)
        # Note: cell_data (including 'cell_id') is preserved by VTK filters.
        if self.x_enabled:
            normal = [1, 0, 0]
            origin = [self.x_position, 0, 0]
            result_mesh = result_mesh.clip(normal=normal, origin=origin, invert=False)

        if self.y_enabled:
            normal = [0, 1, 0]
            origin = [0, self.y_position, 0]
            result_mesh = result_mesh.clip(normal=normal, origin=origin, invert=False)

        if self.z_enabled:
            normal = [0, 0, 1]
            origin = [0, 0, self.z_position]
            result_mesh = result_mesh.clip(normal=normal, origin=origin, invert=False)

        self.current_mesh = result_mesh

        # Redraw
        self.plotter.clear()

        if self.current_mesh.n_points > 0:
            self.plotter.add_mesh(
                self.current_mesh,
                color='lightblue',
                opacity=0.9,
                style=self.render_mode,      # wireframe or surface
                show_edges=self.show_edges,
                edge_color='navy',
                line_width=1,
                smooth_shading=True
            )

        self.add_cutting_planes()
        self.plotter.add_axes(interactive=True, line_width=5)

        # Notify UI (e.g., to refresh the table)
        self._notify_updated()

    def add_cutting_planes(self):
        plane_size = 3.0

        if self.x_enabled:
            plane = pv.Plane(
                center=[self.x_position, 0, 0],
                direction=[1, 0, 0],
                i_size=plane_size, j_size=plane_size
            )
            self.plotter.add_mesh(plane, color='red', opacity=0.2, name='x_plane')

        if self.y_enabled:
            plane = pv.Plane(
                center=[0, self.y_position, 0],
                direction=[0, 1, 0],
                i_size=plane_size, j_size=plane_size
            )
            self.plotter.add_mesh(plane, color='green', opacity=0.2, name='y_plane')

        if self.z_enabled:
            plane = pv.Plane(
                center=[0, 0, self.z_position],
                direction=[0, 0, 1],
                i_size=plane_size, j_size=plane_size
            )
            self.plotter.add_mesh(plane, color='blue', opacity=0.2, name='z_plane')

    def reset_camera(self):
        self.plotter.camera_position = 'iso'
        self.plotter.reset_camera()
        self._notify_updated()

    # ---- helper to notify the UI when mesh changes ----
    def _notify_updated(self):
        if callable(self.on_updated):
            try:
                self.on_updated(self.current_mesh)
            except Exception:
                pass


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PyVista 3D Mesh Cross-Section Viewer")
        self.setGeometry(100, 100, 1200, 700)

        # Central widget and layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)

        # PyVista BackgroundPlotter embedded (hidden window, we use its Qt window)
        self.plotter = BackgroundPlotter(show=False)

        # Mesh viewer logic (pass callback to refresh table)
        self.mesh_viewer = MeshViewer(self.plotter, on_updated=self.on_mesh_updated)

        # Control panel (left)
        self.control_panel = ControlPanel(self.mesh_viewer)
        self.control_panel.setMaximumWidth(320)
        self.control_panel.setMinimumWidth(280)

        # Add widgets to main layout
        main_layout.addWidget(self.control_panel)
        main_layout.addWidget(self.plotter.app_window)

        # Stretch: control panel fixed, 3D view expands
        main_layout.setStretch(0, 0)
        main_layout.setStretch(1, 1)

    # Called whenever the mesh changes; updates the table
    def on_mesh_updated(self, mesh: pv.DataSet | None):
        self.control_panel.populate_table(mesh)


def main():
    # Optional theme
    pv.set_plot_theme("document")

    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
