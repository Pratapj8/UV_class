from flask import Flask, request
app = Flask(__name__)

@app.route("/student")
def student():
    name = request.args.get("name", "User")
    age = request.args.get("age", "23")
    return {"student_name": name, "age": age}

if __name__ == "__main__":
    app.run(debug=True, port=5112)
