from pymongo import MongoClient
from urllib.parse import quote_plus

username = "thangadharshinimurugavel_db_user"
password = "thangadharshini@123"

encoded_password = quote_plus(password)

uri = f"mongodb+srv://{username}:{encoded_password}@pythonlearning.lou39rq.mongodb.net/"

client = MongoClient(uri, serverSelectionTimeoutMS=5000)

try:
    client.admin.command("ping")
    print("MongoDB Atlas connected successfully!")

except Exception as e:
    print("Connection failed:", e)

finally:
    client.close()