from fastapi import APIRouter, HTTPException
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables from .env (e.g., OpenAI API key)
load_dotenv(override=True)

# Create a new API router for photo-related endpoints
router = APIRouter()

# 1. Mount the static folder so photos can be served at /photos/<filename>
current_dir = os.path.dirname(os.path.abspath(__file__))  # Get current file directory
photos_dir = os.path.join(current_dir, "photos")  # Path to the photos folder

# Mount /photos route to serve static image files from the local directory
router.mount("/photos", StaticFiles(directory=photos_dir), name="photos")


# 2. Define a GET route to list all available image files
@router.get("/list-photos")
def list_photos():
    """Lists available image file URLs from the 'photos' directory."""
    photo_folder = "photos"  # Relative path to photos folder

    try:
        # Attempt to read all file names from the directory
        files = os.listdir(photo_folder)
    except Exception as e:
        # Return 500 error if the folder can't be read
        raise HTTPException(status_code=500, detail=f"Unable to list photos: {e}")

    # Filter only valid image files
    image_files = [
        file
        for file in files
        if file.lower().endswith((".png", ".jpg", ".jpeg", ".gif"))  # Common formats
    ]

    # Format image URLs to be accessible via /photos/
    photo_urls = [f"/photos/{file}" for file in image_files]

    return {"photo_urls": photo_urls}


# Define a request model for selecting a photo using LLM
class ChoosePhotoRequest(BaseModel):
    location: str                   # Location where flooding may occur
    projected_flood_dates: str     # Dates of projected flooding
    photo_urls: list[str]          # List of photo URLs available for selection


# 3. Define a POST route that uses LLM to choose the most relevant photo
@router.post("/choose-photo")
def choose_photo(request: ChoosePhotoRequest):
    """
    Uses GPT-4o to choose the most contextually appropriate photo
    from a list based on location and flood date input.
    """

    # Try to load the prompt template from the prompts folder
    try:
        with open("./prompts/choose_photo.txt", "r", encoding="utf-8") as f:
            prompt_cf = f.read()
    except Exception as e:
        # If prompt file loading fails, return a server error
        raise HTTPException(status_code=500, detail=f"Failed to load prompt file: {e}")

    # Format the list of photo URLs for inclusion in the prompt
    formatted_photo_list = "".join(f"- {url}\n" for url in request.photo_urls)

    # Build the full prompt that includes user input + prompt template
    prompt = f"""
    ### Input Data:
    Location: {request.location}
    Projected Flood Dates: {request.projected_flood_dates}
    Photo URLs list: 
    {formatted_photo_list}
    {prompt_cf}
    """

    # Initialize OpenAI client using the API key from environment
    api_key = os.getenv("OPENAI_API_KEY")
    client = OpenAI(api_key)

    # Send the prompt to GPT-4o and get a completion response
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.1,  # Low temperature for consistent output
    )

    # Extract the content (chosen photo URL) from the response
    chosen_photo_path = response.choices[0].message.content

    # Clean up any markdown formatting if present (e.g., ```json blocks)
    chosen_photo_path = (
        chosen_photo_path.replace("```json", "").replace("```", "").strip()
    )

    # Validate that the chosen photo is in the provided list
    if chosen_photo_path not in request.photo_urls:
        raise HTTPException(
            status_code=400, detail="LLM returned an invalid photo URL."
        )

    # Return the selected photo URL to the client
    return {"photo_url": chosen_photo_path}
