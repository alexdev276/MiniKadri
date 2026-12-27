from database import get_connection


if __name__ == "__main__":
    with get_connection() as connection, connection.cursor() as cursor:
        cursor.execute("""
            select trim(rdb$relation_name) from rdb$relations
            where rdb$relation_name in (?, ?)
        """, ("ORDER_TEMPLATES", "EMPLOYEE_DOCUMENTS"))
        tables = {name for name, in cursor}

        cursor.execute("""
            select 1 from rdb$relation_fields
            where rdb$relation_name = ? and rdb$field_name = ?
        """, ("ORDERS", "CONTENT_MARKDOWN"))
        has_content_markdown = cursor.fetchone() is not None

        if "ORDER_TEMPLATES" in tables:
            cursor.execute("drop table order_templates")
        if "EMPLOYEE_DOCUMENTS" in tables:
            cursor.execute("drop table employee_documents")
        if has_content_markdown:
            cursor.execute("alter table orders drop content_markdown")
        connection.commit()
