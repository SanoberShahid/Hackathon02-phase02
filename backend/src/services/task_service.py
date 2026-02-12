from sqlmodel import Session, select
from typing import List
from datetime import datetime

from ..models.task import TaskCreate, TaskUpdate, Task, TaskTable
from ..models.user import UserOut
from . import crud


def get_user_tasks(db: Session, user_id: int, skip: int = 0, limit: int = 100):
    db_tasks = crud.get_user_tasks(db, user_id, skip, limit)
    return [
        Task(
            id=task.id,
            title=task.title,
            description=task.description,
            completed=task.completed,
            owner_id=task.owner_id,
            created_at=task.created_at,
            updated_at=task.updated_at
        )
        for task in db_tasks
    ]


def create_task_for_user(db: Session, task: TaskCreate, user_id: int):
    db_task = crud.create_task(db, task, user_id)
    return Task(
        id=db_task.id,
        title=db_task.title,
        description=db_task.description,
        completed=db_task.completed,
        owner_id=db_task.owner_id,
        created_at=db_task.created_at,
        updated_at=db_task.updated_at
    )


def get_task(db: Session, task_id: int):
    db_task = crud.get_task(db, task_id)
    if db_task:
        return Task(
            id=db_task.id,
            title=db_task.title,
            description=db_task.description,
            completed=db_task.completed,
            owner_id=db_task.owner_id,
            created_at=db_task.created_at,
            updated_at=db_task.updated_at
        )
    return None


def update_task(db: Session, task_id: int, task_update: TaskUpdate):
    db_task = crud.update_task(db, task_id, task_update)
    if db_task:
        return Task(
            id=db_task.id,
            title=db_task.title,
            description=db_task.description,
            completed=db_task.completed,
            owner_id=db_task.owner_id,
            created_at=db_task.created_at,
            updated_at=db_task.updated_at
        )
    return None


def toggle_task_completion(db: Session, task_id: int):
    db_task = crud.toggle_task_completion(db, task_id)
    if db_task:
        return Task(
            id=db_task.id,
            title=db_task.title,
            description=db_task.description,
            completed=db_task.completed,
            owner_id=db_task.owner_id,
            created_at=db_task.created_at,
            updated_at=db_task.updated_at
        )
    return None


def delete_task(db: Session, task_id: int):
    return crud.delete_task(db, task_id)