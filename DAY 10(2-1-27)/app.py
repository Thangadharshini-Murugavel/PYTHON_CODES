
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


# POST - Insert Multiple Users
@app.route("/users/bulk", methods=["POST"])
def add_multiple_users():

    data = request.get_json()

    if not data:
        return jsonify({
            "message": "User details required"
        }), 400

    if not isinstance(data, list):
        return jsonify({
            "message": "Input must be a list of users"
        }), 400

    result = users.insert_many(data)

    return jsonify({
        "message": "Users added successfully",
        "inserted_count": len(result.inserted_ids)
    }), 201


if __name__ == "__main__":
    app.run(debug=True)
