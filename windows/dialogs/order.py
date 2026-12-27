import json

from PySide6.QtCore import QDate, QLocale, Qt
from PySide6.QtWidgets import QDateEdit, QDialog, QMessageBox
from firebird.driver import DatabaseError

from database import get_connection
from ui_new_or_change_order import Ui_Form as Ui_Order
from windows.order_pdf import save_order_pdf
from windows.settings import get_settings


def read_text(value):
    return value.read() if hasattr(value, "read") else value or ""


def open_order(obj, order_id=None):
    order = None
    try:
        with get_connection() as conn, conn.cursor() as cursor:
            if order_id is not None:
                cursor.execute("""
                    select order_type_id, employee_id, number, order_date, date_from, date_to,
                           title, note, order_details
                    from orders where id = ?
                """, (order_id,))
                row = cursor.fetchone()
                if row is not None:
                    order = (*row[:7], read_text(row[7]), read_text(row[8]))

            cursor.execute("""
                select e.id, e.last_name, e.first_name, e.middle_name, e.position_id, p.group_id
                from employees e join positions p on p.id = e.position_id
                order by e.last_name, e.first_name, e.middle_name, e.id
            """)
            employees = cursor.fetchall()
            cursor.execute("select id, code, name from order_types order by id")
            order_types = cursor.fetchall()
            cursor.execute("select id, name from position_groups order by name")
            groups = cursor.fetchall()
            cursor.execute("select id, group_id, name from positions order by name")
            positions = cursor.fetchall()
    except DatabaseError:
        QMessageBox.warning(obj, "Приказ", "Не удалось загрузить данные приказа.")
        return

    if order_id is not None and order is None:
        QMessageBox.information(obj, "Приказ", "Приказ не найден.")
        return

    dialog = QDialog(obj)
    ui = Ui_Order()
    ui.setupUi(dialog)
    dialog.setWindowTitle("Новый приказ" if order is None else "Изменить приказ")
    ui.lineEdit.setMaxLength(500)
    today = QDate.currentDate()
    locale = QLocale("ru_RU")
    for edit in dialog.findChildren(QDateEdit):
        edit.setLocale(locale)
        edit.setDisplayFormat("dd.MM.yyyy")
        edit.setCalendarPopup(True)
        edit.setDate(today)

    tabs = {"hiring": ui.tab, "dismissal": ui.tab_2, "vacation": ui.tab_3, "trip": ui.tab_4}
    periods = {
        "hiring": (ui.dateEdit_2, ui.dateEdit_3),
        "dismissal": (ui.dateEdit_6, ui.dateEdit_6),
        "vacation": (ui.dateEdit_9, ui.dateEdit_10),
        "trip": (ui.dateEdit_11, ui.dateEdit_12),
    }
    text_fields = {
        "hiring": {"salary": ui.lineEdit_2, "allowance": ui.lineEdit_3, "contract_number": ui.lineEdit_4},
        "dismissal": {"contract_number": ui.lineEdit_5, "reason": ui.lineEdit_6},
        "vacation": {"days": ui.lineEdit_7, "other_vacation_kind": ui.lineEdit_8},
        "trip": {
            "destination": ui.lineEdit_9, "days": ui.lineEdit_10, "purpose": ui.lineEdit_11,
            "funding": ui.lineEdit_12, "reason": ui.lineEdit_13,
        },
    }
    date_fields = {
        "hiring": {"contract_date": ui.dateEdit_4},
        "dismissal": {"contract_date": ui.dateEdit_5},
        "vacation": {"work_from": ui.dateEdit_7, "work_to": ui.dateEdit_8},
        "trip": {},
    }
    vacation_kinds = {"annual": ui.radioButton, "one_time": ui.radioButton_2, "other": ui.radioButton_3}
    ui.radioButton.setChecked(True)
    ui.lineEdit_8.setEnabled(False)
    ui.radioButton_3.toggled.connect(ui.lineEdit_8.setEnabled)

    employee_positions = {}
    for employee_id, last_name, first_name, middle_name, position_id, group_id in employees:
        name = " ".join(part for part in (last_name, first_name, middle_name) if part)
        ui.comboBox.addItem(name, employee_id)
        employee_positions[employee_id] = (group_id, position_id)
    ui.comboBox.setPlaceholderText("Выберите работника")
    ui.comboBox.setCurrentIndex(-1)

    types = {}
    for type_id, code, name in order_types:
        if code in tabs:
            ui.comboBox_2.addItem(name, type_id)
            types[type_id] = code
    for code, tab in tabs.items():
        ui.tabWidget.setTabEnabled(ui.tabWidget.indexOf(tab), code in types.values())

    if not employees or not types:
        QMessageBox.information(dialog, "Приказ", "Для оформления нужны работник и тип приказа.")
        return

    for group_id, name in groups:
        ui.comboBox_3.addItem(name, group_id)

    def load_positions():
        ui.comboBox_4.clear()
        group_id = ui.comboBox_3.currentData()
        for position_id, position_group_id, name in positions:
            if position_group_id == group_id:
                ui.comboBox_4.addItem(name, position_id)

    def select_employee_position():
        employee_id = ui.comboBox.currentData()
        if employee_id is not None:
            group_id, position_id = employee_positions[employee_id]
            ui.comboBox_3.setCurrentIndex(ui.comboBox_3.findData(group_id))
            ui.comboBox_4.setCurrentIndex(ui.comboBox_4.findData(position_id))

    def select_type_tab():
        ui.tabWidget.setCurrentWidget(tabs[types[ui.comboBox_2.currentData()]])

    def select_tab_type(index):
        for type_id, code in types.items():
            if tabs[code] == ui.tabWidget.widget(index):
                ui.comboBox_2.setCurrentIndex(ui.comboBox_2.findData(type_id))
                return

    def suggest_days(field, start, end):
        days = start.date().daysTo(end.date()) + 1
        field.setPlaceholderText(str(days) if days > 0 else "")

    for code in ("vacation", "trip"):
        field = text_fields[code]["days"]
        start, end = periods[code]
        field.setMaxLength(7)
        start.dateChanged.connect(lambda _, field=field, start=start, end=end: suggest_days(field, start, end))
        end.dateChanged.connect(lambda _, field=field, start=start, end=end: suggest_days(field, start, end))
        suggest_days(field, start, end)

    ui.comboBox_3.currentIndexChanged.connect(load_positions)
    ui.comboBox.currentIndexChanged.connect(select_employee_position)
    ui.comboBox_2.currentIndexChanged.connect(select_type_tab)
    ui.tabWidget.currentChanged.connect(select_tab_type)
    load_positions()
    select_type_tab()
    details = {}
    old_note = ""
    if order is not None:
        type_id, employee_id, number, order_date, date_from, date_to, _, old_note, stored_details = order
        if type_id not in types:
            QMessageBox.information(obj, "Приказ", "Для этого типа приказа нет формы редактирования.")
            return
        try:
            details = json.loads(stored_details) if stored_details else {}
        except ValueError:
            details = None
        if not isinstance(details, dict):
            QMessageBox.warning(obj, "Приказ", "Не удалось прочитать реквизиты приказа.")
            return

        code = types[type_id]
        ui.comboBox.setCurrentIndex(ui.comboBox.findData(employee_id))
        ui.comboBox_2.setCurrentIndex(ui.comboBox_2.findData(type_id))
        ui.lineEdit.setText(number or "")
        ui.dateEdit.setDate(QDate(order_date))
        start, end = periods[code]
        start.setDate(QDate(date_from))
        if start is not end:
            end.setDate(QDate(date_to))
        for key, field in text_fields[code].items():
            field.setText(str(details.get(key, "")))
        for key, edit in date_fields[code].items():
            date = QDate.fromString(details.get(key, ""), Qt.DateFormat.ISODate)
            if date.isValid():
                edit.setDate(date)

        ui.textEdit.setPlainText(old_note)
        ui.textEdit_2.setPlainText(old_note)
        vacation_kinds.get(details.get("vacation_kind"), ui.radioButton).setChecked(True)
        if code == "hiring" and "group_id" in details:
            group_id = details["group_id"]
            if ui.comboBox_3.findData(group_id) < 0:
                ui.comboBox_3.addItem(details["group_name"], group_id)
            ui.comboBox_3.setCurrentIndex(ui.comboBox_3.findData(group_id))
            position_id = details["position_id"]
            if ui.comboBox_4.findData(position_id) < 0:
                ui.comboBox_4.addItem(details["position_name"], position_id)
            ui.comboBox_4.setCurrentIndex(ui.comboBox_4.findData(position_id))

    def collect_order():
        employee_id = ui.comboBox.currentData()
        if employee_id is None:
            QMessageBox.warning(dialog, "Приказ", "Выберите работника.")
            return

        type_id = ui.comboBox_2.currentData()
        code = types[type_id]
        start, end = periods[code]
        date_from = start.date().toPython()
        date_to = end.date().toPython()
        if date_from > date_to:
            QMessageBox.warning(dialog, "Приказ", "Дата окончания должна быть не раньше даты начала.")
            return
        if code == "vacation" and ui.dateEdit_7.date() > ui.dateEdit_8.date():
            QMessageBox.warning(dialog, "Приказ", "Проверьте даты периода работы.")
            return

        same_type = order is not None and type_id == order[0]
        values = details.copy() if same_type else {}
        for key, field in text_fields[code].items():
            values[key] = field.text().strip()
        for key, edit in date_fields[code].items():
            values[key] = edit.date().toString(Qt.DateFormat.ISODate)

        if code in ("vacation", "trip"):
            days = values["days"] or str((date_to - date_from).days + 1)
            if not days.isdecimal() or int(days) < 1:
                QMessageBox.warning(dialog, "Приказ", "Укажите число календарных дней.")
                return
            values["days"] = int(days)
        if code == "vacation":
            values["vacation_kind"] = next(kind for kind, button in vacation_kinds.items() if button.isChecked())
        if code == "hiring":
            group_id = ui.comboBox_3.currentData()
            position_id = ui.comboBox_4.currentData()
            if group_id is None or position_id is None:
                QMessageBox.warning(dialog, "Приказ", "Выберите подразделение и должность.")
                return
            values.update(
                group_id=group_id, group_name=ui.comboBox_3.currentText(),
                position_id=position_id, position_name=ui.comboBox_4.currentText(),
            )

        note_fields = {"hiring": ui.textEdit, "dismissal": ui.textEdit_2}
        note = note_fields[code].toPlainText() if code in note_fields else old_note
        title = order[6] if same_type else ui.comboBox_2.currentText()
        return dict(
            type_id=type_id, type_code=code, employee_id=employee_id, title=title,
            number=ui.lineEdit.text().strip() or None, order_date=ui.dateEdit.date().toPython(),
            date_from=date_from, date_to=date_to, note=note, details=values,
        )

    def save_order():
        draft = collect_order()
        if draft is None:
            return
        params = (
            draft["type_id"], draft["employee_id"], draft["number"], draft["order_date"],
            draft["date_from"], draft["date_to"], draft["title"], draft["note"],
            json.dumps(draft["details"], ensure_ascii=False),
        )
        try:
            with get_connection() as conn, conn.cursor() as cursor:
                if order_id is None:
                    cursor.execute("""
                        insert into orders (order_type_id, employee_id, number, order_date, date_from,
                                            date_to, title, note, order_details)
                        values (?, ?, ?, ?, ?, ?, ?, ?, ?)
                    """, params)
                else:
                    cursor.execute("""
                        update orders set order_type_id = ?, employee_id = ?, number = ?, order_date = ?,
                            date_from = ?, date_to = ?, title = ?, note = ?, order_details = ?
                        where id = ?
                    """, (*params, order_id))
                    if cursor.rowcount == 0:
                        QMessageBox.warning(dialog, "Приказ", "Приказ был удалён.")
                        return
                conn.commit()
        except DatabaseError:
            QMessageBox.warning(dialog, "Приказ", "Не удалось сохранить приказ.")
            return
        dialog.accept()

    def print_order():
        draft = collect_order()
        if draft is None:
            return
        try:
            settings = dict(get_settings())
        except DatabaseError:
            QMessageBox.warning(dialog, "PDF", "Не удалось загрузить реквизиты организации.")
            return

        group_id, position_id = employee_positions[draft["employee_id"]]
        if draft["type_code"] == "hiring":
            group_name = draft["details"]["group_name"]
            position_name = draft["details"]["position_name"]
        else:
            group_name = next((name for group, name in groups if group == group_id), "")
            position_name = next((name for position, _, name in positions if position == position_id), "")
        draft.update(
            employee_name=ui.comboBox.currentText(), group_name=group_name, position_name=position_name,
        )
        save_order_pdf(dialog, draft, settings)

    ui.pushButton.clicked.connect(print_order)
    ui.pushButton_2.clicked.connect(save_order)
    ui.pushButton_3.clicked.connect(dialog.reject)
    return dialog.exec()
