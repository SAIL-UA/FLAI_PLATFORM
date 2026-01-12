from rdflib import Graph, RDFS, RDF, OWL

# Use raw string (r"") or double backslashes for Windows paths
input_path = r"C:\cygwin64\home\caleb\ALA-AI\FLAI\FLAI-ontology_construction-\output\refined_flood_ontology.ttl"
output_path = r"C:\cygwin64\home\caleb\ALA-AI\FLAI\FLAI-ontology_construction-\output\tmp_visualize.ttl"

# Load original ontology
g = Graph()
g.parse(input_path, format="turtle")

# Define predicates to keep
allowed_predicates = {RDFS.subClassOf, RDFS.label}
filtered = Graph()

# Filter triples
for s, p, o in g:
    if (
        p in allowed_predicates
        or (p == RDF.type and o == OWL.Class)
    ):
        filtered.add((s, p, o))

# Save filtered ontology
filtered.serialize(destination=output_path, format="turtle")
print(f"Filtered ontology saved to: {output_path}")
