# Import dependencies
import json
import os
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, ValidationError
from typing import List, Dict, Tuple
from concurrent.futures import ThreadPoolExecutor, as_completed
import threading

# Helper functions
from utils import CostTracker, make_request_with_backoff, log

# Define constants
INPUT_RELATIONSHIPS_FILE = '../outputs/ontology_relationships.json'
INPUT_RANDOM_SAMPLE_FILE = '../outputs/sample.json'
INPUT_ENTITIES_FILE = '../outputs/all_leaf.json'
OUTPUT_RELATIONSHIPS_FILE = '../outputs/relationships.json'
LOG_FILE = './7_logs.log'
MAX_THREADS = 25
BATCH_SIZE = 10

# Load environment variables
load_dotenv()

# Configure OpenAI client
MODEL = "gpt-4o-mini"
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
cost_tracker = CostTracker(model=MODEL, log_file=LOG_FILE)

# Define threading locks
log_lock = threading.Lock()
cost_lock = threading.Lock()

# Load files
with open(INPUT_RELATIONSHIPS_FILE, 'r') as f:
    ontology_relationships = json.load(f)
with open(INPUT_RANDOM_SAMPLE_FILE, 'r') as f:
    random_sample = json.load(f)
with open(INPUT_ENTITIES_FILE, 'r') as f:
    entities = json.load(f)
    total_entities = len(entities)
    # entities = [entities[i] for i in random_sample]
with open(LOG_FILE, 'w') as f:
    f.write(f"Mapping relationships between entities\n")
    f.write(f"Number of entities: {len(entities)}/{total_entities}\n")
    f.write(f"Number of relationships: {len(ontology_relationships)}\n\n")

# Define structured output
class RelationshipMapping(BaseModel):
    domain_id: str
    relationship: str
    range_id: str

class RelationshipMappingWrapper(BaseModel):
    results: list[RelationshipMapping]


def get_entities(label: str, entities: list[dict] = entities):
    """
    Get a list of the entities that are of a certain label
    """
    return [entity for entity in entities if entity['label'] == label]


def generate_prompt(domain_entities: list[dict], range_entities: list[dict], relationship: dict) -> str:
    prompt = f"""
You are a structured analysis assistant tasked with identifying valid relationships between entities in a knowledge graph focused on community-specific flood resilience.

Your goal is to find explicit instances of the following relationship:

**Relationship:** {relationship['name']}  
**Description:** {relationship['description']}  

**Format:**  
({relationship['domain']}) -[{relationship['name']}]→ ({relationship['range']})

Each domain and range entity is represented as:
- `id`: a unique identifier
- `information`: a list of descriptive sentences

You will be provided up to 3 domain and 3 range entities.

### Your task:
- Determine if a relationship of type "{relationship['name']}" is explicitly or clearly described between any domain and range entity.
- Use only the provided `information` fields as evidence.
- Do **not** infer relationships — only extract those that are explicitly supported by the text.
- A domain entity may relate to multiple range entities and vice versa.
- Return only valid relationships.
- Return relationships in the given structured output format. Do not wrap the structured output in any other outside objects.

---

### Domain Entities:
"""

    for i, entity in enumerate(domain_entities, start=1):
        prompt += f"\n**Domain {i} — id:** {entity['uuid']}\n"
        for sentence in entity['information']:
            prompt += f"- {sentence.strip()}\n"

    prompt += "\n### Range Entities:\n"
    for i, entity in enumerate(range_entities, start=1):
        prompt += f"\n**Range {i} — id:** {entity['uuid']}\n"
        for sentence in entity['information']:
            prompt += f"- {sentence.strip()}\n"

    return prompt.strip()


def chunk_cross_product(domain_entities: list[dict], range_entities: list[dict], size: int = BATCH_SIZE) -> list[tuple[list[dict], list[dict]]]:
    """
    Generate a cross product of two lists to get all possible combinations of entities (in groups of `size`)
    """
    combinations = []
    for i in range(0, len(domain_entities), size):
        domain_chunk = domain_entities[i:i+size]

        for j in range(0, len(range_entities), size):
            range_chunk = range_entities[j:j+size]

            combinations.append((domain_chunk, range_chunk))

    return combinations


def map_single_relationship_batch(domain_chunk, range_chunk, relationship):
    # Declare containers
    relationships_output = []

    # Generate prompt
    prompt = generate_prompt(domain_entities=domain_chunk, range_entities=range_chunk, relationship=relationship)
    
    # Generate response
    with log_lock:
        log(f"[Thread {threading.current_thread().name}] Sending request to OpenAI...", LOG_FILE)
    try:
        response = make_request_with_backoff(
            client=client,
            model=MODEL,
            messages=[{"role": "user", "content": prompt}],
            tools=[
                {
                    "type": "function",
                    "function": {
                        "name": "extract_relationships",
                        "description": "Extract relationships between entities.",
                        "parameters": RelationshipMappingWrapper.model_json_schema()
                    }
                }
            ],
            tool_choice={
                "type": "function",
                "function": {
                    "name": "extract_relationships"
                }
            }
        )
        with cost_lock:
            cost_tracker.track_cost(input_tokens=response.usage.prompt_tokens, output_tokens=response.usage.completion_tokens)
        with log_lock:
            log(f"[Thread {threading.current_thread().name}] Response received.", LOG_FILE)
    
        # Parse response
        tool_output = response.choices[0].message.tool_calls[0].function.arguments
        parsed_output = RelationshipMappingWrapper.model_validate_json(tool_output)

    except ValidationError as e:
        with log_lock:
            log(f"[Thread {threading.current_thread().name}] Validation error: {e}", LOG_FILE)
            log(f"Tool output: {tool_output}", LOG_FILE)
            log(f"Prompt: {prompt}", LOG_FILE)
        return None
    
    except Exception as e:
        with log_lock:
            log(f"[Thread {threading.current_thread().name}] Error: {e}", LOG_FILE)
        return None

    # Add information to relationships output
    for item in parsed_output.results:
        relationships_output.append({
            "domain_id": item.domain_id,
            "relationship": relationship['name'],
            "range_id": item.range_id
        })

    return relationships_output


def map_relationships(relationships: list[dict]) -> list[dict]:
    """
    Map relationships between entities

    Args: 
        - entities (list[dict]): A list of entities
        - relationships (list[dict]): A list of relationships

    Returns:
        - list[dict]: A list of mapped relationships
    """
    # Declare containers
    relationships_output = []

    # Iterate over each relationship
    total_relationships = len(relationships)
    total_processed_relationships = 0
    for i, relationship in enumerate(relationships):
        # Reset section cost
        with cost_lock:
            cost_tracker.section_cost = 0

        # Get a list of domain and range entities
        domain_entities = get_entities(relationship['domain'])
        range_entities = get_entities(relationship['range'])

        # Skip if domain or range is empty
        if (len(domain_entities) == 0 or len(range_entities) == 0):
            print(f"Skipping relationship: {i}: {relationship['name']} - No domain or range entities found")
            log(f"Skipping relationship: {i}: {relationship['name']} - No domain or range entities found\n", LOG_FILE)
            continue
        
        # Get all possible combinations of entities using cross product (chunked)
        combinations = chunk_cross_product(domain_entities=domain_entities, range_entities=range_entities, size=3)
        total_combinations = len(combinations)

        # Log information
        log(f"Relationship: {relationship['name']}", LOG_FILE)
        log(f"Domain entities: {len(domain_entities)}", LOG_FILE)
        log(f"Range entities: {len(range_entities)}", LOG_FILE)
        log(f"Combinations: {total_combinations}\n", LOG_FILE)

        # Use threads to process each combination
        with ThreadPoolExecutor(max_workers=MAX_THREADS) as executor:
            # Submit all tasks
            futures = {executor.submit(map_single_relationship_batch,
                                       **{
                                           "domain_chunk": domain_chunk,
                                           "range_chunk": range_chunk,
                                           "relationship": relationship
                                       }): (domain_chunk, range_chunk) for domain_chunk, range_chunk in combinations}
            
            # Collect all results as they complete
            processed_combinations = 0
            for f in as_completed(futures):
                try:
                    result = f.result()
                    if result is not None:
                        relationships_output.extend(result)
                    processed_combinations += 1

                except Exception as e:
                    with log_lock:
                        log(f"[Thread {threading.current_thread().name}] Error: {e}", LOG_FILE)

                with log_lock:
                    log(f"[Thread {threading.current_thread().name}] Processed {processed_combinations}/{total_combinations} relationships for {relationship['name']}", LOG_FILE)
        total_processed_relationships += 1
        log(f"Total processed relationships:{total_processed_relationships}/{total_relationships}", LOG_FILE)

        # Cost summary
        with log_lock:
            log(f"\n===== RELATIONSHIP SUMMARY =====", LOG_FILE)
            log(f"Relationship: {relationship['name']}", LOG_FILE)
            log(f"Total combinations: {total_combinations}", LOG_FILE)
            log(f"Processed combinations: {processed_combinations}", LOG_FILE)
            log(f"Relationship cost: ${cost_tracker.section_cost:.6f}", LOG_FILE)
            log(f"Total running cost: ${cost_tracker.total_cost:.6f}\n", LOG_FILE)
        print(f"\n===== RELATIONSHIP SUMMARY =====")
        print(f"Relationship: {relationship['name']}")
        print(f"Total combinations: {total_combinations}")
        print(f"Processed combinations: {processed_combinations}")
        print(f"Relationship cost: ${cost_tracker.section_cost:.6f}")
        print(f"Total running cost: ${cost_tracker.total_cost:.6f}")

    return relationships_output


def save_relationships(relationships: list[dict], outfile: str = OUTPUT_RELATIONSHIPS_FILE) -> None:
    """
    Save the relationships to a file
    """
    with open(outfile, 'w') as f:
        json.dump(relationships, f, indent=4)
    print(f"{len(relationships)} relationships saved to {outfile}")


# If not imported as module, run the main function
if __name__ == "__main__":
    # Load files
    relationships_output = map_relationships(relationships=ontology_relationships)
    save_relationships(relationships=relationships_output)
    print(f"Total cost: {cost_tracker.total_cost:.6f}")
