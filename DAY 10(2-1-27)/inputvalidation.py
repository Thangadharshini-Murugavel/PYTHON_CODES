'''Office Database
YOUR TASK
Problem: Create a POST /users endpoint with required-field validation.

Database: office_db

Collection: users

Requirements:
1. Receive JSON data from Postman.
2. Check whether request data exists.
3. Check whether name exists.
4. Check whether email exists.
5. Return appropriate error messages with status code 400.
6. If all required fields exist, insert the user into MongoDB.
7. Return a success message with status code 201.
Postman test cases:
Request	Expected status
name + email	201
name only	400
email only	400
Empty request	400'''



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

    result = users.insert_one(data)

    return jsonify({
        "message": "Users details added successfully",
        "Inserted ID": str(result.inserted_id)
    }), 201


if __name__ == "__main__":
    app.run(debug=True)
