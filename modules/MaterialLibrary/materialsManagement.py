from PySide6.QtWidgets import (
    QTreeWidget, QTreeWidgetItem, QMenu, QInputDialog, QMessageBox,
    QApplication, QTabWidget, QTableWidget, QTableWidgetItem,
    QHeaderView, QPushButton, QFileDialog
)
from PySide6.QtCore import QObject, Qt, Signal, QPoint
from PySide6.QtGui import QKeySequence, QShortcut
import pandas as pd
import os
import copy

class TableUndoRedoManager:
    """Manages undo/redo operations for a table"""
    def __init__(self, table):
        self.table = table
        self.undo_stack = []
        self.redo_stack = []
        self.max_history = 50
        
    def save_state(self, description=""):
        """Save current table state"""
        state = {
            'description': description,
            'row_count': self.table.rowCount(),
            'col_count': self.table.columnCount(),
            'headers': [self.table.horizontalHeaderItem(i).text() if self.table.horizontalHeaderItem(i) else f"Column {i+1}" 
                       for i in range(self.table.columnCount())],
            'data': []
        }
        
        # Save all cell data
        for row in range(self.table.rowCount()):
            row_data = []
            for col in range(self.table.columnCount()):
                item = self.table.item(row, col)
                row_data.append(item.text() if item else "")
            state['data'].append(row_data)
        
        self.undo_stack.append(state)
        
        # Limit history size
        if len(self.undo_stack) > self.max_history:
            self.undo_stack.pop(0)
        
        # Clear redo stack when new action is performed
        self.redo_stack.clear()
    
    def undo(self):
        """Undo last action"""
        if len(self.undo_stack) < 2:  # Need at least current state + previous state
            return
        
        # Move current state to redo stack
        current_state = self.undo_stack.pop()
        self.redo_stack.append(current_state)
        
        # Restore previous state
        previous_state = self.undo_stack[-1]
        self._restore_state(previous_state)
    
    def redo(self):
        """Redo last undone action"""
        if not self.redo_stack:
            return
        
        # Get state from redo stack
        state = self.redo_stack.pop()
        self.undo_stack.append(state)
        self._restore_state(state)
    
    def _restore_state(self, state):
        """Restore table to given state"""
        # Block signals to prevent triggering save_state during restoration
        self.table.blockSignals(True)
        
        # Set table size
        self.table.setRowCount(state['row_count'])
        self.table.setColumnCount(state['col_count'])
        
        # Restore headers
        for i, header in enumerate(state['headers']):
            self.table.setHorizontalHeaderItem(i, QTableWidgetItem(header))
        
        # Restore data
        for row, row_data in enumerate(state['data']):
            for col, cell_data in enumerate(row_data):
                self.table.setItem(row, col, QTableWidgetItem(cell_data))
        
        self.table.blockSignals(False)
    
    def can_undo(self):
        return len(self.undo_stack) > 1
    
    def can_redo(self):
        return len(self.redo_stack) > 0

class MaterialsManagement(QObject):
    """
    Manages material libraries with dynamic tree items and property tables.
    Mold, Batch, Static, and Dynamic items load from CSV and
    display each property's value and unit in one cell per property.
    Batch and Dynamic items are prefixed in the tree for disambiguation.
    """
    materialAdded = Signal(str, str)
    materialDeleted = Signal(str, str)
    materialRenamed = Signal(str, str, str)

    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent = parent
        self.base_dir = os.path.abspath(os.path.dirname(__file__))
        # CSV file paths
        self.csv_paths = {
            'mold_properties': 'data/mold_properties.csv',
            'batch_properties': 'data/batch_properties.csv',
            'static_properties': 'data/static_material_properties.csv',
            'dynamic_properties': 'data/dynamic_material_properties.csv',
            'co2_emission': 'data/material_emission_properties.csv',
            'energy_emission': 'data/energy_emission_properties.csv',
            'process_emission': 'data/process_emission_properties.csv'
        }
        # Name column per CSV
        self.name_cols = {
            'mold_properties': 'Material Type',
            'batch_properties': 'Material Grade',
            'static_properties': 'Material Grade',
            'dynamic_properties': 'Material Grade'
        }

        # Setup UI
        self.setup_tree_widget()
        self.populate_initial_structure()
        self.setup_tab_widget()
        self.setup_add_property_button()
        self.setup_delete_property_button()
        self.setup_new_property_button()
        self.setup_save_property_button()
        self.setup_export_property_button()
        self.setup_import_property_button()
        self.setup_info_property_button()

    def setup_tree_widget(self):
        tw = self.parent.materialManagementTreeWidget
        tw.setHeaderLabel("Material Library")
        tw.setContextMenuPolicy(Qt.CustomContextMenu)
        tw.customContextMenuRequested.connect(self.show_context_menu)
        tw.itemDoubleClicked.connect(self.on_item_double_clicked)
        tw.setAlternatingRowColors(True)
        tw.setRootIsDecorated(True)
        tw.setIndentation(16)

    def setup_tab_widget(self):
        tw = getattr(self.parent, 'materialPropertiesTableWidget', None)
        if tw:
            tw.setTabsClosable(True)
            tw.tabCloseRequested.connect(lambda idx: tw.removeTab(idx))

    def setup_add_property_button(self):
        """Setup the addPropertyItemBtn to show menu with Add Row/Add Column options"""
        add_btn = getattr(self.parent, 'addPropertyItemBtn', None)
        if add_btn:
            add_btn.clicked.connect(self.show_add_property_menu)

    def show_add_property_menu(self):
        """Show menu with Add Row and Add Column options"""
        # Get the current active table
        tab_widget = getattr(self.parent, 'materialPropertiesTableWidget', None)
        if not tab_widget or tab_widget.count() == 0:
            QMessageBox.information(
                self.parent, 
                'No Table Open', 
                'Please open a material table first by double-clicking on an item in the Material Library.'
            )
            return
        
        current_table = tab_widget.currentWidget()
        if not isinstance(current_table, QTableWidget):
            return
        
        # Create menu
        menu = QMenu(self.parent)
        
        # Add Row action
        add_row_action = menu.addAction("Add Row")
        add_row_action.triggered.connect(lambda checked=False: self.add_table_row(current_table))
        
        # Add Column action
        add_column_action = menu.addAction("Add Column")
        add_column_action.triggered.connect(lambda checked=False: self.add_table_column(current_table))
        
        # Show menu at button position
        add_btn = getattr(self.parent, 'addPropertyItemBtn', None)
        if add_btn:
            # Position menu below the button
            button_pos = add_btn.mapToGlobal(QPoint(0, add_btn.height()))
            menu.exec(button_pos)

    def setup_delete_property_button(self):
        """Setup the deletePropertyItemBtn to show menu with Delete Row/Delete Column options"""
        delete_btn = getattr(self.parent, 'deletePropertyItemBtn', None)
        if delete_btn:
            delete_btn.clicked.connect(self.show_delete_property_menu)

    def show_delete_property_menu(self):
        """Show menu with Delete Row/Delete Column options based on selected cell"""
        # Get the current active table
        tab_widget = getattr(self.parent, 'materialPropertiesTableWidget', None)
        if not tab_widget or tab_widget.count() == 0:
            QMessageBox.information(
                self.parent,
                'No Table Open',
                'Please open a material table first by double-clicking on an item in the Material Library.'
            )
            return

        current_table = tab_widget.currentWidget()
        if not isinstance(current_table, QTableWidget):
            return

        # Get current selection
        current_row = current_table.currentRow()
        current_col = current_table.currentColumn()

        if current_row < 0 and current_col < 0:
            QMessageBox.information(
                self.parent,
                'No Selection',
                'Please select a cell in the table first to determine which row or column to delete.'
            )
            return

        # Create menu
        menu = QMenu(self.parent)

        # Delete Row action (only if a row is selected)
        if current_row >= 0:
            delete_row_action = menu.addAction("Delete Row")
            delete_row_action.triggered.connect(
                lambda checked=False, r=current_row: self.delete_table_row(current_table, r)
            )

        # Delete Column action (only if a column is selected)
        if current_col >= 0:
            delete_column_action = menu.addAction("Delete Column")
            delete_column_action.triggered.connect(
                lambda checked=False, c=current_col: self.delete_table_column(current_table, c)
            )

        # Show menu at button position
        delete_btn = getattr(self.parent, 'deletePropertyItemBtn', None)
        if delete_btn:
            button_pos = delete_btn.mapToGlobal(QPoint(0, delete_btn.height()))
            menu.exec(button_pos)

    def setup_save_property_button(self):
        """Setup the savePropertyBtn to save only the current visible tab"""
        save_btn = getattr(self.parent, 'savePropertyBtn', None)
        if save_btn:
            save_btn.clicked.connect(self.save_current_property)

    def save_current_property(self):
        """Save only the currently visible table back to its CSV file"""
        tab_widget = getattr(self.parent, 'materialPropertiesTableWidget', None)
        if not tab_widget or tab_widget.count() == 0:
            QMessageBox.information(
                self.parent,
                'No Table Open',
                'No table is currently open to save.'
            )
            return

        # Get current tab
        current_table = tab_widget.currentWidget()
        current_tab_name = tab_widget.tabText(tab_widget.currentIndex())
        
        try:
            # Determine the item type and raw name from the tab
            item_info = self.get_item_info_from_tab_name(current_tab_name)
            if item_info:
                item_type, raw_name = item_info
                self.save_table_to_csv(current_table, item_type, raw_name, current_tab_name)
                QMessageBox.information(
                    self.parent,
                    'Save Successful',
                    f'Successfully saved "{current_tab_name}" to CSV file.'
                )
            else:
                QMessageBox.warning(
                    self.parent,
                    'Save Failed',
                    f'Could not determine type for tab: {current_tab_name}'
                )
        except Exception as e:
            QMessageBox.critical(
                self.parent,
                'Save Failed',
                f'Error saving {current_tab_name}: {str(e)}'
            )

    def setup_export_property_button(self):
        """Setup the exportPropertyBtn to show menu with Export options"""
        export_btn = getattr(self.parent, 'exportPropertyBtn', None)
        if export_btn:
            export_btn.clicked.connect(self.show_export_property_menu)

    def show_export_property_menu(self):
        """Show a menu letting the user pick CSV / Excel / DAT"""
        tab_widget = getattr(self.parent, 'materialPropertiesTableWidget', None)
        if not tab_widget or tab_widget.count() == 0:
            QMessageBox.information(
                self.parent,
                'No Table Open',
                'No table is currently open to export.'
            )
            return

        menu = QMenu(self.parent)
        actions = [
            ('Export as CSV', 'CSV'),
            ('Export as Excel (.xlsx)', 'Excel'),
            ('Export as DAT File', 'DAT')
        ]
        for text, fmt in actions:
            act = menu.addAction(text)
            act.triggered.connect(lambda _, f=fmt: self._export_format(f))
        btn = self.parent.exportPropertyBtn
        pos = btn.mapToGlobal(QPoint(0, btn.height()))
        menu.exec(pos)
    
    def _export_format(self, format_choice):
        """Called by the menu to do the actual export in the chosen format."""
        tab_widget = getattr(self.parent, 'materialPropertiesTableWidget', None)
        current_table = tab_widget.currentWidget()
        current_tab_name = tab_widget.tabText(tab_widget.currentIndex())

        # determine file dialog filters
        if format_choice == 'CSV':
            filter_, default_ext = 'CSV files (*.csv)', '.csv'
        elif format_choice == 'Excel':
            filter_, default_ext = 'Excel files (*.xlsx)', '.xlsx'
        else:  # DAT
            filter_, default_ext = 'DAT files (*.dat)', '.dat'

        file_path, _ = QFileDialog.getSaveFileName(
            self.parent,
            f'Export {current_tab_name} as {format_choice}',
            f'{current_tab_name}{default_ext}',
            filter_
        )
        if not file_path:
            return

        if format_choice == 'CSV':
            self.export_to_csv(current_table, file_path)
        elif format_choice == 'Excel':
            self.export_to_excel(current_table, file_path)
        else:
            self.export_to_dat(current_table, current_tab_name, file_path)

    def export_current_property(self):
        """Export the currently visible table to various formats"""
        tab_widget = getattr(self.parent, 'materialPropertiesTableWidget', None)
        if not tab_widget or tab_widget.count() == 0:
            QMessageBox.information(
                self.parent,
                'No Table Open',
                'No table is currently open to export.'
            )
            return

        # Get current tab
        current_table = tab_widget.currentWidget()
        current_tab_name = tab_widget.tabText(tab_widget.currentIndex())
        
        # Ask for export format
        format_choice, ok = QInputDialog.getItem(
            self.parent,
            'Export Format',
            'Choose export format:',
            ['CSV', 'Excel (.xlsx)', 'DAT File'],
            0,
            False
        )
        
        if not ok:
            return
            
        # Get file path based on format
        if format_choice == 'CSV':
            file_path, _ = QFileDialog.getSaveFileName(
                self.parent,
                f'Export {current_tab_name} as CSV',
                f'{current_tab_name}.csv',
                'CSV files (*.csv)'
            )
            if file_path:
                self.export_to_csv(current_table, file_path)
                
        elif format_choice == 'Excel (.xlsx)':
            file_path, _ = QFileDialog.getSaveFileName(
                self.parent,
                f'Export {current_tab_name} as Excel',
                f'{current_tab_name}.xlsx',
                'Excel files (*.xlsx)'
            )
            if file_path:
                self.export_to_excel(current_table, file_path)
                
        elif format_choice == 'DAT File':
            file_path, _ = QFileDialog.getSaveFileName(
                self.parent,
                f'Export {current_tab_name} as DAT',
                f'{current_tab_name}.dat',
                'DAT files (*.dat)'
            )
            if file_path:
                self.export_to_dat(current_table, current_tab_name, file_path)

    def export_to_csv(self, table, file_path):
        """Export table to CSV format"""
        try:
            # Get table data
            data = []
            headers = [table.horizontalHeaderItem(i).text() if table.horizontalHeaderItem(i) else f"Column {i+1}" 
                      for i in range(table.columnCount())]
            data.append(headers)
            
            for row in range(table.rowCount()):
                row_data = []
                for col in range(table.columnCount()):
                    item = table.item(row, col)
                    row_data.append(item.text() if item else "")
                data.append(row_data)
            
            # Save to CSV
            df = pd.DataFrame(data[1:], columns=data[0])
            df.to_csv(file_path, index=False)
            
            QMessageBox.information(
                self.parent,
                'Export Successful',
                f'Table exported successfully to {file_path}'
            )
        except Exception as e:
            QMessageBox.critical(
                self.parent,
                'Export Failed',
                f'Failed to export to CSV: {str(e)}'
            )

    def export_to_excel(self, table, file_path):
        """Export table to Excel format"""
        try:
            # Get table data
            data = []
            headers = [table.horizontalHeaderItem(i).text() if table.horizontalHeaderItem(i) else f"Column {i+1}" 
                      for i in range(table.columnCount())]
            data.append(headers)
            
            for row in range(table.rowCount()):
                row_data = []
                for col in range(table.columnCount()):
                    item = table.item(row, col)
                    row_data.append(item.text() if item else "")
                data.append(row_data)
            
            # Save to Excel
            df = pd.DataFrame(data[1:], columns=data[0])
            df.to_excel(file_path, index=False)
            
            QMessageBox.information(
                self.parent,
                'Export Successful',
                f'Table exported successfully to {file_path}'
            )
        except Exception as e:
            QMessageBox.critical(
                self.parent,
                'Export Failed',
                f'Failed to export to Excel: {str(e)}'
            )

    def export_to_dat(self, table, material_name, file_path):
        """Export table to DAT format following the specified template"""
        try:
            # Create the DAT content
            dat_content = []
            dat_content.append("$ENTER MATERIAL")
            dat_content.append("!—————————————————————————")
            dat_content.append(f"$MATERIAL NAME = {material_name}")
            dat_content.append("TYPE = ISO")  # Default type, can be modified
            dat_content.append("!")
            
            # Process table data to create appropriate DAT entries
            for row in range(table.rowCount()):
                for col in range(table.columnCount()):
                    header_item = table.horizontalHeaderItem(col)
                    header = header_item.text() if header_item else f"Column {col+1}"
                    
                    item = table.item(row, col)
                    value = item.text() if item else ""
                    
                    if value.strip():  # Only add non-empty values
                        # Map common property names to DAT format
                        dat_entry = self.map_property_to_dat_format(header, value)
                        if dat_entry:
                            dat_content.extend(dat_entry)
            
            dat_content.append("!")
            dat_content.append("$END MATERIAL")
            dat_content.append("!—————————————————————————")
            dat_content.append("$EXIT MATERIAL")
            
            # Write to file
            with open(file_path, 'w', encoding='utf-8') as f:
                f.write('\n'.join(dat_content))
            
            QMessageBox.information(
                self.parent,
                'Export Successful',
                f'Table exported successfully to DAT format: {file_path}'
            )
        except Exception as e:
            QMessageBox.critical(
                self.parent,
                'Export Failed',
                f'Failed to export to DAT: {str(e)}'
            )

    def map_property_to_dat_format(self, property_name, value):
        """Map property names to DAT format entries"""
        # Clean the property name and value
        prop_lower = property_name.lower().strip()
        val_clean = value.strip()
        
        # Property mapping dictionary
        property_mappings = {
            'density': ['$DENSITY GENERAL INPUT = DATA', f'{val_clean} ! material density'],
            'conductivity': ['$CONDUCTIVITY GENERAL INPUT = DATA', f'{val_clean} ! thermal conductivity'],
            'thermal conductivity': ['$CONDUCTIVITY GENERAL INPUT = DATA', f'{val_clean} ! thermal conductivity'],
            'young modulus': ['$ELASTIC GENERAL INPUT = DATA', f'{val_clean} 0.3 ! Young\'s modulus and Poisson\'s ratio'],
            'youngs modulus': ['$ELASTIC GENERAL INPUT = DATA', f'{val_clean} 0.3 ! Young\'s modulus and Poisson\'s ratio'],
            'elastic modulus': ['$ELASTIC GENERAL INPUT = DATA', f'{val_clean} 0.3 ! Young\'s modulus and Poisson\'s ratio'],
            'poisson ratio': ['$ELASTIC GENERAL INPUT = DATA', f'200000 {val_clean} ! Young\'s modulus and Poisson\'s ratio'],
            'poissons ratio': ['$ELASTIC GENERAL INPUT = DATA', f'200000 {val_clean} ! Young\'s modulus and Poisson\'s ratio'],
            'heat capacity': ['$HEATCAP GENERAL INPUT = DATA', f'{val_clean} ! specific heat'],
            'specific heat': ['$HEATCAP GENERAL INPUT = DATA', f'{val_clean} ! specific heat'],
            'thermal expansion': ['$THERMEXP GENERAL INPUT = DATA', f'{val_clean} ! thermal expansion coefficient'],
            'expansion coefficient': ['$THERMEXP GENERAL INPUT = DATA', f'{val_clean} ! thermal expansion coefficient'],
            'damping': ['$DAMPING GENERAL INPUT = DATA', f'{val_clean} ! structural damping factor'],
            'viscosity': ['$VISCOSITY GENERAL INPUT = DATA', f'{val_clean} ! viscoplastic parameters'],
        }
        
        # Try to find a matching property
        for key, dat_format in property_mappings.items():
            if key in prop_lower:
                return dat_format
        
        # If no specific mapping found, create a generic comment
        return [f'! {property_name} = {val_clean}']

    def save_all_properties(self):
        """Save all open tables back to their respective CSV files"""
        tab_widget = getattr(self.parent, 'materialPropertiesTableWidget', None)
        if not tab_widget or tab_widget.count() == 0:
            QMessageBox.information(
                self.parent,
                'No Tables Open',
                'No tables are currently open to save.'
            )
            return

        success_count = 0
        error_count = 0
        errors = []

        # Iterate through all open tabs
        for i in range(tab_widget.count()):
            table = tab_widget.widget(i)
            tab_name = tab_widget.tabText(i)
            
            try:
                # Determine the item type and raw name from the tab
                item_info = self.get_item_info_from_tab_name(tab_name)
                if item_info:
                    item_type, raw_name = item_info
                    self.save_table_to_csv(table, item_type, raw_name, tab_name)
                    success_count += 1
                else:
                    errors.append(f"Could not determine type for tab: {tab_name}")
                    error_count += 1
            except Exception as e:
                errors.append(f"Error saving {tab_name}: {str(e)}")
                error_count += 1

        # Show results
        if success_count > 0 and error_count == 0:
            QMessageBox.information(
                self.parent,
                'Save Successful',
                f'Successfully saved {success_count} table(s) to CSV files.'
            )
        elif success_count > 0 and error_count > 0:
            QMessageBox.warning(
                self.parent,
                'Partial Save',
                f'Saved {success_count} table(s) successfully.\n'
                f'{error_count} table(s) had errors:\n' + '\n'.join(errors)
            )
        else:
            QMessageBox.critical(
                self.parent,
                'Save Failed',
                f'Failed to save tables:\n' + '\n'.join(errors)
            )

    def get_item_info_from_tab_name(self, tab_name):
        """Get item type and raw name from tab name by searching the tree"""
        tree = self.parent.materialManagementTreeWidget
        
        # First, try direct mapping for CO2 emission items that don't have tree subitems
        co2_emission_mapping = {
            'Material Carbon Emission (Mold)': ('co2_mold_item', None),
            'Material Carbon Emission (Batch)': ('co2_batch_item', None),
            'Process Carbon Emission': ('co2_process_item', None),
            'Energy Carbon Emission': ('co2_energy_item', None)
        }
        
        if tab_name in co2_emission_mapping:
            return co2_emission_mapping[tab_name]
        
        # Search through all items in the tree for material items
        for i in range(tree.topLevelItemCount()):
            category = tree.topLevelItem(i)
            for j in range(category.childCount()):
                subcategory = category.child(j)
                
                # Check direct subcategory items (like CO2 emission items)
                if subcategory.text(0) == tab_name:
                    item_type = subcategory.data(0, Qt.UserRole)
                    raw_name = subcategory.data(0, Qt.UserRole + 1)
                    if item_type:
                        return item_type, raw_name
                
                # Check sub-items under subcategories
                for k in range(subcategory.childCount()):
                    item = subcategory.child(k)
                    if item.text(0) == tab_name:
                        item_type = item.data(0, Qt.UserRole)
                        raw_name = item.data(0, Qt.UserRole + 1)
                        return item_type, raw_name
        
        return None

    def save_table_to_csv(self, table, item_type, raw_name, tab_name):
        """Save a specific table to its corresponding CSV file"""
        if item_type in ['co2_mold_item', 'co2_batch_item']:
            self.save_emission_table(table, item_type)
        elif item_type in ['mold_item', 'batch_item', 'static_item']:
            self.save_property_table(table, item_type, raw_name)
        elif item_type == 'dynamic_item':
            self.save_dynamic_table(table, raw_name)
        elif item_type in ['co2_process_item', 'co2_energy_item']:
            self.save_direct_csv_table(table, item_type)
        else:
            raise ValueError(f"Unknown item type: {item_type}")

    def save_emission_table(self, table, item_type):
        """Save emission table back to CO2 emission CSV"""
        if item_type in ['co2_mold_item', 'co2_batch_item']:
            # These are filtered views of the main CO2 emission CSV
            path = os.path.join(self.base_dir, self.csv_paths['co2_emission'])
            
            # Read the original CSV to get the structure
            df_original = pd.read_csv(path, sep=';', engine='python')
            
            # Get current table data
            table_data = self.get_table_data(table)
            
            # Determine which categories this table represents
            if item_type == 'co2_mold_item':
                categories = ['Sand', 'Binder', 'Mold Additive']
            else:  # co2_batch_item
                categories = ['Batch', 'Melt Additive']  # Note: includes the typo if it exists
            
            # Remove old data for these categories
            mask = ~df_original['Category'].astype(str).str.strip().str.lower().isin([cat.lower() for cat in categories])
            # Also handle "Melt Addtive" typo for batch items
            if item_type == 'co2_batch_item':
                mask = mask & ~df_original['Category'].astype(str).str.contains('melt', case=False, na=False)
            
            df_filtered = df_original[mask]
            
            # Add new data from table
            df_new = pd.DataFrame.from_records(table_data[1:], columns=table_data[0])
            
            # Combine and save
            df_combined = pd.concat([df_filtered, df_new], ignore_index=True)
            df_combined.to_csv(path, sep=';', index=False)
        else:
            # For process and energy emissions, save directly to their own CSV files
            self.save_direct_csv_table(table, item_type)

    def save_property_table(self, table, item_type, raw_name):
        """Save property table back to the respective properties CSV"""
        csv_key_map = {
            'mold_item': 'mold_properties',
            'batch_item': 'batch_properties',
            'static_item': 'static_properties'
        }
        
        csv_key = csv_key_map[item_type]
        path = os.path.join(self.base_dir, self.csv_paths[csv_key])
        name_col = self.name_cols[csv_key]
        
        # Read original CSV
        df_original = pd.read_csv(path, sep=';')
        
        # Remove existing data for this material
        df_filtered = df_original[df_original[name_col] != raw_name]
        
        # Get table data and convert to proper format
        headers = [table.horizontalHeaderItem(i).text() if table.horizontalHeaderItem(i) else f"Column {i+1}" 
                  for i in range(table.columnCount())]
        
        new_rows = []
        for row in range(table.rowCount()):
            for col in range(table.columnCount()):
                item = table.item(row, col)
                cell_value = item.text() if item else ""
                
                # Split value and unit (assuming format "value unit")
                parts = cell_value.strip().split()
                if len(parts) >= 2:
                    value = ' '.join(parts[:-1])  # Everything except last part
                    unit = parts[-1]  # Last part
                elif len(parts) == 1:
                    value = parts[0]
                    unit = ""
                else:
                    value = ""
                    unit = ""
                
                new_row = {
                    name_col: raw_name,
                    'Property': headers[col],
                    'Value': value,
                    'Unit': unit
                }
                new_rows.append(new_row)
        
        # Create DataFrame from new rows
        df_new = pd.DataFrame(new_rows)
        
        # Combine and save
        df_combined = pd.concat([df_filtered, df_new], ignore_index=True)
        df_combined.to_csv(path, sep=';', index=False)

    def save_dynamic_table(self, table, raw_name):
        """Save dynamic properties table"""
        path = os.path.join(self.base_dir, self.csv_paths['dynamic_properties'])
        
        # Read original CSV
        df_original = pd.read_csv(path, sep=';')
        
        # Remove existing data for this material
        df_filtered = df_original[df_original['Material Grade'] != raw_name]
        
        # Get table data
        table_data = self.get_table_data(table)
        headers = table_data[0]
        
        # Create new rows
        new_rows = []
        for row_data in table_data[1:]:
            row_dict = {'Material Grade': raw_name}
            for i, header in enumerate(headers):
                if i < len(row_data):
                    row_dict[header] = row_data[i]
                else:
                    row_dict[header] = ""
            new_rows.append(row_dict)
        
        # Create DataFrame from new rows
        df_new = pd.DataFrame(new_rows)
        
        # Combine and save
        df_combined = pd.concat([df_filtered, df_new], ignore_index=True)
        df_combined.to_csv(path, sep=';', index=False)

    def save_direct_csv_table(self, table, item_type):
        """Save tables that correspond directly to a CSV file"""
        csv_key_map = {
            'co2_process_item': 'process_emission',
            'co2_energy_item': 'energy_emission'
        }
        
        csv_key = csv_key_map.get(item_type)
        if not csv_key:
            raise ValueError(f"No CSV mapping for item type: {item_type}")
        
        path = os.path.join(self.base_dir, self.csv_paths[csv_key])
        
        # Get table data
        table_data = self.get_table_data(table)
        
        # Create DataFrame and save
        df = pd.DataFrame.from_records(table_data[1:], columns=table_data[0])
        df.to_csv(path, sep=';', index=False)

    def get_table_data(self, table):
        """Extract all data from a table as list of lists"""
        data = []
        
        # Get headers
        headers = []
        for col in range(table.columnCount()):
            header_item = table.horizontalHeaderItem(col)
            headers.append(header_item.text() if header_item else f"Column {col+1}")
        data.append(headers)
        
        # Get row data
        for row in range(table.rowCount()):
            row_data = []
            for col in range(table.columnCount()):
                item = table.item(row, col)
                row_data.append(item.text() if item else "")
            data.append(row_data)
        
        return data

    def populate_initial_structure(self):
        tw = self.parent.materialManagementTreeWidget
        tw.clear()
        self.co2_category       = self.create_category("CO2 Emission Properties")
        self.cast_category      = self.create_category("Mold & Cast Properties")
        self.mechanical_category = self.create_category("Mechanical Properties")
        self.setup_co2_emissions()
        self.setup_cast_properties()
        self.setup_mechanical_properties()
        tw.expandAll()

    def create_category(self, title):
        item = QTreeWidgetItem(self.parent.materialManagementTreeWidget)
        item.setText(0, title)
        item.setData(0, Qt.UserRole, 'category')
        f = item.font(0)
        f.setBold(True)
        f.setPointSize(11)
        item.setFont(0, f)
        return item

    def setup_co2_emissions(self):
        for label, role in [
            ('Material Carbon Emission (Mold)', 'co2_mold_item'),
            ('Material Carbon Emission (Batch)', 'co2_batch_item'),
            ('Process Carbon Emission', 'co2_process_item'),
            ('Energy Carbon Emission', 'co2_energy_item')
        ]:
            it = QTreeWidgetItem(self.co2_category)
            it.setText(0, label)
            it.setData(0, Qt.UserRole, role)

    def setup_cast_properties(self):
        self._add_material_items(self.cast_category, 'Mold', 'mold_properties', 'mold_item')
        self._add_material_items(self.cast_category, 'Batch', 'batch_properties', 'batch_item')

    def setup_mechanical_properties(self):
        self._add_material_items(self.mechanical_category, 'Static Properties', 'static_properties', 'static_item')
        self._add_material_items(self.mechanical_category, 'Dynamic Properties', 'dynamic_properties', 'dynamic_item')

    def _add_material_items(self, parent, title, csv_key, role):
        sub = QTreeWidgetItem(parent)
        sub.setText(0, title)
        sub.setData(0, Qt.UserRole, 'subcategory')
        f = sub.font(0)
        f.setItalic(True)
        f.setPointSize(10)
        sub.setFont(0, f)
        path = os.path.join(self.base_dir, self.csv_paths[csv_key])
        if not os.path.exists(path):
            return
        df = pd.read_csv(path, sep=';')
        name_col = self.name_cols[csv_key]
        if name_col not in df.columns:
            return
        for raw in sorted(df[name_col].dropna().unique()):
            it = QTreeWidgetItem(sub)
            label = raw
            if role == 'batch_item':
                label = f"Batch {raw}"
            elif role == 'dynamic_item':
                label = f"Dynamic {raw}"
            it.setText(0, label)
            it.setData(0, Qt.UserRole, role)
            it.setData(0, Qt.UserRole + 1, raw)

    def show_context_menu(self, pos):
        tw = self.parent.materialManagementTreeWidget
        item = tw.itemAt(pos)
        if not item:
            return
        typ = item.data(0, Qt.UserRole)
        menu = QMenu()
        if typ in ('category', 'subcategory'):
            a = menu.addAction('Add Item')
            a.triggered.connect(lambda: self.add_item(item))
        else:
            r = menu.addAction('Rename')
            d = menu.addAction('Delete')
            c = menu.addAction('Duplicate')
            r.triggered.connect(lambda: self.rename_item(item))
            d.triggered.connect(lambda: self.delete_item(item))
            c.triggered.connect(lambda: self.duplicate_item(item))
        menu.exec(tw.mapToGlobal(pos))

    def add_item(self, parent):
        text, ok = QInputDialog.getText(
            self.parent.materialManagementTreeWidget, 'Add Item', 'Name:'
        )
        if not (ok and text.strip()):
            return
        name = text.strip()
        # Determine item type based on parent subcategory
        role_map = {
            'Mold': 'mold_item',
            'Batch': 'batch_item',
            'Static Properties': 'static_item',
            'Dynamic Properties': 'dynamic_item'
        }
        # Default to generic 'item'
        parent_role = parent.text(0)
        typ = role_map.get(parent_role, 'item')

        ni = QTreeWidgetItem(parent)
        ni.setText(0, name)
        ni.setData(0, Qt.UserRole, typ)
        ni.setData(0, Qt.UserRole + 1, name)
        parent.setExpanded(True)
        self.materialAdded.emit(self.get_category_name(parent), name)
        # If it's a recognized property type, open table
        if typ.endswith('_item'):
            self.open_material_table(name, typ, name)

    def rename_item(self, item):
        old = item.text(0)
        new, ok = QInputDialog.getText(self.parent.materialManagementTreeWidget, 'Rename', 'New:', text=old)
        if ok and new.strip() and new != old:
            item.setText(0, new)
            raw = item.data(0, Qt.UserRole + 1) or old
            item.setData(0, Qt.UserRole + 1, raw)
            self.materialRenamed.emit(self.get_category_name(item), raw, new)

    def delete_item(self, item):
        resp = QMessageBox.question(self.parent.materialManagementTreeWidget, 'Delete', f"Delete '{item.text(0)}'?", QMessageBox.Yes | QMessageBox.No)
        if resp == QMessageBox.Yes:
            cat = self.get_category_name(item)
            name = item.text(0)
            p = item.parent()
            if p:
                p.removeChild(item)
            self.materialDeleted.emit(cat, name)

    def duplicate_item(self, item):
        raw = item.data(0, Qt.UserRole + 1) or item.text(0)
        label = item.text(0) + ' Copy'
        p = item.parent() or self.parent.materialManagementTreeWidget.invisibleRootItem()
        cp = QTreeWidgetItem(p)
        cp.setText(0, label)
        cp.setData(0, Qt.UserRole, item.data(0, Qt.UserRole))
        cp.setData(0, Qt.UserRole + 1, raw)
        self.materialAdded.emit(self.get_category_name(item), raw)

    def get_category_name(self, item):
        root = item
        while root.parent():
            root = root.parent()
        return root.text(0)

    def on_item_double_clicked(self, item, _):
        typ = item.data(0, Qt.UserRole)
        raw = item.data(0, Qt.UserRole + 1)
        if typ and typ.endswith('_item'):
            self.open_material_table(item.text(0), typ, raw)

    def open_material_table(self, label, typ, raw=None):
        tab = self.parent.materialPropertiesTableWidget
        # Avoid duplicates
        for i in range(tab.count()):
            if tab.tabText(i) == label:
                tab.setCurrentIndex(i)
                return
        tbl = QTableWidget()
        tbl.setContextMenuPolicy(Qt.CustomContextMenu)
        tbl.customContextMenuRequested.connect(lambda pos: self.show_table_context_menu(tbl, pos))
        # Undo/redo setup
        tbl.undo_manager = TableUndoRedoManager(tbl)
        tbl.itemChanged.connect(lambda: self.on_table_item_changed(tbl))
        QShortcut(QKeySequence.Undo, tbl).activated.connect(lambda: self.undo_table_action(tbl))
        QShortcut(QKeySequence.Redo, tbl).activated.connect(lambda: self.redo_table_action(tbl))
        # Load data if exists
        if typ in ('co2_mold_item', 'co2_batch_item'):
            self.load_co2_table(tbl, typ)
        elif typ in ('mold_item', 'batch_item', 'static_item'):
            self.load_property_table(tbl, typ, raw)
        elif typ == 'dynamic_item':
            self.load_dynamic_table(tbl, raw)
        else:
            self.load_table_data(tbl, typ)
        # Fallback: ensure at least one 'Property' column
        if tbl.columnCount() == 0:
            tbl.setColumnCount(1)
            tbl.setRowCount(1)
            tbl.setHorizontalHeaderLabels(['Property'])
        # Resize nicely
        hdr = tbl.horizontalHeader()
        hdr.setStretchLastSection(True)
        hdr.setSectionResizeMode(QHeaderView.ResizeToContents)
        # Save initial state
        tbl.undo_manager.save_state("Initial state")
        # Add tab
        tab.addTab(tbl, label)
        tab.setCurrentWidget(tbl)

    def load_property_table(self, table, typ, raw_name):
        key_map = {
            'mold_item': 'mold_properties',
            'batch_item': 'batch_properties',
            'static_item': 'static_properties'
        }
        csv_key = key_map[typ]
        path = os.path.join(self.base_dir, self.csv_paths[csv_key])
        df = pd.read_csv(path, sep=';')
        name_col = self.name_cols[csv_key]
        df_sel = df[df[name_col] == raw_name]
        if df_sel.empty:
            return
        df_sel = df_sel[['Property', 'Value', 'Unit']]
        props = df_sel['Property'].tolist()
        vals = df_sel['Value'].astype(str) + ' ' + df_sel['Unit'].astype(str)
        table.setColumnCount(len(props))
        table.setRowCount(1)
        table.setHorizontalHeaderLabels(props)
        for j, v in enumerate(vals):
            table.setItem(0, j, QTableWidgetItem(v.strip()))
        header = table.horizontalHeader()
        header.setStretchLastSection(True)
        header.setSectionResizeMode(QHeaderView.ResizeToContents)

    def load_dynamic_table(self, table, raw_name):
        path = os.path.join(self.base_dir, self.csv_paths['dynamic_properties'])
        df = pd.read_csv(path, sep=';')
        df_sel = df[df['Material Grade'] == raw_name]
        if df_sel.empty:
            return
        df_disp = df_sel.drop(columns=['Material Grade', 'Notes'], errors='ignore').reset_index(drop=True)
        table.setColumnCount(len(df_disp.columns))
        table.setRowCount(len(df_disp))
        table.setHorizontalHeaderLabels(df_disp.columns.tolist())
        for r, row in df_disp.iterrows():
            for c, col in enumerate(df_disp.columns):
                val = row[col]
                table.setItem(r, c, QTableWidgetItem(str(val) if pd.notna(val) else ''))
        header = table.horizontalHeader()
        header.setStretchLastSection(True)
        header.setSectionResizeMode(QHeaderView.ResizeToContents)

    def load_co2_table(self, table, typ):
        # Read full CO2 emissions CSV with Python engine
        path = os.path.join(self.base_dir, self.csv_paths['co2_emission'])
        df = pd.read_csv(path, sep=';', engine='python')
        
        # Remove reference and notes columns
        columns_to_remove = ['Ecoinvent Dataset Reference / Source', 'Notes/Assumptions']
        df = df.drop(columns=[col for col in columns_to_remove if col in df.columns], errors='ignore')
        
        # Normalize and trim Category
        cats_clean = df['Category'].astype(str).str.strip().str.lower()
        
        # Filter for mold vs batch
        if typ == 'co2_mold_item':
            mask = cats_clean.isin(['sand', 'binder', 'mold additive'])
        else:  # co2_batch_item
            # Fixed filter to handle both "Batch" and "Melt Addtive" (including the typo)
            mask = cats_clean.isin(['batch']) | cats_clean.str.contains('melt', na=False)
        
        df_sel = df.loc[mask]
        cols = df_sel.columns.tolist()
        table.setColumnCount(len(cols))
        table.setRowCount(len(df_sel))
        table.setHorizontalHeaderLabels(cols)
        for r, (idx, row) in enumerate(df_sel.iterrows()):
            for c, col in enumerate(cols):
                val = row[col]
                table.setItem(r, c, QTableWidgetItem(str(val) if pd.notna(val) else ''))
        header = table.horizontalHeader()
        header.setStretchLastSection(True)
        header.setSectionResizeMode(QHeaderView.ResizeToContents)

    def load_table_data(self, table, typ):
        csv_key = self.get_csv_file_for_item_type(typ)
        if not csv_key:
            return
        path = os.path.join(self.base_dir, self.csv_paths[csv_key])
        df = pd.read_csv(path, sep=';')
        table.setColumnCount(len(df.columns))
        table.setRowCount(len(df))
        table.setHorizontalHeaderLabels(df.columns.tolist())
        for r, row in df.iterrows():
            for c, col in enumerate(df.columns):
                table.setItem(r, c, QTableWidgetItem(str(row[col]) if pd.notna(row[col]) else ''))
        header = table.horizontalHeader()
        header.setStretchLastSection(True)
        header.setSectionResizeMode(QHeaderView.ResizeToContents)

    def get_csv_file_for_item_type(self, typ):
        mapping = {
            'batch_item': 'batch_properties',
            'mold_item': 'mold_properties',
            'static_item': 'static_properties',
            'dynamic_item': 'dynamic_properties',
            'co2_process_item': 'process_emission',
            'co2_energy_item': 'energy_emission'
        }
        return mapping.get(typ)

    def show_table_context_menu(self, table, pos):
        """Show context menu for table operations"""
        menu = QMenu()
        
        # Get current selection
        current_row = table.currentRow()
        current_col = table.currentColumn()
        
        # Undo/Redo operations
        undo_manager = getattr(table, 'undo_manager', None)
        if undo_manager:
            undo_action = menu.addAction("Undo")
            undo_action.setShortcut(QKeySequence.Undo)
            undo_action.setEnabled(undo_manager.can_undo())
            undo_action.triggered.connect(lambda: self.undo_table_action(table))
            
            redo_action = menu.addAction("Redo")
            redo_action.setShortcut(QKeySequence.Redo)
            redo_action.setEnabled(undo_manager.can_redo())
            redo_action.triggered.connect(lambda: self.redo_table_action(table))
            
            menu.addSeparator()
        
        # Row operations
        add_row_action = menu.addAction("Add Row")
        add_row_action.triggered.connect(lambda: self.add_table_row(table))
        
        if current_row >= 0:
            delete_row_action = menu.addAction("Delete Row")
            delete_row_action.triggered.connect(lambda: self.delete_table_row(table, current_row))
        
        menu.addSeparator()
        
        # Column operations
        add_col_action = menu.addAction("Add Column")
        add_col_action.triggered.connect(lambda: self.add_table_column(table))
        
        if current_col >= 0:
            delete_col_action = menu.addAction("Delete Column")
            delete_col_action.triggered.connect(lambda: self.delete_table_column(table, current_col))
            
            rename_col_action = menu.addAction("Rename Column")
            rename_col_action.triggered.connect(lambda: self.rename_table_column(table, current_col))
        
        # Show menu
        menu.exec(table.mapToGlobal(pos))
    
    def add_table_row(self, table):
        """Add a new row to the table"""
        undo_manager = getattr(table, 'undo_manager', None)
        if undo_manager:
            undo_manager.save_state("Add row")
        
        row_count = table.rowCount()
        table.insertRow(row_count)
        # Initialize empty cells
        for col in range(table.columnCount()):
            table.setItem(row_count, col, QTableWidgetItem(""))
    
    def delete_table_row(self, table, row):
        """Delete a row from the table"""
        reply = QMessageBox.question(
            table, 
            'Delete Row', 
            f'Are you sure you want to delete row {row + 1}?',
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            undo_manager = getattr(table, 'undo_manager', None)
            if undo_manager:
                undo_manager.save_state("Delete row")
            table.removeRow(row)
    
    def add_table_column(self, table):
        """Add a new column to the table"""
        col_name, ok = QInputDialog.getText(
            table, 
            'Add Column', 
            'Column Name:'
        )
        if ok and col_name.strip():
            undo_manager = getattr(table, 'undo_manager', None)
            if undo_manager:
                undo_manager.save_state("Add column")
            
            col_count = table.columnCount()
            table.insertColumn(col_count)
            table.setHorizontalHeaderItem(col_count, QTableWidgetItem(col_name.strip()))
            # Initialize empty cells
            for row in range(table.rowCount()):
                table.setItem(row, col_count, QTableWidgetItem(""))
    
    def delete_table_column(self, table, col):
        """Delete a column from the table"""
        col_name = table.horizontalHeaderItem(col).text() if table.horizontalHeaderItem(col) else f"Column {col + 1}"
        reply = QMessageBox.question(
            table, 
            'Delete Column', 
            f'Are you sure you want to delete column "{col_name}"?',
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            undo_manager = getattr(table, 'undo_manager', None)
            if undo_manager:
                undo_manager.save_state("Delete column")
            table.removeColumn(col)
    
    def rename_table_column(self, table, col):
        """Rename a column header"""
        current_name = table.horizontalHeaderItem(col).text() if table.horizontalHeaderItem(col) else f"Column {col + 1}"
        new_name, ok = QInputDialog.getText(
            table, 
            'Rename Column', 
            'New Column Name:',
            text=current_name
        )
        if ok and new_name.strip():
            undo_manager = getattr(table, 'undo_manager', None)
            if undo_manager:
                undo_manager.save_state("Rename column")
            table.setHorizontalHeaderItem(col, QTableWidgetItem(new_name.strip()))
    
    def on_table_item_changed(self, table):
        """Handle when a table item is changed"""
        undo_manager = getattr(table, 'undo_manager', None)
        if undo_manager:
            undo_manager.save_state("Edit cell")
    
    def undo_table_action(self, table):
        """Undo last table action"""
        undo_manager = getattr(table, 'undo_manager', None)
        if undo_manager:
            undo_manager.undo()
    
    def redo_table_action(self, table):
        """Redo last undone table action"""
        undo_manager = getattr(table, 'undo_manager', None)
        if undo_manager:
            undo_manager.redo()
            
    def setup_new_property_button(self):
        new_btn = getattr(self.parent, 'newPropertyBtn', None)
        if new_btn:
            new_btn.clicked.connect(self.show_new_property_menu)

    def show_new_property_menu(self):
        menu = QMenu(self.parent)
        specs = [
            ('Mold Property',    'mold_item',    'Mold'),
            ('Batch Property',   'batch_item',   'Batch'),
            ('Static Property',  'static_item',  'Static Properties'),
            ('Dynamic Property', 'dynamic_item', 'Dynamic Properties'),
        ]
        for label, typ, subtext in specs:
            act = menu.addAction(label)
            act.triggered.connect(
                lambda _=False, t=typ, s=subtext: self.add_new_property(t, s)
            )
        btn = self.parent.newPropertyBtn
        pos = btn.mapToGlobal(QPoint(0, btn.height()))
        menu.exec(pos)

    def add_new_property(self, typ, subtext):
        name, ok = QInputDialog.getText(
            self.parent, 'Add Property', 'Name:'
        )
        if not (ok and name.strip()):
            return
        name = name.strip()
        # Find the correct subcategory node
        tree = self.parent.materialManagementTreeWidget
        parent_node = None
        for i in range(tree.topLevelItemCount()):
            cat = tree.topLevelItem(i)
            for j in range(cat.childCount()):
                sub = cat.child(j)
                if sub.text(0) == subtext:
                    parent_node = sub
                    break
            if parent_node:
                break
        if not parent_node:
            return
        # Create the new tree item
        ni = QTreeWidgetItem(parent_node)
        ni.setText(0, name)
        ni.setData(0, Qt.UserRole, typ)
        ni.setData(0, Qt.UserRole + 1, name)
        parent_node.setExpanded(True)
        self.materialAdded.emit(self.get_category_name(parent_node), name)
        # Open its table
        self.open_material_table(name, typ, name)
        
    def setup_import_property_button(self):
        """Setup the importPropertyBtn to show menu with Import options"""
        import_btn = getattr(self.parent, 'importPropertyBtn', None)
        if import_btn:
            import_btn.clicked.connect(self.show_import_property_menu)

    def show_import_property_menu(self):
        """Show menu with Import options for each property type"""
        menu = QMenu(self.parent)
        specs = [
            ('Mold Property',    'mold_item',    'Mold'),
            ('Batch Property',   'batch_item',   'Batch'),
            ('Static Property',  'static_item',  'Static Properties'),
            ('Dynamic Property', 'dynamic_item', 'Dynamic Properties'),
        ]
        for label, typ, subtext in specs:
            act = menu.addAction(label)
            act.triggered.connect(lambda _=False, t=typ, s=subtext: self.import_property(t, s))
        btn = self.parent.importPropertyBtn
        pos = btn.mapToGlobal(QPoint(0, btn.height()))
        menu.exec(pos)

    def import_property(self, typ, subtext):
        """
        Ask user for a CSV/Excel file, read it into a DataFrame,
        add it to the tree under `subtext`, and open it in a table.
        """
        # 1. Ask for file
        path, _ = QFileDialog.getOpenFileName(
            self.parent,
            f"Import {subtext} Data",
            "",
            "CSV files (*.csv);;Excel files (*.xls *.xlsx)"
        )
        if not path:
            return

        # 2. Read into pandas
        try:
            if path.lower().endswith(('.xls', '.xlsx')):
                df = pd.read_excel(path)
            else:
                df = pd.read_csv(path, sep=None, engine='python')
        except Exception as e:
            QMessageBox.critical(self.parent, "Import Failed", f"Could not read file:\n{e}")
            return

        # 3. Prompt for a display name
        name, ok = QInputDialog.getText(
            self.parent, "Property Name", "Display name for this imported data:", text=os.path.basename(path)
        )
        if not ok or not name.strip():
            return
        name = name.strip()

        # 4. Find the correct subcategory node in the tree
        tree = self.parent.materialManagementTreeWidget
        parent_node = None
        for i in range(tree.topLevelItemCount()):
            cat = tree.topLevelItem(i)
            for j in range(cat.childCount()):
                sub = cat.child(j)
                if sub.text(0) == subtext:
                    parent_node = sub
                    break
            if parent_node:
                break
        if not parent_node:
            QMessageBox.warning(self.parent, "Import Error", f"Could not find '{subtext}' section in the tree.")
            return

        # 5. Add tree item
        it = QTreeWidgetItem(parent_node)
        it.setText(0, name)
        it.setData(0, Qt.UserRole, typ)
        # we store the DataFrame in the item so we can retrieve it later
        it.setData(0, Qt.UserRole + 1, df)
        parent_node.setExpanded(True)
        self.materialAdded.emit(self.get_category_name(parent_node), name)

        # 6. Open it immediately
        self.open_imported_table(name, typ, df)
        
        
    def open_imported_table(self, label, typ, df):
        tab = self.parent.materialPropertiesTableWidget
        # avoid duplicate tabs
        for i in range(tab.count()):
            if tab.tabText(i) == label:
                tab.setCurrentIndex(i)
                return

        tbl = QTableWidget()
        # populate from DataFrame
        tbl.setColumnCount(len(df.columns))
        tbl.setRowCount(len(df))
        tbl.setHorizontalHeaderLabels(df.columns.tolist())
        for r, row in df.iterrows():
            for c, col in enumerate(df.columns):
                tbl.setItem(r, c, QTableWidgetItem(str(row[col])))

        # setup undo/redo & context menus exactly like open_material_table does
        tbl.undo_manager = TableUndoRedoManager(tbl)
        tbl.itemChanged.connect(lambda: self.on_table_item_changed(tbl))
        QShortcut(QKeySequence.Undo, tbl).activated.connect(lambda: self.undo_table_action(tbl))
        QShortcut(QKeySequence.Redo, tbl).activated.connect(lambda: self.redo_table_action(tbl))
        tbl.customContextMenuRequested.connect(lambda pos: self.show_table_context_menu(tbl, pos))
        tbl.setContextMenuPolicy(Qt.CustomContextMenu)

        # nice resizing
        hdr = tbl.horizontalHeader()
        hdr.setStretchLastSection(True)
        hdr.setSectionResizeMode(QHeaderView.ResizeToContents)

        # save initial state
        tbl.undo_manager.save_state("Imported table")

        tab.addTab(tbl, label)
        tab.setCurrentWidget(tbl)
        
        
    def setup_info_property_button(self):
        """Show a window describing all the page buttons"""
        info_btn = getattr(self.parent, 'infoPropertyBtn', None)
        if info_btn:
            info_btn.clicked.connect(self.show_info_property_window)

    def show_info_property_window(self):
        html = """
        <html>
        <body>
            <h3>Properties Page Buttons</h3>
            <table cellspacing="4" cellpadding="4">
            <tr><td><b>New Property</b></td><td>Create a blank property under Mold, Batch, Static, or Dynamic</td></tr>
            <tr><td><b>Import Property</b></td><td>Load a CSV or Excel file as a new property</td></tr>
            <tr><td><b>Add Item</b></td><td>Add a Row or Column to the current table</td></tr>
            <tr><td><b>Delete Item</b></td><td>Delete the selected Row or Column from the table</td></tr>
            <tr><td><b>Save Properties</b></td><td>Write all open tables back to their CSV files</td></tr>
            <tr><td><b>Info Property</b></td><td>Show this information window</td></tr>
            </table>
            <p>You can also right-click on any table or library item for more actions.</p>
        </body>
        </html>
        """

        msg = QMessageBox(self.parent)
        msg.setWindowTitle("Properties Page Info")
        msg.setTextFormat(Qt.RichText)
        msg.setText(html)
        msg.exec()