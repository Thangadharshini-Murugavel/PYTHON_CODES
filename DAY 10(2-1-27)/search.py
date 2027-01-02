
'''
Task 2.2 – Filter MongoDB Results

Database: office_db
Collection: users

Problem Statement:

Create a Flask GET API to filter users based on their city using query parameters.

Requirements:

1. Create a GET endpoint: /users.
2. Receive the city parameter using request.args.get().
3. If the city parameter is missing, return an appropriate error message with HTTP status code 400.
4. Use MongoDB find() to retrieve users matching the given city.
5. Convert each user's MongoDB _id into a string.
6. Return only the matching users as JSON with HTTP status code 200.

Expected URLs:

GET /users?city=Delhi
GET /users?city=Chennai
GET /users?city=Salem

Expected Result:
Only users belonging to the requested city should be returned.

If no users match the city, return an empty users list with HTTP status code 200.
'''

from flask import Flask, request, jsonify
from pymongo import MongoClient
from urllib.parse import quote_plus
from dotenv import load_dotenv
import certifi
import os

load_dotenv()

app = Flask(__name__)

username = os.getenv("MONGO_USERNAME")
password = os.getenv("MONGO_PASSWORD")

if not username or not password:
    raise RuntimeError("MongoDB credentials are missing!")

encoded_password = quote_plus(password)

uri = f"mongodb+srv://{username}:{encoded_password}@pythonlearning.lou39rq.mongodb.net/"

client = MongoClient(
    uri,
    tlsCAFile=certifi.where(),
    serverSelectionTimeoutMS=10000
)

# Select database and collection
db = client["office_db"]
users = db["users"]


# GET - Filter Products by Category

# GET - Filter Users by City
@app.route("/users", methods=["GET"])
def get_users():

    city = request.args.get("city")

    if not city:
        return jsonify({
            "message": "City is required"
        }), 400

    # Filter users from MongoDB
    result = users.find({
        "city": city
    })

    user_list = []

    for user in result:
        user["_id"] = str(user["_id"])
        user_list.append(user)

    return jsonify({
        "message": "Users retrieved successfully",
        "users": user_list
    }), 200


if __name__ == "__main__":
    app.run(debug=True)
