from database import get_connection

statements = (
    """alter table employees
            add inn varchar(10);
        """,
        """alter table employees
            add date_start date;
        """,
        """alter table employees
            add work_phone varchar(20);
        """,
        """alter table employees
            add home_phone varchar(20);
        """,
        """alter table employees
            add self_phone varchar(20);
        """
)

with get_connection() as connection:
    with connection.cursor() as cursor:
        for statement in statements:
            cursor.execute(statement)
    connection.commit()