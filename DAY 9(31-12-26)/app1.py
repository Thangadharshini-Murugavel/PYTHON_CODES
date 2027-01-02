'''Task 3: GET All Products
1. Problem statement
Build a Flask GET API that retrieves all product records from MongoDB and returns them as JSON.

Your MongoDB data:
ProductID	ProductName	Price	Category
101	Apsara	25	pencil
102	Apsara	5	eraser
103	Natraj	25	pencil
2. Requirements
1. Create a GET endpoint /products.
2. Retrieve all documents using find().
3. Iterate through documents using a for loop.
4. Convert MongoDB _id ObjectId into a string.
5. Store all products in a Python list.
6. Return the list using jsonify().
7. Return HTTP status code 200.'''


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
products = db["products"]

# Verify MongoDB connection
try:
    client.admin.command("ping")
    print("MongoDB connected successfully!")
except Exception as e:
    print("MongoDB connection failed:", e)
    raise



# GET - Retrieve all products
@app.route("/products", methods=["GET"])
def get_products():

    # Create an empty list
    product_list = []

    # Retrieve all products
    for product in products.find():

        # Convert ObjectId into string
        product["_id"] = str(product["_id"])

        # Add product to list
        product_list.append(product)

    # Return products as JSON
    return jsonify(product_list), 200



# Run Flask application
if __name__ == "__main__":
    app.run(debug=True)
