from PySide6.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout
from PySide6.QtCore import Qt, QRect

class Window(QWidget):
    def __init__(self):
        super().__init__()

        # 1) Frameless top-level with translucent background
        self.setWindowFlags(Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_TranslucentBackground, True)

        # 2) Opaque/styled inner container (critical)
        self.container = QWidget(self)
        self.container.setObjectName("container")
        self.container.setAttribute(Qt.WA_StyledBackground, True)  # allow stylesheet to paint background

        # 3) Styles: opaque container + button hover/pressed states
        self.container.setStyleSheet("""
            #container {
                background: #1e1f22;      /* opaque */
                border-radius: 14px;      /* rounded corners */
            }
            QPushButton {
                background: #2c2f33;
                color: #ffffff;
                border: 1px solid #3c3f44;
                padding: 8px 14px;
                border-radius: 8px;
            }
            QPushButton:hover {
                background: #3a3f45;      /* hover now visible */
            }
            QPushButton:pressed {
                background: #2b2f34;
            }
            QPushButton:disabled {
                background: #2c2f33;
                color: #777;
                border-color: #333;
            }
        """)

        # 4) Content on the container
        btn1 = QPushButton("Hover me", self.container)
        btn2 = QPushButton("And me", self.container)

        layout = QVBoxLayout(self.container)
        layout.setContentsMargins(16, 16, 16, 16)  # space for rounded corners
        layout.setSpacing(10)
        layout.addWidget(btn1)
        layout.addWidget(btn2)

        # Initial sizing
        self.resize(360, 200)
        self._layout_container()

    def _layout_container(self):
        # Fill the window; keep margins if you want a shadow gap around the rounded rect
        self.container.setGeometry(QRect(0, 0, self.width(), self.height()))

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self._layout_container()

if __name__ == "__main__":
    import sys
    app = QApplication(sys.argv)
    w = Window()
    w.show()
    sys.exit(app.exec())
