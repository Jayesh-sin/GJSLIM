import sys
import h5py
import numpy as np
import pandas as pd
from PySide6.QtWidgets import (QApplication, QMainWindow, QVBoxLayout, QHBoxLayout, 
                               QWidget, QPushButton, QTableWidget, QTableWidgetItem, 
                               QFileDialog, QLabel, QComboBox, QMessageBox, QSplitter,
                               QTreeWidget, QTreeWidgetItem, QHeaderView)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont


class HDFViewer(QMainWindow):
    def __init__(self):
        super().__init__()
        self.hdf_file = None
        self.current_dataset = None
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle("HDF File Viewer")
        self.setGeometry(100, 100, 1200, 800)
        
        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout(central_widget)
        
        # Top controls
        controls_layout = QHBoxLayout()
        
        self.load_btn = QPushButton("Load HDF File")
        self.load_btn.clicked.connect(self.load_hdf_file)
        controls_layout.addWidget(self.load_btn)
        
        self.file_label = QLabel("No file loaded")
        self.file_label.setStyleSheet("color: gray; font-style: italic;")
        controls_layout.addWidget(self.file_label)
        
        controls_layout.addStretch()
        
        self.dataset_combo = QComboBox()
        self.dataset_combo.setMinimumWidth(200)
        self.dataset_combo.currentTextChanged.connect(self.load_dataset)
        controls_layout.addWidget(QLabel("Dataset:"))
        controls_layout.addWidget(self.dataset_combo)
        
        main_layout.addLayout(controls_layout)
        
        # Splitter for tree and table
        splitter = QSplitter(Qt.Horizontal)
        
        # Tree widget for HDF structure
        self.tree_widget = QTreeWidget()
        self.tree_widget.setHeaderLabel("HDF Structure")
        self.tree_widget.setMaximumWidth(300)
        self.tree_widget.itemClicked.connect(self.on_tree_item_clicked)
        splitter.addWidget(self.tree_widget)
        
        # Table widget
        self.table_widget = QTableWidget()
        self.table_widget.setSortingEnabled(True)
        self.table_widget.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)
        splitter.addWidget(self.table_widget)
        
        main_layout.addWidget(splitter)
        
        # Status bar
        self.status_label = QLabel("Ready")
        main_layout.addWidget(self.status_label)
        
        # Initially disable dataset combo
        self.dataset_combo.setEnabled(False)
    
    def load_hdf_file(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, 
            "Open HDF File", 
            "", 
            "HDF Files (*.hdf *.hdf5 *.h5);;All Files (*)"
        )
        
        if file_path:
            try:
                if self.hdf_file:
                    self.hdf_file.close()
                
                self.hdf_file = h5py.File(file_path, 'r')
                self.file_label.setText(f"File: {file_path.split('/')[-1]}")
                self.file_label.setStyleSheet("color: black;")
                
                # Populate tree and combo box
                self.populate_tree()
                self.populate_dataset_combo()
                
                self.dataset_combo.setEnabled(True)
                self.status_label.setText("HDF file loaded successfully")
                
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to load HDF file:\n{str(e)}")
                self.status_label.setText("Error loading file")
    
    def populate_tree(self):
        self.tree_widget.clear()
        if self.hdf_file:
            root = QTreeWidgetItem(self.tree_widget)
            root.setText(0, "Root")
            root.setExpanded(True)
            self._add_tree_items(self.hdf_file, root)
    
    def _add_tree_items(self, group, parent_item):
        for key in group.keys():
            item = QTreeWidgetItem(parent_item)
            item.setText(0, key)
            item.setData(0, Qt.UserRole, self._get_full_path(group, key))
            
            if isinstance(group[key], h5py.Group):
                item.setExpanded(True)
                self._add_tree_items(group[key], item)
            else:
                # It's a dataset
                dataset = group[key]
                item.setText(0, f"{key} {dataset.shape} {dataset.dtype}")
    
    def _get_full_path(self, group, key):
        return f"{group.name}/{key}" if group.name != "/" else f"/{key}"
    
    def populate_dataset_combo(self):
        self.dataset_combo.clear()
        if self.hdf_file:
            datasets = self._get_all_datasets(self.hdf_file)
            self.dataset_combo.addItems(datasets)
    
    def _get_all_datasets(self, group, prefix=""):
        datasets = []
        for key in group.keys():
            full_path = f"{prefix}/{key}" if prefix else key
            if isinstance(group[key], h5py.Dataset):
                datasets.append(full_path)
            elif isinstance(group[key], h5py.Group):
                datasets.extend(self._get_all_datasets(group[key], full_path))
        return datasets
    
    def on_tree_item_clicked(self, item):
        data_path = item.data(0, Qt.UserRole)
        if data_path and data_path in self.hdf_file:
            obj = self.hdf_file[data_path]
            if isinstance(obj, h5py.Dataset):
                self.dataset_combo.setCurrentText(data_path)
                self.load_dataset(data_path)
    
    def load_dataset(self, dataset_name):
        if not self.hdf_file or not dataset_name:
            return
        
        try:
            dataset = self.hdf_file[dataset_name]
            self.current_dataset = dataset
            
            # Get dataset info
            shape = dataset.shape
            dtype = dataset.dtype
            
            # Handle different dataset structures
            if len(shape) == 1:
                # 1D dataset
                data = dataset[:]
                self.display_1d_data(data, dataset_name)
            elif len(shape) == 2:
                # 2D dataset
                data = dataset[:]
                self.display_2d_data(data, dataset_name)
            else:
                # Multi-dimensional dataset - show first 2D slice
                if len(shape) > 2:
                    # Take first slice of higher dimensions
                    slice_indices = [0] * (len(shape) - 2) + [slice(None), slice(None)]
                    data = dataset[tuple(slice_indices)]
                    self.display_2d_data(data, f"{dataset_name} (slice)")
                else:
                    self.display_2d_data(dataset[:], dataset_name)
            
            self.status_label.setText(f"Dataset: {dataset_name}, Shape: {shape}, Type: {dtype}")
            
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to load dataset:\n{str(e)}")
            self.status_label.setText("Error loading dataset")
    
    def display_1d_data(self, data, dataset_name):
        # Convert 1D data to 2D for table display
        self.table_widget.setRowCount(len(data))
        self.table_widget.setColumnCount(2)
        self.table_widget.setHorizontalHeaderLabels(["Index", "Value"])
        
        for i, value in enumerate(data):
            self.table_widget.setItem(i, 0, QTableWidgetItem(str(i)))
            self.table_widget.setItem(i, 1, QTableWidgetItem(str(value)))
    
    def display_2d_data(self, data, dataset_name):
        rows, cols = data.shape
        
        # Limit display size for performance
        max_rows = 1000
        max_cols = 100
        
        display_rows = min(rows, max_rows)
        display_cols = min(cols, max_cols)
        
        self.table_widget.setRowCount(display_rows)
        self.table_widget.setColumnCount(display_cols)
        
        # Set headers
        col_headers = [f"Col {i}" for i in range(display_cols)]
        self.table_widget.setHorizontalHeaderLabels(col_headers)
        
        # Fill table
        for i in range(display_rows):
            for j in range(display_cols):
                value = data[i, j]
                # Handle different data types
                if isinstance(value, (np.floating, float)):
                    item_text = f"{value:.6g}"
                elif isinstance(value, bytes):
                    item_text = value.decode('utf-8', errors='replace')
                else:
                    item_text = str(value)
                
                item = QTableWidgetItem(item_text)
                self.table_widget.setItem(i, j, item)
        
        # Show warning if data was truncated
        if rows > max_rows or cols > max_cols:
            self.status_label.setText(
                f"Dataset: {dataset_name}, Shape: {data.shape}, "
                f"Showing: {display_rows}x{display_cols} (truncated for performance)"
            )
    
    def closeEvent(self, event):
        if self.hdf_file:
            self.hdf_file.close()
        event.accept()


def main():
    app = QApplication(sys.argv)
    
    # Set application style
    app.setStyle('Fusion')
    
    viewer = HDFViewer()
    viewer.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()