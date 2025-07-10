import h5py
import numpy as np
from PySide6.QtWidgets import (QFileDialog, QTableWidget, QTableWidgetItem, 
                               QMessageBox, QHeaderView, QTreeWidget, QTreeWidgetItem)
from PySide6.QtCore import Qt, QObject, Signal


class HDFLoader(QObject):
    # Signal emitted when file is loaded successfully
    file_loaded = Signal(str)  # filename
    
    def __init__(self, hdf_structure_tree, hdf_data_table, parent=None):
        super().__init__(parent)
        
        # Initialize attributes first
        self.hdf_file = None
        self.hdf_structure_tree = hdf_structure_tree  # QTreeWidget
        self.hdf_data_table = hdf_data_table          # QTableWidget
        self.current_dataset = None
        self.parent_widget = parent
        
        # Validate that widgets are provided and are correct types
        if not isinstance(self.hdf_structure_tree, QTreeWidget):
            raise ValueError("hdf_structure_tree must be a QTreeWidget")
        if not isinstance(self.hdf_data_table, QTableWidget):
            raise ValueError("hdf_data_table must be a QTableWidget")
        
        # Setup structure tree
        self.setup_structure_tree()
        
        # Setup data table
        self.setup_data_table()
    
    def setup_structure_tree(self):
        """Setup the HDF structure tree widget"""
        try:
            # Set up tree widget headers
            self.hdf_structure_tree.setHeaderLabels([
                "Name", "Type", "Shape", "Data Type"
            ])
            
            # Make columns resizable
            header = self.hdf_structure_tree.header()
            header.setSectionResizeMode(0, QHeaderView.ResizeMode.Stretch)
            header.setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)
            header.setSectionResizeMode(2, QHeaderView.ResizeMode.ResizeToContents)
            header.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)
            
            # Enable single selection
            self.hdf_structure_tree.setSelectionMode(QTreeWidget.SelectionMode.SingleSelection)
            
            # Connect item selection to data loading - use both single and double click
            self.hdf_structure_tree.itemClicked.connect(self.on_tree_item_clicked)
            self.hdf_structure_tree.itemDoubleClicked.connect(self.on_tree_item_double_clicked)
            
        except Exception as e:
            print(f"Error setting up structure tree: {e}")
    
    def setup_data_table(self):
        """Setup the HDF data table widget"""
        try:
            self.hdf_data_table.setSortingEnabled(True)
            header = self.hdf_data_table.horizontalHeader()
            header.setSectionResizeMode(QHeaderView.ResizeMode.Interactive)
        except Exception as e:
            print(f"Error setting up data table: {e}")
    
    def load_hdf_file(self):
        """Load an HDF file and populate the structure tree"""
        try:
            file_path, _ = QFileDialog.getOpenFileName(
                self.parent_widget,
                "Open HDF File", 
                "", 
                "HDF Files (*.hdf *.hdf5 *.h5);;All Files (*)"
            )
            
            if file_path:
                try:
                    # Close existing file if any
                    if hasattr(self, 'hdf_file') and self.hdf_file is not None:
                        self.hdf_file.close()
                    
                    # Open new file
                    self.hdf_file = h5py.File(file_path, 'r')
                    
                    # Populate structure tree
                    self.populate_structure_tree()
                    
                    # Clear data table
                    self.clear_data_table()
                    
                    # Emit signal
                    filename = file_path.split('/')[-1]
                    self.file_loaded.emit(filename)
                    
                    
                except Exception as e:
                    error_msg = f"Failed to load HDF file:\n{str(e)}"
                    print(error_msg)
                    if self.parent_widget:
                        QMessageBox.critical(
                            self.parent_widget,
                            "Error", 
                            error_msg
                        )
        except Exception as e:
            error_msg = f"Error in load_hdf_file method:\n{str(e)}"
            print(error_msg)
            if self.parent_widget:
                QMessageBox.critical(
                    self.parent_widget,
                    "Error", 
                    error_msg
                )
    
    def clear_data_table(self):
        """Clear the data table"""
        try:
            self.hdf_data_table.setRowCount(0)
            self.hdf_data_table.setColumnCount(0)
            self.hdf_data_table.clear()
        except Exception as e:
            print(f"Error clearing data table: {e}")
    
    def populate_structure_tree(self):
        """Populate the structure tree with HDF file contents"""
        if not self.hdf_file:
            return
        
        try:
            # Clear existing data
            self.hdf_structure_tree.clear()
            
            # Create root item
            root_item = QTreeWidgetItem(self.hdf_structure_tree)
            root_item.setText(0, "Root")
            root_item.setText(1, "Group")
            root_item.setText(2, f"({len(self.hdf_file.keys())} items)")
            root_item.setText(3, "-")
            root_item.setData(0, Qt.ItemDataRole.UserRole, "/")
            root_item.setExpanded(True)
            
            # Recursively add items
            self._add_tree_items(self.hdf_file, root_item, "")
            
        except Exception as e:
            print(f"Error populating structure tree: {e}")
    
    def _add_tree_items(self, group, parent_item, prefix):
        """Recursively add items to the tree"""
        try:
            for key in group.keys():
                full_path = f"{prefix}/{key}" if prefix else key
                obj = group[key]
                
                # Create tree item
                item = QTreeWidgetItem(parent_item)
                item.setText(0, key)
                item.setData(0, Qt.ItemDataRole.UserRole, full_path)
                
                if isinstance(obj, h5py.Dataset):
                    # Dataset
                    item.setText(1, "Dataset")
                    item.setText(2, str(obj.shape))
                    item.setText(3, str(obj.dtype))
                    
                elif isinstance(obj, h5py.Group):
                    # Group
                    item.setText(1, "Group")
                    item.setText(2, f"({len(obj.keys())} items)")
                    item.setText(3, "-")
                    item.setExpanded(True)
                    
                    # Recursively add group contents
                    self._add_tree_items(obj, item, full_path)
                    
        except Exception as e:
            print(f"Error adding tree items: {e}")
    
    def on_tree_item_clicked(self, item, column):
        """Handle single clicks on tree items"""
        try:
            # Get the full path of the clicked item
            full_path = item.data(0, Qt.ItemDataRole.UserRole)
            item_type = item.text(1)
            
           
            
            if full_path and full_path != "/" and item_type == "Dataset":
                self.load_dataset_data(full_path)
            else:
                # Clear data table for groups or root
                self.clear_data_table()
                
        except Exception as e:
            print(f"Error in tree item click: {e}")
    
    def on_tree_item_double_clicked(self, item, column):
        """Handle double clicks on tree items"""
        try:
            # Get the full path of the clicked item
            full_path = item.data(0, Qt.ItemDataRole.UserRole)
            item_type = item.text(1)
            
            
            
            if full_path and full_path != "/" and item_type == "Dataset":
                self.load_dataset_data(full_path)
            else:
                # For groups, you might want to expand/collapse them
                item.setExpanded(not item.isExpanded())
                
        except Exception as e:
            print(f"Error in tree item double click: {e}")
    
    def load_dataset_data(self, dataset_path):
        """Load and display dataset data"""
        if not self.hdf_file or not dataset_path:
            return
        
        try:
            dataset = self.hdf_file[dataset_path]
            self.current_dataset = dataset

            
            # Handle different dataset structures
            if len(dataset.shape) == 0:
                # Scalar dataset
                self.display_scalar_data(dataset[()])
            elif len(dataset.shape) == 1:
                # 1D dataset
                data = dataset[:]
                self.display_1d_data(data)
            elif len(dataset.shape) == 2:
                # 2D dataset
                data = dataset[:]
                self.display_2d_data(data)
            else:
                # Multi-dimensional dataset - show first 2D slice
                if len(dataset.shape) > 2:
                    # Take first slice of higher dimensions
                    slice_indices = [0] * (len(dataset.shape) - 2) + [slice(None), slice(None)]
                    data = dataset[tuple(slice_indices)]
                    self.display_2d_data(data)
                else:
                    data = dataset[:]
                    self.display_2d_data(data)
            

            
        except Exception as e:
            error_msg = f"Failed to load dataset '{dataset_path}':\n{str(e)}"
            print(error_msg)
            if self.parent_widget:
                QMessageBox.critical(
                    self.parent_widget,
                    "Error", 
                    error_msg
                )
    
    def display_scalar_data(self, data):
        """Display scalar data in the data table"""
        try:
            self.hdf_data_table.setRowCount(1)
            self.hdf_data_table.setColumnCount(2)
            self.hdf_data_table.setHorizontalHeaderLabels(["Property", "Value"])
            
            prop_item = QTableWidgetItem("Scalar Value")
            value_item = QTableWidgetItem(self._format_value(data))
            
            self.hdf_data_table.setItem(0, 0, prop_item)
            self.hdf_data_table.setItem(0, 1, value_item)
            

            
        except Exception as e:
            print(f"Error displaying scalar data: {e}")
    
    def display_1d_data(self, data):
        """Display 1D data in the data table"""
        try:
            # Limit display size for performance
            max_rows = 10000
            display_rows = min(len(data), max_rows)
            
            self.hdf_data_table.setRowCount(display_rows)
            self.hdf_data_table.setColumnCount(2)
            self.hdf_data_table.setHorizontalHeaderLabels(["Index", "Value"])
            
            for i in range(display_rows):
                index_item = QTableWidgetItem(str(i))
                value_item = QTableWidgetItem(self._format_value(data[i]))
                
                self.hdf_data_table.setItem(i, 0, index_item)
                self.hdf_data_table.setItem(i, 1, value_item)
                

        except Exception as e:
            print(f"Error displaying 1D data: {e}")
    
    def display_2d_data(self, data):
        """Display 2D data in the data table"""
        try:
            rows, cols = data.shape
            
            # Limit display size for performance
            max_rows = 1000
            max_cols = 100
            
            display_rows = min(rows, max_rows)
            display_cols = min(cols, max_cols)
            
            self.hdf_data_table.setRowCount(display_rows)
            self.hdf_data_table.setColumnCount(display_cols)
            
            # Set headers
            col_headers = [f"Col {i}" for i in range(display_cols)]
            self.hdf_data_table.setHorizontalHeaderLabels(col_headers)
            
            # Fill table
            for i in range(display_rows):
                for j in range(display_cols):
                    value = data[i, j]
                    item = QTableWidgetItem(self._format_value(value))
                    self.hdf_data_table.setItem(i, j, item)
                    

            

                
        except Exception as e:
            print(f"Error displaying 2D data: {e}")
    
    def _format_value(self, value):
        """Format value for display in table"""
        try:
            if isinstance(value, (np.floating, float)):
                if np.isnan(value):
                    return "NaN"
                elif np.isinf(value):
                    return "Inf" if value > 0 else "-Inf"
                else:
                    return f"{value:.6g}"
            elif isinstance(value, (np.integer, int)):
                return str(value)
            elif isinstance(value, bytes):
                try:
                    return value.decode('utf-8')
                except:
                    return str(value)
            elif isinstance(value, str):
                return value
            elif isinstance(value, np.ndarray):
                return f"Array{value.shape}"
            else:
                return str(value)
        except Exception as e:
            print(f"Error formatting value: {e}")
            return str(value)
    
    def close_file(self):
        """Close the HDF file"""
        try:
            if hasattr(self, 'hdf_file') and self.hdf_file is not None:
                self.hdf_file.close()
                self.hdf_file = None
                print("HDF file closed")
        except Exception as e:
            print(f"Error closing file: {e}")
    
    def __del__(self):
        """Cleanup when object is destroyed"""
        self.close_file()


# Usage example for your FileTransformer class:
"""
from HDFLoad import HDFLoader
import os
from PySide6.QtWidgets import QFileDialog, QMessageBox, QComboBox
from PySide6.QtCore import Signal, QObject

class FileTransformer(QObject):
    # Signal to notify when files are selected
    fileSelected = Signal(str, str)  # path, file_type
   
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent = parent
       
        # Make sure your parent has the correct widgets:
        # - hdfStructureTableWidget should be a QTreeWidget
        # - hdfDataTableWidget should be a QTableWidget
        
        # Initialize HDF loader
        self.hdf_loader = HDFLoader(
            parent.hdfStructureTableWidget,  # Must be QTreeWidget
            parent.hdfDataTableWidget,       # Must be QTableWidget
            parent
        )
       
        # Connect button
        parent.loadHDFFileBtn.clicked.connect(self.hdf_loader.load_hdf_file)
        
        # Optional: Connect to file loaded signal
        self.hdf_loader.file_loaded.connect(self.on_hdf_file_loaded)
    
    def on_hdf_file_loaded(self, filename):
        print(f"HDF file loaded: {filename}")
        # You can emit your own signal here if needed
        # self.fileSelected.emit(filename, "hdf")
"""