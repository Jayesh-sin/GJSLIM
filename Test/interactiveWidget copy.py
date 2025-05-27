import sys
from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                               QHBoxLayout, QPushButton, QTreeWidget, QTreeWidgetItem,
                               QLabel, QInputDialog, QMessageBox)
from PySide6.QtCore import Qt, QTimer, QObject


class TreeSynchronizer:
    """Class responsible for synchronizing tree widgets"""
    
    @staticmethod
    def sync_trees(source_tree, target_tree):
        """Synchronize all data from source tree to target tree"""
        try:
            # Clear the target tree
            target_tree.clear()
            
            # Copy all items from source to target
            TreeSynchronizer._copy_tree_items(source_tree, target_tree)
            
            # Expand all items in target tree to match source
            TreeSynchronizer._expand_all_items(target_tree)
            
            return True
        except Exception as e:
            print(f"Error during synchronization: {e}")
            return False
    
    @staticmethod
    def _copy_tree_items(source_tree, target_tree):
        """Recursively copy items from source tree to target tree"""
        root = source_tree.invisibleRootItem()
        target_root = target_tree.invisibleRootItem()
        
        for i in range(root.childCount()):
            source_item = root.child(i)
            target_item = TreeSynchronizer._clone_tree_item(source_item)
            target_root.addChild(target_item)
    
    @staticmethod
    def _clone_tree_item(source_item):
        """Clone a tree item and all its children"""
        # Create new item with same text
        cloned_item = QTreeWidgetItem([source_item.text(0)])
        
        # Copy all children recursively
        for i in range(source_item.childCount()):
            child_item = source_item.child(i)
            cloned_child = TreeSynchronizer._clone_tree_item(child_item)
            cloned_item.addChild(cloned_child)
        
        return cloned_item
    
    @staticmethod
    def _expand_all_items(tree_widget):
        """Expand all items in the tree widget"""
        def expand_item(item):
            tree_widget.expandItem(item)
            for i in range(item.childCount()):
                expand_item(item.child(i))
        
        root = tree_widget.invisibleRootItem()
        for i in range(root.childCount()):
            expand_item(root.child(i))


class AutoTreeSynchronizer(QObject):
    """Class responsible for automatic synchronization between tree widgets"""
    
    def __init__(self, source_tree, target_tree):
        super().__init__()
        self.source_tree = source_tree
        self.target_tree = target_tree
        self._syncing = False
        
        # Create timer for delayed sync
        self.sync_timer = QTimer()
        self.sync_timer.setSingleShot(True)
        self.sync_timer.timeout.connect(self.perform_sync)
        self.sync_timer.setInterval(100)  # 100ms delay
        
        # Setup automatic synchronization
        self.setup_auto_sync()
    
    def setup_auto_sync(self):
        """Setup automatic synchronization signals"""
        # Connect source tree signals for automatic sync
        self.source_tree.itemChanged.connect(self.trigger_sync)
    
    def trigger_sync(self):
        """Trigger automatic sync with a small delay"""
        if not self._syncing:
            self.sync_timer.start()
    
    def perform_sync(self):
        """Perform the actual automatic synchronization"""
        if not self._syncing:
            self._syncing = True
            try:
                TreeSynchronizer.sync_trees(self.source_tree, self.target_tree)
            except Exception as e:
                print(f"Auto-sync error: {e}")
            finally:
                self._syncing = False
    
    def manual_sync(self):
        """Manually trigger synchronization"""
        self.perform_sync()
    
    def is_syncing(self):
        """Check if synchronization is currently in progress"""
        return self._syncing


class TreeSyncUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.init_ui()
        self.setup_initial_data()
        self.setup_synchronizer()
    
    def setup_synchronizer(self):
        """Setup the automatic tree synchronizer"""
        self.auto_synchronizer = AutoTreeSynchronizer(self.tree_a, self.tree_b)
        # Perform initial sync
        self.auto_synchronizer.manual_sync()
    
    def init_ui(self):
        """Initialize the user interface"""
        self.setWindowTitle("Tree Widget Synchronizer")
        self.setGeometry(100, 100, 800, 600)
        
        # Create central widget and main layout
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QVBoxLayout(central_widget)
        
        # Create horizontal layout for trees
        trees_layout = QHBoxLayout()
        
        # Left side - Tree A
        left_layout = QVBoxLayout()
        left_layout.addWidget(QLabel("Tree A (Source)"))
        
        self.tree_a = QTreeWidget()
        self.tree_a.setHeaderLabel("Items")
        left_layout.addWidget(self.tree_a)
        
        # Buttons for Tree A
        button_layout_a = QHBoxLayout()
        self.add_item_a_btn = QPushButton("Add Item")
        self.add_child_a_btn = QPushButton("Add Child")
        self.delete_item_a_btn = QPushButton("Delete Item")
        
        button_layout_a.addWidget(self.add_item_a_btn)
        button_layout_a.addWidget(self.add_child_a_btn)
        button_layout_a.addWidget(self.delete_item_a_btn)
        left_layout.addLayout(button_layout_a)
        
        # Right side - Tree B
        right_layout = QVBoxLayout()
        right_layout.addWidget(QLabel("Tree B (Target)"))
        
        self.tree_b = QTreeWidget()
        self.tree_b.setHeaderLabel("Items")
        right_layout.addWidget(self.tree_b)
        
        # Buttons for Tree B
        button_layout_b = QHBoxLayout()
        self.add_item_b_btn = QPushButton("Add Item")
        self.add_child_b_btn = QPushButton("Add Child")
        self.delete_item_b_btn = QPushButton("Delete Item")
        
        button_layout_b.addWidget(self.add_item_b_btn)
        button_layout_b.addWidget(self.add_child_b_btn)
        button_layout_b.addWidget(self.delete_item_b_btn)
        right_layout.addLayout(button_layout_b)
        
        # Add tree layouts to main trees layout
        trees_layout.addLayout(left_layout)
        trees_layout.addLayout(right_layout)
        
        # Add everything to main layout
        main_layout.addLayout(trees_layout)
        
        # Connect signals
        self.connect_signals()
    
    def connect_signals(self):
        """Connect button signals to their respective slots"""
        # Tree A buttons
        self.add_item_a_btn.clicked.connect(lambda: self.add_item(self.tree_a))
        self.add_child_a_btn.clicked.connect(lambda: self.add_child_item(self.tree_a))
        self.delete_item_a_btn.clicked.connect(lambda: self.delete_item(self.tree_a))
        
        # Tree B buttons
        self.add_item_b_btn.clicked.connect(lambda: self.add_item(self.tree_b))
        self.add_child_b_btn.clicked.connect(lambda: self.add_child_item(self.tree_b))
        self.delete_item_b_btn.clicked.connect(lambda: self.delete_item(self.tree_b))
    
    def setup_initial_data(self):
        """Setup initial data - Tree A has 3 items, Tree B is empty"""
        # Add three items to Tree A
        item1 = QTreeWidgetItem(["Item 1"])
        item2 = QTreeWidgetItem(["Item 2"])
        item3 = QTreeWidgetItem(["Item 3"])
        
        # Add some children to demonstrate hierarchy
        child1_1 = QTreeWidgetItem(["Child 1.1"])
        child1_2 = QTreeWidgetItem(["Child 1.2"])
        item1.addChild(child1_1)
        item1.addChild(child1_2)
        
        child2_1 = QTreeWidgetItem(["Child 2.1"])
        item2.addChild(child2_1)
        
        self.tree_a.addTopLevelItem(item1)
        self.tree_a.addTopLevelItem(item2)
        self.tree_a.addTopLevelItem(item3)
        
        # Expand all items
        self.tree_a.expandAll()
        
        # Perform initial sync to Tree B (will be done by synchronizer after setup)
    
    def add_item(self, tree_widget):
        """Add a new top-level item to the specified tree"""
        text, ok = QInputDialog.getText(self, 'Add Item', 'Enter item text:')
        if ok and text:
            item = QTreeWidgetItem([text])
            tree_widget.addTopLevelItem(item)
            
            # Trigger auto-sync if this is Tree A
            if tree_widget == self.tree_a:
                self.auto_synchronizer.trigger_sync()
    
    def add_child_item(self, tree_widget):
        """Add a child item to the selected item in the specified tree"""
        current_item = tree_widget.currentItem()
        if current_item is None:
            QMessageBox.warning(self, "Warning", "Please select an item first")
            return
        
        text, ok = QInputDialog.getText(self, 'Add Child Item', 'Enter child item text:')
        if ok and text:
            child_item = QTreeWidgetItem([text])
            current_item.addChild(child_item)
            tree_widget.expandItem(current_item)
            
            # Trigger auto-sync if this is Tree A
            if tree_widget == self.tree_a:
                self.auto_synchronizer.trigger_sync()
    
    def delete_item(self, tree_widget):
        """Delete the selected item from the specified tree"""
        current_item = tree_widget.currentItem()
        if current_item is None:
            QMessageBox.warning(self, "Warning", "Please select an item to delete")
            return
        
        reply = QMessageBox.question(self, "Confirm Delete", 
                                   f"Are you sure you want to delete '{current_item.text(0)}'?")
        if reply == QMessageBox.Yes:
            parent = current_item.parent()
            if parent:
                parent.removeChild(current_item)
            else:
                tree_widget.takeTopLevelItem(tree_widget.indexOfTopLevelItem(current_item))
            
            # Trigger auto-sync if this is Tree A
            if tree_widget == self.tree_a:
                self.auto_synchronizer.trigger_sync()
    
    def sync_trees(self):
        """Manual synchronization method (kept for compatibility)"""
        try:
            success = self.auto_synchronizer.manual_sync()
            
            if success:
                QMessageBox.information(self, "Success", 
                                      "Trees synchronized successfully!\nAll data from Tree A has been copied to Tree B.")
            else:
                QMessageBox.critical(self, "Error", "Failed to synchronize trees.")
                
        except Exception as e:
            QMessageBox.critical(self, "Error", f"An error occurred during synchronization:\n{str(e)}")


def main():
    app = QApplication(sys.argv)
    
    # Set application style
    app.setStyle('Fusion')
    
    window = TreeSyncUI()
    window.show()
    
    sys.exit(app.exec())


if __name__ == "__main__":
    main()