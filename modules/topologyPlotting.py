from main import *
from .modulesFunction_ui import ModulesFunction
import os
import h5py
from PySide6.QtWidgets import QFileDialog, QTreeWidget, QTreeWidgetItem
from PySide6.QtCore import Qt

class TopologyPlotting:
    
    @staticmethod
    def main(main_window):
        """Initialize the data collector functionality"""
        self = main_window
        
        self.topoPlotselectnone.clicked.connect(lambda: ModulesFunction.select_none(self.TopoPlotTreeView))
        self.topoPlotselectall.clicked.connect(lambda: ModulesFunction.select_all(self.TopoPlotTreeView))
        self.topoPlotRemoveEntry.clicked.connect(lambda: ModulesFunction.remove_entry(self.TopoPlotTreeView))
        self.topoPlotDeleteEntry.clicked.connect(lambda: ModulesFunction.delete_entry(self.TopoPlotTreeView))
        
        # Connect button click to file explorer function
        self.topoPlotImportFile.clicked.connect(lambda: TopologyPlotting.open_hdf_file(self))
        
        # Connect tree view selection to update combo boxes
        self.TopoPlotTreeView.itemSelectionChanged.connect(lambda: TopologyPlotting.update_combo_boxes(self))
        
        # Initialize the tree view with single column
        self.TopoPlotTreeView.setHeaderLabels(['Name'])
        self.TopoPlotTreeView.setColumnWidth(0, 200)
        
        # Clear combo boxes initially
        self.topoXComboBox.clear()
        self.topoYComboBox.clear()
        self.topoZComboBox.clear()
        
        # Add "Select All Files" option to file combo box
        self.topoFileComboBox.clear()
        self.topoFileComboBox.addItem("Select All Files")
        self.topoFileComboBox.currentTextChanged.connect(lambda: TopologyPlotting.handle_file_selection(self))
    
    @staticmethod
    def open_hdf_file(self):
        """Open file explorer to select HDF files"""
        current_dir = os.path.dirname(os.path.abspath(__file__))
        
        file_paths, selected_filter = QFileDialog.getOpenFileNames(
            parent=self,
            caption="Select HDF File(s)",
            dir=current_dir,
            filter="HDF Files (*.hdf *.h5)"
        )
        
        if file_paths:
            self.hdf_file_paths = file_paths
            self.TopoPlotTreeView.clear()
            
            # Update file combo box
            self.topoFileComboBox.clear()
            self.topoFileComboBox.addItem("Select All Files")
            for file_path in file_paths:
                file_name = os.path.basename(file_path)
                self.topoFileComboBox.addItem(file_name)
                TopologyPlotting.populate_tree_view(self, file_path)
            
            # Update combo boxes after loading files
            TopologyPlotting.handle_file_selection(self)

    @staticmethod
    def handle_file_selection(self):
        """Handle file selection from combo box"""
        selected_file = self.topoFileComboBox.currentText()
        
        # Clear existing selections in tree view
        for i in range(self.TopoPlotTreeView.topLevelItemCount()):
            self.TopoPlotTreeView.topLevelItem(i).setSelected(False)
        
        if selected_file == "Select All Files":
            # Select all files in tree view
            for i in range(self.TopoPlotTreeView.topLevelItemCount()):
                self.TopoPlotTreeView.topLevelItem(i).setSelected(True)
        else:
            # Select only the chosen file
            for i in range(self.TopoPlotTreeView.topLevelItemCount()):
                item = self.TopoPlotTreeView.topLevelItem(i)
                if item.text(0) == selected_file:
                    item.setSelected(True)
                    break
        
        # Update combo boxes based on selection
        TopologyPlotting.update_combo_boxes(self)
    
    @staticmethod
    def populate_tree_view(self, file_path):
        """Populate the tree view with simplified HDF file structure"""
        # Create root item with file name
        root = QTreeWidgetItem(self.TopoPlotTreeView)
        root.setText(0, os.path.basename(file_path))
        
        try:
            with h5py.File(file_path, 'r') as f:
                # Add first level keys (excluding those starting with '.')
                for key in f.keys():
                    if not key.startswith('.'):
                        item = QTreeWidgetItem(root)
                        item.setText(0, key)
                        
                        # If this is MOUNTING, add TOPO and its subgroups
                        if key == 'MOUNTING' and 'TOPO' in f[key]:
                            topo_group = f[key]['TOPO']
                            topo_item = QTreeWidgetItem(item)
                            topo_item.setText(0, 'TOPO')
                            
                            # Add TOPO subgroups (level 2, excluding XYDATA and those starting with '.')
                            for subkey in topo_group.keys():
                                if not subkey.startswith('.') and 'XYDATA' not in subkey:
                                    subitem = QTreeWidgetItem(topo_item)
                                    subitem.setText(0, subkey)
                
        except Exception as e:
            print(f"Error reading HDF file: {e}")
    
    @staticmethod
    def update_combo_boxes(self):
        """Update combo boxes based on file selection"""
        selected_items = self.TopoPlotTreeView.selectedItems()
        
        # Clear existing items
        self.topoXComboBox.clear()
        self.topoYComboBox.clear()
        self.topoZComboBox.clear()
        
        if not selected_items:
            return
        
        selected_file = self.topoFileComboBox.currentText()
        
        if selected_file == "Select All Files":
            # Multiple files case
            # Set Z combo box to file indices
            self.topoZComboBox.setEnabled(True)
            file_indices = [str(i+1) for i in range(self.TopoPlotTreeView.topLevelItemCount())]
            self.topoZComboBox.addItems(file_indices)
            
            # Get level 2 attributes for X and Y from first file
            try:
                first_file_path = self.hdf_file_paths[0]
                level2_attrs = TopologyPlotting.get_level2_attributes(first_file_path)
                self.topoXComboBox.addItems(level2_attrs)
                self.topoYComboBox.addItems(level2_attrs)
            except Exception as e:
                print(f"Error updating combo boxes for multiple files: {e}")
        else:
            # Single file case
            try:
                file_path = next(path for path in self.hdf_file_paths 
                               if os.path.basename(path) == selected_file)
                level2_attrs = TopologyPlotting.get_level2_attributes(file_path)
                self.topoXComboBox.addItems(level2_attrs)
                self.topoYComboBox.addItems(level2_attrs)
                self.topoZComboBox.addItems(level2_attrs)
            except Exception as e:
                print(f"Error updating combo boxes for single file: {e}")
    
    @staticmethod
    def get_level2_attributes(file_path):
        """Get level 2 attributes from HDF file (under MOUNTING/TOPO)"""
        level2_attrs = []
        
        try:
            with h5py.File(file_path, 'r') as f:
                if 'MOUNTING' in f and 'TOPO' in f['MOUNTING']:
                    topo_group = f['MOUNTING']['TOPO']
                    # Get only level 2 items that don't start with '.' and aren't 'XYDATA'
                    level2_attrs = [key for key in topo_group.keys() 
                                  if not key.startswith('.') and 'XYDATA' not in key]
        except Exception as e:
            print(f"Error collecting level 2 attributes: {e}")
        
        return level2_attrs