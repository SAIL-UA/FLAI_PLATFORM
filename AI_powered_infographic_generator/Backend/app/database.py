#This file loads database connection fron .env file, creates database engine for interaction w/ database
# creates a session factory for managing database session, defines base class for creating database models
from sqlalchemy import create_engine, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
import time
from dotenv import load_dotenv
#Loads enviorment variables from .env file
load_dotenv()
#retrives the databse URL from enviorment folder
DATABASE_URL = os.getenv("DATABASE_URL")

# Wait for database to be ready (e.g. after docker compose up)
def _wait_for_db(max_attempts=30, delay=1):
    if not DATABASE_URL:
        return
    for attempt in range(max_attempts):
        try:
            e = create_engine(DATABASE_URL, pool_pre_ping=True)
            with e.connect() as conn:
                conn.execute(text("SELECT 1")).close()
            e.dispose()
            return
        except Exception:
            if attempt == max_attempts - 1:
                raise
            time.sleep(delay)

_wait_for_db()

# Initialize SQLAlchemy; pool_pre_ping checks connections before use
engine = create_engine(DATABASE_URL, pool_pre_ping=True)
#Disables autocommit,autoflosh,and binds session to database | Makes it so all commits have to be intentional
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
