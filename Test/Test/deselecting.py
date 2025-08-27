import sys
import pandas as pd
import numpy as np
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QTextEdit, QPushButton, QFileDialog, QMessageBox, QLabel
)
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import os

class ParallelCoordsCSVWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.datasets = {}  # Store processed datasets {filename: hierarchy}
        self.comparison_data = None  # Normalized data for comparison
        self.categories = []  # List of main categories for grouping
        self.subcategories = []  # List of subcategories for axes
        self._build_ui()
    
    def _build_ui(self):
        """Build the user interface"""
        layout = QVBoxLayout(self)
        
        # Control buttons
        button_layout = QHBoxLayout()
        self.load_btn = QPushButton("Load CSV Files")
        self.load_btn.clicked.connect(self.load_csv_files)
        button_layout.addWidget(self.load_btn)
        button_layout.addStretch()
        layout.addLayout(button_layout)
        
        # Status label
        self.status_label = QLabel("No data loaded. Click 'Load CSV Files' to start.")
        self.status_label.setStyleSheet("color: gray; padding: 10px;")
        layout.addWidget(self.status_label)
        
        # Chart area
        self.figure = Figure(figsize=(12, 6))
        self.canvas = FigureCanvas(self.figure)
        layout.addWidget(self.canvas)
        
        # Summary text area
        self.summary_text = QTextEdit()
        self.summary_text.setReadOnly(True)
        self.summary_text.setMaximumHeight(150)
        layout.addWidget(self.summary_text)
    
    def load_csv_files(self):
        """Load CSV files and process them"""
        file_paths, _ = QFileDialog.getOpenFileNames(
            self, "Select CSV Files", "", "CSV Files (*.csv)"
        )
        
        if not file_paths:
            return
        
        self.datasets.clear()
        loaded_files = []
        failed_files = []
        
        for file_path in file_paths:
            try:
                filename = os.path.basename(file_path).replace('.csv', '')
                hierarchy = self.process_csv_file(file_path)
                self.datasets[filename] = hierarchy
                loaded_files.append(filename)
            except Exception as e:
                failed_files.append(f"{os.path.basename(file_path)}: {str(e)}")
        
        if loaded_files:
            self.create_comparison_chart()
            self.status_label.setText(f"Loaded {len(loaded_files)} files successfully")
            self.status_label.setStyleSheet("color: green; padding: 10px;")
        
        if failed_files:
            error_msg = "Failed to load:\n" + "\n".join(failed_files)
            QMessageBox.warning(self, "Loading Errors", error_msg)
    
    def process_csv_file(self, file_path):
        """Process a CSV file and return the hierarchy (same as original code)"""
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
        """Split a Path string into components"""
        parts = path.split('/') if isinstance(path, str) else []
        return {
            "Category": parts[0] if len(parts) > 0 else None,
            "Subcategory": parts[1] if len(parts) > 1 else None,
            "Subsubcategory": parts[2] if len(parts) > 2 else None
        }
    
    def parse_value(self, val):
        """Convert value string to float"""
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
        """Build nested dictionary from DataFrame"""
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
    
    def create_comparison_chart(self):
        """Create the parallel coordinates comparison chart"""
        if not self.datasets:
            return
        
        # Extract all subcategories across all datasets and group by category
        self.extract_categories_and_subcategories()
        
        # Create comparison DataFrame
        comparison_df = self.create_comparison_dataframe()
        
        if comparison_df.empty:
            self.status_label.setText("No comparable data found")
            return
        
        # Normalize data by column maximum
        normalized_df = self.normalize_data(comparison_df)
        
        # Create the chart
        self.plot_parallel_coordinates(normalized_df)
        
        # Generate summary
        self.generate_summary(normalized_df)
    
    def extract_categories_and_subcategories(self):
        """Extract all categories and subcategories from datasets"""
        categories_dict = {}  # {category: set of subcategories}
        
        for dataset_name, hierarchy in self.datasets.items():
            for category, cat_info in hierarchy.items():
                if category not in categories_dict:
                    categories_dict[category] = set()
                
                for subcategory in cat_info.get("subcats", {}):
                    categories_dict[category].add(subcategory)
        
        # Convert to sorted lists
        self.categories = sorted(categories_dict.keys())
        self.subcategories = []
        
        # Flatten subcategories while maintaining category grouping
        for category in self.categories:
            subcats = sorted(categories_dict[category])
            self.subcategories.extend(subcats)
    
    def create_comparison_dataframe(self):
        """Create DataFrame for comparison with datasets as rows, subcategories as columns"""
        data_rows = []
        
        for dataset_name, hierarchy in self.datasets.items():
            row_data = {"Dataset": dataset_name}
            
            # Extract values for each subcategory
            for subcategory in self.subcategories:
                value = 0.0
                # Find this subcategory in any category
                for category, cat_info in hierarchy.items():
                    if subcategory in cat_info.get("subcats", {}):
                        subcat_info = cat_info["subcats"][subcategory]
                        # Sum subcategory value and all its sub-subcategories
                        value = subcat_info.get("_value", 0.0)
                        for subsub_val in subcat_info.get("subsubs", {}).values():
                            value += subsub_val
                        break
                
                row_data[subcategory] = value
            
            data_rows.append(row_data)
        
        return pd.DataFrame(data_rows)
    
    def normalize_data(self, df):
        """Normalize each subcategory column by its maximum value"""
        normalized_df = df.copy()
        
        for subcategory in self.subcategories:
            if subcategory in df.columns:
                max_val = df[subcategory].max()
                if max_val > 0:
                    normalized_df[subcategory] = (df[subcategory] / max_val) * 100
                else:
                    normalized_df[subcategory] = 0
        
        return normalized_df
    
    def plot_parallel_coordinates(self, normalized_df):
        """Plot the parallel coordinates chart"""
        self.figure.clear()
        ax = self.figure.add_subplot(1, 1, 1)
        
        ax.set_title("Process Comparison - Parallel Coordinates", fontsize=14, fontweight='bold')
        
        # Create background bands for categories
        self.create_category_bands(ax)
        
        # Plot axes (vertical lines)
        x_positions = list(range(len(self.subcategories)))
        for x in x_positions:
            ax.axvline(x, color="gray", linewidth=1, alpha=0.7)
        
        # Plot each dataset as a line
        colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728', '#9467bd', 
                 '#8c564b', '#e377c2', '#7f7f7f', '#bcbd22', '#17becf']
        
        for i, (_, row) in enumerate(normalized_df.iterrows()):
            dataset_name = row['Dataset']
            y_values = [row[subcategory] for subcategory in self.subcategories]
            
            color = colors[i % len(colors)]
            ax.plot(x_positions, y_values, marker='o', linewidth=2.5, 
                   markersize=6, label=dataset_name, color=color, alpha=0.8)
        
        # Customize the chart
        ax.set_xticks(x_positions)
        ax.set_xticklabels(self.subcategories, rotation=45, ha='right', fontsize=9)
        ax.set_ylim(-5, 110)
        ax.set_ylabel("Normalized Value (%)", fontsize=12)
        ax.legend(loc='upper right', framealpha=0.9)
        ax.grid(True, alpha=0.3)
        
        self.figure.tight_layout()
        self.canvas.draw()
    
    def create_category_bands(self, ax):
        """Create colored background bands for categories"""
        if not self.categories:
            return
        
        colors = ['#cce5ff', '#d4edda', '#f8d7da', '#fff3cd', '#e2e3e5', '#d1ecf1']
        
        current_pos = 0
        for i, category in enumerate(self.categories):
            # Count subcategories in this category
            subcats_in_category = []
            for subcategory in self.subcategories[current_pos:]:
                # Check if this subcategory belongs to current category
                belongs_to_category = False
                for dataset_name, hierarchy in self.datasets.items():
                    if category in hierarchy and subcategory in hierarchy[category].get("subcats", {}):
                        belongs_to_category = True
                        break
                
                if belongs_to_category:
                    subcats_in_category.append(subcategory)
                else:
                    break
            
            if subcats_in_category:
                start_pos = current_pos - 0.4
                end_pos = current_pos + len(subcats_in_category) - 0.6
                
                color = colors[i % len(colors)]
                ax.axvspan(start_pos, end_pos, facecolor=color, alpha=0.3)
                
                # Add category label
                mid_pos = (start_pos + end_pos) / 2
                ax.text(mid_pos, 115, category, ha='center', va='bottom',
                       fontsize=10, fontweight='bold', rotation=0)
                
                current_pos += len(subcats_in_category)
    
    def generate_summary(self, normalized_df):
        """Generate comparison summary text"""
        if normalized_df.empty:
            return
        
        summary_lines = ["=== COMPARISON SUMMARY ===\n"]
        
        for subcategory in self.subcategories:
            if subcategory in normalized_df.columns:
                best_idx = normalized_df[subcategory].idxmax()
                worst_idx = normalized_df[subcategory].idxmin()
                
                best_dataset = normalized_df.loc[best_idx, 'Dataset']
                worst_dataset = normalized_df.loc[worst_idx, 'Dataset']
                
                best_val = normalized_df.loc[best_idx, subcategory]
                worst_val = normalized_df.loc[worst_idx, subcategory]
                
                summary_lines.append(
                    f"{subcategory}:\n"
                    f"  Highest: {best_dataset} ({best_val:.1f}%)\n"
                    f"  Lowest:  {worst_dataset} ({worst_val:.1f}%)\n"
                )
        
        self.summary_text.setPlainText("\n".join(summary_lines))


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Parallel Coordinates CSV Comparison")
        self.setGeometry(100, 100, 1200, 800)
        
        # Create central widget
        central_widget = ParallelCoordsCSVWidget()
        self.setCentralWidget(central_widget)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())