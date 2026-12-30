'''P8 – Search Students by Name (GET)

Given:
students = [
    {"ID": 1, "Name": "Arun"},
    {"ID": 2, "Name": "Priya"},
    {"ID": 3, "Name": "Kavi"},
    {"ID": 4, "Name": "Priya"}
]

Task:
Create a Flask GET endpoint /students/search that:
1. Receives a student name using request.args.get("name").
2. Searches the students list for matching names.
3. Returns all students matching that name.
4. Returns a 404 response if no student matches.

Postman URL:
http://127.0.0.1:5000/students/search?name=Priya

Expected response:
{
    "students": [
        {"ID": 2, "Name": "Priya"},
        {"ID": 4, "Name": "Priya"}
    ]
}

If no student matches:
{
    "message": "Student not found"
}'''

from flask import Flask, jsonify, request

app = Flask(__name__)

students = [
    {"ID": 1, "Name": "Arun"},
    {"ID": 2, "Name": "Priya"},
    {"ID": 3, "Name": "Kavi"},
    {"ID": 4, "Name": "Priya"}
]

@app.route('/students/search', methods=['GET'])
def find_student():
    student_name = request.args.get("name")
    matched_students = []  

    for st in students:
        if st["Name"] == student_name:
            matched_students.append(st)

    if matched_students:
        return jsonify({"students": matched_students}), 200

    return jsonify({"message": "Student not found"}), 404

if __name__ == '__main__':
    app.run(debug=True)