import sys
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QHBoxLayout, QPushButton, QMenu, QTableWidget,
    QTableWidgetItem
)
from PySide6.QtGui import QAction


class MaterialTableEditor(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Material Table Editor")
        self.resize(700, 400)

        # Main widget and layout
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QVBoxLayout()
        main_widget.setLayout(main_layout)

        # Table
        self.table = QTableWidget(3, 3)
        self.table.setHorizontalHeaderLabels(["Property", "Value", "Unit"])
        for row in range(3):
            for col in range(3):
                self.table.setItem(row, col, QTableWidgetItem(f"R{row}C{col}"))
        main_layout.addWidget(self.table)

        # Buttons section
        button_layout = QHBoxLayout()

        # Add Button with menu
        add_button = QPushButton("➕ Add")
        add_menu = QMenu(add_button)
        add_row_action = QAction("Add Row", self)
        add_col_action = QAction("Add Column", self)
        add_row_action.triggered.connect(self.add_row)
        add_col_action.triggered.connect(self.add_column)
        add_menu.addAction(add_row_action)
        add_menu.addAction(add_col_action)
        add_button.setMenu(add_menu)

        # Export Button with menu
        export_button = QPushButton("💾 Export")
        export_menu = QMenu(export_button)
        export_csv_action = QAction("Export to CSV", self)
        export_dat_action = QAction("Export to DAT", self)
        export_csv_action.triggered.connect(self.export_csv)
        export_dat_action.triggered.connect(self.export_dat)
        export_menu.addAction(export_csv_action)
        export_menu.addAction(export_dat_action)
        export_button.setMenu(export_menu)

        # Add buttons to layout
        button_layout.addWidget(add_button)
        button_layout.addWidget(export_button)

        main_layout.addLayout(button_layout)

    def add_row(self):
        row = self.table.rowCount()
        self.table.insertRow(row)
        for col in range(self.table.columnCount()):
            self.table.setItem(row, col, QTableWidgetItem(""))

    def add_column(self):
        col = self.table.columnCount()
        self.table.insertColumn(col)
        self.table.setHorizontalHeaderItem(col, QTableWidgetItem(f"Column {col+1}"))
        for row in range(self.table.rowCount()):
            self.table.setItem(row, col, QTableWidgetItem(""))

    def export_csv(self):
        print("Export to CSV triggered!")

    def export_dat(self):
        print("Export to DAT triggered!")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MaterialTableEditor()
    window.show()
    sys.exit(app.exec())
