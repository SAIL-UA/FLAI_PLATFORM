# Import dependencies
from pymilvus import connections, FieldSchema, CollectionSchema, DataType, Collection, utility
from openai import OpenAI
from dotenv import load_dotenv
import os
import json

# Import utils
from utils import normalize_vector

# Load environment variables
load_dotenv()

# OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# File paths
INPUT_COMPETENCY_QUESTIONS_FILE = "../../output/competency_questions.json"
INPUT_ONTOLOGY_HIERARCHY_FILE = "../outputs/embeddings.json"
OUTPUT_FILE = "../outputs/milvus_rag.txt"

# Constants
MODEL = "text-embedding-3-large"
MILVUS_HOST = "localhost"
MILVUS_PORT = "19530"
MILVUS_COLLECTION_NAME = "ontology_hierarchy"

# Cost tracking
INPUT_TOKEN_COST = .00000013

def search_milvus(competency_questions, ontology_hierarchy, output_file, retrieval_count=3):

    # Output file introduction
    with open(output_file, "w") as f:
        f.write("===== MIVLUS RAG ANALYSIS =====\n\n")

    # Load collection
    connections.connect("default", host=MILVUS_HOST, port=MILVUS_PORT)
    collection = Collection(MILVUS_COLLECTION_NAME)

    # Cost tracking
    total_cost = 0
    
    # Iterate over competency questions
    count = 0
    for item in competency_questions:

        # Get question
        question = item.get("question")

        # Embed question
        try:
            response = client.embeddings.create(
                model=MODEL,
                input=question,
            )
            total_cost += response.usage.total_tokens * INPUT_TOKEN_COST
        except Exception as e:
            print(f"Error embedding question: {e}")
            continue

        # Get embedding
        embedded_question = response.data[0].embedding

        # Normalize embedding
        embedded_question = normalize_vector(embedded_question)

        # Search and get top 3 results
        search_params = {
            "metric_type": "IP",
            "params": {
                "nprobe": 10
                },
        }
        results = collection.search(
            data=[embedded_question],
            anns_field="embedding",
            param=search_params,
            limit=retrieval_count,
            output_fields=["label"],
        )

        
        # Get the results
        for result in results:
            output = []
            # Get item
            for hit in result:
                """
                # `hit` format
                [
                    {
                        "id": ___,
                        "distance": ___,
                        "entity": {
                            "label": ___,
                        }
                    }
                ]
                """
                # Get related information from json file
                label = hit.entity.get("label")
                similarity = (hit.distance * 100)

                # Get the full element information from ontology hierarchy
                element = next((item for item in ontology_hierarchy if item["label"] == label), None)
                if element is None:
                    print(f"Element {label} not found in ontology hierarchy")
                    continue
                description = element.get("description")
                level = element.get("level")
                subclass = element.get("subclass")
                superclass = element.get("superclass")

                # Output the results to output file
                output.append({
                    "retrieved_element": label,
                    "similarity": similarity,
                    "description": description,
                    "level": level,
                    "subclass": subclass,
                    "superclass": superclass,
                })

            # Write output to file
            with open(output_file, "a") as f:
                f.write(f"Question: {question}\n")
                for o in output:
                    f.write(f"\tRetrieved Label: {o['retrieved_element']}\n")
                    f.write(f"\tSimilarity: {o['similarity']:.4f}%\n")
                    f.write(f"\tDescription: {o['description']}\n")
                    f.write(f"\tLevel: {o['level']}\n")
                    f.write(f"\tSubclass: {o['subclass']}\n")
                    f.write(f"\tSuperclass: {o['superclass']}\n\n")

            count += 1

    # Results
    with open(output_file, "a") as f:
        f.write(f"\n====== Results ======\n")
        f.write(f"Total cost: ${total_cost:.4f}")
        f.write(f"Total questions: {count}")


# If not imported as module, run script
if __name__ == "__main__":
    # Load competency questions
    with open(INPUT_COMPETENCY_QUESTIONS_FILE, "r") as f:
        competency_questions = json.load(f)

    # Load ontology hierarchy
    with open(INPUT_ONTOLOGY_HIERARCHY_FILE, "r") as f:
        ontology_hierarchy = json.load(f)

    # Search Milvus
    print("Searching Milvus for ontology elements related to competency questions...")
    search_milvus(competency_questions=competency_questions, ontology_hierarchy=ontology_hierarchy, output_file=OUTPUT_FILE)
    print(f"Results written to {OUTPUT_FILE}")