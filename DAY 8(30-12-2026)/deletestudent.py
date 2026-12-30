'''P9 – Delete an Employee (DELETE)

Given:
employees = [
    {"ID": 101, "Name": "Rahul"},
    {"ID": 102, "Name": "Priya"},
    {"ID": 103, "Name": "Karthik"},
    {"ID": 104, "Name": "Divya"}
]

Task:
Create a Flask DELETE endpoint /employees/<int:employee_id> that:
1. Accepts the employee ID through the URL.
2. Searches for the matching employee using a loop.
3. Deletes the matching employee from the employees list.
4. Returns a success message and deleted employee details.
5. Returns a 404 response if the employee is not found.

Postman Method:
DELETE

Postman URL:
http://127.0.0.1:5000/employees/102

Expected response:
{
    "message": "Employee deleted successfully",
    "employee": {
        "ID": 102,
        "Name": "Priya"
    }
}

If employee is not found:
{
    "message": "Employee not found"
}'''

from flask import Flask, jsonify, request

app = Flask(__name__)

employees = [
    {"ID": 101, "Name": "Rahul"},
    {"ID": 102, "Name": "Priya"},
    {"ID": 103, "Name": "Karthik"},
    {"ID": 104, "Name": "Divya"}
]



@app.route('/employees/<int:employee_id>', methods=['DELETE'])
def delete_employee(employee_id):

    for em in employees:
        if em["ID"] == employee_id:
            employees.remove(em)

            return jsonify({
                "message": "Employee deleted successfully",
                "employee": em
            }), 200

    return jsonify({
        "message": "Employee not found"
    }), 404


if __name__ == '__main__':
    app.run(debug=True)