from PySide6.QtCore import QDate, QLocale, Qt
from PySide6.QtGui import QBrush, QColor, QPalette, QStandardItem, QStandardItemModel
from PySide6.QtWidgets import QDialog, QMdiSubWindow, QMessageBox, QWidget
from firebird.driver import DatabaseError

from database import get_connection
from ui_calendar import Ui_CalendarWindow
from windows.dialogs.timesheet_entry import open_timesheet_entry
from windows.table_colors import set_cell_color


def open_calendar(obj):
    mdi_area = obj.ui.mdiArea
    for window in mdi_area.subWindowList():
        if window.objectName() == "CalendarWindow":
            mdi_area.setActiveSubWindow(window)
            return

    calendar_widget = QWidget()
    ui_calendar = Ui_CalendarWindow()
    ui_calendar.setupUi(calendar_widget)

    sub_window = QMdiSubWindow()
    sub_window.setObjectName("CalendarWindow")
    sub_window.setWindowTitle(calendar_widget.windowTitle())
    sub_window.setAttribute(Qt.WidgetAttribute.WA_DeleteOnClose)

    tree = ui_calendar.treeView
    tree_model = QStandardItemModel(tree)
    all_groups = QStandardItem("Все группы")
    all_groups.setData((None, None), Qt.ItemDataRole.UserRole)
    tree_model.appendRow(all_groups)
    groups = {}
    try:
        with get_connection() as conn, conn.cursor() as cursor:
            cursor.execute("select id, name from position_groups order by name")
            for group_id, name in cursor:
                group = QStandardItem(name)
                group.setData((group_id, None), Qt.ItemDataRole.UserRole)
                groups[group_id] = group
                all_groups.appendRow(group)
            cursor.execute("select id, group_id, name from positions order by name")
            for position_id, group_id, name in cursor:
                position = QStandardItem(name)
                position.setData((group_id, position_id), Qt.ItemDataRole.UserRole)
                groups[group_id].appendRow(position)
    except DatabaseError:
        QMessageBox.warning(obj, "Календарь кадровика", "Не удалось загрузить группы и должности.")
        return

    tree.setModel(tree_model)
    tree.expand(all_groups.index())
    tree.setCurrentIndex(all_groups.index())

    locale = QLocale("ru_RU")
    ui_calendar.startDate.setLocale(locale)
    ui_calendar.startDate.setDate(QDate.currentDate())

    table = ui_calendar.tableView
    table_model = QStandardItemModel(table)
    table.setModel(table_model)
    table_header = table.horizontalHeader()
    table_header.setDefaultSectionSize(max(44, table_header.fontMetrics().horizontalAdvance("сент") + 16))
    table_header.setMinimumHeight(2 * table_header.fontMetrics().lineSpacing() + 8)
    table.verticalHeader().setDefaultSectionSize(max(24, table.fontMetrics().height() + 8))
    table.verticalHeader().hide()

    for view in (tree, table):
        palette = view.palette()
        palette.setColor(QPalette.ColorRole.Highlight, QColor("#24558a"))
        palette.setColor(QPalette.ColorRole.HighlightedText, QColor("#ffffff"))
        view.setPalette(palette)

    dark_headers = table_header.palette().color(QPalette.ColorRole.Button).lightness() < 128
    today_color = QBrush(QColor("#a7d2ff" if dark_headers else "#1557a8"))
    weekend_color = QBrush(QColor("#ffb0a8" if dark_headers else "#982a25"))
    dark_table = table.palette().color(QPalette.ColorRole.Base).lightness() < 128
    name_background = QColor("#25392e" if dark_table else "#e4f2e9")
    birthday_background = QColor("#5c441a" if dark_table else "#fff0bc")
    dates = []
    employees = {}
    work_days = {}

    def fill_calendar():
        table_model.clear()
        table_model.setColumnCount(len(dates) + 1)
        table_model.setHorizontalHeaderItem(0, QStandardItem("Сотрудник"))
        table.setColumnWidth(0, 180)
        today = QDate.currentDate()
        for column, date in enumerate(dates, start=1):
            day = QDate(date)
            month = locale.toString(day, "MMM").rstrip(".")
            header = QStandardItem(f"{day.day()}\n{month}")
            header.setToolTip(locale.toString(day, "dddd, d MMMM yyyy"))
            if day == today:
                header.setForeground(today_color)
            elif day.dayOfWeek() >= 6:
                header.setForeground(weekend_color)
            table_model.setHorizontalHeaderItem(column, header)

        show_hours = ui_calendar.showHours.isChecked()
        show_birthdays = ui_calendar.showBirthdays.isChecked()
        for employee_id, (last_name, first_name, middle_name, birth_date) in employees.items():
            initials = "".join(f"{part[0]}." for part in (first_name, middle_name) if part)
            name = QStandardItem(f"{last_name} {initials}".strip())
            name.setData(employee_id, Qt.ItemDataRole.UserRole)
            name.setToolTip(" ".join(part for part in (last_name, first_name, middle_name) if part))
            set_cell_color(name, name_background)
            items = [name]
            for day in dates:
                entries = work_days.get((employee_id, day), ())
                cell = QStandardItem()
                cell.setTextAlignment(Qt.AlignmentFlag.AlignCenter)
                labels = []
                text = []
                if entries:
                    labels.extend(dict.fromkeys(status for status, _, _ in entries))
                    hours = sum(hours_worked for _, _, hours_worked in entries)
                    if show_hours and hours:
                        text.append(f"{hours:.2f}".rstrip("0").rstrip(".").replace(".", ","))
                    color = QColor("#" + entries[0][1].strip().lstrip("#"))
                    if color.isValid():
                        set_cell_color(cell, color)

                if show_birthdays and (day.month, day.day) == (birth_date.month, birth_date.day):
                    labels.append("День рождения")
                    text.append("✦")
                    if not entries:
                        set_cell_color(cell, birthday_background)

                cell.setText(" ".join(text))
                cell.setToolTip("\n".join(labels))
                items.append(cell)
            table_model.appendRow(items)

    def refresh_calendar():
        nonlocal dates
        start = ui_calendar.startDate.date()
        end = min(start.addDays(30), QDate(9999, 12, 31))
        dates = [start.addDays(offset).toPython() for offset in range(start.daysTo(end) + 1)]
        group_id, position_id = tree.currentIndex().data(Qt.ItemDataRole.UserRole)

        employees.clear()
        work_days.clear()
        try:
            with get_connection() as conn, conn.cursor() as cursor:
                cursor.execute("""
                    select e.id, e.last_name, e.first_name, e.middle_name, e.birth_date,
                           t.work_date, s.name, s.color, t.hours_worked
                    from employees e
                    join positions p on p.id = e.position_id
                    left join timesheet t on t.employee_id = e.id and t.work_date between ? and ?
                    left join day_statuses s on s.id = t.status_id
                    where (e.status <> 'dismissed' or t.id is not null)
                      and (? = 1 or p.group_id = ?)
                      and (? = 1 or p.id = ?)
                    order by e.last_name, e.first_name, e.middle_name, e.id, t.work_date, t.id
                """, (dates[0], dates[-1], int(group_id is None), group_id,
                      int(position_id is None), position_id))
                for row in cursor:
                    employee_id, last_name, first_name, middle_name, birth_date, work_date, status, color, hours = row
                    employees[employee_id] = (last_name, first_name, middle_name, birth_date)
                    if work_date is not None:
                        work_days.setdefault((employee_id, work_date), []).append((status, color, hours))
        except DatabaseError:
            employees.clear()
            work_days.clear()
            QMessageBox.warning(sub_window, "Календарь кадровика", "Не удалось загрузить записи табеля.")

        fill_calendar()

    def edit_day(index):
        if not index.isValid() or index.column() == 0:
            return
        column = index.column()
        employee = index.siblingAtColumn(0)
        employee_id = employee.data(Qt.ItemDataRole.UserRole)
        employee_name = employee.data(Qt.ItemDataRole.ToolTipRole)
        work_date = dates[column - 1]
        if open_timesheet_entry(calendar_widget, employee_id, employee_name, work_date) == QDialog.DialogCode.Accepted:
            refresh_calendar()
            matches = table_model.match(
                table_model.index(0, 0), Qt.ItemDataRole.UserRole, employee_id, 1, Qt.MatchFlag.MatchExactly,
            )
            if matches:
                table.setCurrentIndex(matches[0].siblingAtColumn(column))

    start_date = ui_calendar.startDate
    start_date.dateChanged.connect(refresh_calendar)
    tree.selectionModel().currentChanged.connect(refresh_calendar)
    table.doubleClicked.connect(edit_day)
    ui_calendar.today.clicked.connect(lambda: start_date.setDate(QDate.currentDate()))
    ui_calendar.previousDay.clicked.connect(lambda: start_date.setDate(start_date.date().addDays(-1)))
    ui_calendar.nextDay.clicked.connect(lambda: start_date.setDate(start_date.date().addDays(1)))
    ui_calendar.previousMonth.clicked.connect(lambda: start_date.setDate(start_date.date().addMonths(-1)))
    ui_calendar.nextMonth.clicked.connect(lambda: start_date.setDate(start_date.date().addMonths(1)))
    ui_calendar.showHours.toggled.connect(fill_calendar)
    ui_calendar.showBirthdays.toggled.connect(fill_calendar)
    ui_calendar.close.clicked.connect(sub_window.close)
    sub_window.aboutToActivate.connect(refresh_calendar)

    sub_window.setWidget(calendar_widget)
    mdi_area.addSubWindow(sub_window)
    sub_window.resize(calendar_widget.size())
    sub_window.show()
    if not dates:
        refresh_calendar()
