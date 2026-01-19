import json, re, os
from pathlib import Path
import rdflib
from rdflib import Graph, RDF, RDFS, OWL, Namespace, URIRef, Literal
from itertools import combinations
import numpy as np
from dotenv import load_dotenv
from openai import OpenAI

# config 
load_dotenv(dotenv_path="../Backend/.env") 
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# ---------- paths ----------
INPUT_PATH     = Path("output/enriched_concepts.json")
OUTPUT_PATH    = Path("output/enriched_concepts_cleaned.json")
CONCEPTS_PATH  = Path("output/enriched_concepts_only.json")
INSTANCES_PATH = Path("output/enriched_instances_only.json")

ORIGINAL_TTL   = Path("output/Protege/Refined_flood_ontology.ttl")
OUTPUT_TTL     = Path("output/expanded_flood_ontology.ttl")

BASE_IRI = "http://example.org/flood#"
FLOOD    = Namespace(BASE_IRI)

# ---------- helpers ----------
def pascal_case(text: str) -> str:
    """
    Convert a free-text label to a valid URI fragment in PascalCase.
    If the text already looks like a Camel/Pascal identifier, keep it.
    """
    if " " not in text and text.isalnum():
        return text[0].upper() + text[1:]
    return "".join(w.capitalize() for w in re.split(r"[^A-Za-z0-9]+", text) if w)

def norm(txt: str) -> str:
    """case-fold & strip all non-alphanumerics → 'Flood Behavior' → 'floodbehavior'"""
    return re.sub(r'[^A-Za-z0-9]+', '', txt).lower()

def resolve_parent(label: str, label_to_uri: dict):
    """Return the URI of an EXISTING class that matches `label` (case-insensitive)."""
    return label_to_uri.get(norm(label))

def add_class(child_label: str, child_comment: str, parent_label: str, g: Graph, label_to_uri: dict, existing_uris: set):
    """Insert `child_label` under *existing* `parent_label`. Skip if parent missing."""
    parent_uri = resolve_parent(parent_label, label_to_uri)
    if parent_uri is None:                      # parent not in ontology → skip & warn
        print(f"⚠ Parent '{parent_label}' not found – '{child_label}' NOT added.")
        return

    child_fragment = pascal_case(child_label)
    child_uri      = URIRef(BASE_IRI + child_fragment)

    if str(child_uri) in existing_uris:         # already present
        return

    g.add((child_uri, RDF.type, OWL.Class))
    g.add((child_uri, RDFS.subClassOf, parent_uri))
    g.add((child_uri, RDFS.comment, Literal(child_comment)))
    g.add((child_uri, RDFS.label,   Literal(child_label)))
    existing_uris.add(str(child_uri))

def cosine_similarity(a, b):
    """Calculate the cosine similarity between two vectors."""
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

def get_embedding(text):
    response = client.embeddings.create(
        model="text-embedding-3-large",  # Specify the embedding model
        input=text
    )
    return np.array(response.data[0].embedding)

def deduplicate_concepts(concepts, threshold):
    """
    Deduplicate concepts based on the cosine similarity of their embeddings.
    """
    embeddings = {}
    unique_concepts = []
    removed_concepts = []
    removal_log = []

    # Generate embeddings for all concepts
    for concept in concepts:
        label = concept["concept"]
        description = concept.get("description", "")
        combined_text = f"{label} {description}".strip()
        embeddings[concept["concept"]] = get_embedding(combined_text)

    # Compare concepts pairwise
    for c1, c2 in combinations(concepts, 2):
        label1, label2 = c1["concept"], c2["concept"]
        similarity = cosine_similarity(embeddings[label1], embeddings[label2])
        if similarity >= threshold:
            removal_log.append(
                f"Concepts '{label1}' and '{label2}' are similar (similarity: {similarity:.2f}). Removing '{label2}'."
            )
            removed_concepts.append(c2)

    # Filter out removed concepts
    removed_labels = {c["concept"] for c in removed_concepts}
    unique_concepts = [c for c in concepts if c["concept"] not in removed_labels]

    # Log removed concepts
    print("\nSimilar Concepts and Removed Concepts:")
    for log in removal_log:
        print(log)

    # print("\nFinal List of Removed Concepts:")
    # for removed in removed_concepts:
    #     print(f"- {removed['concept']} (description={removed.get('description', '')})")

    # Print the number of deleted entities
    print(f"\nNumber of deleted entities: {len(removed_concepts)}")

    return unique_concepts

def main():
    # ---------- 1. load & clean ----------
    with INPUT_PATH.open(encoding="utf-8") as f:
        data = json.load(f)

    # fix accidental duplicates like {"sub-subclass": "Community", "subclass": "Community"}
    for item in data:
        if item.get("sub-subclass") == item.get("subclass"):
            item["sub-subclass"] = None

    with OUTPUT_PATH.open("w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print(f"✓ Cleaned file written to {OUTPUT_PATH}")

    # ---------- 2. split ----------
    concepts   = [d for d in data if d.get("category") == "concept"]
    instances  = [d for d in data if d.get("category") == "instance"]

    # Deduplicate concepts
    concepts = deduplicate_concepts(concepts, threshold=0.7)

    CONCEPTS_PATH.write_text(json.dumps(concepts,  indent=2, ensure_ascii=False), encoding="utf-8")
    INSTANCES_PATH.write_text(json.dumps(instances, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"✓ Concepts saved   → {CONCEPTS_PATH} ({len(concepts)} items)")
    print(f"✓ Instances saved  → {INSTANCES_PATH} ({len(instances)} items)")

    # ---------- 3. expand the ontology (NO accidental parents) ----------
    g = Graph()
    g.parse(ORIGINAL_TTL)

    # --- 3-A.  index every existing class by its rdfs:label --------------
    label_to_uri = {}
    for cls in g.subjects(RDF.type, OWL.Class):
        frag = cls.split('#')[-1]                    # FloodBehavior
        label_to_uri[norm(frag)] = cls

        for lbl in g.objects(cls, RDFS.label):       # Flood Behavior
            label_to_uri[norm(str(lbl))] = cls

    existing_uris = {str(u) for u in label_to_uri.values()}

    # --- 3-B.  integrate every new concept --------------------------------
    for c in concepts:
        new_lbl   = c["concept"].strip()
        comment   = c.get("description", "")
        parent_lbl = (
            c["subclass"] if c.get("sub-subclass") in (None, "", "null")
            else c["sub-subclass"]
        )
        add_class(new_lbl, comment, parent_lbl, g, label_to_uri, existing_uris)

    # --- 3-C.  serialise ----------------------------------------------------
    g.serialize(destination=OUTPUT_TTL, format="turtle")
    print(f"✓ Expanded ontology saved → {OUTPUT_TTL}")

if __name__ == "__main__":
    main()