from uuid import uuid4

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QIcon, QPalette, QPixmap, QStandardItem, QStandardItemModel
from PySide6.QtWidgets import QColorDialog, QDialog, QDialogButtonBox, QMdiSubWindow, QMessageBox, QWidget
from firebird.driver import DatabaseError

from database import get_connection
from ui_sprav import Ui_Form as Ui_Sprav
from ui_sprav_edit import Ui_DirectoryEdit
from windows.table_colors import set_cell_color


def edit_directory_entry(obj, title, name, color_code):
    dialog = QDialog(obj)
    ui = Ui_DirectoryEdit()
    ui.setupUi(dialog)
    dialog.setWindowTitle(title)
    ui.name.setText(name)
    ui.name.selectAll()
    ui.name.setFocus()

    color = QColor("#" + color_code.strip().lstrip("#")) if color_code is not None else QColor()
    ui.colorLabel.setVisible(color_code is not None)
    ui.colorButton.setVisible(color_code is not None)

    def show_color():
        swatch = QPixmap(16, 16)
        swatch.fill(color)
        ui.colorButton.setIcon(QIcon(swatch))
        ui.colorButton.setText(color.name())

    def choose_color():
        nonlocal color
        selected = QColorDialog.getColor(color, dialog, "Цвет записи")
        if selected.isValid():
            color = selected
            show_color()

    if color_code is not None:
        if not color.isValid():
            color = QColor("#e4f2e9")
        show_color()
        ui.colorButton.clicked.connect(choose_color)

    save_button = ui.buttonBox.button(QDialogButtonBox.StandardButton.Ok)
    save_button.setText("Сохранить")
    ui.buttonBox.button(QDialogButtonBox.StandardButton.Cancel).setText("Отмена")
    save_button.setEnabled(bool(name.strip()))
    ui.name.textChanged.connect(lambda text: save_button.setEnabled(bool(text.strip())))
    ui.buttonBox.accepted.connect(dialog.accept)
    ui.buttonBox.rejected.connect(dialog.reject)

    if dialog.exec() == QDialog.DialogCode.Accepted:
        return ui.name.text().strip(), color.name() if color.isValid() else None


def open_directory(obj, table_name, modal=False):
    titles = {
        "employee_statuses": "Справочник статусов работников",
        "day_statuses": "Справочник состояний работников",
        "languages": "Справочник иностранных языков",
    }
    title = titles[table_name]
    has_color = table_name != "languages"
    key_column = "code" if table_name == "employee_statuses" else "id"

    if modal:
        window = directory_widget = QDialog(obj)
    else:
        mdi_area = obj.ui.mdiArea
        for sub_window in mdi_area.subWindowList():
            if sub_window.objectName() == table_name:
                mdi_area.setActiveSubWindow(sub_window)
                return

        directory_widget = QWidget()
        window = QMdiSubWindow()
        window.setObjectName(table_name)
        window.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)

    ui = Ui_Sprav()
    ui.setupUi(directory_widget)
    window.setWindowTitle(title)
    table = ui.tableView
    table_model = QStandardItemModel(table)
    table_model.setHorizontalHeaderLabels(["Состояние" if table_name == "day_statuses" else "Название"])
    table.setModel(table_model)
    table.verticalHeader().setDefaultSectionSize(max(24, table.fontMetrics().height() + 8))
    palette = table.palette()
    palette.setColor(QPalette.ColorRole.Highlight, QColor("#24558a"))
    palette.setColor(QPalette.ColorRole.HighlightedText, QColor("#ffffff"))
    table.setPalette(palette)

    def selected_entry():
        rows = table.selectionModel().selectedRows()
        if rows:
            return rows[0].data(Qt.ItemDataRole.UserRole)

    def update_buttons():
        selected = selected_entry()
        ui.copyEntry.setEnabled(selected is not None)
        ui.changeEntry.setEnabled(selected is not None)
        ui.deleteEntry.setEnabled(selected is not None and selected[0] not in ("active", "dismissed"))

    def reload_entries(selected_id=None):
        columns = f"{key_column}, name"
        if has_color:
            columns += ", color"
        if table_name == "day_statuses":
            columns += ", is_working"
        try:
            with get_connection() as conn, conn.cursor() as cursor:
                cursor.execute(f"select {columns} from {table_name} order by name, {key_column}")
                rows = cursor.fetchall()
        except DatabaseError:
            QMessageBox.warning(directory_widget, title, "Не удалось загрузить записи справочника.")
            return False

        table_model.setRowCount(0)
        for row in rows:
            item = QStandardItem(row[1])
            item.setData(row, Qt.ItemDataRole.UserRole)
            if has_color:
                color = QColor("#" + row[2].strip().lstrip("#"))
                if color.isValid():
                    set_cell_color(item, color)
            table_model.appendRow(item)
            if selected_id == row[0]:
                table.selectRow(item.row())
        update_buttons()
        return True

    def save_change(sql, params, selected_id=None, before_change=None):
        try:
            with get_connection() as conn, conn.cursor() as cursor:
                if before_change is not None:
                    cursor.execute(*before_change)
                cursor.execute(sql, params)
                changed = cursor.rowcount != 0
                conn.commit()
        except DatabaseError as error:
            message = "Не удалось сохранить изменение."
            if error.sqlstate and error.sqlstate.startswith("23"):
                message = "Изменение нарушает связи с другими записями."
            QMessageBox.warning(directory_widget, title, message)
            return

        if not changed:
            QMessageBox.information(directory_widget, title, "Запись уже удалена или используется по умолчанию.")
        reload_entries(selected_id)

    def add_entry(name="", color=None, is_working=0):
        values = edit_directory_entry(directory_widget, "Новая запись", name, color)
        if values is None:
            return
        name, color = values
        if table_name == "languages":
            save_change("insert into languages (name) values (?)", (name,))
        elif table_name == "day_statuses":
            save_change(
                "insert into day_statuses (code, name, color, is_working) values (?, ?, ?, ?)",
                (uuid4().hex[:30], name, color, is_working),
            )
        else:
            code = uuid4().hex[:10]
            save_change(
                "insert into employee_statuses (code, name, color) values (?, ?, ?)",
                (code, name, color), code,
            )

    def copy_entry():
        selected = selected_entry()
        if selected is not None:
            color = selected[2] if has_color else None
            is_working = selected[3] if table_name == "day_statuses" else 0
            add_entry(f"{selected[1][:92]} — копия", color, is_working)

    def change_entry():
        selected = selected_entry()
        if selected is None:
            return
        entry_id, name, *values = selected
        result = edit_directory_entry(directory_widget, "Изменить запись", name, values[0] if has_color else None)
        if result is None:
            return
        name, color = result
        if not has_color:
            save_change("update languages set name = ? where id = ?", (name, entry_id), entry_id)
            return

        before_change = None
        if table_name == "day_statuses":
            before_change = (
                """update settings set settings_value = ?
                   where settings_key = 'status'
                     and settings_value = (select name from day_statuses where id = ?)""",
                (name, entry_id),
            )
        save_change(
            f"update {table_name} set name = ?, color = ? where {key_column} = ?",
            (name, color, entry_id), entry_id, before_change,
        )

    def delete_entry():
        selected = selected_entry()
        if selected is None or selected[0] in ("active", "dismissed"):
            return
        entry_id, name, *_ = selected
        answer = QMessageBox.question(
            directory_widget, "Удаление", f"Удалить запись «{name}»?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if answer == QMessageBox.StandardButton.Yes:
            sql = f"delete from {table_name} where {key_column} = ?"
            if table_name == "day_statuses":
                sql += """ and not exists (
                    select 1 from settings
                    where settings_key = 'status' and settings_value = day_statuses.name
                )"""
            save_change(sql, (entry_id,))

    table.selectionModel().selectionChanged.connect(update_buttons)
    table.doubleClicked.connect(change_entry)
    ui.addEntry.clicked.connect(lambda: add_entry(color="#e4f2e9" if has_color else None))
    ui.copyEntry.clicked.connect(copy_entry)
    ui.changeEntry.clicked.connect(change_entry)
    ui.deleteEntry.clicked.connect(delete_entry)
    ui.close.clicked.connect(window.close)

    if not reload_entries():
        return
    if modal:
        window.exec()
    else:
        window.setWidget(directory_widget)
        mdi_area.addSubWindow(window)
        window.show()
