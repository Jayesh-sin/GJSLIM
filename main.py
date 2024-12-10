import os
import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QLabel, QSizeGrip

from PySide6.QtCore import Qt, QRect, QPoint
from PySide6.QtGui import QMouseEvent, QCursor, QColor
from PySide6.QtWidgets import QGraphicsDropShadowEffect

from config import *  # Import the config file
from widgets import * # Import the widgets file
# Fix High DPI and Scale above 100%
os.environ["QT_FONT_DPI"] = "96" # FIX Problem for High DPI and Scale above 100%
Widgets = None


class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)  # Set up the UI
        # Now you can access UI elements, like buttons, labels, etc.
        # Example: self.pushButton.clicked.connect(self.some_function)
        self.ui = Ui_MainWindow()  # Access
        
        global Widgets
    
        
        
        # SET up Main Window
        Functions.uiDefinations(self)
        
        # Clicke Button Function
        Functions.uiButtons(self)
        
    # RESIZE EVENTS
    def resizeEvent(self, event):
        # Update Size Grips
        Functions.resize_grips(self)

        
        


    def some_function(self):
        print("Button clicked!")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())  # Change exec_() to exec()