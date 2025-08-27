# file: vtk_viewer.py
import sys
import pyvista as pv
from pyvistaqt import QtInteractor

from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QPushButton, QFileDialog, QMessageBox
)
from PySide6.QtCore import Qt


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Simple VTK Viewer (PySide6 + PyVista)")
        self.resize(900, 600)

        # Central widget + layout
        central = QWidget(self)
        layout = QVBoxLayout(central)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(8)
        self.setCentralWidget(central)

        # PyVista interactor widget
        self.plotter = QtInteractor(self)
        self.plotter.setFocusPolicy(Qt.StrongFocus)
        layout.addWidget(self.plotter)

        # Open button
        btn = QPushButton("Open VTK…")
        btn.clicked.connect(self.open_and_load)
        layout.addWidget(btn)

        # Nice default view
        self.plotter.enable_eye_dome_lighting()
        self.plotter.show_axes()

    def open_and_load(self):
        # Let the user pick a mesh file
        path, _ = QFileDialog.getOpenFileName(
            self,
            "Open a VTK/mesh file",
            "",
            "Mesh files (*.vtk *.vtp *.vtu *.ply *.stl *.obj *.off *.3mf);;All files (*.*)",
        )
        if not path:
            return

        try:
            mesh = pv.read(path)  # PyVista handles many formats
        except Exception as e:
            QMessageBox.critical(self, "Load Error", f"Could not read file:\n{e}")
            return

        # Clear previous, add new, fit, render
        self.plotter.clear()
        # Use a simple, neutral style
        self.plotter.add_mesh(mesh, show_edges=False)
        self.plotter.reset_camera()
        self.plotter.render()

        self.statusBar().showMessage(f"Loaded: {path}")

def main():
    app = QApplication(sys.argv)
    # Optional: PyVista uses a global theme—use something clean
    pv.set_plot_theme("document")
    w = MainWindow()
    w.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
