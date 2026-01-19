# Import FastAPI's APIRouter for grouping related API endpoints
from fastapi import APIRouter

# Create a router instance to define a group of related routes (e.g., user-related)
router = APIRouter()


# Define a simple GET endpoint at the root of this router (i.e., "/")
@router.get("/")
def get_users():
    """
    Health check or placeholder endpoint for the 'users' route group.
    Returns a simple JSON message indicating the route is operational.
    """
    return {"message": "Users endpoint working!"}
