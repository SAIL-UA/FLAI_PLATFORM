# Import dependencies
import json
from pymilvus import connections, FieldSchema, CollectionSchema, DataType, Collection, utility

# Import utils
from utils import normalize_vector

# File paths
INPUT_EMBEDDINGS_FILE = "../outputs/embeddings.json"

# import os
import os

# Constants
MILVUS_HOST = os.getenv("MILVUS_HOST", "localhost")
MILVUS_PORT = os.getenv("MILVUS_PORT", "19530")
MILVUS_COLLECTION_NAME = "ontology_hierarchy"
EMBEDDING_DIM = 3072


def load_embeddings(embeddings):
    """
    Load embeddings into Milvus.
    """
    # Expected output
    print(f"\n====== Expected Output ======\n")
    print(f"Embeddings will be loaded into Milvus")
    print(f"Number of elements: {len(embeddings)}")

    # Initialize Milvus
    connections.connect("default", host=MILVUS_HOST, port=MILVUS_PORT)

    # Drop collection if it exists
    if utility.has_collection(MILVUS_COLLECTION_NAME):
        print(f"Collection {MILVUS_COLLECTION_NAME} already exists. Dropping...")
        utility.drop_collection(MILVUS_COLLECTION_NAME)
        print(f"Collection {MILVUS_COLLECTION_NAME} dropped")

    # Create schema
    fields = [
        FieldSchema(name="id", dtype=DataType.INT64, is_primary=True, auto_id=True),
        FieldSchema(name="label", dtype=DataType.VARCHAR, max_length=255),
        FieldSchema(name="embedding", dtype=DataType.FLOAT_VECTOR, dim=EMBEDDING_DIM),
    ]

    # Create collection
    collection_schema = CollectionSchema(fields=fields, description="Embeddings collection")
    collection = Collection(name=MILVUS_COLLECTION_NAME, schema=collection_schema)

    # Create index (needed for all vector fields - specifically for IP similarity)
    index_params = {
        "index_type": "HNSW",
        "metric_type": "IP",
        "params": {
            "M": 16, # Number of connections per node
            "efConstruction": 250, # Higher = more accurate, slower
        },
    }
    collection.create_index(field_name="embedding", index_params=index_params)

    # Add embeddings information to lists
    labels_list = []
    embeddings_list = []
    for embedding in embeddings:
        labels_list.append(embedding["label"])
        embeddings_list.append(normalize_vector(embedding["embedding"]))

    # Insert labels and embeddings into collection
    collection.insert([labels_list, embeddings_list])

    # Add collection to Milvus
    collection.load()

    # Results
    print(f"\n====== Results ======\n")
    print(f"Labels loaded: {len(labels_list)}")
    print(f"Embeddings loaded: {len(embeddings_list)}")
    print(f"Collection loaded: {MILVUS_COLLECTION_NAME}")


# If not imported as module, run script
if __name__ == "__main__":
    # Load embeddings
    with open(INPUT_EMBEDDINGS_FILE, "r") as f:
        embeddings = json.load(f)

    # Load embeddings into Milvus
    load_embeddings(embeddings)

    # Close connection
    connections.disconnect()