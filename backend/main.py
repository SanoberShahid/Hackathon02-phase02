from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime, timedelta
from jose import JWTError, jwt

from . import crud, models, schemas
from .database import engine, get_db
from .auth import get_current_user, verify_password, hash_password, create_access_token
from .config import settings

# Create database tables
models.SQLModel.metadata.create_all(bind=engine)

app = FastAPI(title="Todo API", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def read_root():
    return {"message": "Todo API"}


@app.post("/api/auth/register", response_model=schemas.UserOut)
def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    # Check if user already exists
    db_user = crud.get_user_by_username(db, username=user.username)
    if db_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Username already registered"
        )
    
    # Hash the password
    hashed_password = hash_password(user.password)
    
    # Create the user
    db_user = models.User(
        username=user.username,
        email=user.email,
        hashed_password=hashed_password
    )
    db_user = crud.create_user(db, db_user)
    return db_user


@app.post("/api/auth/login")
def login(user_credentials: schemas.UserLogin, db: Session = Depends(get_db)):
    # Find user by username
    user = crud.get_user_by_username(db, username=user_credentials.username)
    
    if not user or not verify_password(user_credentials.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Create access token
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username, "user_id": user.id}, 
        expires_delta=access_token_expires
    )
    
    return {
        "access_token": access_token,
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "username": user.username,
            "email": user.email
        }
    }


@app.get("/api/auth/me", response_model=schemas.UserOut)
def read_users_me(current_user: schemas.UserOut = Depends(get_current_user)):
    return current_user


@app.get("/api/tasks", response_model=List[schemas.Task])
def get_tasks(
    skip: int = 0, 
    limit: int = 100, 
    current_user: schemas.UserOut = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    tasks = crud.get_user_tasks(db, user_id=current_user.id, skip=skip, limit=limit)
    return tasks


@app.post("/api/tasks", response_model=schemas.Task)
def create_task(
    task: schemas.TaskCreate, 
    current_user: schemas.UserOut = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    return crud.create_task(db, task=task, user_id=current_user.id)


@app.get("/api/tasks/{task_id}", response_model=schemas.Task)
def get_task(
    task_id: int, 
    current_user: schemas.UserOut = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    task = crud.get_task(db, task_id=task_id)
    if not task or task.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    return task


@app.put("/api/tasks/{task_id}", response_model=schemas.Task)
def update_task(
    task_id: int, 
    task_update: schemas.TaskUpdate,
    current_user: schemas.UserOut = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    task = crud.get_task(db, task_id=task_id)
    if not task or task.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    updated_task = crud.update_task(db, task_id=task_id, task_update=task_update)
    return updated_task


@app.patch("/api/tasks/{task_id}/complete", response_model=schemas.Task)
def toggle_task_completion(
    task_id: int,
    current_user: schemas.UserOut = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    task = crud.get_task(db, task_id=task_id)
    if not task or task.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    updated_task = crud.toggle_task_completion(db, task_id=task_id)
    return updated_task


@app.delete("/api/tasks/{task_id}")
def delete_task(
    task_id: int,
    current_user: schemas.UserOut = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    task = crud.get_task(db, task_id=task_id)
    if not task or task.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )
    crud.delete_task(db, task_id=task_id)
    return {"message": "Task deleted successfully"}


@app.get("/api/health")
def health_check():
    return {"status": "healthy", "timestamp": datetime.utcnow()}