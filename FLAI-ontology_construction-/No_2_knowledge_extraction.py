from openai import OpenAI
from dotenv import load_dotenv
import os
from pydantic import BaseModel, ValidationError
import json

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key)

# Get the directory where this script is located
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
# Cost tracking file - use absolute path
COST_FILE = os.path.join(SCRIPT_DIR, 'knowledge_graph', '2_logs.txt')

# Structured output for knowledge extraction
class KnowledgeExtraction(BaseModel):
    TypesOfFloods: list[str]
    FloodPhases: list[str]
    Impacts: list[str]
    SocioeconomicVulnerabilityFactors: list[str]
    EnvironmentalContexts: list[str]
    CommunityResilienceMeasures: list[str]

# Cost tracking file
# Get the directory where this script is located
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
# Cost tracking file - use absolute path
COST_FILE = os.path.join(SCRIPT_DIR, 'knowledge_graph', 'step2_cost.txt')

def extract_key_sentences(chunk, prompt_ke):
    global total_cost
    prompt = f"""
    {prompt_ke}

    ### Input Data: {chunk}
    """
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "You are a structured analysis assistant trained to extract and categorize explicit information related to flood resilience in socioeconomically vulnerable communities."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.3, # Low temperature to ensure consistency
        response_format={"type": "json_object"}
    )

    # Cost tracking
    input_tokens = response.usage.prompt_tokens
    output_tokens = response.usage.completion_tokens
    total_tokens = input_tokens + output_tokens
    total_cost = (input_tokens / 1000) * 0.005 + (output_tokens / 1000) * 0.015
    with open(COST_FILE, 'a') as f:
        f.write(f"{total_cost:.6f}\n")

    response = response.choices[0].message.content

    try:
        results = KnowledgeExtraction.parse_raw(response)
        return {
            "TypesOfFloods": results.TypesOfFloods,
            "FloodPhases": results.FloodPhases,
            "Impacts": results.Impacts,
            "SocioeconomicVulnerabilityFactors": results.SocioeconomicVulnerabilityFactors,
            "EnvironmentalContexts": results.EnvironmentalContexts,
            "CommunityResilienceMeasures": results.CommunityResilienceMeasures
        }
    except ValidationError as e:
        print(f"Validation error: {e}")
        return None
