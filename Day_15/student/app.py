from flask import Flask, request, jsonify

app = Flask(__name__)

# Temporary student data
students = [
    {"id": 1, "name": "Rohit", "course": "Python"},
    {"id": 2, "name": "David", "course": "Java"}
]

# Home route
@app.route("/")
def home():
    return "Welcome to Student Management API"

# Get all students
@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students)

# Add a student
@app.route("/students", methods=["POST"])
def add_student():

    data = request.get_json()

    if not data or not data.get("name") or not data.get("course"):
        return jsonify({"error": "Name and course are required"}), 400

    new_student = {
        "id": max([s["id"] for s in students], default=0) + 1,
        "name": data["name"],
        "course": data["course"]
    }

    students.append(new_student)

    return jsonify(new_student), 201

# Get student by ID
@app.route("/students/<int:student_id>", methods=["GET"])
def get_student(student_id):

    for student in students:
        if student["id"] == student_id:
            return jsonify(student)

    return jsonify({"error": "Student not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)