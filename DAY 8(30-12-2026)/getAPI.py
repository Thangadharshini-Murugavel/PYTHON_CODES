'''Build a GET API
Task: Create a Flask GET endpoint /students that returns all three students as JSON.

Expected output:
[
    {"ID": 1, "Name": "Arun"},
    {"ID": 2, "Name": "Priya"},
    {"ID": 3, "Name": "Kavi"}
]'''

from flask import Flask,jsonify
app = Flask(__name__)
students = [
    {"ID": 1, "Name": "Arun"},
    {"ID": 2, "Name": "Priya"},
    {"ID": 3, "Name": "Kavi"}
]
@app.route('/students',methods=['GET'])
def all_students():
            return jsonify(students)
    
    


if __name__ == '__main__':
    app.run(debug=True)