"""
Build FAISS vector indices for Knowledge Graph data.

Creates two indices:
1. leaf_nodes.index — 147 leaf nodes from government documents
2. ontology_classes.index — OWL classes from the flood ontology

Both use cosine similarity (L2-normalized vectors + IndexFlatIP).
"""

import json
import pickle
from pathlib import Path

import faiss
import numpy as np
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings
from rdflib import Graph, RDFS, OWL, RDF
from rdflib.term import BNode

KG_DIR = Path(__file__).resolve().parent
LEAF_JSON = KG_DIR / "all_leaf_gov_docu.json"
ONTOLOGY_TTL = KG_DIR / "final_ontology.ttl"


def load_leaf_nodes():
    """Load leaf node JSON and build text chunks + metadata."""
    with open(LEAF_JSON, "r", encoding="utf-8") as f:
        nodes = json.load(f)

    texts = []
    metadata = []
    for node in nodes:
        info_joined = "\n".join(node.get("information", []))
        text = (
            f"Concept: {node['concept']}\n"
            f"Description: {node['description']}\n"
            f"Evidence: {info_joined}"
        )
        texts.append(text)
        metadata.append({
            "uuid": node.get("uuid"),
            "label": node.get("label"),
            "parent_label": node.get("parent_label"),
            "concept": node.get("concept"),
            "description": node.get("description"),
            "information": node.get("information"),
            "source_file": node.get("source_file"),
            "source_link": node.get("source_link"),
        })

    return texts, metadata


def load_ontology_classes():
    """Parse TTL ontology and build text chunks + metadata for OWL classes."""
    g = Graph()
    g.parse(str(ONTOLOGY_TTL), format="ttl")
    print(f"Ontology parsed: {len(g)} triples")

    texts = []
    metadata = []
    for s in g.subjects(RDF.type, OWL.Class):
        if isinstance(s, BNode):
            continue
        uri = str(s)
        label = g.value(s, RDFS.label)
        comment = g.value(s, RDFS.comment)
        if not label and not comment:
            continue

        label_str = str(label) if label else ""
        comment_str = str(comment) if comment else ""
        text = f"Class: {label_str}\nDescription: {comment_str}"
        texts.append(text)
        metadata.append({
            "uri": uri,
            "label": label_str,
            "comment": comment_str,
        })

    return texts, metadata


def embed_texts(texts, batch_size=100):
    """Embed texts using OpenAI text-embedding-3-large in batches."""
    embedder = OpenAIEmbeddings(model="text-embedding-3-large")
    all_embeddings = []
    for i in range(0, len(texts), batch_size):
        batch = texts[i : i + batch_size]
        batch_embeddings = embedder.embed_documents(batch)
        all_embeddings.extend(batch_embeddings)
        print(f"  Embedded batch {i // batch_size + 1} ({len(batch)} texts)")
    return np.array(all_embeddings, dtype="float32")


def build_and_save_index(vectors, metadata, index_path, metadata_path):
    """L2-normalize vectors, build IndexFlatIP, and save index + metadata."""
    faiss.normalize_L2(vectors)
    dim = vectors.shape[1]
    index = faiss.IndexFlatIP(dim)
    index.add(vectors)
    faiss.write_index(index, str(index_path))
    with open(metadata_path, "wb") as f:
        pickle.dump(metadata, f)
    print(f"  Saved index ({index.ntotal} vectors, dim={dim}) -> {index_path.name}")
    print(f"  Saved metadata ({len(metadata)} entries) -> {metadata_path.name}")


def main():
    load_dotenv(dotenv_path=KG_DIR.parent.parent.parent / ".env")
    load_dotenv(dotenv_path=KG_DIR.parent.parent / ".env")

    # --- Leaf nodes ---
    print("\n=== Building leaf node index ===")
    leaf_texts, leaf_meta = load_leaf_nodes()
    print(f"Loaded {len(leaf_texts)} leaf nodes")
    leaf_vectors = embed_texts(leaf_texts)
    build_and_save_index(
        leaf_vectors,
        leaf_meta,
        KG_DIR / "leaf_nodes.index",
        KG_DIR / "leaf_metadata.pkl",
    )

    # --- Ontology classes ---
    print("\n=== Building ontology class index ===")
    onto_texts, onto_meta = load_ontology_classes()
    print(f"Loaded {len(onto_texts)} ontology classes")
    onto_vectors = embed_texts(onto_texts)
    build_and_save_index(
        onto_vectors,
        onto_meta,
        KG_DIR / "ontology_classes.index",
        KG_DIR / "ontology_classes_metadata.pkl",
    )

    # --- Summary ---
    print("\n=== Summary ===")
    print(f"Leaf node vectors:     {leaf_vectors.shape[0]}")
    print(f"Ontology class vectors: {onto_vectors.shape[0]}")
    print(f"Output directory:       {KG_DIR}")
    print("Done!")


if __name__ == "__main__":
    main()
