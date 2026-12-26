from flask import Flask, jsonify
app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({"message": "Success"}), 200

@app.route("/create")
def create():
    return jsonify({"message": "Student created"}), 201

@app.route("/error")
def error():
    return jsonify({"error": "Bad request"}), 400

@app.route("/missing")
def missing():
    return jsonify({"error": "Student not found"}), 404

if __name__ == "__main__":
    app.run(debug=True, port=5115)
