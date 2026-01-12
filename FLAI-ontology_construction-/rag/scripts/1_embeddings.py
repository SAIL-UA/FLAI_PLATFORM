# Import dependencies
import os
import json
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# File paths
INPUT_ONTOLOGY_JSON = "../../kg/outputs/ontology_hierarchy.json"
OUTPUT_FILE = "../outputs/embeddings.json"

# Constants
MODEL = "text-embedding-3-large"
INPUT_TOKEN_COST = .00000013

def generate_embeddings(ontology_hierarchy, output_file):
    """
    Generate embeddings for the ontology hierarchy.

    Args:
        ontology_hierarchy (dict): The ontology hierarchy.

    Returns:
        None: Embeddings are written to `output_file`.
    """
    # Expected output
    print(f"\n====== Expected Output ======\n")
    print(f"Embeddings will be written to {output_file}")
    print(f"Model: {MODEL}")
    print(f"Input token cost: ${INPUT_TOKEN_COST:.6f}")
    print(f"Output token cost: None (output is vector not token based)")
    print(f"Number of elements: {len(ontology_hierarchy)}")

    # Cost tracking
    total_cost = 0

    # Initialize embeddings
    embeddings = []
    count = 0
    for element in ontology_hierarchy:
        # Get description
        label = element.get("label") or element.get("element")
        description = element.get("description", "")

        # Generate embedding with large model
        try:
            response = client.embeddings.create(
                model=MODEL,
                input=f"{label}: {description}",
            )
            embedding = response.data[0].embedding
        except Exception as e:
            print(f"Error generating embedding for {label}: {e}")
            continue

        embeddings.append({
            "label": label,
            "embedding": embedding,
            "description": description,
            "level": element.get("level"),
            "subclass": element.get("subclass"),
            "superclass": element.get("superclass"),
        })
        total_cost += (response.usage.total_tokens * INPUT_TOKEN_COST)
        count += 1

    # Results
    print(f"\n====== Results ======\n")
    print(f"Generated {count} embeddings")
    print(f"Total cost: ${total_cost:.4f}") 

    # Write embeddings to file
    with open(output_file, "w") as f:
        json.dump(embeddings, f, indent=4)

    print(f"Embeddings written to {output_file}")


# If not imported as module, run script
if __name__ == "__main__":
    # Load files
    with open(INPUT_ONTOLOGY_JSON, "r") as f:
        ontology_hierarchy = json.load(f)

    # Gererate embeddings
    embeddings = generate_embeddings(ontology_hierarchy, OUTPUT_FILE)
