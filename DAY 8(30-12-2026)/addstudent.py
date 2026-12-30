'''P5 – Add a Student (POST)

Given:
students = [
    {"ID": 1, "Name": "Arun"},
    {"ID": 2, "Name": "Priya"},
    {"ID": 3, "Name": "Kavi"}
]

Task:
Create a Flask POST endpoint /students that:
1. Accepts student data using request.get_json().
2. Adds the new student to the students list.
3. Returns a success message and student details.
4. Uses HTTP status code 201.

Input JSON:
{
    "ID": 4,
    "Name": "Divya"
}

Expected response:
{
    "message": "Student added successfully",
    "student": {
        "ID": 4,
        "Name": "Divya"
    }
}'''


from flask import Flask,jsonify,request
app = Flask(__name__)
students = [
    {"ID": 1, "Name": "Arun"},
    {"ID": 2, "Name": "Priya"},
    {"ID": 3, "Name": "Kavi"}
]
@app.route('/students',methods=['POST'])

def add_student():
            data = request.get_json()
            students.append(data)
            return jsonify({"message":"Student added successfully",
                            "student": data}),201
    
    


if __name__ == '__main__':
    app.run(debug=True)