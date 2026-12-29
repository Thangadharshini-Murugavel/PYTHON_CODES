'''College Management API
Create one Flask application with these three GET endpoints:
1. /students → "Students: Arun, Priya, Kavya"
2. /courses → "Courses: B.Sc IT, BCA, B.Com"
3. /placements → "Placement Status: Registration Open"
Requirements:
- Use three separate functions.
- Use methods=["GET"].
- Return the specified messages.
- Run the server and test all three endpoints in your browser.'''

from flask import Flask

app = Flask(__name__)

@app.route("/students", methods=["GET"])
def student_details():
    return "Students: Arun, Priya, Kavya"

@app.route("/courses", methods=["GET"])
def course_details():
    return "Courses: B.Sc IT, BCA, B.Com"

@app.route("/placements", methods=["GET"])
def placement_details():
    return "Placement Status: Registration Open"

if __name__ == "__main__":
    app.run(debug=True)