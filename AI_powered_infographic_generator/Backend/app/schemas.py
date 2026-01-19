#This file defines pydantic schemas for validating and serializing data within the applicaton
from pydantic import BaseModel, EmailStr
from typing import Optional

#Defines the schema for creating a new user, Requiring string username, email,password string
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

#defines schema for returning user data in API responses
class UserResponse(BaseModel):
    id: int
    username: str
    email: EmailStr

    class Config:
        from_attributes = True

#Defines schema for user login requests
class LoginRequest(BaseModel):
    email: EmailStr
    password: str

#Defines schema for auth tokens
class Token(BaseModel):
    access_token: str
    token_type: str

#defines schema for updating a users profile
class UserProfileUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    phone_number: Optional[str] = None
    address: Optional[str] = None
    age: Optional[int] = None
    gender: Optional[str] = None
    education_level: Optional[str] = None
    employment_status: Optional[str] = None
    household_composition: Optional[str] = None
    income: Optional[float] = None

    class Config:
        from_attributes = True

#Defines schema for returning user profile data in API Responses
class UserProfileResponse(BaseModel):
    id: int
    user_id: int
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    phone_number: Optional[str] = None
    address: Optional[str] = None
    age: Optional[int] = None
    gender: Optional[str] = None
    education_level: Optional[str] = None
    employment_status: Optional[str] = None
    household_composition: Optional[str] = None
    income: Optional[float] = None

    class Config:
        from_attributes = True
