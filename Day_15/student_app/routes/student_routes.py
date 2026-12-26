# receives the request

from flask import Blueprint, request, jsonify

from services import student_service

student_bp = Blueprint("students", __name__)


@student_bp.route("/students", methods=["POST"])
def add_student():

    data = request.get_json(silent=True) or {}

    if not all(key in data for key in ("name", "email", "age")):
        return jsonify({"error": "Missing student details"}), 400

    try:
        age = int(data["age"])
    except (ValueError, TypeError):
        return jsonify({"error": "Age must be a number"}), 400

    if not isinstance(data["name"], str) or not data["name"].strip():
        return jsonify({"error": "Name is required"}), 400

    if not isinstance(data["email"], str) or not data["email"].strip():
        return jsonify({"error": "Email is required"}), 400

    if age <= 0:
        return jsonify({"error": "Age must be positive"}), 400

    student_id = student_service.add_student(
        data["name"].strip(),
        data["email"].strip(),
        age
    )

    return jsonify({
        "message": "Student added successfully",
        "student_id": student_id
    }), 201


@student_bp.route("/students", methods=["GET"])
def get_students():

    students = student_service.get_all_students()

    return jsonify(students)


@student_bp.route("/students/<int:student_id>", methods=["GET"])
def get_student(student_id):

    student = student_service.get_student_by_id(student_id)

    if student is None:
        return jsonify({"error": "Student not found"}), 404

    return jsonify(student)


@student_bp.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):

    data = request.get_json(silent=True) or {}

    if not all(key in data for key in ("name", "email", "age")):
        return jsonify({"error": "Missing student details"}), 400

    try:
        age = int(data["age"])
    except (ValueError, TypeError):
        return jsonify({"error": "Age must be a number"}), 400

    if (not isinstance(data["name"], str)
            or not data["name"].strip()
            or not isinstance(data["email"], str)
            or not data["email"].strip()
            or age <= 0):
        return jsonify({"error": "Invalid student details"}), 400

    updated = student_service.update_student(
        student_id,
        data["name"].strip(),
        data["email"].strip(),
        age
    )

    if not updated:
        return jsonify({"error": "Student not found"}), 404

    return jsonify({"message": "Student updated successfully"})


@student_bp.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):

    deleted = student_service.delete_student(student_id)

    if not deleted:
        return jsonify({"error": "Student not found"}), 404

    return jsonify({"message": "Student deleted successfully"})