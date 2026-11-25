import os
import json
import psycopg2
from dotenv import load_dotenv

# Load environment variables
# We need to load from the parent directory's .env or allow system envs
load_dotenv('../../.env') 

PG_HOST = os.getenv("POSTGRES_HOST")
PG_DB = os.getenv("POSTGRES_DB")
PG_USER = os.getenv("POSTGRES_USER")
PG_PASS = os.getenv("POSTGRES_PASSWORD")

# FIPS Mapping
FIPS_TO_STATE_ABBR = {
    '01': 'AL', '02': 'AK', '04': 'AZ', '05': 'AR', '06': 'CA', '08': 'CO', '09': 'CT', '10': 'DE',
    '11': 'DC', '12': 'FL', '13': 'GA', '15': 'HI', '16': 'ID', '17': 'IL', '18': 'IN', '19': 'IA',
    '20': 'KS', '21': 'KY', '22': 'LA', '23': 'ME', '24': 'MD', '25': 'MA', '26': 'MI', '27': 'MN',
    '28': 'MS', '29': 'MO', '30': 'MT', '31': 'NE', '32': 'NV', '33': 'NH', '34': 'NJ', '35': 'NM',
    '36': 'NY', '37': 'NC', '38': 'ND', '39': 'OH', '40': 'OK', '41': 'OR', '42': 'PA', '44': 'RI',
    '45': 'SC', '46': 'SD', '47': 'TN', '48': 'TX', '49': 'UT', '50': 'VT', '51': 'VA', '53': 'WA',
    '54': 'WV', '55': 'WI', '56': 'WY',
    '60': 'AS', '66': 'GU', '69': 'MP', '72': 'PR', '78': 'VI'
}

def execute_query(conn, query, params=None, fetch=False):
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
        print(f"Error executing query: {e}")
        conn.rollback()
        return None
    finally:
        cur.close()

def populate_states(conn, json_file_path):
    print(f"Starting data load from {json_file_path}...")
    if not os.path.exists(json_file_path):
        print(f"Error: File {json_file_path} not found.")
        return

    with open(json_file_path, 'r') as f:
        data = json.load(f)

    features = data.get('features', [])
    insert_query = """
        INSERT INTO flai.TCLStates (idState, State, geometry)
        VALUES (%s, %s, ST_Transform(ST_GeomFromGeoJSON(%s), 5070))
        ON CONFLICT (idState) DO NOTHING;
    """
    
    successful_inserts = 0
    # for feature in features: (Start loop properly)
    
    for feature in features:
        try:
            state_id = feature.get('id')
            state_name = feature.get('properties', {}).get('name')
            geometry_obj = feature.get('geometry')

            if not all([state_id, state_name, geometry_obj]):
                continue

            geometry_str = json.dumps(geometry_obj)
            params = (state_id, state_name, geometry_str)
            
            rows = execute_query(conn, insert_query, params)
            if rows is not None and rows > 0:
                successful_inserts += 1
        except Exception as e:
            print(f"Error processing state {state_name}: {e}")

    print(f"States processed. Inserted: {successful_inserts}")

def populate_counties(conn, geojson_file_path):
    print(f"Starting data load from {geojson_file_path}...")
    if not os.path.exists(geojson_file_path):
        print(f"Error: File {geojson_file_path} not found.")
        return

    with open(geojson_file_path, 'r') as f:
        data = json.load(f)

    features = data.get('features', [])
    insert_query = """
        WITH prepped_geom AS (
            SELECT ST_Transform(ST_GeomFromGeoJSON(%s), 5070) AS geom
        )
        INSERT INTO flai.TCLCounties (fips_county_code, County, idState, areaSQMI, geometry)
        SELECT %s, %s, %s, ST_Area(geom) * 0.000000386102, geom
        FROM prepped_geom
        ON CONFLICT (fips_county_code) DO NOTHING;
    """
    
    successful_inserts = 0
    skipped_count = 0
    
    for feature in features:
        try:
            fips_code = feature.get('id')
            properties = feature.get('properties', {})
            state_fips = properties.get('STATE')
            county_name = properties.get('NAME')
            geometry_obj = feature.get('geometry')

            if not all([fips_code, state_fips, county_name, geometry_obj]):
                skipped_count += 1
                continue
            
            state_abbr = FIPS_TO_STATE_ABBR.get(state_fips)
            if not state_abbr:
                skipped_count += 1
                continue

            geometry_str = json.dumps(geometry_obj)
            params = (geometry_str, fips_code, county_name, state_abbr)
            
            rows = execute_query(conn, insert_query, params)
            if rows is not None and rows > 0:
                successful_inserts += 1
            else:
                skipped_count += 1
        except Exception as e:
            # print(f"Error processing county {county_name}: {e}")
            skipped_count += 1
            
    print(f"Counties processed. Inserted: {successful_inserts}, Skipped: {skipped_count}")

def get_event_type_map(conn):
    query = "SELECT EventType, idEventType FROM flai.TCLEventTypes;"
    rows = execute_query(conn, query, fetch=True)
    if rows:
        return {row[0]: row[1] for row in rows}
    return None

def populate_flood_events(conn, root_directory):
    event_type_map = get_event_type_map(conn)
    if not event_type_map:
        print("Could not retrieve event types.")
        return

    insert_query = """
        INSERT INTO flai.TBLFloodEvents (idEventType, beginDate, warning_zone, geometry)
        SELECT %s, %s, %s, g.geom
        FROM (SELECT ST_SetSRID(ST_GeomFromGeoJSON(%s), 4326) AS geom) g
        WHERE NOT EXISTS (  -- the seed runs on every `docker compose up`; skip events already loaded
            SELECT 1 FROM flai.TBLFloodEvents e
            WHERE e.idEventType = %s AND e.beginDate = %s AND ST_Equals(e.geometry, g.geom)
        )
        RETURNING 1;
    """

    successful_inserts = 0
    print(f"Processing flood events in {root_directory}...")

    for dirpath, _, filenames in os.walk(root_directory):
        for filename in filenames:
            file_path = os.path.join(dirpath, filename)
            try:
                with open(file_path, 'r') as f:
                    data = json.load(f)
                
                features = data.get('features', [])
                for feature in features:
                    properties = feature.get('properties', {})
                    event_type_name = properties.get('EVENT_TYPE')
                    event_type_id = event_type_map.get(event_type_name)
                    begin_date_str = properties.get('BEGIN_DATE', '').split('T')[0]
                    warning_zone_name = properties.get('CZ_NAME_STR')
                    geometry_obj = feature.get('geometry')

                    if not all([event_type_id, begin_date_str, geometry_obj]):
                        continue

                    geometry_str = json.dumps(geometry_obj)
                    params = (event_type_id, begin_date_str, warning_zone_name, geometry_str, event_type_id, begin_date_str)

                    result = execute_query(conn, insert_query, params)
                    if result:
                        successful_inserts += 1
            except Exception as e:
                pass # Skip bad files

    print(f"Flood events processed. Inserted: {successful_inserts}")

def get_svi_theme_map(conn):
    print("Fetching SVI theme mappings...")
    query = "SELECT idSVITheme, Theme FROM flai.TCLSVIThemes;"
    rows = execute_query(conn, query, fetch=True)
    if not rows:
        raise Exception("Could not retrieve SVI themes from the database.")
    
    name_to_id = {row[1]: row[0] for row in rows}
    num_to_id = {}
    for name, theme_id in name_to_id.items():
        if 'Socioeconomic' in name: num_to_id[1] = theme_id
        elif 'Household' in name: num_to_id[2] = theme_id
        elif 'Racial' in name: num_to_id[3] = theme_id
        elif 'Housing' in name: num_to_id[4] = theme_id
    return name_to_id, num_to_id

def get_svi_variable_map(conn):
    print("Fetching SVI variable mappings...")
    query = "SELECT idSVIVariable, idSVITheme, Code FROM flai.TCLSVIVariables;"
    rows = execute_query(conn, query, fetch=True)
    if not rows:
        raise Exception("Could not retrieve SVI variables from the database.")
    return {row[2]: {'var_id': row[0], 'theme_id': row[1]} for row in rows}

def populate_svi_data(conn, geojson_file_path, release_year):
    print(f"Starting SVI load from {geojson_file_path} for year {release_year}...")
    if not os.path.exists(geojson_file_path):
        print(f"Error: File {geojson_file_path} not found.")
        return

    try:
        theme_name_to_id, theme_num_to_id = get_svi_theme_map(conn)
        variable_map = get_svi_variable_map(conn)
    except Exception as e:
        print(f"Error pre-fetching SVI maps: {e}")
        return

    insert_query = """
        INSERT INTO flai.TBLSVI (
            fips_county_code, release_year, idSVITheme, idSVIVariable,
            overallNational, overallState, SVIValue
        )
        SELECT %s, %s, %s, %s, %s, %s, %s
        WHERE NOT EXISTS (
            SELECT 1
            FROM flai.TBLSVI existing
            WHERE existing.fips_county_code = %s
              AND existing.release_year = %s
              AND existing.idSVITheme = %s
              AND existing.idSVIVariable IS NOT DISTINCT FROM %s
        );
    """

    with open(geojson_file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)

    features = data.get('features', [])
    successful_inserts = 0
    skipped_records = 0

    for feature in features:
        properties = feature.get('properties', {})
        fips = properties.get('FIPS')
        
        overall_national = properties.get('RPL_THEMES_national')
        if overall_national == -999: overall_national = None
        
        overall_state = properties.get('RPL_THEMES_state')
        if overall_state == -999: overall_state = None

        if not fips:
            skipped_records += 20
            continue

        # Themes
        for theme_num, theme_id in theme_num_to_id.items():
            json_key = f'RPL_THEME{theme_num}_state'
            svi_value = properties.get(json_key)
            if svi_value == -999: svi_value = None
            
            values = (fips, release_year, theme_id, None, overall_national, overall_state, svi_value)
            params = values + (fips, release_year, theme_id, None)
            try:
                inserted = execute_query(conn, insert_query, params)
                if inserted:
                    successful_inserts += inserted
                else:
                    skipped_records += 1
            except:
                skipped_records += 1

        # Variables
        for code, ids in variable_map.items():
            svi_value = properties.get(code)
            if svi_value == -999: svi_value = None

            values = (fips, release_year, ids['theme_id'], ids['var_id'], overall_national, overall_state, svi_value)
            params = values + (fips, release_year, ids['theme_id'], ids['var_id'])
            try:
                inserted = execute_query(conn, insert_query, params)
                if inserted:
                    successful_inserts += inserted
                else:
                    skipped_records += 1
            except:
                skipped_records += 1

    print(f"SVI processed. Inserted: {successful_inserts}; skipped: {skipped_records}")

def populate_precipitation_data(conn, root_directory):
    month_map = {
        'january': 1, 'february': 2, 'march': 3, 'april': 4, 'may': 5, 'june': 6,
        'july': 7, 'august': 8, 'september': 9, 'october': 10, 'november': 11, 'december': 12
    }
    insert_query = """
        INSERT INTO flai.TBLMonthlyPrecipitation (fips_county_code, year, month, totalPrecipitation_mm)
        VALUES (%s, %s, %s, %s)
        ON CONFLICT (fips_county_code, year, month) DO UPDATE SET
            totalPrecipitation_mm = EXCLUDED.totalPrecipitation_mm;
    """
    successful_ops = 0
    print(f"Processing precipitation in {root_directory}...")

    for dirpath, _, filenames in os.walk(root_directory):
        for filename in filenames:
            if not filename.endswith('.geojson'): continue
            file_path = os.path.join(dirpath, filename)
            try:
                year = int(os.path.basename(dirpath))
                month_name = os.path.splitext(filename)[0].lower()
                month_num = month_map.get(month_name)
                if not month_num: continue

                with open(file_path, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                
                features = data.get('features', [])
                for feature in features:
                    properties = feature.get('properties', {})
                    fips_raw = properties.get('fips_code')
                    precip_mm = properties.get('total_precipitation_mm')
                    if precip_mm is None:
                        precip_in = properties.get('total_precipitation_inches')
                        if precip_in is not None:
                            precip_mm = precip_in * 25.4

                    if not fips_raw or precip_mm is None: continue
                    fips_clean = fips_raw.replace('FIPS:', '').strip()
                    if len(fips_clean) != 5: continue

                    params = (fips_clean, year, month_num, precip_mm)
                    result = execute_query(conn, insert_query, params)
                    if result is not None: successful_ops += 1

            except Exception:
                pass

    print(f"Precipitation processed. Inserts/Updates: {successful_ops}")

def populate_river_gauge(conn, root_directory):
    print(f"Processing River Gauge data in {root_directory}...")
    
    # Clear existing data to prevent duplication
    execute_query(conn, "TRUNCATE TABLE flai.TBLRiverGauge RESTART IDENTITY CASCADE;")

    insert_query = """
        INSERT INTO flai.TBLRiverGauge (siteName, year, gageHeight, gageHeightMax, discharge, geometry)
        VALUES (%s, %s, %s, %s, %s, ST_SetSRID(ST_GeomFromGeoJSON(%s), 4326));
    """
    successful = 0
    for dirpath, _, filenames in os.walk(root_directory):
        for filename in filenames:
            if not filename.endswith('.geojson'): continue
            file_path = os.path.join(dirpath, filename)
            try:
                with open(file_path, 'r') as f: data = json.load(f)
                features = data.get('features', [])
                for feature in features:
                    props = feature.get('properties', {})
                    geom = feature.get('geometry')
                    if not geom: continue
                    
                    # Extract fields matches TBLRiverGauge schema
                    site_name = props.get('siteName', 'Unknown')
                    year = props.get('year')
                    gage_height = props.get('gageHeight')
                    gage_max = props.get('gageHeightMax')
                    discharge = props.get('discharge')
                    
                    if not year: 
                        # Try to extract year from filename if missing in props, e.g. River_Gauge_2024.geojson
                        try:
                            year = int(filename.split('_')[-1].split('.')[0])
                        except:
                            continue

                    params = (site_name, year, gage_height, gage_max, discharge, json.dumps(geom))
                    execute_query(conn, insert_query, params)
                    successful += 1
            except Exception as e:
                print(f"Error processing {filename}: {e}")
    print(f"River Gauge processed. Inserted: {successful}")

def populate_infrastructure(conn, root_directory):
    print(f"Processing Infrastructure data in {root_directory}...")
    
    # Clear existing data to prevent duplication
    execute_query(conn, "TRUNCATE TABLE flai.TBLInfrastructure RESTART IDENTITY CASCADE;")

    # Map filenames to categories
    category_map = {
        'alabama_colleges.geojson': 'College',
        'alabama_fire_ems.geojson': 'Fire/EMS',
        'alabama_hospitals.geojson': 'Hospital',
        'alabama_police.geojson': 'Police',
        'alabama_private_school.geojson': 'Private School',
        'alabama_public_schools.geojson': 'Public School',
        'alabama_shelter.geojson': 'Shelter'
    }
    
    insert_query = """
        INSERT INTO flai.TBLInfrastructure (name, category, address, city, county, attributes, geometry)
        VALUES (%s, %s, %s, %s, %s, %s, ST_SetSRID(ST_GeomFromGeoJSON(%s), 4326));
    """
    successful = 0
    for filename, category in category_map.items():
        file_path = os.path.join(root_directory, filename)
        if not os.path.exists(file_path):
            print(f"Warning: {filename} not found.")
            continue
            
        try:
            with open(file_path, 'r') as f: data = json.load(f)
            features = data.get('features', [])
            for feature in features:
                props = feature.get('properties', {})
                geom = feature.get('geometry')
                if not geom: continue
                
                # Normalize common fields. GeoJSONs might have different keys per file.
                # We'll try common variations or dump everything else into attributes.
                name = props.get('NAME') or props.get('FACILITY') or props.get('siteName') or 'Unknown'
                address = props.get('ADDRESS') or props.get('LOCATION')
                city = props.get('CITY') or props.get('TOWN')
                county = props.get('COUNTY') or props.get('CNTY')
                
                # Store all properties as attributes for flexibility
                attributes = json.dumps(props)
                
                params = (name, category, address, city, county, attributes, json.dumps(geom))
                execute_query(conn, insert_query, params)
                successful += 1
        except Exception as e:
            print(f"Error processing {filename}: {e}")
            
    print(f"Infrastructure processed. Inserted: {successful}")

def populate_land_cover(conn, file_path):
    print(f"Processing Land Cover data from {file_path}...")
    if not os.path.exists(file_path):
        print(f"Error: {file_path} not found.")
        return

    # Clear existing data to prevent duplication
    execute_query(conn, "TRUNCATE TABLE flai.TBLLandCover RESTART IDENTITY CASCADE;")

    insert_query = """
        INSERT INTO flai.TBLLandCover (name, classification, geometry)
        VALUES (%s, %s, ST_SetSRID(ST_GeomFromGeoJSON(%s), 4326));
    """
    successful = 0
    try:
        with open(file_path, 'r') as f: data = json.load(f)
        features = data.get('features', [])
        for feature in features:
            props = feature.get('properties', {})
            geom = feature.get('geometry')
            if not geom: continue
            
            name = props.get('NAME') # County name
            
            # Filter out non-numeric properties to keep only classification counts
            classification = {k: v for k, v in props.items() if k.isdigit() and isinstance(v, (int, float))}
            
            params = (name, json.dumps(classification), json.dumps(geom))
            execute_query(conn, insert_query, params)
            successful += 1
    except Exception as e:
        print(f"Error processing Land Cover: {e}")
        
    print(f"Land Cover processed. Inserted: {successful}")

if __name__ == "__main__":
    try:
        conn = psycopg2.connect(
            host=PG_HOST,
            database=PG_DB,
            user=PG_USER,
            password=PG_PASS
        )
        print("Connected to database.")
        
        # Core data
        map_root = os.path.join(os.path.dirname(__file__), '..', '..')
        populate_states(conn, "us-states.json")
        populate_counties(conn, "counties.geojson")
        populate_flood_events(conn, "flood-data")
        populate_svi_data(conn, "alabama_svi_tracts_master.geojson", 2022)
        populate_precipitation_data(conn, "precipitation-data")

        # New Layers
        populate_river_gauge(conn, os.path.join(map_root, "river-gauge-data"))
        populate_infrastructure(conn, os.path.join(map_root, "infra-data"))
        populate_land_cover(conn, os.path.join(map_root, "landcover-data", "alabama_landcover.geojson"))

        # Re-run precipitation with map root data (has ON CONFLICT UPDATE)
        populate_precipitation_data(conn, os.path.join(map_root, "precipitation-data"))
        
        conn.close()
        print("Data population complete.")
    except Exception as e:
        print(f"Fatal error: {e}")
