import os, json, tiktoken, time, pathlib
from dotenv import load_dotenv
from rdflib import Graph, Namespace, RDF, RDFS, OWL, Literal
from openai import OpenAI
import concurrent.futures as cf


MODEL            = "gpt-4o"   # or "gpt-4o-mini-deep-research-2025-06-26"
INPUT_FILE       = pathlib.Path("./kg/outputs/gov/filtered_leaf.json")
PROMPT_FILE      = pathlib.Path("./prompts/concept_prompt.txt")
OUTPUT_FILE      = pathlib.Path("./output/enriched_concepts.json")
MAX_RETRIES      = 2
SLEEP_BETWEEN    = 2.0      # seconds between retries
COST_PER_1K_TOKENS = 0.03  # Example cost per 1,000 tokens
THREADS = 3 

# load
blocks       = json.loads(INPUT_FILE.read_text(encoding="utf-8"))
prompt_tmpl  = PROMPT_FILE.read_text(encoding="utf-8")
load_dotenv(dotenv_path="../Backend/.env") 
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

results = []
total_cost = 0.0
total_time = 0.0

# helper fcuntion 
def calculate_tokens(text):
    """
    Calculate the number of tokens in a given text using tiktoken.
    """
    encoding = tiktoken.encoding_for_model(MODEL)
    return len(encoding.encode(text))

def calculate_cost(input_tokens, output_tokens):
    """
    Calculate the cost based on the number of input and output tokens.
    """
    total_tokens = input_tokens + output_tokens
    return (total_tokens / 1000) * COST_PER_1K_TOKENS

def process_block(blk):
    """Run one block through chat(); return [] on failure."""
    try:
        blk = normalize_hierarchy(blk)   
        return chat(blk)                 # chat() already returns a list
    except Exception as e:
        print(f"[WARN] {blk.get('uuid','?')[:8]} failed: {e}")
        return []

def normalize_hierarchy(blk: dict) -> dict:
    """
    Ensure the three hierarchy keys are set correctly.

    • If 'subclass' is missing or null  → label is a *sub-class* (no sub-sub-class)
    • Otherwise                        → label is a *sub-sub-class*
    """
    if not blk.get("subclass"):                # None, "", null, etc.
        blk["subclass"]      = blk["label"]    # label IS the subclass
        blk["sub-subclass"]  = None            # no sub-sub
    else:
        blk["subclass"]      = blk["subclass"] # keep as-is
        blk["sub-subclass"]  = blk["label"]    # label IS the sub-sub

    blk.setdefault("superclass", "N/A")
    return blk

def chat(block):
    """
    Send one hierarchical block to GPT, forcing a function call that returns
    an object {"concepts": [...]}.  Retries up to MAX_RETRIES on API errors.
    """
    global total_cost, total_time

    # build prompt
    system_msg  = prompt_tmpl.format(**block)
    messages = [
        {"role": "system", "content": system_msg},
        {"role": "user",   "content": "Please return the JSON array only."}
    ]

    # calculate input tokens
    input_tokens = sum(calculate_tokens(msg["content"]) for msg in messages)

    # define function schema
    fn_schema = {
        "name": "return_concepts",
        "description": "Return concepts extracted from the sentences",
        "parameters": {
            "type": "object",
            "properties": {
                "concepts": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "concept":      {"type": "string"},
                            "description":  {"type": "string"},
                            "category":     {
                                "type": "string",
                                "enum": ["concept", "instance"]
                            },
                            "sub-subclass": {"type": ["string", "null"]},
                            "subclass":     {"type": ["string", "null"]},
                            "superclass":   {"type": "string"}
                        },
                        "required": [
                            "concept", "description", "category",
                            "sub-subclass", "subclass", "superclass"
                        ]
                    }
                }
            },
            "required": ["concepts"]
        }
    }

    # call API with retry
    for attempt in range(1, MAX_RETRIES + 1):
        try:
            start_time = time.time()  # Start timing
            resp = client.chat.completions.create(
                model           = MODEL,
                temperature     = 0.01,
                messages        = messages,
                tools           = [{"type": "function", "function": fn_schema}],
                tool_choice     = {"type": "function", "function": {"name": "return_concepts"}},
                timeout         = 15,
            )
            end_time = time.time()  # End timing

            # Calculate processing time
            processing_time = end_time - start_time
            total_time += processing_time

            # Extract output tokens and calculate cost
            payload = json.loads(
                resp.choices[0].message.tool_calls[0].function.arguments
            )
            output_tokens = calculate_tokens(json.dumps(payload))
            total_cost += calculate_cost(input_tokens, output_tokens)

            return payload["concepts"]
        
        except Exception as e:
            if attempt == MAX_RETRIES:
                raise
            time.sleep(SLEEP_BETWEEN * attempt)

# main loop
def main():
    global total_cost, total_time, results

    # for blk in blocks:
    #     # fill missing keys so .format() never fails
    #     blk.setdefault("subclass", "N/A")
    #     blk.setdefault("sub-subclass", blk["label"])
    #     concepts = chat(blk)
    #     results.extend(concepts)
    with cf.ThreadPoolExecutor(max_workers=THREADS) as ex:
        # submit every block; map() yields results in submission order
        for concepts in ex.map(process_block, blocks):
            results.extend(concepts)

    # save
    OUTPUT_FILE.write_text(json.dumps(results, indent=2, ensure_ascii=False), "utf-8")
    print(f"✓ Wrote {len(results):,} new concepts → {OUTPUT_FILE}")
    print(f"Total cost: ${total_cost:.2f}")
    print(f"Total processing time: {total_time:.2f} seconds")

if __name__ == "__main__":
    main()
