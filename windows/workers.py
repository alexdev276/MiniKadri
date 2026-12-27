from PySide6.QtGui import QStandardItem, QStandardItemModel
from ui_workers import Ui_WorkersWindow
from PySide6.QtWidgets import QDialog, QMdiSubWindow, QMessageBox, QWidget
from PySide6.QtCore import Qt
from firebird.driver import DatabaseError, IntegrityError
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

    def selected_worker():
        rows = table.selectionModel().selectedRows()
        return rows[0] if rows else None

    def update_worker_buttons():
        has_selection = selected_worker() is not None
        ui_workers.copyWorker.setEnabled(has_selection)
        ui_workers.changeWorker.setEnabled(has_selection)
        ui_workers.deleteWorker.setEnabled(has_selection)

    def fill_workers_table(workers):
        table_model.setRowCount(0)
        for employee_id, *values in workers:
            items = [QStandardItem(value or "") for value in values]
            items[0].setData(employee_id, Qt.ItemDataRole.UserRole)
            table_model.appendRow(items)
        update_worker_buttons()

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
                    join positions p on p.id = e.position_id
                    where p.group_id = ?
                      and (? = 1 or e.status <> 'dismissed')
                """, (group_id, int(show_dismissed)))
                workers = cursor.fetchall()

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
                        where (? = 1 or e.status <> 'dismissed')
                        order by e.last_name, e.first_name
                        """, (int(show_dismissed),))
                workers = cursor.fetchall()
        fill_workers_table(workers)

    def refresh_workers():
        if department_index is None:
            show_all_workers()
        else:
            show_department_workers(department_index)

    def open_selected_employee():
        index = selected_worker()
        if index is None:
            return
        employee_id = index.data(Qt.ItemDataRole.UserRole)
        if open_employee_card(workers_widget, False, employee_id) == QDialog.DialogCode.Accepted:
            refresh_workers()

    def copy_worker():
        index = selected_worker()
        if index is None:
            return

        employee_id = index.data(Qt.ItemDataRole.UserRole)
        try:
            with get_connection() as conn, conn.cursor() as cursor:
                cursor.execute("""
                    insert into employees (
                        last_name, first_name, middle_name, birth_date, position_id, inn,
                        date_start, work_phone, home_phone, self_phone, note, photo, status
                    )
                    select last_name, first_name, middle_name, birth_date, position_id, inn,
                           date_start, work_phone, home_phone, self_phone, note, photo, status
                    from employees where id = ?
                    returning id
                """, (employee_id,))
                copied = cursor.fetchone()
                if copied is not None and copied[0] is not None:
                    copy_id = copied[0]
                    cursor.execute("""
                        insert into education (employee_id, institution, speciality, year_end)
                        select ?, institution, speciality, year_end
                        from education where employee_id = ?
                    """, (copy_id, employee_id))
                    cursor.execute("""
                        insert into employee_languages (employee_id, language_id)
                        select ?, language_id from employee_languages where employee_id = ?
                    """, (copy_id, employee_id))
                    cursor.execute("""
                        insert into military (
                            employee_id, is_registered, category, rank, vus, office, profile,
                            fitness_category, general_registration, special_registration, deregistration_note
                        )
                        select ?, is_registered, category, rank, vus, office, profile,
                               fitness_category, general_registration, special_registration, deregistration_note
                        from military where employee_id = ?
                    """, (copy_id, employee_id))
                    cursor.execute("""
                        insert into employee_passports (
                            employee_id, series, number, issued_by, issue_date, department_code,
                            registration_adress, verified, verified_at, verified_by, birth_place,
                            document_type, registration_postal_code, registration_locality,
                            registration_street, registration_house, registration_building,
                            registration_apartment, residence_postal_code, residence_locality,
                            residence_street, residence_house, residence_building,
                            residence_apartment, residence_registration_date
                        )
                        select ?, series, number, issued_by, issue_date, department_code,
                               registration_adress, verified, verified_at,
                               case when verified_by = employee_id then ? else verified_by end,
                               birth_place, document_type, registration_postal_code, registration_locality,
                               registration_street, registration_house, registration_building,
                               registration_apartment, residence_postal_code, residence_locality,
                               residence_street, residence_house, residence_building,
                               residence_apartment, residence_registration_date
                        from employee_passports where employee_id = ?
                    """, (copy_id, copy_id, employee_id))
                    conn.commit()
        except DatabaseError:
            QMessageBox.warning(workers_widget, "Копирование", "Не удалось скопировать карточку работника.")
            return

        refresh_workers()
        if copied is None or copied[0] is None:
            QMessageBox.warning(workers_widget, "Копирование", "Работник не найден.")
            return

        matches = table_model.match(
            table_model.index(0, 0), Qt.ItemDataRole.UserRole, copy_id, 1, Qt.MatchFlag.MatchExactly,
        )
        if matches:
            table.selectRow(matches[0].row())
            table.scrollTo(matches[0])

    def delete_worker():
        index = selected_worker()
        if index is None:
            return

        employee_id = index.data(Qt.ItemDataRole.UserRole)
        name = " ".join(index.siblingAtColumn(column).data() for column in range(3)).strip()
        answer = QMessageBox.question(
            workers_widget, "Удаление", f"Удалить карточку работника «{name}»?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )
        if answer != QMessageBox.StandardButton.Yes:
            return

        try:
            with get_connection() as conn, conn.cursor() as cursor:
                cursor.execute("delete from employee_passports where employee_id = ?", (employee_id,))
                cursor.execute("delete from employee_languages where employee_id = ?", (employee_id,))
                cursor.execute("delete from education where employee_id = ?", (employee_id,))
                cursor.execute("delete from military where employee_id = ?", (employee_id,))
                cursor.execute("delete from employees where id = ?", (employee_id,))
                conn.commit()
        except IntegrityError:
            QMessageBox.warning(workers_widget, "Удаление", "На работника ссылаются другие записи.")
            return
        except DatabaseError:
            QMessageBox.warning(workers_widget, "Удаление", "Не удалось удалить карточку работника.")
            return

        refresh_workers()

    show_all_workers()

    tree.clicked.connect(show_department_workers)
    table.selectionModel().selectionChanged.connect(update_worker_buttons)
    table.doubleClicked.connect(open_selected_employee)
    ui_workers.is_dismissed.toggled.connect(refresh_workers)
    ui_workers.close.clicked.connect(sub_window.close)
    ui_workers.showAll.clicked.connect(show_all_workers)
    ui_workers.groups.clicked.connect(lambda: open_directory_groups(workers_widget))
    ui_workers.addWorker.clicked.connect(lambda: open_employee_card(workers_widget, True))
    ui_workers.copyWorker.clicked.connect(copy_worker)
    ui_workers.changeWorker.clicked.connect(open_selected_employee)
    ui_workers.deleteWorker.clicked.connect(delete_worker)

    sub_window.setWidget(workers_widget)
    obj.ui.mdiArea.addSubWindow(sub_window)
    sub_window.show()
