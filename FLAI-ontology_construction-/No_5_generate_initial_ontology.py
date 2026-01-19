import os, json, re, textwrap, tiktoken
from pathlib import Path
from dotenv import load_dotenv
from rdflib import Graph, Namespace, RDF, RDFS, OWL, Literal
from openai import OpenAI
import numpy as np

# config 
load_dotenv(dotenv_path="../Backend/.env") 
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

BASE_IRI     = "http://example.org/flood#"
TTL_PATH     = Path("./output/initial_flood_ontology.ttl")   # file to create / update
PROMPT_FILE  = Path("./prompts/describe_classes.txt")
MODEL        = "gpt-4o"  
BATCH_SIZE   = 25              # classes per API call
TOK_LIMIT    = 8000

ENC = tiktoken.get_encoding("cl100k_base")
def n_tok(txt: str) -> int: 
    return len(ENC.encode(txt))

# helper: build + call prompt
def build_prompt(batch):
    lines = [f"- id: {c['id']}, label: {c['label']}, parent: {c['parent']}"
            for c in batch]
    tmpl = PROMPT_FILE.read_text()
    return tmpl.replace("<<<CLASS_LIST>>>", "\n".join(lines))

def call_llm(prompt):
    resp = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a senior OWL ontology engineer."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.1
    )

    results = resp.choices[0].message.content
    results = results.replace("```json", "").replace("```", "").strip()

    try:
        return json.loads(results)
    except json.JSONDecodeError as e:
        print("Failed to parse JSON:", e)
        raise

def main():
    # Initialize counters
    class_count = 0
    subclass_count = 0
    property_count = 0

    # STEP 1: build / load ontology 
    FLOOD = Namespace(BASE_IRI)
    g = Graph()
    if TTL_PATH.exists():
        g.parse(TTL_PATH)
    else:
        # create the six top classes and explicit subclasses 
        top_classes = {
            "TypesOfFloods": ["CoastalFlood", "RiverFlood", "FlashFlood", "UrbanFlood"],
            "FloodPhases": ["PreFloodPreparedness", "DuringFloodResponse", "PostFloodRecovery"],
            "Impacts": ["SocialImpact", "EconomicImpact", "HealthImpact", "InfrastructuralImpact"],
            "SocioeconomicVulnerabilityFactors": ["Poverty", "Age", "Disabilities", "LanguageBarriers", "HousingConditions"],
            "EnvironmentalContexts": ["LocalPrecipitationPatterns", "LandCover", "Topography", "GeographicFactors"],
            "CommunityResilienceMeasures": ["PreparednessActions", "CommunityAwarenessInitiatives", "EvacuationCapacities", "TrustInWarningSystems"]
        }

        g.bind("flood", FLOOD)
        for top, subs in top_classes.items():
            top_uri = FLOOD[top]
            g.add((top_uri, RDF.type, OWL.Class))
            g.add((top_uri, RDFS.label, Literal(top)))
            class_count += 1  # Increment class counter
            for sub in subs:
                sub_uri = FLOOD[sub]
                g.add((sub_uri, RDF.type, OWL.Class))
                g.add((sub_uri, RDFS.subClassOf, top_uri))
                g.add((sub_uri, RDFS.label, Literal(sub)))
                subclass_count += 1  # Increment subclass counter

        onto = FLOOD[""]
        g.add((onto, RDF.type, OWL.Ontology))
        g.add((onto, RDFS.comment, Literal(
            "Initial ontology schema for flood resilience storytelling.")))

    # STEP 2: gather classes needing comments
    classes = []
    for cls in g.subjects(RDF.type, OWL.Class):
        if (cls, RDFS.comment, None) in g:
            continue
        label = g.value(cls, RDFS.label) or cls.split("#")[-1]
        parent = g.value(cls, RDFS.subClassOf)
        parent_label = g.value(parent, RDFS.label) if parent else ""
        classes.append({"id": cls.split("#")[-1],
                        "label": str(label),
                        "parent": str(parent_label)})

    print(f"{len(classes)} classes to describe.")

    # STEP 3: batch through LLM 
    descs = {}
    for i in range(0, len(classes), BATCH_SIZE):
        batch = classes[i:i+BATCH_SIZE]
        prompt = build_prompt(batch)
        if n_tok(prompt) > TOK_LIMIT:
            raise ValueError("Prompt too long; lower BATCH_SIZE.")
        data = call_llm(prompt)
        for item in data["descriptions"]:
            descs[item["id"]] = item["comment"]

    # STEP 4: add comments to graph
    for cid, comm in descs.items():
        g.add((FLOOD[cid], RDFS.comment, Literal(comm)))

    # STEP 5: serialise 
    TTL_PATH.parent.mkdir(parents=True, exist_ok=True)
    g.serialize(TTL_PATH, format="turtle")
    print(f"Ontology saved with descriptions → {TTL_PATH.resolve()}  ({len(g)} triples)")

    # Print summary of additions
    print(f"Summary of additions:")
    print(f"Classes added: {class_count}")
    print(f"Subclasses added: {subclass_count}")
    print(f"Properties added: {property_count}")

if __name__ == "__main__":
    main()
