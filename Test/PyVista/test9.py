import sys
import numpy as np
import pyvista as pv
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QHBoxLayout,
    QVBoxLayout, QCheckBox, QSlider, QLabel, QPushButton,
    QRadioButton, QButtonGroup, QTableWidget, QTableWidgetItem
)
from PySide6.QtCore import Qt
from pyvistaqt import BackgroundPlotter


class ControlPanel(QWidget):
    def __init__(self, mesh_viewer):
        super().__init__()
        self.mesh_viewer = mesh_viewer
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout()

        # Title
        layout.addWidget(QLabel("Cross-Section Controls"))

        # Axis selection checkboxes
        self.x_checkbox = QCheckBox("X-Axis (YZ plane)")
        self.y_checkbox = QCheckBox("Y-Axis (XZ plane)")
        self.z_checkbox = QCheckBox("Z-Axis (XY plane)")
        for cb in (self.x_checkbox, self.y_checkbox, self.z_checkbox):
            cb.stateChanged.connect(self.update_cross_sections)
            layout.addWidget(cb)

        # Sliders
        layout.addWidget(QLabel("Cross-Section Position:"))

        self.x_label = QLabel("X: 0.00"); layout.addWidget(self.x_label)
        self.x_slider = QSlider(Qt.Horizontal); self._init_slider(self.x_slider, 'x'); layout.addWidget(self.x_slider)

        self.y_label = QLabel("Y: 0.00"); layout.addWidget(self.y_label)
        self.y_slider = QSlider(Qt.Horizontal); self._init_slider(self.y_slider, 'y'); layout.addWidget(self.y_slider)

        self.z_label = QLabel("Z: 0.00"); layout.addWidget(self.z_label)
        self.z_slider = QSlider(Qt.Horizontal); self._init_slider(self.z_slider, 'z'); layout.addWidget(self.z_slider)

        # Rendering mode (simple)
        layout.addWidget(QLabel("Rendering Mode:"))
        self.wireFrameRBtn = QRadioButton("Wireframe")
        self.solidRadioBtn = QRadioButton("Solid"); self.solidRadioBtn.setChecked(True)
        self.render_group = QButtonGroup(self)
        self.render_group.addButton(self.wireFrameRBtn)
        self.render_group.addButton(self.solidRadioBtn)
        self.wireFrameRBtn.toggled.connect(self.set_render_mode_from_ui)
        self.solidRadioBtn.toggled.connect(self.set_render_mode_from_ui)
        layout.addWidget(self.wireFrameRBtn)
        layout.addWidget(self.solidRadioBtn)

        # Reset
        reset_button = QPushButton("Reset View")
        reset_button.clicked.connect(self.reset_view)
        layout.addWidget(reset_button)

        # ---- Totals & visible stats ----
        self.total_elements_label = QLabel("Total elements: 0")
        self.total_nodes_label    = QLabel("Total nodes: 0")
        layout.addWidget(self.total_elements_label)
        layout.addWidget(self.total_nodes_label)

        self.visible_elements_label = QLabel("Visible elements: 0")
        self.visible_nodes_label    = QLabel("Visible nodes: 0")
        layout.addWidget(self.visible_elements_label)
        layout.addWidget(self.visible_nodes_label)
        # --------------------------------

        # ---- Simple table of visible cells ----
        self.table = QTableWidget(0, 2, self)
        self.table.setHorizontalHeaderLabels(["Row", "Cell ID"])
        self.table.setEditTriggers(QTableWidget.NoEditTriggers)
        layout.addWidget(self.table)
        # ---------------------------------------

        layout.addStretch()
        self.setLayout(layout)

    def set_totals(self, mesh: pv.DataSet | None):
        """Call once at startup (or when original mesh changes)."""
        if mesh is None:
            self.total_elements_label.setText("Total elements: 0")
            self.total_nodes_label.setText("Total nodes: 0")
            return
        self.total_elements_label.setText(f"Total elements: {mesh.n_cells}")
        self.total_nodes_label.setText(f"Total nodes: {mesh.n_points}")

    def _init_slider(self, slider, axis):
        slider.setMinimum(-100); slider.setMaximum(100); slider.setValue(0)
        slider.valueChanged.connect(lambda v: self.update_position(axis, v))

    def update_cross_sections(self):
        self.mesh_viewer.update_cross_sections(
            self.x_checkbox.isChecked(),
            self.y_checkbox.isChecked(),
            self.z_checkbox.isChecked()
        )

    def update_position(self, axis, position):
        p = position / 100.0
        if axis == 'x': self.x_label.setText(f"X: {p:.2f}")
        if axis == 'y': self.y_label.setText(f"Y: {p:.2f}")
        if axis == 'z': self.z_label.setText(f"Z: {p:.2f}")
        self.mesh_viewer.update_cross_section_position(axis, p)

    def reset_view(self):
        self.mesh_viewer.reset_camera()

    def set_render_mode_from_ui(self, checked):
        if not checked: return
        self.mesh_viewer.set_render_mode("wireframe" if self.wireFrameRBtn.isChecked() else "surface")

    # ---- called by MainWindow whenever mesh changes ----
    def refresh_table_and_visible_stats(self, mesh: pv.DataSet | None):
        # Visible stats
        n_cells = mesh.n_cells if mesh is not None else 0
        n_points = mesh.n_points if mesh is not None else 0
        self.visible_elements_label.setText(f"Visible elements: {n_cells}")
        self.visible_nodes_label.setText(f"Visible nodes: {n_points}")

        # Table
        self.table.setRowCount(0)
        if mesh is None or n_cells == 0:
            return

        # prefer original IDs if available
        if 'cell_id' in mesh.cell_data and len(mesh.cell_data['cell_id']) == n_cells:
            ids = np.asarray(mesh.cell_data['cell_id']).ravel()
        else:
            ids = np.arange(n_cells)

        self.table.setRowCount(n_cells)
        for i in range(n_cells):
            self.table.setItem(i, 0, QTableWidgetItem(str(i)))
            self.table.setItem(i, 1, QTableWidgetItem(str(int(ids[i]))))


class MeshViewer:
    def __init__(self, plotter, on_updated=None):
        self.plotter = plotter
        self.on_updated = on_updated

        self.original_mesh = None
        self.current_mesh = None

        # Cross-section states
        self.x_enabled = False; self.y_enabled = False; self.z_enabled = False
        self.x_position = 0.0; self.y_position = 0.0; self.z_position = 0.0

        # Rendering
        self.render_mode = "surface"

        self.create_sample_mesh()
        self.setup_scene()
        self._notify_updated()

    def create_sample_mesh(self):
        try:
            mesh = pv.examples.load_bunny().scale(10)
        except Exception:
            try:
                mesh = pv.examples.load_cow().scale(0.5)
            except Exception:
                mesh = pv.Sphere()

        # add persistent cell IDs
        if mesh.n_cells > 0 and 'cell_id' not in mesh.cell_data:
            mesh.cell_data['cell_id'] = np.arange(mesh.n_cells, dtype=np.int64)

        self.original_mesh = mesh
        self.current_mesh = mesh.copy()

    def setup_scene(self):
        self.plotter.clear()
        self.plotter.add_mesh(
            self.current_mesh,
            color='lightblue', opacity=0.9,
            style=self.render_mode, show_edges=True,
            edge_color='navy', line_width=1, smooth_shading=True
        )
        self.plotter.add_axes(interactive=True, line_width=5)
        self.plotter.set_background('white')
        self.plotter.camera_position = 'iso'
        try: self.plotter.enable_anti_aliasing()
        except Exception: pass

    def update_cross_sections(self, x_enabled, y_enabled, z_enabled):
        self.x_enabled, self.y_enabled, self.z_enabled = x_enabled, y_enabled, z_enabled
        self.apply_cross_sections()

    def update_cross_section_position(self, axis, position):
        if axis == 'x': self.x_position = position
        if axis == 'y': self.y_position = position
        if axis == 'z': self.z_position = position
        self.apply_cross_sections()

    def set_render_mode(self, mode: str):
        self.render_mode = "surface" if mode.lower() in ("surface", "solid") else "wireframe"
        self.apply_cross_sections()

    def apply_cross_sections(self):
        result = self.original_mesh.copy()

        if self.x_enabled:
            result = result.clip(normal=[1,0,0], origin=[self.x_position,0,0], invert=False)
        if self.y_enabled:
            result = result.clip(normal=[0,1,0], origin=[0,self.y_position,0], invert=False)
        if self.z_enabled:
            result = result.clip(normal=[0,0,1], origin=[0,0,self.z_position], invert=False)

        self.current_mesh = result

        self.plotter.clear()
        if self.current_mesh.n_points > 0:
            self.plotter.add_mesh(
                self.current_mesh,
                color='lightblue', opacity=0.9,
                style=self.render_mode, show_edges=True,
                edge_color='navy', line_width=1, smooth_shading=True
            )
        self.plotter.add_axes(interactive=True, line_width=5)
        self._notify_updated()

    def reset_camera(self):
        self.plotter.camera_position = 'iso'
        self.plotter.reset_camera()
        self._notify_updated()

    def _notify_updated(self):
        if callable(self.on_updated):
            try: self.on_updated(self.current_mesh)
            except Exception: pass


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PyVista 3D Mesh Cross-Section Viewer")
        self.setGeometry(100, 100, 1200, 700)

        central = QWidget(); self.setCentralWidget(central)
        main_layout = QHBoxLayout(central)

        self.plotter = BackgroundPlotter(show=False)
        self.mesh_viewer = MeshViewer(self.plotter, on_updated=self.on_mesh_updated)

        self.control_panel = ControlPanel(self.mesh_viewer)
        self.control_panel.setMaximumWidth(320)
        main_layout.addWidget(self.control_panel)
        main_layout.addWidget(self.plotter.app_window)
        main_layout.setStretch(1, 1)

        # Initialize totals from the original mesh
        self.control_panel.set_totals(self.mesh_viewer.original_mesh)

    def on_mesh_updated(self, mesh):
        self.control_panel.refresh_table_and_visible_stats(mesh)


def main():
    pv.set_plot_theme("document")
    app = QApplication(sys.argv)
    w = MainWindow()
    w.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
