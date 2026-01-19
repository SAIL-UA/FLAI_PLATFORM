#User represents users in the system, and stores basic information about user, 1-1 relationship w/ userProfile
#UserProfile Represent more personal information about each user and is linked to the user table via a forgein key(id)
from sqlalchemy import Column, Integer, String, ForeignKey, Numeric, TIMESTAMP, text
from sqlalchemy.orm import relationship
from app.database import Base

#Creates user class maps too table in database, User ID are primary keys
#id,username,email,etc are collumns inside database 
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password_hash = Column(String, nullable=False)
    created_at = Column(TIMESTAMP(timezone=True), server_default=text("now()"))
    updated_at = Column(TIMESTAMP(timezone=True), server_default=text("now()"))
#links userProfile class to user class, one to one 
    profile = relationship(
        "UserProfile", back_populates="user", uselist=False, cascade="all, delete"
    )

#Creates the userprofile class maps too table within the database, id are primary keys
#defines database table collumns 
class UserProfile(Base):
    __tablename__ = "user_profiles"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id", ondelete="CASCADE"))
    #Store personal information about user
    first_name = Column(String, nullable=True)
    last_name = Column(String, nullable=True)
    phone_number = Column(String, nullable=True)
    address = Column(String, nullable=True)
    age = Column(Integer, nullable=True)
    gender = Column(String, nullable=True)
    education_level = Column(String, nullable=True)
    employment_status = Column(String, nullable=True)
    household_composition = Column(String, nullable=True)
    income = Column(Numeric, nullable=True)
    #Tracks when profile when is created and lasted updated
    created_at = Column(TIMESTAMP(timezone=True), server_default=text("now()"))
    updated_at = Column(TIMESTAMP(timezone=True), server_default=text("now()"))
#Links the userProfile to User model
    user = relationship("User", back_populates="profile")
