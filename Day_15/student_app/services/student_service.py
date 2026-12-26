#  processes the student information

from database.db import get_connection
from models.student_model import Student


def add_student(name, email, age):

    student = Student(name, email, age)

    conn = get_connection()

    cursor = conn.execute(
        "INSERT INTO students (name, email, age) VALUES (?, ?, ?)",
        (student.name, student.email, student.age)
    )

    conn.commit()
    student_id = cursor.lastrowid
    conn.close()

    return student_id


def get_all_students():

    conn = get_connection()

    students = conn.execute(
        "SELECT * FROM students"
    ).fetchall()

    conn.close()

    return [dict(student) for student in students]


def get_student_by_id(student_id):

    conn = get_connection()

    student = conn.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    ).fetchone()

    conn.close()

    return dict(student) if student else None


def update_student(student_id, name, email, age):

    conn = get_connection()

    cursor = conn.execute(
        """
        UPDATE students
        SET name = ?, email = ?, age = ?
        WHERE id = ?
        """,
        (name, email, age, student_id)
    )

    conn.commit()
    updated = cursor.rowcount > 0
    conn.close()

    return updated


def delete_student(student_id):

    conn = get_connection()

    cursor = conn.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    conn.commit()
    deleted = cursor.rowcount > 0
    conn.close()

    return deleted