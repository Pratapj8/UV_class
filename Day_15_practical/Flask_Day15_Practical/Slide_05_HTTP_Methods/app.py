from flask import Flask, request
app = Flask(__name__)

@app.route("/students", methods=["GET", "POST", "PUT", "PATCH", "DELETE"])
def students():
    return {
        "http_method": request.method,
        "message": f"You sent a {request.method} request"
    }

if __name__ == "__main__":
    app.run(debug=True, port=5105)
