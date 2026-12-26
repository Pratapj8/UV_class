from flask import Flask, request, jsonify
app = Flask(__name__)

employees = [
    {"id": 1, "name": "Ravi", "department": "IT"},
    {"id": 2, "name": "Priya", "department": "HR"}
]

@app.route("/")
def home():
    return "Employee Management API"

@app.route("/employees", methods=["GET"])
def get_employees():
    return jsonify(employees)

@app.route("/employees", methods=["POST"])
def add_employee():
    data = request.get_json(silent=True) or {}
    if not data.get("name") or not data.get("department"):
        return jsonify({"error": "Name and department required"}), 400

    employee = {
        "id": max([e["id"] for e in employees], default=0) + 1,
        "name": data["name"],
        "department": data["department"]
    }
    employees.append(employee)
    return jsonify(employee), 201

@app.route("/employees/<int:employee_id>")
def get_employee(employee_id):
    for employee in employees:
        if employee["id"] == employee_id:
            return jsonify(employee)
    return jsonify({"error": "Employee not found"}), 404

if __name__ == "__main__":
    app.run(debug=True, port=5119)
