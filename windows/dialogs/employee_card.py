from PySide6.QtCore import Qt
from PySide6.QtGui import QStandardItemModel, QStandardItem, QShortcut, QKeySequence
from PySide6.QtWidgets import QDialog, QMessageBox, QInputDialog
from database import get_connection
from ui_directorygroups import Ui_Form as Ui_DirectoryGroups


def open_employee_card(obj, isnew: bool):
    dialog = QDialog(obj)
    ui_groups = Ui_DirectoryGroups()
    ui_groups.setupUi(dialog)
    if isnew:
        dialog.setWindowTitle(f"Работник / Добавить")
    else:
        dialog.setWindowTitle(f"Работник / Изменить")

    dialog.exec()