from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from typing import List

from models import Todo, CreateTodo, UpdateTodo, User
from services import (
    get_todos, get_todo, create_todo, update_todo, delete_todo
)
from database import engine
from middleware.auth import get_current_active_user

router = APIRouter(prefix="/tasks", tags=["tasks"])

def get_session():
    with Session(engine) as session:
        yield session

@router.get("/", response_model=List[Todo])
def read_tasks(
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    """
    Get all tasks for the authenticated user.
    User is determined from the JWT token.
    """
    todos = get_todos(session, current_user.id, skip=skip, limit=limit)
    return todos

@router.post("/", response_model=Todo)
def create_task(
    todo: CreateTodo,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    """
    Create a new task for the authenticated user.
    User is determined from the JWT token.
    """
    # Set the user_id to the currently authenticated user
    todo.user_id = current_user.id
    db_todo = create_todo(session, todo)
    return db_todo

@router.get("/{task_id}", response_model=Todo)
def read_task(
    task_id: int,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    """
    Get a specific task by ID for the authenticated user.
    User is determined from the JWT token.
    """
    db_todo = get_todo(session, task_id, current_user.id)
    if db_todo is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return db_todo

@router.patch("/{task_id}", response_model=Todo)
def update_task(
    task_id: int,
    todo_update: UpdateTodo,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    """
    Update a specific task for the authenticated user.
    User is determined from the JWT token.
    """
    updated_todo = update_todo(
        session,
        task_id,
        current_user.id,
        todo_update.dict(exclude_unset=True)
    )
    if updated_todo is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return updated_todo

@router.delete("/{task_id}")
def delete_task(
    task_id: int,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    """
    Delete a specific task for the authenticated user.
    User is determined from the JWT token.
    """
    success = delete_todo(session, task_id, current_user.id)
    if not success:
        raise HTTPException(status_code=404, detail="Task not found")
    return {"message": "Task deleted successfully"}