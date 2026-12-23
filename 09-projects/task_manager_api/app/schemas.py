from pydantic import BaseModel, Field, ConfigDict

class TaskCreate(BaseModel):
    title: str = Field(min_length=2, max_length=150)
    description: str = Field(default="", max_length=1000)
    completed: bool = False

class TaskUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=2, max_length=150)
    description: str | None = Field(default=None, max_length=1000)
    completed: bool | None = None

class TaskResponse(BaseModel):
    id: str
    title: str
    description: str
    completed: bool

    model_config = ConfigDict(from_attributes=True)
