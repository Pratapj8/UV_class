from flask import Flask, request, jsonify
app = Flask(__name__)

@app.route("/register", methods=["POST"])
def register():
    data = request.get_json(silent=True) or {}
    if not data.get("name") or not data.get("course"):
        return jsonify({"error": "Name and course required"}), 400

    return jsonify({
        "message": "Registration successful",
        "student_name": data["name"],
        "course": data["course"]
    }), 201

if __name__ == "__main__":
    app.run(debug=True, port=5113)
