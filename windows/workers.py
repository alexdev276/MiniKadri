from PySide6.QtGui import QStandardItem, QStandardItemModel
from ui_workers import Ui_WorkersWindow
from PySide6.QtWidgets import QDialog, QMdiSubWindow, QWidget
from PySide6.QtCore import Qt
from database import get_connection
from windows.dialogs.addgroups import open_directory_groups
from windows.dialogs.employee_card import open_employee_card


def open_workers(obj):
    if "WorkersWindow" in obj.ui.mdiArea.subWindowList():
        obj.ui.mdiArea.setActiveSubWindow("WorkersWindow")
        return

    workers_widget = QWidget()
    ui_workers = Ui_WorkersWindow()
    ui_workers.setupUi(workers_widget)

    sub_window = QMdiSubWindow()
    sub_window.setObjectName("WorkersWindow")
    sub_window.setWindowTitle("Справочник работников")

    tree = ui_workers.treeView
    tree_model = QStandardItemModel(tree)
    tree_model.setHorizontalHeaderLabels(["Группы и должности"])
    groups = {}
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute("select id, name from position_groups order by name")
            for g_id, name in cursor.fetchall():
                group = QStandardItem(name)
                group.setData(g_id, Qt.ItemDataRole.UserRole)
                groups[g_id] = group
                tree_model.appendRow(group)
            cursor.execute("select group_id, name from positions order by name")
            for g_id, name in cursor.fetchall():
                position = QStandardItem(name)
                position.setData(g_id, Qt.ItemDataRole.UserRole)
                groups[g_id].appendRow(position)
    tree.setModel(tree_model)

    table = ui_workers.tableView
    table_model = QStandardItemModel(table)
    table_model.setHorizontalHeaderLabels(["Фамилия", "Имя", "Отчество", "Должность"])
    table.setModel(table_model)
    table.setSortingEnabled(True)

    def fill_workers_table(workers):
        table_model.setRowCount(0)
        for employee_id, *values in workers:
            items = [QStandardItem(value or "") for value in values]
            items[0].setData(employee_id, Qt.ItemDataRole.UserRole)
            table_model.appendRow(items)

    department_index = None

    def show_department_workers(index):
        nonlocal department_index
        if not index.isValid():
            return
        department_index = index
        group_id = index.data(Qt.ItemDataRole.UserRole)
        show_dismissed = ui_workers.is_dismissed.isChecked()

        with get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute("""
                    select e.id, e.last_name, e.first_name, e.middle_name, p.name
                    from employees e
                    join positions p ON p.id = e.position_id
                    where p.group_id = ?
                      and (? = 1 OR e.status = 'active')
                """, (group_id, int(show_dismissed)))
                workers = cursor.fetchall()

        table_model.setRowCount(0)
        fill_workers_table(workers)

    def show_all_workers():
        nonlocal department_index
        department_index = None
        show_dismissed = ui_workers.is_dismissed.isChecked()
        with get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute("""
                        select e.id, e.last_name, e.first_name, e.middle_name, p.name
                        from employees e
                        join positions p on p.id = e.position_id
                        where (? = 1 OR e.status = 'active')
                        order by e.last_name, e.first_name
                        """, (int(show_dismissed),))
                workers = cursor.fetchall()
        table_model.setRowCount(0)
        fill_workers_table(workers)

    def refresh_workers():
        if department_index is None:
            show_all_workers()
        else:
            show_department_workers(department_index)

    show_all_workers()

    tree.clicked.connect(show_department_workers)
    ui_workers.is_dismissed.toggled.connect(refresh_workers)
    ui_workers.close.clicked.connect(sub_window.close)
    ui_workers.showAll.clicked.connect(show_all_workers)
    ui_workers.groups.clicked.connect(lambda: open_directory_groups(workers_widget))
    ui_workers.addWorker.clicked.connect(lambda: open_employee_card(workers_widget, True))

    def open_selected_employee(index):
        first_cell = index.sibling(index.row(), 0)
        employee_id = first_cell.data(Qt.ItemDataRole.UserRole)
        if employee_id is None:
            return
        if open_employee_card(workers_widget, False, employee_id) == QDialog.DialogCode.Accepted:
            refresh_workers()

    table.clicked.connect(open_selected_employee)

    sub_window.setWidget(workers_widget)
    obj.ui.mdiArea.addSubWindow(sub_window)
    sub_window.show()
