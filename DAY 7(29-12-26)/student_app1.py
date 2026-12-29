
from flask import Flask, jsonify, request

app = Flask(__name__)

students = [
    {"id": 1, "name": "Arun", "course": "B.Sc IT"},
    {"id": 2, "name": "Priya", "course": "BCA"}
]

@app.route("/students", methods=["GET"])
def get_students():
    return jsonify(students)


@app.route("/students", methods=["POST"])
def add_student():

    data = request.get_json()

    if isinstance(data, dict):
        students.append(data)

    elif isinstance(data, list):
        students.extend(data)

    else:
        return jsonify({
            "message": "Invalid student data"
        }), 400

    return jsonify({
        "message": "Student(s) added successfully",
        "students": data
    }), 201



@app.route("/students/<int:student_id>", methods=["PUT"])
def update_student(student_id):

    data = request.get_json()

    for student in students:
        if student["id"] == student_id:

            student["name"] = data["name"]
            student["course"] = data["course"]

            return jsonify({
                "message": "Student updated successfully",
                "student": student
            }), 200

    return jsonify({
        "message": "Student not found"
    }), 404

@app.route("/students/<int:student_id>", methods=["DELETE"])
def delete_student(student_id):

    for student in students:
        if student["id"] == student_id:
            students.remove(student)

            return jsonify({
                "message": "Student deleted successfully"
            })

    return jsonify({
        "message": "Student not found"
    }), 404


if __name__ == "__main__":
    app.run(debug=True)


