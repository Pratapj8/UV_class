from flask import Flask

from database.db import create_table
from routes.student_routes import student_bp

app = Flask(__name__)

# Create database table
create_table()

# Register student routes
app.register_blueprint(student_bp)


@app.route("/")
def home():
    return "Welcome to Student Management System!"


if __name__ == "__main__":
    app.run(debug=True)