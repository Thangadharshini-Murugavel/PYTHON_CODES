'''Problem: Build a User Registration API using Flask and MongoDB

Create a Flask POST API that accepts user details and stores them in the MongoDB Atlas database.

Requirements:
1. Create an endpoint /users that accepts POST requests.
2. Receive user details using request.get_json().
3. Insert the received data into the users collection using insert_one().
4. Retrieve the inserted document ID using inserted_id.
5. Convert the MongoDB ObjectId into a string.
6. Return a JSON success message using jsonify().
7. Return HTTP status code 201.
Test input:
{
    "name": "Arun",
    "age": 23,
    "city": "Chennai"
}


Expected result:
- User successfully stored in MongoDB.
- API returns a success message.
- API returns the generated user ID.'''



from flask import Flask, jsonify, request
from pymongo import MongoClient
from urllib.parse import quote_plus
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Create Flask application
app = Flask(__name__)

# Get MongoDB credentials
username = os.getenv("MONGO_USERNAME")
password = os.getenv("MONGO_PASSWORD")

# Check credentials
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

# Verify MongoDB connection
try:
    client.admin.command("ping")
    print("MongoDB connected successfully!")
except Exception as e:
    print("MongoDB connection failed:", e)
    raise


# POST - Create a new user
@app.route("/users", methods=["POST"])
def add_user():

    # Receive JSON data
    user_data = request.get_json()

    # Insert user into MongoDB
    result = users.insert_one(user_data)

    # Get inserted user ID
    user_id = str(result.inserted_id)

    # Return JSON response
    return jsonify({
        "message": "User successfully stored in MongoDB",
        "user_id": user_id
    }), 201


# Run Flask application
if __name__ == "__main__":
    app.run(debug=True)
