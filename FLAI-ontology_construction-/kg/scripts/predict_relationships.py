# Import dependencies
import json
import os
import threading
from concurrent.futures import ThreadPoolExecutor, as_completed
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, Field, ValidationError
from typing import List
from rdflib import Graph, Namespace, RDF, RDFS, OWL, Literal, URIRef

# Import helpers
from utils import log, CostTracker, make_request_with_backoff

# Define constants
INPUT_FILE = '../outputs/ontology_hierarchy.json'
OUTPUT_FILE = '../outputs/ontology_relationships.json'
NEW_RELATIONSHIPS_FILE = '../outputs/new_relationships.json'
LOG_FILE = './predict_relationships_logs.log'
INPUT_TTL_FILE = '../../output/expanded_flood_ontology.ttl'
OUTPUT_TTL_FILE = '../../output/final_ontology.ttl'
MODEL = "gpt-4o-mini"
BATCH_SIZE = 25
MAX_WORKERS = 25 # Number of concurrent threads

# Load environment variables
load_dotenv()

# Set up OpenAI client and cost tracker
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
cost_tracker = CostTracker(model=MODEL, log_file=LOG_FILE)

# Thread safety lock for cost tracking and logging
cost_lock = threading.Lock()
log_lock = threading.Lock()

# Initialize log file
with open(LOG_FILE, 'w') as f:
    f.write("========== PREDICT_RELATIONSHIPS.PY LOGS ==========\n\n")  

# Define structured output
class Relationship(BaseModel):
    relationship: str = Field(description="The relationship name between the domain and range")
    description: str = Field(description="A description of the relationship between the domain and range")
    domain: str = Field(description="The domain of the relationship")
    range: str = Field(description="The range of the relationship")

class RelationshipBatch(BaseModel):
    relationships: List[Relationship] = Field(description="List of predicted relationships for the given entity pairs")


def get_entity_pairs(entities):
    """Create unique unordered pairs of entities (A,B), (A,C), (B,C), etc. - LLM determines direction"""
    pairs = []
    for i in range(len(entities)):
        for j in range(i + 1, len(entities)):  # Only unique pairs, no duplicates or self-pairs
            pairs.append((entities[i], entities[j]))
    return pairs


def chunk_pairs(pairs, chunk_size=BATCH_SIZE):
    """Split pairs into chunks of specified size"""
    chunks = []
    for i in range(0, len(pairs), chunk_size):
        chunks.append(pairs[i:i + chunk_size])
    return chunks


def create_prediction_batch_prompt(entity_pairs):
    """Create a prompt for processing multiple entity pairs"""
    prompt = f"""
You are an expert in ontology-based relationship modeling.
You will be given `{len(entity_pairs)}` pairs of ontology classes. For each pair, your task is to:

1. Determine whether a **meaningful and contextually valid relationship** exists between the two classes.
   - **Do not predict or return overly generic relationship names** such as "affects", "related to", "influences", "enhances", etc...
2. If a valid relationship exists:
   - Identify which class (A or B) serves as the **domain** and which as the **range**.
   - Predict the most accurate and semantically appropriate **relationship** from **domain → range**.
3. If **no meaningful or realistic relationship** can be established, you should **exclude the pair** from your response.

Ensure all predicted relationships reflect **plausible real-world semantics**, and **avoid speculative or overly generic links**.
Return exactly the domain, range, relationship, and description as they are provided. Do not change names, capitalization, or spelling.
Return your response only in the **structured format provided**.

### Input Class Pairs
"""
    
    for idx, (entity1, entity2) in enumerate(entity_pairs, 1):
        prompt += f"""
Pair {idx}:
- Class A: `{entity1['label']}` - {entity1['description']}
- Class B: `{entity2['label']}` - {entity2['description']}
"""
    
    return prompt


def process_single_prediction_batch(batch_pairs, batch_id, total_batches, entities):
    """Process a single batch of entity pairs - thread-safe"""
    batch_relationships = []
    batch_size = len(batch_pairs)
    
    print(f"[Thread {threading.current_thread().name}] Processing batch {batch_id}/{total_batches} ({batch_size} pairs)")
    
    prompt = create_prediction_batch_prompt(batch_pairs)
    
    # Make a request to the OpenAI API to predict relationships for the batch
    print(f"[Thread {threading.current_thread().name}] Sending request to OpenAI API... batch {batch_id}/{total_batches}")
    try:
        response = make_request_with_backoff(
            client=client,
            model=MODEL,
            messages=[{"role": "user", "content": prompt}],
            tools=[
                {
                    "type": "function",
                    "function": {
                        "name": "predict_relationships_batch",
                        "description": "Predict relationships for a batch of entity pairs",
                        "parameters": RelationshipBatch.model_json_schema()
                    }
                }
            ],
            tool_choice={
                "type": "function",
                "function": {
                    "name": "predict_relationships_batch"
                }
            }
        )
        print(f"[Thread {threading.current_thread().name}] Response received. batch {batch_id}/{total_batches}")
        
        # Thread-safe cost tracking
        with cost_lock:
            cost_tracker.track_cost(input_tokens=response.usage.prompt_tokens, output_tokens=response.usage.completion_tokens)
            
    except Exception as e:
        with log_lock:
            log(f"Error predicting relationships for batch {batch_id}: {e}", LOG_FILE)
        return []

    # Parse output
    try:
        tool_output = response.choices[0].message.tool_calls[0].function.arguments
        parsed_output = RelationshipBatch.model_validate_json(tool_output)
    except Exception as e:
        print(f"[Thread {threading.current_thread().name}] Error parsing output for batch {batch_id}: {e}")
        with log_lock:
            log(f"Error parsing output for batch {batch_id}: {e}", LOG_FILE)
            log(f"Tool output: {tool_output}", LOG_FILE)
        return []

    # Process each relationship in the batch
    for relationship in parsed_output.relationships:
        if relationship.relationship is not None and relationship.description is not None:
            labels = [entity['label'] for entity in entities]
            if relationship.domain not in labels or relationship.range not in labels:
                with log_lock:
                    log(f"Skipping relationship {relationship.relationship} because {relationship.domain} or {relationship.range} is not in entities", LOG_FILE)
                continue
            words = relationship.relationship.strip().split()
            first_word = words[0].lower()
            rest = [word.capitalize() for word in words[1:]]
            relationship_name = '_'.join([first_word] + rest)
            batch_relationships.append({
                "name": relationship_name,
                "description": relationship.description,
                "domain": relationship.domain,
                "range": relationship.range,
                "source": "Newly Predicted"
            })
    
    print(f"[Thread {threading.current_thread().name}] Added {len(parsed_output.relationships)} relationships from batch {batch_id}")
    return batch_relationships


def process_prediction_batches(pairs, entities):
    """Process entity pairs in batches using multithreading - returns all predicted relationships"""
    total_pairs = len(pairs)
    batches = chunk_pairs(pairs, BATCH_SIZE)
    total_batches = len(batches)
    
    print(f"Processing {total_pairs} entity pairs in {total_batches} batches of size {BATCH_SIZE}")
    print(f"Using {MAX_WORKERS} concurrent threads for parallel processing")
    
    all_relationships = []
    
    # Process batches concurrently using ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        # Submit all batch processing tasks
        future_to_batch = {}
        for batch_id, batch_pairs in enumerate(batches, 1):
            future = executor.submit(process_single_prediction_batch, batch_pairs, batch_id, total_batches, entities)
            future_to_batch[future] = batch_id
        
        # Collect results as they complete
        completed_batches = 0
        for future in as_completed(future_to_batch):
            batch_id = future_to_batch[future]
            try:
                batch_relationships = future.result()
                all_relationships.extend(batch_relationships)
                completed_batches += 1
                print(f"✓ Completed batch {batch_id} ({completed_batches}/{total_batches} batches finished)")
            except Exception as e:
                print(f"✗ Batch {batch_id} generated an exception: {e}")
                with log_lock:
                    log(f"Batch {batch_id} failed with exception: {e}", LOG_FILE)
    
    print(f"\n🎉 All {total_batches} batches completed! Total relationships found: {len(all_relationships)}")
    return all_relationships


def save_to_file(filtering_iterations, file_path=OUTPUT_FILE):
    # Save new data to separate file
    with open(f"../outputs/new_rels_filtered_{filtering_iterations}.json", 'r', encoding='utf-8') as f:
        new_rels = json.load(f)

    # Get data that is included in old .tll file
    with open(file_path, 'r', encoding='utf-8') as f:
        current = json.load(f)

    # Filter data
    current = [item for item in current if item.get("source") != "Newly Predicted"]
    log(f"Current data: {len(current)}", LOG_FILE)
    
    # Add new data
    current.extend(new_rels)
    log(f"Current data after adding new data: {len(current)}", LOG_FILE)

    # Save data to file
    with open(file_path, 'w') as f:
        json.dump(current, f, indent=4)
    log(f"Data saved to file: {file_path}", LOG_FILE)


def create_filtering_prompt(relationships_batch):
    """Create a prompt for filtering a batch of relationships"""
    prompt_template = """
You are an expert in **flood-related ontology relationship modeling**. Your task is to evaluate a list of candidate relationships and determine which ones are **meaningful and contextually valid** for inclusion in an ontology focused on flood risk, response, and management.

### Instructions

- You will be given a list of relationships in the format:
  
(Domain Entity) —[Relationship]→ (Range Entity)

- Your task is to:
- **Filter out** relationships that are:
  - Logically or semantically invalid
  - Irrelevant to the context of flood-related knowledge
  - Redundant, overly generic, or vague such as "affects", "informs", "influences", "enhances", etc...
- **Retain only** relationships that are:
  - Contextually relevant to flood modeling (e.g., hydrology, infrastructure, emergency response, environmental impact, risk assessment)
  - Useful for reasoning in an ontology or knowledge graph

- If you are not sure about the relationship, you should **exclude the pair** from your response.
- Return a maximum of the 10 best relationships.
- Return exactly the domain, range, relationship, and description as they are provided. Do not change names, capitalization, or spelling.
- Return your response only in the **structured format provided**.

### Input Relationships
"""
    
    for relationship in relationships_batch:
        prompt_template += f"""
- Domain: {relationship['domain']}
- Range: {relationship['range']}
- Relationship: {relationship['name']}
- Description: {relationship['description']}
"""
    
    return prompt_template


def process_filtering_batch(relationships_batch, batch_id, total_batches, iteration, entities):
    """Process a single batch of relationships for filtering - thread-safe"""
    batch_size = len(relationships_batch)
    
    print(f"[Thread {threading.current_thread().name}] Processing filtering batch {batch_id}/{total_batches} (iteration {iteration}, {batch_size} relationships)")
    
    prompt = create_filtering_prompt(relationships_batch)
    
    # Make a request to the OpenAI API to filter relationships for the batch
    print(f"[Thread {threading.current_thread().name}] Sending filtering request to OpenAI API... batch {batch_id}/{total_batches}")
    try:
        response = make_request_with_backoff(
            client=client,
            model=MODEL,
            messages=[{"role": "user", "content": prompt}],
            tools=[
                {
                    "type": "function",
                    "function": {
                        "name": "filter_relationships",
                        "description": "Filter out relationships that are not meaningful and contextually valid",
                        "parameters": RelationshipBatch.model_json_schema()
                    }
                }
            ],
            tool_choice={
                "type": "function",
                "function": {
                    "name": "filter_relationships"
                }
            }
        )
        print(f"[Thread {threading.current_thread().name}] Filtering response received. batch {batch_id}/{total_batches}")
        
        # Thread-safe cost tracking
        with cost_lock:
            cost_tracker.track_cost(input_tokens=response.usage.prompt_tokens, output_tokens=response.usage.completion_tokens)
            
    except Exception as e:
        with log_lock:
            log(f"Error filtering relationships for batch {batch_id} (iteration {iteration}): {e}", LOG_FILE)
        return []

    # Parse output
    try:
        tool_output = response.choices[0].message.tool_calls[0].function.arguments
        parsed_output = RelationshipBatch.model_validate_json(tool_output)
    except Exception as e:
        print(f"[Thread {threading.current_thread().name}] Error parsing filtering output for batch {batch_id}: {e}")
        with log_lock:
            log(f"Error parsing filtering output for batch {batch_id} (iteration {iteration}): {e}", LOG_FILE)
            log(f"Tool output: {tool_output}", LOG_FILE)
        return []

    # Process each relationship in the batch
    filtered_relationships = []
    for relationship in parsed_output.relationships:
        if relationship.relationship is not None and relationship.description is not None:
            labels = [entity['label'] for entity in entities]
            if relationship.domain not in labels or relationship.range not in labels:
                with log_lock:
                    log(f"Skipping relationship {relationship.relationship} because {relationship.domain} or {relationship.range} is not in entities", LOG_FILE)
                continue
            words = relationship.relationship.strip().split()
            first_word = words[0].lower()
            rest = [word.capitalize() for word in words[1:]]
            relationship_name = '_'.join([first_word] + rest)
            filtered_relationships.append({
                "name": relationship_name,
                "description": relationship.description,
                "domain": relationship.domain,
                "range": relationship.range,
                "source": "Newly Predicted"
            })
    
    print(f"[Thread {threading.current_thread().name}] Filtered to {len(filtered_relationships)} relationships from batch {batch_id}")
    return filtered_relationships


def process_filtering_iteration(data, entities,size=BATCH_SIZE, iteration=0):
    """Process a single filtering iteration using multithreading"""
    # Chunk data into batches
    batches = chunk_pairs(data, size)  # Reuse the chunk_pairs function but for relationships instead of pairs
    total_batches = len(batches)
    
    print(f"Processing filtering iteration {iteration + 1}: {len(data)} relationships in {total_batches} batches of size {size}")
    print(f"Using {MAX_WORKERS} concurrent threads for parallel filtering")
    
    all_filtered_relationships = []
    
    # Process batches concurrently using ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        # Submit all batch processing tasks
        future_to_batch = {}
        for batch_id, batch_relationships in enumerate(batches, 1):
            future = executor.submit(process_filtering_batch, batch_relationships, batch_id, total_batches, iteration + 1, entities)
            future_to_batch[future] = batch_id
        
        # Collect results as they complete
        completed_batches = 0
        for future in as_completed(future_to_batch):
            batch_id = future_to_batch[future]
            try:
                batch_filtered_relationships = future.result()
                all_filtered_relationships.extend(batch_filtered_relationships)
                completed_batches += 1
                print(f"✓ Completed filtering batch {batch_id} ({completed_batches}/{total_batches} batches finished)")
            except Exception as e:
                print(f"✗ Filtering batch {batch_id} generated an exception: {e}")
                with log_lock:
                    log(f"Filtering batch {batch_id} (iteration {iteration + 1}) failed with exception: {e}", LOG_FILE)
    
    print(f"\nAll {total_batches} filtering batches completed for iteration {iteration + 1}! Filtered relationships: {len(all_filtered_relationships)}")
    return all_filtered_relationships


def iterative_filtering(data, entities, size=BATCH_SIZE, iterations=5):
    # Save initial data to file
    with open(NEW_RELATIONSHIPS_FILE, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)
    
    current_data = data
    
    for i in range(iterations):
        print(f"\n{'='*60}")
        print(f"Starting filtering iteration {i + 1}/{iterations}")
        print(f"{'='*60}")
        
        # Process current iteration
        filtered_data = process_filtering_iteration(current_data, entities=entities, size=size, iteration=i)
        
        # Save iteration results
        with open(f"../outputs/new_rels_filtered_{i+1}.json", 'w', encoding='utf-8') as f:
            json.dump(filtered_data, f, indent=4)
        
        print(f"Iteration {i + 1} complete: {len(current_data)} → {len(filtered_data)} relationships")
        
        # Update data for next iteration
        current_data = filtered_data
        
        # Break if no relationships remain
        if not current_data:
            print(f"No relationships remaining after iteration {i + 1}. Stopping early.")
            break


def integrate_ttl(input_ttl_file, output_ttl_file, entities, iterations=5):
    """Load existing TTL fully and add new relationships without modifying old triples."""

    # Load new relationships
    with open(f"../outputs/new_rels_filtered_{iterations}.json", 'r', encoding='utf-8') as f:
        new_rels = json.load(f)

    # Load existing TTL graph fully (preserving all triples)
    g = Graph()
    g.parse(input_ttl_file, format="turtle")

    # Define ontology namespace (adjust if needed)
    FLOOD = Namespace("http://example.org/flood#")
    g.bind("flood", FLOOD)

    # Extract all existing class labels from the TTL graph for validation
    existing_entities = set()
    for subj, pred, obj in g.triples((None, RDF.type, OWL.Class)):
        # Extract label from URI (assumes flood:EntityName format)
        entity_name = str(subj).split('#')[-1] if '#' in str(subj) else str(subj).split('/')[-1]
        existing_entities.add(entity_name)
    
    print(f"Found {len(existing_entities)} existing entities in TTL file")

    # Deduplicate new relationships safely
    seen = set()
    filtered_rels = []
    discarded = 0

    for rel in new_rels:
        name = rel['name']
        if name not in seen:
            seen.add(name)
            filtered_rels.append(rel)
        else:
            discarded += 1

    print(f"Discarded {discarded} duplicate relationships")

    # Add ONLY the new relationships as ObjectProperties between existing classes
    added_relationships = 0
    for rel in filtered_rels:
        # Validate against actual entities in TTL file, not filtered entities list
        if rel['domain'] not in existing_entities or rel['range'] not in existing_entities:
            log(f"Skipping relationship {rel['name']} because {rel['domain']} or {rel['range']} is not in TTL file", LOG_FILE)
            continue

        rel_uri = FLOOD[rel['name']]

        g.add((rel_uri, RDF.type, OWL.ObjectProperty))
        g.add((rel_uri, RDFS.domain, FLOOD[rel['domain']]))
        g.add((rel_uri, RDFS.range, FLOOD[rel['range']]))

        desc = rel['description'][0] if isinstance(rel['description'], list) else rel['description']
        g.add((rel_uri, RDFS.comment, Literal(desc)))
        g.add((rel_uri, RDFS.label, Literal(rel['name'])))
        added_relationships += 1

    print(f"Added {added_relationships} new relationships to ontology")

    # Serialize back - this file now contains all original triples + new relationships added
    g.serialize(destination=output_ttl_file, format="turtle")

    # Replace prolematic characters
    with open(output_ttl_file, 'r') as f:
        ontology = f.read()
    ontology = ontology.replace("%", "%25")
    with open(output_ttl_file, 'w') as f:
        f.write(ontology)
    print(f"✅ TTL file successfully updated with new relationships: {output_ttl_file}")

# If not imported as module, run the script
if __name__ == "__main__":
    
    # Load input file
    with open(INPUT_FILE, 'r') as f:
        entities = json.load(f)

    # Remove previous predictions
    with open(OUTPUT_FILE, 'r') as f:
        current = json.load(f)
    current = [item for item in current if item.get("source") != "Newly Predicted"]
    with open(OUTPUT_FILE, 'w') as f:
        json.dump(current, f, indent=4)

    # Filter to only include leaf nodes who don't have a relationship defined already
    entities = [item for item in entities if item.get("is_parent") == False]
    log(f"Number of entities: {len(entities)}", LOG_FILE)
    entities = [item for item in entities if item.get("label") not in [c.get("domain") for c in current] and item.get("label") not in [c.get("range") for c in current]]
    log(f"Number of entities after filtering: {len(entities)}", LOG_FILE)
    """
    # Predict relationships
    pairs = get_entity_pairs(entities)

    # Get number of filtering iterations
    filtering_iterations = 5

    # Filter relationships
    relationships = process_prediction_batches(pairs, entities=entities)

    iterative_filtering(relationships, entities=entities, size=BATCH_SIZE, iterations=filtering_iterations)

    save_to_file(filtering_iterations=5, file_path=OUTPUT_FILE)
    """
    integrate_ttl(input_ttl_file=INPUT_TTL_FILE, output_ttl_file=OUTPUT_TTL_FILE, entities=entities, iterations=5)


