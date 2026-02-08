# Quickstart Guide for Phase 2: Full-Stack Web App

## Prerequisites
- Docker and Docker Compose
- Node.js 18+ (for local development without Docker)
- Python 3.11+ (for local development without Docker)
- Access to Neon PostgreSQL database (or local PostgreSQL)

## Local Development Setup

### Option 1: Docker Compose (Recommended)
1. Clone the repository
2. Navigate to the `phase-2-web` directory
3. Create environment files:
   ```bash
   # For backend
   echo "DATABASE_URL=postgresql://username:password@localhost:5432/todo_db" > backend/.env
   # For frontend
   echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > frontend/.env
   ```
4. Run the application:
   ```bash
   docker-compose up --build
   ```

### Option 2: Manual Setup
#### Backend Setup
1. Navigate to `phase-2-web/backend`
2. Create virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Set environment variables:
   ```bash
   export DATABASE_URL=postgresql://username:password@localhost:5432/todo_db
   ```
5. Run the application:
   ```bash
   uvicorn main:app --reload
   ```

#### Frontend Setup
1. Navigate to `phase-2-web/frontend`
2. Install dependencies:
   ```bash
   npm install
   ```
3. Set environment variables:
   ```bash
   echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env
   ```
4. Run the development server:
   ```bash
   npm run dev
   ```

## API Endpoints
- Backend: `http://localhost:8000`
- Frontend: `http://localhost:3000`
- API Documentation: `http://localhost:8000/docs`

## Environment Variables

### Backend
- `DATABASE_URL`: PostgreSQL connection string
- `SECRET_KEY`: Secret key for JWT tokens
- `ALGORITHM`: Hash algorithm for JWT (default: HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Token expiration time (default: 30)

### Frontend
- `NEXT_PUBLIC_API_URL`: Backend API URL

## Development Commands
- Backend: `uvicorn main:app --reload` (development)
- Frontend: `npm run dev` (development)
- Tests: `pytest` (backend), `npm test` (frontend)

## Database Migrations
1. Ensure Alembic is configured in the backend
2. Generate migration: `alembic revision --autogenerate -m "migration message"`
3. Apply migration: `alembic upgrade head`