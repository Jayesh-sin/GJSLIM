"""
PyVista + PySide6 demo:
- Thresholding / Region Highlighting / Isosurface (tab 1)
- Safety Factor filter (tab 2): Static (σ vs σ_ult) or Fatigue (σa vs Se)

Notes:
- Uses mapper.lookup_table and mapper.scalar_range (no actor.set_cmap).
- Avoids version-specific calls like update_scalar_bar_range(clim).
"""

import sys, math
from typing import Optional, Tuple

from PySide6 import QtCore, QtGui, QtWidgets
import pyvista as pv
from pyvistaqt import QtInteractor


# ------------------------ test data -----------------------------------------
def make_mesh(res: int = 96) -> pv.PolyData:
    """Triangulated sphere with a scalar field."""
    return pv.Sphere(theta_resolution=res, phi_resolution=res, radius=1.0)


def attach_scalars(mesh: pv.PolyData, mode: str = "stress", t: float = 0.0) -> None:
    """Attach/update 'result' scalars for demo."""
    xyz = mesh.points
    x, y, z = xyz[:, 0], xyz[:, 1], xyz[:, 2]
    if mode == "stress":
        vals = (x**2 + 2 * y**2 + 3 * z**2) + 0.4 * math.sin(6 * t) * (x + y - z)
    elif mode == "temperature":
        vals = 50 + 25 * z + 10 * math.sin(8 * (x + t))
    else:  # displacement (use as a different-looking field)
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


# ------------------------ Threshold panel -----------------------------------
class ThresholdPanel(QtWidgets.QWidget):
    changed = QtCore.Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        f = QtWidgets.QFormLayout(self)

        # Mode & limits
        self.mode = QtWidgets.QComboBox()
        self.mode.addItems(["Above", "Below", "Between"])
        self.low = QtWidgets.QDoubleSpinBox()
        self.low.setRange(-1e12, 1e12); self.low.setDecimals(6)
        self.high = QtWidgets.QDoubleSpinBox()
        self.high.setRange(-1e12, 1e12); self.high.setDecimals(6)

        # Quick helpers
        self.linkRange = QtWidgets.QToolButton(); self.linkRange.setText("Link to color range")
        self.clamp = QtWidgets.QCheckBox("Clamp to data"); self.clamp.setChecked(True)

        # Toggles
        self.enableClip = QtWidgets.QCheckBox("Enable value clipping")
        self.enableHighlight = QtWidgets.QCheckBox("Enable region highlighting")
        self.enableIso = QtWidgets.QCheckBox("Enable isosurface")

        # Styles for highlight
        self.tintBtn = QtWidgets.QPushButton("Tint")
        self._tint = QtGui.QColor(255, 0, 0); self._update_tint_btn()
        self.opacity = QtWidgets.QSlider(QtCore.Qt.Horizontal); self.opacity.setRange(10, 100); self.opacity.setValue(60)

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

        # external ranges
        self.data_min = 0.0; self.data_max = 1.0
        self.color_min = None; self.color_max = None
        self.linkRange.clicked.connect(self._link_to_color_range)

    def _wrap(self, layout: QtWidgets.QLayout) -> QtWidgets.QWidget:
        w = QtWidgets.QWidget(); w.setLayout(layout); return w

    def _emit(self): self.changed.emit()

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
            self._tint = col; self._update_tint_btn(); self._emit()

    def _link_to_color_range(self):
        if self.color_min is not None and self.color_max is not None:
            self.mode.setCurrentText("Between")
            self.low.setValue(float(self.color_min)); self.high.setValue(float(self.color_max))
            self._emit()

    def state(self) -> dict:
        lo = self.low.value(); hi = self.high.value()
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


# ------------------------ Safety Factor panel -------------------------------
class SafetyPanel(QtWidgets.QWidget):
    changed = QtCore.Signal()

    def __init__(self, parent=None):
        super().__init__(parent)
        form = QtWidgets.QFormLayout(self)

        self.enable = QtWidgets.QCheckBox("Enable Safety Check")
        form.addRow(self.enable)

        self.criterion = QtWidgets.QComboBox()
        self.criterion.addItems([
            "Static: σ vs σ_ult",   # stress vs tensile/yield strength
            "Fatigue: σa vs Se",    # alternating stress vs endurance limit
        ])
        form.addRow("Criterion:", self.criterion)

        # Material properties & SF
        self.strength = QtWidgets.QDoubleSpinBox(); self.strength.setDecimals(6); self.strength.setRange(0, 1e12); self.strength.setValue(200.0)
        self.sf = QtWidgets.QDoubleSpinBox(); self.sf.setDecimals(3); self.sf.setRange(0.1, 1e6); self.sf.setValue(1.5)
        form.addRow("Strength (σ_ult or Se):", self.strength)
        form.addRow("Safety Factor (SF):", self.sf)

        # How to measure effective stress
        self.use_abs = QtWidgets.QCheckBox("Use |σ| (absolute)"); self.use_abs.setChecked(True)
        form.addRow(self.use_abs)

        # Actions
        self.clip = QtWidgets.QCheckBox("Clip to violations (hide safe region)")
        self.highlight = QtWidgets.QCheckBox("Highlight violations")
        self.tintBtn = QtWidgets.QPushButton("Violation Tint")
        self._tint = QtGui.QColor(255, 165, 0)  # orange
        self._update_tint_btn()
        row = QtWidgets.QHBoxLayout()
        row.addWidget(self.highlight); row.addWidget(self.tintBtn); row.addStretch(1)
        form.addRow(row)
        form.addRow(self.clip)

        # Wiring
        for w in [self.enable, self.criterion, self.strength, self.sf, self.use_abs,
                  self.clip, self.highlight, self.tintBtn]:
            if isinstance(w, QtWidgets.QAbstractButton):
                w.clicked.connect(self._emit)
            elif isinstance(w, QtWidgets.QComboBox):
                w.currentIndexChanged.connect(self._emit)
            elif isinstance(w, QtWidgets.QDoubleSpinBox):
                w.valueChanged.connect(self._emit)

        self.tintBtn.clicked.connect(self.pick_tint)

    def _update_tint_btn(self):
        self.tintBtn.setStyleSheet(f"QPushButton {{ background:{self._tint.name()}; color:black; }}")

    def pick_tint(self):
        col = QtWidgets.QColorDialog.getColor(self._tint, self, "Pick violation tint")
        if col.isValid():
            self._tint = col; self._update_tint_btn(); self._emit()

    def _emit(self): self.changed.emit()

    def state(self) -> dict:
        return {
            "enabled": self.enable.isChecked(),
            "criterion": self.criterion.currentText(),    # "Static..." | "Fatigue..."
            "strength": self.strength.value(),
            "sf": self.sf.value(),
            "use_abs": self.use_abs.isChecked(),
            "clip": self.clip.isChecked(),
            "highlight": self.highlight.isChecked(),
            "tint": self._tint,
        }


# ------------------------ Main window ---------------------------------------
class Main(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Threshold + Safety Factor – PyVista Demo")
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

        # Overlay/aux actors
        self.highlight_actor = None
        self.clipped_actor = None
        self.iso_actor = None
        self.sf_highlight_actor = None
        self.sf_clipped_actor = None

        self.plotter.add_axes()
        self.plotter.reset_camera()

        # Right dock with tabs
        dock = QtWidgets.QDockWidget("Analysis", self)
        dock.setFeatures(QtWidgets.QDockWidget.DockWidgetMovable | QtWidgets.QDockWidget.DockWidgetFloatable)
        tabs = QtWidgets.QTabWidget()
        self.panel = ThresholdPanel(); self.sfpanel = SafetyPanel()
        tabs.addTab(self.panel, "Threshold")
        tabs.addTab(self.sfpanel, "Safety")
        dock.setWidget(tabs)
        self.addDockWidget(QtCore.Qt.RightDockWidgetArea, dock)

        # Toolbar to switch scalar demos
        tb = self.addToolBar("Data")
        for name in ("Stress", "Temperature", "Displacement"):
            act = QtGui.QAction(name, self)
            act.triggered.connect(lambda _, n=name.lower(): self._set_mode(n))
            tb.addAction(act)

        # Tint picker for threshold highlight
        tintAct = QtGui.QAction("Pick Threshold Tint", self); tb.addAction(tintAct)
        tintAct.triggered.connect(self.panel.pick_tint)

        # Wire updates
        self.panel.changed.connect(self.update_views)
        self.sfpanel.changed.connect(self.update_views)

        # Initialize panel ranges from data
        dmin, dmax = float(self.mesh["result"].min()), float(self.mesh["result"].max())
        self.panel.data_min, self.panel.data_max = dmin, dmax
        self.panel.color_min, self.panel.color_max = self.base_actor.mapper.scalar_range
        self.panel.mode.setCurrentText("Between")
        self.panel.low.setValue(dmin); self.panel.high.setValue(dmax)

        self.update_views()

    # ------- data switching (demo) -------
    def _set_mode(self, m: str):
        attach_scalars(self.mesh, mode=m, t=0.0)
        try:
            self.base_actor.mapper.SetScalarModeToUsePointData()
        except Exception:
            pass
        set_range_from_data(self.base_actor, None)
        dmin, dmax = float(self.mesh["result"].min()), float(self.mesh["result"].max())
        self.panel.data_min, self.panel.data_max = dmin, dmax
        self.panel.color_min, self.panel.color_max = self.base_actor.mapper.scalar_range
        self.update_views()

    # ------- view update (threshold + safety) -------
    def update_views(self):
        self._apply_thresholds()
        self._apply_safety()
        self.plotter.render()

    # ------- Threshold / Highlight / Iso -------
    def _apply_thresholds(self):
        st = self.panel.state()
        mode, lo, hi = st["mode"], st["low"], st["high"]
        tint_qcolor = st["tint"]; tint = (tint_qcolor.redF(), tint_qcolor.greenF(), tint_qcolor.blueF())
        op = float(st["opacity"])

        # Remove previous actors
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
            iso_value = 0.5 * (lo + hi)

        # Value clipping
        if st["clip"]:
            self.clipped_actor = self.plotter.add_mesh(
                th, scalars="result", cmap="viridis", show_scalar_bar=True, opacity=1.0
            )
            set_cmap(self.clipped_actor, "viridis", flip=False)
            set_range_from_data(self.clipped_actor, self.base_actor.mapper.scalar_range)
            self.base_actor.SetVisibility(False)
        else:
            self.base_actor.SetVisibility(True)

        # Highlight overlay
        if st["highlight"]:
            self.highlight_actor = self.plotter.add_mesh(th, color=tint, opacity=op)

        # Isosurface (contour on surface)
        if st["iso"]:
            try:
                iso = self.mesh.contour(isosurfaces=[iso_value], scalars="result")
                self.iso_actor = self.plotter.add_mesh(iso, color="white", opacity=1.0)
            except Exception as e:
                QtWidgets.QMessageBox.warning(self, "Isosurface error", str(e))

    # ------- Safety factor filter -------
    def _apply_safety(self):
        st = self.sfpanel.state()

        # Clean previous SF actors
        self._safe_remove(self.sf_highlight_actor); self.sf_highlight_actor = None
        self._safe_remove(self.sf_clipped_actor); self.sf_clipped_actor = None

        if not st["enabled"]:
            return

        # Inputs
        strength = st["strength"]       # σ_ult or Se
        sf = st["sf"]                   # safety factor
        use_abs = st["use_abs"]
        criterion = st["criterion"]     # label text

        if sf <= 0 or strength <= 0:
            return  # nothing to do

        # Effective allowable = strength / SF
        limit = strength / sf

        # Choose which scalar array to evaluate:
        # For demo, we use 'result' for both static and fatigue. If you have
        # a dedicated alternating-stress array, swap its name here.
        data = self.mesh["result"].copy()
        if use_abs:
            data = abs(data)

        # For fatigue, conceptually you'd use σa vs Se; we reuse 'result' here.
        # You can add: data = self.mesh["sigma_a"] for real fatigue pipelines.

        # We may need a temporary absolute array to use threshold conveniently
        array_name = "sf_check_array"
        self.mesh[array_name] = data

        # Violations where data > limit
        # Use threshold 'Above' on our temp array to select violating region
        try:
            viol = self.mesh.threshold(value=limit, scalars=array_name)
        except Exception as e:
            # Fallback: no change
            print("Threshold failed:", e)
            return

        # Clip: show only violations
        if st["clip"]:
            self.sf_clipped_actor = self.plotter.add_mesh(
                viol, scalars="result", cmap="viridis", show_scalar_bar=True, opacity=1.0
            )
            set_cmap(self.sf_clipped_actor, "viridis", flip=False)
            # keep legend range consistent with base
            set_range_from_data(self.sf_clipped_actor, self.base_actor.mapper.scalar_range)
            # Hide the base actor and any threshold-clipped actor so only violations remain,
            # but don't hide threshold highlight overlays (handled separately)
            self.base_actor.SetVisibility(False)
        else:
            # Only hide base actor if the threshold tab asked to clip; otherwise respect that.
            # Here we do nothing — threshold logic already toggled base.
            pass

        # Highlight violations (overlay tint)
        if st["highlight"]:
            qcol = st["tint"]; tint = (qcol.redF(), qcol.greenF(), qcol.blueF())
            self.sf_highlight_actor = self.plotter.add_mesh(viol, color=tint, opacity=0.6)

        # Clean temp array to avoid clutter (optional keep for debugging)
        try:
            del self.mesh[array_name]
        except Exception:
            pass

    # ------------------------------------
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
