'''
Problem Statement:

Create a Flask PUT endpoint to update an existing product using its ProductID in MongoDB.

Requirements:

1. Create the route /products/<int:product_id>.
2. Receive the ProductID through the URL.
3. Accept the updated product name using request.get_json().
4. Use update_one() to find the product by ProductID.
5. Use $set to update only the ProductName field.
6. If the product exists, return:
   {"message": "Product name updated successfully"}
   with status code 200.
7. If the product does not exist, return:
   {"message": "Product not found"}
   with status code 404.

Postman Testing:

Method: PUT

URL: http://127.0.0.1:5000/products/101

Body → raw → JSON:

{
    "ProductName": "Apsara Premium"
}

Expected Result:

The product with ProductID 101 should have its ProductName updated to "Apsara Premium".

The ProductID, Price, and Category must remain unchanged.
'''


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


# PUT - Update product name
@app.route("/products/<int:product_id>", methods=["PUT"])
def update_product(product_id):

    update_data = request.get_json()

    result = products.update_one(
        {"ProductID": product_id},
        {"$set": {"ProductName": update_data["ProductName"]}}
    )

    if result.matched_count > 0:
        return jsonify({
            "message": "Product name updated successfully"
        }), 200

    else:
        return jsonify({
            "message": "Product not found"
        }), 404


if __name__ == "__main__":
    app.run(debug=True)
