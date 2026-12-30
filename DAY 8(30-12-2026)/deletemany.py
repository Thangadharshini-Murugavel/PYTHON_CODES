from pymongo import MongoClient
from urllib.parse import quote_plus

username = "thangadharshinimurugavel_db_user"
password = "thangadharshini@123"

encoded_password = quote_plus(password)

uri = f"mongodb+srv://{username}:{encoded_password}@pythonlearning.lou39rq.mongodb.net/"

client = MongoClient(uri)

db = client["college_db"]
employees = db["employees"]

# delete many
result = employees.delete_many({"Salary": 30000})
print("Deleted:", result.deleted_count)




client.close()