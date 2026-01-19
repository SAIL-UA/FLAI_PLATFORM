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
REFINED_TTL    = Path("./output/refined_flood_ontology.ttl")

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
            if ent["id"] in entities:
                # Preserve existing description if the new one is empty
                if "description" in ent and ent["description"]:
                    entities[ent["id"]]["description"] = ent["description"]
            else:
                entities[ent["id"]] = ent
        for prop in cq["properties"]:
            properties[prop["id"]] = prop
    return entities, properties

def build_llm_prompt(entities, properties):
    ent_lines = [f"- ENTITY {e['id']} (label={e.get('label','')}, description={e.get('description','')})"
                 for e in entities.values()]
    prop_lines = [f"- PROPERTY {p['id']} (domain={p['domain']}, range={p['range']})"
                  for p in properties.values()]
    ep_block = "\n".join(ent_lines + prop_lines)

    prompt_template = PROMPT_FILE.read_text()
    prompt = prompt_template.replace("<<<ENTITIES_AND_PROPERTIES>>>", ep_block)
    # print("Prompt being sent to LLM:\n", prompt)  #### Debug the prompt
    return prompt

def call_llm(prompt: str) -> dict:
    messages = [
        {"role": "system", "content": "You are a senior OWL-2 ontology engineer."},
        {"role": "user", "content": prompt}
    ]
    resp = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        temperature=0.2
    )
    content = resp.choices[0].message.content
    content = content.replace("```json", "").replace("```", "").strip()
    # print("Raw LLM output:\n", content)  ####

    try:
        return json.loads(content)
    except json.JSONDecodeError as e:
        print("Failed to parse JSON:", e)
        raise

def get_embedding(text):
    # Use OpenAI embedding API (or your own embedding model)
    response = client.embeddings.create(
        model="text-embedding-3-large", 
        input=text
    )
    return np.array(response.data[0].embedding)

def cosine_similarity(a, b):
    return np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b))

def filter_new_entities_by_embedding(new_entities, new_properties, existing_labels, threshold=0.7):
    existing_embeds = [get_embedding(label) for label in existing_labels]
    filtered_entities = []
    filtered_properties = []

    for ent in new_entities:
        ent_label = ent.get("label", ent["id"])
        ent_embed = get_embedding(ent_label)
        # print(f"Embedding for new entity '{ent_label}'")  #### Debug new entity label
        # print(f"Embedding for new entity '{ent_label}':", ent_embed)  #### new entity embedding

        sims = [cosine_similarity(ent_embed, ex_embed) for ex_embed in existing_embeds]
        # print(f"Similarity scores for '{ent_label}':", sims)  #### Debug similarity scores

        if not sims or max(sims) < threshold:
            # print('It is a new entity, adding to ontology.')  #### Debug decision 
            filtered_entities.append(ent)

    # Filter properties based on filtered entities
    filtered_entity_ids = {ent["id"] for ent in filtered_entities}
    for prop in new_properties:
        if prop["domain"] in filtered_entity_ids and prop["range"] in filtered_entity_ids:
            filtered_properties.append(prop)

    return filtered_entities, filtered_properties

def deduplicate_entities_by_embedding(entities, threshold):
    """
    Deduplicate entities based on the cosine similarity of their embeddings.
    Entities with similarity greater than the threshold will be considered duplicates.
    This function compares new entities with each other.
    """
    embeddings = []
    unique_entities = []
    removed_entities = []
    removal_log = []  # Collect logs of similar entities

    for i, ent in enumerate(entities):
        # Initialize is_duplicate for each entity
        is_duplicate = False

        # Combine label and description for embedding
        label = ent.get("label", "")
        description = ent.get("description", "")
        combined_text = f"{label} {description}".strip()
        # print('combined_text: ', combined_text)  #### Debug combined text

        # Get embedding for the combined text
        ent_embedding = get_embedding(combined_text)

        # Compare with embeddings of previously processed new entities
        for j, existing_embedding in enumerate(embeddings):
            similarity = cosine_similarity(ent_embedding, existing_embedding)
            # print("Comparing:",  ent['id'], unique_entities[j]['id'], "→ similarity:", similarity)  #### Debug comparison
            if similarity > threshold:
                # Log the similar entities and mark as duplicate
                removal_log.append(
                    f"Entities '{ent['id']}' and '{unique_entities[j]['id']}' are similar (similarity: {similarity:.2f}). Removing '{ent['id']}'."
                )
                is_duplicate = True

        # If the entity is a duplicate, add it to removed_entities but continue comparisons
        if is_duplicate:
            removed_entities.append(ent)
        else:
            embeddings.append(ent_embedding)
            unique_entities.append(ent)

    # Print all removal logs at the end
    print("\nSimilar Entities and Removed Entities:")
    for log in removal_log:
        print(log)

    print("\nFinal List of Removed Entities:")
    for removed in removed_entities:
        print(f"- {removed['id']} (label={removed.get('label', '')})")

    return unique_entities

# main function to run the ontology expansion
def main():
    # 1. read data
    entities, properties = load_entities_properties(ENTPROP_JSON)

    # 2. open initial ontology and expand
    g = Graph().parse(INIT_TTL)
    g.bind("flood", FLOOD)

    # Extract existing entity IDs, classes, and subclasses from the ontology
    existing_entity_ids = {str(s).split("#")[-1] for s, p, o in g.triples((None, RDF.type, OWL.Class))}
    existing_classes = {str(s).split("#")[-1] for s, p, o in g.triples((None, RDF.type, OWL.Class))}
    existing_subclasses = {str(o).split("#")[-1] for s, p, o in g.triples((None, RDFS.subClassOf, None))}
    # existing_parent_ids = {str(s).split("#")[-1] for s, p, o in g.triples((None, RDFS.subClassOf, None))}

    # Counters for tracking additions
    new_classes_count = 0
    new_subclasses_count = 0
    new_sub_subclasses_count = 0
    new_properties_count = 0

    # Filter new entities using embeddings
    new_entities = list(entities.values())
    new_properties = list(properties.values())
    filtered_entities, filtered_properties = filter_new_entities_by_embedding(new_entities, new_properties, existing_entity_ids)
    # print('filtered_entities: ', filtered_entities)  ####

    # Deduplicate new entities
    filtered_entities = deduplicate_entities_by_embedding(filtered_entities, threshold=0.71)

    # 3. build and send prompt
    prompt = build_llm_prompt({ent["id"]: ent for ent in filtered_entities}, {prop["id"]: prop for prop in filtered_properties})
    if n_tok(prompt) > TOK_LIMIT:
        raise ValueError("Prompt exceeds model token limit; shorten descriptions.")
    mapping = call_llm(prompt)

    # 4. Add/update entities (classes)
    for ent_map in mapping.get("entities", []):
        eid = ent_map["id"]
        parent_id = ent_map.get("parent")

        if eid in existing_entity_ids:  # Skip if entity already exists
            print(f"Entity '{eid}' already exists in the ontology. Skipping...")
            continue

        e_uri = FLOOD[eid]
        g.add((e_uri, RDF.type, OWL.Class))
        if "label" in ent_map:
            g.set((e_uri, RDFS.label, Literal(ent_map["label"])))
        if "description" in ent_map and ent_map["description"]:
            g.set((e_uri, RDFS.comment, Literal(ent_map["description"])))

        # Normalize case for comparison
        normalized_parent_id = parent_id.lower() if parent_id else None
        normalized_existing_classes = {cls.lower() for cls in existing_classes}

        # Check if parent exists and determine its type (class or subclass)
        if normalized_parent_id in normalized_existing_classes:
            # Parent is a class, add as a subclass
            g.add((e_uri, RDFS.subClassOf, FLOOD[parent_id]))
            new_subclasses_count += 1
        elif parent_id in existing_subclasses:
            # Parent is a subclass, add as a sub-subclass
            g.add((e_uri, RDFS.subClassOf, FLOOD[parent_id]))
            new_sub_subclasses_count += 1
        else:
            # Parent does not exist, add as a new class
            print(f"Parent entity: '{parent_id}' does not exist in the ontology.")
            new_classes_count += 1
        # print('existing_classes: ', existing_classes)  #### Debug existing classes

    # 5. Add/update object properties only (no entity/class logic)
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
        if "description" in prop_map and prop_map["description"]:
            g.set((p_uri, RDFS.comment, Literal(prop_map["description"])))

        new_properties_count += 1

    # 6. Save the refined ontology
    g.serialize(REFINED_TTL, format="turtle")
    print(f"Refined ontology saved → {REFINED_TTL.resolve()}  "
          f"({len(g)} triples)")
    
    # Print summary of additions
    print(f"Summary of additions:")
    print(f"New classes added: {new_classes_count}")
    print(f"New subclasses added: {new_subclasses_count}")
    print(f"New sub-subclasses added: {new_sub_subclasses_count}")
    print(f"New properties added: {new_properties_count}")

if __name__ == "__main__":
    main()
