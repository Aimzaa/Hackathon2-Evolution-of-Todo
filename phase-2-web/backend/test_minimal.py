#!/usr/bin/env python3
"""Test script to mimic the exact import sequence"""

print("Step 1: Importing config")
from config import settings
print(f"NEON_URL: {settings.NEON_URL}")
print(f"DATABASE_URL: {settings.DATABASE_URL}")

print("\nStep 2: Getting combined URL")
DATABASE_URL = settings.NEON_URL or settings.DATABASE_URL
print(f"Combined URL: {DATABASE_URL}")

print("\nStep 3: Creating engine")
from sqlmodel import create_engine
try:
    engine = create_engine(DATABASE_URL, echo=True)
    print("Engine created successfully!")
    print(f"Engine URL: {engine.url}")
except Exception as e:
    print(f"Error creating engine: {e}")
    import traceback
    traceback.print_exc()

print("\nStep 4: Importing SQLModel")
from sqlmodel import SQLModel
print("SQLModel imported successfully")

print("\nAll steps completed successfully!")