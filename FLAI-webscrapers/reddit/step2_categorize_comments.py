# Import dependencies
from dotenv import load_dotenv
import os
from openai import (
    OpenAI,
    AuthenticationError, 
    RateLimitError, 
    APIConnectionError, 
    BadRequestError,
    APIError
)
import re
import json
import time

# Load environment variables
load_dotenv()

# --- Configure OpenAI client ---
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if OPENAI_API_KEY is None:
    raise ValueError("OPENAI_API_KEY environment variable is not set in .env file.")
client = OpenAI(api_key=OPENAI_API_KEY)
# ----------------------------------------

# --- Declare file paths and constants ---
INPUT_FILE = "thematic_results_RELEVANT.jsonl" # <-- Reads the output of Step 1
OUTPUT_FILE = "thematic_results_CATEGORIZED.jsonl" # <-- This is the FINAL data
MODEL_TO_USE = "gpt-3.5-turbo" 

# Clear output file
print("Clearing output file...")
with open(OUTPUT_FILE, "w") as out_file:
    out_file.write("")  # Clear the file
print("Complete.\n")


def analyze_comment(post_id, post_title, comment_text):
    """
    Analyzes a SINGLE RELEVANT comment and categorizes it into Themes 1-7.
    """
    
    # This is your Themes 1-7 prompt.
    prompt = """
    You are an expert social science researcher. Your task is to categorize the provided user comment, which has already been identified as RELEVANT to flood risk. You must assign it to the single, most dominant theme from the 7 themes below.

    Theme Definitions:

    Theme 1: Trust and Credibility of Information
    Description: Captures comments expressing trust, mistrust, belief, or skepticism in the source of information. Includes opinions on the reliability, bias, history, or perceived competence of official agencies (like FEMA, NWS), local government, or news media.
    Examples: "I don't trust the city's alerts," "FEMA is always late," "The local news is the only source I believe," "That official map looks wrong."

    Theme 2: Information Quality (Timeliness & Accuracy)
    Description: Captures comments assessing the quality of the information itself, separate from the source. Focuses on whether the data is timely, up-to-date, late, old, accurate, inaccurate, or helpful.
    Examples: "This warning came 3 hours too late," "The alert said 'minor flooding' but my street is a river," "Finally, an accurate map!"

    Theme 3: Clarity and Understandability
    Description: Captures comments related to the comprehension of a message. This includes confusion over technical jargon, complex terms, or message format, as well as praise for clear, simple language or visualizations.
    Examples: "What does '100-year flood' even mean?", "The alert was just a wall of text, I didn't understand," "They need to use plain English," "That visual was super clear."

    Theme 4: Unmet Information Needs of Pre-flood (Preparedness & Response)
    Description: Captures comments asking for information before the flood hits. Relates to preparedness, evacuation zones, routes, sandbag locations, shelter plans, and property protection.
    Examples: "Where are the evacuation routes?", "Is my specific street going to flood?", "I can't find a list of open shelters," "What do I do with my pets?"

    Theme 5: Unmet Information Needs of During-flood (Emergence)
    Description: Captures comments asking for information during the active flood. Includes urgent requests for real-time situational awareness, immediate safety instructions, road closures, current water levels, and emergency rescue.
    Examples: "Which roads are closed _right now_?", "The official map hasn't updated in 3 hours, is my area safe?", "I am trapped at "the specific location", where is the nearest rescue boat?", "Is the shelter at the high school still open?", "Water is rising fast, what do I do?"


    Theme 6: Unmet Information Needs of Post-Flood (Recovery)
    Description: Captures comments asking for information after the flood. Focuses on recovery, aid, FEMA applications, insurance claims, debris removal, and water safety.
    Examples: "How do I apply for FEMA aid?", "When will debris pickup start?", "Is my water safe to drink?", "Looking for info on insurance claims."

    Theme 7: Reported Behavior and Decision-Making
    Description: Captures comments where users state a decision or action they took (or are about to take) as a result of the information they received (or didn't receive).
    Examples: "The warning was confusing, so I just stayed put," "I evacuated because I saw my neighbor's post," "I'm not leaving, I don't trust their forecast."

    Instructions:
    You will be given a user comment and its post title. You must respond with a JSON object containing two keys: 
    1. "reasoning": A 1-2 sentence chain-of-thought analysis explaining why the comment fits a specific theme.
    2. "theme_id": The single, most dominant theme number (1-7).

    Example of your output format:
    {{
    "reasoning": "The comment expresses clear mistrust in the perceived competence of a government official (local government) regarding flood-related decisions and funding. This directly aligns with the definition of Theme 1.",
    "theme_id": 1
    }}

    ## Post Title:
    {post_title}

    ## User Comment:
    {comment}
    """
    
    final_prompt = prompt.format(post_title=post_title, comment=comment_text) 

    try:
        response = client.chat.completions.create(
            model=MODEL_TO_USE, 
            response_format={"type": "json_object"}, 
            messages=[
                {"role": "system", "content": "You are a helpful assistant that only responds in valid JSON according to the instructions."},
                {"role": "user", "content": final_prompt}
            ],
            temperature=0.1 
        )
        
        content = response.choices[0].message.content
        result_json = json.loads(content) 
        
        if 'reasoning' not in result_json or 'theme_id' not in result_json:
            raise ValueError(f"Model returned invalid JSON structure: {content}")
        
        # Format output to match your requested format
        final_output = {
            "theme_id": result_json['theme_id'],
            "post_id": post_id,
            "post_title": post_title,
            "comments": comment_text,
            "theme_reason": result_json['reasoning']
        }
        return final_output

    except (AuthenticationError, RateLimitError, APIConnectionError, BadRequestError, APIError) as e:
        print(f"API Error for comment in {post_id}: {type(e).__name__}")
        return {
            "theme_id": -1,
            "post_id": post_id,
            "post_title": post_title,
            "comments": comment_text,
            "theme_reason": f"ERROR_API_{type(e).__name__}"
        }
    except json.JSONDecodeError as e:
        print(f"JSONDecodeError for {post_id}: {e}\nModel Output was: {content}")
        return {
            "theme_id": -1,
            "post_id": post_id,
            "post_title": post_title,
            "comments": comment_text,
            "theme_reason": "ERROR_JSON_DECODE"
        }
    except Exception as e:
        print(f"Error analyzing comment for {post_id}: {e}")
        return {
            "theme_id": -1,
            "post_id": post_id,
            "post_title": post_title,
            "comments": comment_text,
            "theme_reason": "ERROR_GENERAL"
        }


def process_relevant_comments():
    """
    Reads the RELEVANT comments file and runs categorization on each one.
    """

    if not os.path.exists(INPUT_FILE):
        raise FileNotFoundError(f"Input file '{INPUT_FILE}' does not exist. Run step 1 first.")
    
    total_comments_analyzed = 0
    
    # Read all relevant comments into memory
    lines = []
    try:
        with open(INPUT_FILE, "r", encoding="utf-8") as f:
            for line in f:
                lines.append(json.loads(line))
        print(f"Loaded {len(lines)} relevant comments to categorize.")
    except Exception as e:
        print(f"Error reading {INPUT_FILE}: {e}")
        return

    # Now, process them one by one
    with open(OUTPUT_FILE, "a") as out_file:
        for item in lines:
            post_id = item.get('post_id')
            post_title = item.get('post_title')
            comment_text = item.get('comment')
            
            if not all([post_id, post_title, comment_text]):
                print(f"Skipping malformed line: {item}")
                continue
                
            # This function now returns the final categorized format
            analysis_result = analyze_comment(post_id, post_title, comment_text)
            
            json.dump(analysis_result, out_file)
            out_file.write('\n')
            total_comments_analyzed += 1
            
            time.sleep(0.1) # 100ms between calls

    print(f"Complete. Total comments categorized: {total_comments_analyzed}")


def main():
    """
    Main function to run the thematic analysis of comments.
    """
    print(f"Starting thematic categorization using OpenAI ({MODEL_TO_USE})...\n")
    start_time = time.time()
    process_relevant_comments()
    end_time = time.time()
    print(f"Analysis complete. Results saved to {OUTPUT_FILE}")
    print(f"Total time taken: {end_time - start_time:.2f} seconds\n")


if __name__ == "__main__":
    main()