import os
import sys
import math
import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Use non-GUI backend
import matplotlib.pyplot as plt
from matplotlib.figure import Figure
import io
from PySide6.QtWidgets import (QApplication, QMainWindow, QVBoxLayout, QWidget, 
                              QPushButton, QFileDialog, QMessageBox, QHBoxLayout, 
                              QLabel, QScrollArea, QGridLayout,
                              QComboBox, QSpinBox, QCheckBox)
from PySide6.QtCore import Qt
from PySide6.QtGui import QPixmap


class GridPlotWidget(QWidget):
    """
    A PySide6 widget that displays multiple polar charts in a grid layout.
    """
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self.datasets = {}  # Store multiple datasets {name: hierarchy}
        self.setup_ui()
    
    def setup_ui(self):
        """Set up the user interface."""
        layout = QVBoxLayout(self)
        
        # Control panel
        control_panel = self.create_control_panel()
        layout.addWidget(control_panel)
        
        # Grid display area
        self.grid_widget = QWidget()
        self.grid_layout = QGridLayout(self.grid_widget)
        grid_scroll = QScrollArea()
        grid_scroll.setWidget(self.grid_widget)
        grid_scroll.setWidgetResizable(True)
        layout.addWidget(grid_scroll)
        
        # Initial empty state
        self.show_empty_state()
    
    def create_control_panel(self):
        """Create the control panel with buttons and options."""
        panel = QWidget()
        layout = QVBoxLayout(panel)
        
        # File operations
        file_row = QHBoxLayout()
        
        self.load_button = QPushButton("Load CSV File")
        self.load_button.clicked.connect(self.load_csv_file)
        file_row.addWidget(self.load_button)
        
        self.remove_button = QPushButton("Remove Dataset")
        self.remove_button.clicked.connect(self.remove_dataset)
        self.remove_button.setEnabled(False)
        file_row.addWidget(self.remove_button)
        
        self.clear_all_button = QPushButton("Clear All")
        self.clear_all_button.clicked.connect(self.clear_all_datasets)
        self.clear_all_button.setEnabled(False)
        file_row.addWidget(self.clear_all_button)
        
        file_row.addStretch()
        
        # Dataset selector
        self.dataset_combo = QComboBox()
        self.dataset_combo.setMinimumWidth(200)
        file_row.addWidget(QLabel("Dataset:"))
        file_row.addWidget(self.dataset_combo)
        
        layout.addLayout(file_row)
        
        # View options
        view_row = QHBoxLayout()
        
        self.refresh_button = QPushButton("Refresh Charts")
        self.refresh_button.clicked.connect(self.refresh_charts)
        self.refresh_button.setEnabled(False)
        view_row.addWidget(self.refresh_button)
        
        self.save_all_button = QPushButton("Save All Charts")
        self.save_all_button.clicked.connect(self.save_all_charts)
        self.save_all_button.setEnabled(False)
        view_row.addWidget(self.save_all_button)
        
        view_row.addStretch()
        
        # Grid layout controls
        view_row.addWidget(QLabel("Grid Columns:"))
        self.grid_cols_spin = QSpinBox()
        self.grid_cols_spin.setRange(1, 5)
        self.grid_cols_spin.setValue(2)
        self.grid_cols_spin.valueChanged.connect(self.update_grid_layout)
        view_row.addWidget(self.grid_cols_spin)
        
        layout.addLayout(view_row)
        
        # Status
        self.status_label = QLabel("No datasets loaded")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.status_label)
        
        return panel
    
    def show_empty_state(self):
        """Show empty state message."""
        self.status_label.setText("Load CSV files to display charts")
        # Add empty state label to grid
        empty_label = QLabel("Load CSV files to start")
        empty_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        empty_label.setStyleSheet("color: gray; font-size: 16px; padding: 50px;")
        self.grid_layout.addWidget(empty_label)
    
    def load_csv_file(self):
        """Load a new CSV file and add it as a dataset."""
        file_path, _ = QFileDialog.getOpenFileName(
            self, 
            "Select CSV File", 
            "", 
            "CSV Files (*.csv);;All Files (*)"
        )
        
        if file_path:
            try:
                dataset_name = os.path.basename(file_path).replace('.csv', '')
                
                # Check if dataset already exists
                counter = 1
                original_name = dataset_name
                while dataset_name in self.datasets:
                    dataset_name = f"{original_name}_{counter}"
                    counter += 1
                
                hierarchy = self.process_csv_file(file_path)
                self.datasets[dataset_name] = hierarchy
                
                # Update UI
                self.dataset_combo.addItem(dataset_name)
                self.dataset_combo.setCurrentText(dataset_name)
                
                self.update_grid_layout()
                self.update_button_states()
                self.update_status()
                
            except Exception as e:
                QMessageBox.critical(self, "Error", f"Failed to load CSV file:\n{str(e)}")
    
    def remove_dataset(self):
        """Remove the selected dataset."""
        current_dataset = self.dataset_combo.currentText()
        if current_dataset and current_dataset in self.datasets:
            # Remove from datasets
            del self.datasets[current_dataset]
            
            # Remove from combo box
            index = self.dataset_combo.findText(current_dataset)
            if index >= 0:
                self.dataset_combo.removeItem(index)
            
            # Refresh grid
            self.update_grid_layout()
            self.update_button_states()
            self.update_status()
    
    def clear_all_datasets(self):
        """Clear all datasets."""
        reply = QMessageBox.question(
            self, "Confirm Clear", 
            "Are you sure you want to remove all datasets?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        
        if reply == QMessageBox.StandardButton.Yes:
            self.datasets.clear()
            self.dataset_combo.clear()
            self.clear_grid()
            self.show_empty_state()
            self.update_button_states()
    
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
        
        fig = Figure(figsize=figure_size, dpi=100)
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
    
    def figure_to_pixmap(self, fig, width=400, height=400):
        """Convert matplotlib figure to QPixmap."""
        buf = io.BytesIO()
        fig.savefig(buf, format='png', dpi=100, bbox_inches='tight')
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
    
    def update_grid_layout(self):
        """Update the grid layout with all charts."""
        self.clear_grid()
        
        if not self.datasets:
            self.show_empty_state()
            return
        
        cols = self.grid_cols_spin.value()
        row, col = 0, 0
        
        for dataset_name, hierarchy in self.datasets.items():
            chart_label = QLabel()
            chart_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            chart_label.setMinimumSize(300, 300)
            chart_label.setStyleSheet("border: 1px solid gray; margin: 5px;")
            
            fig = self.create_chart_figure(hierarchy, title=dataset_name, figure_size=(6, 6))
            if fig:
                pixmap = self.figure_to_pixmap(fig, 300, 300)
                chart_label.setPixmap(pixmap)
            
            self.grid_layout.addWidget(chart_label, row, col)
            
            col += 1
            if col >= cols:
                col = 0
                row += 1
    
    def refresh_charts(self):
        """Refresh all charts."""
        self.update_grid_layout()
    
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
    
    def update_button_states(self):
        """Update button enabled states based on data availability."""
        has_data = len(self.datasets) > 0
        self.refresh_button.setEnabled(has_data)
        self.save_all_button.setEnabled(has_data)
        self.clear_all_button.setEnabled(has_data)
        self.remove_button.setEnabled(has_data and self.dataset_combo.count() > 0)
    
    def update_status(self):
        """Update status label."""
        count = len(self.datasets)
        if count == 0:
            self.status_label.setText("No datasets loaded")
        elif count == 1:
            self.status_label.setText("1 dataset loaded")
        else:
            self.status_label.setText(f"{count} datasets loaded")


class MainWindow(QMainWindow):
    """Main window for the grid polar chart viewer."""
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Grid Polar Chart Viewer")
        self.setGeometry(100, 100, 1000, 800)
        
        self.chart_widget = GridPlotWidget()
        self.setCentralWidget(self.chart_widget)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    window = MainWindow()
    window.show()
    
    sys.exit(app.exec())