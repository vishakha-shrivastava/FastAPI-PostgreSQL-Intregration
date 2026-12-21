
from pydantic import BaseModel, Field
from typing import Optional, Literal


class TaskCreate(BaseModel):

    title: str = Field(min_length=3)
    description: Optional[str] = None
    priority: Literal["low", "medium", "high"] = "medium"
    completed: bool = False


class TaskResponse(BaseModel):
    
    id: int
    title: str
    description: Optional[str] = None
    priority: str
    completed: bool
    class Config:
        from_attributes = True
