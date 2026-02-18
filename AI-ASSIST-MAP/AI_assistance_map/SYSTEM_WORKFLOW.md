# FLAI AI-ASSIST-MAP: System Workflow

## Overview

```
User Query
    |
    v
+-------------------+     +------------------------+
| Entry Point       |     | CLI (stdin)            |
| POST /api/chat    | OR  | get_flood_context.py   |
| (server.js)       |     |                        |
+-------------------+     +------------------------+
    |                           |
    +----------+----------------+
               |
               v
    +-----------------------+
    | STAGE 1: RETRIEVAL    |
    | get_flood_context.py  |
    +-----------------------+
               |
               v
    +-----------------------+
    | STAGE 2: FILTERING    |
    | select_function.py    |
    +-----------------------+
               |
               v
    +-----------------------+
    | STAGE 3: GENERATION   |
    | get_flood_context.py  |
    +-----------------------+
               |
               v
    +-----------------------+
    | Output                |
    | JSON (API) or Text    |
    +-----------------------+
```

---

## Entry Points

### API (server.js)

- **Endpoint**: `POST /api/chat`
- **Input**: `{ "query": "user question" }`
- Spawns `python get_flood_context.py --format json` as a subprocess
- Pipes query to stdin, reads JSON from stdout
- Returns full result to frontend

### CLI (get_flood_context.py)

```bash
echo 'your question here' | python get_flood_context.py
```

- Reads query from stdin
- Default output: human-readable text (`--format text`)
- API output: JSON (`--format json`)

---

## Stage 1: Retrieving Flood Context Data

**File**: `get_flood_context.py` > `main_script_logic()`

### Step 1.1 — Precipitation Forecast Check

**Function**: `extract_precipitation_time_request()`
**Service**: OpenAI GPT-4o

Determines whether the user is requesting a precipitation forecast and extracts the time duration.

- Input: user query
- Output: `{ "hours": 24, "query_unit": "days" }` or `None`
- Converts natural language time ("next 7 days") to hours (168)

### Step 1.2 — Location Extraction & Geocoding

**Functions**: `extract_locations()` → `extract_coordinates()`
**Services**: OpenAI GPT-4o + Google Geocoding API

1. GPT-4o extracts and consolidates location names from the query
   - Example: "flood risk near University of Alabama in Tuscaloosa" → `["University of Alabama, Tuscaloosa"]`
2. Google Geocoding API converts each name to coordinates
   - Output: `{ name, formatted_address, latitude, longitude }`

### Step 1.3 — Database Retrieval

**Function**: `get_contextual_data_for_locations()`
**Service**: PostgreSQL + PostGIS (schema: `flai`)

For each geocoded location:

| Sub-step | Function | Table(s) | Data Retrieved |
|----------|----------|----------|----------------|
| Timezone | `GoogleMapsClient.get_timezone()` | — (Google API) | Timezone ID and display name |
| County Info | `get_county_info()` | TCLCounties, TCLStates | FIPS code, county name, state, area |
| Precipitation History | `get_precipitation_history()` | TBLMonthlyPrecipitation | Monthly rainfall records (year, month, inches) |
| Precipitation Forecast | `get_precipitation_forecast()` | — (Google Weather API) | Hourly forecast with temperature, probability, amount, condition |
| Flood History | `get_flood_history()` | TBLFloodEvents, TCLEventTypes | Events sorted by distance, with reverse-geocoded addresses |
| SVI Data | `get_svi_data()` | TBLSVI, TCLSVIThemes, TCLSVIVariables | Overall ranking, 4 themes, 16 variables |
| River Gauges | `get_river_gauge_data()` | TBLRiverGauge | Station name, year, gage height (ft), discharge (cfs) |
| Infrastructure | `get_infrastructure_data()` | TBLInfrastructure | Hospitals, schools, shelters, fire/EMS, police (up to 50) |
| Land Cover | `get_land_cover_data()` | TBLLandCover | JSONB classification statistics |

If a location is not within a known county, it is marked `"status": "No county found"` and database-dependent steps are skipped.

### Step 1.4 — Knowledge Graph Context

**Function**: `retrieve_kg_context()` in `kg/kg_router.py`
**Services**: OpenAI GPT-4o + OpenAI Embeddings (text-embedding-3-large) + FAISS

```
User Query
    |
    v
[1.4a] extract_query_concepts()       → GPT-4o extracts 2-3 core concepts
    |
    v
[1.4b] match_concepts_to_classes()    → FAISS cosine similarity search
    |                                    against ontology_classes.index
    |                                    (threshold: 0.35, k=2 per concept)
    v
[1.4c] retrieve_grounded_evidence()   → FAISS search against leaf_nodes.index
    |                                    (k=20 broad search, then filter
    |                                    to grounded matches via parent_label)
    |                                    Case-insensitive URI fragment matching
    v
[1.4d] build_graph_paths()            → "Concept → OntologyClass → LeafNode"
```

**Key assets**:
- `kg/final_ontology.ttl` — RDF/OWL flood ontology
- `kg/all_leaf_gov_docu.json` — 147 leaf node concepts from government documents
- `kg/ontology_classes.index` + `kg/ontology_classes_metadata.pkl` — FAISS index for ontology classes
- `kg/leaf_nodes.index` + `kg/leaf_metadata.pkl` — FAISS index for leaf nodes

**Fallback**: If no leaf nodes match via parent_label filter, the top-3 ungrounded candidates are used.

The `kg_context` is attached to each `location_data` for use in Stage 2.

---

## Stage 2: Filtering Relevant Information

**File**: `select_function.py` > `select_relevant_context()`

### Step 1 — Intent Analysis

**Function**: `analyze_query_intent()`
**Service**: OpenAI GPT-4o

Determines which data types the user's query needs:

| Intent Flag | Triggered By |
|-------------|-------------|
| `needs_precipitation_forecast` | "will it rain", "forecast", "future weather" |
| `needs_precipitation_history` | "rainfall history", "past precipitation" |
| `needs_flood_history` | "flood events", "past floods", "history" |
| `needs_svi_data` | "vulnerability", "demographics", "poverty" |
| `needs_river_gauges` | "river level", "streamflow", "water height" |
| `needs_infrastructure` | "hospitals", "schools", "shelters" |
| `needs_land_cover` | "terrain", "vegetation", "urban areas" |
| `needs_county_info` | "county", "population", "area" |

Also extracts flood event filters: `max_events`, `max_distance_miles`, `recent_only`.

### Step 2 — Knowledge Graph Path

Reads `kg_context` from location data and logs:
- Extracted concepts
- Matched ontology classes
- Evidence leaf nodes (label, parent, grounded status)
- Graph paths

Passes `kg_context` through to filtered output so the LLM can use it.

### Per-Location Data Filtering

For each location, data types are included or excluded based on intent:

```
Intent says needs_flood_history = true?
    YES → include flood_event_history
     NO → exclude flood_event_history

(same logic for each data type)
```

**Advanced filtering for flood events** (`filter_flood_events()`):
1. Sort by date (recent first) if `recent_only = true`
2. Filter by `max_distance_miles`
3. Limit to `max_events` count

**Advanced filtering for SVI** (`filter_svi_variables()`):
- Uses GPT-4o to identify which SVI themes/variables are relevant to the specific query
- Filters the SVI data to include only matched items
- Threshold-based inclusion (default: 0.3)

**KG context inclusion**: Always included in filtered output (not intent-dependent).

### Output

```python
{
    "query": "...",
    "intent_analysis": { ... },
    "filtered_data": [
        {
            "input_location": { ... },
            "status": "...",
            "county_data": { ... },          # if needed
            "precipitation_history": [...],   # if needed
            "flood_event_history": [...],     # if needed
            "kg_context": { ... }             # always included
            # ... other data types as needed
        }
    ]
}
```

---

## Stage 3: Generating Answer

**Function**: `generate_llm_answer()` in `get_flood_context.py`
**Service**: OpenAI GPT-4o (temperature: 0.1)

### System Prompt

Defines the LLM role as an "expert flood information assistant" with instructions to:
- Cite specific data points
- Start with timezone information
- Follow formatting rules based on query_unit

### Formatting Rules

| query_unit | Format |
|-----------|--------|
| `hours` | List each hour individually with temp, probability, amount |
| `days` | Group by day with daily summaries and totals |
| `weeks` | Weekly overview with trends and total precipitation |
| `None` | General formatting |

### Input to LLM

- System prompt with role and formatting instructions
- User's original question
- Serialized `filtered_data` as JSON string

### Output

Natural language answer string returned to the caller.

---

## Output Formatting

### CLI (`--format text`, default)

**Function**: `format_result_readable()`

Prints sections:
1. **QUERY** — the original question
2. **ANSWER** — the LLM-generated response
3. **LOCATION** — geocoded location details
4. **KNOWLEDGE GRAPH CONTEXT** — concepts, matched classes, evidence, graph paths
5. **PIPELINE LOG** — Stage 1 (Retrieval) and Stage 2 (Filtering) steps

### API (`--format json`)

Returns the full result dictionary as JSON, consumed by `server.js` and forwarded to the frontend.

---

## External Services

| Service | Used For | Called By |
|---------|---------|-----------|
| **OpenAI GPT-4o** | Location extraction, forecast detection, concept extraction, intent analysis, SVI filtering, answer generation | Multiple functions |
| **OpenAI Embeddings** (text-embedding-3-large) | KG concept matching, leaf node search | `kg_router.py` |
| **Google Geocoding API** | Address → coordinates, coordinates → address | `GoogleMapsClient` |
| **Google Timezone API** | Local timezone lookup | `GoogleMapsClient` |
| **Google Weather API** | Hourly precipitation forecast | `GoogleMapsClient` |
| **PostgreSQL + PostGIS** | County info, precipitation history, flood events, SVI, river gauges, infrastructure, land cover | `get_flood_context.py` |
| **FAISS** | Vector similarity search for ontology and leaf nodes | `kg_router.py` |

---

## Error Handling & Fallbacks

| Scenario | Behavior |
|----------|----------|
| Database connection failure | Continues without DB; some data will be missing |
| No locations extracted | Returns error message asking user to specify a location |
| Location not in a known county | Status set to "No county found"; DB-dependent data skipped |
| Google Maps API error | Reverse geocoding returns "N/A"; continues |
| FAISS index files missing | KG retrieval skipped with warning |
| No grounded leaf node evidence | Falls back to top-3 ungrounded candidates |
| LLM answer generation failure | Returns `None`; pipeline log records failure |

---

## Key Files

| File | Purpose |
|------|---------|
| `server.js` | Express API server, POST /api/chat endpoint |
| `AI_assistance_map/get_flood_context.py` | Main pipeline orchestrator (stages 1 & 3) |
| `AI_assistance_map/select_function.py` | Intent analysis & data filtering (stage 2) |
| `AI_assistance_map/kg/kg_router.py` | Knowledge graph retrieval |
| `AI_assistance_map/kg/build_kg_indices.py` | FAISS index builder |
| `AI_assistance_map/kg/final_ontology.ttl` | RDF/OWL flood ontology |
| `AI_assistance_map/kg/all_leaf_gov_docu.json` | 147 government document leaf nodes |
