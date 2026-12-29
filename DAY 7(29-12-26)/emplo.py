from flask import Flask, jsonify, request

app = Flask(__name__)

employees = [
    {"id": 1, "name": "Arun", "salary": 30000},
    {"id": 2, "name": "Priya", "salary": 35000}
]

# GET - View all employees
@app.route("/employees", methods=["GET"])
def get_employees():
    return jsonify(employees)


# POST - Add a new employee
@app.route("/employees", methods=["POST"])
def add_employee():
    new_employee = request.get_json()
    employees.append(new_employee)

    return jsonify({
        "message": "Employee added successfully",
        "employee": new_employee
    }), 201


# PUT - Update an employee
@app.route("/employees/<int:emp_id>", methods=["PUT"])
def update_employee(emp_id):
    updated_data = request.get_json()

    for employee in employees:
        if employee["id"] == emp_id:
            employee["name"] = updated_data["name"]
            employee["salary"] = updated_data["salary"]

            return jsonify({"message": "Employee updated"})

    return jsonify({"message": "Employee not found"}), 404


# DELETE - Remove an employee
@app.route("/employees/<int:emp_id>", methods=["DELETE"])
def delete_employee(emp_id):
    for employee in employees:
        if employee["id"] == emp_id:
            employees.remove(employee)
            return jsonify({"message": "Employee deleted"})

    return jsonify({"message": "Employee not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)