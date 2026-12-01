from firebird.driver import DatabaseError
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
    original_education = {}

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
                SELECT id, institution, speciality, year_end
                FROM education
                WHERE employee_id = ?
                ORDER BY year_end DESC
            """, (employee_id,))
            for education_id, institution, speciality, year in cursor:
                original_education[education_id] = (institution, speciality, year)
                institution_item = QStandardItem(institution)
                institution_item.setData(education_id, Qt.ItemDataRole.UserRole)
                education_model.appendRow([
                    institution_item,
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
    original_languages = set()
    with get_connection() as conn, conn.cursor() as cursor:
        cursor.execute("""
            SELECT l.id, l.name, el.employee_id
            FROM languages l
            LEFT JOIN employee_languages el
                ON el.language_id = l.id AND el.employee_id = ?
            ORDER BY l.name
        """, (None if isnew else employee_id,))
        for language_id, language, linked_employee_id in cursor:
            known = QStandardItem()
            known.setEditable(False)
            known.setCheckable(not isnew)
            known.setData(language_id, Qt.ItemDataRole.UserRole)
            if linked_employee_id is not None:
                original_languages.add(language_id)
            known.setCheckState(
                Qt.CheckState.Checked if linked_employee_id is not None else Qt.CheckState.Unchecked
            )
            name_item = QStandardItem(language)
            name_item.setEditable(False)
            language_model.appendRow([known, name_item])
    ui.tableView_2.setModel(language_model)

    def add_education():
        row = education_model.rowCount()
        education_model.appendRow([QStandardItem() for _ in range(3)])
        index = education_model.index(row, 0)
        ui.educationTable.setCurrentIndex(index)
        ui.educationTable.edit(index)

    def remove_education():
        index = ui.educationTable.currentIndex()
        if index.isValid():
            education_model.removeRow(index.row())

    def save_education_and_languages():
        new_education = []
        updated_education = {}
        for row in range(education_model.rowCount()):
            institution, speciality, year_text = (
                education_model.item(row, column).text().strip() for column in range(3)
            )
            if not (0 < len(institution) <= 100 and 0 < len(speciality) <= 255
                    and year_text.isascii() and year_text.isdecimal()
                    and len(year_text) <= 4 and int(year_text) > 0):
                QMessageBox.warning(
                    dialog, "Образование",
                    f"Строка {row + 1}. Укажи учебное заведение (до 100 символов), "
                    "специальность (до 255 символов) и год от 1 до 9999.",
                )
                return

            values = (institution, speciality, int(year_text))
            education_id = education_model.item(row, 0).data(Qt.ItemDataRole.UserRole)
            if education_id is None:
                new_education.append(values)
            else:
                updated_education[education_id] = values

        selected_languages = {
            item.data(Qt.ItemDataRole.UserRole)
            for item in (language_model.item(row, 0) for row in range(language_model.rowCount()))
            if item.checkState() == Qt.CheckState.Checked
        }

        try:
            with get_connection() as conn, conn.cursor() as cursor:
                for education_id in original_education.keys() - updated_education.keys():
                    cursor.execute(
                        "DELETE FROM education WHERE id = ? AND employee_id = ?",
                        (education_id, employee_id),
                    )
                for education_id, values in updated_education.items():
                    if values != original_education[education_id]:
                        cursor.execute("""
                            UPDATE education
                            SET institution = ?, speciality = ?, year_end = ?
                            WHERE id = ? AND employee_id = ?
                        """, (*values, education_id, employee_id))
                for values in new_education:
                    cursor.execute("""
                        INSERT INTO education (employee_id, institution, speciality, year_end)
                        VALUES (?, ?, ?, ?)
                    """, (employee_id, *values))
                for language_id in original_languages - selected_languages:
                    cursor.execute(
                        "DELETE FROM employee_languages WHERE employee_id = ? AND language_id = ?",
                        (employee_id, language_id),
                    )
                for language_id in selected_languages - original_languages:
                    cursor.execute(
                        "INSERT INTO employee_languages (employee_id, language_id) VALUES (?, ?)",
                        (employee_id, language_id),
                    )
                conn.commit()
        except DatabaseError as error:
            QMessageBox.warning(dialog, "Ошибка сохранения", str(error))
            return

        dialog.accept()

    ui.pushButton_3.setEnabled(not isnew)
    ui.pushButton.setEnabled(not isnew)
    if not isnew:
        ui.pushButton_3.clicked.connect(add_education)
        ui.pushButton.clicked.connect(remove_education)
        ui.okBtn.clicked.connect(save_education_and_languages)

    ui.group.currentIndexChanged.connect(load_positions)
    for button in (ui.editGroups, ui.openDirGroups):
        button.clicked.connect(lambda: open_directory_groups(dialog))
    ui.discardBtn.clicked.connect(dialog.reject)
    return dialog.exec()
