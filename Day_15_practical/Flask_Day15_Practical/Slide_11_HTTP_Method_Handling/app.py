from flask import Flask, request
app = Flask(__name__)

@app.route("/welcome", methods=["GET", "POST"])
def welcome():
    return {"method_received": request.method,
            "message": "Welcome to Flask!"}

if __name__ == "__main__":
    app.run(debug=True, port=5111)
