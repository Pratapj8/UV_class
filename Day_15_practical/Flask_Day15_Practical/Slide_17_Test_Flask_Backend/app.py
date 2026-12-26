from flask import Flask, request, jsonify
app = Flask(__name__)

students = [{"id": 1, "name": "Ravi"}]

@app.route("/")
def home():
    return "You can test this API using Postman"

@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students)

@app.route("/students", methods=["POST"])
def add_student():
    data = request.get_json(silent=True) or {}
    if not data.get("name"):
        return jsonify({"error": "Name required"}), 400
    student = {"id": len(students) + 1, "name": data["name"]}
    students.append(student)
    return jsonify(student), 201

@app.route("/students/<int:student_id>")
def get_student(student_id):
    for student in students:
        if student["id"] == student_id:
            return jsonify(student)
    return jsonify({"error": "Not found"}), 404

if __name__ == "__main__":
    app.run(debug=True, port=5117)
