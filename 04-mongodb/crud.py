from bson import ObjectId
from connection import tasks_collection

def create_task(title: str, description: str = ""):
    result = tasks_collection.insert_one({
        "title": title,
        "description": description,
        "completed": False,
    })
    return str(result.inserted_id)

def list_tasks():
    return [
        {**doc, "_id": str(doc["_id"])}
        for doc in tasks_collection.find().sort("_id", -1)
    ]

def get_task(task_id: str):
    if not ObjectId.is_valid(task_id):
        return None
    doc = tasks_collection.find_one({"_id": ObjectId(task_id)})
    if doc:
        doc["_id"] = str(doc["_id"])
    return doc

def update_task(task_id: str, changes: dict):
    if not ObjectId.is_valid(task_id):
        return False
    result = tasks_collection.update_one(
        {"_id": ObjectId(task_id)},
        {"$set": changes},
    )
    return result.matched_count == 1

def delete_task(task_id: str):
    if not ObjectId.is_valid(task_id):
        return False
    result = tasks_collection.delete_one({"_id": ObjectId(task_id)})
    return result.deleted_count == 1

if __name__ == "__main__":
    task_id = create_task("Learn MongoDB CRUD", "Practice insert/find/update/delete")
    print("Created:", task_id)
    print("All:", list_tasks())
