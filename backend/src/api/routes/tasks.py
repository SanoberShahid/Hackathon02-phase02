from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List

from ...services.task_service import get_user_tasks, create_task_for_user, get_task, update_task, toggle_task_completion, delete_task
from ...services.auth_service import get_current_user
from ...models.task import TaskCreate, TaskUpdate, Task
from ...models.user import UserOut
from ...database import get_db

router = APIRouter()

@router.get("/", response_model=List[Task])
def get_tasks(
    skip: int = 0, 
    limit: int = 100, 
    current_user: UserOut = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    tasks = get_user_tasks(db, user_id=current_user.id, skip=skip, limit=limit)
    return tasks


@router.post("/", response_model=Task)
def create_task(
    task: TaskCreate, 
    current_user: UserOut = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return create_task_for_user(db, task=task, user_id=current_user.id)


@router.get("/{task_id}", response_model=Task)
def get_task_by_id(
    task_id: int, 
    current_user: UserOut = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    task = get_task(db, task_id=task_id)
    if not task or task.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    return task


@router.put("/{task_id}", response_model=Task)
def update_task_endpoint(
    task_id: int, 
    task_update: TaskUpdate,
    current_user: UserOut = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    task = get_task(db, task_id=task_id)
    if not task or task.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    updated_task = update_task(db, task_id=task_id, task_update=task_update)
    return updated_task


@router.patch("/{task_id}/complete", response_model=Task)
def toggle_task_completion_endpoint(
    task_id: int,
    current_user: UserOut = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    task = get_task(db, task_id=task_id)
    if not task or task.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    updated_task = toggle_task_completion(db, task_id=task_id)
    return updated_task


@router.delete("/{task_id}")
def delete_task_endpoint(
    task_id: int,
    current_user: UserOut = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    task = get_task(db, task_id=task_id)
    if not task or task.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    delete_task(db, task_id=task_id)
    return {"message": "Task deleted successfully"}