import json

with open('AI-ASSIST-MAP/svi-data/alabama_svi_tracts_master.geojson', 'r') as f:
    svi_data = json.load(f)

with open('AI-ASSIST-MAP/landcover-data/alabama_landcover.geojson', 'r') as f:
    landcover_data = json.load(f)

# Create a lookup for geometries by county FIPS code or NAME
geo_lookup = {}
for feature in svi_data['features']:
    props = feature['properties']
    if 'COUNTY' in props:
        # e.g 'Wilcox County'
        geo_lookup[props['COUNTY']] = feature['geometry']

# Replace geometries in landcover data
matched = 0
for feature in landcover_data['features']:
    props = feature['properties']
    county_name = props.get('NAME', '')
    
    expected_svi_name = county_name + " County"

    if expected_svi_name in geo_lookup:
        feature['geometry'] = geo_lookup[expected_svi_name]
        matched += 1

print(f"Matched {matched} out of {len(landcover_data['features'])} counties")

with open('AI-ASSIST-MAP/landcover-data/alabama_landcover.geojson', 'w') as f:
    json.dump(landcover_data, f)
