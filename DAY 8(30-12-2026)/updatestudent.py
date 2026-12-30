'''P7 – Update Student Name (PUT)

Given:
students = [
    {"ID": 1, "Name": "Arun"},
    {"ID": 2, "Name": "Priya"},
    {"ID": 3, "Name": "Kavi"}
]

Task:
Create a PUT endpoint /students/<int:student_id> that:
1. Accepts the student ID through the URL.
2. Receives the new name using request.get_json().
3. Updates the matching student's name.
4. Returns a success message and updated student.
5. Returns 404 if the student is not found.

Postman URL:
http://127.0.0.1:5000/students/2

Input JSON:
{
    "Name": "Priyanka"
}

Expected response:
{
    "message": "Student updated successfully",
    "student": {
        "ID": 2,
        "Name": "Priyanka"
    }
}'''

from flask import Flask,jsonify,request
app = Flask(__name__)
students = [
    {"ID": 1, "Name": "Arun"},
    {"ID": 2, "Name": "Priya"},
    {"ID": 3, "Name": "Kavi"}
]
@app.route('/students/<int:student_id>', methods=['PUT'])

def update_student(student_id):
            data = request.get_json()
            for st in students:
                    if st["ID"] == student_id:
                            st["Name"] = data["Name"]
                            return jsonify({
                                "message": "Student updated successfully",
                                "student": st
                            }), 200
            return jsonify({"message": "Student not found"}), 404
    


if __name__ == '__main__':
    app.run(debug=True)