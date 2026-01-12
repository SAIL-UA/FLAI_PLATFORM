import json, datetime
from pathlib import Path
from rdflib import Graph, Namespace, RDF, RDFS, OWL, Literal, URIRef

JSON_FILE = Path("./output/merged_entities.json")
TTL_FILE  = Path("./output/merged_conceptualization_by_model.ttl")
BASE_IRI  = "http://example.org/flood#"

def uri(local): return URIRef(BASE_IRI + local)

g  = Graph()
EX = Namespace(BASE_IRI)
g.bind(":", EX)       # default prefix
g.bind("owl", OWL)

data = json.loads(JSON_FILE.read_text())

for ent in data["entities"].values():
    c = uri(ent["id"])
    g.add((c, RDF.type, OWL.Class))
    g.add((c, RDFS.label, Literal(ent["label"])))
    if ent.get("description"):
        g.add((c, RDFS.comment, Literal(ent["description"])))

for prop in data["properties"].values():
    p = uri(prop["id"])
    g.add((p, RDF.type, OWL.ObjectProperty))
    g.add((p, RDFS.label, Literal(prop["label"])))
    if prop.get("description"):
        g.add((p, RDFS.comment, Literal(prop["description"])))
    if prop.get("domain"):
        g.add((p, RDFS.domain, uri(prop["domain"])))
    if prop.get("range"):
        g.add((p, RDFS.range,  uri(prop["range"])))

# add ontology header
onto = URIRef(BASE_IRI.rstrip("#"))
g.add((onto, RDF.type, OWL.Ontology))
g.add((onto, OWL.versionInfo, Literal(data["meta"]["version"])))
g.add((onto, RDFS.comment,
       Literal(f"Generated automatically on {datetime.date.today()}")))

g.serialize(TTL_FILE, format="turtle")
print("Turtle written →", TTL_FILE)
