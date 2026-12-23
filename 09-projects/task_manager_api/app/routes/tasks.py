from bson import ObjectId
from fastapi import APIRouter, HTTPException, status
from app.database import tasks_collection
from app.schemas import TaskCreate, TaskUpdate

router = APIRouter(prefix="/tasks", tags=["Tasks"])

def serialize_task(document: dict) -> dict:
    return {
        "id": str(document["_id"]),
        "title": document["title"],
        "description": document.get("description", ""),
        "completed": document.get("completed", False),
    }

@router.post("/", status_code=status.HTTP_201_CREATED)
def create_task(payload: TaskCreate):
    result = tasks_collection.insert_one(payload.model_dump())
    document = tasks_collection.find_one({"_id": result.inserted_id})
    return serialize_task(document)

@router.get("/")
def get_tasks(skip: int = 0, limit: int = 20):
    if skip < 0 or limit < 1 or limit > 100:
        raise HTTPException(status_code=400, detail="Invalid pagination values")
    documents = tasks_collection.find().sort("_id", -1).skip(skip).limit(limit)
    return [serialize_task(document) for document in documents]

@router.get("/{task_id}")
def get_task(task_id: str):
    if not ObjectId.is_valid(task_id):
        raise HTTPException(status_code=400, detail="Invalid task ID")
    document = tasks_collection.find_one({"_id": ObjectId(task_id)})
    if document is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return serialize_task(document)

@router.put("/{task_id}")
def update_task(task_id: str, payload: TaskUpdate):
    if not ObjectId.is_valid(task_id):
        raise HTTPException(status_code=400, detail="Invalid task ID")
    changes = payload.model_dump(exclude_unset=True, exclude_none=True)
    if not changes:
        raise HTTPException(status_code=400, detail="No fields provided to update")
    result = tasks_collection.update_one(
        {"_id": ObjectId(task_id)},
        {"$set": changes},
    )
    if result.matched_count == 0:
        raise HTTPException(status_code=404, detail="Task not found")
    document = tasks_collection.find_one({"_id": ObjectId(task_id)})
    return serialize_task(document)

@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(task_id: str):
    if not ObjectId.is_valid(task_id):
        raise HTTPException(status_code=400, detail="Invalid task ID")
    result = tasks_collection.delete_one({"_id": ObjectId(task_id)})
    if result.deleted_count == 0:
        raise HTTPException(status_code=404, detail="Task not found")
    return None
