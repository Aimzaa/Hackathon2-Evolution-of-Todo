#!/usr/bin/env python3
"""
Test script to verify database connection
"""
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Add the backend directory to the path
backend_dir = "/mnt/e/Hackathon 2 Todo-App/Evolution-of-Todo/phase-2-web/backend"
os.chdir(backend_dir)

try:
    from config import settings
    from database import engine
    from sqlmodel import text

    print(f"NEON_URL found: {'Yes' if settings.NEON_URL else 'No'}")
    print(f"DATABASE_URL: {settings.DATABASE_URL}")

    # Test the database connection
    with engine.connect() as conn:
        result = conn.execute(text("SELECT 1"))
        print("Database connection successful!")

except Exception as e:
    print(f"Database connection failed: {e}")
    print("This indicates that the PostgreSQL drivers or connection might not be properly configured.")