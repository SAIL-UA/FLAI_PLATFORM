import json
from textwrap import indent
import tiktoken
from openai import OpenAI
from dotenv import load_dotenv
from pathlib import Path
import os

# Configuration
JSON_PATH         = Path("./output/extracted_knowledge.json") 
CQS_PATH          = Path("./output/competency_questions.json")
OUTPUT_DIR        = Path("./prompts/No_5_prompts")
OUTPUT_ENHANCED_DIR = Path("./output/enhanced_entities_from_resource")             
MAX_TOKENS_CHUNK  = 2048             # safe for 8k GPT-4o
ENCODING_NAME     = "cl100k_base"    # tokeniser for GPT-4o
prompt_template = Path("./prompts/prompt_template_load_sentences.txt").read_text()

load_dotenv(dotenv_path="../Backend/.env")
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

TEMPLATE = prompt_template.lstrip()
ENC = tiktoken.get_encoding(ENCODING_NAME)
tok_len = lambda text: len(ENC.encode(text))

def gather_sentences(extracted_json: list[dict]) -> list[tuple[str,str]]:
    """
    Flattens the JSON into a list of (sentence, provenance) tuples.
    provenance = "file_name:chunk_id"
    """
    flat: list[tuple[str,str]] = []
    for entry in extracted_json:
        prov = f"{entry['file']}:{entry['chunk_id']}"
        for category, sents in entry["extracted_sentences"].items():
            flat.extend((sent.strip(), prov) for sent in sents if sent.strip())
    return flat

def chunk_by_tokens(sentences: list[tuple[str,str]], limit: int = MAX_TOKENS_CHUNK):
    """
    Greedy accumulation of sentences until token budget overflow.
    Yields (chunk_text, set_of_provenance)
    """
    buf, buf_tok, prov_set = [], 0, set()
    for sent, prov in sentences:
        t = tok_len(sent)
        # +1 for the final period (most sentences already end with '.')
        if buf_tok + t + 1 > limit and buf:
            yield " ".join(buf), prov_set
            buf, buf_tok, prov_set = [], 0, set()
        buf.append(sent if sent.endswith(".") else sent + ".")
        buf_tok += t + 1
        prov_set.add(prov)
    if buf:
        yield " ".join(buf), prov_set

def create_prompt_chunk():
    OUTPUT_DIR.mkdir(exist_ok=True)

    # 1) load data
    extracted_data = json.loads(JSON_PATH.read_text())
    sentences = gather_sentences(extracted_data)

    # 2) load CQs block
    if CQS_PATH.exists():
        cq_lines = [l.strip() for l in CQS_PATH.read_text().splitlines() if l.strip()]
    else:
        cq_lines = ["CQ1: <placeholder CQ>"]  # fallback
    cq_block = indent("\n".join(f"- {cq}" for cq in cq_lines), "  ")

    # 3) chunk & write prompts
    prompts = []
    for idx, (chunk_text, prov_set) in enumerate(chunk_by_tokens(sentences, MAX_TOKENS_CHUNK), start=1):
        prompt = TEMPLATE.replace("<<EXTRACTED_SENTENCES>>", indent(chunk_text, "  "))
        prompt = prompt.replace("<<CQS>>", cq_block)
        prompts.append(prompt)

        # save the prompt to a file  ####
        outfile = OUTPUT_DIR / f"enhance_entity_chunk_{idx:02d}.txt"
        outfile.write_text(prompt, encoding="utf-8")
        # print(f"Saved {outfile}  |  sentences:{chunk_text.count('. ')+1:3d}  tokens:{tok_len(chunk_text):4d}  prov:{len(prov_set)}")
    
    return prompts

def enhance_entities_from_resource(prompts):
    all_json_results = []
    for prompt in prompts:    
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.1
        )
    
        results = response.choices[0].message.content
        cleaned_results = results.replace("```json", "").replace("```", "").strip()

        # Parse the cleaned string into JSON format
        try:
            json_results = json.loads(cleaned_results)
            all_json_results.append(json_results)
        except json.JSONDecodeError as e:
            print("Failed to parse JSON:", e)
            raise

    return all_json_results

def main():
    prompts = create_prompt_chunk()
    all_results = enhance_entities_from_resource(prompts)

    # Save the results  ####
    # print(json.dumps(all_results, indent=2))
    OUTPUT_ENHANCED_DIR.write_text(json.dumps(all_results, indent=2), encoding="utf-8")
    

if __name__ == "__main__":
    main()