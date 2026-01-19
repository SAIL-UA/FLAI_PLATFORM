"""Embed Reddit graph node names into Milvus using OpenAI text-embedding-3-large."""

from __future__ import annotations

import os
import pickle
from pathlib import Path
from typing import List

import networkx as nx
import numpy as np
from openai import OpenAI
from pymilvus import (
    Collection,
    CollectionSchema,
    DataType,
    FieldSchema,
    connections,
    utility,
)
from dotenv import load_dotenv

# --- Constants ---
GRAPH_PATH = Path(__file__).parent / "graph.pkl"
MILVUS_HOST = "127.0.0.1"
MILVUS_PORT = "19530"
COLLECTION_NAME = "reddit_graph_nodes"
MODEL_NAME = "text-embedding-3-large"
EMBEDDING_DIM = 3072  # per OpenAI specs


def load_graph() -> nx.MultiDiGraph:
    if not GRAPH_PATH.exists():
        raise FileNotFoundError(f"Graph file not found: {GRAPH_PATH}")
    with GRAPH_PATH.open("rb") as f:
        graph = pickle.load(f)
    if not isinstance(graph, nx.MultiDiGraph):
        raise TypeError("graph.pkl must contain a networkx.MultiDiGraph.")
    return graph


def normalize_label(label: str) -> str:
    if not isinstance(label, str):
        label = str(label)
    return label


def ensure_collection() -> Collection:
    if utility.has_collection(COLLECTION_NAME):
        collection = Collection(COLLECTION_NAME)
        vector_field = next(
            (field for field in collection.schema.fields if field.dtype == DataType.FLOAT_VECTOR),
            None,
        )
        if vector_field is None or vector_field.params.get("dim") != EMBEDDING_DIM:
            raise ValueError(
                f"Incompatible embedding dimension in existing collection `{COLLECTION_NAME}`."
            )
        return collection

    fields = [
        FieldSchema("node_id", DataType.INT64, is_primary=True, auto_id=False),
        FieldSchema("node_name", DataType.VARCHAR, max_length=512),
        FieldSchema("embedding", DataType.FLOAT_VECTOR, dim=EMBEDDING_DIM),
    ]
    schema = CollectionSchema(fields, description="Reddit graph node embeddings")
    return Collection(name=COLLECTION_NAME, schema=schema)


def create_index(collection: Collection) -> None:
    if collection.has_index():
        return
    collection.create_index(
        field_name="embedding",
        index_params={
            "metric_type": "COSINE",
            "index_type": "IVF_FLAT",
            "params": {"nlist": 1024},
        },
    )


def embed_text(client: OpenAI, text: str) -> List[float]:
    response = client.embeddings.create(model=MODEL_NAME, input=text)
    embedding = np.asarray(response.data[0].embedding, dtype=np.float32)
    if embedding.size != EMBEDDING_DIM:
        raise RuntimeError("Embedding dimension mismatch.")
    norm = np.linalg.norm(embedding)
    if norm == 0:
        return embedding.tolist()
    return (embedding / norm).tolist()


def main() -> None:
    load_dotenv()
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY environment variable must be set.")
    client = OpenAI(api_key=api_key)

    print("Loading graph...")
    graph = load_graph()
    nodes = list(graph.nodes)
    print(f"Loaded graph with {len(nodes)} nodes.")

    print("Connecting to Milvus...")
    connections.connect(alias="default", host=MILVUS_HOST, port=MILVUS_PORT)
    collection = ensure_collection()

    print("Creating embeddings and inserting into Milvus (one by one)...")
    for idx, node in enumerate(nodes):
        node_name = normalize_label(node)
        embedding = embed_text(client, node_name)
        collection.insert([[idx], [node_name], [embedding]])
        if (idx + 1) % 50 == 0:
            print(f"Inserted {idx + 1} embeddings...")

    collection.flush()
    create_index(collection)
    collection.load()
    print(f"Finished inserting {len(nodes)} embeddings into `{COLLECTION_NAME}`.")


if __name__ == "__main__":
    main()