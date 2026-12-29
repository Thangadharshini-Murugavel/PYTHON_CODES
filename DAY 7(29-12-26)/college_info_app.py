'''Problem: College Information System

Create three routes in your Flask application:
1. / → Return "Welcome to College Portal!"
2. /courses → Return "Available Courses: B.Sc IT, BCA, B.Com"
3. /placements → Return "Placement Information"'''


from flask import Flask
app = Flask(__name__)

@app.route("/")
def welcome():
    return "Welcome to College Portal!"

@app.route("/courses")
def courses():
    return "Available Courses: B.Sc IT, BCA, B.Com"

@app.route("/placements")
def placements():
    return "Placement Information"




if __name__ == "__main__":
    app.run(debug=True)