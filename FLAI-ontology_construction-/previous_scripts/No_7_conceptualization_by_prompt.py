import json, os, tiktoken
from pathlib import Path
from openai import OpenAI               # new-style client
from dotenv import load_dotenv
ENC = tiktoken.get_encoding("cl100k_base")

JSON_FILE   = Path("./output/merged_entities.json")
MODEL       = "gpt-4o"             # adjust to your tier
TOK_LIMIT   = 7000                      # leave headroom for prompt + reply
CHUNK_TOKEN = 2000                      # ~2000-token payload chunk
OUT_DIR     = Path("ttl_parts")

load_dotenv(dotenv_path="../Backend/.env")
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

def n_tokens(txt:str)->int: 
    return len(ENC.encode(txt))

def chunk_list(items, key_fn, max_tokens):
    buf, buf_tok, block = [], 0, []
    for it in items:
        t = n_tokens(json.dumps(it, separators=(",",":")))
        if buf_tok + t > max_tokens and buf:
            block.append(buf)
            buf, buf_tok = [], 0
        buf.append(it); buf_tok += t
    if buf: block.append(buf)
    return block

def main():
    data = json.loads(JSON_FILE.read_text())
    ENT, PROP = list(data["entities"].values()), list(data["properties"].values())
    ent_chunks  = chunk_list(ENT,  lambda e:e["label"], CHUNK_TOKEN)
    prop_chunks = chunk_list(PROP, lambda p:p["label"], CHUNK_TOKEN)

    OUT_DIR.mkdir(exist_ok=True)
    counter = 1
    for e_chunk in ent_chunks:
        for p_chunk in prop_chunks:
            prompt_user = (
                f"ENTITIES = {json.dumps(e_chunk)}\n"
                f"PROPERTIES = {json.dumps(p_chunk)}"
            )
            messages=[{"role":"system","content":
"""You are an ontology engineer. I will send ENTITIES and PROPERTIES arrays.
Return Turtle triples for every item, no commentary, enclosed between:
### inizio ### and ### fine ###"""},
                      {"role":"user","content": prompt_user}]
            resp = client.chat.completions.create(
                model=MODEL,
                messages=messages,
                temperature=0.0,
                max_tokens=2048
            )
            ttl = resp.choices[0].message.content
            Path(OUT_DIR/f"ttl_{counter:03}.ttl").write_text(ttl)
            print("Saved", counter); counter += 1

if __name__ == "__main__":
    main()
