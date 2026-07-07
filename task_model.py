from pydantic import BaseModel
from typing import Annotated
from enum import Enum

class TaskStatus(str, Enum):
    PENDING = "NOT Done"
    In_progress = "In Progress"
    Completed = "Done"

class TaskID(BaseModel):
    id: int

class Task(BaseModel):
    title: str
    description: str | None = None
    status: TaskStatus = TaskStatus.PENDING