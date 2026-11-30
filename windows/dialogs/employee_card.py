from PySide6.QtCore import QDate, Qt
from PySide6.QtGui import QPixmap, QStandardItem, QStandardItemModel
from PySide6.QtWidgets import QDialog, QGraphicsScene, QMessageBox

from database import get_connection
from ui_employee import Ui_Form as Ui_Employee
from windows.dialogs.addgroups import open_directory_groups


def open_employee_card(obj, isnew: bool, employee_id=None):
    dialog = QDialog(obj)
    ui = Ui_Employee()
    ui.setupUi(dialog)
    dialog.setWindowTitle("Работник / Добавить" if isnew else "Работник / Изменить")

    def load_positions():
        ui.group_2.clear()
        group_id = ui.group.currentData()
        if group_id is None:
            return

        with get_connection() as conn, conn.cursor() as cursor:
            cursor.execute(
                "SELECT id, name FROM positions WHERE group_id = ? ORDER BY name",
                (group_id,),
            )
            for position_id, title in cursor:
                ui.group_2.addItem(title, position_id)

    with get_connection() as conn, conn.cursor() as cursor:
        cursor.execute("SELECT id, name FROM position_groups ORDER BY name")
        for group_id, title in cursor:
            ui.group.addItem(title, group_id)

    ui.statuses.addItem("Работает", "active")
    ui.statuses.addItem("Уволен", "dismissed")

    education_model = QStandardItemModel(ui.educationTable)
    education_model.setHorizontalHeaderLabels(["Учебное заведение", "Специальность", "Год окончания"])
    ui.educationTable.setModel(education_model)

    if not isnew:
        with get_connection() as conn, conn.cursor() as cursor:
            cursor.execute("""
                SELECT e.last_name, e.first_name, e.middle_name, e.birth_date,
                       e.position_id, p.group_id, e.inn, e.date_start,
                       e.work_phone, e.home_phone, e.self_phone,
                       e.note, e.photo, e.status
                FROM employees e
                JOIN positions p ON p.id = e.position_id
                WHERE e.id = ?
            """, (employee_id,))
            employee = cursor.fetchone()

            if employee is None:
                QMessageBox.warning(dialog, "Карточка работника", "Работник не найден.")
                return

            (
                surname, name, patronymic, birth_date, position_id, group_id,
                inn, date_start, work_phone, home_phone, mobile_phone,
                note, photo, status,
            ) = employee

            ui.surname.setText(surname)
            ui.name.setText(name)
            ui.lastName.setText(patronymic or "")
            ui.INN.setText(inn or "")
            ui.workPhone.setText(work_phone or "")
            ui.home.setText(home_phone or "")
            ui.first.setText(mobile_phone or "")
            if hasattr(note, "read"):
                note = note.read()
            if hasattr(photo, "read"):
                photo = photo.read()
            ui.plainTextEdit.setPlainText(note or "")
            ui.dateEdit_3.setDate(QDate(birth_date))
            if date_start is not None:
                ui.dateEdit.setDate(QDate(date_start))

            ui.group.setCurrentIndex(ui.group.findData(group_id))
            load_positions()
            ui.group_2.setCurrentIndex(ui.group_2.findData(position_id))
            ui.statuses.setCurrentIndex(ui.statuses.findData(status))
            ui.isDissmissed.setChecked(status == "dismissed")

            if photo:
                pixmap = QPixmap()
                if pixmap.loadFromData(photo):
                    scene = QGraphicsScene(ui.graphicsView)
                    scene.addPixmap(pixmap)
                    ui.graphicsView.setScene(scene)

            cursor.execute("""
                SELECT FIRST 1 series, number, issued_by, issue_date
                FROM employee_passports
                WHERE employee_id = ?
                ORDER BY issue_date DESC, id DESC
            """, (employee_id,))
            passport = cursor.fetchone()

            if passport is not None:
                series, number, issued_by, issue_date = passport
                ui.lineEdit.setText(series)
                ui.lineEdit_2.setText(number)
                ui.lineEdit_7.setText(issued_by)
                ui.dateEdit_2.setDate(QDate(issue_date))

            cursor.execute("""
                SELECT institution, speciality, year_end
                FROM education
                WHERE employee_id = ?
                ORDER BY year_end DESC
            """, (employee_id,))
            for institution, speciality, year in cursor:
                education_model.appendRow([
                    QStandardItem(institution),
                    QStandardItem(speciality),
                    QStandardItem(str(year)),
                ])

            cursor.execute("""
                SELECT category, rank, vus, office
                FROM military
                WHERE employee_id = ?
            """, (employee_id,))
            military = cursor.fetchone()

            if military is not None:
                category, rank, vus, office = military
                ui.lineEdit_22.setText(category or "")
                ui.lineEdit_23.setText(rank or "")
                ui.lineEdit_26.setText(vus or "")
                ui.lineEdit_27.setText(office or "")

    else:
        load_positions()

    language_model = QStandardItemModel(ui.tableView_2)
    language_model.setHorizontalHeaderLabels(["Знает", "Язык"])
    with get_connection() as conn, conn.cursor() as cursor:
        cursor.execute("""
            SELECT l.name, el.employee_id
            FROM languages l
            LEFT JOIN employee_languages el
                ON el.language_id = l.id AND el.employee_id = ?
            ORDER BY l.name
        """, (None if isnew else employee_id,))
        for language, linked_employee_id in cursor:
            known = QStandardItem()
            known.setCheckState(
                Qt.CheckState.Checked if linked_employee_id is not None else Qt.CheckState.Unchecked
            )
            language_model.appendRow([known, QStandardItem(language)])
    ui.tableView_2.setModel(language_model)

    ui.group.currentIndexChanged.connect(load_positions)
    for button in (ui.editGroups, ui.openDirGroups):
        button.clicked.connect(lambda: open_directory_groups(dialog))
    ui.discardBtn.clicked.connect(dialog.reject)
    return dialog.exec()
