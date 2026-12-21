
from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import Optional, Literal

import models
import schemas

from database import engine, get_db, Base


# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Task Management API")


# 1- GET - Get all tasks with filters
@app.get("/tasks", response_model=list[schemas.TaskResponse])
def get_tasks(
    priority: Optional[Literal["low", "medium", "high"]] = None,
    completed: Optional[bool] = None,
    db: Session = Depends(get_db)
):

    query = db.query(models.Task)

    if priority is not None:
        query = query.filter(models.Task.priority == priority)

    if completed is not None:
        query = query.filter(models.Task.completed == completed)

    return query.all()


# 2- GET - Get task by ID
@app.get("/tasks/{task_id}", response_model=schemas.TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db)):

    task = db.query(models.Task).filter(
        models.Task.id == task_id
    ).first()

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task


# 3- POST - Create a new task
@app.post(
    "/tasks",
    response_model=schemas.TaskResponse,
    status_code=status.HTTP_201_CREATED
)
def create_task(task: schemas.TaskCreate, db: Session = Depends(get_db)):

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


# 4- PUT - Update existing task
@app.put("/tasks/{task_id}", response_model=schemas.TaskResponse)
def update_task(
    task_id: int,
    updated_task: schemas.TaskCreate,
    db: Session = Depends(get_db)
):

    task = db.query(models.Task).filter(
        models.Task.id == task_id
    ).first()

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    task.title = updated_task.title
    task.description = updated_task.description
    task.priority = updated_task.priority
    task.completed = updated_task.completed

    db.commit()
    db.refresh(task)

    return task


# 5 -DELETE - Delete existing task
@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):

    task = db.query(models.Task).filter(
        models.Task.id == task_id
    ).first()

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    db.delete(task)
    db.commit()

    return {"message": "Task deleted successfully"}
