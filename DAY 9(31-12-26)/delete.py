'''
Problem Statement:

Create a Flask DELETE endpoint to delete an existing product using its ProductID in MongoDB.

Requirements:

1. Create the route /products/<int:product_id>.
2. Receive the ProductID through the URL.
3. Use delete_one() to find and delete the product by ProductID.
4. Check deleted_count to verify whether the product was deleted.
5. If the product exists and is deleted, return:
   {"message": "Product deleted successfully"}
   with status code 200.
6. If the product does not exist, return:
   {"message": "Product not found"}
   with status code 404.

Postman Testing:

Method: DELETE

URL: http://127.0.0.1:5000/products/103

Expected Result:

The product with ProductID 103 should be deleted from MongoDB.

Verify that the product no longer exists in the products collection.
'''



from flask import Flask, jsonify, request
from pymongo import MongoClient
from bson import ObjectId
from bson.errors import InvalidId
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

# Check credentials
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
db = client["college_db"]
products = db["products"]


# 1. POST - Add Product
@app.route("/products", methods=["POST"])
def add_product():

    data = request.get_json()

    if not data:
        return jsonify({
            "message": "Product details required"
        }), 400

    result = products.insert_one(data)

    return jsonify({
        "message": "Product added successfully",
        "Inserted ID": str(result.inserted_id)
    }), 201


# 2. GET - Retrieve All Products
@app.route("/products", methods=["GET"])
def get_products():

    product_list = []

    for product in products.find():
        product["_id"] = str(product["_id"])
        product_list.append(product)

    return jsonify(product_list), 200


# 3. GET - Retrieve Product by MongoDB ObjectId
@app.route("/products/<id>", methods=["GET"])
def get_product(id):

    try:
        product = products.find_one({
            "_id": ObjectId(id)
        })

    except InvalidId:
        return jsonify({
            "message": "Invalid Product ID"
        }), 400

    if product:
        product["_id"] = str(product["_id"])
        return jsonify(product), 200

    return jsonify({
        "message": "Product not found"
    }), 404


# 4. PUT - Update Product by ProductID
@app.route("/products/<int:product_id>", methods=["PUT"])
def update_product(product_id):

    data = request.get_json()

    if not data:
        return jsonify({
            "message": "Updated details required"
        }), 400

    result = products.update_one(
        {"ProductID": product_id},
        {"$set": data}
    )

    if result.matched_count > 0:
        return jsonify({
            "message": "Product updated successfully"
        }), 200

    return jsonify({
        "message": "Product not found"
    }), 404


# 5. DELETE - Delete Product by ProductID
@app.route("/products/<int:product_id>", methods=["DELETE"])
def delete_product(product_id):

    result = products.delete_one({
        "ProductID": product_id
    })

    if result.deleted_count > 0:
        return jsonify({
            "message": "Product deleted successfully"
        }), 200

    return jsonify({
        "message": "Product not found"
    }), 404


if __name__ == "__main__":
    app.run(debug=True)
