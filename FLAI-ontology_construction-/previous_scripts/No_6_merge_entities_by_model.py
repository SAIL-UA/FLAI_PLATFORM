import json, datetime, re
from pathlib import Path
from collections import defaultdict
from rapidfuzz import fuzz

# CONFIG
CQ_FILE       = Path("./output/extracted_entities_from_CQs.json")
RES_FILE      = Path("./output/enhanced_entities_from_resource.json")
OUT_FILE      = Path("./output/merged_entities.json")
FUZZY_THRESH  = 80  # 0–100, lower ⇒ more aggressive merging

# HELPERS
def norm(text: str) -> str:
    """lower-case, spaces→single space, strip punctuation for robust matching."""
    return re.sub(r"[^\w\s]", "", text or "").lower().strip()

def merge_lists(a: list, b: list) -> list:
    """Return sorted list with duplicates removed."""
    return sorted(set(a) | set(b))

# 1. LOAD & FLATTEN
print("Loading files …")
cq_raw   = json.loads(CQ_FILE.read_text())
res_raw  = json.loads(RES_FILE.read_text())

entities, properties = [], []

# ---- CQ-side ---------------------------------------------------------------
for cq_dict in cq_raw:
    cq_id, payload = list(cq_dict.items())[0]
    for ent in payload["entities"]:
        ent = ent.copy()
        ent.setdefault("related_cqs", []).append(cq_id)
        ent.setdefault("source", "CQ")
        entities.append(ent)
    for prop in payload["properties"]:
        prop = prop.copy()
        prop.setdefault("related_cqs", []).append(cq_id)
        prop.setdefault("source", "CQ")
        properties.append(prop)

# ---- Resource-side ---------------------------------------------------------
for batch in res_raw:
    entities.extend(batch["new_entities"])
    properties.extend(batch["new_properties"])

print(f"   » collected  entities: {len(entities):>4}  properties: {len(properties):>4}")

# 2. DEDUPLICATE / MERGE  — ENTITIES
print("Merging entities …")
entity_map = {}      # label_norm  -> canonical dict
alias_map  = {}      # original label_norm -> canonical label_norm (for look-ups)

for ent in entities:
    label = ent["label"]
    key   = norm(label)

    # ---- fuzzy match with existing canonical labels ------------------------
    match = None
    for canon_label in entity_map:
        if fuzz.ratio(key, canon_label) >= FUZZY_THRESH:
            match = canon_label
            break

    canonical = match or key          # new concept or merge into match
    target = entity_map.setdefault(canonical, {
        "id"          : ent.get("id") or label.replace(" ", ""),
        "label"       : label,
        "description" : "",
        "sources"     : [],
        "related_cqs" : []
    })

    # ---- merge fields ------------------------------------------------------
    if ent.get("description") and not target["description"]:
        target["description"] = ent["description"]
    target["sources"]     = merge_lists(target["sources"],     [ent.get("source","")])
    target["related_cqs"] = merge_lists(target["related_cqs"], ent.get("related_cqs",[]))

    alias_map[key] = canonical   # for property domain/range rewrite later

print(f"   » unique entities: {len(entity_map)}")

# 3. DEDUPLICATE / MERGE  — PROPERTIES
print("Merging properties …")
prop_map = {}   # composite key "label|domain|range" (normed) -> canonical dict

def prop_key(p):
    dom = norm(p.get("domain",""))
    rng = norm(p.get("range",""))
    return f"{norm(p['label'])}|{dom}|{rng}"

for prop in properties:
    # normalise domain/range labels to canonical entity keys if possible
    for role in ("domain","range"):
        if prop.get(role):
            prop[role] = entity_map.get(alias_map.get(norm(prop[role]),""), {}).get("label", prop[role])

    key = prop_key(prop)
    target = prop_map.setdefault(key, {
        "id"          : prop.get("id") or prop["label"].replace(" ", ""),
        "label"       : prop["label"],
        "domain"      : prop.get("domain"),
        "range"       : prop.get("range"),
        "description" : "",
        "sources"     : [],
        "related_cqs" : []
    })

    if prop.get("description") and not target["description"]:
        target["description"] = prop["description"]
    target["sources"]     = merge_lists(target["sources"],     [prop.get("source","")])
    target["related_cqs"] = merge_lists(target["related_cqs"], prop.get("related_cqs",[]))

print(f"   » unique properties: {len(prop_map)}")

# 4. WRITE OUTPUT
out_json = {
    "meta": {
        "version"   : "0.3",
        "generated" : datetime.date.today().isoformat(),
        "entity_cnt": len(entity_map),
        "property_cnt": len(prop_map)
    },
    "entities": entity_map,
    "properties": prop_map
}

OUT_FILE.write_text(json.dumps(out_json, indent=2))
print(f"Saved → {OUT_FILE.resolve()}")
