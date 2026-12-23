
from typing import Optional, Literal

from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy import case
from sqlalchemy.orm import Session

import models
import schemas

from database import engine, get_db, Base


# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task Management API")


@app.get("/tasks", response_model=list[schemas.TaskResponse])
def get_tasks(
    priority: Optional[Literal["low", "medium", "high"]] = None,
    completed: Optional[bool] = None,
    sort_by: Optional[Literal["priority"]] = None,
    db: Session = Depends(get_db)
):
    """
    Retrieve all tasks with optional priority and completion filters.

    Supports custom priority sorting:
    high -> medium -> low.

    Tasks with the same priority are sorted by ID ascending.
    """

    query = db.query(models.Task)

    # Filter tasks by priority
    if priority is not None:
        query = query.filter(models.Task.priority == priority)

    # Filter tasks by completion status
    if completed is not None:
        query = query.filter(models.Task.completed == completed)

    # Sort tasks using custom priority order
    if sort_by == "priority":

        priority_order = case(
            (models.Task.priority == "high", 1),
            (models.Task.priority == "medium", 2),
            (models.Task.priority == "low", 3),
            else_=4
        )

        query = query.order_by(
            priority_order,
            models.Task.id.asc()
        )

    return query.all()


@app.get("/tasks/{task_id}", response_model=schemas.TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db)):
    """Retrieve a single task using its ID."""

    task = db.query(models.Task).filter(
        models.Task.id == task_id
    ).first()

    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    return task


@app.post(
    "/tasks",
    response_model=schemas.TaskResponse,
    status_code=status.HTTP_201_CREATED
)
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db)):
    """Create and save a new task in PostgreSQL."""

    new_task = models.Task(
        title=task.title,
        description=task.description,
        priority=task.priority,
        completed=task.completed
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task


@app.put("/tasks/{task_id}", response_model=schemas.TaskResponse)
def update_task(
    task_id: int,
    updated_task: schemas.TaskUpdate,
    db: Session = Depends(get_db)
):
    """Update an existing task using its ID."""

    task = db.query(models.Task).filter(
        models.Task.id == task_id
    ).first()

    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    update_data = updated_task.model_dump(exclude_unset=True)

    if "title" in update_data and update_data["title"] is None:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Title cannot be null"
        )

    if "priority" in update_data and update_data["priority"] is None:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="Priority cannot be null"
        )

    for field, value in update_data.items():
        setattr(task, field, value)

    db.commit()
    db.refresh(task)

    return task


@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    """Delete an existing task using its ID."""

    task = db.query(models.Task).filter(
        models.Task.id == task_id
    ).first()

    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    db.delete(task)
    db.commit()

    return {"message": "Task deleted successfully"}
