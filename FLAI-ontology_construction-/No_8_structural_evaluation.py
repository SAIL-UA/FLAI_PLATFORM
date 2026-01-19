# Logical consistency, Structural quality metrics, Pitfall scan

import os, itertools
from pathlib import Path
from collections import defaultdict, Counter

import rdflib
from rdflib import RDF, RDFS, OWL, Namespace, Graph
import networkx as nx
from owlready2 import get_ontology, sync_reasoner
import json, requests

# Config
ONTO_PATH = Path("./output/Protege/Refined_flood_ontology.owl").resolve()
BASE_IRI  = "http://example.org/flood#"
FLOOD     = Namespace(BASE_IRI)

# Load OWL file (RDF/XML format)
g = rdflib.Graph().parse(str(ONTO_PATH), format="xml")  # explicitly declare format
print(f"Loaded {len(g):,} triples from {ONTO_PATH.name}")
# # load ttl file
# g = rdflib.Graph().parse(str(ONTO_PATH))
# print(f"Loaded {len(g):,} triples from {ONTO_PATH.name}")

# 1. logical consistency
print("\n1) Logical consistency")

try:
    onto = get_ontology(ONTO_PATH.as_uri()).load()   # ← local file
    with onto:
        sync_reasoner()                              # needs Java
    print("✔ No inconsistencies detected by HermiT.")
except Exception as e:
    print("⚠ Reasoner unavailable or error:", e)
    # fallback: explicit subclass-cycle check
    G = nx.DiGraph((s, o) for s,_,o in g.triples((None, RDFS.subClassOf, None)))
    cycles = list(nx.simple_cycles(G))
    if cycles:
        print("✘ Detected subclass cycles:", cycles)
    else:
        print("✔ No explicit subclass cycles.")

# 2. structural quality metrics
print("\n2) Structural quality")

classes = {c for c in g.subjects(RDF.type, OWL.Class)}
obj_props = {p for p in g.subjects(RDF.type, OWL.ObjectProperty)}
dt_props  = {p for p in g.subjects(RDF.type, OWL.DatatypeProperty)}

G_sub = nx.DiGraph((s, o) for s,o in g.subject_objects(RDFS.subClassOf)
                   if s in classes and o in classes)

roots = [c for c in classes if G_sub.in_degree(c) == 0]
depths = {}
for root in roots:
    for c,dist in nx.single_source_shortest_path_length(G_sub, root).items():
        depths[c] = max(dist, depths.get(c,0))

ontology_depth   = max(depths.values()) if depths else 0
avg_depth        = sum(depths.values())/len(depths) if depths else 0
breadth          = sum(G_sub.out_degree(r) for r in roots)
fan_out          = sum(G_sub.out_degree(c) for c in classes)/len(classes)

inheritance_rich = fan_out  # same formula in OntoQA
rel_rich         = len(obj_props)/(len(obj_props)+len(dt_props)
                                   or 1)  # avoid div/0

print(f"  • Ontology depth           : {ontology_depth}")
print(f"  • Average depth            : {avg_depth:.2f}")
print(f"  • Breadth (root children)  : {breadth}")
print(f"  • Fan-out / inheritance    : {fan_out:.2f}")
print(f"  • Relationship richness    : {rel_rich:.2f} "
      f"({len(obj_props)} object vs {len(dt_props)} datatype properties)")

# 3. pitfall scan
# --- Classes, Object Properties, Datatype Properties
classes = {s for s in g.subjects(RDF.type, OWL.Class)}
obj_props = {s for s in g.subjects(RDF.type, OWL.ObjectProperty)}
dt_props = {s for s in g.subjects(RDF.type, OWL.DatatypeProperty)}

print("3) Pitfall Detection (OOPS!-style)")

# --- 3.1: Missing labels
missing_labels = [s for s in classes.union(obj_props, dt_props)
                  if not list(g.objects(s, RDFS.label))]
print(f"  • Missing rdfs:label values     : {len(missing_labels)}")

# --- 3.2: Missing domain/range
missing_domain = [p for p in obj_props if not list(g.objects(p, RDFS.domain))]
missing_range = [p for p in obj_props if not list(g.objects(p, RDFS.range))]
print(f"  • Object properties w/o domain : {len(missing_domain)}")
for p in missing_domain:
    print(f"{p} — label: {list(g.objects(p, RDFS.label))}")
print(f"  • Object properties w/o range  : {len(missing_range)}")

# --- 3.3: Duplicate labels
labels = Counter(str(l) for l in g.objects(None, RDFS.label))
duplicate_labels = {lab: count for lab, count in labels.items() if count > 1}
print(f"  • Duplicate rdfs:label values  : {len(duplicate_labels)}")
if duplicate_labels:
    for label, count in duplicate_labels.items():
        print(f"     - '{label}' appears {count} times")

# --- 3.4: Multi-inheritance (cycles)
from networkx import DiGraph, simple_cycles
import networkx as nx

G_sub = DiGraph((s, o) for s, _, o in g.triples((None, RDFS.subClassOf, None)))
multi_inh = [c for c in classes if G_sub.out_degree(c) > 1]
print(f"  • Classes with multiple parents: {len(multi_inh)}")
