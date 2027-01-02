'''Problem statement:

Create a Flask GET endpoint to retrieve one product by its MongoDB _id.

Requirements:
1. Create the route /products/<id>.
2. Receive the product ID through the URL.
3. Convert the ID string into an ObjectId.
4. Use find_one() to retrieve the product.
5. If found, convert _id into a string and return the product as JSON with status 200.
6. If not found, return {"message": "Product not found"} with status 404.'''

from flask import Flask, jsonify, request
from pymongo import MongoClient
from urllib.parse import quote_plus
from dotenv import load_dotenv
from bson import ObjectId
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


@app.route("/products/<id>", methods=["GET"])
def get_product(id):

    Product_id = ObjectId(id)

    product = products.find_one({"_id": Product_id})

    if product:
        product["_id"] = str(product["_id"])

        return jsonify({
            "message": "Product found",
            "product": product
        }), 200

    else:
        return jsonify({
            "message": "Product not found"
        }), 404

if __name__ == "__main__":
    app.run(debug=True)