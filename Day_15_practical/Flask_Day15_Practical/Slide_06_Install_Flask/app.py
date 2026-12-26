from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "Flask is installed and working successfully!"

@app.route("/check")
def check():
    import flask
    return {"flask_version": flask.__version__}

if __name__ == "__main__":
    app.run(debug=True, port=5106)
