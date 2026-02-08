from sqlmodel import Session, select
from models import User, CreateUser, Todo, CreateTodo
from passlib.context import CryptContext
from typing import Optional
from datetime import datetime, timedelta
from jose import JWTError, jwt
from config import settings

# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def authenticate_user(session: Session, email: str, password: str) -> Optional[User]:
    statement = select(User).where(User.email == email)
    user = session.exec(statement).first()
    if not user or not verify_password(password, user.hashed_password):
        return None
    return user

def create_user(session: Session, user: CreateUser) -> User:
    hashed_password = get_password_hash(user.password)
    db_user = User(email=user.email, hashed_password=hashed_password)
    session.add(db_user)
    session.commit()
    session.refresh(db_user)
    return db_user

def get_user_by_email(session: Session, email: str) -> Optional[User]:
    statement = select(User).where(User.email == email)
    return session.exec(statement).first()

def create_todo(session: Session, todo: CreateTodo) -> Todo:
    # Convert CreateTodo to dictionary and remove user_id if it exists
    todo_data = todo.dict()
    user_id = todo_data.pop('user_id', None)

    # Create Todo object with all data plus user_id
    db_todo = Todo(**todo_data, user_id=user_id)
    session.add(db_todo)
    session.commit()
    session.refresh(db_todo)
    return db_todo

def get_todos(session: Session, user_id: int, skip: int = 0, limit: int = 100):
    statement = select(Todo).where(Todo.user_id == user_id).offset(skip).limit(limit)
    return session.exec(statement).all()

def get_todo(session: Session, todo_id: int, user_id: int) -> Optional[Todo]:
    statement = select(Todo).where(Todo.id == todo_id, Todo.user_id == user_id)
    return session.exec(statement).first()

def update_todo(session: Session, todo_id: int, user_id: int, todo_update: dict) -> Optional[Todo]:
    db_todo = get_todo(session, todo_id, user_id)
    if db_todo:
        for field, value in todo_update.items():
            if value is not None:
                setattr(db_todo, field, value)
        db_todo.updated_at = datetime.utcnow()
        session.add(db_todo)
        session.commit()
        session.refresh(db_todo)
        return db_todo
    return None

def delete_todo(session: Session, todo_id: int, user_id: int) -> bool:
    db_todo = get_todo(session, todo_id, user_id)
    if db_todo:
        session.delete(db_todo)
        session.commit()
        return True
    return False

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None):
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)
    return encoded_jwt