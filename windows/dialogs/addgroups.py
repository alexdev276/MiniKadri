from PySide6.QtCore import Qt
from PySide6.QtGui import QStandardItemModel, QStandardItem
from PySide6.QtWidgets import QDialog

import ui_directorygroups
from database import get_connection
from ui_directorygroups import Ui_Form as Ui_DirectoryGroups


def open_directory_groups(obj):
    dialog = QDialog(obj)
    ui_groups = Ui_DirectoryGroups()
    ui_groups.setupUi(dialog)
    dialog.setWindowTitle("Справочник групп")

    tree = ui_directorygroups.treeView
    tree_model = QStandardItemModel(tree)
    tree_model.setHorizontalHeaderLabels(["Группы и должности"])
    groups = {}
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute("select id, name from position_groups order by name")
            for g_id, name in cursor.fetchall():
                group = QStandardItem(name)
                group.setData(g_id, Qt.ItemDataRole.UserRole)
                groups[g_id] = group
                tree_model.appendRow(group)
            cursor.execute("select group_id, name from positions order by name")
            for g_id, name in cursor.fetchall():
                position = QStandardItem(name)
                position.setData(g_id, Qt.ItemDataRole.UserRole)
                groups[g_id].appendRow(position)
    tree.setModel(tree_model)

    ui_groups.quitButton.clicked.connect(dialog.reject)
    dialog.exec()
