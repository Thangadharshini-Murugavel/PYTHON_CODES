'''P6 – Add Multiple Students (POST)

Given:
students = []

Task:
Create a Flask POST endpoint /students that:
1. Accepts student details using request.get_json().
2. Adds each received student to the students list.
3. Returns a success message and all added students.
4. Uses HTTP status code 201.

Input JSON:
[
    {"ID": 1, "Name": "Arun"},
    {"ID": 2, "Name": "Priya"}
]

Expected response:
{
    "message": "Students added successfully",
    "students": [
        {"ID": 1, "Name": "Arun"},
        {"ID": 2, "Name": "Priya"}
    ]
}'''


from flask import Flask,jsonify,request
app = Flask(__name__)
students = []

@app.route('/students',methods=['POST'])

def add_student():
            data = request.get_json()
            students.extend(data)
            return jsonify({"message":"Student added successfully",
                            "students": students}),201
    
    


if __name__ == '__main__':
    app.run(debug=True)