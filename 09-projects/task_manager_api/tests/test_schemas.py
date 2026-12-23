from app.schemas import TaskCreate, TaskUpdate

def test_task_create_defaults():
    task = TaskCreate(title="Learn FastAPI")
    assert task.completed is False
    assert task.description == ""

def test_task_update_partial():
    update = TaskUpdate(completed=True)
    assert update.model_dump(exclude_unset=True) == {"completed": True}
