'''Implement data type validation in your existing /users POST API.

Requirements:
1. name must be a string.
2. email must be a string.
3. age must be an integer.
4. If a field has an incorrect data type, return an appropriate error message with HTTP status code 400.
5. Insert the user into MongoDB only when all validations pass.
Example expected behaviour:
Input	Expected result
"""name"": ""Priya"""	Valid
"""name"": 123"	Invalid
"""email"": ""priya@gmail.com"""	Valid
"""email"": 123"	Invalid
"""age"": 25"	Valid
"""age"": ""25"""	Invalid'''

from flask import Flask, request, jsonify
from pymongo import MongoClient
from urllib.parse import quote_plus
from dotenv import load_dotenv
import certifi
import os

# Load environment variables
load_dotenv()

# Create Flask application
app = Flask(__name__)

# Get MongoDB credentials
username = os.getenv("MONGO_USERNAME")
password = os.getenv("MONGO_PASSWORD")

if not username or not password:
    raise RuntimeError("MongoDB credentials are missing!")

# Encode password
encoded_password = quote_plus(password)

# MongoDB connection URI
uri = f"mongodb+srv://{username}:{encoded_password}@pythonlearning.lou39rq.mongodb.net/"

# Connect to MongoDB
client = MongoClient(
    uri,
    tlsCAFile=certifi.where(),
    serverSelectionTimeoutMS=10000
)

# Select database and collection
db = client["office_db"]
users = db["users"]


# POST - Add Product with Required Field Validation
@app.route("/users", methods=["POST"])
def add_user():
    data = request.get_json()

    if not data:
        return jsonify({
            "message": "Users details required"
        }), 400

    if "name" not in data:
        return jsonify({
            "message": "UserName is required"
        }), 400

    if "email" not in data:
        return jsonify({
            "message": "email is required"
        }), 400

    if "age" not in data:
            return jsonify({
                "message": "age is required"
            }), 400

    if not isinstance(data["name"], str):
        return jsonify({
            "message": "Name must be a string"
        }), 400

    if not isinstance(data["email"], str):
            return jsonify({
                "message": "email must be a string"
            }), 400

    if not isinstance(data["age"], int):
            return jsonify({
                "message": "Age must be a Integer"
            }), 400
    

    result = users.insert_one(data)

    return jsonify({
        "message": "Users details added successfully",
        "Inserted ID": str(result.inserted_id)
    }), 201


if __name__ == "__main__":
    app.run(debug=True)
