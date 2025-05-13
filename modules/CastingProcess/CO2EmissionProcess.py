from main import * 
import csv      

class CO2EmissionProcess:
    
    def __init__(self, parent=None):
        ''' This function initializes the CO2EmissionProcess class.
            It sets up the UI elements and connects signals to slots.
        '''
        self.parent = parent
        self.tree = self.parent.CO2emissionCastingOperationTreeWidget  # Make sure this is defined in the UI
        

        self.setupTree()
        


    def setupTree(self):
        ''' This function is the main entry point for the CO2Emission module.
            It initializes the module, sets up the UI, and connects signals to slots.
        '''
        # Configure the tree widget
        
        self.tree.setColumnCount(5)
        self.tree.setHeaderLabels(["Name", "EmissionFactor", "Value", "Unit", "Recovered Value (%)" ])
        self.tree.setAlternatingRowColors(True)
        
        self.tree.setContextMenuPolicy(Qt.CustomContextMenu)
        #self.tree.customContextMenuRequested.connect(self.show_context_menu)
        
        # self.populate_tree()
        # self.tree.expandAll()
        
        # self.tree.setStyleSheet("""
        #     QTreeWidget {
        #         border: 1px solid #ccc;
        #         font-size: 12px;
        #     }
        #     QHeaderView::section {
        #         background-color: #f0f0f0;
        #         padding: 5px;
        #         border: 1px solid #ccc;
        #         font-weight: bold;
        #         color: #333333;
        #     }
        #     QTreeWidget::item {
        #         height: 24px;
        #         padding: 2px;
        #         color: black
                
        #     }
        #     QTreeWidget::item:selected {
        #         background-color: #e0e0e0;
        #         color: black;
        #     }
        # """)
        
        # Set column widths
        self.tree.setColumnWidth(0, 200)
        self.tree.setColumnWidth(1, 120)
        self.tree.setColumnWidth(2, 80)
        self.tree.setColumnWidth(3, 80)
        self.parent.addParameterCO2CProcessBtn.clicked.connect(lambda: self.add_parameter())
        self.parent.deleteParameterCO2CProcessBtn.clicked.connect(lambda: self.delete_parameter())
        self.parent.editParameterCO2CProcessBtn.clicked.connect(lambda: self.edit_parameter())
        self.known_csv_path = r"C:\Users\hiwi_sla\Documents\project\CO2EmissionProcessPredefined.csv"
        self.import_csv(self.parent, self.known_csv_path)
        self.parent.importCO2CProcessBtn.clicked.connect(lambda: self.import_csv(self.parent))
        self.parent.exportCO2CProcessBtn.clicked.connect(lambda: self.export_tree_to_csv(self.parent))
        
    def add_parameter(self):
        """Add a new parameter to the selected item or category"""
        
        
        current_item = self.tree.currentItem()
        
        if not current_item:
            # Use the parent widget as the QMessageBox parent
            from PySide6.QtWidgets import QMessageBox
            QMessageBox.information(self.parent, "Selection Required",
                                "Please select a category or parameter where you want to add the new parameter.")
            return
        
        # Show the dialog with the parent widget
        dialog = MaterialDialog(self.parent)
        
        if dialog.exec():
            data = dialog.get_data()
            
            # Create parameter name with material type and name
            
            
            # Create the new item with user-provided data
            new_item = self.create_item(
                current_item,
                data["name"],
                data["carbon_emission_factor"] + " kgCO2/kg",
                data["mass"],
                data["unit"],
                data["recovery"],
            )
            

        
        # Make sure the parent is expanded to show the new item
        current_item.setExpanded(True)
        
    def delete_parameter(self):
        """Delete the selected parameter if it's not predefined"""
        current_item = self.tree.currentItem()
        
        if not current_item:
            # Use self.parent instead of self as the parent for QMessageBox
            from PySide6.QtWidgets import QMessageBox
            QMessageBox.information(self.parent, "Selection Required", 
                                   "Please select a parameter to delete.")
            return
        
        # Check if the item is predefined
        is_predefined = current_item.data(0, Qt.UserRole)
        
        if is_predefined:
            # Use self.parent instead of self as the parent for QMessageBox
            from PySide6.QtWidgets import QMessageBox
            QMessageBox.warning(self.parent, "Cannot Delete", 
                               "Predefined parameters cannot be deleted.")
            return
        
        # Confirm delete operation
        # Use self.parent instead of self as the parent for QMessageBox
        from PySide6.QtWidgets import QMessageBox
        reply = QMessageBox.question(self.parent, "Confirm Delete", 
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
                
    def edit_parameter(self):
        """Edit the selected parameter"""
        current_item = self.tree.currentItem()
        
        if not current_item:
            from PySide6.QtWidgets import QMessageBox
            QMessageBox.information(self.parent, "Selection Required", 
                                   "Please select a parameter to edit.")
            return
        
        # Get current item data
        item_data = {
            "name": current_item.text(0),
            "value": current_item.text(2),
            "unit": current_item.text(3),
            "is_input": current_item.data(0, Qt.UserRole + 1)
        }
        
        # Check if the item is predefined
        is_predefined = current_item.data(0, Qt.UserRole)
        
        if is_predefined:
            from PySide6.QtWidgets import QMessageBox
            QMessageBox.warning(self.parent, "Cannot Edit", 
                               "Predefined parameters cannot be edited.")
            return
        
        # Show the dialog to edit parameter details
        dialog = MaterialDialog(self.parent, edit_mode=True, item_data=item_data)
        if dialog.exec():
            data = dialog.get_data()
            
            # Update the item with new data
            current_item.setText(0, data["name"])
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
        


    def export_tree_to_csv(self, parent):
            """
            Export the CO2 emission tree to a CSV file.
            The CSV file will be saved at a location chosen by the user.
            """
            # Open file dialog to select save location
            file_name, _ = QFileDialog.getSaveFileName(
                parent,
                "Save CO2 Emission CSV File",
                "",
                "CSV Files (*.csv);;All Files (*)"
            )

            if not file_name:
                return  # User canceled the dialog

            # If the user didn't add .csv extension, add it
            if not file_name.lower().endswith('.csv'):
                file_name += '.csv'

            try:
                with open(file_name, 'w', newline='', encoding='utf-8') as file:
                    writer = csv.writer(file, delimiter=';')
                    
                    # Write header row
                    writer.writerow([
                        "Path", "EmissionFactor", "Value", "Unit", "Recovered Value (%)"
                    ])
                    
                    # Process all items in the tree
                    self.export_items(self.tree.invisibleRootItem(), "", writer)
                    
                # Show success message
                QMessageBox.information(
                    parent,
                    "Export Successful",
                    f"CO2 emission data successfully exported to '{file_name}'."
                )
                
            except Exception as e:
                QMessageBox.critical(
                    parent,
                    "Export Error",
                    f"Failed to export CSV to '{file_name}': {str(e)}"
                )

    def export_items(self, parent_item, path_prefix, writer):
        """
        Recursively export all items in the tree to CSV.
        
        Args:
            parent_item: The current parent item to process
            path_prefix: The path prefix (for hierarchy)
            writer: The CSV writer object
        """
        # Process all children of the current item
        for i in range(parent_item.childCount()):
            item = parent_item.child(i)
            
            # Build the full path
            current_path = item.text(0) if not path_prefix else f"{path_prefix}/{item.text(0)}"
            
            # Determine if this is a header (has bold font)
            is_header = item.font(0).bold()
            
            # Write the item data to CSV
            writer.writerow([
                current_path,
                item.text(1),
                item.text(2),
                item.text(3),
                item.text(4),
                "True" if is_header else "False"
            ])
            
            # Recursively process child items
            if item.childCount() > 0:
                self.export_items(item, current_path, writer)


        
    def create_item(self, parent, name, forumula, value, unit, recoveredValue, is_input=False, is_header=False, style=None):
        """Helper function to create tree items with proper styling"""
        item = QTreeWidgetItem(parent)
        item.setText(0, name)
        item.setText(1, forumula)
        item.setText(2, value)
        item.setText(3, unit)
        item.setText(4, recoveredValue)  # Recovered Value default to 0
        if is_header:
            font = QFont()
            font.setBold(True)
            item.setFont(0, font)
            for col in range(4):
                item.setBackground(col, QColor("#f0f0f0"))
        if style:
            font = QFont()
            font.setBold(True)
            item.setFont(0, font)
            for col in range(4):
                item.setBackground(col, QColor(style))
        
        
        return item
        
        
        
    def show_context_menu(self, position):
        """Show context menu for adding parameters or categories"""
            
        menu = QMenu()
        add_action = QAction("Add Parameter Here", self)
        add_action.triggered.connect(self.add_parameter)
        menu.addAction(add_action)
        
        # Show the menu at the cursor position
        menu.exec(self.tree.viewport().mapToGlobal(position))
        
        
    def import_csv(self, parent, file_path=None):
        """
        Import a CSV file and populate the CO2 emission tree widget.
        Optionally takes a file_path directly.
        """
        if file_path:
            file_name = file_path
        else:
            # Open file dialog to select CSV file
            file_name, _ = QFileDialog.getOpenFileName(
                parent,
                "Open CO2 Emission CSV File",
                "",
                "CSV Files (*.csv);;All Files (*)"
            )

            if not file_name:
                return  # User canceled the dialog

        # Clear the existing tree
        self.tree.clear()

        try:
            # Dictionary to store tree items by their path
            items = {}

            with open(file_name, 'r', newline='', encoding='utf-8') as file:
                reader = csv.reader(file, delimiter=';')

                # Check and process header row
                try:
                    headers = next(reader)
                    # You can customize this validation based on your expected CSV format
                    if len(headers) < 4:
                        QMessageBox.warning(
                            parent,
                            "Warning",
                            "CSV format may not be compatible. Expected at least 4 columns."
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
                    EmissionFactor = row[1] if len(row) > 1 else ""
                    value = row[2] if len(row) > 2 else ""
                    unit = row[3] if len(row) > 3 else ""
                    recovered_value = row[4] if len(row) > 4 else ""
                    is_header = row[5] if len(row) > 5 else False # Handle if 'is_header' is missing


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
                                new_item = QTreeWidgetItem(self.tree, [part])
                            else:
                                # Child item
                                new_item = QTreeWidgetItem(parent_item, [part])

                            # Store the new item
                            items[current_path] = new_item

                        if is_header:
                            font = QFont()
                            font.setBold(True)
                            items[current_path].setFont(0, font)
                            for col in range(5): # Assuming you want to color all data columns
                                items[current_path].setBackground(col, QColor("#f0f0f0"))
                        # Update parent for next iteration
                        parent_item = items[current_path]


                    # Add EmissionFactor, value and unit to the leaf item if provided
                    if EmissionFactor or value or unit or recovered_value:
                        parent_item.setText(1, EmissionFactor)
                        parent_item.setText(2, value)
                        parent_item.setText(3, unit)
                        parent_item.setText(4, recovered_value)


            # Expand all items for initial view
            self.tree.expandAll()

            # Show status message
            # QMessageBox.information(
            #     parent,
            #     "Success",
            #     f"Loaded {row_count} rows from '{file_name}' into the CO2 emission tree."
            # )

        except Exception as e:
            QMessageBox.critical(
                parent,
                "Error",
                f"Failed to load CSV from '{file_name}': {str(e)}"
            )



class MaterialDialog(QDialog):
    def __init__(self, parent=None, edit_mode=False, item_data=None):
        super().__init__(parent)
        self.setWindowTitle("Add New Material" if not edit_mode else "Edit Material")
        self.setMinimumWidth(400)
        self.csv_path = r"C:\Users\hiwi_sla\Documents\project\MaterialLibrary.csv"
        self.materials_data = self.load_materials_from_csv()
        
        # Form layout for input fields
        self.form_layout = QFormLayout()
        
        # Material Type (enumeration - from CSV categories)
        self.material_type = QComboBox()
        self.material_type.setEditable(False)
        
        # Get unique categories from CSV
        categories = list(set(data['Category'] for data in self.materials_data))
        self.material_type.addItems(categories)
        self.form_layout.addRow("Material Type:", self.material_type)
        
        # Name field (for existing materials from enumeration)
        self.name_edit = QComboBox()
        self.name_edit.setEditable(True)  # Allow custom entries
        self.form_layout.addRow("Material Name:", self.name_edit)
        
        # Mass field (real number)
        self.mass_edit = QDoubleSpinBox()
        self.mass_edit.setRange(0, 999999)
        self.mass_edit.setDecimals(2)
        self.mass_edit.setSingleStep(0.1)
        self.form_layout.addRow("Mass:", self.mass_edit)
        
        # Unit field
        self.unit_edit = QComboBox()
        self.unit_edit.addItems(["kg", "ton", "g"])
        self.form_layout.addRow("Unit:", self.unit_edit)
        
        # Recovery field (real number)
        self.recovery_edit = QDoubleSpinBox()
        self.recovery_edit.setRange(0, 100)
        self.recovery_edit.setDecimals(2)
        self.recovery_edit.setSuffix(" %")
        self.form_layout.addRow("Recovery:", self.recovery_edit)
        
        # Carbon Emission Factor (read-only for library materials, editable for custom)
        self.cef_edit = QDoubleSpinBox()
        self.cef_edit.setRange(0, 1000)
        self.cef_edit.setDecimals(6)
        self.cef_edit.setSuffix(" kg CO₂/kg")
        self.form_layout.addRow("Carbon Emission Factor:", self.cef_edit)
        
        
        
        # Track if this is a custom material
        self.is_custom_material = False
        self.original_material_data = None
        
        # Connect signals
        self.material_type.currentIndexChanged.connect(self.update_material_names)
        self.name_edit.currentIndexChanged.connect(self.material_selected)
        self.name_edit.editTextChanged.connect(self.check_custom_material)
        
        # Fill the name dropdown with the first category items
        self.update_material_names()
        
        # Fill fields if in edit mode
        if edit_mode and item_data:
            self.material_type.setCurrentText(item_data.get("material_type", ""))
            self.name_edit.setCurrentText(item_data.get("name", ""))
            self.mass_edit.setValue(float(item_data.get("mass", 0)))
            self.unit_edit.setCurrentText(item_data.get("unit", "kg"))
            self.recovery_edit.setValue(float(item_data.get("recovery", 0)))
            self.cef_edit.setValue(float(item_data.get("carbon_emission_factor", 0)))
            self.cef_recovery_edit.setValue(float(item_data.get("carbon_emission_factor_recovery", 0)))
            self.is_custom_material = item_data.get("is_custom", False)
            self.update_cef_visibility()
        
        # Buttons
        self.button_box = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        self.button_box.accepted.connect(self.validate_and_accept)
        self.button_box.rejected.connect(self.reject)
        
        # Main layout
        main_layout = QVBoxLayout(self)
        main_layout.addLayout(self.form_layout)
        main_layout.addWidget(self.button_box)
        
        self.setLayout(main_layout)
        
    
    def load_materials_from_csv(self):
        """Load materials data from the CSV file"""
        materials = []
        try:
            with open(self.csv_path, 'r', encoding='utf-8') as file:
                reader = csv.reader(file, delimiter=';')
                headers = next(reader)  # Skip header row
                
                for row in reader:
                    if len(row) >= 3:  # Ensure we have at least category, name, and CEF
                        material = {
                            'Category': row[0],
                            'Material Name': row[1],
                            'Carbon Emission Factor': row[2]
                        }
                        materials.append(material)
        except PermissionError:
            QMessageBox.warning(self, "Access Denied", 
                f"Cannot access file: {self.csv_path}\nMake sure the file is not open in another program and you have permission to access it.")
        except FileNotFoundError:
            QMessageBox.warning(self, "File Not Found", 
                f"CSV file not found: {self.csv_path}\nDefault categories will be used.")
            # Add default categories if file is not found
            materials = [
                {'Category': 'Sand', 'Material Name': 'Silica Sand', 'Carbon Emission Factor': '0.00478'},
                {'Category': 'Binder', 'Material Name': 'Bentonite', 'Carbon Emission Factor': '0.154'},
                {'Category': 'Mold Additive', 'Material Name': 'Coal Dust', 'Carbon Emission Factor': '2.42'}
            ]
        except Exception as e:
            QMessageBox.warning(self, "Error", f"Failed to load materials library: {str(e)}")
        
        # If no materials were loaded, provide fallback categories
        if not materials:
            materials = [
                {'Category': 'Sand', 'Material Name': '', 'Carbon Emission Factor': '0'},
                {'Category': 'Binder', 'Material Name': '', 'Carbon Emission Factor': '0'},
                {'Category': 'Mold Additive', 'Material Name': '', 'Carbon Emission Factor': '0'}
            ]
            
        return materials
    
    def update_material_names(self):
        """Update the material names dropdown based on the selected category"""
        current_category = self.material_type.currentText()
        self.name_edit.clear()
        
        # Filter materials by the selected category
        filtered_materials = [
            material['Material Name'] for material in self.materials_data 
            if material['Category'] == current_category
        ]
        
        self.name_edit.addItems(sorted(filtered_materials))
        
        # Auto-select the first material if available
        if self.name_edit.count() > 0:
            self.name_edit.setCurrentIndex(0)
            self.material_selected()
        else:
            self.is_custom_material = True
            self.update_cef_visibility()
    
    def material_selected(self):
        """Handle material selection from the dropdown"""
        current_name = self.name_edit.currentText()
        
        # Find the selected material in our data
        found_material = None
        for material in self.materials_data:
            if (material['Category'] == self.material_type.currentText() and 
                material['Material Name'] == current_name):
                found_material = material
                break
        
        self.original_material_data = found_material
        
        if found_material:
            self.is_custom_material = False
            
            # Set the CEF value
            cef_value = 0.0
            if found_material['Carbon Emission Factor'] and found_material['Carbon Emission Factor'].lower() != 'n/a':
                try:
                    cef_value = float(found_material['Carbon Emission Factor'])
                except ValueError:
                    pass
            
            self.cef_edit.setValue(cef_value)
            self.cef_edit.setReadOnly(False)
        else:
            self.is_custom_material = True
            self.cef_edit.setReadOnly(False)
        
        
    
    def check_custom_material(self, text):
        """Check if the user is entering a custom material (not in the predefined list)"""
        current_text = self.name_edit.currentText()
        
        # Check if this is a known material name
        self.is_custom_material = not any(
            material['Material Name'] == current_text and 
            material['Category'] == self.material_type.currentText()
            for material in self.materials_data
        )
        
        if self.is_custom_material:
            self.cef_edit.setReadOnly(False)
        else:
            self.material_selected()  # Refresh the selection
        
    

    
    def validate_and_accept(self):
        """Validate inputs before accepting"""
        errors = []
        
        if not self.name_edit.currentText().strip():
            errors.append("Material name is required")
            
        if self.is_custom_material:
            if self.cef_edit.value() <= 0:
                errors.append("Carbon emission factor must be positive for custom materials")
                
            # Ask if the user wants to add this custom material to the library
            if not errors:
                reply = QMessageBox.question(
                    self, 
                    "Custom Material", 
                    f"Would you like to add '{self.name_edit.currentText()}' to the materials library?",
                    QMessageBox.Yes | QMessageBox.No,
                    QMessageBox.No
                )
                
                if reply == QMessageBox.Yes:
                    self.add_material_to_library()
                # Even if user chooses not to add to library, we'll still use the material in this instance
        
        if errors:
            # Show error message
            QMessageBox.warning(self, "Validation Error", "\n".join(errors))
            self.name_edit.setFocus()
            return
            
        self.accept()
    
    def add_material_to_library(self):
        """Add the current custom material to the CSV library"""
        try:
            # Prepare the new row data
            new_row = [
                self.material_type.currentText(),
                self.name_edit.currentText(),
                str(self.cef_edit.value()),
                "",  # Ecoinvent reference
                "Custom added material"  # Notes
            ]
            
            # Try to append to the CSV file
            try:
                with open(self.csv_path, 'a', newline='', encoding='utf-8') as file:
                    writer = csv.writer(file, delimiter=';')
                    writer.writerow(new_row)
                
                # Update our internal data
                self.materials_data.append({
                    'Category': self.material_type.currentText(),
                    'Material Name': self.name_edit.currentText(),
                    'Carbon Emission Factor': str(self.cef_edit.value())
                })
                
                QMessageBox.information(self, "Success", "Material added to library successfully!")
                
            except PermissionError:
                # If we can't write to the file, offer to save a copy elsewhere
                msg = QMessageBox(self)
                msg.setIcon(QMessageBox.Warning)
                msg.setWindowTitle("Access Denied")
                msg.setText(f"Cannot write to file: {self.csv_path}")
                
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to add material to library: {str(e)}")
    
    def get_data(self):
        """Return the dialog data"""
        return {
            "material_type": self.material_type.currentText(),
            "name": self.name_edit.currentText(),
            "mass": str(self.mass_edit.value()),
            "unit": self.unit_edit.currentText(),
            "recovery": str(self.recovery_edit.value()),
            "carbon_emission_factor": str(self.cef_edit.value()),
            "is_custom": self.is_custom_material
        }
        
        
        
        
        
            # def populate_tree(self):
    #     """Populate the tree with structured emission categories"""
        
    #     # === Materials Emission ===
    #     materials_emission = self.create_item(self.tree, "Materials Emission", None, None, "kgCO2", is_header=True)

    #     # Mold Preparation
    #     mold_preparation = self.create_item(materials_emission, "Mold Preparation", None, None, "kgCO2", is_header=True)
    #     self.create_item(mold_preparation, "Sand", None, None, "kgCO2", is_header=True)
    #     self.create_item(mold_preparation, "Additive", None, None, "kgCO2", is_header=True)
    #     self.create_item(mold_preparation, "Binder", None, None, "kgCO2", is_header=True)
    #     # self.create_item(mold_preparation, "Binder Curing", None, None, "kgCO2", is_header=True)
    #     # self.create_item(mold_preparation, "Model Preheating", None, None, "kgCO2", is_header=True)
    #     # self.create_item(mold_preparation, "Mold Coating", None, None, "kgCO2", is_header=True)

    #     # Batch Components
    #     batch_component = self.create_item(materials_emission, "Batch Components", None, None, "kgCO2", is_header=True)
    #     self.create_item(batch_component, "Mass of Batch", None, None, "kg", is_input=True)
    #     self.create_item(batch_component, "Mass of Pig Iron", None, None, "kg", is_input=True)
    #     self.create_item(batch_component, "Mass of Scrap", None, None, "kg", is_input=True)
    #     self.create_item(batch_component, "Recarburizer", None, None, "kg", is_input=True)
    #     self.create_item(batch_component, "Alloying Elements", None, None, "kg", is_input=True)

    #     # === Energy Emission ===
    #     energy_emission = self.create_item(self.tree, "Energy Emission", None, None, "kgCO2", is_header=True)

    #     # Melting Process
    #     melting = self.create_item(energy_emission, "Melting", None, None, "kgCO2", is_header=True)
    #     cupola = self.create_item(melting, "Cupola", None, None, "kgCO2", is_header=True)
    #     self.create_item(cupola, "Melting Total Mass", None, None, "kg", is_input=True)
    #     self.create_item(cupola, "Operation Temperature", None, None, "°C", is_input=True)
    #     self.create_item(cupola, "Operation Time", None, None, "hours", is_input=True)

    #     # Post-Processing
    #     post_process = self.create_item(energy_emission, "Post-Processing", None, None, "kgCO2", is_header=True)
    #     self.create_item(post_process, "Heat Treatment", None, None, "kgCO2", is_header=True)
    #     self.create_item(post_process, "Cleaning", None, None, "kgCO2", is_header=True)
    #     self.create_item(post_process, "Machining", None, None, "kgCO2", is_header=True)

    #     # === Fuel Emission ===
    #     fuel_emission = self.create_item(self.tree, "Fuel Emission", None, None, "kgCO2", is_header=True)

    #     # Add fuel-specific inputs if available (example placeholder)
    #     self.create_item(fuel_emission, "Diesel Usage", None, None, "liters", is_input=True)
    #     self.create_item(fuel_emission, "Natural Gas Usage", None, None, "m³", is_input=True)

    #     # === Total CO2 Emission ===
    #     self.create_item(self.tree, "Total CO2 Emission", None, None, "kgCO2", is_header=True, style="yellow")