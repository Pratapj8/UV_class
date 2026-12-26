from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "Congratulations! Your Flask server is running."

@app.route("/status")
def status():
    return {"server": "Running", "framework": "Flask"}

if __name__ == "__main__":
    app.run(debug=True, port=5108)
