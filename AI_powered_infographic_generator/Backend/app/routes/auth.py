from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.models import User, UserProfile
from app.schemas import UserCreate, UserResponse, LoginRequest, UserProfileUpdate
from app.security import (
    hash_password,
    verify_password,
    create_access_token,
    get_current_user,
)

# Import timedelta to set token expiration time
from datetime import timedelta

# Create a new router object for grouping related endpoints
router = APIRouter()

# Dependency that provides a database session and ensures it's closed after the request
def get_db():
    db = SessionLocal()  # Create a new DB session
    try:
        yield db          # Yield the session for use
    finally:
        db.close()        # Close the session when done


# Route: Register a new user
@router.post("/register", response_model=UserResponse)
def register_user(user: UserCreate, db: Session = Depends(get_db)):
    # Check if the username or email already exists in the database
    existing_user = (
        db.query(User)
        .filter((User.email == user.email) | (User.username == user.username))
        .first()
    )
    if existing_user:
        # If the user exists, raise an error
        raise HTTPException(status_code=400, detail="Username or Email already exists")

    # Hash the user's password securely
    hashed_password = hash_password(user.password)

    # Create a new User object
    new_user = User(
        username=user.username,
        email=user.email,
        password_hash=hashed_password
    )

    # Add and save the new user to the database
    db.add(new_user)
    db.commit()
    db.refresh(new_user)  # Refresh to get the generated ID and updated fields

    # Return the newly created user
    return new_user


# Route: Log in a user and return a JWT token
@router.post("/login")
def login_user(login_data: LoginRequest, db: Session = Depends(get_db)):
    # Retrieve user by email
    user = db.query(User).filter(User.email == login_data.email).first()

    # Verify user exists and password is correct
    if not user or not verify_password(login_data.password, user.password_hash):
        raise HTTPException(status_code=400, detail="Invalid email or password")

    # Create a JWT access token with 30-minute expiration
    access_token = create_access_token(
        {"sub": user.email}, expires_delta=timedelta(minutes=30)
    )

    # Attempt to fetch user profile information (serialize to dict to avoid ORM/JSON issues)
    user_profile = db.query(UserProfile).filter(UserProfile.user_id == user.id).first()
    profile_data = None
    if user_profile:
        profile_data = {
            "id": user_profile.id,
            "user_id": user_profile.user_id,
            "first_name": user_profile.first_name,
            "last_name": user_profile.last_name,
            "phone_number": user_profile.phone_number,
            "address": user_profile.address,
            "age": user_profile.age,
            "gender": user_profile.gender,
            "education_level": user_profile.education_level,
            "employment_status": user_profile.employment_status,
            "household_composition": user_profile.household_composition,
            "income": float(user_profile.income) if user_profile.income is not None else None,
        }

    user_data = {
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "profile": profile_data,
    }

    return {"access_token": access_token, "token_type": "bearer", "user": user_data}


# Route: Get current logged-in user's profile
@router.get("/me")
def get_user_profile(
    current_user: User = Depends(get_current_user),  # Inject authenticated user
    db: Session = Depends(get_db)                    # Inject database session
):
    # Query for the profile associated with the authenticated user
    user_profile = (
        db.query(UserProfile).filter(UserProfile.user_id == current_user.id).first()
    )

    # Return the user and profile info
    return {
        "id": current_user.id,
        "username": current_user.username,
        "email": current_user.email,
        "profile": user_profile if user_profile else None,  # Return None if no profile
    }


# Route: Update or create the current user's profile
@router.put("/update-profile", response_model=UserResponse)
def update_user_profile(
    user_update: UserProfileUpdate,                 # Data from request body
    db: Session = Depends(get_db),                  # Inject database session
    current_user: User = Depends(get_current_user), # Inject authenticated user
):
    # Try to find an existing profile for the user
    user_profile = (
        db.query(UserProfile).filter(UserProfile.user_id == current_user.id).first()
    )

    # If not found, create a new profile and associate with current user
    if not user_profile:
        user_profile = UserProfile(user_id=current_user.id)
        db.add(user_profile)

    # Update fields that were included in the request
    for key, value in user_update.dict(exclude_unset=True).items():
        setattr(user_profile, key, value)  # Dynamically set each field

    # Commit and refresh the updated profile
    db.commit()
    db.refresh(user_profile)

    # Return the user (not the profile), assuming response_model formats it accordingly
    return current_user
