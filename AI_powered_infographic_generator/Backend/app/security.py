#This file hanles security related functions, like Passwrd hashing, User Auth, Database dependency, etc.
from datetime import datetime, timedelta
from jose import JWTError, jwt
from passlib.context import CryptContext
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session
import os
from dotenv import load_dotenv
from app.database import SessionLocal
from app.models import User
#Loads enviorment variables
load_dotenv()

# Secret key for JSON web token(JWT)
#Retrive secret key from the .env file, JWT encoded using sha-256 algorithm
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

# Password hashing
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

#Opens a database seesion and closes it after use, for dependency injection
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Get user from token, returns user object, expects database session and token
def get_current_user(
    token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)
):
    """
    Obtiene el usuario autenticado a partir del token JWT.
    """
    #Handling for unauthorized users
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    #Decodes JWT token and extracts users email
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        if email is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception
#Gets user from database using email, returns user object
    user = db.query(User).filter(User.email == email).first()
    if user is None:
        raise credentials_exception

    return user


# Password validation
def hash_password(password: str):
    """Hash password using bcrypt"""
    return pwd_context.hash(password)

#Verify plain password agaisnt the hashed password
def verify_password(plain_password, hashed_password):
    """Verify provided password against hashed password"""
    return pwd_context.verify(plain_password, hashed_password)


# Creating a JWT token
def create_access_token(data: dict, expires_delta: timedelta = None):
    """Create JWT token"""
    to_encode = data.copy()
    expire = datetime.utcnow() + (
        expires_delta or timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
