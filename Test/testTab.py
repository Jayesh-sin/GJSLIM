from PySide6.QtWidgets import (
    QApplication, QWidget, QVBoxLayout, QTableWidget, QComboBox, QDoubleSpinBox,
    QPushButton, QHBoxLayout, QTableWidgetItem
)
from PySide6.QtCore import Qt
import sys


class UnifiedMaterialTable(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Unified Material CO₂ Input")
        self.setGeometry(100, 100, 700, 400)

        self.material_types = {
            "Sand": ["Silica", "Chromite", "Zircon"],
            "Binder": ["Phenolic", "Furan", "Inorganic"],
            "Additive": ["Coal Dust", "Graphite", "Iron Oxide"]
        }

        layout = QVBoxLayout(self)

        # Table: 3 columns
        self.table = QTableWidget(0, 3)
        self.table.setHorizontalHeaderLabels(["Category", "Type", "Mass (kg)"])
        self.table.setColumnWidth(0, 150)
        self.table.setColumnWidth(1, 200)
        self.table.setColumnWidth(2, 100)

        # Add initial row
        self.add_row()

        # Buttons
        btn_layout = QHBoxLayout()
        add_btn = QPushButton("Add Material")
        del_btn = QPushButton("Delete Selected")
        add_btn.clicked.connect(self.add_row)
        del_btn.clicked.connect(self.delete_selected_row)
        btn_layout.addWidget(add_btn)
        btn_layout.addWidget(del_btn)

        layout.addLayout(btn_layout)
        layout.addWidget(self.table)

    def add_row(self):
        row = self.table.rowCount()
        self.table.insertRow(row)

        # Category Combo
        category_combo = QComboBox()
        category_combo.addItems(self.material_types.keys())
        category_combo.currentTextChanged.connect(lambda: self.update_type_combo(row, category_combo.currentText()))
        self.table.setCellWidget(row, 0, category_combo)

        # Type Combo (initial = Sand)
        type_combo = QComboBox()
        type_combo.addItems(self.material_types["Sand"])
        self.table.setCellWidget(row, 1, type_combo)

        # Mass
        mass_input = QDoubleSpinBox()
        mass_input.setRange(0.0, 10000.0)
        mass_input.setDecimals(3)
        self.table.setCellWidget(row, 2, mass_input)

    def update_type_combo(self, row, category):
        type_combo = self.table.cellWidget(row, 1)
        type_combo.clear()
        type_combo.addItems(self.material_types[category])

    def delete_selected_row(self):
        selected = self.table.currentRow()
        if selected >= 0:
            self.table.removeRow(selected)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = UnifiedMaterialTable()
    window.show()
    sys.exit(app.exec())
