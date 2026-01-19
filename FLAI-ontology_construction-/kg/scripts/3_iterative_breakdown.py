# Import dependencies
import json
from typing import List
from pydantic import Field, create_model, ValidationError
from openai import OpenAI
from dotenv import load_dotenv
import os
from concurrent.futures import ThreadPoolExecutor, as_completed
import threading

# Import helpers
from utils import CostTracker, log, make_request_with_backoff

# Load environment variables
load_dotenv()

# Create OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
MODEL = "gpt-4o-mini"

# Define constants
ONTOLOGY_HIERARCHY_FILE = '../outputs/ontology_hierarchy.json'
LOG_FILE = './3_logs.log' 
MAX_THREADS = 20

# Initialize cost tracker
cost_tracker = CostTracker(model=MODEL, log_file=LOG_FILE)

# Locks for threading
log_lock = threading.Lock()
cost_lock = threading.Lock()

# Get inputs
with open(ONTOLOGY_HIERARCHY_FILE, 'r') as f:
    ontology_hierarchy = json.load(f)
with open(LOG_FILE, 'w') as f:
    f.write("Iterative Breakdown\n")
    f.write("========================\n")
    f.write("\n\n")


def get_internal_list(level, ontology_hierarchy=ontology_hierarchy):
    internal_list = []
    for element in ontology_hierarchy:
        if element['level'] == level+1 and is_parent(element['label'], ontology_hierarchy=ontology_hierarchy):
            internal_list.append(element['label'])
    return internal_list


def get_leaf_list(level, ontology_hierarchy=ontology_hierarchy):
    leaf_list = []
    for element in ontology_hierarchy:
        if element['level'] == level+1 and not is_parent(element['label'], ontology_hierarchy=ontology_hierarchy):
            leaf_list.append(element['label'])
    return leaf_list


def get_class_list(level, ontology_hierarchy=ontology_hierarchy):
    class_list = set() # Prevents duplicates
    for element in ontology_hierarchy:
        if element['level'] == level:
                class_list.add(element['label'])
    return list(class_list)


def get_level_list(level):
    log(f"Fetching level {level} list from ../outputs/level{level}_internal.json...\n", LOG_FILE)
    with open(f"../outputs/level{level}_internal.json", 'r') as f:
        return json.load(f)


def generate_prompt_template(class_label, level, ontology_hierarchy=ontology_hierarchy):

    # Get level-X parent
    levelX_parent = format_parent_level(level)
    current_class = [e for e in ontology_hierarchy if e['label'] == class_label][0]

    # Introduction
    prompt = f"""
You are a structured analysis assistant trained to extract and categorize full, contextually meaningful sentences related to flood resilience in socioeconomically vulnerable communities.
The input consists of groups of sentences already categorized into the following internal class:

**{current_class['label']}**: {current_class['description']}

Your job is to categorize these sentences into the appropriate subclass-level entities using the following **subclass-level categories**:

### Subclass-level Categories:
"""
    
    # Elements contained in the internal class
    for element in ontology_hierarchy:
        if element['level'] == level+1 and element.get(levelX_parent) == current_class['label']:
            prompt += f"""- **{element['label']}**: {element['description']}\n"""
            
    # Instructions
    prompt += f"""
### ClassificationInstructions:
- Extract **clear, contextually meaningful, full sentences**.
- Do **not infer** unstated meaning — return only **explicit** mentions.
- A sentence may belong to more than one internal class if appropriate.
- If no sentence fits an internal class, return an empty list for that internal class.
- Format your response in **exactly** the structured format requested.
    - Return each sentence as a **plain string**, not wrapped in objects.

### Sentences to Classify:
"""
        
    return prompt


def generate_structured_output(class_label, level, ontology_hierarchy=ontology_hierarchy):

    # Get level-X parent
    levelX_parent = format_parent_level(level)
    current_class = [e for e in ontology_hierarchy if e['label'] == class_label][0]

    fields = {
        e['label']: (List[str], Field(description=e['description'], default_factory=list)) 
        for e in ontology_hierarchy
        if e['level'] == level+1 and e.get(levelX_parent) == current_class['label']
    }
    
    return create_model(f"StructuredOutput_{level}", **fields)


def process_single_node(level, prompt_template, structured_output, node, class_label):

    # Get sentences
    if level == 1:
        sentences = node['extracted_sentences'][class_label]
    else:
        sentences = node['information']

    if (len(sentences) == 0):
        return None
    
    # Generate prompt
    prompt = prompt_template
    output = []
    for sentence in sentences:
        prompt += f"""- {sentence}\n"""

    # Give sentences to LLM to extract subclass-level information
    with log_lock:
        log(f"[Thread {threading.current_thread().name}] Sending request to OpenAI...", LOG_FILE)
    try:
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
                        "name": "extract_class_information",
                        "description": "Classify flood-related sentences into class categories.",
                        "parameters": structured_output.model_json_schema()
                    }
                }
            ],
            tool_choice={
                "type": "function",
                "function": {
                    "name": "extract_class_information"
                }
            }
        )
        with log_lock:
            log(f"[Thread {threading.current_thread().name}] Response received.", LOG_FILE)
        with cost_lock:
            cost_tracker.track_cost(input_tokens=response.usage.prompt_tokens, output_tokens=response.usage.completion_tokens)
    except Exception as e:
        with log_lock:
            log(f"[Thread {threading.current_thread().name}] Error sending request to OpenAI: {e}", LOG_FILE)
        return None

    # Parse output
    try:
        tool_output = response.choices[0].message.tool_calls[0].function.arguments
        parsed_output = structured_output.model_validate_json(tool_output)
    except ValidationError as e:
        with log_lock:
            log(f"[Thread {threading.current_thread().name}] Error parsing output: {e}", LOG_FILE)
            log(f"[Thread {threading.current_thread().name}] Tool output: {tool_output}", LOG_FILE)
        return None

    # Add source information to output
    for key, value in parsed_output.model_dump().items():
        # Skip empty items
        if (len(value) == 0):
            continue
        if level == 1:
            source_type = node['type']
            source_file = node['file']
            source_link = node['link']
            source_chunk = node['chunk_number']
        else:
            source_type = node['source_type']
            source_file = node['source_file']
            source_link = node['source_link']
            source_chunk = node['source_chunk']
        item = {
            'label': key,
            'parent_label': class_label,
            'level': level+1,
            'information': value,
            'source_type': source_type,
            'source_file': source_file,
            'source_link': source_link,
            'source_chunk': source_chunk,
        }
        output.append(item)
    return output


def iterative_breakdown(level, ontology_hierarchy=ontology_hierarchy):

    # Set level cost to 0
    cost_tracker.section_cost = 0

    # Define output containers
    output_list = []

    # Get lists
    class_list = get_class_list(level, ontology_hierarchy=ontology_hierarchy) # Class names for all classes at this level
    level_list = get_level_list(level) # Actual extracted information for classes at this level

    # For every current level class, loop over the extracted sentences for that class and break down into next level classes
    for class_label in class_list:

        # Get all the nodes that belong to `class_label`
        if level == 1:
            nodes = level_list
        else:
            nodes = [node for node in level_list if node['label'] == class_label]
        
        # Check if this class has children (is_parent = True) - skip if it's a leaf node
        if not is_parent(class_label, ontology_hierarchy=ontology_hierarchy):
            log(f"Skipping {class_label} - it's a leaf node with no children.", LOG_FILE)
            print(f"Skipping {class_label} - it's a leaf node with no children.\n")
            continue
        if not nodes:
            log(f"No nodes found for {class_label}", LOG_FILE)
            print(f"No nodes found for {class_label}\n")
            continue

        print(f"Extracting information for class: {class_label}...")
        log(f"Extracting information for class: {class_label}...", LOG_FILE)
        prompt_template = generate_prompt_template(class_label=class_label, level=level, ontology_hierarchy=ontology_hierarchy)
        structured_output = generate_structured_output(class_label=class_label, level=level, ontology_hierarchy=ontology_hierarchy)
        
        # Log prompt and structured output information
        log(f"Class: {class_label}", LOG_FILE)
        log(f"Prompt Template: {prompt_template}", LOG_FILE)
        log(f"Structured Output:", LOG_FILE)
        log(f"{json.dumps(structured_output.model_json_schema(), indent=4)}", LOG_FILE)

        # Get a count of number of elements in the class
        if level == 1:
            total_elements = len([e for e in nodes if len(e['extracted_sentences']) > 0])
        else:
            total_elements = len([e for e in nodes if len(e['information']) > 0])
        processed_elements = 0

        # Iterate over class nodes
        with ThreadPoolExecutor(max_workers=MAX_THREADS) as executor:

            # Submit all tasks
            futures = {executor.submit(process_single_node,
                                       **{
                                           "level": level,
                                           "prompt_template": prompt_template,
                                           "structured_output": structured_output,
                                           "node": node,
                                           "class_label": class_label
                                       }): node for node in nodes}
            
            # Collect all results as they complete
            processed_elements = 0
            for f in as_completed(futures):
                try:
                    result = f.result()
                    if result is not None:
                        output_list.extend(result)
                    processed_elements += 1
                except Exception as e:
                    with log_lock:
                        log(f"[Thread {threading.current_thread().name}] Error: {e}", LOG_FILE)
                with log_lock:
                    log(f"[Thread {threading.current_thread().name}] Processed {processed_elements}/{total_elements} elements for {class_label}", LOG_FILE)
                    log(f"Total processed elements: {processed_elements}/{total_elements}", LOG_FILE)
            
        # Cost summary
        log(f"\n===== LEVEL {level}: {class_label} SUMMARY =====", LOG_FILE)
        log(f"Class: {class_label}", LOG_FILE)
        log(f"Total elements: {total_elements}", LOG_FILE)
        log(f"Processed elements: {processed_elements}", LOG_FILE)
        log(f"Level cost: ${cost_tracker.section_cost:.4f}", LOG_FILE)
        log(f"Total running cost: ${cost_tracker.total_cost:.4f}\n", LOG_FILE)
        print(f"\n===== LEVEL {level}: {class_label} SUMMARY =====")
        print(f"Class: {class_label}")
        print(f"Total elements: {total_elements}")
        print(f"Processed elements: {processed_elements}")
        print(f"Level cost: ${cost_tracker.section_cost:.4f}")
        print(f"Total running cost: ${cost_tracker.total_cost:.4f}")

    # Save to file
    save_to_file(data=output_list, level=level, ontology_hierarchy=ontology_hierarchy)


def save_to_file(data, level, ontology_hierarchy=ontology_hierarchy):
    # Get lists
    internal_list = get_internal_list(level, ontology_hierarchy=ontology_hierarchy)
    leaf_list = get_leaf_list(level, ontology_hierarchy=ontology_hierarchy)

    # Declare output containers
    leaf_output = []
    internal_output = []
    error_output = []

    # Save all data to a single file
    with open(f"../outputs/level{level+1}_all.json", 'w') as f:
        json.dump(data, f, indent=4)

    # Save internal and leaf data to separate files
    for d in data:
        if d['label'] in internal_list:
            internal_output.append(d)
        elif d['label'] in leaf_list:
            leaf_output.append(d)
        else:
            error_output.append(d)

    # Save internal and leaf data to separate files
    with open(f"../outputs/level{level+1}_internal.json", 'w') as f:
        json.dump(internal_output, f, indent=4)
    with open(f"../outputs/level{level+1}_leaf.json", 'w') as f:
        json.dump(leaf_output, f, indent=4)
    with open(f"../outputs/level{level+1}_error.json", 'w') as f:
        json.dump(error_output, f, indent=4)

    # Log results
    log(f"Level {level} results:", LOG_FILE)
    log(f"All: {len(data)} saved to ../outputs/level{level+1}_all.json", LOG_FILE)
    log(f"Internal: {len(internal_output)} saved to ../outputs/level{level+1}_internal.json", LOG_FILE)
    log(f"Leaf: {len(leaf_output)} saved to ../outputs/level{level+1}_leaf.json", LOG_FILE)
    log(f"Error: {len(error_output)} saved to ../outputs/level{level+1}_error.json", LOG_FILE)
    log(f"Level cost: ${cost_tracker.section_cost:.4f}", LOG_FILE)
    log(f"Total running cost: ${cost_tracker.total_cost:.4f}", LOG_FILE)

    # Print results
    print(f"Level {level} results:")
    print(f"All: {len(data)} saved to ../outputs/level{level+1}_all.json")
    print(f"Internal: {len(internal_output)} saved to ../outputs/level{level+1}_internal.json")
    print(f"Leaf: {len(leaf_output)} saved to ../outputs/level{level+1}_leaf.json")
    print(f"Error: {len(error_output)} saved to ../outputs/level{level+1}_error.json")
    print(f"Level cost: ${cost_tracker.section_cost:.4f}")
    print(f"Total running cost: ${cost_tracker.total_cost:.4f}")


def get_hierarchy_height(ontology_hierarchy=ontology_hierarchy):
    return max(element['level'] for element in ontology_hierarchy)


def format_parent_level(level):
    return f"level{level}_parent"


def is_parent(class_label, ontology_hierarchy=ontology_hierarchy):
    for element in ontology_hierarchy:
        if element['label'] == class_label:
            return element['is_parent']
    return False


# If not imported as module, run the script
if __name__ == "__main__":
    # Get hierarchy tree height
    height = get_hierarchy_height(ontology_hierarchy=ontology_hierarchy)
    print(f"Hierarchy height: {height}")
    for level in range(1, height):
        # Status
        print(f"Processing level {level}...")

        # Breakdown Iteratively
        iterative_breakdown(level, ontology_hierarchy=ontology_hierarchy)

