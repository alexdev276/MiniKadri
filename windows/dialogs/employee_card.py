from PySide6.QtCore import Qt, QDate
from PySide6.QtGui import QStandardItemModel, QStandardItem, QShortcut, QKeySequence
from PySide6.QtWidgets import QDialog, QMessageBox, QInputDialog
from database import get_connection
from ui_employee import Ui_Form as Ui_Employee
from windows.dialogs.addgroups import open_directory_groups


def open_employee_card(obj, isnew: bool, employee_id=None):
    dialog = QDialog(obj)
    ui_groups = Ui_Employee()
    ui_groups.setupUi(dialog)
    if isnew:
        dialog.setWindowTitle(f"Работник / Добавить")
    else:
        dialog.setWindowTitle(f"Работник / Изменить")
    def reload_employee_card():
        with get_connection() as connection:
            with connection.cursor() as cursor:
                cursor.execute("select id, name from position_groups")
                for id, name in cursor.fetchall():
                    ui_groups.group.addItem(name, id)


        def reload_positions():
            ui_groups.group_2.clear()
            position_group_id = ui_groups.group.currentData()
            with get_connection() as connection:
                with connection.cursor() as cursor:
                    cursor.execute("select id, name from positions where group_id = ?", (position_group_id,))
                    for id, name in cursor.fetchall():
                        ui_groups.group_2.addItem(name, id)

        ui_groups.group.currentIndexChanged.connect(reload_positions)

        if not isnew:
            with get_connection() as conn:
                with conn.cursor() as cursor:
                    cursor.execute("""
                            SELECT last_name, first_name, middle_name, birth_date
                            FROM employees
                            WHERE id = ?
                        """, (employee_id,))
                    employee = cursor.fetchone()

            if employee is None:
                QMessageBox.warning(dialog, "Карточка работника", "Работник не найден.")
                return

        surname, name, patronymic, birth_date = employee
        ui_groups.surname.setText(surname)
        ui_groups.name.setText(name)
        ui_groups.lastName.setText(patronymic or "")
        ui_groups.dateEdit_3.setDate(
            QDate(birth_date.year, birth_date.month, birth_date.day)
        )
    reload_employee_card()

    ui_groups.editGroups.clicked.connect(lambda :open_directory_groups(obj))
    ui_groups.openDirGroups.clicked.connect(lambda :open_directory_groups(obj))

    dialog.exec()