# Import dependencies
import json
import os
import random

# Import helpers
from utils import log

# Define number of entities to map relationships between
MAX_ENTITIES = 3309
COST_PER_CALL = 0.0002

# Define output files
LOG_FILE = './6_logs.log'
RELATIONSHIPS_FILE = '../outputs/ontology_relationships.json'
ENTITIES_FILE = '../outputs/all_leaf.json'
BATCH_SIZE = 5

# Load files
with open(RELATIONSHIPS_FILE, 'r') as f:
    relationships = json.load(f)
with open(ENTITIES_FILE, 'r') as f:
    entities = json.load(f)
    total_entities = len(entities)
    entities = random.sample(entities, MAX_ENTITIES)
with open(LOG_FILE, 'w') as f:
    f.write("Prediction for calls to map relationships between entities\n")
    f.write(f"Number of entities: {len(entities)}/{total_entities}\n")
    f.write(f"Number of relationships: {len(relationships)}\n\n\n")


def get_entities(label: str, entities: list[dict] = entities):
    return [entity for entity in entities if entity['label'] == label]


def chunk_cross_product(domain_entities: list[dict], range_entities: list[dict], size: int = 3) -> list[tuple[list[dict], list[dict]]]:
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


def predict_calls(relationships: list[dict]):
    # For each relationship
    total_calls = 0
    for relationship in relationships:
        # Get a list of domain and range entities
        domain_entities = get_entities(relationship['domain'])
        range_entities = get_entities(relationship['range'])
        # Get all possible combinations of entities using cross product (chunked)
        combinations = chunk_cross_product(domain_entities=domain_entities, range_entities=range_entities, size=BATCH_SIZE)
        total_calls += len(combinations)
        # For each combination
        log(f"Relationship: {relationship['name']}", LOG_FILE)
        log(f"Domain entities: {len(domain_entities)}", LOG_FILE)
        log(f"Range entities: {len(range_entities)}", LOG_FILE)
        log(f"Calls: {len(combinations)}\n", LOG_FILE)

    # Log total calls and cost
    log("\n===== RESULTS =====", LOG_FILE)
    log(f"Total calls: {total_calls}", LOG_FILE)
    log(f"Total cost: {(total_calls * COST_PER_CALL):.4f}\n", LOG_FILE)

    # Print total calls and cost
    print("\n===== RESULTS =====")
    print(f"Number of entities: {len(entities)}/{total_entities}")
    print(f"Number of relationships: {len(relationships)}")
    print(f"Total calls: {total_calls}")
    print(f"Total cost: {(total_calls * COST_PER_CALL):.4f} (assuming ${COST_PER_CALL} cost per call)\n")


# If not imported as module, run the main function
if __name__ == "__main__":
    predict_calls(relationships=relationships)
    
