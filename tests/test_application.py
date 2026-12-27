import json
import os
import unittest
from collections import deque
from datetime import date
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import MagicMock, patch

from PySide6.QtCore import QDate
from PySide6.QtGui import QColor
from PySide6.QtPdf import QPdfDocument
from PySide6.QtWidgets import (
    QApplication, QCheckBox, QColorDialog, QComboBox, QDateEdit, QDialog,
    QDialogButtonBox, QDoubleSpinBox, QLineEdit, QMessageBox, QPlainTextEdit,
    QPushButton, QTableView, QTreeView,
)
from firebird.driver import DatabaseError

from windows import order_pdf, sprav, workers
from windows.dialogs import addgroups, order, timesheet_entry
from windows.mainWindow import MainWindow


WORK_DATE = date(2026, 12, 24)
EMPLOYEE_ID = 11
EMPLOYEE_NAME = "Иванов Иван Иванович"
DAY_STATUSES = [(1, "Был"), (2, "Отпуск")]
WORK_SETTINGS = [("norma", "7,5"), ("status", "Отпуск")]
ORDER_LOOKUPS = (
    ("from employees e", [(EMPLOYEE_ID, "Иванов", "Иван", "Иванович", 21, 31)]),
    ("from order_types", [(1, "hiring", "Приём"), (2, "vacation", "Отпуск")]),
    ("from position_groups", [(31, "ИТ-отдел")]),
    ("from positions", [(21, 31, "Программист")]),
)


class ApplicationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
        cls.app = QApplication.instance() or QApplication([])

    def scripted_connection(self, *steps):
        remaining = deque(steps)
        cursor = MagicMock()
        cursor.__enter__.return_value = cursor
        cursor.rowcount = 1
        connection = MagicMock()
        connection.__enter__.return_value = connection
        connection.cursor.return_value = cursor

        def execute(sql, params=()):
            self.assertTrue(remaining, f"Unexpected SQL: {sql}")
            fragment, rows = remaining.popleft()
            self.assertIn(fragment, " ".join(sql.lower().split()))
            cursor.fetchall.return_value = rows
            cursor.fetchone.return_value = rows[0] if rows else None
            cursor.__iter__.return_value = rows

        cursor.execute.side_effect = execute
        self.addCleanup(lambda: self.assertEqual(list(remaining), []))
        return connection, cursor

    def test_worker_group_and_dismissed_filters(self):
        current = (EMPLOYEE_ID, "Иванов", "Иван", "Иванович", "Программист")
        dismissed = (12, "Сидоров", "Пётр", None, "Программист")
        connection, cursor = self.scripted_connection(
            ("from position_groups", [(31, "ИТ-отдел")]),
            ("from positions", [(31, "Программист")]),
            ("e.status <> 'dismissed'", [current]),
            ("where p.group_id = ?", [current]),
            ("where p.group_id = ?", [current, dismissed]),
        )
        main_window = MainWindow()
        self.addCleanup(main_window.close)
        with patch.object(workers, "get_connection", return_value=connection):
            main_window.ui.openWorkersWindow.trigger()
            window = main_window.ui.mdiArea.subWindowList()[0].widget()
            table = window.findChild(QTableView, "tableView")
            tree = window.findChild(QTreeView, "treeView")
            self.assertEqual(table.model().rowCount(), 1)
            self.assertEqual(table.model().index(0, 0).data(), "Иванов")
            tree.clicked.emit(tree.model().index(0, 0))
            self.assertEqual(cursor.execute.call_args.args[1], (31, 0))
            window.findChild(QCheckBox, "is_dismissed").setChecked(True)
        self.assertEqual(cursor.execute.call_args.args[1], (31, 1))
        self.assertEqual(table.model().rowCount(), 2)

    def test_exit_action_closes_main_window(self):
        window = MainWindow()
        self.addCleanup(window.close)
        window.show()
        self.assertTrue(window.isVisible())
        window.ui.exitAction.trigger()
        self.assertFalse(window.isVisible())

    def test_positions_directory_deletes_selected_position(self):
        connection, cursor = self.scripted_connection(
            ("from position_groups", [(31, "ИТ-отдел")]),
            ("from positions", [(21, 31, "Программист"), (22, 31, "Тестировщик")]),
            ("delete from positions where id = ?", []),
        )

        def interact(dialog):
            tree = dialog.findChild(QTreeView, "treeView")
            group = tree.model().index(0, 0)
            tree.setCurrentIndex(tree.model().index(0, 0, group))
            dialog.findChild(QPushButton, "delButton").click()
            self.assertEqual(tree.model().rowCount(group), 1)
            self.assertEqual(tree.model().index(0, 0, group).data(), "Тестировщик")

        with patch.object(addgroups, "get_connection", return_value=connection), patch.object(
            QDialog, "exec", interact,
        ), patch.object(QMessageBox, "question", return_value=QMessageBox.StandardButton.Yes):
            addgroups.open_directory_groups(None)
        self.assertEqual(cursor.execute.call_args.args[1], (21,))
        connection.commit.assert_called_once()

    def test_positions_directory_blocks_group_with_positions(self):
        connection, _ = self.scripted_connection(
            ("from position_groups", [(31, "ИТ-отдел")]),
            ("from positions", [(21, 31, "Программист")]),
        )

        def interact(dialog):
            tree = dialog.findChild(QTreeView, "treeView")
            tree.setCurrentIndex(tree.model().index(0, 0))
            dialog.findChild(QPushButton, "delButton").click()

        with patch.object(addgroups, "get_connection", return_value=connection), patch.object(
            QDialog, "exec", interact,
        ), patch.object(QMessageBox, "information") as information:
            addgroups.open_directory_groups(None)
        self.assertIn("В группе ещё есть должности", information.call_args.args[-1])
        connection.commit.assert_not_called()

    def test_positions_directory_reports_assigned_employees(self):
        connection, cursor = self.scripted_connection(
            ("from position_groups", [(31, "ИТ-отдел")]),
            ("from positions", [(21, 31, "Программист")]),
            ("delete from positions where id = ?", []),
        )
        execute = cursor.execute.side_effect

        def reject_delete(sql, params=()):
            execute(sql, params)
            if sql.startswith("delete"):
                raise DatabaseError("foreign key", sqlstate="23000")

        def interact(dialog):
            tree = dialog.findChild(QTreeView, "treeView")
            group = tree.model().index(0, 0)
            tree.setCurrentIndex(tree.model().index(0, 0, group))
            dialog.findChild(QPushButton, "delButton").click()
            self.assertEqual(tree.model().rowCount(group), 1)

        cursor.execute.side_effect = reject_delete
        with patch.object(addgroups, "get_connection", return_value=connection), patch.object(
            QDialog, "exec", interact,
        ), patch.object(QMessageBox, "question", return_value=QMessageBox.StandardButton.Yes), patch.object(
            QMessageBox, "warning",
        ) as warning:
            addgroups.open_directory_groups(None)
        self.assertIn("назначены сотрудники", warning.call_args.args[-1])
        connection.commit.assert_not_called()

    def test_language_editor_accepts_name_without_color(self):
        def interact(dialog):
            self.assertTrue(dialog.findChild(QPushButton, "colorButton").isHidden())
            dialog.findChild(QLineEdit, "name").setText("  Немецкий  ")
            buttons = dialog.findChild(QDialogButtonBox, "buttonBox")
            buttons.button(QDialogButtonBox.StandardButton.Ok).click()
            return dialog.result()

        with patch.object(QDialog, "exec", interact):
            self.assertEqual(sprav.edit_directory_entry(None, "Язык", "Английский", None), ("Немецкий", None))

    def test_status_editor_accepts_name_and_color(self):
        def interact(dialog):
            dialog.findChild(QLineEdit, "name").setText("Командировка")
            color_button = dialog.findChild(QPushButton, "colorButton")
            self.assertFalse(color_button.isHidden())
            color_button.click()
            buttons = dialog.findChild(QDialogButtonBox, "buttonBox")
            buttons.button(QDialogButtonBox.StandardButton.Ok).click()
            return dialog.result()

        with patch.object(QDialog, "exec", interact), patch.object(
            QColorDialog, "getColor", return_value=QColor("#2a70b8"),
        ):
            result = sprav.edit_directory_entry(None, "Состояние", "Был", "#ffffff")
        self.assertEqual(result, ("Командировка", "#2a70b8"))

    def test_new_timesheet_uses_workplace_defaults(self):
        connection, _ = self.scripted_connection(
            ("from timesheet", []), ("from day_statuses", DAY_STATUSES), ("from settings", WORK_SETTINGS),
        )

        def interact(dialog):
            hours = dialog.findChild(QDoubleSpinBox, "hours")
            status = dialog.findChild(QComboBox, "status")
            self.assertEqual(status.currentText(), "Отпуск")
            self.assertEqual(hours.value(), 7.5)
            status.setCurrentIndex(status.findText("Был"))
            self.assertEqual(hours.value(), 7.5)
            dialog.findChild(QPlainTextEdit, "note").setPlainText("Учебная отметка")
            dialog.findChild(QDialogButtonBox, "buttonBox").button(QDialogButtonBox.StandardButton.Ok).click()
            return dialog.result()

        with patch.object(timesheet_entry, "get_connection", return_value=connection), patch.object(
            timesheet_entry, "save_day_entry", return_value=True,
        ) as save, patch.object(QDialog, "exec", interact):
            result = timesheet_entry.open_timesheet_entry(None, EMPLOYEE_ID, EMPLOYEE_NAME, WORK_DATE)
        self.assertEqual(result, QDialog.DialogCode.Accepted)
        save.assert_called_once_with(EMPLOYEE_ID, WORK_DATE, None, 1, Decimal("7.50"), "Учебная отметка")

    def test_existing_timesheet_loads_saved_hours_and_cancels(self):
        connection, _ = self.scripted_connection(
            ("from timesheet", [(90, 1, Decimal("4.25"), "Исходное примечание")]),
            ("from day_statuses", DAY_STATUSES),
            ("from settings", WORK_SETTINGS),
        )

        def interact(dialog):
            hours = dialog.findChild(QDoubleSpinBox, "hours")
            self.assertEqual(hours.value(), 4.25)
            self.assertEqual(dialog.findChild(QPlainTextEdit, "note").toPlainText(), "Исходное примечание")
            hours.setValue(6.5)
            dialog.findChild(QDialogButtonBox, "buttonBox").button(QDialogButtonBox.StandardButton.Cancel).click()
            return dialog.result()

        with patch.object(timesheet_entry, "get_connection", return_value=connection), patch.object(
            timesheet_entry, "save_day_entry",
        ) as save, patch.object(QDialog, "exec", interact):
            result = timesheet_entry.open_timesheet_entry(None, EMPLOYEE_ID, EMPLOYEE_NAME, WORK_DATE)
        self.assertEqual(result, QDialog.DialogCode.Rejected)
        save.assert_not_called()

    def test_timesheet_inserts_new_mark_and_commits(self):
        connection, cursor = self.scripted_connection(
            ("with lock", [(EMPLOYEE_ID,)]), ("from timesheet", []), ("insert into timesheet", []),
        )
        with patch.object(timesheet_entry, "get_connection", return_value=connection), patch.object(
            timesheet_entry, "tpb", return_value=b"read-committed",
        ) as transaction_options:
            saved = timesheet_entry.save_day_entry(EMPLOYEE_ID, WORK_DATE, None, 1, Decimal("7.50"), "Учебная отметка")
        self.assertTrue(saved)
        transaction_options.assert_called_once_with(timesheet_entry.Isolation.READ_COMMITTED_RECORD_VERSION)
        connection.begin.assert_called_once_with(b"read-committed")
        self.assertEqual(
            cursor.execute.call_args.args[1], (EMPLOYEE_ID, WORK_DATE, 1, Decimal("7.50"), "Учебная отметка"),
        )
        connection.commit.assert_called_once()

    def test_timesheet_refuses_stale_edit(self):
        connection, _ = self.scripted_connection(
            ("with lock", [(EMPLOYEE_ID,)]),
            ("from timesheet", [(91, 1, Decimal("6.00"), "Часы изменились")]),
        )
        original = (91, 1, Decimal("8.00"), None)
        with patch.object(timesheet_entry, "get_connection", return_value=connection), patch.object(
            timesheet_entry, "tpb", return_value=b"read-committed",
        ):
            saved = timesheet_entry.save_day_entry(EMPLOYEE_ID, WORK_DATE, original, 1, Decimal("5.00"), None)
        self.assertFalse(saved)
        connection.commit.assert_not_called()

    def test_new_vacation_orders_save_calendar_days(self):
        connection, cursor = self.scripted_connection(*ORDER_LOOKUPS, ("insert into orders", []))

        def interact(dialog):
            dialog.findChild(QComboBox, "comboBox").setCurrentIndex(0)
            dialog.findChild(QComboBox, "comboBox_2").setCurrentIndex(1)
            for name, value in (
                ("dateEdit", date(2026, 12, 20)),
                ("dateEdit_9", WORK_DATE),
                ("dateEdit_10", date(2026, 12, 26)),
            ):
                dialog.findChild(QDateEdit, name).setDate(QDate(value))
            dialog.findChild(QLineEdit, "lineEdit").setText("17-к")
            dialog.findChild(QPushButton, "pushButton_2").click()
            return dialog.result()

        with patch.object(order, "get_connection", return_value=connection), patch.object(QDialog, "exec", interact):
            self.assertEqual(order.open_order(None), QDialog.DialogCode.Accepted)
        params = cursor.execute.call_args.args[1]
        self.assertEqual(params[:6], (2, EMPLOYEE_ID, "17-к", date(2026, 12, 20), WORK_DATE, date(2026, 12, 26)))
        self.assertEqual(json.loads(params[-1])["days"], 3)
        connection.commit.assert_called_once()

    def test_order_refuses_reversed_vacation_dates(self):
        connection, _ = self.scripted_connection(*ORDER_LOOKUPS)

        def interact(dialog):
            dialog.findChild(QComboBox, "comboBox").setCurrentIndex(0)
            dialog.findChild(QComboBox, "comboBox_2").setCurrentIndex(1)
            dialog.findChild(QDateEdit, "dateEdit_9").setDate(QDate(2026, 12, 26))
            dialog.findChild(QDateEdit, "dateEdit_10").setDate(QDate(2026, 12, 24))
            dialog.findChild(QPushButton, "pushButton_2").click()
            return dialog.result()

        with patch.object(order, "get_connection", return_value=connection), patch.object(
            QDialog, "exec", interact,
        ), patch.object(QMessageBox, "warning") as warning:
            self.assertEqual(order.open_order(None), QDialog.DialogCode.Rejected)
        warning.assert_called_once()
        self.assertIn("Дата окончания", warning.call_args.args[-1])
        connection.commit.assert_not_called()

    def read_pdf(self, path):
        self.assertTrue(path.read_bytes().startswith(b"%PDF-"))
        with_pdf = QPdfDocument()
        self.assertEqual(with_pdf.load(str(path)), QPdfDocument.Error.None_)
        self.assertGreaterEqual(with_pdf.pageCount(), 1)
        page = with_pdf.pagePointSize(0)
        self.assertAlmostEqual(page.width(), 595, delta=2)
        self.assertAlmostEqual(page.height(), 842, delta=2)
        text = " ".join(with_pdf.getAllText(page).text() for page in range(with_pdf.pageCount()))
        with_pdf.close()
        return " ".join(text.split())

    def test_four_order_pdf_forms_are_readable(self):
        settings = {"company name": "ООО Учебный отдел", "director fullname": EMPLOYEE_NAME}
        employee_order = dict(
            number="17-к", order_date=WORK_DATE, date_from=WORK_DATE, date_to=WORK_DATE,
            employee_name=EMPLOYEE_NAME, group_name="ИТ-отдел", position_name="Программист", note="",
        )
        documents = (
            ("hiring", "Т-1", {"salary": "52000"}, "52000"),
            ("dismissal", "Т-8", {"reason": "Заявление работника"}, "Заявление работника"),
            ("vacation", "Т-6", {"vacation_kind": "annual", "days": 1}, "Ежегодный оплачиваемый отпуск"),
            ("trip", "Т-9", {"destination": "Владимир"}, "Владимир"),
        )
        with TemporaryDirectory() as output:
            for code, form, details, expected in documents:
                with self.subTest(form=form):
                    path = Path(output) / f"{code}.pdf"
                    with patch.object(order_pdf, "choose_pdf_file", return_value=str(path)):
                        order_pdf.save_order_pdf(None, dict(employee_order, type_code=code, details=details), settings)
                    text = self.read_pdf(path)
                    for fragment in (form, "Иванов", "Учебный отдел", "17-к", expected):
                        self.assertIn(fragment, text)

    def test_orders_register_pdf_has_period_rows_and_count(self):
        with TemporaryDirectory() as output:
            path = Path(output) / "registry.pdf"
            with patch.object(order_pdf, "choose_pdf_file", return_value=str(path)):
                order_pdf.save_orders_register(
                    None, WORK_DATE, date(2026, 12, 26),
                    [("24.12.2026", "17-к", EMPLOYEE_NAME, "Отпуск"),
                     ("25.12.2026", "18-к", "Сидоров Пётр", "Командировка")],
                )
            text = self.read_pdf(path)
            for fragment in ("Реестр приказов", "24.12.2026", "26.12.2026", "17-к", "18-к", "Всего приказов 2"):
                self.assertIn(fragment, text)


if __name__ == "__main__":
    unittest.main()
