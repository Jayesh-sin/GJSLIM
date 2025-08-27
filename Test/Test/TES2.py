import sys
import csv
from PySide6.QtWidgets import (QApplication, QMainWindow, QTreeWidget, 
                              QTreeWidgetItem, QVBoxLayout, QWidget, 
                              QPushButton, QFileDialog, QMessageBox,
                              QHBoxLayout, QLabel, QHeaderView)


class PathFormatCSVViewer(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Hierarchical CSV Viewer - Path Format")
        self.setGeometry(100, 100, 900, 600)
        
        # Create central widget and layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        
        # Add file selection controls
        file_layout = QHBoxLayout()
        file_layout.addWidget(QLabel("CSV File:"))
        self.file_path_label = QLabel("No file selected")
        file_layout.addWidget(self.file_path_label, 1)
        
        load_button = QPushButton("Load CSV")
        load_button.clicked.connect(self.load_csv)
        file_layout.addWidget(load_button)
        
        main_layout.addLayout(file_layout)
        
        # Create tree widget
        self.tree_widget = QTreeWidget()
        self.tree_widget.setHeaderLabels(["Name", "Formula", "Value", "Unit"])
        self.tree_widget.setColumnWidth(0, 300)
        self.tree_widget.setColumnWidth(1, 200)
        self.tree_widget.setColumnWidth(2, 100)
        self.tree_widget.setColumnWidth(3, 100)
        
        # Enable sorting
        self.tree_widget.setSortingEnabled(True)
        
        # Auto resize columns based on content
        header = self.tree_widget.header()
        header.setSectionResizeMode(0, QHeaderView.ResizeMode.Interactive)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.Interactive)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Interactive)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.Interactive)
        
        main_layout.addWidget(self.tree_widget)
        
        # Add expand/collapse buttons
        button_layout = QHBoxLayout()
        expand_all_button = QPushButton("Expand All")
        expand_all_button.clicked.connect(self.tree_widget.expandAll)
        button_layout.addWidget(expand_all_button)
        
        collapse_all_button = QPushButton("Collapse All")
        collapse_all_button.clicked.connect(self.tree_widget.collapseAll)
        button_layout.addWidget(collapse_all_button)
        
        main_layout.addLayout(button_layout)
    
    def load_csv(self):
        file_name, _ = QFileDialog.getOpenFileName(
            self, 
            "Open Path Format CSV File", 
            "", 
            "CSV Files (*.csv);;All Files (*)"
        )
        
        if file_name:
            self.file_path_label.setText(file_name)
            self.tree_widget.clear()
            try:
                self.populate_tree(file_name)
            except Exception as e:
                QMessageBox.critical(
                    self, 
                    "Error", 
                    f"Failed to load CSV: {str(e)}"
                )
    
    def populate_tree(self, csv_file):
        # Dictionary to store tree items by their path
        items = {}
        
        with open(csv_file, 'r', newline='', encoding='utf-8') as file:
            reader = csv.reader(file, delimiter=';')
            
            # Check and process header row
            try:
                headers = next(reader)
                if len(headers) < 4 or headers[0].lower() != "path":
                    QMessageBox.warning(
                        self, 
                        "Warning", 
                        "CSV does not appear to be in path format. "
                        "Expected header: Path,Formula,Value,Unit"
                    )
            except StopIteration:
                raise ValueError("CSV file is empty")
            
            # Process data rows
            row_count = 0
            for row in reader:
                row_count += 1
                
                # Skip empty rows or handle incomplete rows
                if not row or not row[0]:
                    continue
                
                # Extract data (handle cases where some fields might be missing)
                path = row[0]
                formula = row[1] if len(row) > 1 else ""
                value = row[2] if len(row) > 2 else ""
                unit = row[3] if len(row) > 3 else ""
                
                # Split path into parts
                path_parts = path.split('/')
                
                # Create items for each level in the path
                parent_item = None
                current_path = ""
                
                for i, part in enumerate(path_parts):
                    # Build the current path
                    current_path = current_path + part if i == 0 else current_path + '/' + part
                    
                    if current_path not in items:
                        # Create a new item
                        if parent_item is None:
                            # Top-level item
                            new_item = QTreeWidgetItem(self.tree_widget, [part])
                        else:
                            # Child item
                            new_item = QTreeWidgetItem(parent_item, [part])
                        
                        # Store the new item
                        items[current_path] = new_item
                    
                    # Update parent for next iteration
                    parent_item = items[current_path]
                
                # Add formula, value and unit to the leaf item if provided
                if formula or value or unit:
                    parent_item.setText(1, formula)
                    parent_item.setText(2, value)
                    parent_item.setText(3, unit)
        
        # Expand all items for initial view
        self.tree_widget.expandAll()
        
        # Show status message
        QMessageBox.information(
            self, 
            "Success", 
            f"Loaded {row_count} rows into the tree view."
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = PathFormatCSVViewer()
    window.show()
    sys.exit(app.exec())