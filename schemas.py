
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, Literal


class TaskCreate(BaseModel):
    """Validate incoming data when creating a task."""

    title: str = Field(min_length=3)
    description: Optional[str] = None
    priority: Literal["low", "medium", "high"] = "medium"
    completed: bool = False


class TaskUpdate(BaseModel):
    """Validate incoming data when updating an existing task."""

    title: Optional[str] = Field(default=None, min_length=3)
    description: Optional[str] = None
    priority: Optional[Literal["low", "medium", "high"]] = None
    completed: Optional[bool] = None


class TaskResponse(BaseModel):
    """Define the structure of task API responses."""

    id: int
    title: str
    description: Optional[str] = None
    priority: str
    completed: bool

    model_config = ConfigDict(from_attributes=True)
