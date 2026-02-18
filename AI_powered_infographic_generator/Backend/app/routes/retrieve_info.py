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


def _retrieve_via_gpt_fallback(client: OpenAI, user_message: str) -> str:
    """Fallback when ASSISTANT_ID is not set: use a direct GPT-4o call."""
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {
                "role": "system",
                "content": "You help create flood-risk infographics. Provide concise, impactful information suitable for an infographic. Include key facts and a clear source when relevant. Return plain text, no markdown.",
            },
            {
                "role": "user",
                "content": (
                    "Please find the most impactful information for an infographic and include the source. "
                    "The following is information the community leader provides:\n\n" + user_message
                ),
            },
        ],
        temperature=0.3,
    )
    text = response.choices[0].message.content or ""
    text = text.replace("**", "")
    text = re.sub(r"【.*?】", "", text)
    text = re.sub(r"\[.*?\.txt\]", "", text)
    text = re.sub(r"\(.*?source\)", "", text)
    return text


# Main route: Retrieves assistant-generated content based on user context
@router.post("/retrieve-info")
def retrieve_info(request: RetrieveInfoRequest):
    # Combine the relevant parts of the request into a single formatted string
    user_message = (
        f"Audience: {request.targetAudience}\n"
        f"Location: {request.location}\n"
        f"Socioeconomic Context: {request.socioEconomicInfo}\n"
        f"Warning: {request.warning}\n"
        f"Action: {request.actionCall}"
    )

    api_key = os.getenv("OPENAI_API_KEY")
    assistant_id = os.getenv("ASSISTANT_ID")

    if not api_key:
        raise HTTPException(status_code=500, detail="OPENAI_API_KEY not set in .env file.")

    try:
        client = OpenAI(api_key=api_key)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error initializing OpenAI client: {e}")

    # If ASSISTANT_ID is not set, use a direct GPT-4o call so the app works with only OPENAI_API_KEY
    if not assistant_id:
        result_text = _retrieve_via_gpt_fallback(client, user_message)
        return {"result": result_text}

    # STEP 1: Start a new Assistant conversation thread
    new_thread = client.beta.threads.create()
    thread_id = new_thread.id

    combined_message = (
        "Please find the most impactful information for an infographic and include the source. "
        "The following is information the community leader provides: \n\n"
        + user_message
    )

    client.beta.threads.messages.create(
        thread_id=thread_id,
        role="user",
        content=combined_message
    )

    run = client.beta.threads.runs.create(
        thread_id=thread_id,
        assistant_id=assistant_id
    )

    max_wait = 120
    elapsed = 0
    while elapsed < max_wait:
        run_status = client.beta.threads.runs.retrieve(
            thread_id=thread_id,
            run_id=run.id
        )
        if run_status.status == "completed":
            break
        if run_status.status in ("failed", "cancelled", "expired"):
            raise HTTPException(status_code=500, detail=f"Assistant run {run_status.status}: {getattr(run_status, 'last_error', '')}")
        time.sleep(1)
        elapsed += 1
    else:
        raise HTTPException(status_code=504, detail="Assistant run timed out after 120 seconds.")

    messages = client.beta.threads.messages.list(thread_id=thread_id)

    if not messages.data:
        raise HTTPException(status_code=500, detail="No messages returned from thread.")

    last_message_obj = messages.data[0]
    last_text_block = last_message_obj.content[0].text.value

    last_text_block = last_text_block.replace("**", "")
    last_text_block = re.sub(r"【.*?】", "", last_text_block)
    last_text_block = re.sub(r"\[.*?\.txt\]", "", last_text_block)
    last_text_block = re.sub(r"\(.*?source\)", "", last_text_block)

    return {"result": last_text_block}
