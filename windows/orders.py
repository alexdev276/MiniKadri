from PySide6.QtCore import QDate, QLocale, Qt
from PySide6.QtGui import QStandardItem, QStandardItemModel
from PySide6.QtWidgets import QAbstractItemView, QDialog, QMdiSubWindow, QMessageBox, QWidget
from firebird.driver import DatabaseError

from database import get_connection
from ui_orders import Ui_Form as Ui_Orders
from windows.dialogs.order import open_order
from windows.order_pdf import save_orders_register
from windows.settings import get_settings


def open_orders(obj):
    mdi_area = obj.ui.mdiArea
    for window in mdi_area.subWindowList():
        if window.objectName() == "OrdersWindow":
            mdi_area.setActiveSubWindow(window)
            return

    orders_widget = QWidget()
    ui = Ui_Orders()
    ui.setupUi(orders_widget)
    ui.pushButton_3.setEnabled(False)

    sub_window = QMdiSubWindow()
    sub_window.setObjectName("OrdersWindow")
    sub_window.setWindowTitle("Приказы")
    sub_window.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)

    start_date = ui.dateEdit
    end_date = ui.dateEdit_2
    locale = QLocale("ru_RU")
    date_format = "dd.MM.yyyy"
    for edit in (start_date, end_date):
        edit.setLocale(locale)
        edit.setDisplayFormat(date_format)
        edit.setCalendarPopup(True)
        edit.setKeyboardTracking(False)

    try:
        settings = dict(get_settings())
        interval = max(0, int(settings.get("order interval", 100)))
    except DatabaseError:
        QMessageBox.warning(obj, "Приказы", "Не удалось загрузить настройки интервала.")
        return
    except (TypeError, ValueError):
        interval = 100

    today = QDate.currentDate()
    start_date.setDate(today.addDays(-min(interval, start_date.minimumDate().daysTo(today))))
    end_date.setDate(today.addDays(min(interval, today.daysTo(end_date.maximumDate()))))

    table = ui.tableView
    table_model = QStandardItemModel(table)
    table_model.setHorizontalHeaderLabels(["Дата", "Номер", "ФИО", "Тип приказа"])
    table.setModel(table_model)
    table.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
    table.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
    table.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)
    table.horizontalHeader().setStretchLastSection(True)
    table.verticalHeader().setDefaultSectionSize(max(24, table.fontMetrics().height() + 8))
    for column, width in enumerate((112, 90, 200)):
        table.setColumnWidth(column, width)

    def selected_order():
        rows = table.selectionModel().selectedRows()
        return rows[0] if rows else None

    def update_buttons():
        selected = selected_order() is not None
        ui.pushButton_4.setEnabled(selected)
        ui.pushButton_5.setEnabled(selected)

    def refresh_orders(selected_id=None):
        start = start_date.date()
        end = end_date.date()
        try:
            with get_connection() as conn, conn.cursor() as cursor:
                cursor.execute("""
                    select o.id, o.order_date, o.number, e.last_name, e.first_name, e.middle_name, t.name
                    from orders o
                    join employees e on e.id = o.employee_id
                    join order_types t on t.id = o.order_type_id
                    where o.order_date between ? and ?
                    order by o.order_date desc, o.id desc
                """, (start.toPython(), end.toPython()))
                orders = cursor.fetchall()
        except DatabaseError:
            table_model.setRowCount(0)
            ui.pushButton_3.setEnabled(False)
            update_buttons()
            QMessageBox.warning(orders_widget, "Приказы", "Не удалось загрузить список приказов.")
            return

        table_model.setRowCount(0)
        for order_id, date, number, last_name, first_name, middle_name, order_type in orders:
            name = " ".join(part for part in (last_name, first_name, middle_name) if part)
            date_item = QStandardItem(locale.toString(QDate(date), date_format))
            date_item.setData(order_id, Qt.ItemDataRole.UserRole)
            table_model.appendRow([
                date_item, QStandardItem(number or ""), QStandardItem(name), QStandardItem(order_type),
            ])
            if order_id == selected_id:
                table.selectRow(date_item.row())
        start_text = locale.toString(start, date_format)
        end_text = locale.toString(end, date_format)
        sub_window.setWindowTitle(f"Приказы · {start_text} – {end_text}")
        ui.pushButton_3.setEnabled(True)
        update_buttons()

    def change_start(date):
        if date > end_date.date():
            end_date.setDate(date)
        else:
            refresh_orders()

    def change_end(date):
        if date < start_date.date():
            start_date.setDate(date)
        else:
            refresh_orders()

    def add_order():
        if open_order(orders_widget) == QDialog.DialogCode.Accepted:
            refresh_orders()

    def change_order():
        index = selected_order()
        if index is None:
            return
        order_id = index.data(Qt.ItemDataRole.UserRole)
        if open_order(orders_widget, order_id) == QDialog.DialogCode.Accepted:
            refresh_orders(order_id)

    def delete_order():
        index = selected_order()
        if index is None:
            return
        order_id = index.data(Qt.ItemDataRole.UserRole)
        number = index.siblingAtColumn(1).data()
        name = f" № {number}" if number else ""
        answer = QMessageBox.question(
            orders_widget, "Удаление", f"Удалить приказ{name} от {index.data()}?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if answer != QMessageBox.StandardButton.Yes:
            return
        try:
            with get_connection() as conn, conn.cursor() as cursor:
                cursor.execute("delete from orders where id = ?", (order_id,))
                conn.commit()
        except DatabaseError:
            QMessageBox.warning(orders_widget, "Приказы", "Не удалось удалить приказ.")
            return
        refresh_orders()

    def print_orders():
        rows = [
            [table_model.item(row, column).text() for column in range(table_model.columnCount())]
            for row in range(table_model.rowCount())
        ]
        save_orders_register(orders_widget, start_date.date().toPython(), end_date.date().toPython(), rows)

    start_date.dateChanged.connect(change_start)
    end_date.dateChanged.connect(change_end)
    table.selectionModel().selectionChanged.connect(update_buttons)
    table.doubleClicked.connect(change_order)
    ui.pushButton_2.clicked.connect(add_order)
    ui.pushButton_3.clicked.connect(print_orders)
    ui.pushButton_4.clicked.connect(change_order)
    ui.pushButton_5.clicked.connect(delete_order)
    ui.pushButton_6.clicked.connect(sub_window.close)

    sub_window.setWidget(orders_widget)
    mdi_area.addSubWindow(sub_window)
    sub_window.show()
    refresh_orders()
