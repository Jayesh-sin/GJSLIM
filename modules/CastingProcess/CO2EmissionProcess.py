from main import * 
import pandas as pd

temp_dir = os.path.join(os.getcwd(), "temp\CO2EmissionProcess")

class CO2EmissionProcess:
    
    def __init__(self, parent=None):
        ''' This function initializes the CO2EmissionProcess class.
            It sets up the UI elements and connects signals to slots.
        '''
        self.parent = parent
        self.tree = self.parent.CO2emissionCastingOperationTreeWidget 
        self.manageTree = self.parent.castingProcessTreeLibrary
        

        self.refresh_library()

        self.setupTree()
        
        self.calculator = CO2Calculator(self.tree)
        self.visualizer = CO2Visualization(parent=self.parent)
        self.current_tab = self.parent.tabWidget_2.currentIndex()

        self.parent.tabWidget_2.currentChanged.connect(self.update_button_behavior)
        self.update_button_behavior()  # Initialize
        
    def update_button_behavior(self):

        current_tab = self.parent.tabWidget_2.currentIndex()
        if current_tab == 0:
            # If the current tab is CO2 Emission Process
            self.parent.addParameterCO2CProcessBtn.setEnabled(True)
            self.parent.functionParameterCO2CProcessBtn.setEnabled(True)
            self.parent.editParameterCO2CProcessBtn.setEnabled(True)
            self.parent.searchParameterCO2CProcessBtn.setEnabled(True)
            self.parent.saveProcessCO2ProcessBtn.setEnabled(True)
        else:
            self.parent.addParameterCO2CProcessBtn.setEnabled(False)
            self.parent.functionParameterCO2CProcessBtn.setEnabled(False)
            self.parent.editParameterCO2CProcessBtn.setEnabled(False)
            self.parent.searchParameterCO2CProcessBtn.setEnabled(False)
            self.parent.saveProcessCO2ProcessBtn.setEnabled(False)


    def setupTree(self):
        ''' This function is the main entry point for the CO2Emission module.
            It initializes the module, sets up the UI, and connects signals to slots.
        '''
        # Configure the tree widget
        
        self.tree.setColumnCount(5)
        self.tree.setHeaderLabels(["Name", "EmissionFactor", "Value", "Unit", "Recovered Value (%)" ])
        self.tree.setAlternatingRowColors(True)
        
        self.manageTree.setHeaderLabels(["Processes"])
        self.manageTree.setColumnCount(1)
        self.manageTree.setAlternatingRowColors(True)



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
        csv_filename1 = "CO2EmissionProcessPredefined.csv"
        self.known_csv_path = os.path.join(os.getcwd(), csv_filename1)
        
        self.import_csv(self.parent, self.known_csv_path)
        self.parent.importCO2CProcessBtn.clicked.connect(lambda: self.import_csv(self.parent))
        self.parent.exportCO2CProcessBtn.clicked.connect(lambda: self.export_tree_to_csv(self.parent))
        self.parent.saveProcessCO2ProcessBtn.clicked.connect(lambda: self.export_tree_to_temp_csv())
        self.parent.newProcessCO2ProcessBtn.clicked.connect(lambda: self.newProcess())
        self.manageTree.itemDoubleClicked.connect(self.handle_double_click)
        
        
        self.parent.pieChartVisCO2ProcessBtn.clicked.connect(lambda: self.visualizer.load_csv_file())
        
    def newProcess(self):
        """Create a new process"""

        # Ask the user if they want to save the current process
        reply = QMessageBox.question(
            self.parent,
            "Save Process",
            "Do you want to save the last process before creating a new one?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.Yes
        )

        if reply == QMessageBox.Yes:
            self.export_tree_to_temp_csv()

        # Clear the tree
        self.tree.clear()

        # Set up the tree with default categories
        self.import_csv(self.parent, self.known_csv_path)

        # Refresh the library
        self.refresh_library()
        
        
    def refresh_library(self):
        """Scans the LIBRARY_DIR and populates the tree with CSV files."""
        self.manageTree.clear()
        if not os.path.exists(temp_dir):
            # Attempt to create it if it doesn't exist, as files are saved here
            try:
                os.makedirs(temp_dir)
                
            except OSError as e:
                QMessageBox.warning(self.parent, "Library Directory Missing",
                                    f"Cannot access or create library directory '{temp_dir}': {e}\n"
                                    "CSV files cannot be listed.")
                return

        library_dir = QDir(temp_dir)
        # Filter for CSV files
        csv_files = library_dir.entryList(["*.csv"], QDir.Filter.Files | QDir.Filter.NoDotAndDotDot)


        for file_name in csv_files:
            tree_item = QTreeWidgetItem(self.manageTree, [file_name])
            tree_item.setFlags(tree_item.flags() | Qt.ItemFlag.ItemIsUserCheckable)
            tree_item.setCheckState(0, Qt.CheckState.Unchecked) # Column 0, Unchecked
            
                
    def export_tree_to_temp_csv(self):
        base_filename = "process"
        i = 1
        while True:
            file_name = f"{base_filename}{i}.csv"
            full_path = os.path.join(temp_dir, file_name)
            if not os.path.exists(full_path):
                break
            i += 1
        try:
            with open(full_path, 'w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file, delimiter=';')
                writer.writerow(["Path", "EmissionFactor", "Value", "Unit", "Recovered Value (%)", "HeadCategory"])
                self.export_items(self.tree.invisibleRootItem(), "", writer)

            
            self.refresh_library()

        except Exception as e:
            QMessageBox.critical(
                self.parent,
                "Error Saving CSV",
                f"Could not save to '{full_path}':\n{e}",
                QMessageBox.Ok
            )


    def cleanup_temp_dir(self):
        try:
            if os.path.exists(temp_dir):
                shutil.rmtree(temp_dir)
                print(f"Temporary directory '{temp_dir}' deleted.")
        except Exception as e:
            print(f"Error cleaning up temp directory: {e}")
    
    
        
    def add_parameter(self):
        """Add a new parameter to the selected item or category"""

        current_item = self.tree.currentItem()
        
        if not current_item:
            QMessageBox.information(self.parent, "Selection Required",
                                "Please select a category where you want to add the new parameter.")
            return
        
        # Check if the current item is a header
        is_header = current_item.font(0).bold()
        
        # Get the path of the current item to determine what type of dialog to show
        parent_path = self.get_item_path(current_item)
        
        # Determine which dialog to show based on the category
        if "Energy Carbon Emission" in parent_path or current_item.text(0) == "Energy Carbon Emission":
            # For energy emissions section - need to choose between Fuel or Electrical
                   
            dialog = FuelDialog(self.parent)
        elif "Process Carbon Emission" in parent_path or current_item.text(0) == "process carbon emission":
                dialog = ElectricalMachineDialog(self.parent)

        elif "Materials Emission" in parent_path or current_item.text(0) == "Materials Emission":
            # For material emissions
            dialog = MaterialDialog(self.parent)
        else:
            # Default to material dialog
            dialog = MaterialDialog(self.parent)
        
        if dialog.exec():
            data = dialog.get_data()
            
            # Create the new item with user-provided data
            if isinstance(dialog, FuelDialog):
                # For fuel parameters
                new_item = self.create_item(
                    current_item,
                    data["name"],
                    data["emission_factor"] + " kgCO₂/" + data["unit"],
                    data["quantity"],
                    data["unit"],
                    "0",  # No recovery for fuel typically
                )
            elif isinstance(dialog, ElectricalMachineDialog):
                # For electrical machine parameters
                new_item = self.create_item(
                    current_item,
                    data["name"],
                    data["grid_emission"] + " kgCO₂/kWh",
                    data["energy_consumption"],
                    "kWh",
                    data["recovery"],
                )
            else:
                # For material parameters
                new_item = self.create_item(
                    current_item,
                    data["name"],
                    data["carbon_emission_factor"] + " kgCO2/kg",
                    data["mass"],
                    data["unit"],
                    data["recovery"],
                )
            
            # Calculate and update emissions
            self.calculator.update_parent_emissions(new_item)
        
        # Make sure the parent is expanded to show the new item
        current_item.setExpanded(True)

    def choose_energy_type_dialog(self):
        """Show dialog to choose energy type: Fuel or Electrical"""
        
        dialog = QDialog(self.parent)
        dialog.setWindowTitle("Choose Energy Type")
        dialog.setMinimumWidth(300)
        
        layout = QVBoxLayout(dialog)
        layout.addWidget(QLabel("Please select the type of energy:"))
        
        fuel_btn = QPushButton("Fuel Consumption")
        electrical_btn = QPushButton("Electrical Machine")
        
        # Store the choice
        dialog.choice = None
        
        fuel_btn.clicked.connect(lambda: self.set_dialog_choice(dialog, "Fuel"))
        electrical_btn.clicked.connect(lambda: self.set_dialog_choice(dialog, "Electrical"))
        
        layout.addWidget(fuel_btn)
        layout.addWidget(electrical_btn)
        
        button_box = QDialogButtonBox(QDialogButtonBox.Cancel)
        button_box.rejected.connect(dialog.reject)
        layout.addWidget(button_box)
        
        dialog.exec()
        return dialog.choice
    
    def handle_double_click(self, item: QTreeWidgetItem, column: int):
        name = item.text(column)
        
        csv_path = os.path.join(temp_dir, name)
        self.import_csv(self.parent, file_path=csv_path)
        
        
    def set_dialog_choice(self, dialog, choice):
        """Helper method to set the dialog choice and accept"""
        dialog.choice = choice
        dialog.accept()

    def edit_parameter(self):
        """Edit the selected parameter"""
        current_item = self.tree.currentItem()
        
        if not current_item:
            QMessageBox.information(self.parent, "Selection Required", 
                                "Please select a parameter to edit.")
            return
        
        # Check if the item is predefined
        is_predefined = current_item.data(0, Qt.UserRole)
        
        if is_predefined:
            QMessageBox.warning(self.parent, "Cannot Edit", 
                            "Predefined parameters cannot be edited.")
            return
        
        # Determine what type of item this is (material, fuel, or electrical)
        # This is a simplified approach - in reality, you might want to store this info in item data
        item_path = self.get_item_path(current_item)
        emission_factor_text = current_item.text(1)
        
        # Get current item data
        item_data = {
            "name": current_item.text(0),
            "value": current_item.text(2),
            "unit": current_item.text(3),
            "recovery": current_item.text(4),
            "is_input": current_item.data(0, Qt.UserRole + 1)
        }
        
        # Choose the right dialog based on path and emission factor format
        if "Energy Carbon Emission" in item_path:
            if "kWh" in current_item.text(3) or "kWh" in emission_factor_text:
                # This is an electrical machine
                dialog = ElectricalMachineDialog(self.parent, edit_mode=True, item_data=item_data)
            else:
                # This is a fuel
                dialog = FuelDialog(self.parent, edit_mode=True, item_data=item_data)
        else:
            # This is a material
            dialog = MaterialDialog(self.parent, edit_mode=True, item_data=item_data)
        
        # Show the appropriate dialog to edit parameter details
        if dialog.exec():
            data = dialog.get_data()
            
            # Update the item with new data based on dialog type
            if isinstance(dialog, FuelDialog):
                # For fuel parameters
                current_item.setText(0, data["name"])
                current_item.setText(1, data["emission_factor"] + " kgCO₂/" + data["unit"])
                current_item.setText(2, data["quantity"])
                current_item.setText(3, data["unit"])
                # Recovery stays at 0 for fuel
            elif isinstance(dialog, ElectricalMachineDialog):
                # For electrical machine parameters
                current_item.setText(0, data["name"])
                current_item.setText(1, data["grid_emission"] + " kgCO₂/kWh")
                current_item.setText(2, data["energy_consumption"])
                current_item.setText(3, "kWh")
                current_item.setText(4, data["recovery"])
            else:
                # For material parameters
                current_item.setText(0, data["name"])
                current_item.setText(1, data["carbon_emission_factor"] + " kgCO2/kg")
                current_item.setText(2, data["mass"])
                current_item.setText(3, data["unit"])
                current_item.setText(4, data["recovery"])
            
            # Update is_input status
            current_item.setData(0, Qt.UserRole + 1, data.get("is_input", False))
            
            # Update background color based on is_input
            if data.get("is_input", False):
                for col in range(5):
                    current_item.setBackground(col, QColor("#fff599"))
            else:
                for col in range(5):
                    current_item.setBackground(col, QColor())
            
            self.calculator.update_parent_emissions(current_item)
        
        
    def get_item_path(self, item):
        """Get the full path of an item (for checking category)"""
        path = []
        while item:
            path.insert(0, item.text(0))
            item = item.parent()
        return "/".join(path)
    
    
    def delete_parameter(self):
        current_tab_index = self.parent.tabWidget_2.currentIndex()
        if current_tab_index == 1:
            self.visualizer.delete_selected_item()
            return
        
        if not current_item:
            # Use self.parent instead of self as the parent for QMessageBox
            QMessageBox.information(self.parent, "Selection Required",
                                "Please select a parameter to delete.")
            return
        
        # Check if the item is predefined
        is_predefined = current_item.data(0, Qt.UserRole)
        
        if is_predefined:
            # Use self.parent instead of self as the parent for QMessageBox
            QMessageBox.warning(self.parent, "Cannot Delete",
                            "Predefined parameters cannot be deleted.")
            return
        
        # Confirm delete operation
        # Use self.parent instead of self as the parent for QMessageBox
        reply = QMessageBox.question(self.parent, "Confirm Delete",
                                    f"Are you sure you want to delete '{current_item.text(0)}'?",
                                    QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        
        if reply == QMessageBox.Yes:
            # Get the parent item before deletion
            parent_item = current_item.parent()
            
            # Remove the item
            if parent_item:
                parent_item.removeChild(current_item)
            else:
                # This is a top-level item
                index = self.tree.indexOfTopLevelItem(current_item)
                self.tree.takeTopLevelItem(index)
            
            # Recalculate emissions for the parent and all ancestors after deletion
            if parent_item:
                self.update_emissions_recursively(parent_item)
            else:
                # If it was a top-level item, recalculate all emissions
                self.calculate_all_emissions()


    def update_emissions_recursively(self, item):
        """Recursively update emissions for an item and all its parents"""
        current_item = item
        
        # Update emissions from the given item all the way up to the root
        while current_item:
            # Calculate total for this item based on its children
            total = 0
            for i in range(current_item.childCount()):
                child = current_item.child(i)
                if child.text(2):  # If child has a value
                    try:
                        child_value = float(child.text(2))
                        # Apply recovery percentage if it's a leaf node (has no children)
                        if child.childCount() == 0 and child.text(4):
                            try:
                                recovery_percent = float(child.text(4))
                                child_value = child_value * (1 - recovery_percent / 100)
                            except ValueError:
                                pass
                        total += child_value
                    except ValueError:
                        pass
            
            # Update this item's emission value
            current_item.setText(2, str(round(total, 6)))
            
            # Move to parent
            current_item = current_item.parent()


    # Alternative simpler approach - you can use this instead of update_emissions_recursively
    def update_all_ancestors(self, item):
        """Update emissions for all ancestors of the given item"""
        current_item = item
        
        while current_item:
            # Use the existing calculator method if it works for single items
            if hasattr(self.calculator, 'calculate_item_emission'):
                self.calculator.calculate_item_emission(current_item)
            else:
                # Fallback to manual calculation
                self.calculate_item_total(current_item)
            
            # Move to parent
            current_item = current_item.parent()


    def calculate_item_total(self, item):
        """Calculate total emissions for a single item based on its children"""
        if item.childCount() == 0:
            return  # Leaf node, no calculation needed
        
        total = 0
        for i in range(item.childCount()):
            child = item.child(i)
            if child.text(2):  # If child has a value
                try:
                    child_value = float(child.text(2))
                    # Apply recovery if this is a leaf node
                    if child.childCount() == 0 and child.text(4):
                        try:
                            recovery_percent = float(child.text(4))
                            child_value = child_value * (1 - recovery_percent / 100)
                        except ValueError:
                            pass
                    total += child_value
                except ValueError:
                    pass
        
        # Update this item's emission value
        item.setText(2, str(round(total, 6)))



                
    def edit_parameter(self):
        """Edit the selected parameter"""
        current_item = self.tree.currentItem()
        
        if not current_item:
            QMessageBox.information(self.parent, "Selection Required", 
                                "Please select a parameter to edit.")
            return
        
        # Check if the item is predefined
        is_predefined = current_item.data(0, Qt.UserRole)
        
        if is_predefined:
            QMessageBox.warning(self.parent, "Cannot Edit", 
                            "Predefined parameters cannot be edited.")
            return
        
        # Determine what type of item this is (material, fuel, or electrical)
        # This is a simplified approach - in reality, you might want to store this info in item data
        item_path = self.get_item_path(current_item)
        emission_factor_text = current_item.text(1)
        
        # Get current item data with all necessary fields
        item_data = {
            "name": current_item.text(0),
            "value": current_item.text(2),
            "unit": current_item.text(3),
            "recovery": current_item.text(4),
            "is_input": current_item.data(0, Qt.UserRole + 1)
        }
        
        # Choose the right dialog based on path and emission factor format
        if "Energy Carbon Emission" in item_path:
            if "kWh" in current_item.text(3) or "kWh" in emission_factor_text:
                # This is an electrical machine
                # Parse emission factor for electrical machines
                emission_factor = emission_factor_text.replace(" kgCO₂/kWh", "").strip()
                item_data.update({
                    "grid_emission": emission_factor,
                    "energy_consumption": current_item.text(2)
                })
                dialog = ElectricalMachineDialog(self.parent, edit_mode=True, item_data=item_data)
            else:
                # This is a fuel
                # Parse emission factor and unit for fuel
                ef_parts = emission_factor_text.replace(" kgCO₂/", "").strip()
                emission_factor = ef_parts.split()[0] if ef_parts else "0"
                fuel_unit = current_item.text(3)
                item_data.update({
                    "emission_factor": emission_factor,
                    "quantity": current_item.text(2),
                    "fuel_unit": fuel_unit
                })
                dialog = FuelDialog(self.parent, edit_mode=True, item_data=item_data)
        else:
            # This is a material
            # Parse emission factor for materials
            emission_factor = emission_factor_text.replace(" kgCO2/kg", "").strip()
            item_data.update({
                "mass": current_item.text(2),
                "carbon_emission_factor": emission_factor,
                "material_type": "Unknown",  # You might want to store this in item data
                "is_custom": True  # Assume custom since it's being edited
            })
            dialog = MaterialDialog(self.parent, edit_mode=True, item_data=item_data)
        
        # Show the appropriate dialog to edit parameter details
        if dialog.exec():
            data = dialog.get_data()
            
            # Update the item with new data based on dialog type
            if isinstance(dialog, FuelDialog):
                # For fuel parameters
                current_item.setText(0, data["name"])
                current_item.setText(1, data["emission_factor"] + " kgCO₂/" + data["unit"])
                current_item.setText(2, data["quantity"])
                current_item.setText(3, data["unit"])
                current_item.setText(4, "0")  # Recovery stays at 0 for fuel typically
            elif isinstance(dialog, ElectricalMachineDialog):
                # For electrical machine parameters
                current_item.setText(0, data["name"])
                current_item.setText(1, data["grid_emission"] + " kgCO₂/kWh")
                current_item.setText(2, data["energy_consumption"])
                current_item.setText(3, "kWh")
                current_item.setText(4, data["recovery"])
            else:
                # For material parameters
                current_item.setText(0, data["name"])
                current_item.setText(1, data["carbon_emission_factor"] + " kgCO2/kg")
                current_item.setText(2, data["mass"])
                current_item.setText(3, data["unit"])
                current_item.setText(4, data["recovery"])
            
            # Update is_input status if it exists in the data
            if "is_input" in data:
                current_item.setData(0, Qt.UserRole + 1, data.get("is_input", False))
                
                # Update background color based on is_input
                if data.get("is_input", False):
                    for col in range(5):  # Updated to 5 columns
                        current_item.setBackground(col, QColor("#fff599"))
                else:
                    for col in range(5):  # Updated to 5 columns
                        current_item.setBackground(col, QColor())
            
            # Recalculate emissions after editing
            self.calculator.update_parent_emissions(current_item)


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


        
    def create_item(self, parent, name, forumula, value, unit, recoveredValue, is_input=False, is_header=False, style=False):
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
                    is_header = row[5].lower() == 'true' if len(row) > 5 else False # Handle if 'is_header' is missing
                    
                    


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
        self.calculate_all_emissions()

    def calculate_all_emissions(self):
        """Calculate emissions for all items in the tree"""
        # Process all top-level items
        for i in range(self.tree.topLevelItemCount()):
            self.calculate_subtree_emissions(self.tree.topLevelItem(i))
            
            
    def calculate_subtree_emissions(self, item):
        """Recursively calculate emissions for a subtree"""
        # First process all children from bottom up
        for i in range(item.childCount()):
            self.calculate_subtree_emissions(item.child(i))
        
        # If this is a leaf node, no further calculation needed
        if item.childCount() == 0:
            return
            
        # For non-leaf nodes, sum up all child emissions
        total = 0
        for i in range(item.childCount()):
            child = item.child(i)
            if child.text(2):  # If child has a value
                try:
                    total += float(child.text(2))
                except ValueError:
                    pass
                    
        # Update this item's emission value
        item.setText(2, str(round(total, 6)))

class MaterialDialog(QDialog):
    def __init__(self, parent=None, edit_mode=False, item_data=None):
        super().__init__(parent)
        self.setWindowTitle("Add New Material" if not edit_mode else "Edit Material")
        self.setMinimumWidth(400)
        csv_filename = "MaterialLibrary.csv"
        self.csv_path = os.path.join(os.getcwd(), csv_filename)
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
            self.recovery_edit.setValue(float(item_data.get("carbon_emission_factor_recovery", 0)))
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
    def update_cef_visibility(self):
        """Update the visibility and editability of the Carbon Emission Factor field"""
        if self.is_custom_material:
            # For custom materials, make CEF editable
            self.cef_edit.setReadOnly(False)
            self.cef_edit.setStyleSheet("")  # Remove any disabled styling
            
            # If it's a new custom material, clear the CEF value so user enters it
            if not hasattr(self, '_cef_initialized') or not self._cef_initialized:
                self.cef_edit.setValue(0.0)
                self._cef_initialized = True
                
        else:
            # For library materials, make CEF read-only (but still visible)
            self.cef_edit.setReadOnly(True)
            self.cef_edit.setStyleSheet("QDoubleSpinBox { background-color: #f0f0f0; }")
            
            # The value should already be set by material_selected() method
        
class FuelDialog(QDialog):
    def __init__(self, parent=None, edit_mode=False, item_data=None):
        super().__init__(parent)
        self.setWindowTitle("Add New Fuel" if not edit_mode else "Edit Fuel")
        self.setMinimumWidth(400)
        csv_filename = "FuelLibrary.csv"  # You'll need to create this file
        self.csv_path = os.path.join(os.getcwd(), csv_filename)
        self.fuels_data = self.load_fuels_from_csv()
        
        # Form layout for input fields
        self.form_layout = QFormLayout()
        
        # Fuel Type (enumeration - from CSV categories)
        self.fuel_type = QComboBox()
        self.fuel_type.setEditable(False)
        
        # Get unique categories from CSV
        categories = list(set(data['Category'] for data in self.fuels_data))
        self.fuel_type.addItems(categories)
        self.form_layout.addRow("Fuel Type:", self.fuel_type)
        
        # Name field (for existing fuels from enumeration)
        self.name_edit = QComboBox()
        self.name_edit.setEditable(True)  # Allow custom entries
        self.form_layout.addRow("Fuel Name:", self.name_edit)
        
        # Quantity field (real number)
        self.quantity_edit = QDoubleSpinBox()
        self.quantity_edit.setRange(0, 999999)
        self.quantity_edit.setDecimals(2)
        self.quantity_edit.setSingleStep(0.1)
        self.form_layout.addRow("Quantity:", self.quantity_edit)
        
        # Unit field
        self.unit_edit = QComboBox()
        self.unit_edit.addItems(["liter", "kg", "m³"])
        self.form_layout.addRow("Unit:", self.unit_edit)
        
        # Emission Factor field (real number)
        self.emission_factor_edit = QDoubleSpinBox()
        self.emission_factor_edit.setRange(0, 1000)
        self.emission_factor_edit.setDecimals(6)
        self.emission_factor_edit.setSuffix(" kg CO₂/unit")
        self.form_layout.addRow("Emission Factor:", self.emission_factor_edit)
        
        # Track if this is a custom fuel
        self.is_custom_fuel = False
        self.original_fuel_data = None
        
        # Connect signals
        self.fuel_type.currentIndexChanged.connect(self.update_fuel_names)
        self.name_edit.currentIndexChanged.connect(self.fuel_selected)
        self.name_edit.editTextChanged.connect(self.check_custom_fuel)
        
        # Fill the name dropdown with the first category items
        self.update_fuel_names()
        
        # Fill fields if in edit mode
        if edit_mode and item_data:
            self.fuel_type.setCurrentText(item_data.get("fuel_type", ""))
            self.name_edit.setCurrentText(item_data.get("name", ""))
            self.quantity_edit.setValue(float(item_data.get("quantity", 0)))
            self.unit_edit.setCurrentText(item_data.get("unit", "liter"))
            self.emission_factor_edit.setValue(float(item_data.get("emission_factor", 0)))
            self.is_custom_fuel = item_data.get("is_custom", False)
        
        # Buttons
        self.button_box = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        self.button_box.accepted.connect(self.validate_and_accept)
        self.button_box.rejected.connect(self.reject)
        
        # Main layout
        main_layout = QVBoxLayout(self)
        main_layout.addLayout(self.form_layout)
        main_layout.addWidget(self.button_box)
        
        self.setLayout(main_layout)
    
    def load_fuels_from_csv(self):
        """Load fuels data from the CSV file"""
        fuels = []
        try:
            with open(self.csv_path, 'r', encoding='utf-8') as file:
                reader = csv.reader(file, delimiter=';')
                headers = next(reader)  # Skip header row
                
                for row in reader:
                    if len(row) >= 3:  # Ensure we have at least category, name, and emission factor
                        fuel = {
                            'Category': row[0],
                            'Fuel Name': row[1],
                            'Emission Factor': row[2],
                            'Unit': row[3] if len(row) > 3 else 'liter'
                        }
                        fuels.append(fuel)
        except FileNotFoundError:
            # Provide default fuels if file not found
            fuels = [
                {'Category': 'Liquid Fuel', 'Fuel Name': 'Diesel', 'Emission Factor': '2.68', 'Unit': 'liter'},
                {'Category': 'Liquid Fuel', 'Fuel Name': 'Gasoline', 'Emission Factor': '2.31', 'Unit': 'liter'},
                {'Category': 'Gas Fuel', 'Fuel Name': 'Natural Gas', 'Emission Factor': '2.75', 'Unit': 'm³'},
                {'Category': 'Solid Fuel', 'Fuel Name': 'Coal', 'Emission Factor': '2.42', 'Unit': 'kg'}
            ]
        except Exception as e:
            from PySide6.QtWidgets import QMessageBox
            QMessageBox.warning(self, "Error", f"Failed to load fuels library: {str(e)}")
            fuels = [
                {'Category': 'Liquid Fuel', 'Fuel Name': 'Diesel', 'Emission Factor': '2.68', 'Unit': 'liter'},
                {'Category': 'Gas Fuel', 'Fuel Name': 'Natural Gas', 'Emission Factor': '2.75', 'Unit': 'm³'}
            ]
            
        return fuels
    
    def update_fuel_names(self):
        """Update the fuel names dropdown based on the selected category"""
        current_category = self.fuel_type.currentText()
        self.name_edit.clear()
        
        # Filter fuels by the selected category
        filtered_fuels = [
            fuel['Fuel Name'] for fuel in self.fuels_data 
            if fuel['Category'] == current_category
        ]
        
        self.name_edit.addItems(sorted(filtered_fuels))
        
        # Auto-select the first fuel if available
        if self.name_edit.count() > 0:
            self.name_edit.setCurrentIndex(0)
            self.fuel_selected()
        else:
            self.is_custom_fuel = True
    
    def fuel_selected(self):
        """Handle fuel selection from the dropdown"""
        current_name = self.name_edit.currentText()
        
        # Find the selected fuel in our data
        found_fuel = None
        for fuel in self.fuels_data:
            if (fuel['Category'] == self.fuel_type.currentText() and 
                fuel['Fuel Name'] == current_name):
                found_fuel = fuel
                break
        
        self.original_fuel_data = found_fuel
        
        if found_fuel:
            self.is_custom_fuel = False
            
            # Set the Emission Factor value
            ef_value = 0.0
            if found_fuel['Emission Factor'] and found_fuel['Emission Factor'].lower() != 'n/a':
                try:
                    ef_value = float(found_fuel['Emission Factor'])
                except ValueError:
                    pass
            
            self.emission_factor_edit.setValue(ef_value)
            self.unit_edit.setCurrentText(found_fuel.get('Unit', 'liter'))
        else:
            self.is_custom_fuel = True
    
    def check_custom_fuel(self, text):
        """Check if the user is entering a custom fuel (not in the predefined list)"""
        current_text = self.name_edit.currentText()
        
        # Check if this is a known fuel name
        self.is_custom_fuel = not any(
            fuel['Fuel Name'] == current_text and 
            fuel['Category'] == self.fuel_type.currentText()
            for fuel in self.fuels_data
        )
        
        if not self.is_custom_fuel:
            self.fuel_selected()  # Refresh the selection
    
    def validate_and_accept(self):
        """Validate inputs before accepting"""
        errors = []
        
        if not self.name_edit.currentText().strip():
            errors.append("Fuel name is required")
            
        if self.is_custom_fuel:
            if self.emission_factor_edit.value() <= 0:
                errors.append("Emission factor must be positive for custom fuels")
                
            # Ask if the user wants to add this custom fuel to the library
            if not errors:
                reply = QMessageBox.question(
                    self, 
                    "Custom Fuel", 
                    f"Would you like to add '{self.name_edit.currentText()}' to the fuels library?",
                    QMessageBox.Yes | QMessageBox.No,
                    QMessageBox.No
                )
                
                if reply == QMessageBox.Yes:
                    self.add_fuel_to_library()
        
        if errors:
            # Show error message
            from PySide6.QtWidgets import QMessageBox
            QMessageBox.warning(self, "Validation Error", "\n".join(errors))
            return
            
        self.accept()
    
    def add_fuel_to_library(self):
        """Add the current custom fuel to the CSV library"""
        try:
            # Prepare the new row data
            new_row = [
                self.fuel_type.currentText(),
                self.name_edit.currentText(),
                str(self.emission_factor_edit.value()),
                self.unit_edit.currentText(),
                "Custom added fuel"  # Notes
            ]
            
            # Try to append to the CSV file
            try:
                with open(self.csv_path, 'a', newline='', encoding='utf-8') as file:
                    writer = csv.writer(file, delimiter=';')
                    writer.writerow(new_row)
                
                # Update our internal data
                self.fuels_data.append({
                    'Category': self.fuel_type.currentText(),
                    'Fuel Name': self.name_edit.currentText(),
                    'Emission Factor': str(self.emission_factor_edit.value()),
                    'Unit': self.unit_edit.currentText()
                })
                
                QMessageBox.information(self, "Success", "Fuel added to library successfully!")
                
            except PermissionError:
                QMessageBox.warning(self, "Access Denied", 
                    f"Cannot write to file: {self.csv_path}\nMake sure the file is not open in another program.")
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to add fuel to library: {str(e)}")
    
    def get_data(self):
        """Return the dialog data"""
        return {
            "fuel_type": self.fuel_type.currentText(),
            "name": self.name_edit.currentText(),
            "quantity": str(self.quantity_edit.value()),
            "unit": self.unit_edit.currentText(),
            "emission_factor": str(self.emission_factor_edit.value()),
            "is_custom": self.is_custom_fuel
        }

class ElectricalMachineDialog(QDialog):
    def __init__(self, parent=None, edit_mode=False, item_data=None):
        super().__init__(parent)
        self.setWindowTitle("Add New Electrical Machine" if not edit_mode else "Edit Electrical Machine")
        self.setMinimumWidth(400)
        csv_filename = "ElectricalMachineLibrary.csv"
        self.csv_path = os.path.join(os.getcwd(), csv_filename)
        self.machines_data = self.load_machines_from_csv()
        
        # Form layout for input fields
        self.form_layout = QFormLayout()
        
        # Machine Type (enumeration - from CSV categories)
        self.machine_type = QComboBox()
        self.machine_type.setEditable(False)
        
        # Get unique categories from CSV
        categories = list(set(data['Category'] for data in self.machines_data))
        self.machine_type.addItems(categories)
        self.form_layout.addRow("Machine Type:", self.machine_type)
        
        # Machine Name field (for existing machines from enumeration)
        self.name_edit = QComboBox()
        self.name_edit.setEditable(True)  # Allow custom entries
        self.form_layout.addRow("Machine Name:", self.name_edit)
        
        # Power Rating field (real number)
        self.power_edit = QDoubleSpinBox()
        self.power_edit.setRange(0, 100000)
        self.power_edit.setDecimals(2)
        self.power_edit.setSingleStep(0.5)
        self.power_edit.setSuffix(" kW")
        self.form_layout.addRow("Power Rating:", self.power_edit)
        
        # Runtime field (real number)
        self.runtime_edit = QDoubleSpinBox()
        self.runtime_edit.setRange(0, 999999)
        self.runtime_edit.setDecimals(2)
        self.runtime_edit.setSingleStep(0.1)
        self.form_layout.addRow("Runtime:", self.runtime_edit)
        
        # Runtime Unit field
        self.runtime_unit_edit = QComboBox()
        self.runtime_unit_edit.addItems(["hours", "minutes"])
        self.form_layout.addRow("Runtime Unit:", self.runtime_unit_edit)
        
        # Load Factor field (real number)
        self.load_factor_edit = QDoubleSpinBox()
        self.load_factor_edit.setRange(0, 100)
        self.load_factor_edit.setDecimals(2)
        self.load_factor_edit.setSuffix(" %")
        self.load_factor_edit.setValue(100)  # Default to 100%
        self.form_layout.addRow("Load Factor:", self.load_factor_edit)
        
        # Recovery Rate field (real number)
        self.recovery_edit = QDoubleSpinBox()
        self.recovery_edit.setRange(0, 100)
        self.recovery_edit.setDecimals(2)
        self.recovery_edit.setSuffix(" %")
        self.recovery_edit.setValue(0)  # Default to 0%
        self.form_layout.addRow("Recovery Rate:", self.recovery_edit)
        
        # Grid Emission Factor (kg CO2/kWh)
        self.grid_emission_edit = QDoubleSpinBox()
        self.grid_emission_edit.setRange(0, 10)
        self.grid_emission_edit.setDecimals(6)
        self.grid_emission_edit.setSuffix(" kg CO₂/kWh")
        self.grid_emission_edit.setValue(0.5)  # Default emission factor
        self.form_layout.addRow("Grid Emission Factor:", self.grid_emission_edit)
        
        # Track if this is a custom machine
        self.is_custom_machine = False
        self.original_machine_data = None
        
        # Connect signals
        self.machine_type.currentIndexChanged.connect(self.update_machine_names)
        self.name_edit.currentIndexChanged.connect(self.machine_selected)
        self.name_edit.editTextChanged.connect(self.check_custom_machine)
        
        # Fill the name dropdown with the first category items
        self.update_machine_names()
        
        # Fill fields if in edit mode
        if edit_mode and item_data:
            self.machine_type.setCurrentText(item_data.get("machine_type", ""))
            self.name_edit.setCurrentText(item_data.get("name", ""))
            self.power_edit.setValue(float(item_data.get("power", 0)))
            self.runtime_edit.setValue(float(item_data.get("runtime", 0)))
            self.runtime_unit_edit.setCurrentText(item_data.get("runtime_unit", "hours"))
            self.load_factor_edit.setValue(float(item_data.get("load_factor", 100)))
            self.recovery_edit.setValue(float(item_data.get("recovery", 0)))
            self.grid_emission_edit.setValue(float(item_data.get("grid_emission", 0.5)))
            self.is_custom_machine = item_data.get("is_custom", False)
        
        # Buttons
        self.button_box = QDialogButtonBox(QDialogButtonBox.Ok | QDialogButtonBox.Cancel)
        self.button_box.accepted.connect(self.validate_and_accept)
        self.button_box.rejected.connect(self.reject)
        
        # Main layout
        main_layout = QVBoxLayout(self)
        main_layout.addLayout(self.form_layout)
        main_layout.addWidget(self.button_box)
        
        self.setLayout(main_layout)
    
    def load_machines_from_csv(self):
        """Load electrical machines data from the CSV file"""
        machines = []
        try:
            with open(self.csv_path, 'r', encoding='utf-8') as file:
                reader = csv.reader(file, delimiter=';')
                headers = next(reader)  # Skip header row
                
                for row in reader:
                    if len(row) >= 3:  # Ensure we have at least category, name, and power rating
                        machine = {
                            'Category': row[0],
                            'Machine Name': row[1],
                            'Power Rating': row[2],
                            'Grid Emission Factor': row[3] if len(row) > 3 else '0.5'
                        }
                        machines.append(machine)
        except FileNotFoundError:
            # Provide default machines if file not found
            machines = [
                {'Category': 'Melting Equipment', 'Machine Name': 'Induction Furnace', 'Power Rating': '1000', 'Grid Emission Factor': '0.5'},
                {'Category': 'Melting Equipment', 'Machine Name': 'Electric Arc Furnace', 'Power Rating': '5000', 'Grid Emission Factor': '0.5'},
                {'Category': 'Molding Equipment', 'Machine Name': 'Sand Mixer', 'Power Rating': '75', 'Grid Emission Factor': '0.5'},
                {'Category': 'Molding Equipment', 'Machine Name': 'Molding Machine', 'Power Rating': '150', 'Grid Emission Factor': '0.5'},
                {'Category': 'Core Making', 'Machine Name': 'Core Shooter', 'Power Rating': '50', 'Grid Emission Factor': '0.5'},
                {'Category': 'Finishing Equipment', 'Machine Name': 'Shot Blasting Machine', 'Power Rating': '120', 'Grid Emission Factor': '0.5'},
                {'Category': 'Finishing Equipment', 'Machine Name': 'Grinding Machine', 'Power Rating': '45', 'Grid Emission Factor': '0.5'},
                {'Category': 'Auxiliary Equipment', 'Machine Name': 'Air Compressor', 'Power Rating': '75', 'Grid Emission Factor': '0.5'},
                {'Category': 'Auxiliary Equipment', 'Machine Name': 'Water Pump', 'Power Rating': '30', 'Grid Emission Factor': '0.5'}
            ]
        except Exception as e:
            from PySide6.QtWidgets import QMessageBox
            QMessageBox.warning(self, "Error", f"Failed to load electrical machines library: {str(e)}")
            machines = [
                {'Category': 'Melting Equipment', 'Machine Name': 'Induction Furnace', 'Power Rating': '1000', 'Grid Emission Factor': '0.5'},
                {'Category': 'Molding Equipment', 'Machine Name': 'Sand Mixer', 'Power Rating': '75', 'Grid Emission Factor': '0.5'}
            ]
            
        return machines
    
    def update_machine_names(self):
        """Update the machine names dropdown based on the selected category"""
        current_category = self.machine_type.currentText()
        self.name_edit.clear()
        
        # Filter machines by the selected category
        filtered_machines = [
            machine['Machine Name'] for machine in self.machines_data 
            if machine['Category'] == current_category
        ]
        
        self.name_edit.addItems(sorted(filtered_machines))
        
        # Auto-select the first machine if available
        if self.name_edit.count() > 0:
            self.name_edit.setCurrentIndex(0)
            self.machine_selected()
        else:
            self.is_custom_machine = True
    
    def machine_selected(self):
        """Handle machine selection from the dropdown"""
        current_name = self.name_edit.currentText()
        
        # Find the selected machine in our data
        found_machine = None
        for machine in self.machines_data:
            if (machine['Category'] == self.machine_type.currentText() and 
                machine['Machine Name'] == current_name):
                found_machine = machine
                break
        
        self.original_machine_data = found_machine
        
        if found_machine:
            self.is_custom_machine = False
            
            # Set the Power Rating value
            power_value = 0.0
            if found_machine['Power Rating'] and found_machine['Power Rating'].lower() != 'n/a':
                try:
                    power_value = float(found_machine['Power Rating'])
                except ValueError:
                    pass
            
            self.power_edit.setValue(power_value)
            
            # Set the Grid Emission Factor value
            emission_value = 0.5  # Default value
            if 'Grid Emission Factor' in found_machine and found_machine['Grid Emission Factor'].lower() != 'n/a':
                try:
                    emission_value = float(found_machine['Grid Emission Factor'])
                except ValueError:
                    pass
            
            self.grid_emission_edit.setValue(emission_value)
        else:
            self.is_custom_machine = True
    
    def check_custom_machine(self, text):
        """Check if the user is entering a custom machine (not in the predefined list)"""
        current_text = self.name_edit.currentText()
        
        # Check if this is a known machine name
        self.is_custom_machine = not any(
            machine['Machine Name'] == current_text and 
            machine['Category'] == self.machine_type.currentText()
            for machine in self.machines_data
        )
        
        if not self.is_custom_machine:
            self.machine_selected()  # Refresh the selection
    
    def validate_and_accept(self):
        """Validate inputs before accepting"""
        errors = []
        
        if not self.name_edit.currentText().strip():
            errors.append("Machine name is required")
            
        if self.power_edit.value() <= 0:
            errors.append("Power rating must be positive")
            
        if self.runtime_edit.value() <= 0:
            errors.append("Runtime must be positive")
            
        if self.grid_emission_edit.value() <= 0:
            errors.append("Grid emission factor must be positive")
            
        if self.is_custom_machine:
            # Ask if the user wants to add this custom machine to the library
            if not errors:
                reply = QMessageBox.question(
                    self, 
                    "Custom Machine", 
                    f"Would you like to add '{self.name_edit.currentText()}' to the machines library?",
                    QMessageBox.Yes | QMessageBox.No,
                    QMessageBox.No
                )
                
                if reply == QMessageBox.Yes:
                    self.add_machine_to_library()
        
        if errors:
            # Show error message
            from PySide6.QtWidgets import QMessageBox
            QMessageBox.warning(self, "Validation Error", "\n".join(errors))
            return
            
        self.accept()
    
    def add_machine_to_library(self):
        """Add the current custom machine to the CSV library"""
        try:
            # Prepare the new row data
            new_row = [
                self.machine_type.currentText(),
                self.name_edit.currentText(),
                str(self.power_edit.value()),
                str(self.grid_emission_edit.value()),
                "Custom added machine"  # Notes
            ]
            
            # Try to append to the CSV file
            try:
                with open(self.csv_path, 'a', newline='', encoding='utf-8') as file:
                    writer = csv.writer(file, delimiter=';')
                    writer.writerow(new_row)
                
                # Update our internal data
                self.machines_data.append({
                    'Category': self.machine_type.currentText(),
                    'Machine Name': self.name_edit.currentText(),
                    'Power Rating': str(self.power_edit.value()),
                    'Grid Emission Factor': str(self.grid_emission_edit.value())
                })
                
                QMessageBox.information(self, "Success", "Machine added to library successfully!")
                
            except PermissionError:
                QMessageBox.warning(self, "Access Denied", 
                    f"Cannot write to file: {self.csv_path}\nMake sure the file is not open in another program.")
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to add machine to library: {str(e)}")
    
    def get_data(self):
        """Return the dialog data"""
        # Calculate total energy consumption
        power_kw = self.power_edit.value()
        runtime = self.runtime_edit.value()
        load_factor = self.load_factor_edit.value() / 100  # Convert from percentage
        
        # Convert runtime to hours if necessary
        if self.runtime_unit_edit.currentText() == "minutes":
            runtime = runtime / 60
            
        # Calculate energy consumption in kWh
        energy_consumption = power_kw * runtime * load_factor
        
        # Calculate CO2 emission
        emission = energy_consumption * self.grid_emission_edit.value()
        
        return {
            "machine_type": self.machine_type.currentText(),
            "name": self.name_edit.currentText(),
            "power": str(self.power_edit.value()),
            "runtime": str(self.runtime_edit.value()),
            "runtime_unit": self.runtime_unit_edit.currentText(),
            "load_factor": str(self.load_factor_edit.value()),
            "recovery": str(self.recovery_edit.value()),
            "grid_emission": str(self.grid_emission_edit.value()),
            "energy_consumption": str(round(energy_consumption, 6)),
            "emission": str(round(emission, 6)),
            "is_custom": self.is_custom_machine
        }
        
class CO2Calculator:
    def __init__(self, tree_widget):
        self.tree = tree_widget
        
    def calculate_item_emission(self, item):
        """Calculate CO2 emission for a specific item based on emission factor and value"""
        try:
            # Get values from item
            emission_factor_text = item.text(1)
            value_text = item.text(2)
            unit = item.text(3)
            recovery_text = item.text(4)
            
            # Extract numeric values from text (handle "kgCO2/kg" format in emission factor)
            emission_factor = float(emission_factor_text.split()[0]) if emission_factor_text else 0
            value = float(value_text) if value_text else 0
            recovery_percent = float(recovery_text) if recovery_text else 0
            
            
            # Convert value to kg based on unit for standardized calculation
            # Most emission factors are in kgCO2/kg, so we convert everything to kg
            if unit.lower() == "ton":
                value = value * 1000  # 1 ton = 1000 kg
            elif unit.lower() == "g":
                value = value / 1000  # 1000 g = 1 kg
            # Default is kg, no conversion needed
            
            
            # Calculate emission with recovery factor
            emission = emission_factor * value * (1 - recovery_percent/100)
            return emission
            
        except (ValueError, IndexError):
            # Return 0 if calculation fails due to invalid values
            return 0
            
    def update_parent_emissions(self, item):
        """Update parent emissions by summing all child emissions"""
        parent = item.parent()
        if not parent:
            return
           
        # Calculate sum of all child emissions
        total_emission = 0
        for i in range(parent.childCount()):
            child = parent.child(i)
            # If child is a leaf node with values
            if child.childCount() == 0 and child.text(2):  
                # Calculate emission for leaf nodes
                total_emission += self.calculate_item_emission(child)
            # If child is a branch node with a value (already calculated)
            elif child.childCount() > 0 and child.text(2):
                # Use the already calculated value
                try:
                    child_emission = float(child.text(2))
                    total_emission += child_emission
                except ValueError:
                    pass
       
        # Update parent's emission value (in column 2)
        parent.setText(2, str(round(total_emission, 6)))
       
        # Recursively update higher-level parents
        self.update_parent_emissions(parent)
        
        
        
        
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

        


        
    


import os
import io
import math
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.figure import Figure

class CO2Visualization(QWidget):
    """
    A PySide6 widget that displays multiple polar charts in a grid layout.
    """
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.datasets = {}  # Store multiple datasets {name: hierarchy}
        self.chart_widgets = {}  # Store chart widgets for selection {name: widget}
        self.selected_chart = None  # Currently selected chart name
        self.chart_size = 400  # pixels
        self.figure_size = (6, 6)  # inches
        self.figure_dpi = 150
        self.parent = parent
        self.setup_ui()
    
    def setup_ui(self):
        """Set up the user interface."""
        # Check if parent has frame_36, otherwise use self
        target_widget = self.parent.frame_36 if hasattr(self.parent, 'frame_36') else self
        
        self.layout = QVBoxLayout(target_widget)
        
        # Control buttons
        button_layout = QHBoxLayout()

        

        
        button_layout.addStretch()
        self.layout.addLayout(button_layout)
        
        # Grid display area
        self.grid_widget = QWidget()
        self.grid_layout = QGridLayout(self.grid_widget)
        
        grid_scroll = QScrollArea()
        grid_scroll.setWidget(self.grid_widget)
        grid_scroll.setWidgetResizable(True)
        self.layout.addWidget(grid_scroll)
        
        # Status label
        self.status_label = QLabel("No datasets loaded")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.layout.addWidget(self.status_label)
        
        # Set default grid columns
        self.grid_cols = 2
        
        # Initialize with empty state
        self.show_empty_state()

    def show_empty_state(self):
        """Show empty state message."""
        self.clear_grid()
        empty_label = QLabel("Load CSV files to start")
        empty_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        empty_label.setStyleSheet("color: gray; font-size: 16px; padding: 50px;")
        self.grid_layout.addWidget(empty_label, 0, 0)
    
    def load_csv_file(self):
        """Load the CSV file selected in the tree view and add it as a dataset."""
        # Get selected item from the tree
        if hasattr(self.parent, 'castingProcessTreeLibrary'):
            selected_items = self.parent.castingProcessTreeLibrary.selectedItems()
            
            if not selected_items:
                QMessageBox.warning(self, "No Selection", "Please select a CSV file from the library.")
                return
            
            # Get file name from selected item (assume column 0)
            selected_item = selected_items[0]
            selected_name = selected_item.text(0)
            
            # Reconstruct full file path assuming a known directory
            file_path = os.path.join(temp_dir, selected_name)
        else:
            # Fallback: open file dialog
            file_path, _ = QFileDialog.getOpenFileName(
                self, "Load CSV File", "", "CSV Files (*.csv);;All Files (*)"
            )
            
        if not file_path or not os.path.isfile(file_path):
            QMessageBox.critical(self, "File Error", f"The file does not exist:\n{file_path}")
            return
        
        try:
            dataset_name = os.path.basename(file_path).replace('.csv', '')
            
            # Avoid name collisions
            counter = 1
            original_name = dataset_name
            while dataset_name in self.datasets:
                dataset_name = f"{original_name}_{counter}"
                counter += 1
            
            hierarchy = self.process_csv_file(file_path)
            self.datasets[dataset_name] = hierarchy
            
            # Update UI components
            self.update_status()
            self.update_grid_layout()
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load CSV file:\n{str(e)}")
    
    def process_csv_file(self, file_path):
        """Process a CSV file and return the hierarchy."""
        # Read the CSV (semicolon-delimited)
        df = pd.read_csv(file_path, delimiter=';')
        
        # Filter only rows where HeadCategory == True
        df = df[df['HeadCategory'] == True]
        
        # Split 'Path' into Category / Subcategory / Subsubcategory
        split_cols = df['Path'].apply(self.split_path).apply(pd.Series)
        df = pd.concat([df, split_cols], axis=1)
        
        # Select only the 4 columns we need
        result = df[['Category', 'Subcategory', 'Subsubcategory', 'Value']].copy()
        
        # Convert Value → float
        result['Value'] = result['Value'].apply(self.parse_value)
        
        # Drop any rows whose Value is NaN
        result = result.dropna(subset=['Value'])
        
        # Build the nested dictionary
        return self.build_hierarchy(result)
    
    def split_path(self, path):
        """Split a Path string into components."""
        parts = path.split('/') if isinstance(path, str) else []
        return {
            "Category": parts[0] if len(parts) > 0 else None,
            "Subcategory": parts[1] if len(parts) > 1 else None,
            "Subsubcategory": parts[2] if len(parts) > 2 else None
        }
    
    def parse_value(self, val):
        """Convert value string to float."""
        if isinstance(val, float):
            return val
        s = str(val)
        if s.count('.') > 1:
            s = s.replace('.', '')
        try:
            return float(s)
        except ValueError:
            return float('nan')
    
    def build_hierarchy(self, df):
        """Build nested dictionary from DataFrame."""
        hierarchy = {}
        for _, row in df.iterrows():
            cat, sub, sub2, val = row['Category'], row['Subcategory'], row['Subsubcategory'], row['Value']
            
            if cat not in hierarchy:
                hierarchy[cat] = {"_value": 0.0, "subcats": {}}
            if sub is None:
                hierarchy[cat]["_value"] = val
                continue
            
            if sub not in hierarchy[cat]["subcats"]:
                hierarchy[cat]["subcats"][sub] = {"_value": 0.0, "subsubs": {}}
            if sub2 is None:
                hierarchy[cat]["subcats"][sub]["_value"] = val
                continue
            
            hierarchy[cat]["subcats"][sub]["subsubs"][sub2] = val
        
        return hierarchy
    
    def create_chart_figure(self, hierarchy, title="", figure_size=(8, 8)):
        """Create a polar chart figure from hierarchy data."""
        if not hierarchy:
            return None
        
        total = sum(cat_info["_value"] for cat_info in hierarchy.values())
        if total <= 0:
            return None
        
        fig = Figure(figsize=figure_size, dpi=150)
        ax = fig.add_subplot(111, polar=True)
        ax.set_axis_off()
        
        if title:
            fig.suptitle(title, fontsize=14, fontweight='bold')
        
        # Chart drawing logic
        r_outer, width_outer = 1.0, 0.3
        r_mid, width_mid = r_outer - width_outer, 0.3
        r_inner, width_inner = r_mid - width_mid, 0.3
        narrow_threshold = 30 * math.pi / 180
        
        cum_angle = 0.0
        for cat_name, cat_info in hierarchy.items():
            cat_val = cat_info["_value"]
            if cat_val <= 0 or math.isnan(cat_val):
                continue
            
            theta_cat_width = (cat_val / total) * 2 * math.pi
            theta_cat_start = cum_angle
            theta_cat_mid = theta_cat_start + (theta_cat_width / 2)
            
            # Draw outer wedge
            ax.bar(x=theta_cat_start, height=width_outer, width=theta_cat_width,
                  bottom=r_outer - width_outer, align='edge', edgecolor='white', linewidth=1.0)
            
            # Category label
            rot_deg = (theta_cat_mid * 180 / math.pi)
            if theta_cat_width >= narrow_threshold:
                rot_deg -= 90
            elif rot_deg > 90 and rot_deg < 270:
                rot_deg += 180
            
            ax.text(x=theta_cat_mid, y=r_outer - (width_outer / 2), s=cat_name,
                   rotation=rot_deg, rotation_mode='anchor', ha='center', va='center', fontsize=11)
            
            # Subcategories
            cum_sub_angle = theta_cat_start
            for sub_name, sub_info in cat_info["subcats"].items():
                sub_val = sub_info["_value"]
                if sub_val <= 0 or math.isnan(sub_val):
                    cum_sub_angle += (sub_val / total) * 2 * math.pi
                    continue
                
                theta_sub_width = (sub_val / total) * 2 * math.pi
                theta_sub_start = cum_sub_angle
                theta_sub_mid = theta_sub_start + (theta_sub_width / 2)
                
                ax.bar(x=theta_sub_start, height=width_mid, width=theta_sub_width,
                      bottom=r_mid - width_mid, align='edge', edgecolor='white', linewidth=1.0)
                
                rot_deg = (theta_sub_mid * 180 / math.pi)
                if theta_sub_width >= narrow_threshold:
                    rot_deg -= 90
                elif rot_deg > 90 and rot_deg < 270:
                    rot_deg += 180
                
                ax.text(x=theta_sub_mid, y=r_mid - (width_mid / 2), s=sub_name,
                       rotation=rot_deg, rotation_mode='anchor', ha='center', va='center', fontsize=9)
                
                # Subsubcategories
                cum_subsub_angle = theta_sub_start
                for sub2_name, sub2_val in sub_info["subsubs"].items():
                    if sub2_val <= 0 or math.isnan(sub2_val):
                        cum_subsub_angle += (sub2_val / total) * 2 * math.pi
                        continue
                    
                    theta_sub2_width = (sub2_val / total) * 2 * math.pi
                    theta_sub2_start = cum_subsub_angle
                    theta_sub2_mid = theta_sub2_start + (theta_sub2_width / 2)
                    
                    ax.bar(x=theta_sub2_start, height=width_inner, width=theta_sub2_width,
                          bottom=r_inner - width_inner, align='edge', edgecolor='white', linewidth=1.0)
                    
                    rot_deg = (theta_sub2_mid * 180 / math.pi)
                    if theta_sub2_width >= narrow_threshold:
                        rot_deg -= 90
                    elif rot_deg > 90 and rot_deg < 270:
                        rot_deg += 180
                    
                    ax.text(x=theta_sub2_mid, y=r_inner - (width_inner / 2), s=sub2_name,
                           rotation=rot_deg, rotation_mode='anchor', ha='center', va='center', fontsize=8)
                    
                    cum_subsub_angle += theta_sub2_width
                
                cum_sub_angle += theta_sub_width
            
            cum_angle += theta_cat_width
        
        fig.tight_layout()
        return fig
    
    def figure_to_pixmap(self, fig, width=600, height=600):
        """Convert matplotlib figure to QPixmap."""
        buf = io.BytesIO()
        fig.savefig(buf, format='png', dpi=300, bbox_inches='tight')
        buf.seek(0)
        
        pixmap = QPixmap()
        pixmap.loadFromData(buf.getvalue())
        
        scaled_pixmap = pixmap.scaled(
            width, height,
            Qt.AspectRatioMode.KeepAspectRatio,
            Qt.TransformationMode.SmoothTransformation
        )
        
        plt.close(fig)
        buf.close()
        return scaled_pixmap
    
    def clear_grid(self):
        """Clear all widgets from the grid layout."""
        for i in reversed(range(self.grid_layout.count())):
            child = self.grid_layout.itemAt(i).widget()
            if child:
                child.setParent(None)
        self.chart_widgets.clear()
        self.selected_chart = None

    def create_clickable_chart_widget(self, dataset_name, hierarchy, chart_size, fig_size):
        """Create a clickable chart widget."""
        # Create container widget
        container = QWidget()
        container.setFixedSize(chart_size + 20, chart_size + 60)  # Extra space for title and selection
        container_layout = QVBoxLayout(container)
        container_layout.setContentsMargins(5, 5, 5, 5)
        
        # Title label
        title_label = QLabel(dataset_name)
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_label.setStyleSheet("font-weight: bold; font-size: 12px;")
        container_layout.addWidget(title_label)
        
        # Chart label
        chart_label = QLabel()
        chart_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        chart_label.setFixedSize(chart_size, chart_size)
        chart_label.setStyleSheet("border: 2px solid gray; margin: 2px;")
        
        # Make it clickable
        def mouse_press_event(event):
            self.select_chart(dataset_name)
        
        chart_label.mousePressEvent = mouse_press_event
        
        # Generate chart
        fig = self.create_chart_figure(hierarchy, title="", figure_size=fig_size)
        if fig:
            pixmap = self.figure_to_pixmap(fig, chart_size, chart_size)
            chart_label.setPixmap(pixmap)
        else:
            chart_label.setText(f"No data for {dataset_name}")
        
        container_layout.addWidget(chart_label)
        
        # Store references
        container.chart_label = chart_label
        container.title_label = title_label
        container.dataset_name = dataset_name
        
        return container

    def select_chart(self, dataset_name):
        """Select a chart and update visual feedback."""
        # Deselect previous chart
        if self.selected_chart and self.selected_chart in self.chart_widgets:
            prev_widget = self.chart_widgets[self.selected_chart]
            prev_widget.chart_label.setStyleSheet("border: 2px solid gray; margin: 2px;")
            prev_widget.title_label.setStyleSheet("font-weight: bold; font-size: 12px;")
        
        # Select new chart
        self.selected_chart = dataset_name
        if dataset_name in self.chart_widgets:
            widget = self.chart_widgets[dataset_name]
            widget.chart_label.setStyleSheet("border: 3px solid blue; margin: 2px; background-color: #e6f3ff;")
            widget.title_label.setStyleSheet("font-weight: bold; font-size: 12px; color: blue;")
        

    def update_grid_layout(self):
        """Update the grid layout with all charts with dynamic sizing."""
        self.clear_grid()
        
        if not self.datasets:
            self.show_empty_state()
            return
        
        # Calculate available space and determine grid columns
        available_width = self.grid_widget.width()
        self.grid_cols = max(1, available_width // 450)
        
        # Determine chart size based on number of charts
        num_charts = len(self.datasets)
        if num_charts == 1:
            chart_size = 600
            fig_size = (8, 8)
        elif num_charts <= 4:
            chart_size = 450
            fig_size = (6, 6)
        else:
            chart_size = 400
            fig_size = (5, 5)
        
        # Apply the sizing
        cols = self.grid_cols
        row, col = 0, 0
        
        for dataset_name, hierarchy in self.datasets.items():
            chart_widget = self.create_clickable_chart_widget(dataset_name, hierarchy, chart_size, fig_size)
            self.chart_widgets[dataset_name] = chart_widget
            
            self.grid_layout.addWidget(chart_widget, row, col)
            
            col += 1
            if col >= cols:
                col = 0
                row += 1
        



    def delete_selected_item(self):
        """Delete the currently selected chart."""
        if not self.selected_chart:
            QMessageBox.warning(self, "No Selection", "Please select a chart to delete.")
            return
        
        reply = QMessageBox.question(
            self, "Confirm Deletion", 
            f"Are you sure you want to delete the chart '{self.selected_chart}'?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            # Remove from datasets
            if self.selected_chart in self.datasets:
                del self.datasets[self.selected_chart]
            
            # Clear selection
            self.selected_chart = None
            
            # Update UI
            self.update_status()
            self.update_grid_layout()
            
            QMessageBox.information(self, "Success", "Chart deleted successfully.")


    
    def refresh_charts(self):
        """Refresh all charts."""
        self.update_grid_layout()
    
    def clear_all_datasets(self):
        """Clear all loaded datasets."""
        reply = QMessageBox.question(
            self, "Confirm Clear All", 
            "Are you sure you want to delete all charts?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.datasets.clear()
            self.selected_chart = None
            self.update_status()
            self.show_empty_state()
    
    def save_all_charts(self):
        """Save all charts to files."""
        if not self.datasets:
            QMessageBox.warning(self, "Warning", "No charts to save.")
            return
        
        folder_path = QFileDialog.getExistingDirectory(self, "Select Folder to Save Charts")
        if not folder_path:
            return
        
        try:
            for dataset_name, hierarchy in self.datasets.items():
                fig = self.create_chart_figure(hierarchy, title=dataset_name, figure_size=(10, 10))
                if fig:
                    file_path = os.path.join(folder_path, f"{dataset_name}_chart.png")
                    fig.savefig(file_path, dpi=150, bbox_inches='tight')
                    plt.close(fig)
            
            QMessageBox.information(self, "Success", f"All charts saved to:\n{folder_path}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to save charts:\n{str(e)}")
    
    def update_status(self):
        """Update status label."""
        count = len(self.datasets)
        if count == 0:
            self.status_label.setText("No datasets loaded")
        elif count == 1:
            self.status_label.setText("1 dataset loaded")
        else:
            self.status_label.setText(f"{count} datasets loaded")