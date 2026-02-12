from sqlmodel import Session, select
from typing import List
from datetime import datetime

from ..models.user import User
from ..models.task import TaskCreate, TaskUpdate, TaskTable


def get_user_by_username(db: Session, username: str):
    statement = select(User).where(User.username == username)
    return db.exec(statement).first()


def create_user(db: Session, user: User):
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def get_user_tasks(db: Session, user_id: int, skip: int = 0, limit: int = 100):
    statement = select(TaskTable).where(TaskTable.owner_id == user_id).offset(skip).limit(limit)
    return db.exec(statement).all()


def create_task(db: Session, task: TaskCreate, user_id: int):
    db_task = TaskTable(
        title=task.title,
        description=task.description,
        completed=task.completed,
        owner_id=user_id
    )
    db.add(db_task)
    db.commit()
    db.refresh(db_task)
    return db_task


def get_task(db: Session, task_id: int):
    statement = select(TaskTable).where(TaskTable.id == task_id)
    return db.exec(statement).first()


def update_task(db: Session, task_id: int, task_update: TaskUpdate):
    db_task = get_task(db, task_id)
    if db_task:
        update_data = task_update.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(db_task, field, value)
        db.add(db_task)
        db.commit()
        db.refresh(db_task)
    return db_task


def toggle_task_completion(db: Session, task_id: int):
    db_task = get_task(db, task_id)
    if db_task:
        db_task.completed = not db_task.completed
        db.add(db_task)
        db.commit()
        db.refresh(db_task)
    return db_task


def delete_task(db: Session, task_id: int):
    db_task = get_task(db, task_id)
    if db_task:
        db.delete(db_task)
        db.commit()
    return db_task