from pymongo import MongoClient
from urllib.parse import quote_plus

username = "thangadharshinimurugavel_db_user"
password = "thangadharshini@123"

encoded_password = quote_plus(password)

uri = f"mongodb+srv://{username}:{encoded_password}@pythonlearning.lou39rq.mongodb.net/"

client = MongoClient(uri)

db = client["college_db"]
employees = db["employees"]

employee_list = [
    {"ID": 101, "Name": "Arun", "Salary": 25000},
    {"ID": 102, "Name": "Priya", "Salary": 30000},
    {"ID": 103, "Name": "Kavi", "Salary": 28000}
]

result = employees.insert_many(employee_list)

print("Inserted IDs:", result.inserted_ids)
print("Total inserted:", len(result.inserted_ids))

client.close()