# Import dependencies
from dotenv import load_dotenv
import os
from openai import OpenAI
import re

# Load environment variables
load_dotenv()

# Configure OpenAI API key
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if OPENAI_API_KEY is None:
    raise ValueError("OPENAI_API_KEY environment variable is not set.")

# Initialize OpenAI client
client = OpenAI(api_key=OPENAI_API_KEY)

# Declare input and output file paths
INPUT_DIR = "./scraped_comments"
OUTPUT_FILE = "analyzed_posts.txt"

# Clear output file
print("Clearing output file...")
with open(OUTPUT_FILE, "w") as out_file:
    out_file.write("")
print("Complete.\n")


def get_post_id(filename):
    """
    Extracts the post ID from the filename

    Args: 
        filename (str): The name of the file from which to extract the post ID.
                        Assumes the filename is in the format "{i} - {post_id}.txt"

    Returns:
        str: The extracted post ID
    """

    match = re.match(r"\d+\s*-\s*(.+)\.txt", filename)
    return match.group(1) if match else filename.replace(".txt", "")


def summarize_comments(id, text):
    """
    Analyzes comments from each post using OpenAI's GPT model and save results to a file

    Args: 
        text (str): The text to be analyzed by the OpenAI model.
        post_id (str): The ID of the post being analyzed.

    Returns:
        str: The response from the OpenAI model containing the analysis of the comments.
    """
    
    # Declare prompt for OpenAI model
    prompt = (
        f"Extract any relevant information related to flood events from the following user comments. "
        f"Specifically look for information related to:\n"
        f"1. Flood preparation (e.g. how people prepare for a flood)\n"
        f"2. Flood survival (e.g. what people do during a flood)\n"
        f"3. Post-flood recovery (e.g. dealing with damage, cleanup, or insurance after a flood)\n\n"
        f"If none of these are mentioned or relevant, respond with '{id} no relevant information'. "
        f"Otherwise, write a comprehensive 3-5 sentence summary of what the user shared in relation to those categories.\n\n"

        f"Analysis Input:\n"
        f"Comments: \n{text}\n\n" # Adjust character limit as needed for testing / production use
    )

    try:
        # Input into OpenAI model
        response = client.chat.completions.create(
            # Change model as needed for testing / production use
            model = 'gpt-3.5-turbo', # gpt-3.5-turbo cheaper + faster than gpt-4o and good for shorter texts and quick summaries
            messages = [
                {"role": "system", "content": "You are a helpful assistant extracting flood-related insights from user comments."},
                {"role": "user", "content": prompt}
            ],
            temperature = 0.3, # Slight randomness - good for structured but natural responses
            # max_tokens = 300 # Adjust max tokens as needed for testing / production use
        )
        return response.choices[0].message.content.strip() # Return response content

    # Hanlde errors
    except Exception as e:
        print(f"Error analyzing comments for post {id}: {e}")
        return f"{id} error: {e}"


def write_summarization_to_file():
    """
    Writes the analysis results to a file
    Args:
        summarization (str): The summarization results to be written to the file.
    """

    # Check to see if input directory exists
    if not os.path.exists(INPUT_DIR):
        raise FileNotFoundError(f"Input directory '{INPUT_DIR}' does not exist. Please scrape comments first.")
    
    # Open output file in append mode
    with open(OUTPUT_FILE, "a") as out_file:
        # Loop over scraped comments
        for filename in os.listdir(INPUT_DIR):
            if filename.endswith(".txt"):
                # Combine into file path to open and read
                post_id = get_post_id(filename)
                file_path = os.path.join(INPUT_DIR, filename)

                # Read and analyze comments
                summarization_res = ""
                with open(file_path, "r", encoding="utf-8") as f:
                    text = f.read()
                    print(f"Analyzing post: {post_id}\n")
                    summarization_res = summarize_comments(post_id, text)

                # Write results to output file
                if 'no relevant information' in summarization_res.lower():
                    out_file.write(f"{post_id}: No relevant information.\n\n")
                else:
                    out_file.write(f"{post_id} Summarization: {summarization_res}\n\n")


def main():
    """
    Main function to run the summarization of comments
    """

    print("Summarizing comments from scraped posts...\n")
    write_summarization_to_file()
    print("Complete.\n")


if __name__ == "__main__":
    """
    If not imported as module, run main function
    """
    main()