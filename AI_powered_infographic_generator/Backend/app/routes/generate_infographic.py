# Import FastAPI routing and HTTP error tools
from fastapi import APIRouter, HTTPException

# Pydantic model for validating request payloads
from pydantic import BaseModel

# Standard libraries for file paths, environment management, and JSON
import os
from dotenv import load_dotenv
from openai import OpenAI
from typing import Optional
import json

# Custom function to retrieve contextually relevant info for the infographic
from app.routes.retrieve_info import retrieve_info

# Load environment variables from .env file (e.g., OPENAI_API_KEY)
load_dotenv(override=True)

# Create FastAPI router object for grouping related routes
router = APIRouter()

# Initialize OpenAI client using your API key from the environment
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)


# Function: Get the list of photo file names from the local 'photos' directory
def list_photos_local():
    """
    Returns a dictionary of all image file names in the 'photos' folder:
    {"photo_urls": ["file1.jpg", "file2.png", ...]}
    """
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))  # Current file directory
    photo_folder = os.path.join(BASE_DIR, "photos")         # Full path to photos folder

    try:
        files = os.listdir(photo_folder)                    # List files in photo folder
    except Exception as e:
        raise RuntimeError(f"Unable to list photos: {e}")   # Raise error if inaccessible

    # Filter only valid image extensions
    image_files = [
        file for file in files
        if file.lower().endswith((".png", ".jpg", ".jpeg", ".gif"))
    ]

    # Format filenames (used later in prompt as relative paths)
    photo_urls = [f"{file}" for file in image_files]

    return {"photo_urls": photo_urls}


# Function: Translate infographic JSON content to the target language using LLM
def translator(content, target_language):
    """
    Translates a JSON object (content) into a different language
    using GPT-4o and a structured translation prompt.
    """
    # Load translation prompt template
    with open("app/routes/prompts/translator.txt", "r", encoding="utf-8") as f:
        prompt_t = f.read()

    # Build the full translation prompt
    prompt = f"""
    ### Input Data: 
    JSON file: {content}
    target language: {target_language}
    {prompt_t}
    """

    # Ask GPT-4o to perform the translation
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.1,  # Low randomness for consistent translations
    )

    # Clean and parse the LLM's JSON response
    translated_results = response.choices[0].message.content
    translated_results = (
        translated_results.replace("```json", "").replace("```", "").strip()
    )
    translated_results = json.loads(translated_results)

    return translated_results


# Route: GET test endpoint to confirm the service is running
@router.get("/")
def get_infograph():
    return {"message": "infograph api working!"}


# Pydantic model: Expected input for infographic generation
class RetrieveInformationRequest(BaseModel):
    title: str                      # Infographic title
    location: str                   # Region affected by flooding
    language: str                   # Language to generate in
    floodDates: str                 # Expected flood dates
    targetAudience: Optional[str] = None      # Who the message is for
    socioEconomicInfo: Optional[str] = None   # Background info on community
    warning: Optional[str] = None             # What the danger is
    actionCall: Optional[str] = None          # What people should do


# Route: POST to generate an infographic with text + selected photo
@router.post("/generate_infographic")
def generate_infographic(request: RetrieveInformationRequest):
    """
    High-level workflow:
    1. Get available photo filenames
    2. Use GPT-4o to choose the most relevant one
    3. Retrieve structured info via retrieve_info()
    4. Generate infographic content via GPT-4o
    5. Optionally translate content
    6. Return the final content + selected photo path
    """

    # STEP 1: Retrieve photo filenames from local directory
    photo_urls = list_photos_local()

    # STEP 2: Load the prompt template that tells GPT how to choose a photo
    try:
        with open("app/routes/prompts/choose_photo.txt", "r", encoding="utf-8") as f:
            prompt_cp = f.read()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to load prompt file: {e}")

    # Format available photo URLs into a list string for the prompt
    formatted_photo_list = "".join(f"- {url}\n" for url in photo_urls["photo_urls"])

    # Create full prompt with user input and available photo list
    prompt = f"""
    ### Input Data:
    location: {request.location}
    Projected Flood Dates: {request.floodDates}
    Photo URLs list: {formatted_photo_list}
    {prompt_cp}
    """

    # Ask GPT-4o to select the best-matching photo
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.1,
    )

    # Clean up the LLM's response (remove markdown formatting)
    chosen_photo_path = response.choices[0].message.content
    chosen_photo_path = (
        chosen_photo_path.replace("```json", "").replace("```", "").strip()
    )

    # STEP 3: Retrieve additional relevant information using custom function
    try:
        result = retrieve_info(request)
        relevant_text = result.get("result", str(result)) if isinstance(result, dict) else result
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

    # STEP 4: Load the prompt that tells GPT how to generate infographic text
    try:
        with open("app/routes/prompts/generate_info.txt", "r", encoding="utf-8") as f:
            prompt_gi = f.read()
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to load prompt file: {e}")

    # Create final prompt for GPT to generate infographic content
    prompt = f"""
    ### Input Data: 
    Relevent: {relevant_text}
    Location: {request.location}
    Projected Flood Dates: {request.floodDates}
    Audience: {request.targetAudience}
    Socioeconomic Context: {request.socioEconomicInfo}
    Purpose: {request.warning}, {request.actionCall}
    {prompt_gi}
    """

    # Generate the infographic's textual content using GPT
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.1,
    )

    # Clean and parse the JSON response
    infographic_results = response.choices[0].message.content
    infographic_results = (
        infographic_results.replace("```json", "").replace("```", "").strip()
    )
    infographic_results = json.loads(infographic_results)

    # STEP 5: Attach the chosen image path to the result
    infographic_results["photo URL"] = chosen_photo_path

    # STEP 6: If user requested a different language, translate it
    if request.language.lower() != "english":
        infographic_results = translator(infographic_results, request.language)

    # Return final infographic object
    return infographic_results
