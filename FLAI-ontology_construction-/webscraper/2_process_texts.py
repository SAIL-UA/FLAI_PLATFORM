import os
import time
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Initialize the OpenAI client.
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def process_text_with_openai(text: str) -> str:
    """
    Sends the provided text to the OpenAI API with a prompt to filter for historical floods.
    
    Args:
        text (str): The input text to process.
    
    Returns:
        str: The processed text from the OpenAI API response.
    """
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system",
                 "content": "You are helpful assistant that given a subject, reads in long string and removes any text that isnt relevent to the subject",},
                {"role": "user",
                 "content": f"This text should be about historical floods in Texas or Houston, remove any text not relevant to the subject and return your response. If not related just say unrelated.\n\n{text}",}
            ],
            model="gpt-4o",
        )

        response = chat_completion.choices[0].message.content
    except Exception as e:
        print(f"Error during OpenAI API call: {e}")
        return ""
    
    # Extract and return the text response
    return response.strip()

def main():
    # Start timer
    start_time = time.time()

    # Base input and output directories.
    base_input_dir = "preprocessed_queries_years"
    base_output_dir = "processed_queries_years"

    # Create the base output directory if it doesn't exist.
    if not os.path.exists(base_output_dir):
        os.makedirs(base_output_dir)
        print(f"Created directory: {base_output_dir}")

    # Loop through each subfolder in the input directory.
    for subfolder in os.listdir(base_input_dir):
        input_subfolder_path = os.path.join(base_input_dir, subfolder)
        if not os.path.isdir(input_subfolder_path):
            continue  # Skip files if any exist at the base level.

        # Create a corresponding subfolder in the output directory.
        output_subfolder_path = os.path.join(base_output_dir, subfolder)
        if not os.path.exists(output_subfolder_path):
            os.makedirs(output_subfolder_path)
            print(f"Created subfolder: {output_subfolder_path}")

        print(f"\nProcessing subfolder: {input_subfolder_path}")
        
        # Process each text file in the current subfolder.
        for filename in os.listdir(input_subfolder_path):
            if not filename.lower().endswith('.txt'):
                continue

            input_filepath = os.path.join(input_subfolder_path, filename)
            print(f"Processing file: {input_filepath}")

            try:
                with open(input_filepath, 'r', encoding='utf-8') as infile:
                    # Assume the first line is the link.
                    link = infile.readline().strip()
                    content = infile.read()
            except Exception as e:
                print(f"Error reading file {input_filepath}: {e}")
                continue

            if not content.strip():
                print(f"Skipping file {filename} because content is empty.")
                continue

            # Process the content with the OpenAI API.
            processed_text = process_text_with_openai(content)
            if not processed_text:
                print(f"Skipping file {filename} due to empty API response.")
                continue

            # Define the output file path (keeping the same filename).
            output_filepath = os.path.join(output_subfolder_path, filename)
            try:
                with open(output_filepath, 'w', encoding='utf-8') as outfile:
                    outfile.write(f'Link: {link}\n\n')
                    outfile.write(processed_text)
                print(f"Processed content written to {output_filepath}")
            except Exception as e:
                print(f"Error writing to file {output_filepath}: {e}")

    # End timer and print total elapsed time.
    elapsed_time = time.time() - start_time
    print(f"\nTotal processing time: {elapsed_time:.2f} seconds")

if __name__ == "__main__":
    main()
