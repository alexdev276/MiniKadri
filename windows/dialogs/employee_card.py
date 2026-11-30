from PySide6.QtCore import Qt
from PySide6.QtGui import QStandardItemModel, QStandardItem, QShortcut, QKeySequence
from PySide6.QtWidgets import QDialog, QMessageBox, QInputDialog
from database import get_connection
from ui_employee import Ui_Form as Ui_Employee


def open_employee_card(obj, isnew: bool, employee_id=None):
    dialog = QDialog(obj)
    ui_groups = Ui_Employee()
    ui_groups.setupUi(dialog)
    if isnew:
        dialog.setWindowTitle(f"Работник / Добавить")
    else:
        dialog.setWindowTitle(f"Работник / Изменить")

    def save_changes():
        with get_connection() as conn:
            with conn.cursor() as cursor:
                pass

    dialog.exec()