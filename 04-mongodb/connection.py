import os
from pymongo import MongoClient
from dotenv import load_dotenv

load_dotenv()
MONGODB_URL = os.getenv("MONGODB_URL", "mongodb://localhost:27017")
DATABASE_NAME = os.getenv("DATABASE_NAME", "learning_db")

client = MongoClient(MONGODB_URL, serverSelectionTimeoutMS=5000)
database = client[DATABASE_NAME]
tasks_collection = database["tasks"]

def check_connection():
    client.admin.command("ping")
    return {"status": "MongoDB connected"}

if __name__ == "__main__":
    print(check_connection())
