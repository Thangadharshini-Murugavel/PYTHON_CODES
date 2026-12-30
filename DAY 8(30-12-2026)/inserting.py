'''
Create a collection named products inside college_db.

Insert three product documents using insert_many().

Each product must contain:
1. ProductID
2. ProductName
3. Price
4. Category

Tasks:
1. Insert all three products.
2. Display all inserted IDs.
3. Display the total number of inserted documents.

Use MongoDB Atlas and PyMongo.
'''


from pymongo import MongoClient
from urllib.parse import quote_plus

username = "thangadharshinimurugavel_db_user"
password = "thangadharshini@123"

encoded_password = quote_plus(password)

uri = f"mongodb+srv://{username}:{encoded_password}@pythonlearning.lou39rq.mongodb.net/"

client = MongoClient(uri)

db = client["college_db"]
products = db["products"]

product_list= [
    {"ProductID": 101, "ProductName": "Apsara", "Price": 25, "Category":"pencil"},
    {"ProductID": 102, "ProductName": "Apsara", "Price": 5, "Category":"eraser"},
    {"ProductID": 103, "ProductName": "Natraj", "Price": 25, "Category":"pencil"},
    
]

result = products.insert_many(product_list)

print("Inserted IDs:", result.inserted_ids)
print("Total inserted:", len(result.inserted_ids))

client.close()