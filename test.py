from PySide6.QtWidgets import (
    QApplication, QMainWindow, QTreeView, QFileSystemModel,
    QVBoxLayout, QWidget, QPushButton, QMessageBox, QHBoxLayout
)
from PySide6.QtCore import QDir, QModelIndex, Qt
import sys
import os
import shutil


class DragDropTreeView(QTreeView):
    def __init__(self, parent=None, handle_drop=None):
        super().__init__(parent)
        self.setDragEnabled(True)
        self.setAcceptDrops(True)
        self.setDropIndicatorShown(True)
        self.handle_drop = handle_drop

    def dragEnterEvent(self, event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
        else:
            super().dragEnterEvent(event)

    def dragMoveEvent(self, event):
        if event.mimeData().hasUrls():
            event.acceptProposedAction()
        else:
            super().dragMoveEvent(event)

    def dropEvent(self, event):
        if event.mimeData().hasUrls() and self.handle_drop:
            file_paths = [url.toLocalFile() for url in event.mimeData().urls()]
            self.handle_drop(file_paths)
            event.acceptProposedAction()
        else:
            super().dropEvent(event)


class TempFileManager(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Temporary File Organizer with Drag-and-Drop")
        self.setGeometry(100, 100, 1000, 600)

        # Temporary folder path
        self.temp_dir = "temp"
        if not os.path.exists(self.temp_dir):
            os.makedirs(self.temp_dir)

        # Source file system model
        self.source_model = QFileSystemModel()
        self.source_model.setRootPath("")
        self.source_tree_view = DragDropTreeView(handle_drop=None)
        self.source_tree_view.setModel(self.source_model)
        self.source_tree_view.setRootIndex(self.source_model.index(QDir.homePath()))
        self.source_tree_view.setSelectionMode(QTreeView.ExtendedSelection)

        # Temp folder file system model
        self.temp_model = QFileSystemModel()
        self.temp_model.setRootPath(self.temp_dir)
        self.temp_tree_view = DragDropTreeView(handle_drop=self.handle_drop_to_temp)
        self.temp_tree_view.setModel(self.temp_model)
        self.temp_tree_view.setRootIndex(self.temp_model.index(self.temp_dir))

        # Buttons
        self.clear_button = QPushButton("Clear Temp")
        self.clear_button.clicked.connect(self.clear_temp)

        # Layout
        layout = QHBoxLayout()
        layout.addWidget(self.source_tree_view)  # Source Tree View
        layout.addWidget(self.temp_tree_view)    # Temp Tree View

        button_layout = QVBoxLayout()
        button_layout.addWidget(self.clear_button)

        main_layout = QVBoxLayout()
        main_layout.addLayout(layout)
        main_layout.addLayout(button_layout)

        container = QWidget()
        container.setLayout(main_layout)
        self.setCentralWidget(container)

    def handle_drop_to_temp(self, file_paths):
        try:
            for file_path in file_paths:
                if os.path.isfile(file_path):
                    file_name = os.path.basename(file_path)
                    file_ext = os.path.splitext(file_name)[-1].lower()
                    section_folder = os.path.join(self.temp_dir, file_ext[1:].upper())

                    if not os.path.exists(section_folder):
                        os.makedirs(section_folder)

                    shutil.copy(file_path, section_folder)

            self.temp_model.setRootPath(self.temp_dir)
            QMessageBox.information(self, "Success", "Files moved to temp folder!")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to handle drop: {str(e)}")

    def clear_temp(self):
        try:
            shutil.rmtree(self.temp_dir)
            os.makedirs(self.temp_dir)  # Recreate the temp folder
            self.temp_model.setRootPath(self.temp_dir)
            QMessageBox.information(self, "Success", "Temporary folder cleared!")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to clear temp folder: {str(e)}")

    def closeEvent(self, event):
        try:
            shutil.rmtree(self.temp_dir)
        except Exception as e:
            print(f"Failed to delete temp folder: {str(e)}")
        event.accept()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = TempFileManager()
    window.show()
    sys.exit(app.exec())
