#This file loads database connection fron .env file, creates database engine for interaction w/ database
# creates a session factory for managing database session, defines base class for creating database models
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv
#Loads enviorment variables from .env file
load_dotenv()
#retrives the databse URL from enviorment folder
DATABASE_URL = os.getenv("DATABASE_URL")

# Initialize SQLAlchemy, SQLAlchamey is used for interactions with database
engine = create_engine(DATABASE_URL)
#Disables autocommit,autoflosh,and binds session to database | Makes it so all commits have to be intentional
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()
