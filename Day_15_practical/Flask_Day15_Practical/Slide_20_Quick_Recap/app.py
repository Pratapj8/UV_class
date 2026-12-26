from flask import Flask, jsonify
app = Flask(__name__)

@app.route("/")
def home():
    return jsonify({
        "Flask": "Python web framework",
        "Client": "Sends requests",
        "Server": "Processes requests",
        "Routing": "Connects URLs to functions",
        "GET": "Reads information",
        "POST": "Creates information",
        "JSON": "Exchanges application data",
        "API": "Allows applications to communicate"
    })

if __name__ == "__main__":
    app.run(debug=True, port=5120)
