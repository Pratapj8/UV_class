from flask import Flask
app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to Flask! Python is processing your request."

@app.route("/menu")
def menu():
    return {"items": ["Pizza", "Burger", "Pasta"]}

if __name__ == "__main__":
    app.run(debug=True, port=5101)
