import csv
import json
import h5py
import numpy as np
from PySide6.QtWidgets import (QApplication, QDialog, QVBoxLayout, QHBoxLayout, 
                              QLabel, QLineEdit, QPushButton, QRadioButton, 
                              QButtonGroup, QMessageBox, QGroupBox)
from PySide6.QtCore import Qt
import sys
import re
from datetime import datetime

class FileHeaderParser:
    """Parser for PERMAS result file headers"""
    
    def __init__(self):
        self.header_text = ""
    
    def extract_header_text(self, file_path):
        """Extract the raw header text from the file"""
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                lines = file.readlines()
            
            header_lines = []
            
            # Extract lines until we find the CSV data (lines with commas)
            for line in lines:
                # Stop when we encounter a line that looks like CSV data
                if ',' in line and not line.strip().startswith('-') and not line.strip().startswith('.'):
                    break
                header_lines.append(line.rstrip('\n\r'))
            
            # Join all header lines
            self.header_text = '\n'.join(header_lines)
            return self.header_text
            
        except Exception as e:
            print(f"Error extracting header: {e}")
            return "--------------------------------------------------------------------------------\nCSV to HDF5 Conversion\n--------------------------------------------------------------------------------"

class CSVToHDFDialog(QDialog):
    def __init__(self, csv_path, parent=None):
        super().__init__(parent)
        self.csv_path = csv_path
        self.component_name = ""
        self.situation = ""
        self.element_item_name = ""
        self.data_type = ""
        
        self.setup_ui()
        
    def setup_ui(self):
        self.setWindowTitle("CSV to HDF Configuration")
        self.setModal(True)
        self.resize(400, 300)
        
        layout = QVBoxLayout()
        
        # Component Name
        component_group = QGroupBox("Component Name")
        component_layout = QVBoxLayout()
        self.component_edit = QLineEdit()
        self.component_edit.setPlaceholderText("Enter component name (main group)")
        component_layout.addWidget(self.component_edit)
        component_group.setLayout(component_layout)
        layout.addWidget(component_group)
        
        # Situation
        situation_group = QGroupBox("Situation")
        situation_layout = QVBoxLayout()
        self.situation_edit = QLineEdit()
        self.situation_edit.setPlaceholderText("Enter situation name (subgroup)")
        situation_layout.addWidget(self.situation_edit)
        situation_group.setLayout(situation_layout)
        layout.addWidget(situation_group)
        
        # Data Type Selection
        data_type_group = QGroupBox("Data Type")
        data_type_layout = QVBoxLayout()
        
        self.data_type_group = QButtonGroup()
        self.result_radio = QRadioButton("Result")
        self.xy_data_radio = QRadioButton("XY Data")
        self.result_radio.setChecked(True)  # Default selection
        
        self.data_type_group.addButton(self.result_radio, 0)
        self.data_type_group.addButton(self.xy_data_radio, 1)
        
        data_type_layout.addWidget(self.result_radio)
        data_type_layout.addWidget(self.xy_data_radio)
        data_type_group.setLayout(data_type_layout)
        layout.addWidget(data_type_group)
        
        # Element Item Name
        element_group = QGroupBox("Element Item Name")
        element_layout = QVBoxLayout()
        self.element_edit = QLineEdit()
        self.element_edit.setPlaceholderText("Enter element item name (subgroup)")
        element_layout.addWidget(self.element_edit)
        element_group.setLayout(element_layout)
        layout.addWidget(element_group)
        
        # Buttons
        button_layout = QHBoxLayout()
        self.ok_button = QPushButton("OK")
        self.cancel_button = QPushButton("Cancel")
        
        self.ok_button.clicked.connect(self.accept)
        self.cancel_button.clicked.connect(self.reject)
        
        button_layout.addWidget(self.ok_button)
        button_layout.addWidget(self.cancel_button)
        layout.addLayout(button_layout)
        
        self.setLayout(layout)
    
    def accept(self):
        self.component_name = self.component_edit.text().strip()
        self.situation = self.situation_edit.text().strip()
        self.element_item_name = self.element_edit.text().strip()
        
        if not self.component_name or not self.situation or not self.element_item_name:
            QMessageBox.warning(self, "Warning", "Please fill in all fields!")
            return
        
        if self.result_radio.isChecked():
            self.data_type = "Result"
        else:
            self.data_type = "XY Data"
        
        super().accept()

class TransformationManager:
    def __init__(self):
        # Mapping of (input_format, output_format) → method
        self.dispatch_map = {
            ('CSV', 'JSON'): self.transform_csv_to_json,
            ('ODB', 'HDF'): self.transform_odb_to_hdf,
            ('CSV','HDF'): self.transform_csv_to_hdf,  
            # Add more as needed
        }
       
    def transform(self, input_format, output_format, input_path, output_path):
        key = (input_format, output_format)
        transform_func = self.dispatch_map.get(key)
        if not transform_func:
            raise ValueError(f"No transformer defined for {input_format} → {output_format}")
        transform_func(input_path, output_path)
    
    def transform_csv_to_json(self, input_path, output_path):
        with open(input_path, newline='') as csv_file:
            reader = csv.DictReader(csv_file)
            data = list(reader)
        with open(output_path, 'w') as json_file:
            json.dump(data, json_file, indent=4)
    
    def transform_odb_to_hdf(self, input_path, output_path):
        # Simulated logic — replace with real processing
        with open(output_path, 'w') as f:
            f.write(f"Converted from ODB at {input_path}")
   
    def transform_csv_to_hdf(self, input_path, output_path):
        # Initialize QApplication if it doesn't exist
        app = QApplication.instance()
        if app is None:
            app = QApplication(sys.argv)
        
        # Initialize header parser
        header_parser = FileHeaderParser()
        
        # Try to extract header text from the file
        header_text = header_parser.extract_header_text(input_path)
        
        # Show configuration dialog
        dialog = CSVToHDFDialog(input_path)
        if dialog.exec() != QDialog.Accepted:
            print("Transformation cancelled by user")
            return
        
        # Read CSV data (skip header lines if they exist)
        try:
            with open(input_path, 'r', newline='') as file:
                lines = file.readlines()
            
            # Find where the actual CSV data starts (after the header)
            csv_start_line = 0
            for i, line in enumerate(lines):
                # Look for a line that looks like CSV (contains commas and not just dashes/dots)
                if ',' in line and not line.strip().startswith('-') and not line.strip().startswith('.'):
                    csv_start_line = i
                    break
            
            # Read CSV data starting from the identified line
            csv_lines = lines[csv_start_line:]
            
            # Parse CSV data
            reader = csv.reader(csv_lines)
            headers = next(reader)  # Read header row
            data = list(reader)     # Read all data rows
            
        except Exception as e:
            print(f"Error reading CSV file: {e}")
            return
        
        # Convert data to numpy arrays
        try:
            data_array = np.array(data, dtype=float)
        except ValueError:
            # Handle mixed data types
            data_array = []
            for row in data:
                converted_row = []
                for cell in row:
                    try:
                        converted_row.append(float(cell))
                    except ValueError:
                        converted_row.append(str(cell))
                data_array.append(converted_row)
            data_array = np.array(data_array, dtype=object)
        
        # Create HDF5 file
        try:
            with h5py.File(output_path, 'w') as hdf_file:
                # Create .File Header dataset at root level with raw header text
                hdf_file.create_dataset('.File Header', data=header_text.encode('utf-8'))
                
                # Create main group (Component)
                component_group = hdf_file.create_group(dialog.component_name)
                
                # Create subgroup (Situation)
                situation_group = component_group.create_group(dialog.situation)
                
                if dialog.data_type == "Result":
                    # Create item subgroup
                    item_group = situation_group.create_group(dialog.element_item_name)
                    
                    # Create .RowDes dataset (data from first column of CSV)
                    if len(data_array.shape) > 1:
                        row_data = data_array[:, 0]  # First column data
                    else:
                        row_data = [data_array[0]] if len(data_array) > 0 else []
                    
                    item_group.create_dataset('.RowDes', data=row_data)
                    
                    # Create Column datasets for each column (starting from column 2)
                    for i, header in enumerate(headers):
                        if i == 0:
                            continue  # Skip first column as it's used for .RowDes
                        
                        column_name = f"Column{i}"
                        if len(data_array.shape) > 1:
                            column_data = data_array[:, i]
                        else:
                            column_data = [data_array[i]] if i < len(data_array) else []
                        
                        item_group.create_dataset(column_name, data=column_data)
                
                elif dialog.data_type == "XY Data":
                    # Create item subgroup
                    item_group = situation_group.create_group(dialog.element_item_name)
                    
                    # Create XYDATA TYPE subgroup
                    xy_group = item_group.create_group("XYDATA TYPE = DISP")
                    
                    # Create .Abscissae dataset (first column)
                    if len(data_array.shape) > 1:
                        abscissae_data = data_array[:, 0]
                    else:
                        abscissae_data = [data_array[0]] if len(data_array) > 0 else []
                    
                    xy_group.create_dataset('.Abscissae', data=abscissae_data)
                    
                    # Create .Label dataset (names of columns 2, 3, 4, 5...)
                    labels = headers[1:] if len(headers) > 1 else []
                    if labels:
                        # Convert strings to bytes for HDF5 compatibility
                        labels_bytes = [label.encode('utf-8') for label in labels]
                        xy_group.create_dataset('.Label', data=labels_bytes)
                    
                    # Create Curve datasets for each column (excluding first column)
                    for i in range(1, len(headers)):
                        curve_name = f"Curve{i}"
                        if len(data_array.shape) > 1 and i < data_array.shape[1]:
                            curve_data = data_array[:, i]
                        else:
                            curve_data = []
                        
                        xy_group.create_dataset(curve_name, data=curve_data)
            
            print(f"Successfully converted {input_path} to {output_path}")
            
        except Exception as e:
            print(f"Error creating HDF5 file: {e}")

# Example usage and test
if __name__ == "__main__":
    # Create test CSV file
    test_csv_path = "test_data.csv"
    with open(test_csv_path, 'w', newline='') as csvfile:
        writer = csv.writer(csvfile)
        writer.writerow(['Time', 'Force', 'Displacement', 'Velocity'])
        for i in range(10):
            writer.writerow([i*0.1, i*10.5, i*2.3, i*1.8])
    
    # Test the transformation
    app = QApplication(sys.argv)
    
    manager = TransformationManager()
    try:
        manager.transform('CSV', 'HDF', test_csv_path, 'output.h5')
        print("Transformation completed successfully!")
    except Exception as e:
        print(f"Error during transformation: {e}")
    
    # Keep the application running to show any dialogs
    if not app.exec():
        sys.exit(0)