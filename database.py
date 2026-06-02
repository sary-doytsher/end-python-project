# This file sets up the database connection and session management for the application.
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Update with your actual credentials (explicitly include psycopg2 driver)
DATABASE_URL = "postgresql+psycopg2://user:password@localhost/finance_db"

# make engine more robust with pool_pre_ping to avoid stale connections
engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# תלות ב-session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
