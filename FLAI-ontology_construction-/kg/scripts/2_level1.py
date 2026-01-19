# Import dependencies
import json
import sys
import os
from pydantic import BaseModel, Field, create_model, ValidationError
from typing import List
from openai import OpenAI
from dotenv import load_dotenv
from utils import cost_tracking, log

# Load environment variables
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Total cost
total_cost = 0

# Import helpers
sys.path.append('../..')
from No_1_load_chuck import load_files, chunk_text
from No_1_1_table_extraction import replace_tables

# Define paths
DATA_DIR = '../../data'
SUPERCLASS_EXTRACTION_FILE = '../outputs/level1.json'
TABLES_JSON = '../outputs/tables.json'
ONTOLOGY_HIERARCHY = '../outputs/ontology_hierarchy.json'
LOGS = './2_logs.log'

# Init Logs
with open(LOGS, 'w') as f:
    f.write('===== SUPERCLASS SENTENCE EXTRACTION =====\n\n')


def extract_sentences(chunk, prompt, structured_output):
    # Cost tracking
    global total_cost

    # Add input data to prompt template
    prompt += f"### Input Data: {chunk}"

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a structured analysis assistant trained to extract and categorize key phrases related to flood resilience in socioeconomically vulnerable communities."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.3, # Low temperature to ensure consistency
        tools=[
            {
                "type": "function",
                "function": {
                    "name": "extract_sentences",
                    "description": "Extract sentences from the input data.",
                    "parameters": structured_output.model_json_schema()
                }
            }
        ],
        tool_choice={
            "type": "function",
            "function": {
                "name": "extract_sentences"
            }
        }
    )
    # Cost tracking
    total_cost = cost_tracking(input_tokens=response.usage.prompt_tokens, output_tokens=response.usage.completion_tokens, total_cost=total_cost)
    log(f"Total running cost: {total_cost:.6f}\n", LOGS)

    # Parse output
    try:
        tool_output = response.choices[0].message.tool_calls[0].function.arguments
        parsed_output = structured_output.model_validate_json(tool_output)
    except ValidationError as e:
        log(f"Error parsing output: {e}", LOGS)
        log(f"Tool output: {tool_output}", LOGS)
        return None
    
    return parsed_output.model_dump()


def generate_prompt(ontology_hierarchy):

    # Get superclasses
    superclasses = []
    for item in ontology_hierarchy:
        if item['level'] == 'superclass':
            superclasses.append(item)

    # Introduction
    prompt = f"""
You are a structured analysis assistant trained to extract and categorize key phrases related to flood resilience in socioeconomically vulnerable communities.

The input includes raw text and markdown-formatted tables. Analyze both the text and formatted tables for clearly relevant **sentences** that directly support the definitions below.

### Categories:
"""
    # Add categories
    for i, superclass in enumerate(superclasses):
        prompt += f"{i+1}. **{superclass['label']}** - {superclass['description']}\n"
    
    # Instructions
    prompt += """
### Extraction rules:

- Extract **clear, contextually meaningful sentences**.
- Phrases from markdown tables are valid.
- Do **not infer** unstated meaning — return only **explicit** mentions.
- Output response in the given structured output format.
"""

    return prompt


def generate_structured_output(ontology_hierarchy):
    # Get superclasses
    fields = {
        element['label']: (List[str], Field(default_factory=list)) 
        for element in ontology_hierarchy
        if element['level'] == 'superclass'
    }
    
    DynamicModel = create_model("DynamicModel", **fields)
    return DynamicModel


def process_government_documents(ontology_hierarchy, output_list=[]):

    # Generate prompt and structured output
    prompt = generate_prompt(ontology_hierarchy=ontology_hierarchy)
    structured_output = generate_structured_output(ontology_hierarchy=ontology_hierarchy)

    # Load the input files
    documents = load_files(f'{DATA_DIR}/government')
    for file, text in documents.items():

        # Replace all tables with formatted tables and save to json
        with open(TABLES_JSON, "w") as f:
            json.dump([], f, indent=4)
        text = replace_tables(filename=file, text=text, output_json=TABLES_JSON)
        log(f'{file}: Tables extracted and replaced. Saved to {TABLES_JSON}.\n', LOGS)

        # Chunk each document
        chunks = chunk_text(text)
        total_chunks = len(chunks)
        log(f'{file}: total chunks created: {total_chunks}.', LOGS)

        # Extract knowledge from each chunk
        for i, chunk in enumerate(chunks):
            results = extract_sentences(chunk=chunk, prompt=prompt, structured_output=structured_output)

            # Error checking
            if results is not None:
                # Save the extracted knowledge
                output_list.append({
                    'type': 'government_document',
                    'file': file,
                    'link': 'N/A',
                    'chunk_number': i,
                    'extracted_sentences': results
                })
                log(f"Extraction from chunk {i+1}/{total_chunks} for {file} completed.", LOGS)
            # Error handling for failed extraction
            else:
                log(f"Error extracting knowledge from {file} chunk {i+1}/{total_chunks}.", LOGS)

        # Status message
        log(f"Knowledge extracted from {file} completed.", LOGS)

    return output_list


def process_scraped_articles(ontology_hierarchy, output_list=[]):

    # Generate prompt and structured output
    prompt = generate_prompt(ontology_hierarchy=ontology_hierarchy)
    structured_output = generate_structured_output(ontology_hierarchy=ontology_hierarchy)

    for subdir in os.listdir(f'{DATA_DIR}/scraped'):
        for file in os.listdir(f'{DATA_DIR}/scraped/{subdir}'):
            # Get json data
            with open(f'{DATA_DIR}/scraped/{subdir}/{file}', 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Chunk the text
            chunks = chunk_text(data['raw_text'])
            total_chunks = len(chunks)
            log(f'{file}: total chunks created: {total_chunks}.', LOGS)

            # Extract knowledge from each chunk
            for i, chunk in enumerate(chunks):
                results = extract_sentences(chunk=chunk, prompt=prompt, structured_output=structured_output)
                
                # Error checking
                if results is not None:
                    output_list.append({
                        'type': 'scraped_article',
                        'file': file,
                        'link': data['link'] or "Link not available",
                        'chunk_number': i,
                        'extracted_sentences': results
                    })
                    log(f"Extraction from chunk {i+1}/{total_chunks} for {file} completed.", LOGS)
                else:
                    log(f"Error extracting knowledge from chunk {i+1}/{total_chunks} for {file}.", LOGS)
            
            # Status message
            log(f"Knowledge extracted from {file} completed.", LOGS)

    return output_list

    
if __name__ == "__main__":

    # Load ontology hierarchy
    with open(ONTOLOGY_HIERARCHY, 'r') as f:
        ontology_hierarchy = json.load(f)

    # Process government documents
    superclass = []
    superclass.extend(process_government_documents(ontology_hierarchy=ontology_hierarchy, output_list=[]))
    print("Government documents processed.\n")
    
    superclass.extend(process_scraped_articles(ontology_hierarchy=ontology_hierarchy, output_list=[]))
    print("Scraped articles processed.\n")

    # Save all extracted information to json file
    with open(SUPERCLASS_EXTRACTION_FILE, 'w', encoding='utf-8') as f:
        json.dump(superclass, f, indent=4)

    # Log final results
    log(f"===== RESULTS =====\n", LOGS)
    log(f"Processed {len(superclass)} chunks")
    log(f"Total running cost: {total_cost:.6f}\n", LOGS)

    print("===== RESULTS =====\n")
    print(f"Processed {len(superclass)} chunks")
    print(f"Total running cost: {total_cost:.6f}\n")
