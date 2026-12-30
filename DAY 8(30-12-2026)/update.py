from pymongo import MongoClient
from urllib.parse import quote_plus

username = "thangadharshinimurugavel_db_user"
password = "thangadharshini@123"

encoded_password = quote_plus(password)

uri = f"mongodb+srv://{username}:{encoded_password}@pythonlearning.lou39rq.mongodb.net/"

client = MongoClient(uri)

db = client["college_db"]
employees = db["employees"]

result = employees.update_one(
    {"ID": 101},
    {"$set": {"Salary": 27000}}
)

print("Matched:", result.matched_count)
print("Modified:", result.modified_count)

# Read all employees
all_employees = employees.find()

print("\nAll Employees:")

for emp in all_employees:
    print(emp)

client.close()