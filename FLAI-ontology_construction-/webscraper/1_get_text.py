import os
import json
import re
import requests
from bs4 import BeautifulSoup

# Common headers to mimic a typical browser request.
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/115.0 Safari/537.36"
}

def safe_filename(title):
    """
    Remove or replace characters in the title that are invalid for filenames.
    """
    safe_title = re.sub(r'[\\/*?:"<>|]', "", title)
    return safe_title.strip()

def preprocess_json_file(json_file_path, output_dir, timeout=6):
    """
    Process one JSON file containing search results.
    For each item, fetch the content from the link and store the text in output_dir.
    
    Parameters:
      json_file_path (str): Path to the JSON file containing search results.
      output_dir (str): Directory to store the preprocessed text files.
      timeout (int/float): Maximum seconds to wait for a response.
    """
    # Open JSON file and load data
    with open(json_file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    # For each item, fetch the content from the link and store the text in output_dir
    for item in data:
        title = item.get("title")
        link = item.get("link")

        # Skip if title or link is missing
        if not title or not link:
            print("Skipping an item due to missing 'title' or 'link'.")
            continue

        # Skip URLs that are PDFs
        if '.pdf' in link.lower():
            print(f"Skipping PDF link: {link}.")
            continue

        # Create a safe filename for output
        filename = safe_filename(title) + '.json'
        file_path = os.path.join(output_dir, filename)

        # Try to get the content from the link
        try:
            response = requests.get(link, headers=HEADERS, timeout=timeout)
            response.raise_for_status()
        # If timeout, print error and continue
        except requests.Timeout:
            print(f"Timeout after {timeout} seconds for URL {link} (title: '{title}').")
            continue
        # If other error, print error and continue
        except requests.RequestException as e:
            print(f"Failed to retrieve URL {link} for title '{title}': {e}.")
            continue

        # Parse the HTML content and get all text
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Remove unwanted tags
        for tag in soup.find_all(['header', 'nav', 'script', 'style']):
            tag.decompose()
            
        text_data = soup.get_text(separator='\n', strip=True)

        # Create the output JSON structure
        output_data = {
            "link": link,
            "raw_text": text_data
        }

        # Try to write the JSON to a file
        try:
            with open(file_path, 'w', encoding='utf-8') as file:
                json.dump(output_data, file, ensure_ascii=False, indent=2)
            print(f"Saved content for '{title}' to {file_path}.")
        # If other error, print error and continue
        except IOError as e:
            print(f"Failed to write to file {file_path}: {e}.\n\n")


def main():
    # Input folder containing JSON files for each year's search results.
    input_dir = 'links'
    # Base output folder.
    base_output_dir = '../data/scraped'
    if not os.path.exists(base_output_dir):
        os.makedirs(base_output_dir)

    # Process each JSON file in the input directory.
    for filename in os.listdir(input_dir):
        if filename.lower().endswith('.json'):
            json_file_path = os.path.join(input_dir, filename)
            # Create a subfolder named after the JSON file (without extension).
            json_name = os.path.splitext(filename)[0]
            output_dir = os.path.join(base_output_dir, json_name)
            if not os.path.exists(output_dir):
                os.makedirs(output_dir)

            print(f"\nProcessing file: {json_file_path}")
            preprocess_json_file(json_file_path, output_dir)
            print(f"Complete.\n")


if __name__ == '__main__':
    main()
