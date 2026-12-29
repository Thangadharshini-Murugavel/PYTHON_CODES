'''Student Details API
Create a Flask application with these requirements:
1. Create a route /student.
2. Allow only GET requests.
3. Create a function named student_details().
4. Return "Student Name: Priya | Department: B.Sc IT".
5. Run the Flask server.'''

from flask import Flask

app = Flask(__name__)

@app.route("/student", methods=["GET"])
def student_details():
    return "Student Name: Priya | Department: B.Sc IT"

if __name__ == "__main__":
    app.run(debug=True)