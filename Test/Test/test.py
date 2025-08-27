from PySide6.QtWidgets import (
    QApplication, QMainWindow, QVBoxLayout, QHBoxLayout,
    QWidget, QMenuBar, QFileDialog, QLabel, QComboBox, QPushButton
)
from PySide6.QtGui import QAction  # Corrected import for QAction
from PySide6.QtCore import Qt
import h5py
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
import sys


class HDFPlotter(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("HDF File Plotter")
        self.setGeometry(100, 100, 800, 600)

        # Variables to store file data
        self.hdf_file = None
        self.properties = []

        # Central Widget
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.layout = QVBoxLayout(self.central_widget)

        # Menu Bar
        self.menu_bar = QMenuBar(self)
        self.setMenuBar(self.menu_bar)
        file_menu = self.menu_bar.addMenu("File")
        open_action = QAction("Open HDF File", self)
        open_action.triggered.connect(self.open_hdf_file)
        file_menu.addAction(open_action)

        # Dropdowns for X and Y
        self.dropdown_layout = QHBoxLayout()
        self.x_label = QLabel("X-Axis:")
        self.x_dropdown = QComboBox()
        self.x_dropdown.setEnabled(False)

        self.y_label = QLabel("Y-Axis:")
        self.y_dropdown = QComboBox()
        self.y_dropdown.setEnabled(False)

        self.dropdown_layout.addWidget(self.x_label)
        self.dropdown_layout.addWidget(self.x_dropdown)
        self.dropdown_layout.addWidget(self.y_label)
        self.dropdown_layout.addWidget(self.y_dropdown)

        # Plot Button
        self.plot_button = QPushButton("Plot")
        self.plot_button.setEnabled(False)
        self.plot_button.clicked.connect(self.plot_data)

        self.dropdown_layout.addWidget(self.plot_button)
        self.layout.addLayout(self.dropdown_layout)

        # Matplotlib Figure
        self.figure = plt.figure()
        self.canvas = FigureCanvas(self.figure)
        self.layout.addWidget(self.canvas)

    def open_hdf_file(self):
        # Open a file dialog to select an HDF file
        file_name, _ = QFileDialog.getOpenFileName(self, "Open HDF File", "", "HDF Files (*.hdf *.h5)")
        if file_name:
            self.load_hdf_file(file_name)

    def load_hdf_file(self, file_name):
        # Load HDF file and populate dropdowns
        try:
            with h5py.File(file_name, 'r') as f:
                self.hdf_file = file_name
                self.properties = list(f.keys())
                self.x_dropdown.clear()
                self.y_dropdown.clear()
                self.x_dropdown.addItems(self.properties)
                self.y_dropdown.addItems(self.properties)
                self.x_dropdown.setEnabled(True)
                self.y_dropdown.setEnabled(True)
                self.plot_button.setEnabled(True)
        except Exception as e:
            self.show_error(f"Error loading HDF file: {e}")

    def plot_data(self):
        # Plot data based on selected X and Y properties
        x_property = self.x_dropdown.currentText()
        y_property = self.y_dropdown.currentText()

        if not x_property or not y_property:
            self.show_error("Please select properties for both X and Y axes.")
            return

        try:
            with h5py.File(self.hdf_file, 'r') as f:
                x_data = f[x_property][:]
                y_data = f[y_property][:]
                self.figure.clear()
                ax = self.figure.add_subplot(111)
                ax.plot(x_data, y_data, label=f"{x_property} vs {y_property}")
                ax.set_xlabel(x_property)
                ax.set_ylabel(y_property)
                ax.legend()
                self.canvas.draw()
        except Exception as e:
            self.show_error(f"Error plotting data: {e}")

    def show_error(self, message):
        # Display an error message (can be extended with QMessageBox)
        print(f"Error: {message}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    main_window = HDFPlotter()
    main_window.show()
    sys.exit(app.exec())
