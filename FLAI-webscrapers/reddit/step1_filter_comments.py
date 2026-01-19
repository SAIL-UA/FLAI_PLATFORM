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
INPUT_DIR = "./scraped_comments"
OUTPUT_FILE = "thematic_results_RELEVANT.jsonl" # New intermediate file
MODEL_TO_USE = "gpt-3.5-turbo"

# Clear output file
print("Clearing output file...")
with open(OUTPUT_FILE, "w") as out_file:
    out_file.write("")  # Clear the file
print("Complete.\n")


def get_post_id(filename):
    """
    Extracts the post ID from the filename
    """
    match = re.match(r"\d+\s*-\s*(.+)\.json", filename)
    return match.group(1) if match else filename.replace(".json", "")


def check_relevance(post_id, post_title, comment_text):
    """
    Analyzes a SINGLE comment using OpenAI to check if it's RELEVANT.
    """
    
    # This is the new prompt from your mentor
    prompt = """
    You are a data-filtering assistant. Your task is to determine if a user comment is 'RELEVANT' or 'IRRELEVANT' based on strict criteria.
    You must respond with a JSON object containing two keys: "relevance" and "reasoning".

    ## CRITERIA

    **1. RELEVANT Comments:**
    A comment is 'RELEVANT' if it discusses one or more of the following topics:
    * **Personal flood experiences:** Mentions of being in a flood, property damage, or evacuation.
    * **Information needs:** Asks for or complains about a lack of information (e.g., "where are the shelters?", "road closures").
    * **Trust in information:** Expresses trust or mistrust in official sources (e.g., "FEMA," "local news," "weather alerts").
    * **Flood preparedness:** Discusses actions taken before a flood (e.g., "sandbags," "evacuation plan").
    * **Flood recovery:** Discusses actions after a flood (e.g., "insurance," "FEMA aid").
    * **Opinions on flood risk:** Discusses local flood risk, government response, or infrastructure (e.g., "drains," "city council").
    
    **2. IRRELEVANT Comments:**
    A comment is 'IRRELEVANT' if it is:
    * **Spam or advertising.**
    * **Off-topic:** Discusses topics completely unrelated to floods, weather, or the original post (e.g., politics in a general sense, sports, memes).
    * **Low-value:** Simple, content-free expressions (e.g., "lol," "this," "wow," "praying for you 🙏") with no other context.
    * **Bot messages:** Repetitive, automated replies.
    * **Broken text:** Unintelligible or non-English comments.

    ## Instructions:
    1.  Read the post title and user comment for context.
    2.  Decide if the comment is 'RELEVANT' or 'IRRELEVANT' based *only* on the criteria.
    3.  Provide your decision in the "relevance" key.
    4.  Provide a 1-sentence justification in the "reasoning" key.

    ## Example Output:
    {{
    "relevance": "RELEVANT",
    "reasoning": "The comment discusses not trusting official alerts, which matches the 'Trust in information' criterion."
    }}

    ## Data to Analyze:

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
        
        if 'relevance' not in result_json:
            raise ValueError(f"Model returned invalid JSON structure: {content}")
        
        # Return the relevance status
        return result_json.get('relevance')

    except Exception as e:
        print(f"Error checking relevance for comment in {post_id}: {e}")
        return "ERROR"


def process_comment_files():
    """
    Reads each JSON file, filters each comment for relevance,
    and saves only the RELEVANT comments to a new file.
    """

    if not os.path.exists(INPUT_DIR):
        raise FileNotFoundError(f"Input directory '{INPUT_DIR}' does not exist.")
    
    total_comments_scanned = 0
    relevant_comments_saved = 0
    
    with open(OUTPUT_FILE, "a") as out_file:
        
        for filename in os.listdir(INPUT_DIR):
            if filename.endswith(".json"):
                file_path = os.path.join(INPUT_DIR, filename)
                print(f"--- Processing file: {filename} ---")
                
                try:
                    with open(file_path, "r", encoding="utf-8") as f:
                        data = json.load(f) # Parse the JSON
                    
                    post_id = data.get('post_id', get_post_id(filename))
                    post_title = data.get('post_title', 'Title Not Found') 
                    comments_to_analyze = data.get('comments', [])
                    
                    if not isinstance(comments_to_analyze, list):
                        print(f"  Warning: 'comments' in {filename} is not a list. Skipping.")
                        continue

                except json.JSONDecodeError as e:
                    print(f"  Error: Could not read {filename}. Not valid JSON. Skipping.")
                    continue
                except Exception as e:
                    print(f"  Error processing {filename}: {e}. Skipping.")
                    continue

                if not comments_to_analyze:
                    print(f"  No 'comments' list found or empty in {filename}. Skipping.")
                    continue

                for comment_text in comments_to_analyze:
                    total_comments_scanned += 1
                    
                    if not comment_text or not comment_text.strip() or comment_text.strip() == "[deleted]":
                        continue
                    
                    # This is the filtering step
                    relevance_status = check_relevance(post_id, post_title, comment_text)
                    
                    # Only save RELEVANT comments
                    if relevance_status == "RELEVANT":
                        # We save the original, unprocessed comment data to a new file
                        # for the next script to use.
                        output_data = {
                            "post_id": post_id,
                            "post_title": post_title,
                            "comment": comment_text
                        }
                        json.dump(output_data, out_file)
                        out_file.write('\n')
                        relevant_comments_saved += 1
                    
                    time.sleep(0.1) # 100ms between calls to avoid rate limit

                print(f"  Scanned {len(comments_to_analyze)} comments from {filename}.\n")

    print(f"Complete. Scanned {total_comments_scanned} total comments.")
    print(f"Saved {relevant_comments_saved} RELEVANT comments to {OUTPUT_FILE}")


def main():
    """
    Main function to run the filtering of comments.
    """
    print(f"Starting comment filtering using OpenAI ({MODEL_TO_USE})...\n")
    start_time = time.time()
    process_comment_files()
    end_time = time.time()
    print(f"Filtering complete. Results saved to {OUTPUT_FILE}")
    print(f"Total time taken: {end_time - start_time:.2f} seconds\n")


if __name__ == "__main__":
    main()