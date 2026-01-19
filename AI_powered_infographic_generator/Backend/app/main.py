#This file sets up FastAPI, configures CORS for frontend-Backend communication
#Registers API routes& Defines a root endpoint
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine, Base
from app.routes import auth, users, retrieve_info, generate_infographic
#Create instance of FAST API, handles request and routes them
app = FastAPI()

# Adds CORS middleware too application 
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Create database tables (ensure they exist)
Base.metadata.create_all(bind=engine)

# Register Routers
app.include_router(auth.router, prefix="/auth", tags=["Auth"])
app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(retrieve_info.router, prefix="/api", tags=["Retrieve Info"])
app.include_router(
    generate_infographic.router, prefix="/api", tags=["generate_infographic"]
)

#Defines root endpoint and returns a simple welcome message to confirm API is running
@app.get("/")
def home():
    return {"message": "Welcome to Flood_Story API"}
