from database import get_connection


statements = (
    "ALTER TABLE employee_passports ADD birth_place VARCHAR(255)",
    "ALTER TABLE employee_passports ADD document_type VARCHAR(100)",
    "ALTER TABLE employee_passports ADD registration_postal_code VARCHAR(20)",
    "ALTER TABLE employee_passports ADD registration_locality VARCHAR(150)",
    "ALTER TABLE employee_passports ADD registration_street VARCHAR(150)",
    "ALTER TABLE employee_passports ADD registration_house VARCHAR(30)",
    "ALTER TABLE employee_passports ADD registration_building VARCHAR(30)",
    "ALTER TABLE employee_passports ADD registration_apartment VARCHAR(30)",
    "ALTER TABLE employee_passports ADD residence_postal_code VARCHAR(20)",
    "ALTER TABLE employee_passports ADD residence_locality VARCHAR(150)",
    "ALTER TABLE employee_passports ADD residence_street VARCHAR(150)",
    "ALTER TABLE employee_passports ADD residence_house VARCHAR(30)",
    "ALTER TABLE employee_passports ADD residence_building VARCHAR(30)",
    "ALTER TABLE employee_passports ADD residence_apartment VARCHAR(30)",
    "ALTER TABLE employee_passports ADD residence_registration_date DATE",
    "ALTER TABLE military ADD profile VARCHAR(100)",
    "ALTER TABLE military ADD fitness_category VARCHAR(50)",
    "ALTER TABLE military ADD general_registration VARCHAR(100)",
    "ALTER TABLE military ADD special_registration VARCHAR(100)",
    "ALTER TABLE military ADD deregistration_note VARCHAR(255)",
)

if __name__ == "__main__":
    with get_connection() as connection, connection.cursor() as cursor:
        for statement in statements:
            cursor.execute(statement)
        connection.commit()
