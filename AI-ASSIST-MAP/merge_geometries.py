import json

with open('elevation-data/Elevation_per_county.geojson', 'r') as f:
    elevation_data = json.load(f)

with open('svi-data/alabama_svi_tracts_master.geojson', 'r') as f:
    svi_data = json.load(f)

svi_geometries = {
    feature['properties']['FIPS']: feature['geometry']
    for feature in svi_data['features']
    if 'FIPS' in feature['properties']
}

for feature in elevation_data['features']:
    county_id = feature['properties']['id']
    if county_id in svi_geometries:
        feature['geometry'] = svi_geometries[county_id]
    else:
        print(f"Warning: No geometry found for county {county_id} ({feature['properties'].get('NAME')})")

with open('elevation-data/Elevation_per_county.geojson', 'w') as f:
    json.dump(elevation_data, f)

print("Successfully updated elevation layer geometries.")
