from flask import Flask, request, jsonify
from pymongo import MongoClient
from urllib.parse import quote_plus
from dotenv import load_dotenv
import certifi
import os
import re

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
@app.route("/users", methods=["GET"])
def get_city():
    city = request.args.get("city")

    if not city:
            return jsonify({
                "message": "City parameter is required"
            }), 400

    return jsonify({
            "message": "Query parameter received successfully",
            "city": city
        }), 200


if __name__ == "__main__":
    app.run(debug=True)
