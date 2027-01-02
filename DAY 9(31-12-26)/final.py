'''
Problem Statement:

Build a complete Flask + MongoDB Products API with error handling and final testing.

Use your existing college_db database and products collection.

Requirements:

1. POST /products
   - Accept product details using request.get_json().
   - Insert the product using insert_one().
   - Return a success message with status 201.

2. GET /products
   - Retrieve all products using find().
   - Convert MongoDB _id into a string.
   - Return all products as JSON with status 200.

3. GET /products/<id>
   - Receive MongoDB _id through the URL.
   - Convert the ID into ObjectId.
   - Retrieve the product using find_one().
   - If found, return the product with status 200.
   - If not found, return Product not found with status 404.

4. PUT /products/<int:product_id>
   - Receive ProductID through the URL.
   - Accept updated product details using request.get_json().
   - Update the product using update_one() and $set.
   - If found, return Product updated successfully with status 200.
   - If not found, return Product not found with status 404.

5. DELETE /products/<int:product_id>
   - Receive ProductID through the URL.
   - Delete the product using delete_one().
   - If deleted, return Product deleted successfully with status 200.
   - If not found, return Product not found with status 404.

6. Final Testing:
   - Test POST, GET all, GET by ID, PUT and DELETE using Postman.
   - Test GET by ID with a valid-format but nonexistent ObjectId.
   - Test PUT with a nonexistent ProductID.
   - Test DELETE with a nonexistent ProductID.
   - Verify created, updated and deleted documents in MongoDB Atlas.

Expected outcome:

A complete Flask + MongoDB Products API supporting all CRUD operations with appropriate success and not-found responses.
'''



from flask import Flask, request, jsonify
from pymongo import MongoClient
from bson import ObjectId
from bson.errors import InvalidId
import os

app = Flask(__name__)

# MongoDB Connection
client = MongoClient(os.environ["MONGO_URI"])

db = client["college_db"]
products = db["products"]


# 1. POST - Add Product
@app.route("/products", methods=["POST"])
def add_product():

    data = request.get_json()

    if not data:
        return jsonify({"message": "Product details required"}), 400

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


# 3. GET - Retrieve Product by MongoDB ID
@app.route("/products/<id>", methods=["GET"])
def get_product(id):

    try:
        product = products.find_one({"_id": ObjectId(id)})

    except InvalidId:
        return jsonify({"message": "Invalid Product ID"}), 400

    if product:
        product["_id"] = str(product["_id"])
        return jsonify(product), 200

    return jsonify({"message": "Product not found"}), 404


# 4. PUT - Update Product by ProductID
@app.route("/products/<int:product_id>", methods=["PUT"])
def update_product(product_id):

    data = request.get_json()

    if not data:
        return jsonify({"message": "Updated details required"}), 400

    result = products.update_one(
        {"ProductID": product_id},
        {"$set": data}
    )

    if result.matched_count > 0:
        return jsonify({
            "message": "Product updated successfully"
        }), 200

    return jsonify({"message": "Product not found"}), 404


# 5. DELETE - Delete Product by ProductID
@app.route("/products/<int:product_id>", methods=["DELETE"])
def delete_product(product_id):

    result = products.delete_one({"ProductID": product_id})

    if result.deleted_count > 0:
        return jsonify({
            "message": "Product deleted successfully"
        }), 200

    return jsonify({"message": "Product not found"}), 404


if __name__ == "__main__":
    app.run(debug=True)
