'''P3 – Find a student
Given:
students = [
    {"id": 1, "name": "Arun"},
    {"id": 2, "name": "Priya"},
    {"id": 3, "name": "Kavi"}
]


Find the student whose ID is 2.

Expected output:
Student found: Priya'''


from flask import Flask,jsonify
app = Flask(__name__)
students = [
    {"ID": 1, "Name": "Arun"},
    {"ID": 2, "Name": "Priya"},
    {"ID": 3, "Name": "Kavi"}
]
@app.route('/students',methods=['GET'])
def find_student():
    for st in students:
        if st["ID"] == 5:
            return jsonify({"Student Found" : st["Name"]})
    return jsonify({"message": "Student not found"}), 404
    


if __name__ == '__main__':
    app.run(debug=True)