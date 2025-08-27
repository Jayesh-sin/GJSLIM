import sys
import os
import shutil
import csv
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QComboBox,
    QPushButton, QLineEdit, QFileDialog, QVBoxLayout,
    QHBoxLayout, QMessageBox
)

class FileTransformer(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("File Transformer")

        # Input Type Selection
        self.input_label = QLabel("Input Type:")
        self.input_type = QComboBox()
        self.input_type.addItems(["Text File (.txt)", "CSV File (.csv)"])

        # Input File Browser
        self.input_path = QLineEdit()
        self.input_path.setReadOnly(True)
        self.input_browse = QPushButton("Browse Input...")
        self.input_browse.clicked.connect(self.browse_input)

        # Output Format Selection
        self.output_label = QLabel("Output Format:")
        self.output_format = QComboBox()
        self.output_format.addItems(["Text File (.txt)", "CSV File (.csv)"])

        # Output File Browser
        self.output_path = QLineEdit()
        self.output_path.setReadOnly(True)
        self.output_browse = QPushButton("Browse Output...")
        self.output_browse.clicked.connect(self.browse_output)

        # Transform Button
        self.transform_button = QPushButton("Transform")
        self.transform_button.clicked.connect(self.transform_file)

        # Layouts
        input_layout = QHBoxLayout()
        input_layout.addWidget(self.input_label)
        input_layout.addWidget(self.input_type)
        input_layout.addWidget(self.input_path)
        input_layout.addWidget(self.input_browse)

        output_layout = QHBoxLayout()
        output_layout.addWidget(self.output_label)
        output_layout.addWidget(self.output_format)
        output_layout.addWidget(self.output_path)
        output_layout.addWidget(self.output_browse)

        main_layout = QVBoxLayout()
        main_layout.addLayout(input_layout)
        main_layout.addLayout(output_layout)
        main_layout.addWidget(self.transform_button)
        self.setLayout(main_layout)

    def browse_input(self):
        idx = self.input_type.currentIndex()
        if idx == 0:
            filt = "Text Files (*.txt)"
        else:
            filt = "CSV Files (*.csv)"
        path, _ = QFileDialog.getOpenFileName(self, "Select Input File", os.getcwd(), filt)
        if path:
            self.input_path.setText(path)

    def browse_output(self):
        idx = self.output_format.currentIndex()
        if idx == 0:
            filt = "Text Files (*.txt)"
            ext = ".txt"
        else:
            filt = "CSV Files (*.csv)"
            ext = ".csv"
        path, _ = QFileDialog.getSaveFileName(self, "Select Output File", os.getcwd(), filt)
        if path:
            if not path.lower().endswith(ext):
                path += ext
            self.output_path.setText(path)

    def transform_file(self):
        in_path = self.input_path.text().strip()
        out_path = self.output_path.text().strip()

        if not in_path or not out_path:
            QMessageBox.critical(self, "Error", "Please select both input and output files.")
            return
        if not os.path.exists(in_path):
            QMessageBox.critical(self, "Error", "Input file does not exist.")
            return

        in_ext = os.path.splitext(in_path)[1].lower()
        out_ext = os.path.splitext(out_path)[1].lower()

        try:
            # TXT -> CSV
            if in_ext == ".txt" and out_ext == ".csv":
                with open(in_path, 'r', encoding='utf-8') as f_in, \
                     open(out_path, 'w', newline='', encoding='utf-8') as f_out:
                    writer = csv.writer(f_out)
                    for line in f_in:
                        writer.writerow([line.rstrip('\n')])

            # CSV -> TXT
            elif in_ext == ".csv" and out_ext == ".txt":
                with open(in_path, 'r', encoding='utf-8') as f_in, \
                     open(out_path, 'w', encoding='utf-8') as f_out:
                    reader = csv.reader(f_in)
                    for row in reader:
                        f_out.write(' '.join(row) + '\n')

            # Same formats or other: copy
            else:
                shutil.copyfile(in_path, out_path)

            QMessageBox.information(self, "Success", "File transformed successfully!")
        except Exception as e:
            QMessageBox.critical(self, "Transformation Error", str(e))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = FileTransformer()
    window.resize(800, 150)
    window.show()
    sys.exit(app.exec())
