from flask import Flask, jsonify
app = Flask(__name__)

# Demonstration of separated application responsibilities

def student_service():
    return [{"id": 1, "name": "Ravi"},
            {"id": 2, "name": "Priya"}]

@app.route("/")
def home():
    return "Architecture Demo: Routes -> Services -> Data"

@app.route("/students")
def students():
    return jsonify(student_service())

if __name__ == "__main__":
    app.run(debug=True, port=5118)
