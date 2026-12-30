'''P1. Create a student list

Create a list named students containing these dictionaries:
- ID: 1, Name: Arun
- ID: 2, Name: Priya
- ID: 3, Name: Kavi
Print the complete list.

P2. Access student details

Using the same list:
1. Print the first student's name.
2. Print the second student's ID.
3. Print the third student's name.'''


from flask import Flask,jsonify
app = Flask(__name__)
students = [
    {"ID": 1, "Name": "Arun"},
    {"ID": 2, "Name": "Priya"},
    {"ID": 3, "Name": "Kavi"}
]
@app.route('/students',methods=['GET'])
def get_students():
    first_stud_name = students[0]["Name"]
    second_stud_id = students[1]["ID"]
    third_stud_name = students[2]["Name"]
    return jsonify({
        "First Student Name: ":first_stud_name,
        "Second Student ID : ":second_stud_id,
        "Third Student Name: ":third_stud_name,
    })
    


if __name__ == '__main__':
    app.run(debug=True)