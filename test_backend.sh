#!/bin/bash
# Script to test the backend API connection

echo "Testing backend API connection..."

# Test the backend health endpoint
if curl -f http://127.0.0.1:8000/health > /dev/null 2>&1; then
    echo "✓ Backend is running and accessible"

    # Test the todos endpoint (this will likely return 401 since authentication is required)
    if curl -f -X GET http://127.0.0.1:8000/todos > /dev/null 2>&1; then
        echo "✓ Todos endpoint is accessible"
    else
        echo "! Todos endpoint returned an error (this may be expected if not authenticated)"
    fi

    # Test the auth endpoints
    if curl -f -X POST http://127.0.0.1:8000/auth/login > /dev/null 2>&1; then
        echo "✓ Auth endpoints are accessible"
    else
        echo "! Auth endpoints returned an error (this may be expected with invalid credentials)"
    fi

else
    echo "✗ Backend is not running or not accessible at http://127.0.0.1:8000"
    echo "Please start the backend server first:"
    echo "cd phase-2-web/backend"
    echo "source venv/bin/activate  # if using virtual environment"
    echo "uvicorn main:app --host 127.0.0.1 --port 8000 --reload"
fi