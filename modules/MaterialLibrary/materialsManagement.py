from PySide6.QtWidgets import (
    QTreeWidget, QTreeWidgetItem, QMenu, QInputDialog, QMessageBox,
    QApplication, QTabWidget, QTableWidget, QTableWidgetItem,
    QHeaderView, QPushButton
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

    def add_item(self, parent):
        text, ok = QInputDialog.getText(
            self.parent.materialManagementTreeWidget, 'Add Item', 'Name:'
        )
        if not (ok and text.strip()):
            return
        name = text.strip()
        role_map = {
            'Mold': 'mold_item',
            'Batch': 'batch_item',
            'Static Properties': 'static_item',
            'Dynamic Properties': 'dynamic_item'
        }
        typ = role_map.get(parent.text(0), 'item')
        ni = QTreeWidgetItem(parent)
        ni.setText(0, name)
        ni.setData(0, Qt.UserRole, typ)
        ni.setData(0, Qt.UserRole + 1, name)
        parent.setExpanded(True)
        self.materialAdded.emit(self.get_category_name(parent), name)
        if typ.endswith('_item'):
            self.open_material_table(name, typ, name)
