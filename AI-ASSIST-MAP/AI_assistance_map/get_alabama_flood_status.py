import json
import requests


def get_alabama_flood_status():
    """
    Queries NOAA's RFC 5-Day Inundation Extent MapServer for all of Alabama
    using a bounding box spatial filter — no input required.

    Returns a dict with three GeoJSON FeatureCollections plus a summary:
      - inundation_polygons : Layer 0 — areas where water physically overtops land (EXPERIMENTAL)
      - at_risk_reaches     : Layer 3 — river segments at Action stage or above
      - stable_reaches      : Layer 4 — river segments currently below Action stage
      - summary             : counts and overall Alabama flood status

    Each river feature's properties include a 'color' field for direct
    use in Mapbox / Leaflet paint expressions.
    """
    BASE_URL = "https://maps.water.noaa.gov/server/rest/services/rfc/rfc_based_5day_max_inundation_extent/MapServer"

    # Alabama bounding box (WGS84)
    ALABAMA_BBOX = json.dumps({
        "xmin": -88.47,
        "ymin": 30.14,
        "xmax": -84.89,
        "ymax": 35.01,
        "spatialReference": {"wkid": 4326}
    })

    STATUS_COLORS = {
        "Action":   "#FFD700",  # Yellow  — river rising, approaching flood stage
        "Minor":    "#FF8C00",  # Orange  — low-lying area flooding
        "Moderate": "#FF4500",  # Red     — significant flooding, structures affected
        "Major":    "#8B008B",  # Purple  — extensive flooding, threat to life/property
        "Normal":   "#2ECC71",  # Green   — below action stage, stable
    }

    def query_layer(layer_id, out_fields="*"):
        """Queries a NOAA layer with Alabama's bounding box, handling pagination."""
        url = f"{BASE_URL}/{layer_id}/query"
        all_features = []
        offset = 0

        while True:
            params = {
                "geometry":          ALABAMA_BBOX,
                "geometryType":      "esriGeometryEnvelope",
                "spatialRel":        "esriSpatialRelIntersects",
                "inSR":              "4326",
                "outSR":             "4326",
                "outFields":         out_fields,
                "returnGeometry":    "true",
                "resultOffset":      offset,
                "resultRecordCount": 1000,
                "f":                 "geojson"
            }
            try:
                response = requests.get(url, params=params, timeout=30)
                data = response.json()
                features = data.get("features", [])
                all_features.extend(features)

                if not data.get("exceededTransferLimit", False):
                    break

                offset += len(features)
            except Exception as e:
                print(f"  Error querying layer {layer_id} at offset {offset}: {e}")
                break

        return all_features

    result = {
        "inundation_polygons": {"type": "FeatureCollection", "features": []},
        "at_risk_reaches":     {"type": "FeatureCollection", "features": []},
        "stable_reaches":      {"type": "FeatureCollection", "features": []},
        "summary":             {}
    }

    # --- Layer 0: Inundation polygons (where water physically overtops land) ---
    layer0 = query_layer(0, out_fields="feature_id,streamflow_cfs,update_time")
    result["inundation_polygons"]["features"] = layer0

    # --- Layer 3: At-risk river reaches (Action, Minor, Moderate, Major) ---
    # --- Layer 3: At-risk river reaches (Action, Minor, Moderate, Major) ---
    layer3 = query_layer(3, out_fields="name,viz_status,time_of_max,discharge_cfs")
    for feature in layer3:
        props = feature.get("properties") or {}
        status = props.get("viz_status", "Action")
        props["color"] = STATUS_COLORS.get(status, STATUS_COLORS["Action"])
        feature["properties"] = props
    result["at_risk_reaches"]["features"] = layer3

    # --- Layer 4: Stable river reaches (below Action stage) ---
    layer4 = query_layer(4, out_fields="name,viz_status,time_of_max,discharge_cfs")
    for feature in layer4:
        props = feature.get("properties") or {}
        # Layer 4 rivers are always below Action stage — normalize any
        # unpopulated or ambiguous status (null, "Undetermined") to "Normal"
        if not props.get("viz_status") or props["viz_status"] == "Undetermined":
            props["viz_status"] = "Normal"
        props["color"] = STATUS_COLORS["Normal"]
        feature["properties"] = props
    result["stable_reaches"]["features"] = layer4

    # --- Summary ---
    total_rivers = len(layer3) + len(layer4)
    result["summary"] = {
        "inundation_polygons_count": len(layer0),
        "at_risk_reaches_count":     len(layer3),
        "stable_reaches_count":      len(layer4),
        "total_monitored_reaches":   total_rivers,
        "alabama_flood_status":      "ACTIVE" if layer3 else "NORMAL"
    }

    return result


if __name__ == "__main__":
    import sys
    alabama_flood_data = get_alabama_flood_status()
    
    if len(sys.argv) > 1 and sys.argv[1] == '--json':
        print(json.dumps(alabama_flood_data))
    else:
        print("\n" + "=" * 45)
        print("ALABAMA FLOOD STATUS SUMMARY")
        print("=" * 45)
        print(f"  Overall Status    : {alabama_flood_data['summary']['alabama_flood_status']}")
        print(f"  Inundation Areas  : {alabama_flood_data['summary']['inundation_polygons_count']}")
        print(f"  At-Risk Reaches   : {alabama_flood_data['summary']['at_risk_reaches_count']}")
        print(f"  Stable Reaches    : {alabama_flood_data['summary']['stable_reaches_count']}")
        print(f"  Total Monitored   : {alabama_flood_data['summary']['total_monitored_reaches']}")
