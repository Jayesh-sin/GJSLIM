import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QTreeWidget, QTreeWidgetItem, 
                              QWidget, QHBoxLayout, QVBoxLayout, QLabel, QHeaderView)
from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QFont, QIcon, QPainter
from PySide6.QtCharts import QChart, QChartView, QPieSeries


class StyledTreeWidget(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("HPDC Component Cost Sheet")
        self.setGeometry(100, 100, 900, 500)
        
        # Create central widget with horizontal layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        main_layout.setSpacing(0)
        main_layout.setContentsMargins(0, 0, 0, 0)
        
        # Create left panel for tree widget
        left_panel = QWidget()
        left_layout = QVBoxLayout(left_panel)
        left_layout.setContentsMargins(10, 10, 0, 10)
        
        # Create header for the tree widget
        header_label = QLabel("HPDC Cold Chamber Basic Cost Sheet for aluminum")
        header_label.setStyleSheet("font-weight: bold; font-size: 14px;")
        subtitle = QLabel("Complete tool cost calculation with estimated manufacturing costs.")
        subtitle.setStyleSheet("font-size: 11px; color: #666;")
        note_label = QLabel("(Values that are input fields are marked in yellow)")
        note_label.setStyleSheet("font-size: 11px; font-style: italic; color: #666;")
        
        left_layout.addWidget(header_label)
        left_layout.addWidget(subtitle)
        left_layout.addWidget(note_label)
        left_layout.addSpacing(10)
        
        # Create and style tree widget
        self.tree = QTreeWidget()
        self.tree.setColumnCount(4)
        self.tree.setHeaderLabels(["Name", "Ref", "Value", "Unit"])
        self.tree.setAlternatingRowColors(True)
        self.tree.setStyleSheet("""
            QTreeWidget {
                border: 1px solid #ccc;
                font-size: 12px;
            }
            QTreeWidget::item {
                height: 24px;
                padding: 2px;
            }
            QTreeWidget::item:selected {
                background-color: #e0e0e0;
                color: black;
            }
            QHeaderView::section {
                background-color: #f0f0f0;
                padding: 5px;
                border: 1px solid #ccc;
                font-weight: bold;
            }
        """)
        
        # Set column widths
        self.tree.setColumnWidth(0, 250)
        self.tree.setColumnWidth(1, 50)
        self.tree.setColumnWidth(2, 80)
        self.tree.setColumnWidth(3, 70)
        
        # Add the tree to the layout
        left_layout.addWidget(self.tree)
        
        # Create right panel for chart view
        right_panel = QWidget()
        right_layout = QVBoxLayout(right_panel)
        right_layout.setContentsMargins(0, 10, 10, 10)
        
        # Create chart title
        chart_title = QLabel("Cost allocation per part")
        chart_title.setAlignment(Qt.AlignCenter)
        chart_title.setStyleSheet("font-weight: bold; font-size: 14px;")
        right_layout.addWidget(chart_title)
        
        # Create pie chart
        self.create_chart_view(right_layout)
        
        # Add both panels to the main layout
        main_layout.addWidget(left_panel, 3)
        main_layout.addWidget(right_panel, 2)
        
        # Populate the tree with data
        self.populate_tree()
        
        # Expand the first few items by default
        for i in range(self.tree.topLevelItemCount()):
            self.tree.topLevelItem(i).setExpanded(True)
    
    def create_chart_view(self, layout):
        # Create a pie series
        series = QPieSeries()
        series.append("Alloy costs", 40.1)
        series.append("Melting costs", 28.3)
        series.append("Casting costs", 31.6)
        
        # Style the pie slices
        slice_alloy = series.slices()[0]
        slice_alloy.setBrush(QColor("#f3a935"))
        slice_alloy.setLabelVisible(True)
        
        slice_melting = series.slices()[1]
        slice_melting.setBrush(QColor("#3167c1"))
        slice_melting.setLabelVisible(True)
        
        slice_casting = series.slices()[2]
        slice_casting.setBrush(QColor("#43bd4a"))
        slice_casting.setLabelVisible(True)
        
        # Create chart and customize it
        chart = QChart()
        chart.addSeries(series)
        chart.setTitle("")
        chart.legend().setVisible(True)
        chart.legend().setAlignment(Qt.AlignRight)
        
        # Create chart view
        chart_view = QChartView(chart)
        # Fix: Use the correct way to set antialiasing
        chart_view.setRenderHint(QPainter.Antialiasing)
        
        # Add legend labels
        legend_widget = QWidget()
        legend_layout = QVBoxLayout(legend_widget)
        
        # Create legend items
        legend_items = [
            ("Alloy costs", "#f3a935"),
            ("Melting costs", "#3167c1"),
            ("Casting costs", "#43bd4a")
        ]
        
        for text, color in legend_items:
            item_layout = QHBoxLayout()
            
            # Create colored square
            color_label = QLabel()
            color_label.setFixedSize(15, 15)
            color_label.setStyleSheet(f"background-color: {color}; border: none;")
            
            # Create text label
            text_label = QLabel(text)
            text_label.setStyleSheet("font-size: 12px;")
            
            item_layout.addWidget(color_label)
            item_layout.addWidget(text_label)
            item_layout.addStretch()
            
            legend_layout.addLayout(item_layout)
        
        legend_layout.addStretch()
        
        # Add widgets to layout
        layout.addWidget(chart_view)
        layout.addWidget(legend_widget)
    
    def populate_tree(self):
        # Helper function to create items with yellow background for input fields
        def create_item(parent, name, ref, value, unit, is_input=False, is_header=False):
            item = QTreeWidgetItem(parent)
            item.setText(0, name)
            item.setText(1, ref)
            item.setText(2, value)
            item.setText(3, unit)
            
            if is_header:
                font = QFont()
                font.setBold(True)
                item.setFont(0, font)
                for col in range(4):
                    item.setBackground(col, QColor("#f0f0f0"))
            
            if is_input:
                for col in range(4):
                    item.setBackground(col, QColor("#fff599"))
            
            return item
        
        # Alloy costs section
        alloy_costs = create_item(self.tree, "Alloy costs", "/P1", "22.46", "€/part", is_header=True)
        create_item(alloy_costs, "Alloy costs per kg", "/P1", "2.5", "€/kg", is_input=True)
        create_item(alloy_costs, "Number of cavities", "/P1", "1", "piece(s)")
        
        materials = create_item(alloy_costs, "Number of Casting Materials", "?", "", "")
        create_item(alloy_costs, "Total weight", "/P3", "0.54322", "kg")
        create_item(alloy_costs, "Casting", "/P3", "0.302", "kg")
        create_item(alloy_costs, "Mass of Casting 60.0%", "?", "0.3013", "kg")
        create_item(alloy_costs, "Circular material", "/P1", "0.179", "kg")
        create_item(alloy_costs, "Mass of Biscuit 40.0%", "?", "0.1201", "kg")
        create_item(alloy_costs, "Mass of Runner 60.0%", "?", "0.2097", "kg")
        create_item(alloy_costs, "Mass of Gate 40.0%", "?", "0.0278", "kg")
        create_item(alloy_costs, "Mass of Overflow 20.0%", "?", "0.0783", "kg")
        
        # Melting costs section
        melting_costs = create_item(self.tree, "Melting costs", "/P1", "0.45", "€/part", is_header=True)
        create_item(melting_costs, "Hourly rate for melting operation", "", "1.00", "€/hour", is_input=True)
        create_item(melting_costs, "Melting performance per hour", "", "1.00", "kg/hour", is_input=True)
        
        # Casting costs section
        casting_costs = create_item(self.tree, "Casting costs", "/P2", "2.23", "€/part", is_header=True)
        create_item(casting_costs, "Hourly rate for casting machine operation", "", "100", "€/hour", is_input=True)
        create_item(casting_costs, "Cycle time for casting machine per part", "/P2", "80.16", "s/part")
        
        # Processing section
        processing = create_item(casting_costs, "Processing", "", "", "")
        create_item(processing, "Filling (Definition)", "?", "2.0000", "")
        create_item(processing, "Ventilation & Cooling until Tool Definition", "?", "36", "")
        
        # Manufacturing costs
        create_item(self.tree, "Manufacturing costs per part", "/P2", "25.14", "€/part", is_header=True)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = StyledTreeWidget()
    window.show()
    sys.exit(app.exec())
    