# Requirements: pip install rdflib
from rdflib import Graph, Namespace, RDF, RDFS, OWL, Literal
from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv
import os, json, tiktoken

# config 
load_dotenv(dotenv_path="../Backend/.env") 
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

BASE = "http://example.org/flood#"
g = Graph()
FLOOD = Namespace(BASE)
g.bind("flood", FLOOD)

# Define top-level classes
top_classes = {
    "TypesOfFloods": ["CoastalFlood", "RiverineFlood", "FlashFlood", "UrbanFlood"],
    "FloodPhases": ["PreFloodPreparedness", "DuringFloodResponse", "PostFloodRecovery"],
    "Impacts": ["SocialImpact", "EconomicImpact", "HealthImpact", "InfrastructuralImpact"],
    "SocioeconomicVulnerabilityFactors": ["Poverty", "Age", "Disabilities", "LanguageBarriers", "HousingConditions"],
    "EnvironmentalContexts": ["LocalPrecipitationPatterns", "LandCover", "Topography", "GeographicFactors"],
    "CommunityResilienceMeasures": ["PreparednessActions", "CommunityAwarenessInitiatives", "EvacuationCapacities", "TrustInWarningSystems"]
}

# Create top-level classes and subclasses explicitly
for top_cls, subclasses in top_classes.items():
    top_uri = FLOOD[top_cls]
    g.add((top_uri, RDF.type, OWL.Class))
    g.add((top_uri, RDFS.label, Literal(top_cls)))

    # Add subclasses explicitly
    for sub_cls in subclasses:
        sub_uri = FLOOD[sub_cls]
        g.add((sub_uri, RDF.type, OWL.Class))
        g.add((sub_uri, RDFS.subClassOf, top_uri))
        g.add((sub_uri, RDFS.label, Literal(sub_cls)))

# Add ontology metadata
onto = FLOOD[""]
g.add((onto, RDF.type, OWL.Ontology))
g.add((onto, RDFS.comment, Literal(
    "Initial ontology schema created from ontology scope document, "
    "covering key concepts crucial for flood resilience storytelling.")))

# Serialize and save the ontology
output_path = Path("./output/initial_flood_ontology.ttl")
g.serialize(destination=output_path, format="turtle")
print(f"Initial flood ontology created and saved at {output_path.resolve()}")
