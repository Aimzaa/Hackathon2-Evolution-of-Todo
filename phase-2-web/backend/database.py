from sqlmodel import create_engine, SQLModel
from config import settings
from models import User, Todo  # Import models to register them with SQLModel metadata

# Use only SQLite to avoid connection issues
DATABASE_URL = settings.DATABASE_URL

# Create the database engine
engine = create_engine(DATABASE_URL, echo=True)

def create_db_and_tables():
    """Create database tables"""
    SQLModel.metadata.create_all(bind=engine)