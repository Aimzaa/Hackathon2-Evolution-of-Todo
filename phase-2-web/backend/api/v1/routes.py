from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from typing import List
from datetime import timedelta

from models import User, CreateUser, Todo, CreateTodo, UpdateTodo
from services import (
    create_user, get_user_by_email, authenticate_user,
    create_todo, get_todos, get_todo, update_todo, delete_todo,
    create_access_token
)
from database import engine
from config import settings
from middleware.auth import get_current_active_user

router = APIRouter()

def get_session():
    with Session(engine) as session:
        yield session

# Authentication endpoints
@router.post("/auth/register", response_model=User)
def register(user: CreateUser, session: Session = Depends(get_session)):
    # Check if user already exists
    existing_user = get_user_by_email(session, user.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )

    # Create new user
    db_user = create_user(session, user)
    return db_user

@router.post("/auth/login")
def login(email: str, password: str, session: Session = Depends(get_session)):
    user = authenticate_user(session, email, password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )

    return {"access_token": access_token, "token_type": "bearer"}

# Todo endpoints
@router.get("/todos", response_model=List[Todo])
def read_todos(
    skip: int = 0,
    limit: int = 100,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    # Get todos for the authenticated user
    todos = get_todos(session, current_user.id, skip=skip, limit=limit)
    return todos

@router.post("/todos", response_model=Todo)
def create_new_todo(
    todo: CreateTodo,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    # Create the Todo object directly with the user_id set
    db_todo = Todo(**todo.dict(), user_id=current_user.id)
    session.add(db_todo)
    session.commit()
    session.refresh(db_todo)
    return db_todo

@router.get("/todos/{todo_id}", response_model=Todo)
def read_todo(
    todo_id: int,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    # Get the todo for the authenticated user
    db_todo = get_todo(session, todo_id, current_user.id)
    if db_todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    return db_todo

@router.patch("/todos/{todo_id}", response_model=Todo)
def update_existing_todo(
    todo_id: int,
    todo_update: UpdateTodo,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    # Update the todo for the authenticated user
    updated_todo = update_todo(
        session,
        todo_id,
        current_user.id,
        todo_update.dict(exclude_unset=True)
    )
    if updated_todo is None:
        raise HTTPException(status_code=404, detail="Todo not found")
    return updated_todo

@router.delete("/todos/{todo_id}")
def delete_existing_todo(
    todo_id: int,
    current_user: User = Depends(get_current_active_user),
    session: Session = Depends(get_session)
):
    # Delete the todo for the authenticated user
    success = delete_todo(session, todo_id, current_user.id)
    if not success:
        raise HTTPException(status_code=404, detail="Todo not found")
    return {"message": "Todo deleted successfully"}
