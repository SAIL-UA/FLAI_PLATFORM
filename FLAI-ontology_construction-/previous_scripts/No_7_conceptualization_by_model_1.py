# requirements: pip install sentence-transformers scikit-learn rdflib

import json, itertools, unicodedata, re
from pathlib import Path
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.cluster import AgglomerativeClustering
from rdflib import Graph, Namespace, RDF, RDFS, OWL, URIRef, Literal

BASE = "http://example.org/flood#"
ttl_in  = Path("./output/merged_conceptualization_by_model.ttl")
json_in = Path("./output/merged_entities.json")
ttl_out = Path("./output/conceptual_with_hierarchy.ttl")

# ----------------------------------------------------- util
def norm(txt):
    txt = unicodedata.normalize("NFKD", txt)
    txt = re.sub(r"[^A-Za-z0-9 ]", " ", txt)
    return re.sub(r"\s+", " ", txt).strip().lower()

# -------------------------------------------------- load
data = json.loads(json_in.read_text())
labels = [ent["label"] for ent in data["entities"].values()]
ids    = [ent["id"]    for ent in data["entities"].values()]

model = SentenceTransformer("all-MiniLM-L6-v2")
emb   = model.encode(labels, normalize_embeddings=True)

# --------------- hierarchical clustering (distance < 0.35) -
clust = AgglomerativeClustering(
    n_clusters=None, distance_threshold=0.35, metric="cosine", linkage="average"
).fit(emb)

clusters = {}
for idx, lab in enumerate(clust.labels_):
    clusters.setdefault(lab, []).append(idx)

parents = {}     # child_id -> parent_id
for members in clusters.values():
    if len(members) < 2:
        continue
    # pick parent = longest label
    head = max(members, key=lambda i: len(labels[i]))
    for m in members:
        if m != head:
            parents[ids[m]] = ids[head]

# --------------- lexical heuristic -------------------------
for child, parent in itertools.product(ids, ids):
    if child != parent and norm(parent) in norm(child):
        parents.setdefault(child, parent)

# -------------------------------------------------------- rdflib
g = Graph().parse(ttl_in)
EX = Namespace(BASE)
for child, parent in parents.items():
    g.add((EX[child], RDFS.subClassOf, EX[parent]))

g.serialize(ttl_out, format="turtle")
print("Hierarchy appended →", ttl_out)
