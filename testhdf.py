import h5py
import numpy as np
import tkinter as tk
from tkinter import filedialog

def explore_hdf_structure(file_path):
    """
    Explore and print the structure of an HDF5 file including groups, datasets, and attributes.
    
    Parameters:
    file_path (str): Path to the HDF5 file
    """
    def print_structure(name, obj):
        """Callback function to print information about each object in the HDF5 file"""
        indent = '    ' * name.count('/')
        
        if isinstance(obj, h5py.Dataset):
            # Print dataset information
            print(f"{indent}Dataset: {name}")
            print(f"{indent}    Shape: {obj.shape}")
            print(f"{indent}    Type: {obj.dtype}")
            
            # Print attributes if any
            if len(obj.attrs) > 0:
                print(f"{indent}    Attributes:")
                for key, value in obj.attrs.items():
                    print(f"{indent}        {key}: {value}")
                    
        elif isinstance(obj, h5py.Group):
            # Print group information
            print(f"{indent}Group: {name}")
            if len(obj.attrs) > 0:
                print(f"{indent}    Attributes:")
                for key, value in obj.attrs.items():
                    print(f"{indent}        {key}: {value}")

    try:
        with h5py.File(file_path, 'r') as f:
            print(f"\nFile: {file_path}")
            print("Structure:")
            # Visit each object in the file
            f.visititems(print_structure)
            
    except Exception as e:
        print(f"Error reading file: {e}")

def select_and_explore_file():
    # Create a root window but hide it
    root = tk.Tk()
    root.withdraw()

    # Open file dialog
    file_path = filedialog.askopenfilename(
        title="Select HDF5 File",
        filetypes=[
            ("HDF5 files", "*.h5;*.hdf5"),
            ("All files", "*.*")
        ]
    )
    
    if file_path:
        explore_hdf_structure(file_path)
    else:
        print("No file selected")

if __name__ == "__main__":
    select_and_explore_file()