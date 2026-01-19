# Import FastAPI tools for creating API routes and error handling
from fastapi import APIRouter, HTTPException

# Standard Python libraries
import os         # For environment variables
import time       # For polling/waiting
import re         # For optional cleanup using regular expressions

# For loading environment variables from .env
from dotenv import load_dotenv

# OpenAI SDK for interacting with assistants and threads
from openai import OpenAI

# For request data validation
from pydantic import BaseModel
from typing import Optional

# Load environment variables (e.g., OPENAI_API_KEY, ASSISTANT_ID)
load_dotenv(override=True)

# Create a router object for this group of endpoints
router = APIRouter()


# Define expected request body for the /retrieve-info endpoint
class RetrieveInfoRequest(BaseModel):
    title: str                    # Title of the infographic
    location: str                 # Geographic location affected
    language: str                 # Target language for the content
    floodDates: str              # Projected flood dates
    targetAudience: Optional[str] = None         # Who it's for
    socioEconomicInfo: Optional[str] = None      # Background info about the community
    warning: Optional[str] = None                # What the risk is
    actionCall: Optional[str] = None             # What action should be taken


# Main route: Retrieves assistant-generated content based on user context
@router.post("/retrieve-info")
def retrieve_info(request: RetrieveInfoRequest):
    # Combine the relevant parts of the request into a single formatted string
    user_message = (
        f"Audience: {request.targetAudience}\n"
        f"Location: {request.location}\n"
        f"Warning: {request.warning}\n"
        f"Action: {request.actionCall}"
    )

    # Load API credentials from environment
    api_key = os.getenv("OPENAI_API_KEY")
    assistant_id = os.getenv("ASSISTANT_ID")

    # Validate that environment variables are set
    if not api_key:
        raise HTTPException(status_code=500, detail="OPENAI_API_KEY not set in .env file.")
    if not assistant_id:
        raise HTTPException(status_code=500, detail="ASSISTANT_ID not set in .env file.")

    # Initialize the OpenAI client with your API key
    try:
        client = OpenAI(api_key=api_key)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error initializing OpenAI client: {e}")

    # STEP 1: Start a new Assistant conversation thread
    new_thread = client.beta.threads.create()
    thread_id = new_thread.id  # Save thread ID to use later

    # STEP 2: Create a complete prompt that includes context and user input
    combined_message = (
        "Please find the most impactful information for an infographic and include the source. "
        "The following is information the community leader provides: \n\n"
        + user_message
    )

    # STEP 3: Add the message to the thread, marking it as a user message
    client.beta.threads.messages.create(
        thread_id=thread_id,
        role="user",
        content=combined_message
    )

    # STEP 4: Start a run using the assistant (i.e., invoke assistant behavior)
    run = client.beta.threads.runs.create(
        thread_id=thread_id,
        assistant_id=assistant_id
    )

    # STEP 5: Poll the run until it finishes
    while True:
        run_status = client.beta.threads.runs.retrieve(
            thread_id=thread_id,
            run_id=run.id
        )
        if run_status.status == "completed":
            break  # Exit loop once the assistant has finished processing
        time.sleep(1)  # Wait 1 second between checks to avoid rate limits

    # STEP 6: Retrieve the assistant's response messages from the thread
    messages = client.beta.threads.messages.list(thread_id=thread_id)

    # Handle edge case: no messages were returned
    if not messages.data:
        raise HTTPException(status_code=500, detail="No messages returned from thread.")

    # Assume the first message is the most recent (assistant's reply)
    last_message_obj = messages.data[0]

    # Extract the main text content from the assistant's message
    last_text_block = last_message_obj.content[0].text.value

    # STEP 7: (Optional) Clean up text formatting with regex
    last_text_block = last_text_block.replace("**", "")  # Remove bold markers
    last_text_block = re.sub(r"【.*?】", "", last_text_block)  # Remove special brackets
    last_text_block = re.sub(r"\[.*?\.txt\]", "", last_text_block)  # Remove links to txt files
    last_text_block = re.sub(r"\(.*?source\)", "", last_text_block)  # Remove "(source)" markers

    # Return the cleaned assistant-generated result
    return {"result": last_text_block}
