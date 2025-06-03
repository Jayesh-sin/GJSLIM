import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QVBoxLayout, QHBoxLayout, QPushButton,
    QTabWidget, QTableWidget, QTableWidgetItem
)
from PySide6.QtCore import Qt

temp_dir = "temp"  # Temporary directory for files

class TableTab(QWidget):
    def __init__(self, parent=None, initial_data=None):
        super().__init__(parent)
        self.layout = QVBoxLayout(self)

        # --- Top button bar ---
        btn_layout = QHBoxLayout()
        self.add_row_btn = QPushButton("Add Row")
        self.new_tab_btn = QPushButton("New Tab")
        btn_layout.addWidget(self.add_row_btn)
        btn_layout.addWidget(self.new_tab_btn)
        btn_layout.addStretch()
        self.layout.addLayout(btn_layout)

        # --- Table ---
        self.table = QTableWidget(0, 3, self)
        self.table.setHorizontalHeaderLabels(["Name", "Value A", "Value B"])
        self.layout.addWidget(self.table)

        # Populate with initial_data if provided
        if initial_data:
            for row in initial_data:
                self._append_row(row)
        else:
            # some default rows
            defaults = [
                ("Item 1", "10", "20"),
                ("Item 2", "30", "40"),
            ]
            for row in defaults:
                self._append_row(row)

        # Connect signals
        self.add_row_btn.clicked.connect(lambda: self._append_row(("", "", "")))

    def _append_row(self, row_data):
        row = self.table.rowCount()
        self.table.insertRow(row)
        for col, value in enumerate(row_data):
            item = QTableWidgetItem(value)
            if col != 0:
                item.setTextAlignment(Qt.AlignCenter)
            self.table.setItem(row, col, item)

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Tab-Table Demo")
        self.resize(700, 500)

        self.tabs = QTabWidget()
        self.setCentralWidget(self.tabs)

        # Create first tab
        first_tab = TableTab(initial_data=[
            ("Sand", "1.23", "100"),
            ("Binder", "0.45", "50"),
        ])
        first_tab.new_tab_btn.clicked.connect(self.add_new_tab)
        self.tabs.addTab(first_tab, "Tab 1")

    def add_new_tab(self):
        # Create a new tab with the same default data
        count = self.tabs.count() + 1
        new_tab = TableTab(initial_data=[
            ("Sand", "1.23", "100"),
            ("Binder", "0.45", "50"),
        ])
        # Attach its New Tab button to this same slot
        new_tab.new_tab_btn.clicked.connect(self.add_new_tab)
        self.tabs.addTab(new_tab, f"Tab {count}")
        self.tabs.setCurrentWidget(new_tab)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    mw = MainWindow()
    mw.show()
    sys.exit(app.exec())
