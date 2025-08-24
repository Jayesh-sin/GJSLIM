import os
import sys
import csv      



from PySide6.QtWidgets import *
from PySide6.QtCore import Qt, QRect, QPoint, QModelIndex, QDir, QObject, Signal, QEvent
from PySide6.QtGui import QMouseEvent, QCursor, QColor, QFont
from PySide6.QtWidgets import QGraphicsDropShadowEffect, QTreeView, QApplication, QTabWidget, QWidget, QVBoxLayout, QLabel
from PySide6.QtWebEngineWidgets import QWebEngineView
from config import *  # Import the config file
from widgets import * # Import the widgets file
from modules import * # Import the modules file
from Test import *

# In your main.py or wherever you manage the stacked widget
import numpy as np
from modules.Parameters import ParameterExtractor
from PySide6.QtWidgets import QLabel
import h5py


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
        
        
        #visualizer
        self.model_visualizer = ModelVisualizer(parent=self)

        CO2_Emission_Process = CO2EmissionProcess(parent=self)
        
        
        file_transformer = FileTransformer(parent=self)
        material_manager = MaterialsManagement(parent=self)
        
        
        
        # TopoLogy SubModule Plotting
        # TopologyPlotting.main(self)
        # TopoLogy SubModule Plotting
        # Parameter_Extractor = ParameterExtractor.main(self)
        
        # Setup TreeWidget for file management
        TopologyPlotting.main(self)
        # ParameterExtractor.setup_tree_widget(self)

        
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



class TreeSelectionManager(QObject):
    """
    A reusable class to manage tree table selection behavior.
    Automatically deselects items when clicking outside the tree widget.
    """
    
    def __init__(self, tree_widget):
        super().__init__()
        self.tree_widget = tree_widget
        
        # Install event filter on the application to catch clicks anywhere
        QApplication.instance().installEventFilter(self)
    
    def eventFilter(self, obj, event):
        if event.type() == QEvent.Type.MouseButtonPress:
            if isinstance(event, QMouseEvent):
                # Check if the click was outside our tree widget
                if not self._is_click_in_tree(event.globalPosition().toPoint()):
                    self.clear_selection()
        
        return super().eventFilter(obj, event)
    
    def _is_click_in_tree(self, global_pos):
        if not self.tree_widget.isVisible():
            return False
            
        # Convert global position to tree widget coordinates
        local_pos = self.tree_widget.mapFromGlobal(global_pos)
        
        # Check if the position is within the tree widget's rect
        return self.tree_widget.rect().contains(local_pos)
    
    def clear_selection(self):
        self.tree_widget.clearSelection()
    
    def disconnect(self):
        QApplication.instance().removeEventFilter(self)


        
        
if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())  # Change exec_() to exec()
    