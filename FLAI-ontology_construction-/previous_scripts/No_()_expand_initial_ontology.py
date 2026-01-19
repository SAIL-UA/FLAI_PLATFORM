import os, json, re, textwrap, tiktoken
from pathlib import Path
from dotenv import load_dotenv
from rdflib import Graph, Namespace, RDF, RDFS, OWL, Literal
from openai import OpenAI
import numpy as np

# config 
load_dotenv(dotenv_path="../Backend/.env") 
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

MODEL          = "gpt-4o"
PROMPT_FILE    = Path("./prompts/expand_ontology.txt")
INIT_TTL       = Path("./output/initial_flood_ontology.ttl")
ENTPROP_JSON   = Path("./output/extracted_entities_from_CQs.json")
REFINED_TTL    = Path("./output/refined_ontology.ttl")

BASE_IRI       = "http://example.org/flood#"
FLOOD          = Namespace(BASE_IRI)
ENC            = tiktoken.get_encoding("cl100k_base")
TOK_LIMIT      = 8000   # model context window

# utility helpers 
def n_tok(txt: str) -> int:
    return len(ENC.encode(txt))

def load_entities_properties(path: Path):
    """Flatten the JSON extracted from multiple CQs."""
    with open(path, "r") as f:
        data = json.load(f)

    entities = {}
    properties = {}
    for cq_block in data:
        cq = list(cq_block.values())[0]  # each item has one CQ dict
        for ent in cq["entities"]:
            entities[ent["id"]] = ent
        for prop in cq["properties"]:
            properties[prop["id"]] = prop
    return entities, properties

def build_llm_prompt(entities, properties):
    ent_lines = [f"- ENTITY {e['id']}: {e.get('label','')} — {e.get('description','')}"
                 for e in entities.values()]
    prop_lines = [f"- PROPERTY {p['id']} (domain={p['domain']}, range={p['range']})"
                  for p in properties.values()]
    ep_block = "\n".join(ent_lines + prop_lines)

    prompt_template = PROMPT_FILE.read_text()
    return prompt_template.replace("<<<ENTITIES_AND_PROPERTIES>>>", ep_block)

def call_llm(prompt: str) -> dict:
    messages = [
        {"role": "system", "content": "You are a senior OWL-2 ontology engineer."},
        {"role": "user", "content": prompt}
    ]
    resp = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0.0
    )
    content = resp.choices[0].message.content
    content = content.replace("```json", "").replace("```", "").strip()

    try:
        return json.loads(content)
    except json.JSONDecodeError as e:
        print("Failed to parse JSON:", e)
        raise

def get_embedding(text):
    # Use OpenAI embedding API (or your own embedding model)
    response = client.embeddings.create(
        model="text-embedding-3-small",  # or another embedding model
        input=text
    )
    return np.array(response.data[0].embedding)

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

def filter_new_entities_by_embedding(new_entities, existing_labels, threshold=0.8):
    existing_embeds = [get_embedding(label) for label in existing_labels]
    filtered = []
    for ent in new_entities:
        ent_label = ent.get("label", ent["id"])
        ent_embed = get_embedding(ent_label)
        sims = [cosine_similarity(ent_embed, ex_embed) for ex_embed in existing_embeds]
        if not sims or max(sims) < threshold:
            filtered.append(ent)
    return filtered

# main function to run the ontology expansion
def main():
    # 1. read data
    entities, properties = load_entities_properties(ENTPROP_JSON)

    # 2. open initial ontology and expand
    g = Graph().parse(INIT_TTL)
    g.bind("flood", FLOOD)

    # get all existing class labels from initial ontology
    existing_labels = [
        str(label)
        for _, _, label in g.triples((None, RDFS.label, None))
    ]
    # print('existing_labels: ', len(existing_labels)) ####

    # 3. filter new entities by embedding similarity BEFORE building prompt
    filtered_entities_list = filter_new_entities_by_embedding(
        list(entities.values()), existing_labels, threshold=0.9
    )

    # Rebuild the entities dict with only filtered entities
    filtered_entities = {ent["id"]: ent for ent in filtered_entities_list}

    # 4. build and send prompt
    prompt = build_llm_prompt(filtered_entities, properties)
    if n_tok(prompt) > TOK_LIMIT:
        raise ValueError("Prompt exceeds model token limit; shorten descriptions.")
    mapping = call_llm(prompt)
    print('mapping:', json.dumps(mapping, indent=2))  ####

    # 5. Add classes with subclass links (only filtered new entities)
    for ent_map in mapping["entities"]:
        cid = ent_map["id"]
        parent = ent_map["parent"]
        c_uri, p_uri = FLOOD[cid], FLOOD[parent]

        g.add((c_uri, RDF.type, OWL.Class))
        if (c_uri, RDFS.subClassOf, None) not in g:
            g.add((c_uri, RDFS.subClassOf, p_uri))
        if (c_uri, RDFS.label, None) not in g and cid in entities:
            g.add((c_uri, RDFS.label, Literal(entities[cid].get("label", cid))))

    # 6. Add / update object properties
    for prop_map in mapping["properties"]:
        pid  = prop_map["id"]
        dom  = prop_map["domain"]
        rng  = prop_map["range"]
        p_uri = FLOOD[pid]

        g.add((p_uri, RDF.type, OWL.ObjectProperty))
        g.set((p_uri, RDFS.domain, FLOOD[dom]))
        g.set((p_uri, RDFS.range,  FLOOD[rng]))
        if pid in properties:
            g.set((p_uri, RDFS.label, Literal(properties[pid].get("label", pid))))

    # 7. Save the refined ontology
    g.serialize(REFINED_TTL, format="turtle")
    print(f"Refined ontology saved → {REFINED_TTL.resolve()}  "
          f"({len(g)} triples)")

if __name__ == "__main__":
    main()
