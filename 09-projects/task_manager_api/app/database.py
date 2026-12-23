from pymongo import MongoClient
from app.config import settings

client = MongoClient(settings.mongodb_url, serverSelectionTimeoutMS=5000)
database = client[settings.database_name]
tasks_collection = database["tasks"]

def ping_database() -> bool:
    client.admin.command("ping")
    return True
