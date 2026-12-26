from flask import Flask
app = Flask(__name__)

@app.route("/students/<name>")
def student(name):
    return f"Welcome, {name}!"

@app.route("/marks/<int:marks>")
def marks(marks):
    return {"marks": marks, "result": "Pass" if marks >= 35 else "Fail"}

if __name__ == "__main__":
    app.run(debug=True, port=5110)
