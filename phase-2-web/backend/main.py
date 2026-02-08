from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from database import engine, create_db_and_tables
from config import settings
from api.auth import router as auth_router
from api.tasks import router as tasks_router
from api.v1.routes import router as todos_router

# Create tables on startup
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create tables
    print("Creating database tables...")
    create_db_and_tables()
    yield

# Create FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    description="A sophisticated todo application with advanced features",
    version="0.1.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(auth_router)
app.include_router(tasks_router)
app.include_router(todos_router)

@app.get("/")
def read_root():
    return {"message": f"Welcome to {settings.APP_NAME}"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "db_status": "connected"}

@app.get("/docs")
def swagger_docs():
    return {"message": "Visit /docs for API documentation"}
