# Import dependencies
import json
import os
import glob
import uuid
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel, Field, ValidationError
from concurrent.futures import ThreadPoolExecutor, as_completed
import threading

# Import helpers
from utils import log, CostTracker, make_request_with_backoff

# Declare constants
OUTPUT_FILE = '../outputs/all_leaf.json'
INPUT_DIR = '../outputs'
LOG_FILE = './4_logs.log'
ONTOLOGY_HIERARCHY_FILE = '../outputs/ontology_hierarchy.json'
MODEL = "gpt-4o-mini"
NUM_THREADS = 20

# Initialize log file
with open(LOG_FILE, 'w') as f:
    f.write("========== 4_LEAVES.PY LOGS ==========\n")

# Load files
with open(ONTOLOGY_HIERARCHY_FILE, 'r') as f:
    ontology_hierarchy = json.load(f)

# Load environment variables
load_dotenv()

# Set up OpenAI client and cost tracker
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
cost_tracker = CostTracker(model=MODEL, log_file=LOG_FILE)

# Define threading locks
log_lock = threading.Lock()
cost_lock = threading.Lock()

# Set up structured output
class Leaf(BaseModel):
    concept: str = Field(description="A short phrase summary of the leaf entity.")
    description: str = Field(description="A description of the leaf entity values and information.")


def combine_leaf_files(input_dir=INPUT_DIR, output_file=OUTPUT_FILE):
    # Find all files ending with 'leaf.json'
    leaf_files = glob.glob(os.path.join(input_dir, "*leaf.json"))

    for file in leaf_files:
        if "all_leaf.json" in file:
            leaf_files.remove(file)
    
    log(f"Found {len(leaf_files)} files ending with 'leaf.json' (removed {output_file}):", LOG_FILE)
    for file in leaf_files:
        log(f"  - {os.path.basename(file)}", LOG_FILE)
    
    # Combined list to store all data
    all_leaf_data = []
    
    # Read and combine all leaf.json files
    for file_path in leaf_files:
        try:
            log(f"\nProcessing: {os.path.basename(file_path)}", LOG_FILE)
            
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # Handle different data structures
            if isinstance(data, list):
                # If data is already a list, extend our combined list
                all_leaf_data.extend(data)
                log(f"  Added {len(data)} items from list", LOG_FILE)
            elif isinstance(data, dict):
                # If data is a dictionary, add it as a single item
                all_leaf_data.append(data)
                log(f"  Added 1 dictionary item", LOG_FILE)
            else:
                # For other data types, add as-is
                all_leaf_data.append(data)
                log(f"  Added 1 item of type {type(data).__name__}", LOG_FILE)
                
        except json.JSONDecodeError as e:
            log(f"  Error reading JSON from {file_path}: {e}", LOG_FILE)
        except Exception as e:
            log(f"  Error processing {file_path}: {e}", LOG_FILE)
    
    # Output the combined data to all_leaf.json
    
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(all_leaf_data, f, indent=2, ensure_ascii=False)
        
        log(f"\nSuccessfully created {output_file}", LOG_FILE)
        log(f"Total items in combined file: {len(all_leaf_data)}", LOG_FILE)
        
    except Exception as e:
        log(f"Error writing to {output_file}: {e}", LOG_FILE)


def add_uuid(output_file=OUTPUT_FILE):
    # Read the combined file
    with open(output_file, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Add UUID to each item
    for item in data:
        item['uuid'] = str(uuid.uuid4())
    
    # Write the updated data back to the file
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=4)


def generate_summary(output_file=OUTPUT_FILE, ontology_hierarchy=ontology_hierarchy):
    # Read the combined file
    with open(output_file, 'r', encoding='utf-8') as f:
        leaves = json.load(f)

    log(f"\n\n===== SUMMARY =====\n", LOG_FILE)
    
    # Generate of leaf instances extracted for each type
    for item in ontology_hierarchy:
        # If not leaf, skip
        if item['is_parent'] == True:
            continue

        # Get the leaf instances for the current type
        count = sum(1 for leaf in leaves if leaf['label'] == item['label'])
        
        # Generate a summary of the leaf instances
        log(f"{item['label']}: {count} leaf instances", LOG_FILE)


def filter_single_leaf(node, prompt_template, class_label, description):
    # Get information
    sentences = node['information']

    # Build prompt
    prompt = prompt_template + f"-**{class_label}**: {description}\n*Sentences*:\n"
    for sentence in sentences:
        prompt += f"- {sentence}\n"
    
    try:
        with log_lock:
            log(f"[Thread {threading.current_thread().name}] Filtering leaf: {node['label']}", LOG_FILE)

        response = make_request_with_backoff(
            client=client,
            model=MODEL,
            messages=[
                {"role": "user", "content": prompt}
            ],
            tools=[
                {
                    "type": "function",
                    "function": {
                        "name": "filter_leaf",
                        "description": "Filter the leaf entity based on the sentences provided.",
                        "parameters": Leaf.model_json_schema()
                    }
                }
            ],
            tool_choice={
                "type": "function",
                "function": {
                    "name": "filter_leaf"
                }
            }
        )
        with log_lock:
            log(f"[Thread {threading.current_thread().name}] Response received.", LOG_FILE)
        with cost_lock:
            cost_tracker.track_cost(input_tokens=response.usage.prompt_tokens, output_tokens=response.usage.completion_tokens)

        # Parse output
        tool_output = response.choices[0].message.tool_calls[0].function.arguments
        parsed_output = Leaf.model_validate_json(tool_output)
        return parsed_output
    
    except ValidationError as e:
        with log_lock:
            log(f"[Thread {threading.current_thread().name}] Error parsing output: {e}", LOG_FILE)
            log(f"[Thread {threading.current_thread().name}] Tool output: {tool_output}", LOG_FILE)
        return None

    except Exception as e:
        with log_lock:
            log(f"[Thread {threading.current_thread().name}] Error: {e}", LOG_FILE)
        return None


def filter_leaves(output_file=OUTPUT_FILE, ontology_hierarchy=ontology_hierarchy):
    # Read the combined file
    with open(output_file, 'r', encoding='utf-8') as f:
        leaves = json.load(f)

    # Declare output containers
    filtered_leaves = []

    # Use LLM to filter the leaves based on if they have entity worthy information
    PROMPT_TEMPLATE = f"""
You are an expert in **ontology entity resolution**.
You will be provided with:
- A set of **extracted sentences** related to a candidate leaf entity.
- A **description of the ontology class** that the entity is expected to belong to.

Your task is to determine whether the candidate leaf entity contains enough specific, meaningful, and contextual information to be **included as a valid instance** in the ontology.

### **Instructions**
If the leaf candidate does not contain sufficient information to be an entity, return None for all fields.
If the leaf candidate contains sufficient information to be an entity, return 2 fields:
- concept: A short phrase summary of the leaf entity.
- description: A regenerated description of the candidate leaf's entity worthy information, including key concepts, values, and statistics.
Give your response only in the structured format provided.

### **Input**
"""
    total_count = 0
    total_elements = len(leaves)

    # Get the class list
    class_list = get_class_list(output_file=output_file)
    for class_label in class_list:
        nodes = [node for node in leaves if node['label'] == class_label]
        description = [e for e in ontology_hierarchy if e['label'] == class_label][0]['description']
        class_count = 0
        class_total = len(nodes)

        # Log promp template and structured output
        log(f"Prompt template:\n{PROMPT_TEMPLATE}", LOG_FILE)
        log(f"Structured output:\n{json.dumps(Leaf.model_json_schema(), indent=4)}", LOG_FILE)
        
        # Use threads to process each node
        with ThreadPoolExecutor(max_workers=NUM_THREADS) as executor:
            # Submit all tasks
            futures = {executor.submit(filter_single_leaf,
                                       **{
                                           "node": node,
                                           "prompt_template": PROMPT_TEMPLATE,
                                           "class_label": class_label,
                                           "description": description
                                       }): node for node in nodes}
            
            # Collect all results as they complete
            for f in as_completed(futures):
                item = futures[f]
                try:
                    result = f.result()
                    if result is not None:
                        filtered_leaves.append({
                            'label': class_label,
                            'parent_label': item['parent_label'],
                            'concept': result.concept,
                            'description': result.description,
                            'information': item['information'],
                            'source_type': item['source_type'],
                            'source_file': item['source_file'],
                            'source_link': item['source_link'],
                            'source_chunk': item['source_chunk'],
                            'uuid': item['uuid']
                        })
                    class_count += 1
                    total_count += 1
                except Exception as e:
                    with log_lock:
                        log(f"[Thread {threading.current_thread().name}] Error: {e}", LOG_FILE)
                with log_lock:
                    log(f"[Thread {threading.current_thread().name}] Processed {class_count}/{class_total} elements for {class_label}", LOG_FILE)
                    log(f"[Thread {threading.current_thread().name}] Processed {total_count}/{total_elements} elements for all classes", LOG_FILE)
                

    # Save to file
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(filtered_leaves, f, indent=4)


def get_class_list(output_file=OUTPUT_FILE):
    # Read the combined file
    with open(output_file, 'r', encoding='utf-8') as f:
        leaves = json.load(f)

    # Get the class list
    class_list = list(set([leaf['label'] for leaf in leaves]))
    return class_list


if __name__ == "__main__":
    combine_leaf_files()
    add_uuid()
    filter_leaves()
    generate_summary()

    # Log total cost results
    log(f"\n===== RESULTS =====", LOG_FILE)
    log(f"Total cost: ${cost_tracker.total_cost:.4f}", LOG_FILE)

    print(f"\n========== RESULTS ==========")
    print(f"Total cost: ${cost_tracker.total_cost:.4f}\n")

