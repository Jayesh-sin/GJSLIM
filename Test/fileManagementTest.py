import sys
import os
import csv
from datetime import datetime # Added for timestamped filenames
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QTableWidget, QTableWidgetItem, QPushButton, QHeaderView,
    QTreeWidget, QTreeWidgetItem, QFileDialog, QMessageBox, QTabWidget,
    QTreeWidgetItemIterator # Added for explicit import
)
from PySide6.QtCore import Qt, QDir

# Define the directory where CSV files will be saved
LIBRARY_DIR = "csv_library"

class ParameterEditorWidget(QWidget):
    """
    Widget for editing parameters and saving them to CSV.
    """
    def __init__(self, library_tree_widget):
        super().__init__()
        self.library_tree_widget = library_tree_widget
        self.init_ui()
        self.load_predefined_parameters()

    def init_ui(self):
        layout = QVBoxLayout(self)

        # --- Parameter Table ---
        self.table_widget = QTableWidget()
        self.table_widget.setColumnCount(2) # Parameter Name, Parameter Value
        self.table_widget.setHorizontalHeaderLabels(["Parameter Name", "Value"])
        self.table_widget.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        layout.addWidget(self.table_widget)

        # --- Buttons ---
        button_layout = QHBoxLayout()

        self.add_button = QPushButton("Add Parameter")
        self.add_button.clicked.connect(self.add_parameter_row)
        button_layout.addWidget(self.add_button)

        self.remove_button = QPushButton("Remove Selected")
        self.remove_button.clicked.connect(self.remove_selected_parameter)
        button_layout.addWidget(self.remove_button)

        self.save_button = QPushButton("Save Parameters to CSV")
        self.save_button.clicked.connect(self.save_parameters)
        button_layout.addWidget(self.save_button)

        layout.addLayout(button_layout)
        self.setLayout(layout)

    def load_predefined_parameters(self):
        """Loads some initial parameters into the table."""
        predefined = [
            ("Max Temperature", "100"),
            ("Min Pressure", "50"),
            ("Flow Rate", "25.5")
        ]
        self.table_widget.setRowCount(len(predefined))
        for row, (name, value) in enumerate(predefined):
            self.table_widget.setItem(row, 0, QTableWidgetItem(name))
            self.table_widget.setItem(row, 1, QTableWidgetItem(value))

    def add_parameter_row(self):
        """Adds a new empty row to the parameter table."""
        current_row_count = self.table_widget.rowCount()
        self.table_widget.insertRow(current_row_count)
        self.table_widget.setItem(current_row_count, 0, QTableWidgetItem("New Parameter"))
        self.table_widget.setItem(current_row_count, 1, QTableWidgetItem("0"))

    def remove_selected_parameter(self):
        """Removes the currently selected row from the table."""
        current_row = self.table_widget.currentRow()
        if current_row >= 0:
            self.table_widget.removeRow(current_row)
        else:
            QMessageBox.warning(self, "No Selection", "Please select a parameter row to remove.")

    def save_parameters(self):
        """Saves the current parameters in the table to a CSV file in LIBRARY_DIR
           with an automatic timestamped filename."""
        if not os.path.exists(LIBRARY_DIR):
            try:
                os.makedirs(LIBRARY_DIR)
                print(f"Created library directory: {LIBRARY_DIR}")
            except OSError as e:
                QMessageBox.critical(self, "Error", f"Could not create library directory: {e}")
                return

        # Generate a filename with a timestamp
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        # Keep a base name for clarity, or make it configurable
        base_filename = "params"
        file_name = f"{base_filename}_{timestamp}.csv"
        full_path = os.path.join(LIBRARY_DIR, file_name)

        try:
            with open(full_path, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.writer(csvfile)
                # Write headers
                headers = []
                for i in range(self.table_widget.columnCount()):
                    header_item = self.table_widget.horizontalHeaderItem(i)
                    if header_item:
                        headers.append(header_item.text())
                    else:
                        headers.append(f"Column {i+1}") # Fallback header
                writer.writerow(headers)

                # Write data rows
                for row in range(self.table_widget.rowCount()):
                    row_data = []
                    # valid_row = True # Assuming we want to save all rows, even if some cells are empty
                    for col in range(self.table_widget.columnCount()):
                        item = self.table_widget.item(row, col)
                        if item and item.text():
                            row_data.append(item.text())
                        else:
                            row_data.append("") # Save empty cells as empty strings
                    writer.writerow(row_data)

            QMessageBox.information(self, "Success", f"Parameters saved to {full_path}")
            self.library_tree_widget.refresh_library() # Update the library view
        except Exception as e:
            QMessageBox.critical(self, "Error Saving File", f"Could not save parameters to {full_path}: {e}")

class LibraryTreeWidget(QWidget):
    """
    Widget to display saved CSV files from the library directory.
    """
    def __init__(self):
        super().__init__()
        self.init_ui()
        self.refresh_library()

    def init_ui(self):
        layout = QVBoxLayout(self)

        self.tree_widget = QTreeWidget()
        self.tree_widget.setHeaderLabels(["Saved Parameter Files (CSV)"])
        self.tree_widget.header().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        layout.addWidget(self.tree_widget)

        self.refresh_button = QPushButton("Refresh Library")
        self.refresh_button.clicked.connect(self.refresh_library)
        layout.addWidget(self.refresh_button)

        self.get_selected_button = QPushButton("Get Selected Files")
        self.get_selected_button.clicked.connect(self.get_selected_files)
        layout.addWidget(self.get_selected_button)

        self.setLayout(layout)

    def refresh_library(self):
        """Scans the LIBRARY_DIR and populates the tree with CSV files."""
        self.tree_widget.clear()
        if not os.path.exists(LIBRARY_DIR):
            # Attempt to create it if it doesn't exist, as files are saved here
            try:
                os.makedirs(LIBRARY_DIR)
                print(f"Created library directory during refresh: {LIBRARY_DIR}")
            except OSError as e:
                QMessageBox.warning(self, "Library Directory Missing",
                                    f"Cannot access or create library directory '{LIBRARY_DIR}': {e}\n"
                                    "CSV files cannot be listed.")
                return

        library_dir = QDir(LIBRARY_DIR)
        # Filter for CSV files
        csv_files = library_dir.entryList(["*.csv"], QDir.Filter.Files | QDir.Filter.NoDotAndDotDot)


        for file_name in csv_files:
            tree_item = QTreeWidgetItem(self.tree_widget, [file_name])
            tree_item.setFlags(tree_item.flags() | Qt.ItemFlag.ItemIsUserCheckable)
            tree_item.setCheckState(0, Qt.CheckState.Unchecked) # Column 0, Unchecked

    def get_selected_files(self):
        """Prints the paths of the selected (checked) files in the library."""
        selected_files = []
        # Ensure QTreeWidgetItemIterator is available
        iterator = QTreeWidgetItemIterator(self.tree_widget, QTreeWidgetItemIterator.IteratorFlag.Checked)
        while iterator.value():
            item = iterator.value()
            file_name = item.text(0) # Text from the first column
            full_path = os.path.join(LIBRARY_DIR, file_name)
            selected_files.append(full_path)
            iterator += 1

        if selected_files:
            QMessageBox.information(self, "Selected Files", "Selected files:\n" + "\n".join(selected_files))
            print("Selected files:", selected_files)
        else:
            QMessageBox.information(self, "No Selection", "No files are currently selected.")


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Parameter Editor and CSV Library")
        self.setGeometry(100, 100, 900, 600) # x, y, width, height

        # --- Central Widget and Tab Widget ---
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        main_layout = QVBoxLayout(self.central_widget)

        self.tab_widget = QTabWidget()
        main_layout.addWidget(self.tab_widget)

        # --- Create the main tab content ---
        self.main_tab = QWidget()
        self.tab_widget.addTab(self.main_tab, "Editor & Library")

        tab_layout = QHBoxLayout(self.main_tab) # Horizontal layout for the two widgets

        # --- Library Tree Widget (Right Side) ---
        # Initialize library tree first as parameter editor might need to refresh it
        self.library_widget = LibraryTreeWidget()

        # --- Parameter Editor Widget (Left Side) ---
        self.parameter_editor_widget = ParameterEditorWidget(self.library_widget) # Pass library widget reference

        # Add widgets to the tab layout
        tab_layout.addWidget(self.parameter_editor_widget, 2) # Give more space to editor (stretch factor 2)
        tab_layout.addWidget(self.library_widget, 1)      # Stretch factor 1 for library

        # Ensure library directory exists on startup
        if not os.path.exists(LIBRARY_DIR):
            try:
                os.makedirs(LIBRARY_DIR)
                print(f"Created library directory at startup: {LIBRARY_DIR}")
            except OSError as e:
                QMessageBox.critical(self, "Startup Error",
                                     f"Could not create library directory '{LIBRARY_DIR}': {e}\n"
                                     "Please ensure you have permissions to create this directory.")
                # Consider disabling save functionality or exiting if this is critical
                # self.parameter_editor_widget.save_button.setEnabled(False) # Example


if __name__ == "__main__":
    app = QApplication(sys.argv)
    main_window = MainWindow()
    main_window.show()
    sys.exit(app.exec())
