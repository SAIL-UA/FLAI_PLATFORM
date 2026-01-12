import tiktoken, datetime, re, textwrap
from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv(dotenv_path="../Backend/.env")
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

TTL_PATH       = Path("./output/merged_conceptualization_by_model.ttl")   # from previous step
OUT_TTL        = Path("./output/formalised_ontology.ttl")
PROMPT_PATH    = Path("./prompts/formalization.txt")  # prompt template
TOKEN_LIMIT    = 7500          # leave head-room (prompt+answer)
CHUNK_SIZE_TOK = 4000          # size of each TTL chunk sent
ENC            = tiktoken.get_encoding("cl100k_base")
client         = OpenAI()

def n_tok(txt: str) -> int: 
    return len(ENC.encode(txt))

def chunk_ttl(raw: str, max_tokens: int):
    """Split TTL at blank lines so triples stay intact."""
    buf, buf_tok, chunks = [], 0, []
    for block in raw.split("\n\n"):
        t = n_tok(block)
        if buf_tok + t > max_tokens and buf:
            chunks.append("\n\n".join(buf))
            buf, buf_tok = [], 0
        buf.extend([block, ""])      # add back one blank line
        buf_tok += t
    if buf: chunks.append("\n\n".join(buf))
    return chunks

def ask_llm(ttl_chunk: str, prompt_f: str) -> str:
    prompt = prompt_f.replace("<<TTL_CHUNK>>", ttl_chunk)
    print(f"Tokens in prompt: {n_tok(prompt)} (limit: {TOKEN_LIMIT}),", len(prompt))  ####
    print('Prmopt: ', prompt[:1100],'\n')  ####

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a helpful assistant."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.0,
        max_tokens=4096
    )

    results = response.choices[0].message.content

    return results

def extract_turtle(full_response: str) -> str:
    m = re.search(r"### inizio ###(.*?)### fine ###", full_response, re.S)
    if not m:
        raise ValueError("Markers not found in LLM response")
    return m.group(1).strip()

def main():
    raw_ttl = TTL_PATH.read_text()
    prompt_f = PROMPT_PATH.read_text()
    chunks  = chunk_ttl(raw_ttl, CHUNK_SIZE_TOK)
    if len(chunks) > 1:
        print(f"TTL split into {len(chunks)} chunks.")
    refined_parts = []
    for i, ch in enumerate(chunks, 1):
        print(f"Submitting chunk {i}/{len(chunks)} …")
        rsp = ask_llm(ch, prompt_f)
        refined_parts.append(extract_turtle(rsp))

    final_ttl = "\n\n".join(refined_parts)
    OUT_TTL.write_text(final_ttl)
    print(f"Formalised ontology saved → {OUT_TTL}  ({len(final_ttl.splitlines())} lines)")

if __name__ == "__main__":
    main()
