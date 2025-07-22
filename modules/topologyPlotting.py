import os
import h5py
import pandas as pd
import numpy as np
import matplotlib
from PySide6.QtWidgets import (
    QFileDialog, QTreeWidgetItem, QVBoxLayout, QMessageBox, QHBoxLayout,
    QLabel, QComboBox, QPushButton
)

from PySide6.QtCore import Qt
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from scipy.interpolate import griddata, RBFInterpolator
import pandas as pd
import matplotlib
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
import numpy as np

# ---- Graph Canvas ----
class GraphCanvas(FigureCanvas):
    def __init__(self, parent=None, width=10, height=10, dpi=100):
        self.fig = Figure(figsize=(width, height), dpi=dpi)
        self.fig.patch.set_facecolor('white')
        super().__init__(self.fig)
        self.setParent(parent)
        
        # Initialize with 3D axes
        self.ax = self.fig.add_subplot(111, projection='3d')
        self.ax.set_facecolor('white')
        self.ax.tick_params(colors='black', labelsize=10)
        self.ax.xaxis.label.set_color('black')
        self.ax.yaxis.label.set_color('black')
        self.ax.zaxis.label.set_color('black')
        self.ax.grid(True, alpha=0.3)
        
        # Store current view mode
        self.is_3d = True
        # Add this line at the end of __init__
        self.mpl_connect('button_press_event', self.on_point_click)

        # Store point data for click detection
        self.point_data = {}  # Will store {file_name: {'points': scatter_object, 'data': dataframe}}

    def on_point_click(self, event):
        """Handle mouse clicks on plot points"""
        if event.inaxes != self.ax:
            return
    
        # Only handle clicks when we have point data
        if not hasattr(self, 'point_data') or not self.point_data:
            return
    
        # Find closest point
        min_distance = float('inf')
        closest_info = None

        for file_name, data_info in self.point_data.items():
            if 'df' in data_info:
                df = data_info['df']
                for idx, row in df.iterrows():
                    if self.is_3d:
                        # 3D distance calculation
                        # Get 3D coordinates from event (this is trickier in 3D)
                        if hasattr(event, 'xdata') and hasattr(event, 'ydata'):
                            # For 3D plots, we need to use a different approach
                            # Get the actual 3D coordinates of the data points
                            x_key = data_info.get('x_key', 'CGx')
                            y_key = data_info.get('y_key', 'CGy')
                            z_key = data_info.get('z_key', 'CGz')
                        
                            # Map the keys to actual dataframe columns
                            if x_key == 'Iteration':
                                x_key = 'Task Loop'
                            if y_key == 'Iteration':
                                y_key = 'Task Loop'
                            if z_key == 'Iteration':
                                z_key = 'Task Loop'
                        
                            point_x = row[x_key]
                            point_y = row[y_key]
                            point_z = row[z_key] if z_key in df.columns else 0
                        
                            # For 3D, we'll use a simpler approach - check if click is within bounds
                            # and use 2D projection distance as approximation
                            if event.xdata is not None and event.ydata is not None:
                                # Project 3D point to 2D screen coordinates
                                # This is an approximation - matplotlib handles the 3D->2D projection internally
                                distance_2d = np.sqrt((event.xdata - point_x)**2 + (event.ydata - point_y)**2)
                            
                                if distance_2d < min_distance:
                                    min_distance = distance_2d
                                    closest_info = {
                                        'file': file_name,
                                        'iteration': row['Task Loop'],
                                        'cgx': row['CGx'],
                                        'cgy': row['CGy'],
                                        'cgz': row['CGz'],
                                        'distance': distance_2d
                                    }
                    else:
                        # 2D distance calculation
                        click_x, click_y = event.xdata, event.ydata
                        if click_x is None or click_y is None:
                            continue
                        
                        x_key = data_info.get('x_key', 'CGx')
                        y_key = data_info.get('y_key', 'CGy')
                    
                        # Map the keys to actual dataframe columns
                        if x_key == 'Iteration':
                            x_key = 'Task Loop'
                        if y_key == 'Iteration':
                            y_key = 'Task Loop'
                    
                        point_x = row[x_key]
                        point_y = row[y_key]
                        distance = np.sqrt((click_x - point_x)**2 + (click_y - point_y)**2)

                        if distance < min_distance:
                            min_distance = distance
                            closest_info = {
                                'file': file_name,
                                'iteration': row['Task Loop'],
                                'cgx': row['CGx'],
                                'cgy': row['CGy'],
                                'cgz': row['CGz'],
                                'distance': distance
                            }
    
        # Show info if point is close enough (adjust threshold as needed)
        threshold = 5.0 if self.is_3d else 1.0  # Larger threshold for 3D
        if closest_info and min_distance < threshold:
            self.show_point_info(closest_info)

    def show_point_info(self, info):
        """Display point information"""
        from PySide6.QtWidgets import QMessageBox
        msg = QMessageBox()
        msg.setWindowTitle("Point Information")
        msg.setText(f"File: {info['file']}\n"
               f"Iteration Number: {info['iteration']}\n"
               f"CGx: {info['cgx']:.6f}\n"
               f"CGy: {info['cgy']:.6f}\n"
               f"CGz: {info['cgz']:.6f}")
        msg.exec()
        

    def switch_to_3d(self):
        """Switch to 3D view"""
        if not self.is_3d:
            self.fig.clear()  # Clear everything completely
            self.ax = self.fig.add_subplot(111, projection='3d')
            self.ax.set_facecolor('white')
            self.ax.tick_params(colors='black', labelsize=10)
            self.ax.xaxis.label.set_color('black')
            self.ax.yaxis.label.set_color('black')
            self.ax.zaxis.label.set_color('black')
            self.ax.grid(True, alpha=0.3)
            self.is_3d = True
            self.draw()

    def switch_to_2d(self):
        """Switch to 2D view"""
        if self.is_3d:
            self.fig.clear()
            self.ax = self.fig.add_subplot(111)
            self.ax.set_facecolor('white')
            self.ax.tick_params(colors='black', labelsize=10)
            for spine in self.ax.spines.values():
                spine.set_color('black')
            self.ax.xaxis.label.set_color('black')
            self.ax.yaxis.label.set_color('black')
            self.ax.grid(True, alpha=0.3)
            self.is_3d = False
            self.draw()

    from mpl_toolkits.mplot3d import proj3d

    def plot_multiple_lines_3d(self, datasets, x_key, y_key, z_key=None):
        self.switch_to_3d()
        self.ax.clear()

        default_color = 'Red'

        for label, data in datasets.items():
            if len(data) >= 2:
                x, y = data[0], data[1]
                z = data[2] if len(data) > 2 and data[2] is not None else np.zeros_like(x)

                # Scatter and line
                scatter = self.ax.scatter(x, y, z, c=default_color, s=50, alpha=0.7, label=label, picker=True)
                self.ax.plot(x, y, z, color=default_color, alpha=0.3, linewidth=1)

                # Annotate each point with iteration number - FIXED VERSION
                if label in self.point_data and 'df' in self.point_data[label]:
                    df = self.point_data[label]['df']
                    for idx, row in df.iterrows():
                        try:
                            # Get the actual coordinate values directly from the plotted data
                            # This ensures we use the same values that were plotted
                            if idx < len(x):  # Safety check
                                x_val = x[idx]
                                y_val = y[idx] 
                                z_val = z[idx]
                            else:
                                # Fallback to dataframe values if index mismatch
                                x_val = row['CGx']
                                y_val = row['CGy']
                                z_val = row['CGz']
                
                            # Handle both possible column names for iteration
                            if 'Iteration Number' in df.columns:
                                iter_label = str(int(row['Iteration Number']))
                            elif 'Task Loop' in df.columns:
                                iter_label = str(int(row['Task Loop']))
                            else:
                                iter_label = str(idx)  # fallback to index

                            # Calculate a small offset for better visibility
                            # Use a percentage of the data range for consistent offset
                            x_range = max(x) - min(x) if len(x) > 1 else 1
                            y_range = max(y) - min(y) if len(y) > 1 else 1
                            z_range = max(z) - min(z) if len(z) > 1 else 1
                        
                            # Small offset (2% of range)
                            offset_factor = 0.02
                            x_offset = x_range * offset_factor
                            y_offset = y_range * offset_factor
                            z_offset = z_range * offset_factor

                            # Apply the annotation at the exact point location with small offset
                            self.ax.text(x_val + x_offset, 
                                   y_val + y_offset, 
                                   z_val + z_offset,
                                   iter_label,
                                   fontsize=8,
                                   color='black',
                                   zorder=10,
                                   bbox=dict(facecolor='white', 
                                           edgecolor='black', 
                                           alpha=0.8, 
                                           boxstyle='round,pad=0.2'))
                        except Exception as e:
                            print(f"Annotation error for point {idx}: {e}")
                            continue

        title = f"{y_key} vs {x_key}" + (f" vs {z_key}" if z_key else "")
        self.ax.set_title(title, fontsize=14, color='black', fontweight='bold')
        self.ax.set_xlabel(x_key, color='black', fontsize=12, fontweight='bold')
        self.ax.set_ylabel(y_key, color='black', fontsize=12, fontweight='bold')
        self.ax.set_zlabel(z_key if z_key else 'Index', color='black', fontsize=12, fontweight='bold')
        self.ax.grid(True, alpha=0.3)
        self.draw()



    def plot_multiple_lines_2d(self, datasets, x_key, y_key, z_key=None):
        """Plot multiple lines in 2D space with Y on left axis and Z on right axis"""
        self.switch_to_2d()
    
        # Clear the figure completely and recreate axes
        self.fig.clear()
        self.ax = self.fig.add_subplot(111)
        self.ax.set_facecolor('white')
        self.ax.tick_params(colors='black', labelsize=10)
        for spine in self.ax.spines.values():
            spine.set_color('black')
        self.ax.xaxis.label.set_color('black')
        self.ax.yaxis.label.set_color('black')
        self.ax.grid(True, alpha=0.3)
    
        colors = ['blue', 'red', 'green', 'orange', 'purple', 'brown', 'pink', 'gray', 'olive', 'cyan']

        # Left Y-axis - X vs Y (from Y combo box)
        for i, (label, data) in enumerate(datasets.items()):
            x, y = data[0], data[1]
            color = colors[i % len(colors)]
            self.ax.plot(x, y, marker='o', markersize=3, linestyle='-', 
                        label=f"{label} ({y_key})", color=color, linewidth=2)

        self.ax.set_ylabel(y_key, color='black', fontsize=12, fontweight='bold')
        self.ax.tick_params(axis='y', colors='black')

        # Right Z-axis - X vs Z (from Z combo box) - only if Z is selected
        if z_key and z_key != "None":
            ax2 = self.ax.twinx()
            for i, (label, data) in enumerate(datasets.items()):
                if len(data) > 2 and data[2] is not None:
                    x, z = data[0], data[2]
                    color = colors[(i + len(datasets)) % len(colors)]  # Different colors for Z curves
                    ax2.plot(x, z, marker='s', markersize=3, linestyle='--', 
                            label=f"{label} ({z_key})", color=color, linewidth=2)
    
            ax2.set_ylabel(z_key, color='black', fontsize=12, fontweight='bold')
            ax2.tick_params(axis='y', colors='black')
    
            # Combine legends from both axes
            lines1, labels1 = self.ax.get_legend_handles_labels()
            lines2, labels2 = ax2.get_legend_handles_labels()
            self.ax.legend(lines1 + lines2, labels1 + labels2, fontsize=10, loc='upper left')
        
            title = f"{y_key} (L) & {z_key} (R) vs {x_key}"
        else:
            # No Z selected - only Y axis
            self.ax.legend(fontsize=10)
            title = f"{y_key} vs {x_key}"

        self.ax.set_title(title, fontsize=14, color='black', fontweight='bold')
        self.ax.set_xlabel(x_key, color='black', fontsize=12, fontweight='bold')
        self.ax.grid(True, alpha=0.3)
        self.draw()

    def _smooth_surface_data(self, X, Y, Z, factor=2):
        """Smooth and interpolate surface data for better visualization"""
        from scipy.interpolate import RectBivariateSpline
    
        try:
            # Create higher resolution grid
            x_min, x_max = X.min(), X.max()
            y_min, y_max = Y.min(), Y.max()
        
            # Create finer grid
            x_smooth = np.linspace(x_min, x_max, X.shape[1] * factor)
            y_smooth = np.linspace(y_min, y_max, Y.shape[0] * factor)
            X_smooth, Y_smooth = np.meshgrid(x_smooth, y_smooth)
        
            # Interpolate Z values
            x_orig = X[0, :]
            y_orig = Y[:, 0]
        
            spline = RectBivariateSpline(y_orig, x_orig, Z, kx=3, ky=3, s=0)
            Z_smooth = spline(y_smooth, x_smooth)
        
            return X_smooth, Y_smooth, Z_smooth
        except:
            # If smoothing fails, return original data
            return X, Y, Z
    
    

    def plot_surface_3d(self, x_data, y_data, z_data, title="3D Surface", x_label="X", y_label="Y", z_label="Z"):
        """Plot 3D surface with support for both gridded and scattered data"""
        print(f"🔧 plot_surface_3d called with data shapes: X={x_data.shape}, Y={y_data.shape}, Z={z_data.shape}")
    
        self.switch_to_3d()
        self.ax.clear()

        try:
            # Case 1: Data is already in grid format (2D arrays)
            if x_data.ndim == 2 and y_data.ndim == 2 and z_data.ndim == 2:
                print("📊 Using gridded data for surface")
                surface = self.ax.plot_surface(
                    x_data, y_data, z_data,
                    cmap='viridis',
                    linewidth=0,
                    antialiased=True,
                    alpha=0.9
                )
    
            # Case 2: Data is scattered (1D arrays) - MOST COMMON FOR CSV
            elif x_data.ndim == 1 and y_data.ndim == 1 and z_data.ndim == 1:
                print("📈 Using scattered data, creating interpolated surface")
            
                # Remove any NaN values
                mask = ~(np.isnan(x_data) | np.isnan(y_data) | np.isnan(z_data))
                x_clean = x_data[mask]
                y_clean = y_data[mask]
                z_clean = z_data[mask]
            
                print(f"Data after NaN removal: {len(x_clean)} points")
            
                if len(x_clean) < 4:
                    raise ValueError("Not enough valid data points for surface interpolation")

                # Create a higher resolution grid for interpolation
                grid_resolution = 50  # Adjust as needed
                grid_x, grid_y = np.mgrid[
                    x_clean.min():x_clean.max():complex(grid_resolution),
                    y_clean.min():y_clean.max():complex(grid_resolution)
                ]

                print(f"Creating {grid_resolution}x{grid_resolution} interpolation grid")

                # Try different interpolation methods
                try:
                    # Method 1: cubic interpolation (best quality)
                    grid_z = griddata(
                        points=(x_clean, y_clean),
                        values=z_clean,
                        xi=(grid_x, grid_y),
                        method='cubic',
                        fill_value=np.nanmean(z_clean)
                    )
                    print("✓ Using cubic interpolation")
                except:
                    try:
                        # Method 2: linear interpolation (fallback)
                        grid_z = griddata(
                            points=(x_clean, y_clean),
                            values=z_clean,
                            xi=(grid_x, grid_y),
                            method='linear',
                            fill_value=np.nanmean(z_clean)
                        )
                        print("✓ Using linear interpolation")
                    except:
                        # Method 3: nearest neighbor (last resort)
                        grid_z = griddata(
                            points=(x_clean, y_clean),
                            values=z_clean,
                            xi=(grid_x, grid_y),
                            method='nearest'
                        )
                        print("✓ Using nearest neighbor interpolation")

                # Handle remaining NaNs
                grid_z = np.nan_to_num(grid_z, nan=np.nanmean(z_clean))

                # Create the surface
                surface = self.ax.plot_surface(
                    grid_x, grid_y, grid_z,
                    cmap='viridis',
                    linewidth=0,
                    antialiased=True,
                    alpha=0.9
                )
            
                # Optionally overlay the original data points
                self.ax.scatter(x_clean, y_clean, z_clean, 
                          c='red', s=20, alpha=0.8, label='Data Points')
    
            else:
                raise ValueError(f"Incompatible data shapes: X={x_data.shape}, Y={y_data.shape}, Z={z_data.shape}")


            # Common plot settings
            self.ax.set_title(title, fontsize=14, color='black', fontweight='bold')
            self.ax.set_xlabel(x_label, color='black', fontsize=12, fontweight='bold')
            self.ax.set_ylabel(y_label, color='black', fontsize=12, fontweight='bold')
            self.ax.set_zlabel(z_label, color='black', fontsize=12, fontweight='bold')
            self.ax.grid(True, alpha=0.3)
        
            print("✅ Surface plot created successfully!")
            self.draw()

        except Exception as e:
            print(f"❌ Surface plot failed with error: {e}")
            import traceback
            traceback.print_exc()
        
            # Fallback: 3D scatter plot with better error message
            try:
                self.ax.scatter(x_data, y_data, z_data, c=z_data, cmap='viridis', s=50, alpha=0.7)
                self.ax.set_title(f"{title} (Scatter - Surface Failed)", fontsize=14, color='black', fontweight='bold')
                self.ax.set_xlabel(x_label, color='black', fontsize=12, fontweight='bold')
                self.ax.set_ylabel(y_label, color='black', fontsize=12, fontweight='bold')
                self.ax.set_zlabel(z_label, color='black', fontsize=12, fontweight='bold')
                self.ax.grid(True, alpha=0.3)
                print("✓ Fallback scatter plot created")
                self.draw()
            except Exception as e2:
                print(f"❌ Even scatter plot failed: {e2}")
                QMessageBox.critical(None, "Plot Error", 
                    f"Failed to create both surface and scatter plots:\nSurface error: {e}\nScatter error: {e2}")


# ---- Topology Plotting Integration ----
class TopologyPlotting:
    # Enhanced column name mapping
    FRIENDLY_NAME_MAP = {
    # Add your new mappings here with the full prefix names
    "MOUNTING/TOPO/XYDATA TYPE =CHIS_.Abiscissae": "Iterations",
    "MOUNTING/TOPO/XYDATA TYPE=CHIS/Curve2": "WEIG",
    "MOUNTING/TOPO/XYDATA TYPE =MHIS_Curve2": "Max. Constraint",
    "MOUNTING/TOPO/XYDATA TYPE =MHISCurve3": "DFLT_WEIGHT", 
    "MOUNTING/TOPO/XYDATA TYPE =OHIS.Curve1": "Compliance",
    "MOUNTING/TOPO/XYDATA TYPE =RHIS_Curve1": "RHIS_DFLT_WEIGHT",
    }

    # Reverse mapping
    REVERSE_NAME_MAP = {v: k for k, v in FRIENDLY_NAME_MAP.items()}
    @staticmethod
    def get_friendly_name(column_name):
        """Convert internal column name to user-friendly display name"""
        return TopologyPlotting.FRIENDLY_NAME_MAP.get(column_name, column_name)
    
    @staticmethod
    def get_internal_name(friendly_name):
        """Convert friendly display name back to internal column name"""
        return TopologyPlotting.REVERSE_NAME_MAP.get(friendly_name, friendly_name)

    @staticmethod
    def main(main_window):
        self = main_window

        # Initialize tree view
        self.TopoPlotTreeView.setHeaderLabels(['Files and Data'])
        self.TopoPlotTreeView.setColumnWidth(0, 250)
        self.TopoPlotTreeView.setSelectionMode(self.TopoPlotTreeView.SelectionMode.MultiSelection)
        # Reduce row height and padding via stylesheet
        self.TopoPlotTreeView.setStyleSheet("""
            QTreeWidget::item {
                padding: 2px 4px;
                margin: 0px;
                height: 16px;
            }
            QTreeView::branch {
                padding: 0px;
                margin: 0px;
            }
        """)
        # Clear and setup combo boxes
        self.topoXComboBox.clear()
        self.topoYComboBox.clear()
        self.topoZComboBox.clear()

        # Setup file combo box
        self.topoFileComboBox.clear()
        self.topoFileComboBox.addItem("Select All Files")
        self.topoFileComboBox.currentTextChanged.connect(lambda: TopologyPlotting.handle_file_selection(self))

        # Connect buttons
        self.topoPlotImportFile.clicked.connect(lambda: TopologyPlotting.open_file(self))
        self.pushButton_2.clicked.connect(lambda: TopologyPlotting.plot_selected_data(self))

        # Connect tree view events
        self.TopoPlotTreeView.itemSelectionChanged.connect(lambda: TopologyPlotting.update_combo_boxes(self))
        self.TopoPlotTreeView.itemClicked.connect(lambda: TopologyPlotting.handle_tree_item_click(self))

        # Setup enhanced layout for canvas
        self.topo_graph_canvas = GraphCanvas(parent=self.frame_53, width=10, height=8)

        layout = QVBoxLayout(self.frame_53)
        
        # Add view mode toggle buttons
        view_layout = QHBoxLayout()
        self.view2DButton = QPushButton("2D View")
        self.view3DButton = QPushButton("3D View")
        self.view2DButton.setStyleSheet("""
            QPushButton {
                background-color: #e6e6e6;
                border: 2px solid #333333;
                color: black;
                font-weight: bold;
                padding: 8px 16px;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #d0d0d0;
            }
            QPushButton:pressed {
                background-color: #b0b0b0;
            }
        """)
        self.view3DButton.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                border: 2px solid #333333;
                color: black;
                font-weight: bold;
                padding: 8px 16px;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #3d8b40;
            }
        """)
        
        # Connect view toggle buttons
        self.view2DButton.clicked.connect(lambda: TopologyPlotting.switch_to_2d(self))
        self.view3DButton.clicked.connect(lambda: TopologyPlotting.switch_to_3d(self))
        
        view_layout.addWidget(QLabel("View Mode:", styleSheet="color: black; font-weight: bold;"))
        view_layout.addWidget(self.view2DButton)
        view_layout.addWidget(self.view3DButton)
        view_layout.addStretch()
        
        layout.addLayout(view_layout)
        layout.addWidget(self.topo_graph_canvas)
        self.frame_53.setLayout(layout)

        # Initialize file tracking
        self.file_paths = []
        self.file_types = {}

    @staticmethod
    def switch_to_2d(self):
        """Switch canvas to 2D mode and update button styles"""
        self.topo_graph_canvas.switch_to_2d()
        self.view2DButton.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                border: 2px solid #333333;
                color: black;
                font-weight: bold;
                padding: 8px 16px;
                border-radius: 4px;
            }
        """)
        self.view3DButton.setStyleSheet("""
            QPushButton {
                background-color: #e6e6e6;
                border: 2px solid #333333;
                color: black;
                font-weight: bold;
                padding: 8px 16px;
                border-radius: 4px;
            }
        """)
        # Re-plot current data in 2D if available
        TopologyPlotting.plot_selected_data(self)

    @staticmethod
    def switch_to_3d(self):
        """Switch canvas to 3D mode and update button styles"""
        self.topo_graph_canvas.switch_to_3d()
        self.view3DButton.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                border: 2px solid #333333;
                color: black;
                font-weight: bold;
                padding: 8px 16px;
                border-radius: 4px;
            }
        """)
        self.view2DButton.setStyleSheet("""
            QPushButton {
                background-color: #e6e6e6;
                border: 2px solid #333333;
                color: black;
                font-weight: bold;
                padding: 8px 16px;
                border-radius: 4px;
            }
        """)
        # Re-plot current data in 3D if available
        TopologyPlotting.plot_selected_data(self)



    @staticmethod
    def open_file(self):
        """Open HDF5, CSV, and DAT files with improved file handling"""
        current_dir = os.path.dirname(os.path.abspath(__file__))
        file_paths, _ = QFileDialog.getOpenFileNames(
            parent=self,
            caption="Select Data File(s)",
            dir=current_dir,
            filter="Data Files (*.res *.csv *.hdf);;RES Files (*.res);;CSV Files (*.csv);;HDF Files (*.hdf);;All Files (*)"
        )

        if file_paths:
            # Initialize file tracking attributes if they don't exist
            if not hasattr(self, 'file_paths'):
                self.file_paths = []
            if not hasattr(self, 'file_types'):
                self.file_types = {}
        
            # Process each selected file
            for path in file_paths:
                if path not in self.file_paths:
                    file_name = os.path.basename(path)
                    file_ext = os.path.splitext(path)[1].lower()
        
                    # Check if file is supported
                    if file_ext in ['.res', '.csv', '.h5', '.hdf']:
                        self.file_paths.append(path)
                        self.file_types[file_name] = file_ext[1:]  # Remove the dot
                        # Add to combo box (only plotting files, not DAT)
                        if file_ext != '.dat' and self.topoFileComboBox.findText(file_name) == -1:
                            self.topoFileComboBox.addItem(file_name)
                    else:
                        QMessageBox.warning(self, "Unsupported File", 
                                          f"File type {file_ext} is not supported. Skipping: {file_name}")
                        continue

                    # Add to tree view
                    TopologyPlotting.populate_tree_view(self, path)

            # Handle file selection after processing all files
            TopologyPlotting.handle_file_selection(self)

    @staticmethod
    def handle_file_selection(self):
        """Handle file selection from combo box with improved multiple selection"""
        selected_file = self.topoFileComboBox.currentText()

        # Clear current selection
        self.TopoPlotTreeView.clearSelection()

        if selected_file == "Select All Files":
            # Select all top-level items (files) that are not DAT files
            for i in range(self.TopoPlotTreeView.topLevelItemCount()):
                item = self.TopoPlotTreeView.topLevelItem(i)
                file_name = item.text(0)
        else:
            # Select specific file
            for i in range(self.TopoPlotTreeView.topLevelItemCount()):
                item = self.TopoPlotTreeView.topLevelItem(i)
                if item.text(0) == selected_file:
                    item.setSelected(True)
                    item.setExpanded(True)
                    break

        TopologyPlotting.update_combo_boxes(self)

    @staticmethod
    def _read_csv_data_direct(file_path, x_key, y_key, z_key=None):
        """Read CSV data using friendly names directly"""
        try:
            df = pd.read_csv(file_path)
            df.columns = df.columns.str.strip()

            print(f"CSV Columns available: {list(df.columns)}")
            print(f"Looking for friendly names: X={x_key}, Y={y_key}, Z={z_key}")

            # Use friendly names directly (no conversion to internal names)
            if x_key not in df.columns or y_key not in df.columns:
                print(f"Friendly columns not found. Available: {list(df.columns)}")
                return None, None, None
    
            x_data = df[x_key].values
            y_data = df[y_key].values  
            z_data = df[z_key].values if z_key and z_key in df.columns else None

            # Debug: Print first few values to check for negative issues
            print(f"First 5 X values: {x_data[:5]}")
            print(f"First 5 Y values: {y_data[:5]}")
            if z_data is not None:
                print(f"First 5 Z values: {z_data[:5]}")

            return x_data, y_data, z_data

        except Exception as e:
            print(f"Error reading CSV data directly: {e}")
            return None, None, None

        
    @staticmethod
    def handle_tree_item_click(self):
        """Handle tree item clicks with improved selection handling"""
        TopologyPlotting.update_combo_boxes(self)

    @staticmethod
    def populate_tree_view(self, file_path):
        """Populate tree view with enhanced display"""
        file_name = os.path.basename(file_path)
        file_ext = os.path.splitext(file_path)[1].lower()
        
        # Check if file already exists in tree
        for i in range(self.TopoPlotTreeView.topLevelItemCount()):
            if self.TopoPlotTreeView.topLevelItem(i).text(0) == file_name:
                return  # File already added
        
        root = QTreeWidgetItem(self.TopoPlotTreeView)
        root.setText(0, file_name)
        root.setFlags(root.flags() & ~Qt.ItemIsUserCheckable)
        
        try:
            if file_ext == '.res':
                root.setToolTip(0, f"RES File: {file_path}")
                TopologyPlotting._populate_res_tree(self, file_path, root)
            elif file_ext == '.csv':
                root.setToolTip(0, f"CSV File: {file_path}")
                TopologyPlotting._populate_csv_tree(self, file_path, root)
            elif file_ext == '.hdf':
                root.setToolTip(0, f"HDF File: {file_path}")
                TopologyPlotting._populate_hdf_tree(self, file_path, root)
        except Exception as e:
            print(f"Error reading file {file_name}: {e}")
            # Add error node
            error_item = QTreeWidgetItem(root)
            error_item.setText(0, f"Error: {str(e)}")

    @staticmethod
    def _populate_res_tree(self, file_path, root):
        """Populate tree view for RES files"""
        pass  # Just show the file name, no children

    @staticmethod
    def _populate_hdf_tree(self, file_path, root):
        """Populate tree view for HDF5 files"""
        pass  # Just show the file name, no children

    @staticmethod
    def _populate_csv_tree(self, file_path, root):
        """Populate tree view for CSV files"""
        pass  # Just show the file name, no children

    @staticmethod
    def get_res_columns(file_path):
        """Get column names from RES file"""
        return ["Iteration Number", "CGx", "CGy", "CGz"]  # Changed from "Task Loop"

    @staticmethod
    def _read_res_data(file_path, x_key, y_key, z_key=None):
        """Read data from RES file"""
        try:
            with open(file_path, 'r') as f:
                content = f.read()

            cg_data = []
            iteration_numbers = []

            lines = content.split('\n')
            iteration = 0

            for i, line in enumerate(lines):
                if "Center of gravity" in line:
                    for j in range(i+1, min(i+10, len(lines))):
                        if 'E+' in lines[j] and '|' in lines[j]:
                            data_line = lines[j]
                            values = []
                            parts = data_line.split('|')
                            for part in parts:
                                if 'E+' in part:
                                    try:
                                        val = float(part.strip())
                                        values.append(val)
                                    except:
                                        continue
                
                            if len(values) >= 3:
                                cg_data.append(values[:3])
                                iteration_numbers.append(iteration)
                                break
    
                elif "Task Loop:" in line:
                    try:
                        iteration = int(line.split("Task Loop:")[1].split("---")[0].strip())
                    except:
                        iteration += 1

            if cg_data:
                cg_array = np.array(cg_data)
                iteration_array = np.array(iteration_numbers)
        
                # Store complete data with iteration numbers
                TopologyPlotting._last_res_data = pd.DataFrame({
                    'Iteration Number': iteration_array,
                    'CGx': cg_array[:, 0],
                    'CGy': cg_array[:, 1],
                    'CGz': cg_array[:, 2]
                })
    
                # Return data based on requested keys
                x_data = iteration_array if x_key == "Iteration Number" else cg_array[:, {"CGx":0, "CGy":1, "CGz":2}[x_key]]
                y_data = iteration_array if y_key == "Iteration Number" else cg_array[:, {"CGx":0, "CGy":1, "CGz":2}[y_key]]
                z_data = None
                if z_key and z_key != "None":
                    z_data = iteration_array if z_key == "Iteration Number" else cg_array[:, {"CGx":0, "CGy":1, "CGz":2}[z_key]]
    
                return x_data, y_data, z_data

            return None, None, None
    
        except Exception as e:
            print(f"Error reading RES data: {e}")
            return None, None, None
        
    @staticmethod
    def _populate_hdf_tree(self, file_path, root):
        """Populate tree view for HDF5 files with enhanced structure"""
        try:
            with h5py.File(file_path, 'r') as f:
                def add_group_items(group, parent_item, path=""):
                    for key in group.keys():
                        if not key.startswith('.'):
                            item = QTreeWidgetItem(parent_item)
                            item.setText(0, key)
                            current_path = f"{path}/{key}" if path else key
                            item.setToolTip(0, current_path)
                        
                            if isinstance(group[key], h5py.Group):
                                # It's a group, recurse
                                add_group_items(group[key], item, current_path)
                            else:
                                # It's a dataset, add info
                                try:
                                    shape = group[key].shape
                                    dtype = group[key].dtype
                                    item.setText(0, f"{key} [{shape}, {dtype}]")
                                except:
                                    pass
            
                add_group_items(f, root)
        except Exception as e:
            error_item = QTreeWidgetItem(root)
            error_item.setText(0, f"Error reading HDF: {str(e)}")

    @staticmethod
    def _populate_csv_tree(self, file_path, root):
        """Populate tree view for CSV files with enhanced info"""
        try:
            # Read just the header and first few rows to get info
            df = pd.read_csv(file_path, nrows=5)
            columns = df.columns.tolist()
            
            # Create a "Columns" node with count
            columns_item = QTreeWidgetItem(root)
            columns_item.setText(0, f"Columns ({len(columns)})")
            columns_item.setToolTip(0, f"Total columns: {len(columns)}")
            
            # Add each column with data type and sample info
            for col in columns:
                col_item = QTreeWidgetItem(columns_item)
                try:
                    col_clean = col.strip()
                    sample_val = df[col].iloc[0] if not df[col].empty else "N/A"
                    dtype = df[col].dtype
                    col_item.setText(0, f"{col_clean} [{dtype}]")
                    col_item.setToolTip(0, f"Sample: {sample_val}")
                except:
                    col_item.setText(0, col.strip())
                
        except Exception as e:
            print(f"Error reading CSV file {file_path}: {e}")

    @staticmethod
    def update_combo_boxes(self):
        """Update combo boxes with friendly column names"""
        selected_items = self.TopoPlotTreeView.selectedItems()
        self.topoXComboBox.clear()
        self.topoYComboBox.clear()
        self.topoZComboBox.clear()

        if not selected_items:
            return

        # Get all selected files (top-level items only)
        selected_files = []
        file_names_added = set()
        for item in selected_items:
            root_item = item
            while root_item.parent() is not None:
                root_item = root_item.parent()
            if root_item.text(0) not in file_names_added:
                selected_files.append(root_item)
                file_names_added.add(root_item.text(0))

        if not selected_files:
            return

        try:
            first_file_name = selected_files[0].text(0)
            first_path = next((fp for fp in self.file_paths if os.path.basename(fp) == first_file_name), None)
        
            if not first_path:
                return
            
            attrs = TopologyPlotting.get_file_attributes(first_path)
            print(f"File: {first_file_name}, Internal Attrs: {attrs}")
        
            # Add "None" option first
            self.topoXComboBox.addItem("None")
            self.topoYComboBox.addItem("None")  
            self.topoZComboBox.addItem("None")

            # Add all attributes with friendly names
            for attr in attrs:
                friendly_name = TopologyPlotting.get_friendly_name(attr)
                self.topoXComboBox.addItem(friendly_name)
                self.topoYComboBox.addItem(friendly_name)
                self.topoZComboBox.addItem(friendly_name)

            # Pre-select some common defaults
            if len(attrs) >= 2:
                self.topoXComboBox.setCurrentIndex(1)
                self.topoYComboBox.setCurrentIndex(2)
                if len(attrs) >= 3:
                    self.topoZComboBox.setCurrentIndex(3)
                    
        except Exception as e:
            print(f"Combo box update error: {e}")

    @staticmethod
    def get_file_attributes(file_path):
        """Get attributes based on file type"""
        file_ext = os.path.splitext(file_path)[1].lower()
    
        if file_ext == '.res':
            return TopologyPlotting.get_res_columns(file_path)
        elif file_ext == '.csv':
            return TopologyPlotting.get_csv_columns(file_path)
        else:
            return []
        
    @staticmethod
    def get_csv_columns(file_path):
        """Get internal column names from CSV file"""
        try:
            df = pd.read_csv(file_path, nrows=0)  # Read only headers
            csv_columns = [col.strip() for col in df.columns.tolist()]
            print(f"Raw CSV columns: {csv_columns}")
        
            # Return the actual CSV column names as they are the internal names
            return csv_columns
        
        except Exception as e:
            print(f"CSV column fetch error: {e}")
            return []

    @staticmethod
    def plot_selected_data(self):
        """Enhanced plotting with 3D surface support for CSV files"""
        # Get friendly names from combo boxes
        x_key_friendly = self.topoXComboBox.currentText()
        y_key_friendly = self.topoYComboBox.currentText()
        z_key_friendly = self.topoZComboBox.currentText()

        if x_key_friendly == "None" or y_key_friendly == "None":
            QMessageBox.warning(self, "Warning", "X and Y axis must be selected.")
            return

        z_key_friendly = None if z_key_friendly == "None" else z_key_friendly

        # Get selected files
        selected_items = self.TopoPlotTreeView.selectedItems()
        selected_files = set(item.text(0) if item.parent() is None else item.parent().text(0) 
                for item in selected_items)

        if not selected_files:
            QMessageBox.warning(self, "Warning", "Please select files to plot.")
            return

        # PRIORITY: Try surface plot first for single CSV file with 3D mode and Z selected
        if (len(selected_files) == 1 and z_key_friendly and z_key_friendly != "None" and 
            self.topo_graph_canvas.is_3d):

            file_name = next(iter(selected_files))
            file_path = next((fp for fp in self.file_paths if os.path.basename(fp) == file_name), None)

            if file_path and file_path.lower().endswith('.csv'):
                try:
                    print(f"Attempting 3D surface plot for CSV: {file_name}")

                    # Read CSV and convert friendly names to internal names
                    df = pd.read_csv(file_path)
                    df.columns = df.columns.str.strip()

                    # Convert friendly names back to internal column names for CSV
                    internal_x = TopologyPlotting.get_internal_name(x_key_friendly)
                    internal_y = TopologyPlotting.get_internal_name(y_key_friendly)
                    internal_z = TopologyPlotting.get_internal_name(z_key_friendly)

                    print(f"Available CSV columns: {list(df.columns)}")
                    print(f"Internal names: X={internal_x}, Y={internal_y}, Z={internal_z}")

                    # Use internal column names to extract data
                    if internal_x in df.columns and internal_y in df.columns and internal_z in df.columns:
                        print("✓ Internal column match found")
                        x_data = df[internal_x].values
                        y_data = df[internal_y].values  
                        z_data = df[internal_z].values
                    else:
                        print(f"❌ Internal columns not found. Available: {list(df.columns)}")
                        raise ValueError(f"Required columns not found in CSV file")

                    # Create surface plot using original internal column names as labels
                    print("🚀 Creating surface plot...")
                    self.topo_graph_canvas.plot_surface_3d(
                        x_data, y_data, z_data,
                        title=f"3D Surface: {internal_z}",
                        x_label=internal_x,
                        y_label=internal_y,
                        z_label=internal_z
                    )
                    print("✓ Surface plot completed successfully!")
                    return  # IMPORTANT: Exit here to avoid fallback
                        
                except Exception as e:
                    print(f"❌ Surface plot failed: {e}")
                    import traceback
                    traceback.print_exc()
                    # Continue to fallback below

        # Fallback to line/scatter plots
        print("Using fallback line/scatter plots...")
        datasets = {}
        self.topo_graph_canvas.point_data = {}

        for file_name in selected_files:
            file_path = next((fp for fp in self.file_paths if os.path.basename(fp) == file_name), None)
            if not file_path:
                continue

            try:
                file_ext = os.path.splitext(file_path)[1].lower()

                if file_ext == '.res':
                    # Convert friendly names back to internal for RES processing
                    internal_x = TopologyPlotting.get_internal_name(x_key_friendly)
                    internal_y = TopologyPlotting.get_internal_name(y_key_friendly)
                    internal_z = TopologyPlotting.get_internal_name(z_key_friendly) if z_key_friendly else None
                
                    data = TopologyPlotting._read_res_data(file_path, internal_x, internal_y, internal_z)
                
                    if hasattr(TopologyPlotting, '_last_res_data') and TopologyPlotting._last_res_data is not None:
                        self.topo_graph_canvas.point_data[file_name] = {
                            'df': TopologyPlotting._last_res_data.copy(),
                            'x_key': internal_x,
                            'y_key': internal_y, 
                            'z_key': internal_z
                        }
                    
                elif file_ext == '.csv':
                    # For CSV, convert friendly names to internal names
                    internal_x = TopologyPlotting.get_internal_name(x_key_friendly)
                    internal_y = TopologyPlotting.get_internal_name(y_key_friendly)
                    internal_z = TopologyPlotting.get_internal_name(z_key_friendly) if z_key_friendly else None
    
                    data = TopologyPlotting._read_csv_data_direct(file_path, x_key_friendly, y_key_friendly, z_key_friendly)
                
                else:
                    continue

                if data[0] is not None and data[1] is not None:
                    datasets[file_name] = data

            except Exception as e:
                QMessageBox.warning(self, "Error", f"Failed to read data from {file_name}: {e}")

        # Plot with friendly names for axis labels
        if self.topo_graph_canvas.is_3d:
            self.topo_graph_canvas.plot_multiple_lines_3d(datasets, x_key_friendly, y_key_friendly, z_key_friendly)
        else:
            self.topo_graph_canvas.plot_multiple_lines_2d(datasets, x_key_friendly, y_key_friendly, z_key_friendly)


    @staticmethod
    def _read_csv_data(file_path, x_key, y_key, z_key=None):
        """Read data from CSV file with friendly name conversion"""
        try:
            df = pd.read_csv(file_path)
            df.columns = df.columns.str.strip()

            # Convert friendly names back to internal column names
            internal_x_key = TopologyPlotting.get_internal_name(x_key)
            internal_y_key = TopologyPlotting.get_internal_name(y_key)
            internal_z_key = TopologyPlotting.get_internal_name(z_key) if z_key else None

            print(f"CSV Columns: {df.columns.tolist()}")
            print(f"Friendly -> Internal: {x_key}->{internal_x_key}, {y_key}->{internal_y_key}, {z_key}->{internal_z_key}")
            print(f"Available CSV columns: {list(df.columns)}")
            print(f"Looking for: {internal_x_key}, {internal_y_key}, {internal_z_key}")

            # Use internal names to access dataframe columns
            if internal_x_key not in df.columns or internal_y_key not in df.columns:
                raise ValueError(f"Columns {internal_x_key} or {internal_y_key} not found in CSV")

            x_data = df[internal_x_key].values
            y_data = df[internal_y_key].values
            z_data = df[internal_z_key].values if internal_z_key and internal_z_key in df.columns else None

            return x_data, y_data, z_data

        except Exception as e:
            print(f"Error reading CSV data: {e}")
            return None, None, None


    @staticmethod
    def export_hdf_to_csv(self):
        """Export selected HDF file datasets to CSV"""
        selected_items = self.TopoPlotTreeView.selectedItems()
    
        if not selected_items:
            QMessageBox.warning(self, "No Selection", "Please select an HDF file or dataset to export.")
            return
    
        # Get the selected file
        selected_file = None
        for item in selected_items:
            # Find the root file item
            root_item = item
            while root_item.parent() is not None:
                root_item = root_item.parent()
        
            file_name = root_item.text(0)
            file_path = next((fp for fp in self.file_paths if os.path.basename(fp) == file_name), None)
        
            if file_path and file_path.lower().endswith(('.hdf', '.h5')):
                selected_file = file_path
                break
    
        if not selected_file:
            QMessageBox.warning(self, "Invalid Selection", "Please select an HDF file to export.")
            return
    
        try:
            # Read HDF file and get all datasets
            datasets_to_export = {}
        
            with h5py.File(selected_file, 'r') as f:
                def extract_datasets(group, path=""):
                    for key in group.keys():
                        if not key.startswith('.'):
                            current_path = f"{path}/{key}" if path else key
                        
                            if isinstance(group[key], h5py.Group):
                                # Recurse into groups
                                extract_datasets(group[key], current_path)
                            else:
                                # It's a dataset
                                try:
                                    data = np.array(group[key][()])
                                    # Only export 1D or 2D datasets
                                    if data.ndim <= 2:
                                        datasets_to_export[current_path] = data
                                except Exception as e:
                                    print(f"Skipping dataset {current_path}: {e}")
            
                extract_datasets(f)
        
            if not datasets_to_export:
                QMessageBox.warning(self, "No Data", "No exportable datasets found in the HDF file.")
                return
        
            # Ask user for save location
            base_name = os.path.splitext(os.path.basename(selected_file))[0]
            save_path, _ = QFileDialog.getSaveFileName(
                parent=self,
                caption="Save CSV File",
                dir=f"{base_name}_exported.csv",
                filter="CSV Files (*.csv);;All Files (*)"
            )
        
            if not save_path:
                return  # User cancelled
        
            # Convert to DataFrame and save
            df_dict = {}
            max_length = 0
        
            # First pass: find the maximum length and prepare data
            for dataset_name, data in datasets_to_export.items():
                if data.ndim == 1:
                    df_dict[dataset_name] = data
                    max_length = max(max_length, len(data))
                elif data.ndim == 2:
                    # For 2D data, create separate columns for each dimension
                    for i in range(data.shape[1]):
                        col_name = f"{dataset_name}_dim{i}"
                        df_dict[col_name] = data[:, i]
                        max_length = max(max_length, len(data[:, i]))
        
            # Second pass: pad shorter arrays with NaN
            for key in df_dict:
                if len(df_dict[key]) < max_length:
                    padded = np.full(max_length, np.nan)
                    padded[:len(df_dict[key])] = df_dict[key]
                    df_dict[key] = padded
        
            # Create DataFrame and save
            df = pd.DataFrame(df_dict)
            df.to_csv(save_path, index=False)
        
            QMessageBox.information(self, "Export Successful", 
                              f"HDF data successfully exported to:\n{save_path}\n\n"
                              f"Exported {len(df_dict)} datasets with {len(df)} rows.")
        
        except Exception as e:
            QMessageBox.critical(self, "Export Error", f"Failed to export HDF file:\n{str(e)}") 
        
    @staticmethod
    def remove_selected_files(self):
        """Remove selected top-level file entries from the tree and internal lists"""
        selected_items = self.TopoPlotTreeView.selectedItems()

        if not selected_items:
            QMessageBox.warning(self, "No Selection", "Please select a file to remove.")
            return

        removed_files = set()

        for item in selected_items:
            # Get the top-level parent (file node)
            root_item = item
            while root_item.parent():
                root_item = root_item.parent()
        
            file_name = root_item.text(0)
            removed_files.add(file_name)

            index = self.TopoPlotTreeView.indexOfTopLevelItem(root_item)
            if index >= 0:
                self.TopoPlotTreeView.takeTopLevelItem(index)

        # Update internal tracking
        self.file_paths = [p for p in self.file_paths if os.path.basename(p) not in removed_files]
        for f in removed_files:
            self.file_types.pop(f, None)

            # Remove from combo box
            index = self.topoFileComboBox.findText(f)
            if index != -1:
                self.topoFileComboBox.removeItem(index)

        # Refresh UI
        self.TopoPlotTreeView.clearSelection()
        TopologyPlotting.update_combo_boxes(self)
            