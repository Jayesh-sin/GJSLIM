#!/usr/bin/env python3
"""
PySide6 HDF5 Inspector — browse an HDF5 file and export a JSON "structure" for AI.

Usage:
    python hdf5_inspector.py

Requires:
    pip install PySide6 h5py numpy
"""

from __future__ import annotations
import json
import os
from typing import Any, Dict, List, Tuple, Union

import numpy as np
import h5py

from PySide6.QtCore import Qt, QMimeData, QSize
from PySide6.QtGui import QIcon, QAction, QDragEnterEvent, QDropEvent, QClipboard
from PySide6.QtWidgets import (
    QApplication, QMainWindow, QFileDialog, QWidget, QVBoxLayout, QHBoxLayout,
    QTreeWidget, QTreeWidgetItem, QTextEdit, QPushButton, QSplitter, QLabel,
    QMessageBox, QStatusBar, QSizePolicy, QToolBar
)


# ----------------------------- HDF5 -> JSON structure -----------------------------

def _jsonable_scalar(v: Any) -> Any:
    """Convert single values to JSON-friendly scalars (without heavy payloads)."""
    if isinstance(v, (str, int, float, bool)) or v is None:
        return v
    if isinstance(v, bytes):
        # Try decode, otherwise show length
        try:
            return v.decode("utf-8", errors="replace")
        except Exception:
            return f"<bytes:{len(v)}>"
    if isinstance(v, (np.generic,)):
        return np.asarray(v).item()
    return str(v)


def summarize_attr_value(v: Any, max_len: int = 120) -> Any:
    """
    Summarize attribute values without dumping huge arrays.
    - Scalars -> scalar
    - Small 1D arrays -> first few items + shape/dtype
    - Large arrays -> {shape, dtype, sample}
    - Bytes -> utf-8 string (safe)
    """
    try:
        arr = np.asarray(v)
    except Exception:
        return _jsonable_scalar(v)

    if arr.ndim == 0:
        return _jsonable_scalar(arr.item())

    # Non-scalar: summarize
    summary = {
        "_kind": "ndarray",
        "shape": tuple(int(s) for s in arr.shape),
        "dtype": str(arr.dtype),
    }
    flat = arr.ravel()
    sample = flat[: min(8, flat.size)]
    sample_list = [ _jsonable_scalar(x) for x in sample.tolist() ]
    sample_str = json.dumps(sample_list, ensure_ascii=False)
    if len(sample_str) > max_len:
        sample_str = sample_str[: max_len - 3] + "..."
    summary["sample"] = sample_str
    return summary


def collect_attrs(h5obj: Union[h5py.Group, h5py.Dataset]) -> Dict[str, Any]:
    attrs = {}
    for k, v in h5obj.attrs.items():
        try:
            attrs[str(k)] = summarize_attr_value(v)
        except Exception as e:
            attrs[str(k)] = f"<attr-error: {e}>"
    return attrs


def dataset_meta(dset: h5py.Dataset) -> Dict[str, Any]:
    meta = {
        "type": "dataset",
        "shape": tuple(int(s) for s in dset.shape) if dset.shape is not None else None,
        "dtype": str(dset.dtype),
        "size": int(np.prod(dset.shape)) if dset.shape else None,
        "compression": dset.compression,
        "compression_opts": dset.compression_opts,
        "shuffle": bool(getattr(dset, "shuffle", False)),
        "fletcher32": bool(getattr(dset, "fletcher32", False)),
        "chunks": tuple(int(c) for c in dset.chunks) if dset.chunks else None,
        "fillvalue": _jsonable_scalar(getattr(dset, "fillvalue", None)),
        "attrs": collect_attrs(dset),
    }
    return meta


def group_meta(group: h5py.Group) -> Dict[str, Any]:
    return {
        "type": "group",
        "attrs": collect_attrs(group),
        "children": {}  # filled by traversal
    }


def build_hdf_structure(h5: h5py.File) -> Dict[str, Any]:
    """
    Build a nested dict describing the HDF5 contents without reading dataset values.
    """
    root = group_meta(h5)

    def visit(name: str, obj: Union[h5py.Group, h5py.Dataset]):
        # parent path (posix-like)
        parent_path = "/" if name.count("/") == 0 else "/" + "/".join(name.split("/")[:-1])
        key = name.split("/")[-1] if "/" in name else name

        # Navigate to parent in 'root'
        parent_node = root
        if parent_path != "/":
            parts = [p for p in parent_path.split("/") if p]
            for p in parts:
                parent_node = parent_node["children"][p]

        if isinstance(obj, h5py.Group):
            parent_node["children"][key] = group_meta(obj)
        else:
            parent_node["children"][key] = dataset_meta(obj)

    # Walk the file
    h5.visititems(visit)
    return root


# ----------------------------- GUI -----------------------------

class HDF5Inspector(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("HDF5 Inspector — PySide6")
        self.setMinimumSize(1000, 650)
        self.setAcceptDrops(True)

        self.file_path: str | None = None
        self.h5: h5py.File | None = None
        self.structure: Dict[str, Any] | None = None

        self._make_ui()

    # ----- UI setup -----
    def _make_ui(self):
        toolbar = QToolBar("Main")
        toolbar.setIconSize(QSize(18, 18))
        self.addToolBar(toolbar)

        act_open = QAction("Open HDF5…", self)
        act_open.triggered.connect(self.open_file_dialog)
        toolbar.addAction(act_open)

        act_export = QAction("Export JSON…", self)
        act_export.triggered.connect(self.export_json)
        toolbar.addAction(act_export)

        act_copy = QAction("Copy JSON", self)
        act_copy.triggered.connect(self.copy_json)
        toolbar.addAction(act_copy)

        act_close = QAction("Close File", self)
        act_close.triggered.connect(self.close_file)
        toolbar.addAction(act_close)

        # Central
        central = QWidget()
        layout = QVBoxLayout(central)

        # Path label
        self.path_label = QLabel("Drop an .h5/.hdf5 here or click “Open HDF5…”")
        self.path_label.setStyleSheet("color: #666;")
        layout.addWidget(self.path_label)

        splitter = QSplitter(Qt.Horizontal)

        # Tree
        self.tree = QTreeWidget()
        self.tree.setHeaderLabels(["Name", "Type", "Shape / Members", "DType / Notes"])
        self.tree.itemSelectionChanged.connect(self._on_selection_changed)
        splitter.addWidget(self.tree)

        # Right panel: details + JSON preview
        right_panel = QWidget()
        rlayout = QVBoxLayout(right_panel)

        self.details = QTextEdit()
        self.details.setReadOnly(True)
        self.details.setPlaceholderText("Select a node to see details (attributes & metadata).")
        rlayout.addWidget(self.details, 3)

        self.json_view = QTextEdit()
        self.json_view.setReadOnly(True)
        self.json_view.setPlaceholderText("File JSON structure will appear here.")
        rlayout.addWidget(self.json_view, 2)

        splitter.addWidget(right_panel)
        splitter.setStretchFactor(0, 3)
        splitter.setStretchFactor(1, 4)
        layout.addWidget(splitter, 1)

        self.setCentralWidget(central)
        self.setStatusBar(QStatusBar())

    # ----- Drag & drop -----
    def dragEnterEvent(self, event: QDragEnterEvent):
        if event.mimeData().hasUrls():
            for url in event.mimeData().urls():
                if url.toLocalFile().lower().endswith((".h5", ".hdf5", ".hdf")):
                    event.acceptProposedAction()
                    return
        event.ignore()

    def dropEvent(self, event: QDropEvent):
        for url in event.mimeData().urls():
            p = url.toLocalFile()
            if p.lower().endswith((".h5", ".hdf5", ".hdf")):
                self.load_file(p)
                break

    # ----- File handling -----
    def open_file_dialog(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "Open HDF5 File", "", "HDF5 Files (*.h5 *.hdf5 *.hdf);;All Files (*)"
        )
        if path:
            self.load_file(path)

    def load_file(self, path: str):
        try:
            if self.h5 is not None:
                self.h5.close()
        except Exception:
            pass

        try:
            h5 = h5py.File(path, "r")
        except Exception as e:
            QMessageBox.critical(self, "Open Error", f"Failed to open file:\n{e}")
            return

        self.h5 = h5
        self.file_path = path
        self.path_label.setText(f"Opened: {os.path.abspath(path)}")
        self.statusBar().showMessage("Reading structure…")

        try:
            self.structure = build_hdf_structure(h5)
        except Exception as e:
            QMessageBox.critical(self, "Parse Error", f"Failed to read structure:\n{e}")
            self.structure = None
            self.tree.clear()
            self.json_view.clear()
            self.details.clear()
            return

        # Populate tree and JSON view
        self.populate_tree()
        self.show_json()
        self.statusBar().showMessage("Ready.", 5000)

    def close_file(self):
        if self.h5 is not None:
            try:
                self.h5.close()
            except Exception:
                pass
        self.h5 = None
        self.file_path = None
        self.structure = None
        self.tree.clear()
        self.json_view.clear()
        self.details.clear()
        self.path_label.setText("Drop an .h5/.hdf5 here or click “Open HDF5…”")
        self.statusBar().showMessage("File closed.", 3000)

    # ----- Tree population -----
    def populate_tree(self):
        self.tree.clear()
        if not self.structure:
            return

        root_item = QTreeWidgetItem(["/", "group", "", "root"])
        root_item.setData(0, Qt.UserRole, ("/", self.structure))
        self.tree.addTopLevelItem(root_item)
        self._add_children(root_item, self.structure.get("children", {}))
        self.tree.expandItem(root_item)
        self.tree.resizeColumnToContents(0)

    def _add_children(self, parent_item: QTreeWidgetItem, children: Dict[str, Any]):
        for name, meta in children.items():
            if meta.get("type") == "group":
                item = QTreeWidgetItem([name, "group", f'{len(meta.get("children", {}))} members', ""])
                item.setData(0, Qt.UserRole, (self._full_path(parent_item, name), meta))
                parent_item.addChild(item)
                self._add_children(item, meta.get("children", {}))
            else:
                shape = meta.get("shape")
                dtype = meta.get("dtype")
                shape_str = "×".join(str(s) for s in shape) if shape else "—"
                item = QTreeWidgetItem([name, "dataset", shape_str, str(dtype)])
                item.setData(0, Qt.UserRole, (self._full_path(parent_item, name), meta))
                parent_item.addChild(item)

    def _full_path(self, parent_item: QTreeWidgetItem, child_name: str) -> str:
        # Reconstruct path by walking up
        names = [child_name]
        cur = parent_item
        while cur is not None and cur.parent() is not None:
            names.append(cur.text(0))
            cur = cur.parent()
        # Now at root ("/"), build POSIX path
        parts = [n for n in reversed(names) if n not in ("/", "")]
        return "/" + "/".join(parts)

    # ----- Selection handling -----
    def _on_selection_changed(self):
        items = self.tree.selectedItems()
        if not items:
            self.details.clear()
            return
        item = items[0]
        path, meta = item.data(0, Qt.UserRole)
        self.details.setPlainText(self._format_meta(path, meta))

    def _format_meta(self, path: str, meta: Dict[str, Any]) -> str:
        pretty = json.dumps(meta, indent=2, ensure_ascii=False)
        return f"Path: {path}\n\n{pretty}"

    # ----- JSON output -----
    def show_json(self):
        if not self.structure:
            self.json_view.clear()
            return

        payload = {
            "file": os.path.basename(self.file_path) if self.file_path else None,
            "structure": self.structure
        }
        self.json_view.setPlainText(json.dumps(payload, indent=2, ensure_ascii=False))

    def export_json(self):
        if not self.structure:
            QMessageBox.information(self, "No Data", "Load an HDF5 file first.")
            return

        default_name = "hdf_structure.json"
        if self.file_path:
            base = os.path.splitext(os.path.basename(self.file_path))[0]
            default_name = f"{base}_structure.json"

        path, _ = QFileDialog.getSaveFileName(
            self, "Export JSON", default_name, "JSON (*.json);;All Files (*)"
        )
        if not path:
            return

        try:
            payload = {
                "file": os.path.basename(self.file_path) if self.file_path else None,
                "structure": self.structure
            }
            with open(path, "w", encoding="utf-8") as f:
                json.dump(payload, f, indent=2, ensure_ascii=False)
        except Exception as e:
            QMessageBox.critical(self, "Write Error", f"Failed to save JSON:\n{e}")
            return

        self.statusBar().showMessage(f"Saved: {path}", 5000)

    def copy_json(self):
        if not self.structure:
            QMessageBox.information(self, "No Data", "Load an HDF5 file first.")
            return
        payload = {
            "file": os.path.basename(self.file_path) if self.file_path else None,
            "structure": self.structure
        }
        QApplication.clipboard().setText(json.dumps(payload, indent=2, ensure_ascii=False))
        self.statusBar().showMessage("JSON copied to clipboard.", 3000)


# ----------------------------- main -----------------------------

def main():
    import sys
    app = QApplication(sys.argv)
    w = HDF5Inspector()
    w.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()
