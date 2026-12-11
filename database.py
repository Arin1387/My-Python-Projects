import sqlite3


# This function creates the student database.
def create_database():

    connection = sqlite3.connect("students.db")

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT,
            family TEXT,
            weight REAL,
            height REAL,
            birth_year INTEGER,
            bmi REAL
        )
    """)

    connection.commit()
    connection.close()

# This function adds a student to the database.
def add_student(name, family, weight, height, birth_year, bmi):

    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO students
        (name, family, weight, height, birth_year, bmi)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (name, family, weight, height, birth_year, bmi))

    connection.commit()
    connection.close()

# This function returns all students.
def get_students():

    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    connection.close()

    return students

# This function deletes a student by ID.
def delete_student(student_id):

    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    cursor.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    connection.commit()
    connection.close()

# This function searches for a student by name.
def search_student(name):

    connection = sqlite3.connect("students.db")
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE name LIKE ?",
        ("%" + name + "%",)
    )

    students = cursor.fetchall()

    connection.close()

    return students

