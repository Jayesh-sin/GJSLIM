import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, 
                              QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QLabel,
                              QInputDialog, QLineEdit, QComboBox, QDialog, QFormLayout,
                              QDialogButtonBox, QMessageBox)
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QFont


class ParameterDialog(QDialog):
    def __init__(self, parent=None, edit_mode=False, item_data=None):
        super().__init__(parent)
        self.setWindowTitle("Add New Parameter" if not edit_mode else "Edit Parameter")
        self.setMinimumWidth(350)
        
        # Form layout for input fields
        form_layout = QFormLayout()
        
        # Name field
        self.name_edit = QLineEdit()
        form_layout.addRow("Name:", self.name_edit)
        
        # Reference field
        self.ref_edit = QLineEdit()
        form_layout.addRow("Reference:", self.ref_edit)
        
        # Value field 
        self.value_edit = QLineEdit()
        form_layout.addRow("Value:", self.value_edit)
        
        # Unit field
        self.unit_edit = QLineEdit()
        form_layout.addRow("Unit:", self.unit_edit)
        
        # Is input checkbox
        self.is_input = QComboBox()
        self.is_input.addItems(["No", "Yes"])
        form_layout.addRow("Is Input Field:", self.is_input)
        
        # Fill fields if in edit mode
        if edit_mode and item_data:
            self.name_edit.setText(item_data["name"])
            self.ref_edit.setText(item_data["ref"])
            self.value_edit.setText(item_data["value"])
            self.unit_edit.setText(item_data["unit"])
            self.is_input.setCurrentText("Yes" if item_data["is_input"] else "No")
        
        # Buttons
        self.button_box = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        self.button_box.accepted.connect(self.accept)
        self.button_box.rejected.connect(self.reject)
        
        # Main layout
        main_layout = QVBoxLayout(self)
        main_layout.addLayout(form_layout)
        main_layout.addWidget(self.button_box)
        
        self.setLayout(main_layout)
    
    def get_data(self):
        return {
            "name": self.name_edit.text(),
            "ref": self.ref_edit.text(),
            "value": self.value_edit.text(),
            "unit": self.unit_edit.text(),
            "is_input": self.is_input.currentText() == "Yes"
        }


class TreeWidgetWithButton(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Parameter Tree Widget")
        self.setGeometry(100, 100, 900, 500)
        
        # Create central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        
        # Create header for the tree widget
        header_label = QLabel("Parameter Categories")
        header_label.setStyleSheet("font-weight: bold; font-size: 14px;")
        note_label = QLabel("(Values that are input fields are marked in yellow)")
        note_label.setStyleSheet("font-size: 11px; font-style: italic; color: #666;")
        
        main_layout.addWidget(header_label)
        main_layout.addWidget(note_label)
        
        # Create button layout
        button_layout = QHBoxLayout()
        self.add_button = QPushButton("Add Parameter")
        self.add_button.clicked.connect(self.add_parameter)
        button_layout.addWidget(self.add_button)
        
        # Add edit button
        self.edit_button = QPushButton("Edit Parameter")
        self.edit_button.clicked.connect(self.edit_parameter)
        button_layout.addWidget(self.edit_button)
        
        # Add delete button
        self.delete_button = QPushButton("Delete Parameter")
        self.delete_button.clicked.connect(self.delete_parameter)
        button_layout.addWidget(self.delete_button)
        
        button_layout.addStretch()
        main_layout.addLayout(button_layout)
        
        # Create tree widget
        self.tree = QTreeWidget()
        self.tree.setColumnCount(4)
        self.tree.setHeaderLabels(["Name", "Ref", "Value", "Unit"])
        self.tree.setAlternatingRowColors(True)
        self.tree.setContextMenuPolicy(Qt.CustomContextMenu)
        self.tree.customContextMenuRequested.connect(self.show_context_menu)
        
        # Set column widths
        self.tree.setColumnWidth(0, 250)
        self.tree.setColumnWidth(1, 50)
        self.tree.setColumnWidth(2, 80)
        self.tree.setColumnWidth(3, 70)
        
        # Add the tree to the layout
        main_layout.addWidget(self.tree)
        
        # Track predefined items to prevent their deletion
        self.predefined_items = []
        
        # Populate the tree with predefined categories
        self.populate_tree()
        
        # Expand all items by default
        self.tree.expandAll()
        
    def create_item(self, parent, name, ref, value, unit, is_input=False, is_header=False, predefined=True):
        """Helper function to create tree items with proper styling"""
        item = QTreeWidgetItem(parent)
        item.setText(0, name)
        item.setText(1, ref)
        item.setText(2, value)
        item.setText(3, unit)
        
        # Store predefined status as item data
        item.setData(0, Qt.UserRole, predefined)
        
        # Store is_input status as item data
        item.setData(0, Qt.UserRole + 1, is_input)
        
        if is_header:
            font = QFont()
            font.setBold(True)
            item.setFont(0, font)
            for col in range(4):
                item.setBackground(col, QColor("#f0f0f0"))
        
        if is_input:
            for col in range(4):
                item.setBackground(col, QColor("#fff599"))
        
        # Track predefined items
        if predefined:
            self.predefined_items.append(item)
            
        return item
        
    def populate_tree(self):
        """Populate the tree with predefined categories"""
        # Alloy costs section
        alloy_costs = self.create_item(self.tree, "Alloy costs", "/P1", "0.00", "€/part", is_header=True)
        self.create_item(alloy_costs, "Alloy costs per kg", "/P1", "2.5", "€/kg", is_input=True)
        self.create_item(alloy_costs, "Number of cavities", "/P1", "1", "piece(s)")
        
        # Melting costs section
        melting_costs = self.create_item(self.tree, "Melting costs", "/P1", "0.00", "€/part", is_header=True)
        self.create_item(melting_costs, "Hourly rate for melting operation", "", "1.00", "€/hour", is_input=True)
        self.create_item(melting_costs, "Melting performance per hour", "", "1.00", "kg/hour", is_input=True)
        
        # Casting costs section
        casting_costs = self.create_item(self.tree, "Casting costs", "/P2", "0.00", "€/part", is_header=True)
        self.create_item(casting_costs, "Hourly rate for casting machine operation", "", "100", "€/hour", is_input=True)
        self.create_item(casting_costs, "Cycle time for casting machine per part", "/P2", "80.16", "s/part")
        
        # Processing section
        processing = self.create_item(casting_costs, "Processing", "", "", "")
        self.create_item(processing, "Filling (Definition)", "?", "2.0000", "")
        
        # Manufacturing costs
        self.create_item(self.tree, "Manufacturing costs per part", "/P2", "0.00", "€/part", is_header=True)
    
    def add_parameter(self):
        """Add a new parameter to the selected item or category"""
        current_item = self.tree.currentItem()
        
        if not current_item:
            # If no item is selected, inform the user
            QMessageBox.information(self, "Selection Required", 
                                   "Please select a category or parameter where you want to add the new parameter.")
            return
        
        # Show the dialog to get parameter details
        dialog = ParameterDialog(self)
        if dialog.exec():
            data = dialog.get_data()
            
            # Create the new item with user-provided data (not predefined)
            self.create_item(
                current_item,
                data["name"],
                data["ref"],
                data["value"],
                data["unit"],
                is_input=data["is_input"],
                predefined=False  # Mark as user-added
            )
            
            # Make sure the parent is expanded to show the new item
            current_item.setExpanded(True)
    
    def edit_parameter(self):
        """Edit the selected parameter"""
        current_item = self.tree.currentItem()
        
        if not current_item:
            QMessageBox.information(self, "Selection Required", 
                                   "Please select a parameter to edit.")
            return
        
        # Get current item data
        item_data = {
            "name": current_item.text(0),
            "ref": current_item.text(1),
            "value": current_item.text(2),
            "unit": current_item.text(3),
            "is_input": current_item.data(0, Qt.UserRole + 1)
        }
        
        # Check if the item is predefined
        is_predefined = current_item.data(0, Qt.UserRole)
        
        if is_predefined:
            QMessageBox.warning(self, "Cannot Edit", 
                               "Predefined parameters cannot be edited.")
            return
        
        # Show the dialog to edit parameter details
        dialog = ParameterDialog(self, edit_mode=True, item_data=item_data)
        if dialog.exec():
            data = dialog.get_data()
            
            # Update the item with new data
            current_item.setText(0, data["name"])
            current_item.setText(1, data["ref"])
            current_item.setText(2, data["value"])
            current_item.setText(3, data["unit"])
            
            # Update is_input status
            current_item.setData(0, Qt.UserRole + 1, data["is_input"])
            
            # Update background color based on is_input
            for col in range(4):
                if data["is_input"]:
                    current_item.setBackground(col, QColor("#fff599"))
                else:
                    current_item.setBackground(col, QColor())
    
    def delete_parameter(self):
        """Delete the selected parameter if it's not predefined"""
        current_item = self.tree.currentItem()
        
        if not current_item:
            QMessageBox.information(self, "Selection Required", 
                                   "Please select a parameter to delete.")
            return
        
        # Check if the item is predefined
        is_predefined = current_item.data(0, Qt.UserRole)
        
        if is_predefined:
            QMessageBox.warning(self, "Cannot Delete", 
                               "Predefined parameters cannot be deleted.")
            return
        
        # Confirm delete operation
        reply = QMessageBox.question(self, "Confirm Delete", 
                                    f"Are you sure you want to delete '{current_item.text(0)}'?",
                                    QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        
        if reply == QMessageBox.Yes:
            # Get the parent item
            parent = current_item.parent()
            if parent:
                parent.removeChild(current_item)
            else:
                # This is a top-level item
                index = self.tree.indexOfTopLevelItem(current_item)
                self.tree.takeTopLevelItem(index)
    
    def show_context_menu(self, position):
        """Show context menu for adding, editing and deleting parameters"""
        from PySide6.QtWidgets import QMenu, QAction
        
        current_item = self.tree.itemAt(position)
        if not current_item:
            return
            
        menu = QMenu()
        add_action = QAction("Add Parameter Here", self)
        add_action.triggered.connect(self.add_parameter)
        menu.addAction(add_action)
        
        # Add edit and delete actions only for non-predefined items
        is_predefined = current_item.data(0, Qt.UserRole)
        if not is_predefined:
            edit_action = QAction("Edit Parameter", self)
            edit_action.triggered.connect(self.edit_parameter)
            menu.addAction(edit_action)
            
            delete_action = QAction("Delete Parameter", self)
            delete_action.triggered.connect(self.delete_parameter)
            menu.addAction(delete_action)
        
        # Show the menu at the cursor position
        menu.exec(self.tree.viewport().mapToGlobal(position))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TreeWidgetWithButton()
    window.show()
    sys.exit(app.exec())