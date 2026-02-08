#!/usr/bin/env python3
"""Initialize the database with the latest schema"""

from database import create_db_and_tables

def main():
    print("Initializing database with latest schema...")
    create_db_and_tables()
    print("Database initialized successfully!")

if __name__ == "__main__":
    main()