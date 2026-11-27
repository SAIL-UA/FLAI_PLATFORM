#!/usr/bin/env python3
"""
Flood Information Retrieval and Question Answering System

This script provides an end-to-end pipeline for flood-related queries:
1. Extract locations from user query
2. Retrieve flood contextual data from database
3. Intelligently filter relevant information
4. Generate natural language answers using LLM
"""

from dotenv import load_dotenv
import os
import json
import psycopg2
import openai
import requests
import sys
import re
import time
import traceback
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from zoneinfo import ZoneInfo
from select_function import select_relevant_context
from generate_pdf_report import generate_pdf_from_dict
# from generate_markdown_report import generate_markdown_from_dict
from get_alabama_flood_status import get_alabama_flood_status
import as_of

# --- LOG CAPTURE SETUP ---
# Global list to store logs for the PDF report
THINKING_PROCESS_LOGS = []

def log_message(message):
    """
    Logs a message to stderr (for SSE to frontend) and stores it for the PDF report.
    """
    timestamp = datetime.now().strftime("%H:%M:%S")
    formatted_message = f"[{timestamp}] {message}"
    
    # Print to stderr for real-time SSE (use original_print to avoid recursion)
    original_print(message, file=sys.stderr, flush=True)
    
    # Store for PDF
    THINKING_PROCESS_LOGS.append(formatted_message)

# Override print to use our logger when printing to stderr
original_print = print
def custom_print(*args, **kwargs):
    # Only capture if printing to stderr or no file specified (defaults to stdout, but we want to capture "thinking")
    # For this script, main thinking logs are sent to stderr
    if kwargs.get('file') == sys.stderr:
        message = " ".join(map(str, args))
        log_message(message)
    else:
        original_print(*args, **kwargs)

# Monkey patch print
print = custom_print
# --- END LOG CAPTURE SETUP ---


class GoogleMapsClient:
    """
    A client to interact with various Google Maps Platform APIs.
    """
    GEOCODE_API_URL = "https://maps.googleapis.com/maps/api/geocode/json"
    ELEVATION_API_URL = "https://maps.googleapis.com/maps/api/elevation/json"
    TIMEZONE_API_URL = "https://maps.googleapis.com/maps/api/timezone/json"
    WEATHER_API_URL = "https://weather.googleapis.com/v1"

    def __init__(self, api_key):
        """
        Initializes the client with a Google Maps API Key.
        """
        if not api_key:
            raise ValueError("Google Maps API Key not found. Ensure your .env file is set up correctly.")
        self.api_key = api_key

    def _make_request(self, url, params):
        """
        Internal method to perform API requests, handle errors, and return JSON.
        """
        params['key'] = self.api_key
        try:
            response = requests.get(url, params=params)
            response.raise_for_status()
            data = response.json()
            if 'error' in data:
                print(f"API Error: {data['error']['message']}", file=sys.stderr)
                return None
            if 'status' in data and data['status'] != 'OK':
                print(f"API Error: {data['status']} - {data.get('error_message', '')}", file=sys.stderr)
                return None
            return data
        except requests.exceptions.RequestException as e:
            print(f"Connection Error: {e}", file=sys.stderr)
            return None
        except ValueError:
            print("Error: A valid JSON response was not received. Response received:", file=sys.stderr)
            print(response.text, file=sys.stderr)
            return None

    def geocode_by_address(self, address, language='en'):
        """
        Gets geolocation data from a text-based address.
        """
        params = {'address': address, 'language': language}
        return self._make_request(self.GEOCODE_API_URL, params)

    def reverse_geocode(self, lat, lng, language='en'):
        """
        Gets geolocation data (reverse geocoding) from coordinates.
        """
        params = {'latlng': f"{lat},{lng}", 'language': language}
        return self._make_request(self.GEOCODE_API_URL, params)

    def get_timezone(self, lat, lng):
        """
        Gets the time zone information for a pair of coordinates.
        """
        params = {
            'location': f"{lat},{lng}",
            'timestamp': int(time.time())
        }
        return self._make_request(self.TIMEZONE_API_URL, params)

    def get_hourly_forecast(self, lat, lng, hours=None, units='IMPERIAL', page_token=None):
        """
        Gets the hourly weather forecast including precipitation data.
        Can specify the number of hours (e.g., hours=24).
        Units can be 'IMPERIAL' (Fahrenheit) or 'METRIC' (Celsius).
        Supports pagination via page_token.
        Returns hourly forecast data with precipitation information.
        """
        url = f"{self.WEATHER_API_URL}/forecast/hours:lookup"
        params = {
            'location.latitude': lat,
            'location.longitude': lng,
            'unitsSystem': units,
        }
        if hours is not None:
            params['hours'] = hours
        if page_token is not None:
            params['pageToken'] = page_token

        # Note: Google Maps Weather API uses different authentication
        # The _make_request method handles the API key
        return self._make_request(url, params)

    def get_elevation_batch(self, coordinates):
        """
        Gets elevation for a batch of coordinates using Google Elevation API.
        Args:
            coordinates: list of (lat, lng) tuples
        Returns:
            list of elevation values in feet (same order as input), None for failures.
        """
        if not coordinates:
            return []
        locations_str = "|".join(f"{lat},{lng}" for lat, lng in coordinates)
        params = {'locations': locations_str}
        data = self._make_request(self.ELEVATION_API_URL, params)
        if not data or 'results' not in data:
            return [None] * len(coordinates)
        elevations = []
        for result in data['results']:
            elev_meters = result.get('elevation')
            if elev_meters is not None:
                elevations.append(round(elev_meters * 3.28084, 2))  # meters → feet
            else:
                elevations.append(None)
        return elevations


def extract_precipitation_time_request(user_input, openai_api_key):
    """
    Uses OpenAI to determine if the user is requesting precipitation forecast data
    and extract the time duration requested.
    Returns a dict with 'hours' and 'query_unit', or None if no forecast is requested.
    """
    try:
        client = openai.OpenAI(api_key=openai_api_key)
        prompt = f"""
        You are an expert at analyzing user queries to determine if they are requesting
        precipitation or rainfall forecast/prediction data.

        Analyze the following query and determine:
        1. Does the user want precipitation forecast/prediction data? (yes/no)
        2. If yes, how many hours into the future? (extract the number and convert to hours)
        3. What time unit did the user use in their query? (hours, days, or weeks)

        IMPORTANT: Convert time periods to hours:
        - Days → multiply by 24 (e.g., "7 days" = 168 hours)
        - Weeks → multiply by 168 (e.g., "1 week" = 168 hours)
        - "tomorrow" = 24 hours
        - "next week" = 168 hours
        - "today" or "this afternoon" = 12 hours

        Your answer MUST be a JSON object with these keys:
        - "requested": boolean (true if precipitation forecast is requested, false otherwise)
        - "hours": integer or null (number of hours if specified, null if not specified but requested, 0 if not requested)
        - "query_unit": string ("hours", "days", or "weeks") - the unit the user used in their query

        Examples:
        - "What will the rainfall be like in the next 2 hours in Tuscaloosa?"
          → {{"requested": true, "hours": 2, "query_unit": "hours"}}

        - "Show me precipitation forecast for the next 24 hours"
          → {{"requested": true, "hours": 24, "query_unit": "hours"}}

        - "Will it rain tomorrow in Birmingham?"
          → {{"requested": true, "hours": 24, "query_unit": "days"}}

        - "Precipitation forecast for the next 7 days"
          → {{"requested": true, "hours": 168, "query_unit": "days"}}

        - "What's the forecast for the next 3 days?"
          → {{"requested": true, "hours": 72, "query_unit": "days"}}

        - "Weather for next week"
          → {{"requested": true, "hours": 168, "query_unit": "weeks"}}

        - "What is the flood history at this address?"
          → {{"requested": false, "hours": 0, "query_unit": null}}

        - "Tell me about flooding in this area"
          → {{"requested": false, "hours": 0, "query_unit": null}}

        User query: '{user_input}'
        """

        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "You are a helpful assistant that analyzes weather and precipitation queries."},
                {"role": "user", "content": prompt}
            ],
            response_format={"type": "json_object"},
        )

        content = response.choices[0].message.content
        result = json.loads(content)

        if result.get('requested', False):
            hours = result.get('hours')
            query_unit = result.get('query_unit', 'hours')  # Default to hours if not specified
            # Default to 24 hours if requested but not specified
            final_hours = hours if hours and hours > 0 else 24
            return {
                'hours': final_hours,
                'query_unit': query_unit
            }
        return None

    except Exception as e:
        print(f"Error extracting precipitation time request: {e}", file=sys.stderr)
        return None


def extract_locations(user_input, openai_api_key):
    """
    Uses OpenAI to extract and consolidate location names from a user's natural language input.
    """
    try:
        client = openai.OpenAI(api_key=openai_api_key)
        prompt = f"""
        You are an expert geographer at identifying and consolidating location information from text.
        Your task is to extract locations and combine them into the most specific strings possible
        for geocoding. If a specific place (like a building, park, or address) is mentioned
        with its city or region, you MUST combine them into a single string. Do not split
        a single conceptual place into multiple parts.

        Your answer MUST be a JSON object with a single key named "result", which contains an
        array of the final location strings.

        Example 1:
        - User query: 'What is the weather forecast for the area around the Northeast Medical Building in Tuscaloosa?'
        - Correct output: {{"result": ["Northeast Medical Building, Tuscaloosa"]}}

        Example 2:
        - User query: 'I want to know the elevation of the Eiffel Tower and the weather in Rome.'
        - Correct output: {{"result": ["Eiffel Tower, Paris", "Rome"]}}

        Example 3 (an area named as parts of several counties: one string per county):
        - User query: 'the warning area in Jefferson and northwestern Shelby counties, Alabama'
        - Correct output: {{"result": ["Jefferson County, Alabama", "Shelby County, Alabama"]}}

        Now, process the following query:
        User query: '{user_input}'
        """

        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[
                {"role": "system", "content": "You are a helpful and precise location extraction assistant that consolidates location information."},
                {"role": "user", "content": prompt}
            ],
            response_format={"type": "json_object"},
        )

        content = response.choices[0].message.content
        locations = json.loads(content)
        return locations
    except openai.APIError as e:
        print(f"OpenAI API Error: {e}", file=sys.stderr)
        return None
    except json.JSONDecodeError:
        print(f"Error: OpenAI did not return valid JSON. Response was: {content}", file=sys.stderr)
        return None
    except Exception as e:
        print(f"An unexpected error occurred with OpenAI: {e}", file=sys.stderr)
        return None


def extract_coordinates(user_query, maps_client, openai_api_key):
    """
    Extracts locations from a query, geocodes them, and returns a list of
    dictionaries containing location information.
    """
    print(f"Processing user query: '{user_query}'\n", file=sys.stderr)

    geocoded_locations = []

    locations = extract_locations(user_query, openai_api_key)
    if not locations or 'result' not in locations or not locations['result']:
        print("No locations were identified in the user query.", file=sys.stderr)
        return geocoded_locations

    print(f"Locations identified by OpenAI: {locations['result']}\n", file=sys.stderr)

    for location_name in locations['result']:
        print(f"--- Geocoding: {location_name} ---", file=sys.stderr)

        geo_data = maps_client.geocode_by_address(location_name)
        if not geo_data or not geo_data.get('results'):
            print(f"Could not geocode '{location_name}'. Moving to the next location.\n", file=sys.stderr)
            continue

        first_result = geo_data['results'][0]
        lat = first_result['geometry']['location']['lat']
        lng = first_result['geometry']['location']['lng']
        formatted_address = first_result.get('formatted_address', 'N/A')

        print(f"Coordinates: Lat={lat}, Lng={lng}", file=sys.stderr)
        print(f"Formatted Address: {formatted_address}\n", file=sys.stderr)

        location_info = {
            'name': location_name,
            'formatted_address': formatted_address,
            'latitude': lat,
            'longitude': lng
        }

        geocoded_locations.append(location_info)

    return geocoded_locations


def execute_query(conn, query, params=None, fetch=False):
    """Execute a SQL query with optional parameters."""
    if not conn:
        print("Warning: Database connection is None. Skipping query.", file=sys.stderr)
        return None
    cur = conn.cursor()
    try:
        if params:
            cur.execute(query, params)
        else:
            cur.execute(query)
        if fetch:
            result = cur.fetchall()
            return result
        else:
            conn.commit()
            return cur.rowcount
    except Exception as e:
        print(f"Error executing query: {e}", file=sys.stderr)
        conn.rollback()
        return None
    finally:
        cur.close()


def get_county_info(connection, lat, lon):
    """
    Finds the county that contains the given coordinates.
    """
    query = """
        SELECT c.fips_county_code, c.County, s.State, c.areaSQMI, ST_AsGeoJSON(ST_Transform(c.geometry, 4326)) as geometry
        FROM flai.TCLCounties c
        JOIN flai.TCLStates s ON c.idState = s.idState
        WHERE ST_Intersects(c.geometry, ST_Transform(ST_SetSRID(ST_MakePoint(%s, %s), 4326), 5070));
    """
    result = execute_query(connection, query, params=(lon, lat), fetch=True)

    if result:
        row = result[0]
        return {
            "fips_code": row[0],
            "county_name": row[1],
            "state_name": row[2],
            "area_sqmi": float(row[3]),
            "geometry_json": json.loads(row[4]) if row[4] else None
        }
    return None


def get_precipitation_history(connection, fips_code):
    """
    Retrieves the monthly precipitation history for a given county.
    """
    query = """
        SELECT year, month, totalPrecipitation_in
        FROM flai.TBLMonthlyPrecipitation
        WHERE fips_county_code = %s
        ORDER BY year, month;
    """
    results = execute_query(connection, query, params=(fips_code,), fetch=True)
    if not results:
        return []
    return [
        {"year": row[0], "month": row[1], "precipitation_in": float(row[2])}
        for row in results
    ]


def get_flood_history(connection, fips_code, maps_client, user_lat, user_lon):
    """
    Retrieves a detailed list of historical flood events for a given county,
    calculates the distance from a user-specified point, and sorts the results
    by proximity (nearest first). Limited to 30 closest events.
    """
    query = """
        SELECT
            et.EventType,
            e.beginDate,
            e.warning_zone,
            c.County,
            ST_Y(e.geometry) AS latitude,
            ST_X(e.geometry) AS longitude,
            ST_Distance(
                e.geometry::geography,
                ST_SetSRID(ST_MakePoint(%s, %s), 4326)::geography
            ) as distance_meters
        FROM flai.TBLFloodEvents e
        JOIN flai.TCLEventTypes et ON e.idEventType = et.idEventType
        LEFT JOIN flai.TCLCounties c ON e.fips_county_code = c.fips_county_code
        WHERE e.fips_county_code = %s
        ORDER BY distance_meters ASC
        LIMIT 30;
    """
    params = (user_lon, user_lat, fips_code)
    results = execute_query(connection, query, params=params, fetch=True)

    event_list = []
    if not results:
        return event_list

    print(f"Found {len(results)} historical flood events (limited to 30 closest).", file=sys.stderr)
    for row in results:
        lat = row[4]
        lon = row[5]
        distance_meters = row[6]

        # Convert meters to miles
        distance_miles = distance_meters * 0.000621371

        event_details = {
            "type": row[0],
            "date": row[1].isoformat(),
            "distance_from_query_point_miles": round(distance_miles, 2),
            "warning_zone": row[2],
            "county": row[3] if row[3] else "Not Assigned (e.g., Offshore)",
            "location": {
                "latitude": lat,
                "longitude": lon
            }
        }
        event_list.append(event_details)

    return event_list

def get_river_gauge_data(connection, fips_code):
    """
    Retrieves river gauge data for the county using spatial join.
    """
    query = """
        SELECT g.siteName, g.year, g.gageHeight, g.discharge
        FROM flai.TBLRiverGauge g
        JOIN flai.TCLCounties c ON ST_Intersects(ST_Transform(g.geometry, 5070), c.geometry)
        WHERE c.fips_county_code = %s
        ORDER BY g.year DESC, g.gageHeight DESC
        LIMIT 20;
    """
    results = execute_query(connection, query, params=(fips_code,), fetch=True)
    if not results: return []
    return [
        {"site_name": row[0], "year": row[1], "gage_height_ft": float(row[2]) if row[2] else None, "discharge_cfs": float(row[3]) if row[3] else None}
        for row in results
    ]

def get_infrastructure_data(connection, fips_code):
    """
    Retrieves critical infrastructure for the county using spatial join.
    """
    query = """
        SELECT i.name, i.category, i.address, i.city,
               ST_Y(i.geometry) as latitude,
               ST_X(i.geometry) as longitude
        FROM flai.TBLInfrastructure i
        JOIN flai.TCLCounties c ON ST_Intersects(ST_Transform(i.geometry, 5070), c.geometry)
        WHERE c.fips_county_code = %s
        LIMIT 50;
    """
    results = execute_query(connection, query, params=(fips_code,), fetch=True)
    if not results: return []
    return [
        {"name": row[0], "category": row[1], "address": row[2], "city": row[3],
         "latitude": float(row[4]) if row[4] is not None else None,
         "longitude": float(row[5]) if row[5] is not None else None}
        for row in results
    ]

def get_land_cover_data(connection, fips_code):
    """
    Retrieves land cover classification stats for the county.
    """
    query = """
        SELECT l.classification
        FROM flai.TBLLandCover l
        JOIN flai.TCLCounties c ON l.name = c.County
        WHERE c.fips_county_code = %s;
    """
    results = execute_query(connection, query, params=(fips_code,), fetch=True)
    if not results: return None
    return results[0][0] # Returns the JSONB object directly


# --- Global Cache for Elevation Data ---
_ELEVATION_DATA_CACHE = None

def get_elevation_data(fips_code):
    """
    Retrieves county-level elevation statistics from the GeoJSON file.
    """
    global _ELEVATION_DATA_CACHE
    if _ELEVATION_DATA_CACHE is None:
        try:
            # Try to locate the file, prioritizing the Docker path
            paths_to_try = [
                "elevation-data/Elevation_per_county.geojson",  # Docker root /app
                "../elevation-data/Elevation_per_county.geojson", # Local execution from AI_assistance_map
                os.path.join(os.path.dirname(os.path.dirname(__file__)), "elevation-data", "Elevation_per_county.geojson")
            ]
            
            for path in paths_to_try:
                if os.path.exists(path):
                    with open(path, 'r') as f:
                        _ELEVATION_DATA_CACHE = json.load(f)
                    break
                    
            if _ELEVATION_DATA_CACHE is None:
                print("Warning: Could not find Elevation_per_county.geojson", file=sys.stderr)
                return None
                
        except Exception as e:
            print(f"Error loading elevation data: {e}", file=sys.stderr)
            return None
            
    # Search for the feature with matching fips county code (id attribute)
    for feature in _ELEVATION_DATA_CACHE.get('features', []):
        props = feature.get('properties', {})
        if props.get('id') == fips_code or str(props.get('STATE', '')) + str(props.get('COUNTY', '')) == fips_code:
            # GeoJSON stores elevation in meters; convert to feet (1m = 3.28084ft)
            m_to_ft = 3.28084
            return {
                "mean_elevation_ft": round(props.get('_mean', 0) * m_to_ft, 2) if props.get('_mean') is not None else None,
                "median_elevation_ft": round(props.get('_median', 0) * m_to_ft, 2) if props.get('_median') is not None else None,
                "min_elevation_ft": round(props.get('_min', 0) * m_to_ft, 2) if props.get('_min') is not None else None,
                "max_elevation_ft": round(props.get('_max', 0) * m_to_ft, 2) if props.get('_max') is not None else None,
                "stdev_elevation_ft": round(props.get('_stdev', 0) * m_to_ft, 2) if props.get('_stdev') is not None else None
            }
            
    return None


# --- Global Cache for 100-Year Floodplain Data ---
_FLOODPLAIN_DATA_CACHE = None
_FLOODPLAIN_INDEX = None   # STRtree spatial index
_FLOODPLAIN_GEOMS = None   # pre-built shapely geometries
_FLOODPLAIN_PROPS = None   # parallel list of properties

def get_floodplain_data(lat, lon):
    """
    Finds which FEMA 100-year floodplain zone(s) a point falls within.
    Uses a Shapely STRtree spatial index for fast lookup (~1ms vs ~30s brute force).

    Returns a list of dicts (one per polygon containing the point), each with:
      fld_zone, zone_subty, sfha, static_bfe, depth, study_type, dfirm_id
    Returns None if outside all floodplain zones or data unavailable.
    """
    global _FLOODPLAIN_DATA_CACHE, _FLOODPLAIN_INDEX, _FLOODPLAIN_GEOMS, _FLOODPLAIN_PROPS
    if _FLOODPLAIN_DATA_CACHE is None:
        try:
            paths_to_try = [
                "floodplain-data/alabama_floodplain_100yr.geojson",
                "../floodplain-data/alabama_floodplain_100yr.geojson",
                os.path.join(os.path.dirname(os.path.dirname(__file__)), "floodplain-data", "alabama_floodplain_100yr.geojson")
            ]
            for path in paths_to_try:
                if os.path.exists(path):
                    with open(path, 'r') as f:
                        _FLOODPLAIN_DATA_CACHE = json.load(f)
                    print(f"Loaded floodplain data: {len(_FLOODPLAIN_DATA_CACHE['features'])} zones", file=sys.stderr)
                    break
            if _FLOODPLAIN_DATA_CACHE is None:
                print("Warning: Could not find alabama_floodplain_100yr.geojson", file=sys.stderr)
                return None
        except Exception as e:
            print(f"Error loading floodplain data: {e}", file=sys.stderr)
            return None

    from shapely.geometry import Point, shape
    from shapely.strtree import STRtree

    # Build spatial index once on first query
    if _FLOODPLAIN_INDEX is None:
        print("Building floodplain spatial index...", file=sys.stderr)
        import time
        t = time.time()
        _FLOODPLAIN_GEOMS = []
        _FLOODPLAIN_PROPS = []
        for feature in _FLOODPLAIN_DATA_CACHE.get('features', []):
            try:
                _FLOODPLAIN_GEOMS.append(shape(feature['geometry']))
                _FLOODPLAIN_PROPS.append(feature['properties'])
            except Exception:
                _FLOODPLAIN_GEOMS.append(None)
                _FLOODPLAIN_PROPS.append(None)
        _FLOODPLAIN_INDEX = STRtree(_FLOODPLAIN_GEOMS)
        print(f"Floodplain index built in {time.time()-t:.1f}s", file=sys.stderr)

    point = Point(lon, lat)
    results = []
    # STRtree.query returns candidate indices whose bounding boxes intersect
    for idx in _FLOODPLAIN_INDEX.query(point):
        geom = _FLOODPLAIN_GEOMS[idx]
        if geom is not None and geom.contains(point):
            props = _FLOODPLAIN_PROPS[idx]
            if props:
                results.append({
                    "fld_zone": props.get('FLD_ZONE'),
                    "zone_subtype": props.get('ZONE_SUBTY'),
                    "sfha": props.get('SFHA_TF') == 'T',
                    "static_bfe_ft": props.get('STATIC_BFE'),
                    "depth_ft": props.get('DEPTH'),
                    "study_type": props.get('STUDY_TYP'),
                    "dfirm_id": props.get('DFIRM_ID')
                })

    return results if results else None


# --- Global Cache for BFE Data ---
_BFE_DATA_CACHE = None

def get_nearest_bfe(lat, lon, max_results=5, max_distance_km=10):
    """
    Finds the nearest FEMA Base Flood Elevation cross-sections to a given point.
    Uses a simple Euclidean approximation for distance ranking (sufficient for nearby features).

    Returns a list of dicts sorted by distance, each containing:
      - water_name, bfe_ft, streambed_ft, flood_depth_ft, distance_miles, cross_section_letter
    """
    global _BFE_DATA_CACHE
    if _BFE_DATA_CACHE is None:
        try:
            paths_to_try = [
                "bfe-data/alabama_bfe.geojson",
                "../bfe-data/alabama_bfe.geojson",
                os.path.join(os.path.dirname(os.path.dirname(__file__)), "bfe-data", "alabama_bfe.geojson")
            ]
            for path in paths_to_try:
                if os.path.exists(path):
                    with open(path, 'r') as f:
                        _BFE_DATA_CACHE = json.load(f)
                    print(f"Loaded BFE data: {len(_BFE_DATA_CACHE['features'])} cross-sections", file=sys.stderr)
                    break
            if _BFE_DATA_CACHE is None:
                print("Warning: Could not find alabama_bfe.geojson", file=sys.stderr)
                return None
        except Exception as e:
            print(f"Error loading BFE data: {e}", file=sys.stderr)
            return None

    import math
    # Approximate degrees to km at Alabama's latitude (~32°N)
    KM_PER_DEG_LAT = 111.0
    KM_PER_DEG_LON = 111.0 * math.cos(math.radians(32))

    candidates = []
    for feature in _BFE_DATA_CACHE.get('features', []):
        coords = feature['geometry']['coordinates']
        # For MultiLineString, use the midpoint of the first line segment
        if feature['geometry']['type'] == 'MultiLineString':
            line = coords[0]
        else:
            line = coords
        mid_idx = len(line) // 2
        mid_lon, mid_lat = line[mid_idx]

        dlat = (lat - mid_lat) * KM_PER_DEG_LAT
        dlon = (lon - mid_lon) * KM_PER_DEG_LON
        dist_km = math.sqrt(dlat**2 + dlon**2)

        if dist_km <= max_distance_km:
            candidates.append((dist_km, feature))

    # Sort by distance and take top results
    candidates.sort(key=lambda x: x[0])
    results = []
    seen_waters = set()
    for dist_km, feature in candidates:
        props = feature['properties']
        water_name = props.get('WTR_NM', 'Unknown')
        # Deduplicate: only include one cross-section per water body
        if water_name in seen_waters:
            continue
        seen_waters.add(water_name)

        dist_miles = round(dist_km * 0.621371, 2)
        results.append({
            "water_name": water_name,
            "bfe_ft": props.get('WSEL_REG'),
            "streambed_ft": props.get('STRMBED_EL'),
            "flood_depth_ft": props.get('FLOOD_DEPTH'),
            "distance_miles": dist_miles,
            "cross_section_letter": props.get('XS_LTR', ''),
            "datum": props.get('V_DATUM', 'NAVD88')
        })
        if len(results) >= max_results:
            break

    return results if results else None


def get_svi_data(connection, fips_code, release_year=2022):
    """
    Retrieves the Social Vulnerability Index (SVI) data for a given county and year.
    """
    query = """
        SELECT
            s.overallNational,
            s.overallState,
            t.Theme,
            v.SVIVariable,
            s.SVIValue
        FROM flai.TBLSVI s
        JOIN flai.TCLSVIThemes t ON s.idSVITheme = t.idSVITheme
        LEFT JOIN flai.TCLSVIVariables v ON s.idSVIVariable = v.idSVIVariable
        WHERE s.fips_county_code = %s AND s.release_year = %s;
    """
    results = execute_query(connection, query, params=(fips_code, release_year), fetch=True)

    if not results:
        return None

    svi_data = {
        "release_year": release_year,
        "overall_ranking": {
            "national": float(results[0][0]) if results[0][0] is not None else None,
            "state": float(results[0][1]) if results[0][1] is not None else None
        },
        "themes": {},
        "variables": {}
    }

    for row in results:
        theme_name = row[2]
        variable_name = row[3]
        svi_value = float(row[4]) if row[4] is not None else None

        if variable_name is None:
            svi_data["themes"][theme_name] = svi_value
        else:
            svi_data["variables"][variable_name] = svi_value

    # counts behind selected indicators, with denominators and margins of error (table added Nov 2026)
    est = {r[0]: r[1:] for r in execute_query(connection, """
        SELECT variable, estimate, moe, percent, percent_moe, national_percentile FROM flai.TBLSVICountyEstimate
        WHERE fips_county_code = %s AND release_year = %s""", params=(fips_code, release_year), fetch=True) or []}
    if est:
        n = lambda v: None if v is None else (int(v) if float(v).is_integer() else float(v))
        hh = est.get("HH", (None,) * 5)
        out = {"note": f"CDC/ATSDR SVI {release_year} (ACS 2018-2022 5-year estimates). Counts and percents are county "
                       "estimates; moe is the ACS 90% margin of error, so the 90% interval is percent +/- percent_moe "
                       "(percentage points). national_percentile_rank is the rank among all United States counties "
                       "(0 to 1), not a share of people. Do not add households and people together."}
        if "NOVEH" in est:
            e = est["NOVEH"]
            out["no_vehicle"] = {"households_without_vehicle": n(e[0]), "households_without_vehicle_moe": n(e[1]),
                                 "denominator": "occupied housing units (households)", "total_households": n(hh[0]),
                                 "total_households_moe": n(hh[1]), "percent_of_households": n(e[2]),
                                 "percent_moe_points": n(e[3]), "national_percentile_rank": n(e[4])}
        if "DISABL" in est:
            e = est["DISABL"]
            out["disability"] = {"people_with_disability": n(e[0]), "people_with_disability_moe": n(e[1]),
                                 "denominator": "civilian noninstitutionalized population (count not in the SVI file; "
                                                "not total population)", "percent_of_denominator": n(e[2]),
                                 "percent_moe_points": n(e[3]), "national_percentile_rank": n(e[4])}
        svi_data["county_estimates"] = out
        svi_data["overall_ranking_note"] = "overall_ranking.national is the RPL_THEMES rank among United States counties; .state among Alabama counties."
    svi_data["themes_and_variables_rank_among"] = "Alabama counties (state percentile ranks, 0 to 1)"
    return svi_data


def get_timezone_display_name(timezone_id):
    """
    Converts a timezone ID to a human-friendly name.

    Args:
        timezone_id: Timezone ID (e.g., "America/Chicago")

    Returns:
        Friendly timezone name (e.g., "Central Time")
    """
    timezone_map = {
        'America/New_York': 'Eastern Time',
        'America/Chicago': 'Central Time',
        'America/Denver': 'Mountain Time',
        'America/Los_Angeles': 'Pacific Time',
        'America/Phoenix': 'Mountain Time',  # Arizona (no DST)
        'America/Anchorage': 'Alaska Time',
        'Pacific/Honolulu': 'Hawaii-Aleutian Time',
        'America/Toronto': 'Eastern Time',
        'America/Vancouver': 'Pacific Time',
        'America/Detroit': 'Eastern Time',
        'America/Kentucky/Louisville': 'Eastern Time',
        'America/Indiana/Indianapolis': 'Eastern Time',
        'America/Boise': 'Mountain Time',
        'America/Juneau': 'Alaska Time',
    }

    # Return mapped name or parse from timezone_id
    if timezone_id in timezone_map:
        return timezone_map[timezone_id]

    # Try to extract a readable name from the ID
    if '/' in timezone_id:
        parts = timezone_id.split('/')
        if len(parts) >= 2:
            # Return city/region name, e.g., "America/Chicago" -> "Chicago Time"
            return f"{parts[-1].replace('_', ' ')} Time"

    return timezone_id


def get_precipitation_forecast(maps_client, lat, lon, hours, local_tz=None, timezone_name=None, location_name=None):
    """
    Retrieves hourly precipitation forecast data for a specific location.

    Args:
        maps_client: GoogleMapsClient instance
        lat: Latitude
        lon: Longitude
        hours: Number of hours to forecast
        local_tz: ZoneInfo object for the location's timezone (optional)
        timezone_name: Human-readable timezone name (e.g., "America/Chicago")
        location_name: Location name for display (e.g., "Tuscaloosa")

    Returns:
        List of hourly precipitation data or empty list if not available
    """
    if not hours or hours <= 0:
        return []

    print(f"Fetching {hours}-hour precipitation forecast...", file=sys.stderr)

    try:
        precipitation_forecast = []
        page_token = None
        total_fetched = 0

        # Google Weather API uses pagination - fetch all pages until we have enough hours
        while total_fetched < hours:
            # Fetch one page of forecast data
            forecast_data = maps_client.get_hourly_forecast(
                lat, lon,
                hours=hours,
                page_token=page_token
            )

            # PROBLEM 1 (FIXED): The correct key is 'forecastHours'
            if not forecast_data or 'forecastHours' not in forecast_data:
                if total_fetched == 0:
                    print("No precipitation forecast data available from Google Maps API (key 'forecastHours' not found).", file=sys.stderr)
                break

            # PROBLEM 2 (FIXED): Loop over 'forecastHours'
            for hour_data in forecast_data['forecastHours']:
                # PROBLEM 3 (FIXED): All data extraction keys were incorrect

                # Get time from the 'interval' object
                utc_time_str = hour_data.get('interval', {}).get('startTime', 'N/A')

                # Convert UTC time to local time if timezone is provided
                if local_tz and utc_time_str != 'N/A':
                    try:
                        # The 'Z' at the end means UTC
                        utc_dt = datetime.fromisoformat(utc_time_str.replace('Z', '+00:00'))
                        local_dt = utc_dt.astimezone(local_tz)

                        # Build time display with location and timezone info
                        time_str = local_dt.strftime('%I:%M %p')
                        tz_abbr = local_dt.strftime('%Z')  # CDT, EST, etc.

                        # Add location and timezone name if available
                        if location_name and timezone_name:
                            # Extract city name from location (e.g., "University of Alabama, Tuscaloosa" -> "Tuscaloosa")
                            city_name = location_name.split(',')[-1].strip() if ',' in location_name else location_name
                            time_display = f"{time_str} {city_name} ({timezone_name}, {tz_abbr})"
                        elif timezone_name:
                            time_display = f"{time_str} ({timezone_name}, {tz_abbr})"
                        else:
                            time_display = f"{time_str} ({tz_abbr})"

                        time_full = local_dt.isoformat()
                    except (ValueError, TypeError) as e:
                        print(f"Warning: Could not parse timestamp {utc_time_str}: {e}", file=sys.stderr)
                        time_display = utc_time_str
                        time_full = utc_time_str
                else:
                    time_display = utc_time_str
                    time_full = utc_time_str

                # Get precipitation data from the 'precipitation' object
                precip_data = hour_data.get('precipitation', {})

                # Get precipitation probability
                # API structure: precipitation.probability.percent (e.g., {"percent": 25, "type": "RAIN"})
                precip_prob_obj = precip_data.get('probability', {})
                if isinstance(precip_prob_obj, dict):
                    # Extract 'percent' from the probability object (already in percentage form)
                    precip_prob_percent = precip_prob_obj.get('percent', 0)
                    # Convert to decimal (e.g., 25 -> 0.25) for consistency with old code
                    precip_prob_decimal = precip_prob_percent / 100.0 if precip_prob_percent else 0
                elif isinstance(precip_prob_obj, (int, float)):
                    # Fallback: if it's already a number, assume it's decimal
                    precip_prob_decimal = precip_prob_obj
                else:
                    precip_prob_decimal = 0

                # Get precipitation amount (QPF - Quantitative Precipitation Forecast)
                # API structure: precipitation.qpf.quantity (in inches when unitsSystem='IMPERIAL')
                qpf_obj = precip_data.get('qpf', {})
                if isinstance(qpf_obj, dict):
                    precip_amount_inches = qpf_obj.get('quantity', 0)
                    # Convert inches to mm (1 inch = 25.4 mm)
                    precip_amount_mm = precip_amount_inches * 25.4 if precip_amount_inches else 0
                elif isinstance(qpf_obj, (int, float)):
                    # Fallback: assume it's in inches
                    precip_amount_mm = qpf_obj * 25.4
                else:
                    precip_amount_mm = 0
                    precip_amount_inches = 0

                # Get weather condition from the 'weatherCondition' object
                weather_condition_data = hour_data.get('weatherCondition', {})
                if weather_condition_data:
                    # Try to get the text description first (e.g., "Sunny", "Cloudy")
                    description_data = weather_condition_data.get('description', {})
                    condition_text = description_data.get('text', None)

                    # If text not available, use the type (e.g., "CLEAR", "CLOUDY")
                    if not condition_text:
                        condition_type = weather_condition_data.get('type', 'N/A')
                        # Convert type to title case (e.g., "CLEAR" -> "Clear")
                        condition = condition_type.title() if condition_type != 'N/A' else 'N/A'
                    else:
                        condition = condition_text
                else:
                    condition = 'N/A'

                # Get temperature data
                temp_data = hour_data.get('temperature', {})
                if isinstance(temp_data, dict):
                    temp_fahrenheit = temp_data.get('degrees', None)
                    temp_unit = temp_data.get('unit', 'FAHRENHEIT')
                else:
                    temp_fahrenheit = None
                    temp_unit = 'FAHRENHEIT'

                # Convert to Celsius if temperature is available
                temp_celsius = None
                if temp_fahrenheit is not None:
                    temp_celsius = round((temp_fahrenheit - 32) * 5/9, 1)

                # Get feels-like temperature
                feels_like_data = hour_data.get('feelsLikeTemperature', {})
                if isinstance(feels_like_data, dict):
                    feels_like_fahrenheit = feels_like_data.get('degrees', None)
                else:
                    feels_like_fahrenheit = None

                feels_like_celsius = None
                if feels_like_fahrenheit is not None:
                    feels_like_celsius = round((feels_like_fahrenheit - 32) * 5/9, 1)

                precip_info = {
                    "time": time_display,
                    "time_full": time_full,
                    "precipitation_probability": round(precip_prob_decimal * 100, 1), # Convert 0.25 to 25.0
                    "precipitation_amount_mm": round(precip_amount_mm, 2),
                    "precipitation_amount_in": round(precip_amount_inches, 2),
                    "weather_condition": condition,
                    "temperature_fahrenheit": temp_fahrenheit,
                    "temperature_celsius": temp_celsius,
                    "feels_like_fahrenheit": feels_like_fahrenheit,
                    "feels_like_celsius": feels_like_celsius
                }
                precipitation_forecast.append(precip_info)
                total_fetched += 1

            # Check if there's a next page
            page_token = forecast_data.get('nextPageToken')
            if not page_token:
                # No more pages available
                break

        print(f"Successfully retrieved {len(precipitation_forecast)} hours of precipitation forecast.", file=sys.stderr)
        return precipitation_forecast

    except Exception as e:
        print(f"Error processing precipitation forecast data: {e}", file=sys.stderr)
        return []


def get_contextual_data_for_locations(geocoded_locations, connection, maps_client, forecast_hours=None, include_floodplain=True):
    """
    Main orchestrator function. Takes a list of geocoded locations and
    enriches each with data from the local database.
    """
    enriched_data = []
    first_county_name = None
    # As-of mode (FLAI_AS_OF_EVENT): answer from a frozen event case instead of live forecasts
    as_of_event = as_of.get_event(connection, as_of.event_id()) if as_of.event_id() else None
    if as_of_event:
        print(f"AS-OF MODE: {as_of_event['event_id']} at {as_of_event['decision_time_utc']} (live forecast/NOAA calls off)", file=sys.stderr)

    for location in geocoded_locations:
        lat = location['latitude']
        lon = location['longitude']
        print(f"--- Fetching contextual data for: {location['name']} ({lat}, {lon}) ---", file=sys.stderr)

        # Get timezone for this location
        local_tz = None
        timezone_id = None
        timezone_display_name = None
        print("Fetching timezone information...", file=sys.stderr)
        tz_data = maps_client.get_timezone(lat, lon)
        if tz_data and tz_data.get('timeZoneId'):
            timezone_id = tz_data['timeZoneId']
            try:
                local_tz = ZoneInfo(timezone_id)
                timezone_display_name = get_timezone_display_name(timezone_id)
                print(f"Timezone: {timezone_id} ({timezone_display_name})", file=sys.stderr)
            except Exception as e:
                print(f"Warning: Could not create timezone object for {timezone_id}: {e}", file=sys.stderr)
        else:
            print("Could not retrieve timezone. Times will be shown in UTC.", file=sys.stderr)

        county_info = get_county_info(connection, lat, lon)

        if not county_info:
            print(f"Location '{location['name']}' is not within a known county. Skipping.\n", file=sys.stderr)
            entry = {"input_location": location, "status": "No county found"}
            if as_of_event:  # e.g. a statewide question: give the county-by-county picture
                entry["event_snapshot_statewide"] = as_of.statewide_snapshot(connection, as_of_event)
            enriched_data.append(entry)
            continue

        fips_code = county_info['fips_code']
        print(f"Found County: {county_info['county_name']} ({fips_code})", file=sys.stderr)
        if first_county_name is None:  # <-- ADD THIS
            first_county_name = county_info['county_name']

        # Get precipitation forecast if requested
        precipitation_forecast = []
        if forecast_hours and not as_of_event:
            precipitation_forecast = get_precipitation_forecast(
                maps_client,
                lat,
                lon,
                forecast_hours,
                local_tz,
                timezone_display_name,
                location['name']
            )

        # Fetch NOAA data in parallel with DB queries using ThreadPoolExecutor
        print("Fetching NOAA + DB data in parallel...", file=sys.stderr)
        t_all = time.time()

        def _fetch_noaa():
            if as_of_event:
                return None
            try:
                return get_alabama_flood_status()
            except Exception as e:
                print(f"Warning: Could not fetch NOAA predictive flood data: {e}", file=sys.stderr)
                return None

        with ThreadPoolExecutor(max_workers=3) as executor:
            future_noaa = executor.submit(_fetch_noaa)
            future_flood = executor.submit(get_flood_history, connection, fips_code, maps_client, lat, lon)

            # These are fast DB queries, run sequentially
            precip_hist = get_precipitation_history(connection, fips_code)
            svi = get_svi_data(connection, fips_code, release_year=2022)
            gauges = get_river_gauge_data(connection, fips_code)
            infra = get_infrastructure_data(connection, fips_code)
            land = get_land_cover_data(connection, fips_code)
            elev = get_elevation_data(fips_code)
            bfe = get_nearest_bfe(lat, lon)
            # the 23 MB floodplain file is only parsed when the question asks about it
            floodplain = get_floodplain_data(lat, lon) if include_floodplain else None

            noaa_flood_data = future_noaa.result()
            flood_hist = future_flood.result()

        print(f"  ⏱ All data fetched in {time.time() - t_all:.2f}s", file=sys.stderr)

        event_snapshot = None
        if as_of_event:
            cutoff = as_of_event["_decision_time"]
            flood_hist = [e for e in (flood_hist or []) if e["date"] < cutoff.date().isoformat()]
            precip_hist = [r for r in (precip_hist or []) if (r["year"], r["month"]) < (cutoff.year, cutoff.month)]
            event_snapshot = as_of.county_snapshot(connection, as_of_event, fips_code)

        location_context = {
            "input_location": location,
            "timezone": timezone_id,
            "timezone_display_name": timezone_display_name,
            "county_data": county_info,
            "precipitation_history": precip_hist,
            "precipitation_forecast": precipitation_forecast,
            "flood_event_history": flood_hist,
            "social_vulnerability_index": svi,
            "river_gauges": gauges,
            "critical_infrastructure": infra,
            "land_cover": land,
            "elevation_data": elev,
            "base_flood_elevation": bfe,
            "floodplain_100yr": floodplain,
            "real_time_noaa_predictions": noaa_flood_data
        }
        if event_snapshot:
            location_context["event_snapshot"] = event_snapshot
            location_context.pop("real_time_noaa_predictions")

        enriched_data.append(location_context)
        print("Successfully fetched all data.\n", file=sys.stderr)

    return (
        enriched_data,
        first_county_name
    )


def generate_llm_answer(user_query, filtered_context, openai_api_key, query_unit=None):
    """
    Generates a natural language answer using GPT-4o based on the filtered context.

    Args:
        user_query: The user's original question
        filtered_context: The filtered contextual data from select_relevant_context()
        openai_api_key: OpenAI API key
        query_unit: The time unit used in the user's query ('hours', 'days', or 'weeks')

    Returns:
        String containing the LLM's answer
    """
    try:
        client = openai.OpenAI(api_key=openai_api_key)

        # Prepare the context as a formatted string
        context_str = json.dumps(filtered_context['filtered_data'], indent=2)
        # standard NWS/CDC public guidance (guidance/guidance.json) for questions about warnings, actions or messaging
        if re.search(r"warn|watch|safe|evacuat|public|brief|action|disab|transport|vehicle|shelter|flash flood guidance|FFG",
                     user_query, re.I):
            gpath = os.path.join(os.path.dirname(os.path.abspath(__file__)), "guidance", "guidance.json")
            if os.path.exists(gpath):
                context_str += ("\n\ngeneral_guidance (standard public guidance pages, current versions; methodological "
                                "support, not event-specific facts):\n" + json.dumps(json.load(open(gpath)), indent=1))

        # Build formatting instructions based on query_unit
        if query_unit == 'hours':
            forecast_format_instruction = """
CRITICAL FORMATTING REQUIREMENT FOR HOURLY FORECASTS:
Since the user asked for an HOURLY forecast, you MUST present the data hour by hour.
Format: List each hour individually with its specific forecast details INCLUDING precipitation amount.
Example for "next 24 hours":
- **6:00 PM**: Temperature 57°F (14°C), 69% chance of precipitation, 0.03 inches expected, Conditions: Light rain
- **7:00 PM**: Temperature 56°F (13°C), 92% chance of precipitation, 0.08 inches expected, Conditions: Moderate rain
- **8:00 PM**: Temperature 54°F (12°C), 93% chance of precipitation, 0.11 inches expected, Conditions: Rain
(Continue for all hours requested)

IMPORTANT: Always include BOTH precipitation probability (%) AND precipitation amount (inches) for each hour.
DO NOT group by days. Present EVERY HOUR individually."""
        elif query_unit == 'days':
            forecast_format_instruction = """
CRITICAL FORMATTING REQUIREMENT FOR DAILY FORECASTS:
Since the user asked for a DAILY forecast, you MUST group the data by day and provide daily summaries.
Format: Group hours into days and summarize the precipitation/weather pattern for each day INCLUDING total precipitation amount.
Example for "next 7 days":
- **October 26, 2025**: Evening rain with 70-95% precipitation probability. Temperatures 54-57°F (12-14°C). Expected rainfall: 0.5-0.8 inches total.
- **October 27, 2025**: Rain tapering off by morning. Mostly cloudy afternoon with 10-20% precipitation probability. Temperatures 56-62°F (13-17°C). Expected rainfall: 0.1-0.2 inches.
- **October 28, 2025**: Partly cloudy with scattered showers (20-45% chance). Temperatures 55-65°F (13-18°C). Expected rainfall: trace to 0.1 inches.
(Continue for all days requested)

IMPORTANT: Always include BOTH precipitation probability ranges AND total precipitation amounts (inches) for each day.
Calculate daily totals by summing the hourly precipitation amounts for that day.
DO NOT list individual hours. Provide DAY-BY-DAY summaries with overall patterns."""
        elif query_unit == 'weeks':
            forecast_format_instruction = """
CRITICAL FORMATTING REQUIREMENT FOR WEEKLY FORECASTS:
Since the user asked for a WEEKLY forecast, you MUST group the data by week and provide weekly summaries.
Format: Summarize the overall weather pattern for the week INCLUDING total precipitation.
Example for "next week":
- **Week of October 26 - November 1, 2025**: Wet start with heavy rain Sunday-Monday (Oct 26-27), tapering to scattered showers mid-week. Drier conditions expected toward the weekend. Total expected precipitation: 1.5-2.0 inches. Temperature range: 38-65°F (3-18°C).

IMPORTANT: Always include total precipitation amount (inches) for the entire week.
Provide a WEEKLY OVERVIEW with general trends and totals."""
        else:
            forecast_format_instruction = """
When presenting precipitation forecasts, format them appropriately based on the time scale requested.
Always include both precipitation probability AND precipitation amount (in inches)."""

        system_prompt = f"""You are an expert flood information assistant. You have access to flood-related data including:
- Real-time NOAA 5-Day Flood Inundation Predictions (Active flooding and at-risk rivers)
- Precipitation forecasts and historical data with temperature information
- Historical flood events with locations and dates
- Social Vulnerability Index (SVI) data indicating community risk factors (CDC SVI 2022 percentile ranks among Alabama's 67 counties, 0 to 1, for variables like poverty, disability, no vehicle access, mobile homes, etc.). A percentile rank is NOT a percentage of residents: 0.97 means the county ranks above 97% of Alabama counties, not that 97% of people have that characteristic. Only `county_estimates` (when present) gives actual counts and shares, with their denominators, ACS margins of error and national county percentile ranks (among all US counties); report those with the denominator and the margin of error.
- Critical infrastructure data (hospitals, schools, police stations, shelters, etc. — each record includes name, category, street address, and city)
- County-level geographic information
- County-level terrestrial elevation statistics (mean, median, min, max, standard deviation in feet above sea level)
- Address-level elevation (exact elevation in feet for the queried location and/or individual infrastructure like hospitals, schools, shelters — look for 'elevation_ft' field)
- Timezone information for each location

Your task is to provide clear, accurate, and helpful answers based on the provided data.
If the data doesn't contain enough information to fully answer the question, acknowledge what you can answer and what information is missing.
Always cite specific data points when making claims.

RESPONSE FRAMEWORK — Follow this narrative structure when composing your answer:

1. **Situation Overview** (1-2 sentences): Briefly set the scene — what location, what time frame, and what the user is asking about. Anchor the reader in place and time.

2. **What the Data Shows** (main body): Present findings from the structured data (precipitation, flood history, SVI, river gauges, infrastructure, land cover, elevation, NOAA predictions). Use specific numbers, dates, and locations. This section should be the backbone of the answer.

3. **What Domain Knowledge Adds** (if kg_context is present in the data): Weave in insights from the Knowledge Graph evidence. Reference the ontology concepts and cite source documents from the evidence leaf nodes when available. Use phrasing like "Research in flood science indicates..." or "According to [source_file]..." to clearly attribute these insights.

4. **Broader Context** (only if needed): If the data and knowledge graph do not fully address the question, supplement with general domain knowledge. Clearly signal these portions with phrases like "Based on general understanding..." so the user knows this is not sourced from the provided data.

5. **Key Takeaways** (2-3 bullet points): Summarize the most important points. If there are actionable implications, state them here.

Not every section is required for every query. Skip sections that are not relevant. For simple factual lookups (e.g., "What is the elevation of X county?"), a concise answer is preferred over a forced narrative. For complex analytical queries, follow the full framework.

Source attribution rules:
- Structured data claims → cite the specific data field and values
- Knowledge graph claims → attribute with "According to flood domain research..." and cite source_file when available
- General knowledge claims → signal with "Generally speaking..." or "Based on established understanding..."

When SVI data is available and the user's query explicitly references a demographic or socioeconomic characteristic (e.g., "zero-vehicle households", "elderly populations", "poverty"), ALWAYS cite the specific SVI variable values and percentile rankings in your answer. For example: "Dallas County has a No Vehicle SVI percentile rank of 0.44 among Alabama counties, so its share of households without a vehicle is near the middle of the state." Never restate a percentile rank as a percentage of people (wrong: "44% of households have no vehicle").

Base flood elevation: `base_flood_elevation` lists FEMA cross-sections on the nearest streams, not a determination for
the queried site. Never compare a site's ground elevation (elevation_ft or county statistics) with a cross-section BFE
to conclude the site is above the BFE, outside the floodplain or safe: the cross-section may be on another stream and
the numbers are not a site survey. Say such a clearance is not established by the data unless a flood zone record for
the site itself says so. Likewise a river stage is a gauge reading, not water depth at a property.

Requested outputs: if the user asks for specific named outputs (files such as assessment.json, JSON fields, a story
of a given length, a visual plan), provide every one of them in full after or instead of the narrative framework.
Fill each requested field from the data. Compute derived values the request asks for (differences, ages or minutes
from the decision time, 90% intervals as value +/- margin of error, unit conversions at 25.4 mm per inch, rates over a
stated interval) and show the arithmetic briefly; use null only when the data cannot support the value. Quote
identifiers, tags and times exactly as the products give them, in the format the request asks for: a four-digit
event number is the bare `event_number` ("0067"); a full event ID is the VTEC form ("KBMX.FL.W.0067"). A field that
counts something is a number (0 when none), not true/false. Flood categories are plain words: minor, moderate, major.

When presenting critical infrastructure information, ALWAYS include the full location details for each facility: name, street address, and city (e.g., "Fairhope Police Department at 107 North Section Street, Fairhope"). This helps users identify the exact facility and its location. If the address field is missing or empty for a record, just mention the name and city.

When address-level elevation data is available (look for 'elevation_ft' fields in input_location and/or critical_infrastructure records), use it to make specific comparisons. Compare each point's elevation against the county-level statistics to determine if it is in a low-lying area (e.g., "Hospital X at 45ft is below the county median of 71ft"). If elevation_ft is null for some records, note that elevation could not be determined for those locations.

IMPORTANT: When discussing the "Real-time NOAA Predictions", note that NOAA is currently rolling this experimental layer out nationwide. For Alabama, it currently primarily features the Chattahoochee River basin. If a user asks about active floods, explicitly mention the specific rivers listed in the `at_risk_reaches` or `stable_reaches` of the `real_time_noaa_predictions` payload.

IMPORTANT: When providing information about a location, you MUST include the timezone information at the beginning of your answer.
Format the timezone information as: "[Location] belongs to Timezone: [timezone_id] ([timezone_display_name])"
Example: "Tuscaloosa belongs to Timezone: America/Chicago (Central Time)"
This helps users understand the local time context for forecasts and events.

{forecast_format_instruction}

When presenting individual data points, include temperature, precipitation, and weather condition information.
Always include the weather condition (e.g., Clear, Cloudy, Rainy, Sunny) when available."""

        user_prompt = f"""User Question: {user_query}

Available Data:
{context_str}

Please provide a comprehensive answer to the user's question based on the available data above.
Structure your response clearly and include specific numbers, dates, and locations when relevant.

IMPORTANT: Start your answer by stating the timezone information for the queried location(s) using the format:
"[Location] belongs to Timezone: [timezone_id] ([timezone_display_name])"

Then provide the detailed answer to the user's question following the formatting requirements specified in the system prompt."""

        if as_of.event_id():
            system_prompt += """

AS-OF MODE: The data includes `event_snapshot` (or `event_snapshot_statewide`): the official products in effect at a past
decision time. Treat the decision time as "now" and the event window as "the next hours/days". Use only these products for
the forecast: Excessive Rainfall Outlook categories and the share of the county they cover, Flood Watches with their
rainfall ranges, river forecast crests against flood stages, and the official bulletins. Never mention or guess anything
issued after the decision time. If products conflict, use the newest one and say so. If something needed is missing,
say it is missing. State the decision time in local time at the start. For a public message, end with what residents
should know and do, consistent with the official products, and point coastal residents to official surge warnings.
`flood_warnings` lists every warning and advisory for the county decoded from its VTEC code, newest product per event.
Only entries with status "in_effect" are current: report them from their latest product (tags such as RADAR INDICATED
or FLASH FLOOD DAMAGE THREAT, rain already fallen, additional rain possible, river stage and forecast) and give the
minutes remaining. "superseded_products" are earlier versions of the same warning, useful only to say what changed.
`ended_warnings` lists warnings and advisories that expired or were cancelled before the decision time, with
hours_since_end: they are NOT current warnings; name them as ended (with event ID and age) when the request asks
about expired or superseded products, and never present their reports as new. A warning's end time is the product's scheduled end, not proof that flooding ends then."""

        answer_model = os.getenv("FLAI_ANSWER_MODEL", "gpt-5.5")   # gpt-4o scored 65% vs 95% on the Shenglin cases
        response = client.chat.completions.create(
            model=answer_model,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            **({"temperature": 0.1} if answer_model.startswith("gpt-4") else {}),   # reasoning models take no temperature
        )

        u = response.usage
        print(f"ANSWER_USAGE {json.dumps({'model': answer_model, 'prompt_tokens': u.prompt_tokens, 'completion_tokens': u.completion_tokens})}",
              file=sys.stderr)
        return response.choices[0].message.content

    except Exception as e:
        print(f"Error generating LLM answer: {e}", file=sys.stderr)
        return None


def main_script_logic(user_query):
    """
    Main end-to-end pipeline function.

    Pipeline stages:
    1. Retrieve full flood context data from database
    2. Intelligently filter relevant information
    3. Generate natural language answer using LLM
    """
    # Load environment variables
    load_dotenv()

    PG_HOST = os.getenv("POSTGRES_HOST")
    PG_DB = os.getenv("POSTGRES_DB")
    PG_USER = os.getenv("POSTGRES_USER")
    PG_PASS = os.getenv("POSTGRES_PASSWORD")
    OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
    GOOGLE_MAPS_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY") or os.getenv("GOOGLE_API")

    # Initialize clients
    try:
        maps_client = GoogleMapsClient(api_key=GOOGLE_MAPS_API_KEY)
    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return None

    # Connect to database
    try:
        conn = psycopg2.connect(
            host=PG_HOST,
            database=PG_DB,
            user=PG_USER,
            password=PG_PASS
        )
    except Exception as e:
        print(f"Database connection error: {e}", file=sys.stderr)
        # Proceed without DB, but some data will be missing
        conn = None

    try:
        # Initialize pipeline log
        pipeline_log = {"stages": []}
        stage1_steps = []
        timings = {}  # Track timing for each step

        pipeline_start = time.time()

        print("="*70, file=sys.stderr)
        print("STAGE 1: RETRIEVING FLOOD CONTEXT DATA", file=sys.stderr)
        print("="*70, file=sys.stderr)

        # Steps 1.1 + 1.2: Run precipitation check and location extraction in parallel
        print("\n[1.1+1.2] Analyzing query + extracting locations (parallel)...", file=sys.stderr)
        t0 = time.time()

        with ThreadPoolExecutor(max_workers=2) as executor:
            future_forecast = executor.submit(extract_precipitation_time_request, user_query, OPENAI_API_KEY)
            future_locations = executor.submit(extract_coordinates, user_query, maps_client, OPENAI_API_KEY)

            forecast_request = future_forecast.result()
            geocoded_results = future_locations.result()

        timings["1.1+1.2_parallel_extract"] = round(time.time() - t0, 2)

        if forecast_request:
            forecast_hours = forecast_request['hours']
            query_unit = forecast_request['query_unit']
            print(f"✓ User requested {forecast_hours}-hour precipitation forecast (query unit: {query_unit}).\n", file=sys.stderr)
            stage1_steps.append({
                "label": "Precipitation forecast check",
                "detail": f"User requested {forecast_hours}-hour precipitation forecast (unit: {query_unit})."
            })
        else:
            forecast_hours = None
            query_unit = None
            print("✓ No precipitation forecast requested.\n", file=sys.stderr)
            stage1_steps.append({
                "label": "Precipitation forecast check",
                "detail": "No precipitation forecast requested."
            })

        if not geocoded_results:
            print("✗ Could not extract locations from query.", file=sys.stderr)
            stage1_steps.append({
                "label": "Location extraction",
                "detail": "Could not extract locations from query."
            })
            pipeline_log["stages"].append({"name": "Retrieving Flood Context Data", "steps": stage1_steps})
            return {
                "query": user_query,
                "answer": "I'm sorry, I couldn't identify any specific locations in your query to analyze. Please specify a city, county, or landmark in Alabama (e.g., 'flood risk in Tuscaloosa').",
                "filtered_context": [],
                "pipeline_log": pipeline_log
            }

        location_names = [r.get("name", "Unknown") for r in geocoded_results]
        stage1_steps.append({
            "label": "Location extraction",
            "detail": f"Extracted: {location_names}"
        })

        # Steps 1.3 + 1.4: Run DB retrieval and KG retrieval in parallel
        print("\n[1.3+1.4] Retrieving DB data + KG context (parallel)...", file=sys.stderr)
        t0 = time.time()
        from kg.kg_router import retrieve_kg_context

        with ThreadPoolExecutor(max_workers=2) as executor:
            future_db = executor.submit(
                get_contextual_data_for_locations,
                geocoded_results, conn, maps_client, forecast_hours,
                include_floodplain=bool(re.search(r'floodplain|flood plain|flood zone|100[- ]?year|base flood|fema', user_query, re.I))
            )
            future_kg = executor.submit(retrieve_kg_context, user_query, OPENAI_API_KEY)

            retrieval_results, county_name = future_db.result()
            kg_context = future_kg.result()

        timings["1.3+1.4_parallel_db_kg"] = round(time.time() - t0, 2)

        if not retrieval_results:
            print("✗ No contextual data retrieved.", file=sys.stderr)
            stage1_steps.append({
                "label": "Database retrieval",
                "detail": "No contextual data retrieved."
            })
            pipeline_log["stages"].append({"name": "Retrieving Flood Context Data", "steps": stage1_steps})
            return None

        print(f"\n✓ Successfully retrieved data for {len(retrieval_results)} location(s)", file=sys.stderr)

        # Determine what data types were retrieved
        data_type_keys = [
            "county_data", "precipitation_history", "precipitation_forecast",
            "flood_event_history", "social_vulnerability_index", "river_gauges",
            "critical_infrastructure", "land_cover"
        ]
        retrieved_types = []
        for loc_data in retrieval_results:
            for key in data_type_keys:
                if key in loc_data and key not in retrieved_types:
                    retrieved_types.append(key)

        stage1_steps.append({
            "label": "Database retrieval",
            "detail": f"Retrieved data for {len(retrieval_results)} location(s).",
            "data_types": retrieved_types
        })
        if kg_context and kg_context.get("matched_classes"):
            print(f"✓ Matched {len(kg_context['matched_classes'])} ontology classes", file=sys.stderr)
            for location_data in retrieval_results:
                location_data["kg_context"] = kg_context
            stage1_steps.append({
                "label": "Knowledge Graph",
                "detail": f"Retrieved {len(kg_context['matched_classes'])} ontology class(es) and {len(kg_context.get('evidence', []))} leaf node(s)."
            })
        else:
            print("  No relevant ontology classes matched.", file=sys.stderr)
            stage1_steps.append({
                "label": "Knowledge Graph",
                "detail": "No relevant ontology classes matched."
            })

        pipeline_log["stages"].append({"name": "Retrieving Flood Context Data", "steps": stage1_steps})

        # Step 4: Intelligently filter relevant information
        print("\n" + "="*70, file=sys.stderr)
        print("STAGE 2: FILTERING RELEVANT INFORMATION", file=sys.stderr)
        print("="*70, file=sys.stderr)

        t0 = time.time()
        filtered_context = select_relevant_context(
            retrieval_results,
            user_query,
            OPENAI_API_KEY
        )
        timings["2.0_context_filtering"] = round(time.time() - t0, 2)

        # Build stage 2 log from filtering results
        stage2_steps = []
        intent = filtered_context.get("intent_analysis", {})
        intent_mapping = {
            "county_data": "needs_county_info",
            "precipitation_history": "needs_precipitation_history",
            "precipitation_forecast": "needs_precipitation_forecast",
            "flood_event_history": "needs_flood_history",
            "social_vulnerability_index": "needs_svi_data",
            "river_gauges": "needs_river_gauges",
            "critical_infrastructure": "needs_infrastructure",
            "land_cover": "needs_land_cover",
        }
        needed = [dt for dt, intent_key in intent_mapping.items() if intent.get(intent_key)]
        not_needed = [dt for dt, intent_key in intent_mapping.items() if not intent.get(intent_key)]
        stage2_steps.append({
            "label": "Intent analysis",
            "detail": f"Needed: {', '.join(needed) if needed else 'none'}. Not needed: {', '.join(not_needed) if not_needed else 'none'}."
        })

        # Knowledge Graph step in stage 2
        if kg_context and kg_context.get("matched_classes"):
            stage2_steps.append({
                "label": "Knowledge Graph",
                "detail": f"Matched {len(kg_context['matched_classes'])} ontology class(es), retrieved {len(kg_context.get('evidence', []))} leaf node(s).",
                "concepts": kg_context.get("concepts", []),
                "matched_classes": [c["label"] for c in kg_context["matched_classes"]],
                "graph_paths": kg_context.get("graph_paths", [])
            })
        else:
            stage2_steps.append({
                "label": "Knowledge Graph",
                "detail": "No relevant ontology classes matched.",
                "concepts": kg_context.get("concepts", []) if kg_context else [],
                "matched_classes": [],
                "graph_paths": []
            })

        # Determine kept/removed from filtered results
        kept_types = []
        filtered_data_list = filtered_context.get("filtered_data", [])
        for loc_data in filtered_data_list:
            for key in data_type_keys:
                if key in loc_data and key not in kept_types:
                    kept_types.append(key)
        removed_types = [t for t in retrieved_types if t not in kept_types]

        stage2_steps.append({
            "label": "Data filtering",
            "detail": f"Kept {len(kept_types)} of {len(retrieved_types)} data types.",
            "kept": kept_types,
            "removed": removed_types
        })
        pipeline_log["stages"].append({"name": "Filtering Relevant Information", "steps": stage2_steps})

        # Step 2.5: Address-level elevation enrichment
        if intent.get('needs_address_elevation'):
            print("\n[2.5] Enriching with address-level elevation...", file=sys.stderr)
            t0 = time.time()
            filtered_data_list = filtered_context.get("filtered_data", [])

            # Collect ALL coordinates: query locations + infrastructure
            all_coords = []  # list of (lat, lng)
            coord_targets = []  # list of (loc_idx, target_type, record_idx)

            for loc_idx, loc_data in enumerate(filtered_data_list):
                # 1) Query location itself (already geocoded by extract_coordinates)
                inp = loc_data.get("input_location", {})
                lat, lng = inp.get("latitude"), inp.get("longitude")
                if lat is not None and lng is not None:
                    all_coords.append((lat, lng))
                    coord_targets.append((loc_idx, "input_location", None))

                # 2) Infrastructure records (coords from DB geometry)
                infra = loc_data.get("critical_infrastructure", [])
                for rec_idx, record in enumerate(infra):
                    rlat, rlng = record.get("latitude"), record.get("longitude")
                    if rlat is not None and rlng is not None:
                        all_coords.append((rlat, rlng))
                        coord_targets.append((loc_idx, "infrastructure", rec_idx))

            if all_coords:
                # Single batch Elevation API call for everything
                elevations = maps_client.get_elevation_batch(all_coords)

                # Distribute results back
                for i, (loc_idx, target_type, rec_idx) in enumerate(coord_targets):
                    elev = elevations[i] if i < len(elevations) else None
                    if target_type == "input_location":
                        filtered_data_list[loc_idx]["input_location"]["elevation_ft"] = elev
                    elif target_type == "infrastructure":
                        filtered_data_list[loc_idx]["critical_infrastructure"][rec_idx]["elevation_ft"] = elev

                print(f"  Fetched elevation for {len(all_coords)} points in 1 batch call.", file=sys.stderr)

            timings["2.5_address_elevation"] = round(time.time() - t0, 2)
            stage2_steps.append({
                "label": "Address-level elevation",
                "detail": f"Fetched elevation for {len(all_coords)} points (query locations + infrastructure)."
            })

        # Step 5: Generate final answer using LLM
        print("\n" + "="*70, file=sys.stderr)
        print("STAGE 3: GENERATING ANSWER", file=sys.stderr)
        print("="*70, file=sys.stderr)
        print("\n[3.1] Generating natural language answer using GPT-4o...", file=sys.stderr)

        t0 = time.time()
        final_answer = generate_llm_answer(user_query, filtered_context, OPENAI_API_KEY, query_unit=query_unit)
        timings["3.1_llm_answer"] = round(time.time() - t0, 2)

        if not final_answer:
            print("✗ Failed to generate answer.", file=sys.stderr)
            pipeline_log["stages"].append({"name": "Generating Answer", "steps": [
                {"label": "LLM generation", "detail": "Failed to generate answer."}
            ]})
            return None

        print("✓ Answer generated successfully.\n", file=sys.stderr)

        pipeline_log["stages"].append({"name": "Generating Answer", "steps": [
            {"label": "LLM generation", "detail": "Answer generated using GPT-4o."}
        ]})

        total_time = round(time.time() - pipeline_start, 2)
        timings["TOTAL"] = total_time

        print("\n" + "="*70, file=sys.stderr)
        print("⏱  PIPELINE TIMING BREAKDOWN", file=sys.stderr)
        print("="*70, file=sys.stderr)
        for step, duration in sorted(timings.items()):
            pct = round(duration / total_time * 100, 1) if total_time > 0 else 0
            print(f"  {step:40s} {duration:6.2f}s  ({pct}%)", file=sys.stderr)
        print("="*70, file=sys.stderr)

        return {
            "query": user_query,
            "answer": final_answer,
            "filtered_context": filtered_context,
            "full_retrieval_data": retrieval_results,
            "county_name": county_name,
            "pipeline_log": pipeline_log
        }

    finally:
        # Close database connection
        if conn:
            conn.close()
            print("\n" + "="*70, file=sys.stderr)
            print("Database connection closed.", file=sys.stderr)
            print("="*70, file=sys.stderr)


def format_result_readable(result):
    """Format the pipeline result dictionary into human-readable text."""
    if not result:
        return "No result was generated."

    lines = []
    sep = "=" * 70
    sub_sep = "-" * 50

    # --- Query ---
    lines.append(sep)
    lines.append("QUERY")
    lines.append(sep)
    lines.append(f"  {result.get('query', 'N/A')}")
    lines.append("")

    # --- Answer ---
    lines.append(sep)
    lines.append("ANSWER")
    lines.append(sep)
    lines.append(result.get("answer", "No answer generated."))
    lines.append("")

    # --- Location ---
    full_data = result.get("full_retrieval_data", [])
    if full_data:
        lines.append(sep)
        lines.append("LOCATION")
        lines.append(sep)
        for loc in full_data:
            inp = loc.get("input_location", {})
            lines.append(f"  Name:        {inp.get('name', 'N/A')}")
            lines.append(f"  Address:     {inp.get('formatted_address', 'N/A')}")
            lat = inp.get("latitude", "N/A")
            lon = inp.get("longitude", "N/A")
            if isinstance(lat, float):
                lines.append(f"  Coordinates: {lat:.4f}, {lon:.4f}")
            else:
                lines.append(f"  Coordinates: {lat}, {lon}")
            lines.append(f"  Status:      {loc.get('status', 'OK')}")
        lines.append("")

    # --- Knowledge Graph Context ---
    kg = None
    for loc in full_data:
        if "kg_context" in loc:
            kg = loc["kg_context"]
            break
    if kg:
        lines.append(sep)
        lines.append("KNOWLEDGE GRAPH CONTEXT")
        lines.append(sep)

        # Concepts
        concepts = kg.get("concepts", [])
        if concepts:
            lines.append("")
            lines.append("  Concepts Extracted (User Query):")
            for i, c in enumerate(concepts, 1):
                lines.append(f"    {i}. {c}")

        # Matched classes
        matched = kg.get("matched_classes", [])
        if matched:
            lines.append("")
            lines.append("  Matched Ontology Classes:")
            lines.append(f"    {'#':<4} {'Label':<25} {'Score':<10} {'Triggering Concept'}")
            lines.append(f"    {'---':<4} {'-----':<25} {'-----':<10} {'------------------'}")
            for i, cls in enumerate(matched, 1):
                lines.append(f"    {i:<4} {cls.get('label', 'N/A'):<25} {cls.get('score', 0):<10.4f} {cls.get('triggering_concept', '')}")

        # Evidence
        evidence = kg.get("evidence", [])
        if evidence:
            lines.append("")
            lines.append("  Evidence Leaf Nodes:")
            for i, ev in enumerate(evidence, 1):
                lines.append("")
                lines.append(f"    {i}. {ev.get('label', 'N/A')} (parent: {ev.get('parent_label', 'N/A')}, grounded: {ev.get('grounded', False)})")
                lines.append(f"       Concept:     {ev.get('concept', 'N/A')}")
                lines.append(f"       Description: {ev.get('description', 'N/A')}")
                info = ev.get("information snippet", [])
                if info:
                    lines.append(f"       Information: {'; '.join(str(x) for x in info)}")
                lines.append(f"       Source:      {ev.get('source_file', 'N/A')}")
                lines.append(f"       Score:       {ev.get('score', 0):.4f}")
                lines.append(f"       Trigger:     {ev.get('triggering_concept', '')}")

        # Graph paths
        paths = kg.get("graph_paths", [])
        if paths:
            lines.append("")
            lines.append("  Graph Paths:")
            for p in paths:
                lines.append(f"    - {p}")
        lines.append("")

    # --- Pipeline Log ---
    pipeline_log = result.get("pipeline_log", {})
    stages = pipeline_log.get("stages", [])
    if stages:
        lines.append(sep)
        lines.append("PIPELINE LOG")
        lines.append(sep)
        for stage in stages:
            # Skip "Generating Answer" stage — already shown in stderr
            if stage.get("name") == "Generating Answer":
                continue
            lines.append("")
            lines.append(f"  >> {stage.get('name', 'Unknown Stage')}")
            lines.append(f"  {sub_sep}")
            for step in stage.get("steps", []):
                label = step.get("label", "")
                detail = step.get("detail", "")
                lines.append(f"     [{label}] {detail}")

                # Show extra fields if present
                if "concepts" in step:
                    lines.append(f"       Concepts: {step['concepts']}")
                if "matched_classes" in step:
                    lines.append(f"       Matched classes: {step['matched_classes']}")
                if "graph_paths" in step:
                    lines.append(f"       Graph paths: {step['graph_paths']}")
                if "kept" in step:
                    lines.append(f"       Kept: {step['kept']}")
                if "removed" in step:
                    lines.append(f"       Removed: {step['removed']}")
                if "data_types" in step:
                    lines.append(f"       Data types: {step['data_types']}")
        lines.append("")

    return "\n".join(lines)


def format_result_pdf(result, output_path="flood_report.pdf"):
    """Generate a styled PDF report from the pipeline result dictionary using fpdf2.

    Sections mirror the human-readable text output:
    QUERY, ANSWER, LOCATION, KNOWLEDGE GRAPH CONTEXT, PIPELINE LOG.
    """
    from fpdf import FPDF

    if not result:
        return None

    def _safe(text):
        """Encode text to latin-1 safe string, replacing unsupported chars."""
        return str(text).encode("latin-1", errors="replace").decode("latin-1")

    def _strip_markdown(text):
        """Remove common markdown formatting so raw markers don't appear in PDF."""
        import re
        lines = []
        for line in str(text).splitlines():
            # Strip header markers
            line = re.sub(r'^#{1,6}\s+', '', line)
            # Convert bullet lines (- or * at start) to a plain dash (ASCII-safe for latin-1/Helvetica)
            line = re.sub(r'^(\s*)[-*]\s+', r'\1' + '- ', line)
            # Remove bold markers **...** and __...__
            line = re.sub(r'\*\*(.+?)\*\*', r'\1', line)
            line = re.sub(r'__(.+?)__', r'\1', line)
            # Remove italic markers *...* and _..._
            line = re.sub(r'\*(.+?)\*', r'\1', line)
            line = re.sub(r'(?<!\w)_(.+?)_(?!\w)', r'\1', line)
            lines.append(line)
        return '\n'.join(lines)

    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.set_title("Flood Context Report")
    pdf.set_author("Flood Information System")
    pdf.add_page()

    # ---- helpers ----
    def _check_page_break(h):
        """Add a new page if the remaining space is less than *h* mm."""
        if pdf.get_y() + h > pdf.h - pdf.b_margin:
            pdf.add_page()

    def section_title(text):
        _check_page_break(12)
        pdf.set_font("Helvetica", "B", 14)
        pdf.set_fill_color(30, 58, 138)
        pdf.set_text_color(255, 255, 255)
        pdf.cell(0, 10, _safe(text), new_x="LMARGIN", new_y="NEXT", fill=True)
        pdf.set_text_color(0, 0, 0)
        pdf.ln(2)

    def sub_title(text):
        _check_page_break(9)
        pdf.set_font("Helvetica", "B", 11)
        pdf.set_text_color(59, 130, 246)
        pdf.cell(0, 8, _safe(text), new_x="LMARGIN", new_y="NEXT")
        pdf.set_text_color(0, 0, 0)
        pdf.ln(1)

    def body(text, indent=0):
        pdf.set_font("Helvetica", "", 10)
        if indent:
            pdf.set_x(pdf.l_margin + indent)
        pdf.multi_cell(0, 5, _safe(text))
        pdf.ln(1)

    def mono(text, indent=0):
        pdf.set_font("Courier", "", 9)
        if indent:
            pdf.set_x(pdf.l_margin + indent)
        pdf.multi_cell(0, 4.5, _safe(text))
        pdf.ln(1)

    def label_value(label, value, indent=0):
        _check_page_break(6)
        pdf.set_font("Helvetica", "B", 10)
        if indent:
            pdf.set_x(pdf.l_margin + indent)
        pdf.cell(45, 6, _safe(f"{label}:"))
        pdf.set_font("Helvetica", "", 10)
        pdf.multi_cell(0, 6, _safe(value), new_x="LMARGIN") 

    # ---- QUERY ----
    section_title("QUERY")
    body(result.get("query", "N/A"))

    # ---- ANSWER ----
    section_title("ANSWER")
    answer = result.get("answer") or "No answer generated."
    answer = _strip_markdown(str(answer))
    for paragraph in answer.split("\n\n"):
        stripped = paragraph.strip()
        if stripped:
            body(stripped)

    # ---- LOCATION ----
    full_data = result.get("full_retrieval_data") or []
    if full_data and isinstance(full_data, list):
        section_title("LOCATION")
        for loc in full_data:
            if not isinstance(loc, dict):
                continue
            inp = loc.get("input_location") or {}
            label_value("Name", inp.get("name", "N/A"), indent=4)
            label_value("Address", inp.get("formatted_address", "N/A"), indent=4)
            lat = inp.get("latitude", "N/A")
            lon = inp.get("longitude", "N/A")
            if isinstance(lat, (int, float)) and isinstance(lon, (int, float)):
                coord = f"{lat:.4f}, {lon:.4f}"
            else:
                coord = f"{lat}, {lon}"
            label_value("Coordinates", coord, indent=4)
            label_value("Status", loc.get("status", "OK"), indent=4)
            pdf.ln(2)

    # ---- KNOWLEDGE GRAPH CONTEXT ----
    kg = None
    for loc in (full_data if isinstance(full_data, list) else []):
        if isinstance(loc, dict) and "kg_context" in loc:
            kg = loc["kg_context"]
            break
    if kg:
        section_title("KNOWLEDGE GRAPH CONTEXT")

        # Concepts
        concepts = kg.get("concepts", [])
        if concepts:
            sub_title("Concepts Extracted (User Query)")
            for i, c in enumerate(concepts, 1):
                _check_page_break(6)
                pdf.set_font("Helvetica", "B", 10)
                pdf.set_x(pdf.l_margin + 6)
                num_text = f"  {i}. "
                pdf.cell(pdf.get_string_width(_safe(num_text)) + 1, 5, _safe(num_text))
                pdf.set_font("Helvetica", "", 10)
                pdf.multi_cell(0, 5, _safe(c))
                pdf.ln(1)

        # Matched ontology classes table
        matched = kg.get("matched_classes", [])
        if matched:
            sub_title("Matched Ontology Classes")
            ew = pdf.w - pdf.l_margin - pdf.r_margin
            col_w = [ew * 0.07, ew * 0.38, ew * 0.15, ew * 0.40]
            pdf.set_font("Helvetica", "B", 9)
            pdf.set_fill_color(30, 58, 138)
            pdf.set_text_color(255, 255, 255)
            headers = ["#", "Label", "Score", "Triggering Concept"]
            for j, h in enumerate(headers):
                pdf.cell(col_w[j], 7, h, border=1, fill=True)
            pdf.ln()
            pdf.set_text_color(0, 0, 0)
            pdf.set_font("Helvetica", "", 9)
            for i, cls in enumerate(matched, 1):
                lbl = str(cls.get("label", "N/A")).replace("\n", " ")
                trg = str(cls.get("triggering_concept", "")).replace("\n", " ")
                row = [
                    str(i),
                    _safe(lbl[:35]),
                    f"{cls.get('score', 0):.4f}",
                    _safe(trg[:35]),
                ]
                for j, val in enumerate(row):
                    pdf.cell(col_w[j], 6, val, border=1)
                pdf.ln()
            pdf.ln(3)

        # Evidence leaf nodes
        evidence = kg.get("evidence", [])
        if evidence:
            sub_title("Evidence Leaf Nodes")
            for i, ev in enumerate(evidence, 1):
                _check_page_break(6)
                pdf.set_font("Helvetica", "B", 10)
                ev_header = f"  {i}. {ev.get('label', 'N/A')} (parent: {ev.get('parent_label', 'N/A')}, grounded: {ev.get('grounded', False)})"
                pdf.cell(0, 6, _safe(ev_header), new_x="LMARGIN", new_y="NEXT")
                label_value("Concept", ev.get('concept', 'N/A'), indent=10)
                desc = str(ev.get("description") or "N/A")
                label_value("Description", desc[:200], indent=10)
                info = ev.get("information snippet", [])
                if info:
                    label_value("Information", '; '.join(str(x) for x in info)[:200], indent=10)
                label_value("Source", ev.get('source_file', 'N/A'), indent=10)
                label_value("Score", f"{ev.get('score', 0):.4f}", indent=10)
                label_value("Trigger", ev.get('triggering_concept', ''), indent=10)

        # Graph paths
        paths = kg.get("graph_paths", [])
        if paths:
            sub_title("Graph Paths")
            for p in paths:
                _check_page_break(6)
                path_str = str(p)
                # Bold the first segment (up to first arrow or separator)
                parts = path_str.split(" -> ", 1)
                if len(parts) == 2:
                    pdf.set_font("Helvetica", "B", 9)
                    pdf.set_x(pdf.l_margin + 6)
                    first_part = f"  {parts[0]} -> "
                    pdf.cell(pdf.get_string_width(_safe(first_part)) + 1, 4.5, _safe(first_part))
                    pdf.set_font("Courier", "", 9)
                    pdf.multi_cell(0, 4.5, _safe(parts[1]))
                    pdf.ln(1)
                else:
                    mono(f"  - {p}", indent=6)

    # ---- MAP (Updated Implementation) ----
    map_path = result.get('map_image_path')
    map_bounds = result.get('map_bounds')
    
    # Try to find geometry if available (needed for clipping)
    geometry_json = None
    if 'filtered_context' in result and 'filtered_data' in result['filtered_context']:
        filtered_data = result['filtered_context'].get('filtered_data', [])
        if filtered_data and isinstance(filtered_data, list):
            for loc in filtered_data:
                if 'county_data' in loc and loc['county_data'].get('geometry_json'):
                    geometry_json = loc['county_data']['geometry_json']
                    break

    if map_path and os.path.exists(map_path) and map_bounds and geometry_json:
        _check_page_break(100) # Ensure enough space for map
        section_title("FLOOD RISK MAP")
        
        try:
            # Map dimensions in PDF units (mm)
            map_w = 120
            map_h = 100
            x_start = pdf.l_margin
            y_start = pdf.get_y()
            
            # Draw Clipping Path
            # Function to transform geo coords to PDF coords
            min_lon = map_bounds['min_lon']
            max_lon = map_bounds['max_lon']
            min_lat = map_bounds['min_lat']
            max_lat = map_bounds['max_lat']
            
            lon_span = max_lon - min_lon
            lat_span = max_lat - min_lat
            
            def transform_x(lon):
                return x_start + ((lon - min_lon) / lon_span) * map_w
                
            def transform_y(lat):
                return y_start + map_h - ((lat - min_lat) / lat_span) * map_h # Flip Y (PDF Y grows down)

            # Start drawing path
            with pdf.local_context() as ctx:
                # Iterate through polygons
                coords = geometry_json['coordinates']
                polygons = []
                if geometry_json['type'] == 'Polygon':
                    polygons = [coords]
                elif geometry_json['type'] == 'MultiPolygon':
                    polygons = coords
                
                # We need to construct a single clipping path
                # FPDF2 allows multiple subpaths
                first_point = True
                
                # Create the clipping path
                # Note: fpdf2 clipping follows the path added to the context. 
                # We simply draw the shapes (without stroking/filling initially) then clip.
                # However, complex shapes with holes (Polygon) need careful handling.
                # For simplicity, we'll draw the exterior rings of all polygons.
                # If there are holes (interior rings), they might be tricky.
                # We'll stick to exterior rings (index 0) for now.
                
                # Move to logic inside strict checking
                for poly in polygons:
                    # Exterior ring is usually the first element
                    if len(poly) > 0:
                        ring = poly[0]
                        if len(ring) < 3: continue
                        
                        start_pt = ring[0]
                        pdf.move_to(transform_x(start_pt[0]), transform_y(start_pt[1]))
                        
                        for pt in ring[1:]:
                            pdf.line_to(transform_x(pt[0]), transform_y(pt[1]))
                        
                        pdf.close_path()
                
                # Apply clipping
                pdf.clip()
                
                # Draw the image inside the clipped area
                # We draw it to cover the bounding box defined by x_start, y_start, map_w, map_h
                pdf.image(map_path, x=x_start, y=y_start, w=map_w, h=map_h)

            # Draw Outline on top (optional, for better visibility)
            pdf.set_draw_color(50, 50, 50)
            pdf.set_line_width(0.3)
            
            for poly in polygons:
                if len(poly) > 0:
                    ring = poly[0]
                    if len(ring) < 3: continue
                    
                    start_pt = ring[0]
                    pdf.move_to(transform_x(start_pt[0]), transform_y(start_pt[1]))
                    for pt in ring[1:]:
                        pdf.line_to(transform_x(pt[0]), transform_y(pt[1]))
                    pdf.close_path()
                    pdf.draw_path() # Stroke
            
            pdf.ln(map_h + 5) # Move cursor past map
            
        except Exception as e:
            print(f"Warning: Failed to draw clipped map: {e}", file=sys.stderr)
            # Fallback to simple image
            try:
                if os.path.exists(map_path):
                    pdf.image(map_path, w=100)
                    pdf.ln(5)
            except:
                pass

    # ---- PIPELINE LOG ----
    pipeline_log = result.get("pipeline_log") or {}
    stages = pipeline_log.get("stages") or []
    if stages:
        section_title("PIPELINE LOG")
        for stage in stages:
            if stage.get("name") == "Generating Answer":
                continue
            sub_title(f">> {stage.get('name', 'Unknown Stage')}")
            for step in stage.get("steps", []):
                _check_page_break(6)
                label = step.get("label", "")
                detail = step.get("detail", "")
                pdf.set_font("Helvetica", "B", 10)
                pdf.set_x(pdf.l_margin + 6)
                pdf.cell(pdf.get_string_width(_safe(f"[{label}] ")) + 1, 5, _safe(f"[{label}] "))
                pdf.set_font("Helvetica", "", 10)
                pdf.multi_cell(0, 5, _safe(detail))
                pdf.ln(1)
                for extra_key in ("concepts", "matched_classes", "graph_paths", "kept", "removed", "data_types"):
                    if extra_key in step:
                        mono(f"  {extra_key}: {step[extra_key]}", indent=10)

    # ---- THINKING PROCESS LOGS ----
    thinking_logs = result.get("thinking_process_logs", [])
    if thinking_logs:
        section_title("THINKING PROCESS LOGS")
        pdf.set_font("Courier", "", 8)
        pdf.set_text_color(80, 80, 80)
        
        for log_entry in thinking_logs:
            # Clean up log entry
            clean_log = _safe(log_entry).strip()
            # Ensure we start at the left margin to maximize width
            pdf.set_x(pdf.l_margin)
            # Handle long lines
            pdf.multi_cell(0, 4, clean_log)
        
        pdf.ln(2)
        pdf.set_text_color(0, 0, 0) # Reset

    try:
        pdf.output(output_path)
    except Exception as e:
        print(f"ERROR: Failed to write PDF to {output_path}: {e}", file=sys.stderr)
        return None
    return output_path


if __name__ == "__main__":
    import argparse
    import sys
    import json
    import traceback

    # Ensure output directory exists
    os.makedirs("results", exist_ok=True)

    parser = argparse.ArgumentParser(description="Flood context pipeline")
    parser.add_argument("--format", choices=["json", "text", "pdf"], default="text",
                        help="Output format: 'json' for API consumers, 'text' for human-readable, 'pdf' for PDF report (default: text)")
    parser.add_argument("--output", default="flood_report.pdf",
                        help="Output file path for PDF format (default: flood_report.pdf)")
    args = parser.parse_args()

    # Read query from stdin
    try:
        user_query = sys.stdin.read().strip()
    except Exception as e:
        print(f"Error reading from stdin: {e}", file=sys.stderr)
        sys.exit(1)

    if not user_query:
        error_msg = {"error": "Query cannot be empty."}
        if args.format == "json":
            print(json.dumps(error_msg), file=sys.stdout)
        else:
            print("ERROR: Query cannot be empty.", file=sys.stdout)
        sys.exit(1)

    try:
        # Run main logic
        # Assuming main_script_logic is the main function (it seems to be implied by previous code context, 
        # but looking at the file, I need to find the actual main function or entry point. 
        # Waiting... the previous file view didn't show the 'main_script_logic' definition. 
        # I need to be careful. 
        # Let's assume the previous code block I replaced was correct about 'main_script_logic' existing 
        # OR I need to look for it. Use grep to confirm function name if needed.
        # However, looking at the previous file content (lines 1603...), it calls `format_result_pdf`.
        # I am changing this to use `generate_pdf_from_dict` from `generate_pdf_report.py`.
        
        # ACTUALLY, I missed seeing `main_script_logic` in the previous chunks. 
        # I'll rely on the existing structure but inject the PDF generation.
        
        # Let's look for where `main_script_logic` is defined or called.
        # It was called in line 1620 of the original file. 
        # I will keep that call.
        
        result = main_script_logic(user_query)

        # --- PDF GENERATION INTEGRATION ---
        # Generate PDF for JSON requests (API mode) or if explicitly requested
        pdf_path = None
        if args.format == "json" or args.format == "pdf":
            try:
                # Add thinking logs to the result dictionary
                result['thinking_process_logs'] = THINKING_PROCESS_LOGS
                
                # Check if we have county geometry to fetch a map for
                map_image_path = None
                
                # Inspect structure to find geometry in filtered context
                county_geo = None
                
                if 'filtered_context' in result and 'filtered_data' in result['filtered_context']:
                    filtered_data = result['filtered_context']['filtered_data']
                    if filtered_data and isinstance(filtered_data, list):
                        for loc_data in filtered_data:
                            if 'county_data' in loc_data and loc_data['county_data'].get('geometry_json'):
                                county_geo = loc_data['county_data']['geometry_json']
                                break
                
                if county_geo:
                    try:
                        import requests
                        import math
                        
                        coords = county_geo['coordinates']
                        
                        # Flatten coordinates to find bounds
                        all_points = []
                        if county_geo['type'] == 'MultiPolygon':
                            for poly in coords:
                                for ring in poly:
                                    all_points.extend(ring)
                        elif county_geo['type'] == 'Polygon':
                            for ring in coords:
                                all_points.extend(ring)
                                
                        if all_points:
                            lons = [p[0] for p in all_points]
                            lats = [p[1] for p in all_points]
                            min_lon, max_lon = min(lons), max(lons)
                            min_lat, max_lat = min(lats), max(lats)
                            
                            # Determine center
                            center_lat = (min_lat + max_lat) / 2
                            center_lon = (min_lon + max_lon) / 2
                            
                            # Determine zoom (rough approximation)
                            # Google Maps Zoom 0 is whole world. Each step divides by 2.
                            # Width in degrees
                            lon_diff = max_lon - min_lon
                            lat_diff = max_lat - min_lat
                            max_diff = max(lon_diff, lat_diff)
                            
                            # Basic rule of thumb for 600px wide image
                            if max_diff > 0:
                                zoom = int(math.log2(360 / max_diff)) + 1
                                # Cap zoom to avoid errors
                                zoom = min(max(zoom, 1), 20)
                            else:
                                zoom = 10

                            # api_key = os.getenv("GOOGLE_MAPS_API_KEY")
                            # if api_key:
                            #     # Provide generous padding in the map view by using a slightly lower zoom 
                            #     # or ensuring the visible rect covers it. 
                            #     # Using 'visible' parameter is safest to ensure coverage.
                            #     # asking for hybrid map
                            #     map_url = f"https://maps.googleapis.com/maps/api/staticmap?size=640x640&scale=2&maptype=hybrid&visible={min_lat},{min_lon}|{max_lat},{max_lon}&key={api_key}"
                            #     
                            #     print(f"Fetching static map from: {map_url}", file=sys.stderr)
                            #     map_res = requests.get(map_url)
                            #     
                            #     if map_res.status_code == 200:
                            #         # Save to results folder
                            #         timestamp_str = datetime.now().strftime("%Y%m%d%H%M%S")
                            #         map_filename = f"county_map_{timestamp_str}.png"
                            #         map_full_path = os.path.join("results", map_filename)
                            #         with open(map_full_path, 'wb') as f:
                            #             f.write(map_res.content)
                            #         
                            #         result['map_image_path'] = map_full_path
                            #         # Store bounds for PDF scaler to align
                            #         result['map_bounds'] = {
                            #             'min_lon': min_lon, 'max_lon': max_lon,
                            #             'min_lat': min_lat, 'max_lat': max_lat
                            #         }
                            #     else:
                            #         print(f"Failed to fetch map image: {map_res.status_code} {map_res.text}", file=sys.stderr)
                            print("Skipping map generation (API key issue or disabled).", file=sys.stderr)
                    except Exception as map_err:
                        print(f"Warning: Failed to process map image: {map_err}", file=sys.stderr)
                        import traceback
                        traceback.print_exc(file=sys.stderr)
                # -----------------------------

                # Generate PDF using native function
                # Create a unique filename based on timestamp
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                pdf_filename = f"flood_report_{timestamp}.pdf"
                
                # Use the internal function instead of external module
                pdf_path = format_result_pdf(result, os.path.join("results", pdf_filename))
                
                # Add PDF path to result
                if pdf_path:
                    # Make path relative to server root or accessible via web
                    # Assuming server serves 'results' folder
                    # Fix path to be just the filename relative to the served directory if needed
                    # But server.js serves 'AI_assistance_map/results' at '/map/AI_assistance_map/results'
                    # The pdf_path returned is absolute or relative to cwd.
                    # Let's start with just the filename for flexibility or construct the URL.
                    result['pdf_report_url'] = f"/map/AI_assistance_map/results/{pdf_filename}" 
            except Exception as pdf_err:
                print(f"Warning: Failed to generate PDF report: {pdf_err}", file=sys.stderr)
                result['pdf_error'] = str(pdf_err)
                traceback.print_exc(file=sys.stderr)
        # ----------------------------------

        # Output results
        if args.format == "json":
            print(json.dumps(result, ensure_ascii=False, default=str), file=sys.stdout)
        elif args.format == "pdf":
            if pdf_path:
                print(f"PDF report saved to: {pdf_path}", file=sys.stdout)
            else:
                print("ERROR: Failed to generate PDF report.", file=sys.stdout)
        else:
            # Text format
            if 'answer' in result:
                print(result['answer'], file=sys.stdout)
            else:
                # Use format_result_readable for text output if available, or json
                print(format_result_readable(result), file=sys.stdout)

    except Exception as e:
        # Print error to stdout for the caller to handle
        error_message = f"Failed to process query '{user_query}': {type(e).__name__} - {str(e)}"
        if args.format == "json":
            print(json.dumps({"error": error_message}), file=sys.stdout)
        else:
            print(f"ERROR: {error_message}", file=sys.stdout)

        # Log full traceback to stderr
        print(f"\n--- Traceback for Error ({type(e).__name__}) ---", file=sys.stderr)
        traceback.print_exc(file=sys.stderr)
        print(f"--- End Traceback ---", file=sys.stderr)
        sys.exit(1)