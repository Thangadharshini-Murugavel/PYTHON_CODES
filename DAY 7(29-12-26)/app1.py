
from flask import Flask, jsonify, request

app = Flask(__name__)

# Temporary employee data
employees = [
    {"id": 1, "name": "Arun", "salary": 30000},
    {"id": 2, "name": "Priya", "salary": 35000}
]


# 1. GET - Display all employees
@app.route("/employees", methods=["GET"])
def get_employees():
    return jsonify(employees)


# 2. POST - Add a new employee
@app.route("/employees", methods=["POST"])
def add_employee():
    data = request.get_json()

    employees.append(data)

    return jsonify({
        "message": "Employee added successfully",
        "employee": data
    }), 201


# 3. PUT - Update employee details
@app.route("/employees/<int:emp_id>", methods=["PUT"])
def update_employee(emp_id):
    data = request.get_json()

    for employee in employees:
        if employee["id"] == emp_id:
            employee["name"] = data["name"]
            employee["salary"] = data["salary"]

            return jsonify({"message": "Employee updated"})

    return jsonify({"message": "Employee not found"}), 404


# 4. DELETE - Delete an employee
@app.route("/employees/<int:emp_id>", methods=["DELETE"])
def delete_employee(emp_id):
    for employee in employees:
        if employee["id"] == emp_id:
            employees.remove(employee)
            return jsonify({"message": "Employee deleted"})

    return jsonify({"message": "Employee not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)
