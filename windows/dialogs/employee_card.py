from pathlib import Path

from PySide6.QtCore import QDate, Qt
from PySide6.QtGui import QPixmap, QStandardItem, QStandardItemModel
from PySide6.QtWidgets import QDialog, QFileDialog, QMessageBox

from database import get_connection
from ui_employee import Ui_Form as Ui_Employee
from windows.dialogs.addgroups import open_directory_groups
from windows.sprav import open_directory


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

    def load_statuses(current_status):
        with get_connection() as conn, conn.cursor() as cursor:
            cursor.execute("select code, name from employee_statuses order by name")
            statuses = cursor.fetchall()

        was_blocked = ui.statuses.blockSignals(True)
        ui.statuses.clear()
        for code, name in statuses:
            ui.statuses.addItem(name, code)
        index = ui.statuses.findData(current_status)
        ui.statuses.setCurrentIndex(index if index >= 0 else ui.statuses.findData("active"))
        ui.statuses.blockSignals(was_blocked)

    def edit_statuses():
        status = ui.statuses.currentData()
        open_directory(dialog, "employee_statuses", modal=True)
        load_statuses(status)

    load_statuses("active")

    education_model = QStandardItemModel(ui.educationTable)
    education_model.setHorizontalHeaderLabels(["Учебное заведение", "Специальность", "Год окончания"])
    ui.educationTable.setModel(education_model)
    original_education = {}
    photo = None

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
                inn, original_start_date, work_phone, home_phone, mobile_phone,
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
            original_employee = (
                surname, name, patronymic, birth_date, position_id, inn, original_start_date,
                work_phone, home_phone, mobile_phone, note, photo, status,
            )
            ui.plainTextEdit.setPlainText(note or "")
            ui.dateEdit_3.setDate(QDate(birth_date))
            if original_start_date is not None:
                ui.dateEdit.setDate(QDate(original_start_date))

            ui.group.setCurrentIndex(ui.group.findData(group_id))
            load_positions()
            ui.group_2.setCurrentIndex(ui.group_2.findData(position_id))
            ui.statuses.setCurrentIndex(ui.statuses.findData(status))
            ui.isDissmissed.setChecked(status == "dismissed")

            if photo:
                pixmap = QPixmap()
                if pixmap.loadFromData(photo):
                    ui.graphicsView.set_photo(pixmap)

            cursor.execute("""
                SELECT FIRST 1 id, series, number, issued_by, issue_date
                FROM employee_passports
                WHERE employee_id = ?
                ORDER BY issue_date DESC, id DESC
            """, (employee_id,))
            passport = cursor.fetchone()

            if passport is not None:
                _, series, number, issued_by, issue_date = passport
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

    initial_start_date = ui.dateEdit.date()
    ui.statuses.currentIndexChanged.connect(
        lambda: ui.isDissmissed.setChecked(ui.statuses.currentData() == "dismissed")
    )

    def change_dismissed(checked):
        if checked != (ui.statuses.currentData() == "dismissed"):
            ui.statuses.setCurrentIndex(ui.statuses.findData("dismissed" if checked else "active"))

    ui.isDissmissed.toggled.connect(change_dismissed)
    ui.editStatuses.clicked.connect(edit_statuses)

    def change_photo():
        nonlocal photo
        filename, _ = QFileDialog.getOpenFileName(dialog, "Фотография", "", "Изображения (*.png *.jpg *.jpeg *.bmp)")
        if not filename:
            return
        data = Path(filename).read_bytes()
        pixmap = QPixmap()
        if not pixmap.loadFromData(data):
            QMessageBox.warning(dialog, "Фотография", "Не удалось открыть изображение.")
            return
        photo = data
        ui.graphicsView.set_photo(pixmap)

    def delete_photo():
        nonlocal photo
        photo = None
        ui.graphicsView.set_photo(QPixmap())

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

    def save_card():
        surname = ui.surname.text().strip()
        name = ui.name.text().strip()
        position_id = ui.group_2.currentData()
        status = ui.statuses.currentData()
        if not surname or not name or position_id is None or status is None:
            QMessageBox.warning(dialog, "Карточка работника", "Укажи фамилию, имя, должность и статус.")
            return
        date_start = original_start_date
        if ui.dateEdit.date() != initial_start_date:
            date_start = ui.dateEdit.date().toPython()
        employee_values = (
            surname, name, ui.lastName.text().strip() or None,
            ui.dateEdit_3.date().toPython(), position_id, ui.INN.text().strip() or None, date_start,
            ui.workPhone.text().strip() or None, ui.home.text().strip() or None,
            ui.first.text().strip() or None, ui.plainTextEdit.toPlainText() or None, photo, status,
        )
        passport_values = (
            ui.lineEdit.text().strip(), ui.lineEdit_2.text().strip(),
            ui.lineEdit_7.text().strip(), ui.dateEdit_2.date().toPython(),
        )
        military_values = (
            ui.lineEdit_22.text().strip() or None, ui.lineEdit_23.text().strip() or None,
            ui.lineEdit_26.text().strip() or None, ui.lineEdit_27.text().strip() or None,
        )
        new_education = []
        updated_education = {}
        for row in range(education_model.rowCount()):
            institution_item = education_model.item(row, 0)
            institution = institution_item.text().strip()
            speciality = education_model.item(row, 1).text().strip()
            year_text = education_model.item(row, 2).text().strip()
            year = int(year_text) if year_text.isdecimal() and len(year_text) <= 4 else 0
            if not (0 < len(institution) <= 100 and 0 < len(speciality) <= 255 and year > 0):
                QMessageBox.warning(
                    dialog, "Образование",
                    f"Строка {row + 1}. Укажи учебное заведение (до 100 символов), "
                    "специальность (до 255 символов) и год от 1 до 9999.",
                )
                return

            values = (institution, speciality, year)
            education_id = institution_item.data(Qt.ItemDataRole.UserRole)
            if education_id is None:
                new_education.append(values)
            else:
                updated_education[education_id] = values

        selected_languages = {
            item.data(Qt.ItemDataRole.UserRole)
            for item in (language_model.item(row, 0) for row in range(language_model.rowCount()))
            if item.checkState() == Qt.CheckState.Checked
        }

        with get_connection() as conn, conn.cursor() as cursor:
            if employee_values != original_employee:
                cursor.execute("""
                    UPDATE employees SET last_name = ?, first_name = ?, middle_name = ?,
                        birth_date = ?, position_id = ?, inn = ?, date_start = ?,
                        work_phone = ?, home_phone = ?, self_phone = ?, note = ?, photo = ?, status = ?
                    WHERE id = ?
                """, (*employee_values, employee_id))
            if passport is not None and passport_values != passport[1:]:
                cursor.execute("""
                    UPDATE employee_passports
                    SET series = ?, number = ?, issued_by = ?, issue_date = ?
                    WHERE id = ? AND employee_id = ?
                """, (*passport_values, passport[0], employee_id))
            if military is not None and military_values != military:
                cursor.execute("""
                    UPDATE military SET category = ?, rank = ?, vus = ?, office = ?
                    WHERE employee_id = ?
                """, (*military_values, employee_id))
            elif military is None and any(military_values):
                cursor.execute("""
                    INSERT INTO military (employee_id, category, rank, vus, office)
                    VALUES (?, ?, ?, ?, ?)
                """, (employee_id, *military_values))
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
            if conn.is_active():
                conn.commit()

        dialog.accept()

    ui.pushButton_3.setEnabled(not isnew)
    ui.pushButton.setEnabled(not isnew)
    if not isnew:
        ui.changePhoto.clicked.connect(change_photo)
        ui.deletePhoto.clicked.connect(delete_photo)
        ui.pushButton_3.clicked.connect(add_education)
        ui.pushButton.clicked.connect(remove_education)
        ui.okBtn.clicked.connect(save_card)
        if passport is None:
            for widget in (ui.lineEdit, ui.lineEdit_2, ui.lineEdit_7, ui.dateEdit_2):
                widget.setReadOnly(True)

    for widget in (
        ui.lineEdit_4, ui.lineEdit_5, ui.lineEdit_3, ui.lineEdit_6, ui.lineEdit_8,
        ui.lineEdit_9, ui.lineEdit_10, ui.lineEdit_11, ui.lineEdit_12, ui.lineEdit_13,
        ui.lineEdit_18, ui.lineEdit_19, ui.lineEdit_20, ui.lineEdit_21, ui.dateEdit_4,
        ui.lineEdit_24, ui.lineEdit_25, ui.lineEdit_28, ui.lineEdit_29, ui.lineEdit_30,
    ):
        widget.setReadOnly(True)

    ui.group.currentIndexChanged.connect(load_positions)
    for button in (ui.editGroups, ui.openDirGroups):
        button.clicked.connect(lambda: open_directory_groups(dialog))
    ui.discardBtn.clicked.connect(dialog.reject)
    return dialog.exec()
