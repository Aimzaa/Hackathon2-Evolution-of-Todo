from config import settings
print("NEON_URL:", settings.NEON_URL)
print("DATABASE_URL:", settings.DATABASE_URL)
print("Final DATABASE_URL being used:", settings.NEON_URL or settings.DATABASE_URL)