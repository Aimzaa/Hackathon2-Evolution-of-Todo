# Quickstart Guide: Full-Stack Web App with Persistence

## Prerequisites
- Python 3.13 or higher
- Node.js 18 or higher
- npm or yarn package manager
- Docker and Docker Compose (for development)
- PostgreSQL-compatible database (Neon DB recommended)

## Setup Instructions

### 1. Clone or Navigate to Project Directory
```bash
cd /path/to/Evolution-of-Todo
```

### 2. Navigate to Phase 2 Directory
```bash
cd phase-2-web
```

### 3. Backend Setup
```bash
# Navigate to backend directory
cd backend

# Initialize UV project
uv init
uv add fastapi sqlmodel python-jose bcrypt python-multipart python-neon

# Install dependencies
uv sync

# Set up environment variables
cp .env.example .env
# Edit .env with your database connection details
```

### 4. Frontend Setup
```bash
# Navigate to frontend directory
cd ../frontend

# Install dependencies
npm install
# or
yarn install

# Set up environment variables
cp .env.example .env.local
# Edit .env.local with your API endpoint and auth configuration
```

### 5. Database Setup
```bash
# In the backend directory
cd backend

# Set up Neon DB connection or use local PostgreSQL
# Update DATABASE_URL in your .env file
```

## Running the Application

### Development Mode

#### Option 1: Separate Terminals
```bash
# Terminal 1 - Start the backend
cd phase-2-web/backend
uv run uvicorn main:app --reload

# Terminal 2 - Start the frontend
cd phase-2-web/frontend
npm run dev
# or
yarn dev
```

#### Option 2: Using Docker Compose
```bash
# From the phase-2-web directory
docker-compose up --build
```

### Production Mode
```bash
# Build the frontend
cd phase-2-web/frontend
npm run build

# Start the backend with production settings
cd phase-2-web/backend
uv run uvicorn main:app --host 0.0.0.0 --port 8000
```

## API Usage

### Authentication
```bash
# Register a new user
curl -X POST http://localhost:8000/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "securePassword123"}'

# Login to get JWT token
curl -X POST http://localhost:8000/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email": "user@example.com", "password": "securePassword123"}'
```

### Todo Operations
```bash
# Replace YOUR_JWT_TOKEN with the token received from login

# Get all todos
curl -X GET http://localhost:8000/todos \
  -H "Authorization: Bearer YOUR_JWT_TOKEN"

# Create a new todo
curl -X POST http://localhost:8000/todos \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -d '{"title": "New Task", "description": "Task description", "status": "pending", "priority": "medium"}'

# Update a todo
curl -X PUT http://localhost:8000/todos/TASK_ID \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -d '{"title": "Updated Task", "status": "completed"}'

# Delete a todo
curl -X DELETE http://localhost:8000/todos/TASK_ID \
  -H "Authorization: Bearer YOUR_JWT_TOKEN"
```

## Frontend Usage

### Available Pages
- `/` - Home page with app overview
- `/login` - User login page
- `/register` - User registration page
- `/dashboard` - Main dashboard with todo management

### Development
```bash
# Start the development server
npm run dev
# or
yarn dev

# The frontend will be available at http://localhost:3000
```

## Environment Variables

### Backend (.env)
```env
DATABASE_URL=postgresql://username:password@localhost/dbname
SECRET_KEY=your-super-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
```

### Frontend (.env.local)
```env
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
NEXTAUTH_URL=http://localhost:3000
NEXTAUTH_SECRET=your-nextauth-secret
```

## Testing

### Backend Tests
```bash
# In the backend directory
cd phase-2-web/backend
python -m pytest tests/ -v
```

### Frontend Tests
```bash
# In the frontend directory
cd phase-2-web/frontend
npm test
# or
yarn test
```

## Database Migrations
```bash
# In the backend directory
cd phase-2-web/backend

# Generate migration (after changing models)
# Note: SQLModel doesn't have automatic migration tooling yet
# You'll need to manually update the database schema
```

## Troubleshooting

### Common Issues

#### Issue: Database connection fails
**Solution**: Verify your DATABASE_URL in the .env file and ensure the database server is running

#### Issue: Frontend can't connect to backend
**Solution**: Check that both services are running and the API_BASE_URL is correctly configured

#### Issue: Authentication fails
**Solution**: Ensure you're sending the JWT token in the Authorization header as "Bearer {token}"

#### Issue: CORS errors
**Solution**: Check the CORS settings in the backend's main.py file

## Architecture Overview

The application follows a modern full-stack architecture:

- **Backend**: FastAPI provides REST API endpoints with authentication and data validation
- **Database**: PostgreSQL (via Neon DB) with SQLModel ORM for data access
- **Frontend**: Next.js 15+ application with React components and Tailwind CSS
- **Authentication**: JWT-based authentication with Better Auth
- **API Communication**: RESTful API with JSON payloads

## Configuration

### Backend Configuration
- Located in `backend/main.py` and `backend/config.py`
- API endpoints defined in `backend/api/routes/`
- Database models in `backend/models/`
- API schemas in `backend/schemas/`

### Frontend Configuration
- Located in `frontend/next.config.mjs` and `frontend/tailwind.config.ts`
- Page components in `frontend/app/`
- Reusable components in `frontend/components/`
- API utilities in `frontend/lib/api.ts`