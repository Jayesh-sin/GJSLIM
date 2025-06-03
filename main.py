import os
import sys
import csv      
from PySide6.QtWidgets import *
from PySide6.QtCore import Qt, QRect, QPoint, QModelIndex, QDir, QObject, Signal
from PySide6.QtGui import QMouseEvent, QCursor, QColor, QFont
from PySide6.QtWidgets import QGraphicsDropShadowEffect, QTreeView, QApplication, QTabWidget, QWidget, QVBoxLayout, QLabel
from config import *  # Import the config file
from widgets import * # Import the widgets file
from modules import * # Import the modules file
import pandas as pd

# Fix High DPI and Scale above 100%
os.environ["QT_FONT_DPI"] = "96" # FIX Problem for High DPI and Scale above 100%
Widgets = None


class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)  # Set up the UI
        # Now you can access UI elements, like buttons, labels, etc.
        # Example: self.pushButton.clicked.connect(self.some_function)

        
        global Widgets
    
        
        # SET up Main Window
        Functions.uiDefinations(self)
        
        # Click Button Function
        Functions.uiButtons(self)
        Functions.subMenuButtons(self)
        
        # Tools Module
        data_collector = DataCollector.main(self)
        
        CO2_Emission_Process = CO2EmissionProcess(parent=self)
        
        
        
        # TopoLogy SubModule Plotting
        TopologyPlotting.main(self)
        
        
    # RESIZE EVENTS
    def resizeEvent(self, event):
        # Update Size Grips
        Functions.resize_grips(self)
    
    
    def closeEvent(self, event):
        """Handle cleanup when the window is closed"""
        # Call the cleanup method if it exists
        if hasattr(self, 'cleanup_temp'):
            self.cleanup_temp()
        event.accept()
        
        
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())  # Change exec_() to exec()
    