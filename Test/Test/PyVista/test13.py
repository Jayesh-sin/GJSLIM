from __future__ import annotations

import os
import sys
import numpy as np

# Make sure QtPy selects PySide6
os.environ.setdefault("QT_API", "pyside6")

from PySide6 import QtCore, QtWidgets
from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QGroupBox,
    QFormLayout,
    QHBoxLayout,
    QVBoxLayout,
    QLabel,
    QComboBox,
    QDoubleSpinBox,
    QPushButton,
    QDialog,
    QDialogButtonBox,
    QLineEdit,
    QMessageBox,
)
import pyvista as pv
from pyvistaqt import QtInteractor


class ManualDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Manual Input")
        self.name_edit = QLineEdit(self)
        self.value_spin = QDoubleSpinBox(self)
        self.value_spin.setRange(-1e12, 1e12)
        self.value_spin.setDecimals(6)
        self.value_spin.setSingleStep(0.1)
        self.value_spin.setValue(1.0)

        form = QFormLayout()
        form.addRow("User name:", self.name_edit)
        form.addRow("Static value:", self.value_spin)

        buttons = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel, parent=self)
        buttons.accepted.connect(self.accept)
        buttons.rejected.connect(self.reject)

        layout = QVBoxLayout(self)
        layout.addLayout(form)
        layout.addWidget(buttons)

    @property
    def user_name(self) -> str:
        return self.name_edit.text().strip()

    @property
    def static_value(self) -> float:
        return float(self.value_spin.value())


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Criteria Filter (PySide6 + PyVista)")
        self.resize(1220, 820)

        # ====== Build the UI ======
        central = QWidget(self)
        self.setCentralWidget(central)

        self.plotter = QtInteractor(central)
        self.plotter.set_background("white")

        # Controls panel
        ctrl_box = QGroupBox("Controls", central)
        form = QFormLayout()
        ctrl_box.setLayout(form)

        # Display mode
        self.mode_combo = QComboBox()
        self.mode_combo.addItems(["Ratio filter (C1/C2 > SF)", "Show single field"])
        self.mode_combo.currentIndexChanged.connect(self.update_visualization)
        form.addRow("Display mode:", self.mode_combo)

        # Field to show (used when mode == "Show single field")
        self.combo_show = QComboBox()
        self.combo_show.addItems(["Stress", "Fatigue", "Temperature"])
        self.combo_show.currentIndexChanged.connect(self.update_visualization)
        form.addRow("Field to show:", self.combo_show)

        # Criteria 1 (includes Manual…)
        self.combo_c1 = QComboBox()
        self.combo_c1.addItems(["Stress", "Fatigue", "Temperature", "Manual…"])
        self.combo_c1.currentIndexChanged.connect(self.on_c1_changed)
        form.addRow("Criteria 1:", self.combo_c1)

        # Criteria 2 (stress/fatigue/temperature)
        self.combo_c2 = QComboBox()
        self.combo_c2.addItems(["Stress", "Fatigue", "Temperature"])
        self.combo_c2.currentIndexChanged.connect(self.update_visualization)
        form.addRow("Criteria 2:", self.combo_c2)

        # Safety factor
        self.sf_spin = QDoubleSpinBox()
        self.sf_spin.setRange(0.000001, 1e6)
        self.sf_spin.setDecimals(6)
        self.sf_spin.setSingleStep(0.1)
        self.sf_spin.setValue(1.5)
        self.sf_spin.valueChanged.connect(self.update_visualization)
        form.addRow("Safety factor:", self.sf_spin)

        # Buttons
        btn_apply = QPushButton("Apply / Update")
        btn_apply.clicked.connect(self.update_visualization)
        form.addRow(btn_apply)

        btn_reset = QPushButton("Reset Camera")
        btn_reset.clicked.connect(self.plotter.reset_camera)
        form.addRow(btn_reset)

        # Status
        self.status_lbl = QLabel("")
        self.status_lbl.setWordWrap(True)
        form.addRow(self.status_lbl)

        # Layout
        layout = QHBoxLayout(central)
        left_col = QVBoxLayout()
        left_col.addWidget(ctrl_box)
        left_col.addStretch(1)
        layout.addLayout(left_col, 0)
        layout.addWidget(self.plotter, 1)

        # ====== Create mesh & fields ======
        self.mesh = self._make_mesh_and_fields()
        self.outline_actor = None
        self.threshold_actor = None
        self.full_actor = None

        self.outline_actor = self.plotter.add_mesh(
            self.mesh.outline(), color="black", line_width=1
        )

        # Initial render
        self.update_visualization()

    # ---------- Mesh & fields ----------
    def _make_mesh_and_fields(self):
        # Use ImageData (uniform grid) — dimensions are POINT dims
        nx, ny, nz = 28, 14, 12
        spacing = (1.0, 1.0, 1.0)
        grid = pv.ImageData(
            dimensions=(nx, ny, nz),
            spacing=spacing,
            origin=(0.0, 0.0, 0.0),
        )

        centers = grid.cell_centers().points
        x, y, z = centers[:, 0], centers[:, 1], centers[:, 2]

        # Synthetic scalar fields (strictly positive)
        stress = (0.02 * x**2 + 0.3 * np.maximum(y, 0) + 0.4 * np.sin(0.2 * z) + 2.0)
        fatigue = (0.6 * np.abs(np.sin(0.15 * x) * np.cos(0.1 * y)) + 0.02 * z + 0.8)
        temperature = (20.0 + 0.5 * x + 0.2 * y + 0.8 * np.sin(0.1 * x) * np.cos(0.1 * z))

        eps = 1e-9
        stress = np.clip(stress, eps, None)
        fatigue = np.clip(fatigue, eps, None)
        temperature = np.clip(temperature, eps, None)

        grid.cell_data["Stress"] = stress
        grid.cell_data["Fatigue"] = fatigue
        grid.cell_data["Temperature"] = temperature

        return grid

    # ---------- Helper ----------
    def _get_cell_field(self, name: str) -> np.ndarray:
        if name in self.mesh.cell_data:
            return self.mesh.cell_data[name]
        raise KeyError(f"Field '{name}' not found in cell_data.")

    # ---------- Manual selection handling ----------
    def on_c1_changed(self, idx: int):
        text = self.combo_c1.currentText()
        if text == "Manual…":
            dlg = ManualDialog(self)
            if dlg.exec() == QDialog.Accepted:
                if not dlg.user_name:
                    QMessageBox.warning(self, "Missing name", "Please enter a user name.")
                    self.combo_c1.setCurrentIndex(0)
                    return

                new_field_name = f"Manual:{dlg.user_name}"
                count = self.mesh.n_cells
                self.mesh.cell_data[new_field_name] = np.full(count, dlg.static_value, dtype=float)

                # Insert into Criteria 1 (before "Manual…") and also into "Field to show"
                manual_index = self.combo_c1.findText("Manual…")
                insert_at = manual_index if manual_index >= 0 else self.combo_c1.count()
                self.combo_c1.insertItem(insert_at, new_field_name)

                # Add to the "show field" list if not already present
                if self.combo_show.findText(new_field_name) < 0:
                    self.combo_show.addItem(new_field_name)

                # Select the new field for Criteria 1
                self.combo_c1.setCurrentText(new_field_name)
                self.update_visualization()
            else:
                if self.combo_c1.count() > 1:
                    self.combo_c1.setCurrentIndex(0)

    # ---------- Visualization update ----------
    def update_visualization(self):
        try:
            mode_idx = self.mode_combo.currentIndex()
            # Clean up old actors depending on mode
            if mode_idx == 0:
                # Ratio mode: remove full-mesh actor if present
                if self.full_actor is not None:
                    try:
                        self.plotter.remove_actor(self.full_actor)
                    except Exception:
                        pass
                    self.full_actor = None

                c1_name = self.combo_c1.currentText()
                c2_name = self.combo_c2.currentText()
                sf = float(self.sf_spin.value())

                if c1_name == "Manual…":
                    c1_name = "Stress"

                try:
                    c1 = self._get_cell_field(c1_name)
                except KeyError:
                    c1_name = "Stress"
                    c1 = self._get_cell_field(c1_name)

                c2 = self._get_cell_field(c2_name)

                with np.errstate(divide="ignore", invalid="ignore"):
                    ratio = np.divide(c1, c2)
                    ratio[~np.isfinite(ratio)] = 0.0

                self.mesh.cell_data["ratio"] = ratio

                selected = self.mesh.threshold(value=sf, scalars="ratio", preference="cell")

                # Replace prior threshold actor
                if self.threshold_actor is not None:
                    try:
                        self.plotter.remove_actor(self.threshold_actor)
                    except Exception:
                        pass
                    self.threshold_actor = None

                if self.outline_actor is None:
                    self.outline_actor = self.plotter.add_mesh(self.mesh.outline(), color="black", line_width=1)

                if selected.n_cells > 0:
                    self.threshold_actor = self.plotter.add_mesh(
                        selected,
                        scalars=c2_name,
                        show_edges=True,
                        edge_color="black",
                        cmap="viridis",
                        clim=[float(np.min(c2)), float(np.max(c2))],
                        scalar_bar_args={"title": c2_name},
                    )
                    self.status_lbl.setText(
                        f"Showing {selected.n_cells} / {self.mesh.n_cells} cells with "
                        f"({c1_name} / {c2_name}) > SafetyFactor ({sf:g})."
                    )
                else:
                    self.status_lbl.setText(
                        f"No cells satisfy ({c1_name} / {c2_name}) > SafetyFactor ({sf:g})."
                    )

            else:
                # Show single field mode: remove thresholded actor if present
                if self.threshold_actor is not None:
                    try:
                        self.plotter.remove_actor(self.threshold_actor)
                    except Exception:
                        pass
                    self.threshold_actor = None

                show_name = self.combo_show.currentText()
                try:
                    arr = self._get_cell_field(show_name)
                except KeyError:
                    show_name = "Stress"
                    arr = self._get_cell_field(show_name)

                # Replace prior full actor
                if self.full_actor is not None:
                    try:
                        self.plotter.remove_actor(self.full_actor)
                    except Exception:
                        pass
                    self.full_actor = None

                self.full_actor = self.plotter.add_mesh(
                    self.mesh,
                    scalars=show_name,
                    show_edges=False,
                    cmap="viridis",
                    clim=[float(np.min(arr)), float(np.max(arr))],
                    scalar_bar_args={"title": show_name},
                )

                self.status_lbl.setText(f"Showing entire mesh colored by '{show_name}'.")

                if self.outline_actor is None:
                    self.outline_actor = self.plotter.add_mesh(self.mesh.outline(), color="black", line_width=1)

            self.plotter.reset_camera_clipping_range()
            self.plotter.render()

        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to update visualization:\n{e}")


if __name__ == "__main__":
    pv.global_theme.smooth_shading = True
    app = QApplication(sys.argv)
    win = MainWindow()
    win.show()
    sys.exit(app.exec())
