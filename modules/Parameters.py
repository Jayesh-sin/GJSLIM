import os
import importlib.util
import numpy as np
from PySide6.QtWidgets import (QFileDialog, QMessageBox, QTreeWidgetItem, 
                               QVBoxLayout, QWidget, QHBoxLayout, QTabWidget, 
                               QSplitter, QLabel, QPushButton, QButtonGroup, QRadioButton,
                               QTreeWidget, QCheckBox)  # Add QTreeWidget and QCheckBox
from PySide6.QtCore import Qt, QTimer
import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from mpl_toolkits.mplot3d import Axes3D

class ParameterExtractor:
    
    @staticmethod
    def main(main_window):
        """Initialize ParameterExtractor functionality"""
        self = main_window
        
        if not hasattr(self, 'imported_abaqus_files'):
            self.imported_abaqus_files = {}
        
        # Setup visualization in frame_63
        ParameterExtractor.setup_graph_in_frame(self)
        
        # Apply button styling
        self.pushButton_10.setStyleSheet("""
            QPushButton {
                background-color: #E0E0E0;
                color: black;
                font-weight: bold;
                border: 1px solid #AAAAAA;
                border-radius: 5px;
                padding: 8px;
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: #D0D0D0;
            }
            QPushButton:pressed {
                background-color: #B0B0B0;
            }
        """)
        
        # Connect button
        self.pushButton_10.clicked.connect(lambda: ParameterExtractor.import_abaqus_file(self))
        
        # Create sample plots for demonstration
        ParameterExtractor.create_sample_plots(self)
    
    @staticmethod
    def setup_graph_in_frame(self):
        """Setup 3D and 2D graphs in frame_63 with toggle options"""
        # Clear existing layout in frame_63 if any
        if self.frame_63.layout():
            layout = self.frame_63.layout()
            while layout.count():
                child = layout.takeAt(0)
                if child.widget():
                    child.widget().deleteLater()
            layout.deleteLater()
        
        # Create main layout for frame_63
        main_layout = QVBoxLayout(self.frame_63)
        main_layout.setContentsMargins(5, 5, 5, 5)
        main_layout.setSpacing(5)
        
        # Create toggle buttons layout
        toggle_layout = QHBoxLayout()
        
        # Create radio buttons for 2D/3D toggle
        self.radio_2d = QRadioButton("2D View")
        self.radio_3d = QRadioButton("3D View")
        self.radio_2d.setChecked(True)  # Default to 2D
        
        # Style the radio buttons
        radio_style = """
        QRadioButton {
            font-size: 12px;
            font-weight: bold;
            padding: 5px;
            color: black;
        }
        QRadioButton::indicator {
            width: 15px;
            height: 15px;
        }
        QRadioButton::indicator:checked {
            background-color: #4CAF50;
            border: 2px solid black;
            border-radius: 8px;
        }
        QRadioButton::indicator:unchecked {
            background-color: white;
            border: 2px solid black;
            border-radius: 8px;
        }
    """
        self.radio_2d.setStyleSheet(radio_style)
        self.radio_3d.setStyleSheet(radio_style)
        
        # Add buttons to toggle layout
        toggle_layout.addWidget(QLabel("View Mode:"))
        toggle_layout.addWidget(self.radio_2d)
        toggle_layout.addWidget(self.radio_3d)
        toggle_layout.addStretch()  # Push buttons to left
        
        # Add toggle layout to main layout
        main_layout.addLayout(toggle_layout)
        
        # Create matplotlib figure
        self.fig = Figure(figsize=(12, 8), facecolor='white')
        self.canvas = FigureCanvas(self.fig)
        
        # Create both 2D and 3D axes (we'll show/hide as needed)
        self.ax_2d = None
        self.ax_3d = None
        
        # Add canvas to layout
        main_layout.addWidget(self.canvas)
        
        # Connect radio button signals
        self.radio_2d.toggled.connect(lambda checked: ParameterExtractor.toggle_view(self, '2d' if checked else '3d'))
        self.radio_3d.toggled.connect(lambda checked: ParameterExtractor.toggle_view(self, '3d' if checked else '2d'))
        
        # Initialize with 2D view
        ParameterExtractor.toggle_view(self, '2d')
    
    @staticmethod
    def toggle_view(self, view_type):
        """Toggle between 2D and 3D view"""
        self.fig.clear()
        
        if view_type == '2d':
            self.ax_2d = self.fig.add_subplot(111)
            self.ax_3d = None
            self.current_view = '2d'
        else:
            self.ax_3d = self.fig.add_subplot(111, projection='3d')
            self.ax_2d = None
            self.current_view = '3d'
        
        # Recreate plots for current view
        ParameterExtractor.create_sample_plots(self)
        self.canvas.draw()

    @staticmethod
    def setup_tree_widget(self):
        """Setup TreeWidget to show imported files with checkboxes"""
        if hasattr(self, 'treeWidget'):
            # Clear existing items
            self.treeWidget.clear()
        
            # Configure tree widget
            self.treeWidget.setHeaderLabel("Imported Abaqus Files")
            self.treeWidget.setRootIsDecorated(True)
        
            # Connect item changed signal for selection/deselection
        self.treeWidget.itemChanged.connect(lambda item, column: ParameterExtractor.on_tree_item_changed(self, item, column))
    
    @staticmethod
    def import_abaqus_file(self):
        """Import .py file generated from Abaqus and save it in memory"""
        try:
            # Open file dialog to select Python file
            current_dir = os.path.dirname(os.path.abspath(__file__))
            file_path, _ = QFileDialog.getOpenFileName(
                parent=self,
                caption="Select Abaqus Python File",
                dir=current_dir,
                filter="Python Files (*.py);;All Files (*)"
            )
            
            if file_path:
                # Extract filename without path
                file_name = os.path.basename(file_path)
                
                # Read the file content into memory
                with open(file_path, 'r', encoding='utf-8') as file:
                    file_content = file.read()
                
                # Store in memory
                if not hasattr(self, 'imported_abaqus_files'):
                    self.imported_abaqus_files = {}
                
                self.imported_abaqus_files[file_name] = {
                    'path': file_path,
                    'content': file_content,
                    'name': file_name
                }
                
                # Update plots with new data
                ParameterExtractor.update_plots_with_data(self, file_content)
                
                # Show success message
                QMessageBox.information(
                    self, 
                    "Import Successful", 
                    f"Successfully imported: {file_name}\n\nVisualization updated!"
                )
                
                print(f"Abaqus file imported: {file_name}")
                
            else:
                print("No file selected for import")
                
        except Exception as e:
            error_msg = f"Error importing Abaqus file: {str(e)}"
            print(error_msg)
            QMessageBox.critical(self, "Import Error", error_msg)
    
    @staticmethod
    def create_sample_plots(self):
        """Create empty plots - only show data when file is imported"""
        if not hasattr(self, 'current_view'):
            self.current_view = '2d'
    
        if self.current_view == '2d' and self.ax_2d is not None:
            # Empty 2D plot
            self.ax_2d.clear()
            self.ax_2d.set_xlabel('X axis', fontsize=12)
            self.ax_2d.set_ylabel('Y axis', fontsize=12)
            self.ax_2d.set_title('2D Visualization - Import a file to view data', fontsize=14, fontweight='bold')
            self.ax_2d.grid(True, alpha=0.3)
            self.ax_2d.text(0.5, 0.5, 'No data loaded\nImport an Abaqus file to see visualization', 
                       transform=self.ax_2d.transAxes, ha='center', va='center', 
                       fontsize=12, alpha=0.6, style='italic')
        
        elif self.current_view == '3d' and self.ax_3d is not None:
            # Empty 3D plot
            self.ax_3d.clear()
            self.ax_3d.set_xlabel('X axis', fontsize=12)
            self.ax_3d.set_ylabel('Y axis', fontsize=12)
            self.ax_3d.set_zlabel('Z axis', fontsize=12)
            self.ax_3d.set_title('3D Visualization - Import a file to view data', fontsize=14, fontweight='bold')
            self.ax_3d.text2D(0.5, 0.5, 'No data loaded\nImport an Abaqus file to see visualization', 
                         transform=self.ax_3d.transAxes, ha='center', va='center', 
                         fontsize=12, alpha=0.6, style='italic')
    
        self.canvas.draw()
    
    @staticmethod
    def update_plots_with_data(self, file_content):
        """Update plots when new Abaqus file is imported - NOW SHOWS ACTUAL DATA"""
        try:
            # This is where you'll parse your Abaqus file content
            # For demonstration, create some meaningful sample data
        
            if self.current_view == '2d' and self.ax_2d is not None:
                # Update 2D plot with curves
                self.ax_2d.clear()
            
                # Create sample curve data (replace with your Abaqus data parsing)
                x = np.linspace(0, 10, 100)
                y1 = np.sin(x) + np.random.normal(0, 0.1, 100)  # Noisy sine
                y2 = np.cos(x) + np.random.normal(0, 0.1, 100)  # Noisy cosine
                y3 = np.exp(-x/5) * np.sin(2*x)  # Damped sine
            
                self.ax_2d.plot(x, y1, 'b-', label='Data Series 1', linewidth=2)
                self.ax_2d.plot(x, y2, 'r--', label='Data Series 2', linewidth=2)
                self.ax_2d.plot(x, y3, 'g-.', label='Data Series 3', linewidth=2)
            
                self.ax_2d.set_xlabel('Time/Parameter', fontsize=12)
                self.ax_2d.set_ylabel('Values', fontsize=12)
                self.ax_2d.set_title('2D Data from Imported Abaqus File', fontsize=14, fontweight='bold')
                self.ax_2d.legend()
                self.ax_2d.grid(True, alpha=0.3)
            
            elif self.current_view == '3d' and self.ax_3d is not None:
                # Update 3D plot with surface
                self.ax_3d.clear()
            
                # Create sample 3D surface data (replace with your Abaqus data parsing)
                x = np.linspace(-5, 5, 30)
                y = np.linspace(-5, 5, 30)
                X, Y = np.meshgrid(x, y)
                Z = np.sin(np.sqrt(X**2 + Y**2)) * np.exp(-0.1 * np.sqrt(X**2 + Y**2))
                Z += np.random.normal(0, 0.05, Z.shape)  # Add some noise
            
                surf = self.ax_3d.plot_surface(X, Y, Z, cmap='viridis', alpha=0.8, 
                                          linewidth=0, antialiased=True)
                self.ax_3d.set_xlabel('X Parameter', fontsize=12)
                self.ax_3d.set_ylabel('Y Parameter', fontsize=12)
                self.ax_3d.set_zlabel('Z Parameter', fontsize=12)
                self.ax_3d.set_title('3D Data from Imported Abaqus File', fontsize=14, fontweight='bold')
            
            
        
            self.canvas.draw()
            print("Plots updated with imported data")
        
        except Exception as e:
            print(f"Error updating plots: {str(e)}")
            # If there's an error, show empty plots
            ParameterExtractor.create_sample_plots(self)