from fastapi import APIRouter, Depends, HTTPException, status, Form
from sqlmodel import Session
from datetime import timedelta

from models import User, CreateUser
from services import create_user, get_user_by_email, authenticate_user, create_access_token
from database import engine
from config import settings

router = APIRouter(prefix="/auth", tags=["auth"])

def get_session():
    with Session(engine) as session:
        yield session

@router.post("/register")
def register(email: str = Form(...), password: str = Form(...), session: Session = Depends(get_session)):
    # Create user data
    user = CreateUser(email=email, password=password)

    # Check if user already exists
    existing_user = get_user_by_email(session, user.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered"
        )

    # Create new user
    db_user = create_user(session, user)

    # Create access token for the new user
    from datetime import timedelta
    from services import create_access_token
    from config import settings

    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": db_user.email}, expires_delta=access_token_expires
    )

    return {"user": db_user, "access_token": access_token, "token_type": "bearer"}

@router.post("/login")
def login(email: str = Form(...), password: str = Form(...), session: Session = Depends(get_session)):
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

    # Return both user info and token
    return {"user": user, "access_token": access_token, "token_type": "bearer"}