from flask import Flask, jsonify
app = Flask(__name__)

@app.route("/")
def home():
    return "Flask provides ready-made tools to build web applications."

@app.route("/tools")
def tools():
    return jsonify(["Routing", "Request handling", "Response handling"])

if __name__ == "__main__":
    app.run(debug=True, port=5102)
