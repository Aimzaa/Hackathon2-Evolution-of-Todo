from sqlmodel import create_engine, SQLModel
from config import settings
import sys

print("=== DATABASE_DEBUG.PY EXECUTION START ===", file=sys.stderr)
print(f"NEON_URL: {repr(settings.NEON_URL)}", file=sys.stderr)
print(f"DATABASE_URL: {repr(settings.DATABASE_URL)}", file=sys.stderr)

# Determine which URL to use
if settings.NEON_URL:
    print("Using NEON_URL", file=sys.stderr)
    DATABASE_URL = settings.NEON_URL
else:
    print("Falling back to DATABASE_URL", file=sys.stderr)
    DATABASE_URL = settings.DATABASE_URL

print(f"Final DATABASE_URL: {DATABASE_URL}", file=sys.stderr)

try:
    print(f"Creating engine with URL: {DATABASE_URL[:50]}...", file=sys.stderr)
    engine = create_engine(DATABASE_URL, echo=True)
    print(f"Engine created successfully! Dialect: {engine.dialect.name}", file=sys.stderr)
except Exception as e:
    print(f"ERROR creating engine: {e}", file=sys.stderr)
    import traceback
    traceback.print_exc(file=sys.stderr)
    # Fallback to SQLite to prevent crash
    DATABASE_URL_FALLBACK = "sqlite:///./todo_fallback.db"
    print(f"Using fallback SQLite: {DATABASE_URL_FALLBACK}", file=sys.stderr)
    engine = create_engine(DATABASE_URL_FALLBACK, echo=True)

def create_db_and_tables():
    """Create database tables"""
    try:
        print("Creating database tables...", file=sys.stderr)
        SQLModel.metadata.create_all(bind=engine)
        print("Tables created successfully!", file=sys.stderr)
    except Exception as e:
        print(f"ERROR creating tables: {e}", file=sys.stderr)
        import traceback
        traceback.print_exc(file=sys.stderr)

print("=== DATABASE_DEBUG.PY EXECUTION END ===", file=sys.stderr)