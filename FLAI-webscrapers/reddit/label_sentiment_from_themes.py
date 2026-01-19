import os, json, argparse, time, sys
from pathlib import Path
from typing import Dict, Any
from tqdm import tqdm
from dotenv import load_dotenv
from openai import OpenAI

# ----------------------- Config -----------------------
# .env should contain only:
# OPENAI_API_KEY=sk-...

MODEL = "gpt-4o-mini"   # Change to "gpt-4-turbo" or similar if preferred
TIMEOUT = 60
TEMPERATURE = 0

PROMPT_PATH = Path(__file__).parent / "prompts" / "sentiment_grader.txt"
SENTIMENT_PROMPT = PROMPT_PATH.read_text(encoding="utf-8")

SENTIMENT_SCHEMA = {
    "name": "SentimentSchema",
    "schema": {
        "type": "object",
        "properties": {
            "sentiment_id": {"type": "integer", "enum": [1, 2, 3, 4, 5]},
            "sentiment_reason": {"type": "string"}
        },
        "required": ["sentiment_id", "sentiment_reason"],
        "additionalProperties": False
    },
    "strict": True
}

def grade_comment(client: OpenAI, comment_text: str) -> Dict[str, Any]:
    if not comment_text or not comment_text.strip():
        return {"sentiment_id": 3, "sentiment_reason": "empty_comment_assumed_neutral"}

    prompt = f"{SENTIMENT_PROMPT}\n\nComment:\n{comment_text.strip()}\n\nReturn JSON now."
    try:
        resp = client.chat.completions.create(
            model=MODEL,
            temperature=TEMPERATURE,
            max_tokens=120,
            response_format={"type": "json_schema", "json_schema": SENTIMENT_SCHEMA},
            messages=[{"role": "user", "content": prompt}],
            timeout=TIMEOUT
        )
        return json.loads(resp.choices[0].message.content)
    except Exception as e:
        return {"sentiment_id": 3, "sentiment_reason": f"api_error:{type(e).__name__}:{str(e)[:150]}"}

def process_file(in_path: Path, out_path: Path, max_comments: int | None) -> int:
    load_dotenv()
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    processed = 0

    out_path.parent.mkdir(parents=True, exist_ok=True)

    with in_path.open("r", encoding="utf-8") as fin, out_path.open("w", encoding="utf-8") as fout:
        for line in tqdm(fin, desc=f"Scoring {in_path.name}"):
            if not line.strip():
                continue
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                continue

            result = grade_comment(client, rec.get("comments", ""))

            rec["sentiment_id"] = int(result.get("sentiment_id", 3))
            rec["sentiment_reason"] = result.get("sentiment_reason", "")

            fout.write(json.dumps(rec, ensure_ascii=False) + "\n")
            processed += 1

            if max_comments is not None and processed >= max_comments:
                break

    return processed

def main():
    parser = argparse.ArgumentParser(description="Append sentiment to themed JSONL comments.")
    parser.add_argument("--input", required=True, help="Path to input JSONL (thematic analysis output).")
    parser.add_argument("--output", required=True, help="Path for JSONL with appended sentiment fields.")
    parser.add_argument("--max-comments", type=int, default=20,
                        help="Process at most N comments; use -1 for all.")
    args = parser.parse_args()

    in_path = Path(args.input)
    out_path = Path(args.output)
    if not in_path.exists():
        print(f"Input file not found: {in_path}", file=sys.stderr)
        sys.exit(1)

    max_comments = None if args.max_comments is not None and args.max_comments < 0 else args.max_comments

    start = time.time()
    count = process_file(in_path, out_path, max_comments)
    dur = time.time() - start

    print(f"\nProcessed {count} comment(s) in {dur:.1f}s.")
    print(f"Wrote: {out_path}")

if __name__ == "__main__":
    main()
