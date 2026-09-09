"""stdin: user query. stdout: retrieve_kg_context() as JSON. Used by server.js /api/kg-context."""
import json, os, sys
from pathlib import Path
from dotenv import load_dotenv

HERE = Path(__file__).resolve().parent
load_dotenv(HERE.parent.parent / ".env")          # AI-ASSIST-MAP/.env (local dev)
load_dotenv(HERE.parent.parent.parent / ".env")   # FLAI_PLATFORM/.env (platform)
sys.path.insert(0, str(HERE.parent))
from kg.kg_router import retrieve_kg_context

query = sys.stdin.read().strip()
key = os.getenv("OPENAI_API_KEY")
if not query or not key:
    print(json.dumps({"error": "query and OPENAI_API_KEY are required"})); sys.exit(1)
print(json.dumps(retrieve_kg_context(query, key)))
