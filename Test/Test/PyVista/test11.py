"""
Thresholding / Filtering UI with PySide6 + PyVista

Features:
- Value clipping: hide values outside a chosen threshold.
- Region highlighting: tint areas above/below/between limits.
- Isosurface extraction (for 3D-ish fields on the surface).

Notes:
- Uses actor.mapper.lookup_table & mapper.scalar_range (no set_cmap).
- Keeps API usage compatible across PyVista versions by avoiding
  update_scalar_bar_range(clim) calls; mapper.scalar_range drives the legend.
"""

import sys, math
from typing import Optional, Tuple

from PySide6 import QtCore, QtGui, QtWidgets
import pyvista as pv
from pyvistaqt import QtInteractor


# ------------------------ test data -----------------------------------------
def make_mesh(res: int = 96) -> pv.PolyData:
    """Triangulated sphere with a scalar field."""
    m = pv.Sphere(theta_resolution=res, phi_resolution=res, radius=1.0)
    return m


def attach_scalars(mesh: pv.PolyData, mode: str = "stress", t: float = 0.0) -> None:
    """Attach/update 'result' scalars for demo."""
    xyz = mesh.points
    x, y, z = xyz[:, 0], xyz[:, 1], xyz[:, 2]
    if mode == "stress":
        vals = (x**2 + 2 * y**2 + 3 * z**2) + 0.4 * math.sin(6 * t) * (x + y - z)
    elif mode == "temperature":
        vals = 50 + 25 * z + 10 * math.sin(8 * (x + t))
    else:  # displacement
        vals = (1 + 0.5 * math.sin(4 * t)) * (0.2 + 0.8 * (x - y))
    mesh["result"] = vals.astype(float)


# ------------------------ small helpers -------------------------------------
def set_cmap(actor, cmap: str = "viridis", flip: bool = False):
    lut = pv.LookupTable(cmap=cmap + ("_r" if flip else ""), n_values=256)
    actor.mapper.lookup_table = lut


def set_range_from_data(actor, rng: Optional[Tuple[float, float]] = None):
    """If rng is None, take it from the current data."""
    if rng is None:
        data = actor.mapper.dataset.active_scalars
        if data is None or len(data) == 0:
            return
        vmin, vmax = float(data.min()), float(data.max())
    else:
        vmin, vmax = float(rng[0]), float(rng[1])
        if vmax <= vmin:
            vmax = vmin + 1e-6
    actor.mapper.scalar_range = (vmin, vmax)


# ------------------------ UI panel ------------------------------------------
class ThresholdPanel(QtWidgets.QWidget):
    changed = QtCore.Signal()  # emitted when anything changes

    def __init__(self, parent=None):
        super().__init__(parent)
        f = QtWidgets.QFormLayout(self)

        # Mode & limits
        self.mode = QtWidgets.QComboBox()
        self.mode.addItems(["Above", "Below", "Between"])
        self.low = QtWidgets.QDoubleSpinBox()
        self.low.setRange(-1e12, 1e12)
        self.low.setDecimals(6)
        self.high = QtWidgets.QDoubleSpinBox()
        self.high.setRange(-1e12, 1e12)
        self.high.setDecimals(6)

        # Quick helpers
        self.linkRange = QtWidgets.QToolButton()
        self.linkRange.setText("Link to color range")
        self.clamp = QtWidgets.QCheckBox("Clamp to data"); self.clamp.setChecked(True)

        # Toggles
        self.enableClip = QtWidgets.QCheckBox("Enable value clipping")
        self.enableHighlight = QtWidgets.QCheckBox("Enable region highlighting")
        self.enableIso = QtWidgets.QCheckBox("Enable isosurface")

        # Styles for highlight
        self.tintBtn = QtWidgets.QPushButton("Tint")
        self._tint = QtGui.QColor(255, 0, 0)
        self._update_tint_btn()
        self.opacity = QtWidgets.QSlider(QtCore.Qt.Horizontal)
        self.opacity.setRange(10, 100)
        self.opacity.setValue(60)

        # Compose layout
        f.addRow("Mode:", self.mode)
        lims = QtWidgets.QHBoxLayout()
        lims.addWidget(QtWidgets.QLabel("Low:")); lims.addWidget(self.low)
        lims.addSpacing(8)
        lims.addWidget(QtWidgets.QLabel("High:")); lims.addWidget(self.high)
        f.addRow("Limits:", self._wrap(lims))
        hlp = QtWidgets.QHBoxLayout()
        hlp.addWidget(self.linkRange); hlp.addWidget(self.clamp); hlp.addStretch(1)
        f.addRow(self._wrap(hlp))
        f.addRow(self.enableClip)
        sty = QtWidgets.QHBoxLayout()
        sty.addWidget(self.enableHighlight)
        sty.addSpacing(10)
        sty.addWidget(self.tintBtn)
        sty.addWidget(QtWidgets.QLabel("Opacity:"))
        sty.addWidget(self.opacity)
        f.addRow(self._wrap(sty))
        f.addRow(self.enableIso)

        # Wiring
        for w in [self.mode, self.low, self.high, self.linkRange, self.clamp,
                  self.enableClip, self.enableHighlight, self.tintBtn,
                  self.opacity, self.enableIso]:
            if isinstance(w, QtWidgets.QAbstractButton):
                w.clicked.connect(self._emit)
            elif isinstance(w, QtWidgets.QComboBox):
                w.currentIndexChanged.connect(self._emit)
            elif isinstance(w, (QtWidgets.QDoubleSpinBox, QtWidgets.QSlider)):
                w.valueChanged.connect(self._emit)

        self.mode.currentTextChanged.connect(self._update_limit_enable)
        self._update_limit_enable()

        # external range for clamp/link (set by main)
        self.data_min = 0.0
        self.data_max = 1.0
        self.color_min = None  # current LUT range shown in legend (optional)
        self.color_max = None

        self.linkRange.clicked.connect(self._link_to_color_range)

    def _wrap(self, layout: QtWidgets.QLayout) -> QtWidgets.QWidget:
        w = QtWidgets.QWidget(); w.setLayout(layout); return w

    def _emit(self):
        self.changed.emit()

    def _update_limit_enable(self):
        m = self.mode.currentText()
        self.low.setEnabled(m in ("Above", "Between"))
        self.high.setEnabled(m in ("Below", "Between"))
        self._emit()

    def _update_tint_btn(self):
        self.tintBtn.setStyleSheet(f"QPushButton {{ background:{self._tint.name()}; color:white; }}")

    def pick_tint(self):
        col = QtWidgets.QColorDialog.getColor(self._tint, self, "Pick highlight color")
        if col.isValid():
            self._tint = col
            self._update_tint_btn()
            self._emit()

    def _link_to_color_range(self):
        if self.color_min is not None and self.color_max is not None:
            self.mode.setCurrentText("Between")
            self.low.setValue(float(self.color_min))
            self.high.setValue(float(self.color_max))
            self._emit()

    def state(self) -> dict:
        # Prepare clamped limits if requested
        lo = self.low.value()
        hi = self.high.value()
        if self.clamp.isChecked():
            lo = max(self.data_min, min(lo, self.data_max))
            hi = max(self.data_min, min(hi, self.data_max))
        return {
            "mode": self.mode.currentText(),   # "Above" | "Below" | "Between"
            "low": lo,
            "high": hi,
            "clip": self.enableClip.isChecked(),
            "highlight": self.enableHighlight.isChecked(),
            "opacity": self.opacity.value()/100.0,
            "tint": self._tint,
            "iso": self.enableIso.isChecked(),
        }


# ------------------------ Main window ---------------------------------------
class Main(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Thresholding / Filtering – PyVista Demo")
        self.resize(1200, 800)

        # Viewer
        self.plotter = QtInteractor(self)
        self.setCentralWidget(self.plotter)

        # Data + base actor
        self.mesh = make_mesh()
        attach_scalars(self.mesh, mode="stress", t=0.0)

        self.base_actor = self.plotter.add_mesh(
            self.mesh, scalars="result", cmap="viridis", show_scalar_bar=True, opacity=1.0
        )
        set_cmap(self.base_actor, "viridis", flip=False)
        set_range_from_data(self.base_actor, None)

        self.highlight_actor = None
        self.clipped_actor = None
        self.iso_actor = None

        self.plotter.add_axes()
        self.plotter.reset_camera()

        # Dock panel
        dock = QtWidgets.QDockWidget("Threshold / Filter", self)
        dock.setFeatures(QtWidgets.QDockWidget.DockWidgetMovable | QtWidgets.QDockWidget.DockWidgetFloatable)
        self.panel = ThresholdPanel()
        dock.setWidget(self.panel)
        self.addDockWidget(QtCore.Qt.RightDockWidgetArea, dock)

        # Toolbar (switch scalar demo)
        tb = self.addToolBar("Data")
        aStress = QtGui.QAction("Stress", self); aTemp = QtGui.QAction("Temperature", self)
        aDisp = QtGui.QAction("Displacement", self)
        tb.addAction(aStress); tb.addAction(aTemp); tb.addAction(aDisp)
        aStress.triggered.connect(lambda: self._set_mode("stress"))
        aTemp.triggered.connect(lambda: self._set_mode("temperature"))
        aDisp.triggered.connect(lambda: self._set_mode("displacement"))

        # Tint picker
        tintAct = QtGui.QAction("Pick Tint", self); tb.addAction(tintAct)
        tintAct.triggered.connect(self.panel.pick_tint)

        # Wire updates
        self.panel.changed.connect(self.update_filters)

        # Initialize panel ranges from data
        dmin, dmax = float(self.mesh["result"].min()), float(self.mesh["result"].max())
        self.panel.data_min, self.panel.data_max = dmin, dmax
        # Also share current color range
        self.panel.color_min, self.panel.color_max = self.base_actor.mapper.scalar_range

        # Prefill Between with current range
        self.panel.mode.setCurrentText("Between")
        self.panel.low.setValue(dmin); self.panel.high.setValue(dmax)

    # ------- data switching (demo) -------
    def _set_mode(self, m: str):
        attach_scalars(self.mesh, mode=m, t=0.0)
        # re-apply base actor linkage
        try:
            self.base_actor.mapper.SetScalarModeToUsePointData()
        except Exception:
            pass
        # Update color range according to data (auto)
        set_range_from_data(self.base_actor, None)
        # Update panel data range + (optional) color range for "link"
        dmin, dmax = float(self.mesh["result"].min()), float(self.mesh["result"].max())
        self.panel.data_min, self.panel.data_max = dmin, dmax
        self.panel.color_min, self.panel.color_max = self.base_actor.mapper.scalar_range
        # Apply filters to reflect new data
        self.update_filters()

    # ------- filter application -------
    def update_filters(self):
        st = self.panel.state()
        mode, lo, hi = st["mode"], st["low"], st["high"]
        tint_qcolor = st["tint"]
        tint = (tint_qcolor.redF(), tint_qcolor.greenF(), tint_qcolor.blueF())
        op = float(st["opacity"])

        # Clean previous overlay actors (highlight/iso/clip)
        self._safe_remove(self.highlight_actor); self.highlight_actor = None
        self._safe_remove(self.iso_actor); self.iso_actor = None
        self._safe_remove(self.clipped_actor); self.clipped_actor = None

        # Build thresholded dataset
        if mode == "Above":
            th = self.mesh.threshold(value=lo, scalars="result")
            iso_value = lo
        elif mode == "Below":
            th = self.mesh.threshold(value=hi, scalars="result", invert=True)
            iso_value = hi
        else:  # Between
            th = self.mesh.threshold([lo, hi], scalars="result")
            iso_value = (lo + hi) * 0.5

        # 1) Value clipping: show only the thresholded region as the main surface
        if st["clip"]:
            self.clipped_actor = self.plotter.add_mesh(
                th, scalars="result", cmap="viridis", show_scalar_bar=True, opacity=1.0
            )
            set_cmap(self.clipped_actor, "viridis", flip=False)
            set_range_from_data(self.clipped_actor, self.base_actor.mapper.scalar_range)
            # Hide base actor so only clipped is visible
            self.base_actor.SetVisibility(False)
        else:
            self.base_actor.SetVisibility(True)

        # 2) Region highlighting: overlay tinted semi-transparent region
        if st["highlight"]:
            self.highlight_actor = self.plotter.add_mesh(th, color=tint, opacity=op)
            # keep it unlit overlay: (optional) uncomment below for flat shading
            # self.highlight_actor.GetProperty().SetInterpolationToFlat()

        # 3) Isosurface extraction: draw an isocontour surface at chosen value
        if st["iso"]:
            try:
                # For a surface with point scalars, this creates a contour on the surface;
                # For volumetric meshes, you'd use UniformGrid/UnstructuredGrid and this
                # will build a true 3D isosurface.
                iso = self.mesh.contour(isosurfaces=[iso_value], scalars="result")
                self.iso_actor = self.plotter.add_mesh(iso, color="white", opacity=1.0)
                # Draw thin line? Uncomment: self.iso_actor.GetProperty().SetLineWidth(2)
            except Exception as e:
                QtWidgets.QMessageBox.warning(self, "Isosurface error", str(e))

        self.plotter.render()

    def _safe_remove(self, actor):
        if actor is not None:
            try:
                self.plotter.remove_actor(actor)
            except Exception:
                pass


# ------------------------ main ----------------------------------------------
def main():
    app = QtWidgets.QApplication(sys.argv)
    w = Main()
    w.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
