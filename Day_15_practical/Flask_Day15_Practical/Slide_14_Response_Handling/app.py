from flask import Flask, jsonify
app = Flask(__name__)

@app.route("/api/student")
def student():
    data = {
        "name": "Parth",
        "course": "Python",
        "fees": 45000
    }
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True, port=5114)
