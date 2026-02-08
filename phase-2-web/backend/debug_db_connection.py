#!/usr/bin/env python3

# Test script to debug the database connection
from config import settings
from sqlmodel import create_engine, SQLModel
import traceback

print("Testing database connection...")

# Get database URL from settings
DATABASE_URL = settings.NEON_URL or settings.DATABASE_URL
print(f"Using database URL: {DATABASE_URL}")

if "postgresql" in DATABASE_URL.lower():
    print("Attempting PostgreSQL connection...")
    try:
        # Test the connection directly
        import psycopg2
        from urllib.parse import urlparse

        # Parse the database URL
        parsed = urlparse(DATABASE_URL)
        print(f"Host: {parsed.hostname}")
        print(f"Port: {parsed.port}")
        print(f"Database: {parsed.path}")

        # Try to connect
        conn = psycopg2.connect(
            host=parsed.hostname,
            port=parsed.port,
            database=parsed.path[1:],  # Remove leading '/'
            user=parsed.username,
            password=parsed.password
        )

        cur = conn.cursor()
        cur.execute('SELECT version();')
        db_version = cur.fetchone()
        print(f"Connected to PostgreSQL: {db_version[0]}")

        cur.close()
        conn.close()
        print("PostgreSQL connection test successful!")

        # Now test creating the SQLModel engine
        print("\nTesting SQLModel engine creation...")
        engine = create_engine(DATABASE_URL, echo=True)
        print("Engine created successfully!")

        # Test creating tables
        from models import User, Todo  # Import models to register them
        print("Models imported successfully!")

        print("Attempting to create tables...")
        SQLModel.metadata.create_all(bind=engine)
        print("Tables created successfully!")

    except Exception as e:
        print(f"PostgreSQL connection failed: {e}")
        print("Traceback:")
        traceback.print_exc()
else:
    print("Using SQLite connection...")
    engine = create_engine(DATABASE_URL, echo=True)
    print("SQLite engine created successfully!")