# Evolution of Todo App Setup Instructions

## Prerequisites

1. Install Python 3.12 and pip
2. Install required system packages:
   ```bash
   sudo apt update
   sudo apt install python3-pip python3.12-venv
   ```

## Backend Setup (FastAPI)

1. Navigate to the backend directory:
   ```bash
   cd phase-2-web/backend
   ```

2. Create and activate a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Start the backend server:
   ```bash
   uvicorn main:app --host 127.0.0.1 --port 8000 --reload
   ```

## Frontend Setup (Next.js)

1. Navigate to the frontend directory:
   ```bash
   cd phase-2-web/frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Create environment file:
   ```bash
   echo "BACKEND_URL=http://127.0.0.1:8000" > .env.local
   ```

4. Start the frontend:
   ```bash
   npm run dev
   ```

## Running the Application

1. Make sure the backend is running on http://127.0.0.1:8000
2. Make sure the frontend is running on http://localhost:3000
3. Access the application at http://localhost:3000

## Troubleshooting

### Database Connection Issues
- Make sure the NEON_URL is properly set in the backend .env file
- Ensure psycopg2-binary is installed for PostgreSQL support
- Check that the PostgreSQL database is accessible

### API Route Issues
- Verify that the backend server is running on the correct port
- Check that the FRONTEND BACKEND_URL is correctly set in the frontend environment
- Confirm that CORS settings allow communication between frontend and backend
