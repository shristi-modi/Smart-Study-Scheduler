from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# This is your connection string
SQLALCHEMY_DATABASE_URL = "postgresql://study_user:Skdeo%4062@localhost/smart_study_db"

# --- ADD THIS DEBUG PRINT ---
print(f"--- DATABASE: Connecting to URL: {SQLALCHEMY_DATABASE_URL} ---")

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    """Dependency to get a DB session for each request."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()