#!/usr/bin/env python3
"""
Intelligent Context Selection System (Prints logs/debug info to stderr)

This script analyzes user queries and selectively extracts only relevant information
from the flood context retrieval results, preparing focused data for LLM processing.
"""

import json
import os
from dotenv import load_dotenv
import openai
from typing import Dict, List, Any
import sys # Import sys for stderr
import traceback # For detailed error logging

# Load SVI description for better semantic understanding
def load_svi_context():
    """Load the SVI description file for semantic understanding of variables."""
    try:
        # Assuming prompts/ is relative to this script's location
        script_dir = os.path.dirname(os.path.abspath(__file__))
        svi_file_path = os.path.join(script_dir, 'prompts', 'social_vulnerability_index.txt')
        with open(svi_file_path, 'r') as f:
            return f.read()
    except FileNotFoundError:
        print("Warning: SVI context file not found at prompts/social_vulnerability_index.txt. Using basic understanding.", file=sys.stderr)
        return ""
    except Exception as e:
        print(f"Error loading SVI context: {e}", file=sys.stderr)
        return ""


SVI_CONTEXT = load_svi_context()


def analyze_query_intent(query: str, openai_api_key: str) -> Dict[str, Any]:
    """
    Analyzes the user query to determine what types of information are needed.
    Returns default intent if analysis fails.
    """
    default_intent = {
            "needs_precipitation_forecast": True, "needs_precipitation_history": True,
            "needs_flood_history": True, "needs_svi_data": True, "needs_county_info": True,
            "needs_river_gauges": True, "needs_infrastructure": True, "needs_land_cover": True,
            "needs_elevation_data": True, "needs_bfe_data": True, "needs_address_elevation": False, "needs_floodplain_data": True, "needs_real_time_noaa": False,
            "flood_event_filters": {"max_events": 10, "max_distance_miles": None, "recent_only": False},
            "svi_relevance_threshold": 0.3
        }
    content = None # Initialize
    try:
        if not openai_api_key: raise ValueError("OpenAI API Key missing for intent analysis.")

        client = openai.OpenAI(api_key=openai_api_key)
        prompt = f"""
        You are an expert at analyzing flood-related queries to determine what information is needed.

        Context: Data types available: 
        1. Precipitation forecast (future rain)
        2. Precipitation history (past rain)
        3. Flood event history (past floods)
        4. Social Vulnerability Index (SVI help identify at-risk communities)
        5. River Gauge Data (current/historical water levels & discharge)
        6. Critical Infrastructure (hospitals, schools, shelters, etc.)
        7. Land Cover (vegetation, developed areas, wetlands, etc.)
        8. Elevation Data (terrain height above sea level)
        9. Base Flood Elevation / BFE (FEMA 100-year flood water surface elevation at nearby cross-sections, flood depth)
        10. County info (names, area).
        11. Address-level elevation (exact elevation of specific buildings/facilities/addresses)
        12. 100-Year Floodplain zones (FEMA NFHL polygons — whether a location is inside a flood zone, zone type AE/A/VE/AH/AO, floodway designation, BFE if established)

        Analyze this query: "{query}"

        Return JSON: {{
            "needs_precipitation_forecast": boolean,
            "needs_precipitation_history": boolean,
            "needs_flood_history": boolean,
            "needs_svi_data": boolean,
            "needs_river_gauges": boolean,
            "needs_infrastructure": boolean,
            "needs_land_cover": boolean,
            "needs_elevation_data": boolean,
            "needs_bfe_data": boolean,
            "needs_county_info": boolean,
            "needs_real_time_noaa": boolean,
            "needs_address_elevation": boolean,
            "needs_floodplain_data": boolean,
            "flood_event_filters": {{"max_events": integer_or_null, "max_distance_miles": float_or_null, "recent_only": boolean}},
            "svi_relevance_threshold": float
        }}

        Guidelines:
        - Need SVI for "why"/"vulnerability"/"demographics"/"people".
        - Need forecast for "future"/"will it rain".
        - Need history for "past"/"history".
        - Need River Gauge for "river level"/"streamflow"/"gauge"/"water height".
        - Need Infrastructure for "hospitals"/"schools"/"facilities"/"buildings"/"assets".
        - Need Land Cover for "terrain"/"vegetation"/"urban"/"land use".
        - Need Elevation Data for "elevation"/"height above sea level"/"terrain"/"topography"/"how high".
        - Need BFE Data for "base flood elevation"/"BFE"/"flood depth"/"how deep"/"flood level"/"100-year flood"/"flood zone"/"FEMA flood"/"floodplain"/"flood risk at"/"how bad could flooding get".
        - Need Address-Level Elevation when the user asks about elevation, height, or low-lying areas of SPECIFIC infrastructure, buildings, addresses, or locations (e.g., "which hospitals are in low-lying areas", "what is the elevation of Flowers Hospital", "what is the elevation at 123 Main St").
        - If user asks general "what is the elevation of X county", only set needs_elevation_data=true, NOT needs_address_elevation.
        - If user asks about specific places/facilities/addresses AND elevation, set BOTH needs_elevation_data=true AND needs_address_elevation=true.
        - Need 100-Year Floodplain data for "am I in a flood zone"/"flood zone"/"in the floodplain"/"floodplain"/"FEMA zone"/"flood insurance"/"100-year flood"/"flood risk zone"/"floodway"/"SFHA".
        - Need Real-Time NOAA for "current flooding"/"active floods"/"real-time"/"ongoing"/"right now"/"flood status".
        - Set needs_real_time_noaa to false for historical, economic, demographic, or hypothetical questions.
        - Use stricter filters for specific questions.

        """

        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "You analyze data requirements for flood queries."},
                {"role": "user", "content": prompt}
            ],
            response_format={"type": "json_object"},
            timeout=15.0,
            temperature=0.1
        )

        content = response.choices[0].message.content
        intent = json.loads(content)
        # Basic validation (could be more thorough)
        # Verify keys exist, if not, use default (True) to be safe
        for k, v in default_intent.items():
            if k not in intent:
                intent[k] = v
        
        return intent

    except openai.APIError as e: print(f"OpenAI API Error analyzing intent: {e}", file=sys.stderr)
    except openai.APITimeoutError: print("OpenAI API request timed out analyzing intent.", file=sys.stderr)
    except json.JSONDecodeError: print(f"OpenAI Invalid JSON response for intent. Content: {content}", file=sys.stderr)
    except Exception as e:
        print(f"Unexpected error analyzing query intent: {e}", file=sys.stderr)
        traceback.print_exc(file=sys.stderr)
    # Return default on any error
    print("Using default intent due to analysis error.", file=sys.stderr)
    return default_intent

# --- Helper Function for SVI Filtering ---

def filter_svi_variables(svi_data, user_query, openai_api_key, threshold=0.3):
    """
    Filters SVI themes and variables using a single GPT-4o call to determine
    which are relevant to the user's query. The threshold parameter is kept
    for backward compatibility but is not used (GPT-4o decides relevance directly).
    """
    if not svi_data:
        return {}

    # everything except the theme/variable ranks passes through (overall ranks, county_estimates, notes)
    filtered_svi = {**{k: v for k, v in svi_data.items() if k not in ("themes", "variables")}, "themes": {}, "variables": {}}

    available_themes = list(svi_data.get("themes", {}).keys())
    available_variables = list(svi_data.get("variables", {}).keys())

    if not available_themes and not available_variables:
        return filtered_svi

    try:
        client = openai.OpenAI(api_key=openai_api_key)

        svi_context_snippet = SVI_CONTEXT[:1500] if SVI_CONTEXT else ""

        prompt = f"""You are an expert at determining which Social Vulnerability Index (SVI) data is relevant to a user's flood-related query.

{f"Background on SVI:{chr(10)}{svi_context_snippet}{chr(10)}" if svi_context_snippet else ""}
The user asked: "{user_query}"

Available SVI themes: {json.dumps(available_themes)}
Available SVI variables: {json.dumps(available_variables)}

Determine which themes and variables are relevant to answering the user's query.
- For general queries about vulnerability, demographics, or community risk, include most themes and variables.
- For specific queries (e.g., about transportation, poverty, housing), only include directly relevant ones.
- CRITICAL: If the query explicitly mentions a demographic or socioeconomic characteristic (e.g., "zero-vehicle", "no car", "elderly", "poverty", "disability", "minority", "mobile homes", "uninsured"), you MUST include the corresponding SVI variable(s) even if the broader query is about flooding or weather. For example, "zero-vehicle households" maps to the "No Vehicle" variable.
- If the query has nothing to do with social vulnerability, return empty lists.

Return JSON:
{{
    "relevant_themes": ["theme1", "theme2"],
    "relevant_variables": ["var1", "var2"]
}}

Only include themes/variables from the available lists above."""

        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "You select relevant SVI data for flood-related queries."},
                {"role": "user", "content": prompt}
            ],
            response_format={"type": "json_object"},
            timeout=15.0
        )

        result = json.loads(response.choices[0].message.content)

        relevant_themes = set(result.get("relevant_themes", []))
        relevant_variables = set(result.get("relevant_variables", []))

        for theme, value in svi_data.get("themes", {}).items():
            if theme in relevant_themes:
                filtered_svi["themes"][theme] = value

        for var_name, value in svi_data.get("variables", {}).items():
            if var_name in relevant_variables:
                filtered_svi["variables"][var_name] = value

        print(f"  - GPT-4o selected {len(filtered_svi['themes'])}/{len(available_themes)} themes, "
              f"{len(filtered_svi['variables'])}/{len(available_variables)} variables.", file=sys.stderr)

        return filtered_svi

    except Exception as e:
        print(f"Error in GPT-4o SVI filtering, returning full SVI data: {e}", file=sys.stderr)
        return svi_data

def _strip_noaa_geometry(noaa_data):
    """
    Strip geometry/coordinates from NOAA prediction data to reduce context size.
    Keeps only properties/summary fields that the LLM needs for answering.
    """
    if isinstance(noaa_data, dict):
        stripped = {}
        for key, value in noaa_data.items():
            if key == "features" and isinstance(value, list):
                # Strip geometry from GeoJSON features, keep only properties
                stripped_features = []
                for feat in value:
                    if isinstance(feat, dict):
                        stripped_feat = {
                            "type": feat.get("type", "Feature"),
                            "properties": feat.get("properties", {})
                        }
                        stripped_features.append(stripped_feat)
                stripped[key] = stripped_features
            elif key in ("geometry", "coordinates"):
                continue  # Skip geometry fields
            elif isinstance(value, dict):
                stripped[key] = _strip_noaa_geometry(value)
            elif isinstance(value, list) and value and isinstance(value[0], dict):
                stripped[key] = [_strip_noaa_geometry(item) for item in value]
            else:
                stripped[key] = value
        return stripped
    return noaa_data


def filter_flood_events(flood_events, filters):
    """
    Filters flood events based on criteria like max count, distance, date (if applicable).
    """
    if not flood_events:
        return []

    filtered = flood_events[:]
    
    # Filter by recent only (placeholder logic, usually requires date parsing)
    if filters.get("recent_only"):
         # Naive implementation: sort by date descending and take top
         # Ideally we'd parse dates, but string comparison works for ISO8601
         filtered.sort(key=lambda x: x.get("date", ""), reverse=True)

    # Filter by max distance if specified
    max_dist = filters.get("max_distance_miles")
    if max_dist is not None:
        filtered = [e for e in filtered if e.get("distance_from_query_point_miles", float('inf')) <= float(max_dist)]

    # Limit max events (hard cap at 30 to prevent context overflow)
    max_events = filters.get("max_events", 10)
    if max_events is None:
        max_events = 30
    max_events = min(max_events, 30)
    filtered = filtered[:max_events]

    return filtered

def select_relevant_context(retrieval_results: List[Dict[str, Any]], user_query: str, openai_api_key: str) -> Dict[str, Any]:
    """
    Main function: analyzes intent, filters data based on intent.
    """
    print("\n" + "="*50, file=sys.stderr)
    print("INTELLIGENT CONTEXT SELECTION", file=sys.stderr)
    print("="*50, file=sys.stderr)

    print("\n[Step 1] Analyzing query intent...", file=sys.stderr)
    intent = analyze_query_intent(user_query, openai_api_key)

    print("Intent Analysis:", file=sys.stderr)
    print(f"  - Needs Forecast: {intent.get('needs_precipitation_forecast')}", file=sys.stderr)
    print(f"  - Needs Precip History: {intent.get('needs_precipitation_history')}", file=sys.stderr)
    print(f"  - Needs Flood History: {intent.get('needs_flood_history')}", file=sys.stderr)
    print(f"  - Needs SVI: {intent.get('needs_svi_data')}", file=sys.stderr)
    print(f"  - Needs River Gauges: {intent.get('needs_river_gauges')}", file=sys.stderr)
    print(f"  - Needs Infrastructure: {intent.get('needs_infrastructure')}", file=sys.stderr)
    print(f"  - Needs Land Cover: {intent.get('needs_land_cover')}", file=sys.stderr)
    print(f"  - Needs Elevation: {intent.get('needs_elevation_data')}", file=sys.stderr)
    print(f"  - Needs BFE: {intent.get('needs_bfe_data')}", file=sys.stderr)
    print(f"  - Needs Address-Level Elevation: {intent.get('needs_address_elevation')}", file=sys.stderr)
    print(f"  - Needs Floodplain: {intent.get('needs_floodplain_data')}", file=sys.stderr)
    print(f"  - Needs Real-Time NOAA: {intent.get('needs_real_time_noaa')}", file=sys.stderr)
    print(f"  - Needs County Info: {intent.get('needs_county_info')}", file=sys.stderr)

    # Step 2: Knowledge Graph context
    # Extract kg_context (query-level, same for all locations)
    kg_context = None
    for loc in retrieval_results:
        if "kg_context" in loc:
            kg_context = loc["kg_context"]
            break

    print(f"\n[Step 2] Knowledge Graph Path...", file=sys.stderr)
    if kg_context and kg_context.get("matched_classes"):
        print(f"  Concepts: {kg_context.get('concepts', [])}", file=sys.stderr)
        print(f"  Matched classes: {[c['label'] for c in kg_context['matched_classes']]}", file=sys.stderr)
        if kg_context.get("evidence"):
            print(f"  Evidence leaf nodes: {len(kg_context['evidence'])}", file=sys.stderr)
            for ev in kg_context["evidence"]:
                print(f"    - {ev['label']} (parent: {ev['parent_label']}, grounded: {ev.get('grounded', False)})", file=sys.stderr)
        if kg_context.get("graph_paths"):
            print(f"  Graph paths:", file=sys.stderr)
            for path in kg_context["graph_paths"]:
                print(f"    - {path}", file=sys.stderr)
    else:
        print("  No relevant ontology classes matched.", file=sys.stderr)

    filtered_results = []
    step_counter = 2  # Start after Step 1 (intent) and Step 2 (KG)

    for i, location_data in enumerate(retrieval_results):
        # Basic check for valid location data structure
        if not isinstance(location_data, dict) or 'input_location' not in location_data:
             print(f"Warning: Skipping invalid location data structure at index {i}", file=sys.stderr)
             continue

        location_name = location_data.get("input_location", {}).get("name", f"Location {i+1}")
        print(f"\n--- Filtering data for: {location_name} ---", file=sys.stderr)
        filtered_location = {"input_location": location_data["input_location"]}
        # As-of mode: the event snapshot is the point of the question, so it is never filtered out
        for key in ("event_snapshot", "event_snapshot_statewide"):
            if key in location_data:
                filtered_location[key] = location_data[key]

        # Always include status if present
        if 'status' in location_data:
            filtered_location['status'] = location_data['status']
            # If status indicates no county/FIPS, we might skip DB lookups based on intent
            if location_data['status'] in ["No county found", "Missing FIPS code", "Missing coordinates"]:
                 if intent.get('needs_precipitation_forecast') and "precipitation_forecast" in location_data:
                     filtered_location["precipitation_forecast"] = location_data["precipitation_forecast"]
                     print("  - Included precipitation forecast (county independent).", file=sys.stderr)
                 if "kg_context" in location_data:
                     filtered_location["kg_context"] = location_data["kg_context"]
                     print("  - Included knowledge graph context.", file=sys.stderr)
                 filtered_results.append(filtered_location)
                 print(f"  - Skipping further data for {location_name} due to status: {location_data['status']}", file=sys.stderr)
                 continue # Skip DB-dependent data for this location


        # Conditionally include/filter based on intent
        if intent.get('needs_county_info') and "county_data" in location_data:
            filtered_location["county_data"] = location_data["county_data"]
            print("  - Included county data.", file=sys.stderr)

        if intent.get('needs_precipitation_history') and "precipitation_history" in location_data:
            filtered_location["precipitation_history"] = location_data["precipitation_history"]
            print("  - Included precipitation history.", file=sys.stderr)

        if intent.get('needs_precipitation_forecast') and "precipitation_forecast" in location_data:
            filtered_location["precipitation_forecast"] = location_data["precipitation_forecast"]
            print("  - Included precipitation forecast.", file=sys.stderr)
        
        # New Layers - Conditional Inclusion
        if intent.get('needs_river_gauges') and "river_gauges" in location_data:
            filtered_location["river_gauges"] = location_data["river_gauges"]
            print(f"  - Included {len(location_data['river_gauges'])} river gauge records.", file=sys.stderr)

        if intent.get('needs_infrastructure') and "critical_infrastructure" in location_data:
            filtered_location["critical_infrastructure"] = location_data["critical_infrastructure"]
            print(f"  - Included {len(location_data['critical_infrastructure'])} infrastructure records.", file=sys.stderr)

        if intent.get('needs_land_cover') and "land_cover" in location_data:
            filtered_location["land_cover"] = location_data["land_cover"]
            print("  - Included land cover data.", file=sys.stderr)

        if intent.get('needs_elevation_data') and "elevation_data" in location_data:
            filtered_location["elevation_data"] = location_data["elevation_data"]
            print("  - Included elevation data.", file=sys.stderr)

        if intent.get('needs_bfe_data') and "base_flood_elevation" in location_data and location_data["base_flood_elevation"]:
            filtered_location["base_flood_elevation"] = location_data["base_flood_elevation"]
            print(f"  - Included {len(location_data['base_flood_elevation'])} BFE cross-sections.", file=sys.stderr)

        if intent.get('needs_floodplain_data') and "floodplain_100yr" in location_data:
            filtered_location["floodplain_100yr"] = location_data["floodplain_100yr"]
            count = len(location_data["floodplain_100yr"]) if location_data["floodplain_100yr"] else 0
            print(f"  - Included floodplain data ({count} zone(s) containing location).", file=sys.stderr)

        if intent.get('needs_flood_history') and "flood_event_history" in location_data:
            step_counter += 1
            print(f"\n[Step {step_counter}] Filtering flood events for {location_name}...", file=sys.stderr)
            flood_events = location_data["flood_event_history"]
            filtered_events = filter_flood_events(flood_events, intent.get('flood_event_filters', {}))
            if filtered_events: # Only include if not empty after filtering
                filtered_location["flood_event_history"] = filtered_events
                print(f"  - Included {len(filtered_events)} filtered flood events.", file=sys.stderr)
            else:
                 print("  - No flood events remained after filtering.", file=sys.stderr)


        if intent.get('needs_svi_data') and "social_vulnerability_index" in location_data:
            step_counter += 1
            print(f"\n[Step {step_counter}] Filtering SVI variables for {location_name}...", file=sys.stderr)
            svi_data = location_data["social_vulnerability_index"]
            if svi_data: # Ensure SVI data exists before trying to filter
                threshold = intent.get('svi_relevance_threshold', 0.3)
                filtered_svi = filter_svi_variables(svi_data, user_query, openai_api_key, threshold)
                # Only include SVI if filtering didn't remove everything meaningful
                if (filtered_svi.get("overall_ranking") and (filtered_svi["overall_ranking"].get("national") is not None or filtered_svi["overall_ranking"].get("state") is not None)) \
                or filtered_svi.get("themes") \
                or filtered_svi.get("variables"):
                    filtered_location["social_vulnerability_index"] = filtered_svi
                    print("  - Included filtered SVI data.", file=sys.stderr)
                else:
                    print("  - No relevant SVI data remained after filtering.", file=sys.stderr)

            else:
                 print("  - No SVI data was available to filter.", file=sys.stderr)

        # Always include KG context if available (not DB-dependent)
        if "kg_context" in location_data:
            filtered_location["kg_context"] = location_data["kg_context"]
            print("  - Included knowledge graph context.", file=sys.stderr)

        # Include real-time NOAA predictions only when intent requires it, and strip geometry
        if intent.get('needs_real_time_noaa') and "real_time_noaa_predictions" in location_data:
            noaa_data = location_data["real_time_noaa_predictions"]
            # Strip heavy geometry from NOAA data to reduce context size
            stripped_noaa = _strip_noaa_geometry(noaa_data)
            filtered_location["real_time_noaa_predictions"] = stripped_noaa
            print("  - Included real-time NOAA predictions (geometry stripped).", file=sys.stderr)
        elif "real_time_noaa_predictions" in location_data:
            print("  - Skipped NOAA predictions (not needed for this query).", file=sys.stderr)

        filtered_results.append(filtered_location)

    print("\n" + "="*50, file=sys.stderr)
    print("CONTEXT SELECTION COMPLETE", file=sys.stderr)
    print("="*50, file=sys.stderr)

    # Return structure expected by generate_llm_answer
    return {
        "query": user_query,
        "intent_analysis": intent, # Optional, for debugging
        "filtered_data": filtered_results
    }


# --- Main function for direct testing (prints to stderr) ---
def main_test():
    """
    Main function for testing the selection system interactively.
    """
    load_dotenv() # Load from project root .env expected here
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    if not OPENAI_API_KEY:
        print("Error: OPENAI_API_KEY not found in environment for testing.", file=sys.stderr)
        return

    print("="*50, file=sys.stderr)
    print("Context Selection System - Test Mode", file=sys.stderr)
    print("="*50, file=sys.stderr)

    example_query = input("\nEnter your query: ").strip()

    print("\nNote: In production, load retrieval_results from get_flood_context.py", file=sys.stderr)
    print("For testing, provide the path to a JSON file with retrieval results:", file=sys.stderr)

    json_path = input("Path to retrieval results JSON (e.g., flood_query_results.json): ").strip()
    retrieval_results = None

    if json_path and os.path.exists(json_path):
        try:
            with open(json_path, 'r') as f:
                # Assuming the file contains the *full* output from get_flood_context
                # which includes the 'full_retrieval_data' key
                full_data = json.load(f)
                if isinstance(full_data, dict) and 'full_retrieval_data' in full_data:
                     retrieval_results = full_data['full_retrieval_data']
                     print(f"Loaded 'full_retrieval_data' from {json_path}", file=sys.stderr)
                else:
                     # Maybe the file *only* contains the list?
                     retrieval_results = full_data
                     print(f"Loaded raw data from {json_path} (assuming it's the retrieval list)", file=sys.stderr)

        except json.JSONDecodeError:
            print(f"Error: Could not parse JSON from {json_path}", file=sys.stderr)
        except Exception as e:
            print(f"Error loading file {json_path}: {e}", file=sys.stderr)
    else:
        print("No valid file provided or file not found.", file=sys.stderr)


    if retrieval_results is not None:
         # Check if retrieval_results is a list, as expected
         if not isinstance(retrieval_results, list):
             print(f"Error: Loaded data from {json_path} is not a list as expected. Type: {type(retrieval_results)}", file=sys.stderr)
             return

         # Run the selection
         selected_context = select_relevant_context(
             retrieval_results,
             example_query,
             OPENAI_API_KEY
         )

         # Print results nicely to stderr for testing
         print("\n" + "="*50, file=sys.stderr)
         print("FILTERED CONTEXT (Ready for LLM)", file=sys.stderr)
         print("="*50, file=sys.stderr)
         print(json.dumps(selected_context, indent=2), file=sys.stderr)

         # Optionally save to file
         save = input("\nSave filtered context to file? (y/n): ").strip().lower()
         if save == 'y':
             output_path = "filtered_context_test_output.json"
             try:
                 with open(output_path, 'w') as f:
                     json.dump(selected_context, f, indent=2)
                 print(f"Saved to {output_path}", file=sys.stderr)
             except Exception as e:
                  print(f"Error saving file: {e}", file=sys.stderr)
    else:
        print("Could not load retrieval results. Cannot run context selection.", file=sys.stderr)


if __name__ == "__main__":
    # This block is for direct execution testing ONLY.
    # When imported or called by Node.js, this block does NOT run.
    main_test()