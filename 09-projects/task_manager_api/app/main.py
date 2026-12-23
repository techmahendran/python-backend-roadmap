from fastapi import FastAPI
from app.config import settings
from app.routes.tasks import router as tasks_router

app = FastAPI(
    title=settings.app_name,
    description="FastAPI + MongoDB + Docker CRUD Project",
    version="1.0.0",
    openapi_tags=[{"name": "Tasks", "description": "Task CRUD operations"}],
)

app.include_router(tasks_router)

@app.get("/", tags=["General"])
def home():
    return {"message": "Task Manager API is running"}

@app.get("/health", tags=["General"])
def health():
    return {"status": "ok"}
