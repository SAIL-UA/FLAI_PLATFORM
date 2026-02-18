"""
KG Router: Maps user queries to relevant ontology classes via concept extraction
and FAISS-based semantic matching.
"""

import json
import pickle
import sys
from pathlib import Path

import faiss
import numpy as np
from langchain_openai import OpenAIEmbeddings
from openai import OpenAI

KG_DIR = Path(__file__).parent

ONTOLOGY_INDEX_PATH = KG_DIR / "ontology_classes.index"
ONTOLOGY_METADATA_PATH = KG_DIR / "ontology_classes_metadata.pkl"

LEAF_INDEX_PATH = KG_DIR / "leaf_nodes.index"
LEAF_METADATA_PATH = KG_DIR / "leaf_metadata.pkl"


def extract_query_concepts(user_query: str, openai_api_key: str) -> list[str]:
    """Use GPT-4o to extract 2-3 core flood concepts/intents from the user query."""
    try:
        client = OpenAI(api_key=openai_api_key)
        response = client.chat.completions.create(
            model="gpt-4o",
            response_format={"type": "json_object"},
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a concept extraction assistant for a flood information system. "
                        "Given a user query about flooding, extract 2-3 core concepts or intents. "
                        "Focus on the key topics the user is asking about (e.g., demographics, "
                        "actions, hazard types, infrastructure). "
                        "Return JSON: {\"concepts\": [\"Concept1\", \"Concept2\"]}"
                    ),
                },
                {"role": "user", "content": user_query},
            ],
            temperature=0,
        )
        result = json.loads(response.choices[0].message.content)
        return result.get("concepts", [])
    except Exception as e:
        print(f"  Warning: concept extraction failed: {e}", file=sys.stderr)
        return []


def match_concepts_to_classes(
    concepts: list[str], openai_api_key: str
) -> list[dict]:
    """Match extracted concepts to ontology classes using FAISS similarity search."""
    if not concepts:
        return []

    # Load FAISS index and metadata
    if not ONTOLOGY_INDEX_PATH.exists() or not ONTOLOGY_METADATA_PATH.exists():
        print("  Warning: ontology index files not found.", file=sys.stderr)
        return []

    index = faiss.read_index(str(ONTOLOGY_INDEX_PATH))
    with open(ONTOLOGY_METADATA_PATH, "rb") as f:
        metadata = pickle.load(f)

    # Embed all concepts at once
    embedder = OpenAIEmbeddings(model="text-embedding-3-large", api_key=openai_api_key)
    concept_vectors = np.array(
        embedder.embed_documents(concepts), dtype="float32"
    )
    faiss.normalize_L2(concept_vectors)

    # Search for top-2 matches per concept
    k = 2
    scores, indices = index.search(concept_vectors, k)

    # Collect matches above threshold, deduplicating by URI
    threshold = 0.30
    seen_uris = set()
    matched_classes = []

    for concept_idx in range(len(concepts)):
        for rank in range(k):
            score = float(scores[concept_idx][rank])
            meta_idx = int(indices[concept_idx][rank])
            if score < threshold or meta_idx < 0:
                continue
            entry = metadata[meta_idx]
            uri = entry["uri"]
            if uri in seen_uris:
                continue
            seen_uris.add(uri)
            matched_classes.append({
                "label": entry["label"],
                "uri": uri,
                "comment": entry.get("comment", ""),
                "score": round(score, 4),
                "triggering_concept": concepts[concept_idx],
            })

    # Sort by score descending
    matched_classes.sort(key=lambda x: x["score"], reverse=True)
    return matched_classes


def retrieve_grounded_evidence(
    user_query: str, matched_classes: list[dict], openai_api_key: str
) -> list[dict]:
    """Drill down from matched ontology classes to concrete leaf node evidence."""
    if not LEAF_INDEX_PATH.exists() or not LEAF_METADATA_PATH.exists():
        print("  Warning: leaf node index files not found.", file=sys.stderr)
        return []

    # Load leaf FAISS index and metadata
    leaf_index = faiss.read_index(str(LEAF_INDEX_PATH))
    with open(LEAF_METADATA_PATH, "rb") as f:
        leaf_metadata = pickle.load(f)

    # Build parent label set from URI fragments (lowercased for case-insensitive matching)
    parent_labels = {uri.split("#")[-1].lower() for cls in matched_classes if (uri := cls.get("uri"))}

    # Build reverse map: parent_label_fragment -> triggering_concept
    parent_to_concept = {}
    for cls in matched_classes:
        uri = cls.get("uri", "")
        fragment = uri.split("#")[-1].lower() if uri else ""
        if fragment and fragment not in parent_to_concept:
            parent_to_concept[fragment] = cls.get("triggering_concept", "")

    # Embed user query
    embedder = OpenAIEmbeddings(model="text-embedding-3-large", api_key=openai_api_key)
    query_vector = np.array(
        embedder.embed_documents([user_query]), dtype="float32"
    )
    faiss.normalize_L2(query_vector)

    # Broad search
    k = min(20, leaf_index.ntotal)
    scores, indices = leaf_index.search(query_vector, k)

    # Build candidate list
    candidates = []
    for rank in range(k):
        idx = int(indices[0][rank])
        if idx < 0:
            continue
        meta = leaf_metadata[idx]
        candidates.append({
            "label": meta["label"],
            "parent_label": meta["parent_label"],
            "concept": meta.get("concept", ""),
            "description": meta.get("description", ""),
            "information": meta.get("information", []),
            "source_file": meta.get("source_file", ""),
            "source_link": meta.get("source_link", ""),
            "score": round(float(scores[0][rank]), 4),
            "grounded": meta["parent_label"].lower() in parent_labels,
            "triggering_concept": parent_to_concept.get(meta["parent_label"].lower(), ""),
        })

    # Filter to grounded results
    grounded = [c for c in candidates if c["grounded"]]

    if grounded:
        results = grounded[:5]
    else:
        # Fallback: top 3 ungrounded candidates
        print(
            "  Warning: no leaf nodes matched via class filter, using top-3 ungrounded.",
            file=sys.stderr,
        )
        results = candidates[:3]

    return results



def build_graph_paths(evidence: list[dict]) -> list[str]:
    """Build human-readable graph paths: UserConcept -> OntologyClass -> LeafConcept."""
    paths = []
    for ev in evidence:
        concept = ev.get("triggering_concept", "?")
        parent = ev.get("parent_label", "?")
        leaf = ev.get("label", "?")
        paths.append(f"{concept} -> {parent} -> {leaf}")
    return paths

def retrieve_kg_context(user_query: str, openai_api_key: str) -> dict:
    """Orchestrator: extract concepts from query and match to ontology classes."""
    print("\n[1.4] Retrieving relevant Knowledge Graph context...", file=sys.stderr)

    concepts = extract_query_concepts(user_query, openai_api_key)
    print(f"  Extracted concepts: {concepts}", file=sys.stderr)

    matched_classes = match_concepts_to_classes(concepts, openai_api_key)
    if matched_classes:
        print(
            f"  Matched {len(matched_classes)} ontology class(es): "
            f"{[c['label'] for c in matched_classes]}",
            file=sys.stderr,
        )
    else:
        print("  No relevant ontology classes matched.", file=sys.stderr)

    # Drill down to leaf node evidence
    evidence = retrieve_grounded_evidence(user_query, matched_classes, openai_api_key)
    if evidence:
        grounded_count = sum(1 for e in evidence if e["grounded"])
        print(
            f"  Retrieved {len(evidence)} leaf node(s) "
            f"({grounded_count} grounded, {len(evidence) - grounded_count} ungrounded).",
            file=sys.stderr,
        )
    else:
        print("  No leaf node evidence retrieved.", file=sys.stderr)

    graph_paths = build_graph_paths(evidence)
    return {
        "concepts": concepts,
        "matched_classes": matched_classes,
        "evidence": evidence,
        "graph_paths": graph_paths,
    }
