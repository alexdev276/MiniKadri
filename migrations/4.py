from database import get_connection


if __name__ == "__main__":
    with get_connection() as connection, connection.cursor() as cursor:
        cursor.execute("""
            select 1 from rdb$relation_fields
            where rdb$relation_name = ? and rdb$field_name = ?
        """, ("TIMESHEET", "NOTE"))
        if cursor.fetchone() is None:
            cursor.execute("alter table timesheet add note blob sub_type text")
            connection.commit()
