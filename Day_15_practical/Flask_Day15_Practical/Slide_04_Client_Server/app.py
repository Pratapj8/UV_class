from flask import Flask, request
app = Flask(__name__)

@app.route("/")
def home():
    return {"client": request.remote_addr, "server": "Flask", "message": "Hello Client"}

if __name__ == "__main__":
    app.run(debug=True, port=5104)
