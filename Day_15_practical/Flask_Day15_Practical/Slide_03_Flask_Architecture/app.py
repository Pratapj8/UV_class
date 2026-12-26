from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "1. Request received -> 2. Route matched -> 3. Python executed -> 4. Response sent"

@app.route("/process")
def process():
    result = 10 + 20
    return {"request": "Calculate 10 + 20", "result": result}

if __name__ == "__main__":
    app.run(debug=True, port=5103)
