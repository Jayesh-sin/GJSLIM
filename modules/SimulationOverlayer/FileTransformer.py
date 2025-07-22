from main import *
from . HDFLoad import HDFLoader
from .TransformationManager import TransformationManager  

from PySide6.QtWidgets import QFileDialog, QMessageBox, QComboBox
from PySide6.QtCore import Signal, QObject


temp_dir = os.path.join(os.getcwd(), "temp", "filesTransformer")

class FileTransformer(QObject):
    """
    A class to transform file paths and names for simulation overlays.
    """
    
    # Signal to notify when files are selected
    fileSelected = Signal(str, str)  # path, file_type
   
    def __init__(self, parent=None):
        """
        Initializes the FileTransformer with an optional parent widget.
       
        Args:
            parent (QWidget, optional): The parent widget for this transformer. Defaults to None.
        """
        super().__init__(parent)
        self.parent = parent
        
        self.TransformationManager = TransformationManager()
        
        self.hdf_loader = HDFLoader(
            parent.hdfStructureTableWidget,
            parent.hdfDataTableWidget,
            parent
        )
        

        parent.loadHDFFileBtn.clicked.connect(self.hdf_loader.load_hdf_file)
        

        
        
        # File format definitions
        self.file_formats = {
            'ODB': {'extension': '*.odb', 'description': 'Abaqus Database Files'},
            'HDF': {'extension': '*.hdf', 'description': 'HDF Files'},
            'DAT': {'extension': '*.dat', 'description': 'Data Files'},
            'CSV': {'extension': '*.csv', 'description': 'CSV Files'},
            'TXT': {'extension': '*.txt', 'description': 'Text Files'},
            'JSON': {'extension': '*.json', 'description': 'JSON Files'},
            'XML': {'extension': '*.xml', 'description': 'XML Files'}
        }
        
        # Define output format dependencies based on input format
        self.format_dependencies = {
            'ODB': ['CSV', 'TXT', 'JSON', 'HDF'],  # ODB can convert to these formats
            'HDF': ['CSV', 'TXT', 'JSON', 'DAT'],  # HDF can convert to these formats
            'DAT': ['CSV', 'TXT', 'JSON', 'HDF'],  # DAT can convert to these formats
            'CSV': ['TXT', 'JSON', 'XML', 'HDF'],  # CSV can convert to these formats
            'TXT': ['CSV', 'JSON', 'XML', 'DAT'],  # TXT can convert to these formats
            'JSON': ['CSV', 'TXT', 'XML', 'HDF'],  # JSON can convert to these formats
            'XML': ['CSV', 'TXT', 'JSON', 'HDF']   # XML can convert to these formats
        }
        
        # Initialize references to None
        self.input_format_combo = None
        self.output_format_combo = None
        self.input_browse_btn = None
        self.output_browse_btn = None
        self.input_line_edit = None
        self.output_line_edit = None
        
        if not os.path.exists(temp_dir):
            # Attempt to create it if it doesn't exist, as files are saved here
            try:
                os.makedirs(temp_dir)
            except OSError as e:
                if self.parent:
                    QMessageBox.warning(self.parent, "Library Directory Missing",
                                    f"Cannot access or create library directory '{temp_dir}': {e}\n"
                                    "CSV files cannot be listed.")
                return
        
        # Initialize UI components if parent is provided
        if self.parent:
            self.setup_ui_components()
    
    def setup_ui_components(self):
        """
        Setup UI components and connect signals.
        """
        try:
            # Get references to UI components
            self.input_format_combo = getattr(self.parent, 'inputFileTransCombo', None)
            self.output_format_combo = getattr(self.parent, 'outputFileTransCombo', None)
            self.input_browse_btn = getattr(self.parent, 'inputFileTransBtn', None)
            self.output_browse_btn = getattr(self.parent, 'outputFileTransBtn', None)
            self.input_line_edit = getattr(self.parent, 'inputTransLineEdit', None)
            self.output_line_edit = getattr(self.parent, 'outputTansLineEdit', None)
            
            # Setup format combos
            self.setup_file_format_combos()
            
            # Connect browse buttons
            self.connect_browse_buttons()
            
            self.parent.fileTransformerBtn.clicked.connect(self.run_transformation)
            
        except Exception as e:
            if self.parent:
                QMessageBox.warning(self.parent, "Setup Error", f"Error setting up UI components: {e}")
    
    def setup_file_format_combos(self):
        """
        Setup the file format combo boxes with available formats.
        """
        if self.input_format_combo:
            self.populate_input_format_combo()
            # Connect input format change to update output formats
            self.input_format_combo.currentTextChanged.connect(self.on_input_format_changed)
        
        if self.output_format_combo:
            # Initially populate based on first input format
            self.update_output_formats()
    
    def populate_input_format_combo(self):
        """
        Populate the input format combo box with all available input formats.
        """
        if not self.input_format_combo:
            return
            
        self.input_format_combo.clear()
        for format_name in self.file_formats.keys():
            self.input_format_combo.addItem(format_name)
        
        # Set default selection to first format
        if self.input_format_combo.count() > 0:
            self.input_format_combo.setCurrentIndex(0)
    
    def on_input_format_changed(self, format_name):
        """
        Handle input format change signal.
        
        Args:
            format_name (str): The selected input format name
        """
        self.update_output_formats(format_name)
    
    def update_output_formats(self, input_format=None):
        """
        Update output format combo box based on selected input format.
        
        Args:
            input_format (str): Selected input format. If None, uses current selection.
        """
        if not self.output_format_combo:
            return
        
        # Get current input format
        if input_format is None and self.input_format_combo:
            input_format = self.input_format_combo.currentText()
        
        if not input_format:
            return
        
        # Clear current output formats
        self.output_format_combo.clear()
        
        # Get available output formats for the selected input format
        if input_format in self.format_dependencies:
            available_outputs = self.format_dependencies[input_format]
            for output_format in available_outputs:
                self.output_format_combo.addItem(output_format)
        
        # Set default selection to first available output format
        if self.output_format_combo.count() > 0:
            self.output_format_combo.setCurrentIndex(0)
    
    def connect_browse_buttons(self):
        """
        Connect browse buttons to their respective functions.
        """
        if self.input_browse_btn:
            self.input_browse_btn.clicked.connect(self.browse_input_file)
        
        if self.output_browse_btn:
            self.output_browse_btn.clicked.connect(self.browse_output_file)
    
    def get_file_filter(self, format_name):
        """
        Get the file filter string for QFileDialog based on format name.
        
        Args:
            format_name (str): The format name from combo box
            
        Returns:
            str: File filter string for QFileDialog
        """
        if format_name in self.file_formats:
            format_info = self.file_formats[format_name]
            return f"{format_info['description']} ({format_info['extension']})"
        return None
    
    def browse_input_file(self):
        """
        Open file dialog for input file selection based on selected format.
        """
        if not self.input_format_combo or not self.input_line_edit:
            if self.parent:
                QMessageBox.warning(self.parent, "Error", "Input components not found!")
            return
        
        selected_format = self.input_format_combo.currentText()
        file_filter = self.get_file_filter(selected_format)
        
        if not file_filter:
            if self.parent:
                QMessageBox.warning(self.parent, "Error", "Invalid file format selected!")
            return
        
        # Get current path from line edit as starting directory
        current_path = self.input_line_edit.text().strip()
        start_dir = os.path.dirname(current_path) if current_path and os.path.exists(current_path) else temp_dir
        
        file_path, _ = QFileDialog.getOpenFileName(
            self.parent,
            f"Select Input File ({selected_format})",
            start_dir,
            file_filter
        )
        
        if file_path:
            self.input_line_edit.setText(file_path)
            # Emit signal
            self.fileSelected.emit(file_path, 'input')
    
    def browse_output_file(self):
        """
        Open file dialog for output file selection based on selected format.
        """
        if not self.output_format_combo or not self.output_line_edit:
            if self.parent:
                QMessageBox.warning(self.parent, "Error", "Output components not found!")
            return
        
        selected_format = self.output_format_combo.currentText()
        file_filter = self.get_file_filter(selected_format)
        
        if not file_filter:
            if self.parent:
                QMessageBox.warning(self.parent, "Error", "Invalid file format selected!")
            return
        
        # Get current path from line edit as starting directory
        current_path = self.output_line_edit.text().strip()
        start_dir = os.path.dirname(current_path) if current_path and os.path.exists(current_path) else temp_dir
        
        file_path, _ = QFileDialog.getSaveFileName(
            self.parent,
            f"Select Output File ({selected_format})",
            start_dir,
            file_filter
        )
        
        if file_path:
            self.output_line_edit.setText(file_path)
            # Emit signal
            self.fileSelected.emit(file_path, 'output')
    
    def add_custom_format(self, format_name, extension, description, input_dependencies=None, output_dependencies=None):
        """
        Add a custom file format to the available formats.
        
        Args:
            format_name (str): Display name for the format
            extension (str): File extension pattern (e.g., '*.xyz')
            description (str): Description of the file type
            input_dependencies (list): List of formats this can convert FROM (optional)
            output_dependencies (list): List of formats this can convert TO (optional)
        """
        self.file_formats[format_name] = {
            'extension': extension,
            'description': description
        }
        
        # Add to format dependencies if specified
        if output_dependencies:
            self.format_dependencies[format_name] = output_dependencies
        
        # Add this format as an output option for specified input formats
        if input_dependencies:
            for input_format in input_dependencies:
                if input_format in self.format_dependencies:
                    if format_name not in self.format_dependencies[input_format]:
                        self.format_dependencies[input_format].append(format_name)
                else:
                    self.format_dependencies[input_format] = [format_name]
        
        # Refresh combo boxes if they exist
        if self.input_format_combo:
            self.populate_input_format_combo()
        
        if self.output_format_combo:
            self.update_output_formats()
    
    def remove_format(self, format_name):
        """
        Remove a file format from available formats.
        
        Args:
            format_name (str): Name of the format to remove
        """
        if format_name in self.file_formats:
            del self.file_formats[format_name]
        
        # Remove from format dependencies
        if format_name in self.format_dependencies:
            del self.format_dependencies[format_name]
        
        # Remove from other formats' output options
        for input_format in self.format_dependencies:
            if format_name in self.format_dependencies[input_format]:
                self.format_dependencies[input_format].remove(format_name)
        
        # Refresh combo boxes if they exist
        if self.input_format_combo:
            self.populate_input_format_combo()
        
        if self.output_format_combo:
            self.update_output_formats()
    
    def get_selected_input_format(self):
        """
        Get the currently selected input file format.
        
        Returns:
            str: Selected format name or None
        """
        if self.input_format_combo:
            return self.input_format_combo.currentText()
        return None
    
    def get_selected_output_format(self):
        """
        Get the currently selected output file format.
        
        Returns:
            str: Selected format name or None
        """
        if self.output_format_combo:
            return self.output_format_combo.currentText()
        return None
    
    def get_available_output_formats(self, input_format):
        """
        Get available output formats for a given input format.
        
        Args:
            input_format (str): The input format name
            
        Returns:
            list: List of available output format names
        """
        if input_format in self.format_dependencies:
            return self.format_dependencies[input_format].copy()
        return []
    
    def set_format_dependency(self, input_format, output_formats):
        """
        Set the output format dependencies for an input format.
        
        Args:
            input_format (str): The input format name
            output_formats (list): List of available output format names
        """
        if input_format in self.file_formats:
            self.format_dependencies[input_format] = output_formats.copy()
            
            # Update output combo if current input format matches
            if (self.input_format_combo and 
                self.input_format_combo.currentText() == input_format):
                self.update_output_formats()
    
    def validate_file_format(self, file_path, expected_format):
        """
        Validate if a file matches the expected format.
        
        Args:
            file_path (str): Path to the file
            expected_format (str): Expected format name
            
        Returns:
            bool: True if file matches format, False otherwise
        """
        if not file_path:
            return False
        
        if expected_format in self.file_formats:
            extension = self.file_formats[expected_format]['extension']
            # Remove the '*' from extension pattern
            expected_ext = extension.replace('*', '').lower()
            file_ext = os.path.splitext(file_path)[1].lower()
            return file_ext == expected_ext
        
        return False
    
    
    def run_transformation(self):
        """
        Run the actual file transformation using TransformationManager.
        """
        input_path = self.input_line_edit.text().strip()
        output_path = self.output_line_edit.text().strip()
        input_format = self.get_selected_input_format()
        output_format = self.get_selected_output_format()

        if not input_path or not output_path:
            QMessageBox.warning(self.parent, "Missing Input", "Please select both input and output files.")
            return

        try:
            self.TransformationManager.transform(input_format, output_format, input_path, output_path)
            QMessageBox.information(self.parent, "Success", f"Transformed {input_format} → {output_format} successfully.")
        except Exception as e:
            QMessageBox.critical(self.parent, "Error", f"Transformation failed:\n{str(e)}")