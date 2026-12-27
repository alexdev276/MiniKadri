from database import get_connection
from init_db import default_employee_statuses, employee_statuses_fk, employee_statuses_table


if __name__ == "__main__":
    with get_connection() as connection, connection.cursor() as cursor:
        cursor.execute(
            "select 1 from rdb$relation_constraints where rdb$constraint_name = ?",
            ("FK_EMPLOYEES_STATUS",),
        )
        if cursor.fetchone() is None:
            cursor.execute(
                "select 1 from rdb$relations where rdb$relation_name = ?",
                ("EMPLOYEE_STATUSES",),
            )
            if cursor.fetchone() is None:
                cursor.execute(employee_statuses_table)
                connection.commit()

            cursor.execute("select code from employee_statuses")
            existing_codes = {code for code, in cursor}
            for code, name, color in default_employee_statuses:
                if code not in existing_codes:
                    cursor.execute(
                        "insert into employee_statuses (code, name, color) values (?, ?, ?)",
                        (code, name, color),
                    )

            cursor.execute("""
                insert into employee_statuses (code, name, color)
                select distinct e.status, e.status, '#e4f2e9'
                from employees e
                where not exists (select 1 from employee_statuses s where s.code = e.status)
            """)
            connection.commit()
            cursor.execute(employee_statuses_fk)
            connection.commit()
