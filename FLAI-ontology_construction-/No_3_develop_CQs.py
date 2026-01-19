from openai import OpenAI
from dotenv import load_dotenv
import os
import json

load_dotenv(dotenv_path="../Backend/.env")
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

def develop_competency_questions(prompt_on, prompt_dc):
    prompt = f"""
    {prompt_dc.format(ontology_needs=prompt_on)}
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
    with open("./prompts/ontology_needs.txt", "r") as file:
        prompt_on = file.read()
    with open("./prompts/develop_CQs.txt", "r") as file:
        prompt_dc = file.read()

    # Step of developing the competency questions
    print("Developing the competency questions...")
    CQs = develop_competency_questions(prompt_on, prompt_dc)

    # Save the competency questions to a JSON file
    output_file = "./output/competency_questions.json"
    os.makedirs(os.path.dirname(output_file), exist_ok=True)  
    with open(output_file, "w") as file:
        json.dump(CQs, file, indent=4)
    print(f"Competency questions saved to {output_file}")

if __name__ == "__main__":
    main()