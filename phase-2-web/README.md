# Evolution of Todo - Phase 2

This is the second phase of the Evolution of Todo project, implementing a full-stack web application with advanced features.

## Project Structure

```
phase-2-web/
├── backend/
│   ├── main.py             # FastAPI application entry point
│   ├── models/             # SQLModel database models
│   ├── services/           # Business logic
│   ├── api/v1/             # API routes
│   ├── database.py         # Database configuration
│   ├── config.py           # Configuration settings
│   ├── requirements.txt    # Python dependencies
│   └── Dockerfile          # Container configuration
└── frontend/
    ├── src/
    │   ├── app/            # Next.js pages
    │   ├── components/     # React components
    │   └── lib/            # Utilities and API client
    ├── package.json        # Node.js dependencies
    ├── next.config.js      # Next.js configuration
    └── Dockerfile          # Container configuration
```

## Features Implemented

- Full CRUD operations for todos
- User authentication and registration
- Advanced filtering and sorting
- Priority levels (low, medium, high)
- Status tracking (pending, completed, archived)
- Responsive UI with modern design
- API-first architecture
- Containerized deployment

## Setup Instructions

### Prerequisites
- Docker and Docker Compose
- Node.js 18+ (for local development)
- Python 3.11+ (for local development)

### Local Development

#### Backend Setup
1. Navigate to the backend directory: `cd phase-2-web/backend`
2. Create a virtual environment: `python -m venv venv`
3. Activate the virtual environment:
   - On Linux/Mac: `source venv/bin/activate`
   - On Windows: `venv\Scripts\activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Run the application: `uvicorn main:app --reload`

#### Frontend Setup
1. Navigate to the frontend directory: `cd phase-2-web/frontend`
2. Install dependencies: `npm install`
3. Run the development server: `npm run dev`

### Docker Deployment
```bash
cd phase-2-web
docker-compose up --build
```

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register a new user
- `POST /api/v1/auth/login` - Login to existing account

### Todos
- `GET /api/v1/todos` - Get all todos for authenticated user
- `POST /api/v1/todos` - Create a new todo
- `GET /api/v1/todos/{id}` - Get a specific todo
- `PATCH /api/v1/todos/{id}` - Update a todo
- `DELETE /api/v1/todos/{id}` - Delete a todo

## Environment Variables

### Backend
- `DATABASE_URL` - PostgreSQL connection string (default: sqlite:///./todo.db)
- `SECRET_KEY` - Secret key for JWT tokens
- `ALGORITHM` - Hash algorithm for JWT (default: HS256)
- `ACCESS_TOKEN_EXPIRE_MINUTES` - Token expiration time (default: 30)

### Frontend
- `NEXT_PUBLIC_API_URL` - Backend API URL (default: http://localhost:8000)

## Development Commands

### Backend
- Run development server: `uvicorn main:app --reload`
- Run tests: `pytest`

### Frontend
- Run development server: `npm run dev`
- Build for production: `npm run build`
- Run tests: `npm test`

## Database Migrations
1. Ensure Alembic is configured
2. Generate migration: `alembic revision --autogenerate -m "migration message"`
3. Apply migration: `alembic upgrade head`