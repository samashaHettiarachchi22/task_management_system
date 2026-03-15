from datetime import date
from typing import Optional
from uuid import UUID

from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.orm import Session 

from app.controllers.task_controller import (
    create_task_controller,
    delete_task_controller,
    get_tasks_controller,
    search_tasks_by_date_controller,
    update_task_controller,
)
from app.utils.database import get_db


class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    task_date: Optional[date] = None
    priority: Optional[int] = 1


router = APIRouter()

@router.post("/tasks")
def create(task: TaskCreate, db: Session = Depends(get_db)):
    return create_task_controller(db, task.model_dump())


@router.get("/tasks")
def get_tasks(db: Session = Depends(get_db)):
    return get_tasks_controller(db)


@router.put("/tasks/{task_id}")
def update(task_id: UUID, task: TaskCreate, db: Session = Depends(get_db)):
    return update_task_controller(db, task_id, task.model_dump())


@router.delete("/tasks/{task_id}")
def delete(task_id: UUID, db: Session = Depends(get_db)):
    return delete_task_controller(db, task_id)


@router.get("/tasks/date/{task_date}")
def search(task_date: str, db: Session = Depends(get_db)):
    return search_tasks_by_date_controller(db, task_date)