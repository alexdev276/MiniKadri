from decimal import Decimal

from PySide6.QtCore import QDate, QLocale
from PySide6.QtWidgets import QDialog, QDialogButtonBox, QMessageBox
from firebird.driver import DatabaseError, Isolation, tpb

from database import get_connection
from ui_timesheet_entry import Ui_TimesheetEntry


def load_day_entries(cursor, employee_id, work_date):
    cursor.execute("""
        select id, status_id, hours_worked, note from timesheet
        where employee_id = ? and work_date = ?
        order by id
    """, (employee_id, work_date))
    entries = []
    for entry_id, status_id, hours, note in cursor:
        if hasattr(note, "read"):
            note = note.read()
        entries.append((entry_id, status_id, hours, note))
    return entries


def save_day_entry(employee_id, work_date, original, status_id, hours, note):
    with get_connection() as conn, conn.cursor() as cursor:
        conn.begin(tpb(Isolation.READ_COMMITTED_RECORD_VERSION))
        # Блокировка работника не даёт двум окнам одновременно добавить запись на один день.
        cursor.execute("select id from employees where id = ? with lock", (employee_id,))
        if cursor.fetchone() is None:
            return False

        entries = load_day_entries(cursor, employee_id, work_date)
        if original is None:
            if entries:
                return False
            cursor.execute("""
                insert into timesheet (employee_id, work_date, status_id, hours_worked, note)
                values (?, ?, ?, ?, ?)
            """, (employee_id, work_date, status_id, hours, note))
        else:
            if original not in entries:
                return False
            cursor.execute("""
                update timesheet set status_id = ?, hours_worked = ?, note = ?
                where id = ?
            """, (status_id, hours, note, original[0]))
        conn.commit()
        return True


def open_timesheet_entry(obj, employee_id, employee_name, work_date):
    try:
        with get_connection() as conn, conn.cursor() as cursor:
            entries = load_day_entries(cursor, employee_id, work_date)
            cursor.execute("select id, name from day_statuses order by id")
            statuses = cursor.fetchall()
            cursor.execute("""
                select settings_key, settings_value from settings
                where settings_key in ('norma', 'status')
            """)
            settings = dict(cursor.fetchall())
    except DatabaseError:
        QMessageBox.warning(obj, "Табель", "Не удалось загрузить запись табеля.")
        return

    if not statuses:
        QMessageBox.information(obj, "Табель", "Добавьте состояние в справочнике состояний работников.")
        return

    dialog = QDialog(obj)
    ui = Ui_TimesheetEntry()
    ui.setupUi(dialog)
    dialog.setWindowTitle("Запись табеля" if entries else "Новая запись")
    locale = QLocale("ru_RU")
    date_text = locale.toString(QDate(work_date), "dd.MM.yyyy")
    ui.employeeAndDate.setText(f"{date_text}  ·  {employee_name}")
    ui.hours.setLocale(locale)

    status_names = {}
    for status_id, name in statuses:
        ui.status.addItem(name, status_id)
        status_names[status_id] = name

    ui.formLayout.setRowVisible(ui.entry, len(entries) > 1)

    def show_entry(index):
        _, status_id, hours, note = entries[index]
        ui.status.setCurrentIndex(ui.status.findData(status_id))
        ui.hours.setMinimum(min(0, float(hours)))
        ui.hours.setMaximum(max(999.99, float(hours)))
        ui.hours.setValue(float(hours))
        ui.note.setPlainText(note or "")

    if entries:
        for number, (_, status_id, hours, _) in enumerate(entries, start=1):
            hours_text = locale.toString(float(hours), "f", 2)
            ui.entry.addItem(f"{number}. {status_names[status_id]} ({hours_text} ч)")
        ui.entry.currentIndexChanged.connect(show_entry)
        show_entry(0)
    else:
        try:
            normal_hours = float((settings.get("norma") or "8").replace(",", "."))
        except ValueError:
            normal_hours = 8.0
        if not 0 <= normal_hours <= ui.hours.maximum():
            normal_hours = 8.0
        default_index = ui.status.findText(settings.get("status") or "")
        ui.status.setCurrentIndex(max(0, default_index))
        ui.hours.setValue(normal_hours)

    def save_entry():
        original = entries[ui.entry.currentIndex()] if entries else None
        status_id = ui.status.currentData()
        hours = Decimal(str(ui.hours.value())).quantize(Decimal("0.01"))
        note = ui.note.toPlainText() or None
        try:
            saved = save_day_entry(employee_id, work_date, original, status_id, hours, note)
        except DatabaseError:
            QMessageBox.warning(dialog, "Табель", "Не удалось сохранить запись табеля.")
            return
        if saved:
            dialog.accept()
        else:
            QMessageBox.warning(dialog, "Табель", "Данные изменились. Откройте ячейку повторно.")

    ui.buttonBox.button(QDialogButtonBox.StandardButton.Ok).setText("Сохранить")
    ui.buttonBox.button(QDialogButtonBox.StandardButton.Cancel).setText("Отмена")
    ui.buttonBox.accepted.connect(save_entry)
    ui.buttonBox.rejected.connect(dialog.reject)
    return dialog.exec()
