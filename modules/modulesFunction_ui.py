from PySide6.QtWidgets import QTreeWidget, QTreeWidgetItem
from PySide6.QtCore import Qt


class ModulesFunction:
    @staticmethod
    def select_none(tree_widget: QTreeWidget):
        """
        Deselect (uncheck) all entries in the given QTreeWidget.
        :param tree_widget: The QTreeWidget object to manage.
        """
        def uncheck_item(item):
            """
            Recursively uncheck a tree item and its children.
            :param item: The QTreeWidgetItem to uncheck.
            """
            item.setCheckState(0, Qt.Unchecked)  # Set to unchecked
            for i in range(item.childCount()):
                uncheck_item(item.child(i))

        # Iterate through all top-level items and uncheck them
        for i in range(tree_widget.topLevelItemCount()):
            top_item = tree_widget.topLevelItem(i)
            uncheck_item(top_item)

    @staticmethod
    def select_all(tree_widget: QTreeWidget):
        """
        Select (check) all entries in the given QTreeWidget.
        :param tree_widget: The QTreeWidget object to manage.
        """
        def check_item(item):
            """
            Recursively check a tree item and its children.
            :param item: The QTreeWidgetItem to check.
            """
            item.setCheckState(0, Qt.Checked)  # Set to checked
            for i in range(item.childCount()):
                check_item(item.child(i))

        # Iterate through all top-level items and check them
        for i in range(tree_widget.topLevelItemCount()):
            top_item = tree_widget.topLevelItem(i)
            check_item(top_item)

    @staticmethod
    def remove_entry(tree_widget: QTreeWidget):
        """
        Remove (delete) all selected (checked) entries from the QTreeWidget.
        :param tree_widget: The QTreeWidget object to manage.
        """
        def remove_checked_items(parent_item):
            """
            Recursively remove checked items and their children.
            :param parent_item: The QTreeWidgetItem to check and remove children.
            """
            for i in range(parent_item.childCount() - 1, -1, -1):
                child = parent_item.child(i)
                if child.checkState(0) == Qt.Checked:  # If checked
                    parent_item.removeChild(child)
                else:
                    remove_checked_items(child)

        # Iterate through all top-level items and remove checked ones
        for i in range(tree_widget.topLevelItemCount() - 1, -1, -1):
            top_item = tree_widget.topLevelItem(i)
            if top_item.checkState(0) == Qt.Checked:  # If checked
                tree_widget.takeTopLevelItem(i)
            else:
                remove_checked_items(top_item)

    @staticmethod
    def delete_entry(tree_widget: QTreeWidget):
        """
        Delete all selected (checked) entries and return their names for logging.
        :param tree_widget: The QTreeWidget object to manage.
        :return: A list of deleted item names.
        """
        deleted_items = []

        def delete_checked_items(parent_item):
            """
            Recursively delete checked items and add their names to the list.
            :param parent_item: The QTreeWidgetItem to check and delete children.
            """
            for i in range(parent_item.childCount() - 1, -1, -1):
                child = parent_item.child(i)
                if child.checkState(0) == Qt.Checked:  # If checked
                    deleted_items.append(child.text(0))  # Add name to the list
                    parent_item.removeChild(child)
                else:
                    delete_checked_items(child)

        # Iterate through all top-level items and delete checked ones
        for i in range(tree_widget.topLevelItemCount() - 1, -1, -1):
            top_item = tree_widget.topLevelItem(i)
            if top_item.checkState(0) == Qt.Checked:  # If checked
                deleted_items.append(top_item.text(0))  # Add name to the list
                tree_widget.takeTopLevelItem(i)
            else:
                delete_checked_items(top_item)

        return deleted_items
