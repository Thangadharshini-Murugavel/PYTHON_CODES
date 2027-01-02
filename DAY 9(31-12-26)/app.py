'''Task 1: Run and Verify MongoDB Connection 💻
Problem Statement

Create a Flask application and connect it to the existing MongoDB Atlas database using PyMongo.

Your application must:
1. Initialize a Flask application.
2. Read the MongoDB username and password from environment variables.
3. Encode the password using quote_plus().
4. Create a MongoDB connection using MongoClient.
5. Select the college_db database.
6. Select the users collection.
7. Verify the MongoDB connection using the ping command.
8. Display a success message if the connection works; otherwise, display the error.'''



from flask import Flask, jsonify, request
from pymongo import MongoClient
from urllib.parse import quote_plus
from dotenv import load_dotenv
import os

# Create Flask application
app = Flask(__name__)

# Get MongoDB credentials
load_dotenv()
username = os.getenv("MONGO_USERNAME")
password = os.getenv("MONGO_PASSWORD")


if not username or not password:
    raise RuntimeError("MongoDB credentials are missing!")

# Encode password
encoded_password = quote_plus(password)

# MongoDB connection URI
uri = f"mongodb+srv://{username}:{encoded_password}@pythonlearning.lou39rq.mongodb.net/"

# Create MongoDB client
client = MongoClient(uri)

# Select database
db = client["college_db"]

# Select collection
users = db["users"]

try:
    client.admin.command("ping")
    print("MongoDB connected successfully!")

except Exception as e:
    print("MongoDB connection failed:", e)