import os
import unittest
from datetime import date
from decimal import Decimal
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from firebird.driver import DatabaseError, connect, create_database

from init_db import insert_default, schema
from windows.dialogs import timesheet_entry


@unittest.skipUnless(os.environ.get("MINIKADRI_FIREBIRD_TESTS") == "1", "requires a local Firebird engine")
class FirebirdTests(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.database_path = str(Path(directory.name) / "minikadri_test.fdb")
        with create_database(self.database_path, user="SYSDBA", charset="UTF8", overwrite=False) as connection:
            schema(connection)
            insert_default(connection)
            with connection.cursor() as cursor:
                cursor.execute("select id from position_groups where name = ?", ("IT отдел",))
                group_id, = cursor.fetchone()
                cursor.execute("insert into positions (id, group_id, name) values (?, ?, ?)",
                               (101, group_id, "Тестовый программист"))
                cursor.execute("""
                    insert into employees (id, last_name, first_name, birth_date, position_id, inn)
                    values (?, ?, ?, ?, ?, ?)
                """, (201, "Иванов", "Иван", date(1995, 5, 14), 101, "0000000001"))
                cursor.execute("select id from day_statuses where code = ?", ("was",))
                self.status_id, = cursor.fetchone()
                cursor.execute("select id from languages where name = ?", ("Английский",))
                self.language_id, = cursor.fetchone()
            connection.commit()
        self.work_date = date(2026, 12, 24)

    def open_connection(self):
        return connect(self.database_path, user="SYSDBA", charset="UTF8")

    def test_timesheet_data_survives_reopen(self):
        with patch.object(timesheet_entry, "get_connection", self.open_connection):
            self.assertTrue(timesheet_entry.save_day_entry(
                201, self.work_date, None, self.status_id, Decimal("7.50"), "Учебная отметка",
            ))
        with self.open_connection() as connection, connection.cursor() as cursor:
            rows = timesheet_entry.load_day_entries(cursor, 201, self.work_date)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0][1:], (self.status_id, Decimal("7.50"), "Учебная отметка"))

    def test_timesheet_rejects_nonexistent_employee(self):
        with self.open_connection() as connection, connection.cursor() as cursor:
            with self.assertRaises(DatabaseError) as error:
                cursor.execute("""
                    insert into timesheet (employee_id, work_date, status_id, hours_worked)
                    values (?, ?, ?, ?)
                """, (9999, self.work_date, self.status_id, Decimal("8.00")))
            self.assertEqual(error.exception.sqlstate, "23000")

    def test_employee_language_pair_is_unique(self):
        with self.open_connection() as connection, connection.cursor() as cursor:
            sql = "insert into employee_languages (employee_id, language_id) values (?, ?)"
            cursor.execute(sql, (201, self.language_id))
            with self.assertRaises(DatabaseError) as error:
                cursor.execute(sql, (201, self.language_id))
            self.assertEqual(error.exception.sqlstate, "23000")


if __name__ == "__main__":
    unittest.main()
