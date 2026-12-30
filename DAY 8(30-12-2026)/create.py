from pymongo import MongoClient
from urllib.parse import quote_plus

username = "thangadharshinimurugavel_db_user"
password = "thangadharshini@123"

encoded_password = quote_plus(password)

uri = f"mongodb+srv://{username}:{encoded_password}@pythonlearning.lou39rq.mongodb.net/"

client = MongoClient(uri)

db = client["college_db"]
students = db["students"]

student = {
    "ID": 1,
    "Name": "Priya",
    "Age": 21,
    "Department": "IT"
}

result = students.insert_one(student)

print("Inserted ID:", result.inserted_id)

client.close()