'''P4 – Count Students
Given:
students = [
    {"ID": 1, "Name": "Arun"},
    {"ID": 2, "Name": "Priya"},
    {"ID": 3, "Name": "Kavi"}
]


Task: Print the total number of students.

Expected output:
Total students: 3'''


from flask import Flask,jsonify
app = Flask(__name__)
students = [
    {"ID": 1, "Name": "Arun"},
    {"ID": 2, "Name": "Priya"},
    {"ID": 3, "Name": "Kaviya"},
    {"ID": 4, "Name": "Harini"}
]
@app.route('/students',methods=['GET'])
def count_student():
            count = len(students)
            return jsonify({"Total Students" : count})
    
    


if __name__ == '__main__':
    app.run(debug=True)