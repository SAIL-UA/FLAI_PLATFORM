from openai import OpenAI
from dotenv import load_dotenv
import os
import json

load_dotenv(dotenv_path="../Backend/.env")
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

def extract_entities_from_CQs(CQs, prompt_ex):
    prompt = f"""
    {prompt_ex.format(CQs=CQs)}
    """
 
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.1
    )
    results = response.choices[0].message.content
    cleaned_results = results.replace("```json", "").replace("```", "").strip()

    # Parse the cleaned string into JSON format
    try:
        json_results = json.loads(cleaned_results)
    except json.JSONDecodeError as e:
        print("Failed to parse JSON:", e)
        raise

    return json_results

def main():
    # Load the prompts
    with open("./prompts/entity_extraction_from_CQs.txt", "r") as file:
        prompt_ex = file.read()

    # Load the competency questions
    with open("./output/ompetency_questions_train.json", "r") as file:
        CQs = json.load(file)

    # Step of entity extraction from the competency questions
    print("Extracting entities from the competency questions...")
    extracted_entities = extract_entities_from_CQs(CQs, prompt_ex)

    # Save the extracted entities to a JSON file
    output_file = "./output/extracted_entities_from_CQs.json"
    os.makedirs(os.path.dirname(output_file), exist_ok=True) 
    with open(output_file, "w") as file:
        json.dump(extracted_entities, file, indent=4)
    print(f"Extracted entities saved to {output_file}")

if __name__ == "__main__":
    main()

