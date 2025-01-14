from main import *
import shutil
import os


class DataCollector:
    
    
    @staticmethod
    def show_info_dialog(self):
        """Show the information dialog"""
        dialog = InfoDialog(self)
        dialog.exec()
    
    @staticmethod
    def main(main_window):
        """Initialize the data collector functionality
        Args:
            main_window: The main window instance containing the UI elements
        """
        # Store main window reference
        self = main_window
        
        # Initialize temp directory
        self.temp_dir = "temp"
        try:
            if not os.path.exists(self.temp_dir):
                os.makedirs(self.temp_dir, mode=0o777)
            os.chmod(self.temp_dir, 0o777)
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to create/access temp directory: {str(e)}")
            return

        # Initialize models
        self.model = QFileSystemModel()
        self.model.setRootPath("")
        
        self.loadModel = QFileSystemModel()
        self.loadModel.setRootPath(self.temp_dir)
        
        # Configure tree views
        self.driveTreeView.setModel(self.model)
        self.driveTreeView.setRootIndex(self.model.index(""))
        
        self.loadTreeView.setModel(self.loadModel)
        self.loadTreeView.setRootIndex(self.loadModel.index(self.temp_dir))
        
        # Drive tree view settings
        self.driveTreeView.setSortingEnabled(True)
        self.driveTreeView.setColumnWidth(0, 500)
        self.driveTreeView.setHeaderHidden(False)
        self.driveTreeView.setAnimated(True)
        self.driveTreeView.setSelectionMode(QTreeView.ExtendedSelection)
        self.driveTreeView.setDragEnabled(True)
        self.driveTreeView.setAcceptDrops(True)
        self.driveTreeView.setDropIndicatorShown(True)
        
        # Load tree view settings        
        self.loadTreeView.setSortingEnabled(True)
        self.loadTreeView.setColumnWidth(0, 500)
        self.loadTreeView.setHeaderHidden(False)
        self.loadTreeView.setAnimated(True)
        self.loadTreeView.setSelectionMode(QTreeView.ExtendedSelection)
        self.loadTreeView.setDragEnabled(True)
        self.loadTreeView.setAcceptDrops(True)
        self.loadTreeView.setDropIndicatorShown(True)
        self.loadTreeView.viewport().setProperty("cursor", QCursor(Qt.CursorShape.ArrowCursor))

        # Set up drag and drop event handlers for loadTreeView
        def handle_loadview_drag_enter(event):
            if event.mimeData().hasUrls():
                event.acceptProposedAction()
            else:
                event.ignore()

        def handle_loadview_drag_move(event):
            if event.mimeData().hasUrls():
                event.acceptProposedAction()
            else:
                event.ignore()

        def handle_loadview_drop(event):
            if event.mimeData().hasUrls():
                file_paths = [url.toLocalFile() for url in event.mimeData().urls()]
                DataCollector.handle_drop_to_temp(self, file_paths)
                event.acceptProposedAction()
            else:
                event.ignore()

        # Connect drag and drop events
        self.loadTreeView.dragEnterEvent = handle_loadview_drag_enter
        self.loadTreeView.dragMoveEvent = handle_loadview_drag_move
        self.loadTreeView.dropEvent = handle_loadview_drop

        # Connect buttons
        self.importToolBtn.clicked.connect(lambda: DataCollector.import_button_clicked(self))
        self.clearToolBtn.clicked.connect(lambda: DataCollector.clear_temp(self))
        self.deleteToolBtn.clicked.connect(lambda: DataCollector.delete_selected_files(self))
        self.infoToolBtn.clicked.connect(lambda: DataCollector.show_info_dialog(self))
        self.saveToolBtn.clicked.connect(lambda: DataCollector.save_selected_files(self))
            
        # Store cleanup method in main window for access during close
        self.cleanup_temp = lambda: DataCollector.cleanup_temp(self)


    
    @staticmethod
    def delete_selected_files(self):
        """Delete selected files in the loadTreeView"""
        selected_indexes = self.loadTreeView.selectionModel().selectedIndexes()
        if not selected_indexes:
            QMessageBox.warning(self, "Warning", "No files selected!")
            return

        # Filter only the first column indexes to avoid processing the same file multiple times
        selected_indexes = [index for index in selected_indexes if index.column() == 0]

        # Confirm deletion
        if len(selected_indexes) == 1:
            msg = "Are you sure you want to delete the selected file?"
        else:
            msg = f"Are you sure you want to delete {len(selected_indexes)} selected items?"
            
        reply = QMessageBox.question(self, 'Confirm Deletion', msg, 
                                QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
        
        if reply == QMessageBox.No:
            return

        files_deleted = 0
        for index in selected_indexes:
            try:
                file_path = self.loadModel.filePath(index)
                if os.path.exists(file_path):
                    if os.path.isfile(file_path):
                        os.chmod(file_path, 0o777)  # Set permissions to allow deletion
                        os.remove(file_path)
                        files_deleted += 1
                    elif os.path.isdir(file_path):
                        # Only delete empty directories
                        if not os.listdir(file_path):
                            os.chmod(file_path, 0o777)
                            os.rmdir(file_path)
                            files_deleted += 1
                        else:
                            QMessageBox.warning(self, "Warning", 
                                            f"Directory not empty: {os.path.basename(file_path)}")
                            
            except PermissionError:
                QMessageBox.warning(self, "Warning", 
                                f"Permission denied for: {os.path.basename(file_path)}")
            except Exception as e:
                QMessageBox.warning(self, "Warning", 
                                f"Failed to delete {os.path.basename(file_path)}: {str(e)}")

        if files_deleted > 0:
            DataCollector.refresh_load_view(self)
            QMessageBox.information(self, "Success", 
                                f"{files_deleted} item{'s' if files_deleted > 1 else ''} deleted successfully!")
            
    @staticmethod
    def cleanup_temp(self):
        """Clean up temporary directory"""
        try:
            if os.path.exists(self.temp_dir):
                shutil.rmtree(self.temp_dir)
                print("Temporary directory cleaned up successfully")
        except Exception as e:
            print(f"Failed to delete temp folder: {str(e)}")

    @staticmethod
    def refresh_load_view(self):
        """Refresh the load view completely"""
        self.loadModel = QFileSystemModel()
        self.loadModel.setRootPath(self.temp_dir)
        self.loadTreeView.setModel(self.loadModel)
        self.loadTreeView.setRootIndex(self.loadModel.index(self.temp_dir))

    @staticmethod
    def import_button_clicked(self):
        selected_indexes = self.driveTreeView.selectionModel().selectedIndexes()
        if not selected_indexes:
            QMessageBox.warning(self, "Warning", "No files selected!")
            return

        selected_indexes = [index for index in selected_indexes if index.column() == 0]

        files_imported = 0
        for index in selected_indexes:
            if not self.model.isDir(index):
                try:
                    file_path = self.model.filePath(index)
                    file_name = os.path.basename(file_path)
                    file_ext = os.path.splitext(file_name)[-1].lower()
                    
                    if file_ext:
                        section_folder = os.path.join(self.temp_dir, file_ext[1:].upper())
                        
                        if not os.path.exists(section_folder):
                            os.makedirs(section_folder, mode=0o777)
                        os.chmod(section_folder, 0o777)
                            
                        dest_path = os.path.join(section_folder, file_name)
                        shutil.copy2(file_path, dest_path)
                        files_imported += 1
                            
                except PermissionError:
                    QMessageBox.warning(self, "Warning", f"Permission denied for file: {file_path}")
                except Exception as e:
                    QMessageBox.warning(self, "Warning", f"Failed to import file {file_path}: {str(e)}")

        if files_imported > 0:
            DataCollector.refresh_load_view(self)
            QMessageBox.information(self, "Success", f"{files_imported} files imported successfully!")
        else:
            QMessageBox.warning(self, "Warning", "No files were imported.")

    @staticmethod
    def clear_temp(self):
        try:
            # Remove all files and subdirectories
            for root, dirs, files in os.walk(self.temp_dir, topdown=False):
                for name in files:
                    file_path = os.path.join(root, name)
                    os.chmod(file_path, 0o777)
                    os.remove(file_path)
                for name in dirs:
                    dir_path = os.path.join(root, name)
                    os.chmod(dir_path, 0o777)
                    os.rmdir(dir_path)
            
            # Ensure the temp directory exists with proper permissions
            if not os.path.exists(self.temp_dir):
                os.makedirs(self.temp_dir, mode=0o777)
            os.chmod(self.temp_dir, 0o777)
            
            # Refresh the view completely
            DataCollector.refresh_load_view(self)
            
            QMessageBox.information(self, "Success", "Temporary folder cleared!")
        except PermissionError:
            QMessageBox.critical(self, "Error", "Permission denied. Cannot clear temp folder.")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to clear temp folder: {str(e)}")
            
    @staticmethod
    def closeEvent(self, event):
        try:
            shutil.rmtree(self.temp_dir)
        except Exception as e:
            print(f"Failed to delete temp folder: {str(e)}")
        event.accept()
        
    @staticmethod
    def handle_drop_to_temp(self, file_paths):
        """Handle files dropped onto the temp directory view"""
        files_imported = 0
        for file_path in file_paths:
            try:
                if os.path.isfile(file_path):  # Only process files, not directories
                    file_name = os.path.basename(file_path)
                    file_ext = os.path.splitext(file_name)[-1].lower()
                    
                    if file_ext:
                        section_folder = os.path.join(self.temp_dir, file_ext[1:].upper())
                        
                        if not os.path.exists(section_folder):
                            os.makedirs(section_folder, mode=0o777)
                        os.chmod(section_folder, 0o777)
                            
                        dest_path = os.path.join(section_folder, file_name)
                        shutil.copy2(file_path, dest_path)
                        files_imported += 1
                            
            except PermissionError:
                QMessageBox.warning(self, "Warning", f"Permission denied for file: {file_path}")
            except Exception as e:
                QMessageBox.warning(self, "Warning", f"Failed to import file {file_path}: {str(e)}")

        if files_imported > 0:
            DataCollector.refresh_load_view(self)
            QMessageBox.information(self, "Success", f"{files_imported} files imported successfully!")
    @staticmethod
    def save_selected_files(self):
        """Save selected files from loadTreeView to result folder"""
        selected_indexes = self.loadTreeView.selectionModel().selectedIndexes()
        if not selected_indexes:
            QMessageBox.warning(self, "Warning", "No files selected!")
            return

        # Filter only the first column indexes to avoid processing the same file multiple times
        selected_indexes = [index for index in selected_indexes if index.column() == 0]

        # Create result directory at same level as temp
        result_dir = os.path.join(os.path.dirname(self.temp_dir), "result")
        try:
            if not os.path.exists(result_dir):
                os.makedirs(result_dir, mode=0o777)
            os.chmod(result_dir, 0o777)
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Failed to create result directory: {str(e)}")
            return

        files_saved = 0
        for index in selected_indexes:
            try:
                source_path = self.loadModel.filePath(index)
                if os.path.isfile(source_path):  # Only process files, not directories
                    file_name = os.path.basename(source_path)
                    dest_path = os.path.join(result_dir, file_name)
                    
                    # Check if file already exists in result directory
                    if os.path.exists(dest_path):
                        reply = QMessageBox.question(self, 'File Exists', 
                                                f'File "{file_name}" already exists. Do you want to replace it?',
                                                QMessageBox.Yes | QMessageBox.No, QMessageBox.No)
                        if reply == QMessageBox.No:
                            continue

                    # Copy the file
                    shutil.copy2(source_path, dest_path)
                    files_saved += 1

            except PermissionError:
                QMessageBox.warning(self, "Warning", f"Permission denied for file: {os.path.basename(source_path)}")
            except Exception as e:
                QMessageBox.warning(self, "Warning", f"Failed to save file {os.path.basename(source_path)}: {str(e)}")

        if files_saved > 0:
            QMessageBox.information(self, "Success", 
                                f"{files_saved} file{'s' if files_saved > 1 else ''} saved to result folder!")
        else:
            QMessageBox.warning(self, "Warning", "No files were saved.")
            

class InfoDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Functionality Information")
        self.setMinimumWidth(400)
        
        layout = QVBoxLayout()
        
        # Create title label with bold font
        title_font = QFont()
        title_font.setBold(True)
        title_font.setPointSize(12)
        
        title = QLabel("File Manager Functionality")
        title.setFont(title_font)
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        # Add important notice
        notice = QLabel("\nIMPORTANT: Files must be imported for further analysis!")
        notice.setStyleSheet("color: red;")
        notice.setAlignment(Qt.AlignCenter)
        layout.addWidget(notice)
        
        # Add button descriptions using a simpler approach
        button_font = QFont()
        button_font.setBold(True)
        
        # Add descriptions with proper formatting
        descriptions = [
            ("Button Functions", True),
            ("1. Import Button", True),
            ("• Allows you to import selected files from the drive view", False),
            ("• Files are automatically organized by extension", False),
            ("2. Delete Button", True),
            ("• Deletes selected files from the imported files view", False),
            ("• Asks for confirmation before deletion", False),
            ("3. Clear Button", True),
            ("• Removes all imported files", False),
            ("• Cleans the entire temporary directory", False),
            ("4. Save Button", True),
            ("• Saves the imported files for further analysis", False),
            ("• Ensures data is ready for processing", False)
        ]
        
        for text, is_title in descriptions:
            label = QLabel(text)
            if is_title:
                label.setFont(button_font)
            if not is_title:
                label.setContentsMargins(20, 0, 0, 0)  # Add indentation for non-titles
            layout.addWidget(label)
        
        # Add OK button
        ok_button = QPushButton("OK")
        ok_button.clicked.connect(self.accept)
        layout.addWidget(ok_button, alignment=Qt.AlignCenter)
        
        self.setLayout(layout)