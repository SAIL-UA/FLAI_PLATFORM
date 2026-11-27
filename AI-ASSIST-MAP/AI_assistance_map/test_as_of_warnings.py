"""Warning decoding on the three frozen cases from Shenglin (no database needed).

    cd AI-ASSIST-MAP/AI_assistance_map && python3 test_as_of_warnings.py
"""
import datetime as dt
import json
import os

import as_of

EVENTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "event-data")


def warnings(eid, fips):
    ev = json.load(open(os.path.join(EVENTS, eid, "event.json")))
    t = lambda s: dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    dec = t(ev["decision_time_utc"])
    rows = [(b["product_type"], t(b["issued_utc"]), b["text"]) for b in json.load(open(os.path.join(EVENTS, eid, "bulletins.json")))
            if b["product_type"] in as_of.WARNING_TYPES and t(b["issued_utc"]) <= dec]
    return {w["event"] + ("." + w["river"]["gauge_id"] if "river" in w else ""): w for w in as_of.warnings_from_rows(rows, dec, fips)}


def test_birmingham_current_superseded_expired():
    w = warnings("birmingham_ffw_2021_10", "01073")
    cur = w["KBMX.FF.W.0063"]
    assert cur["status"] == "in_effect" and cur["latest_update_utc"] == "2021-10-07T01:14:00+00:00"
    assert cur["ends_utc"] == "2021-10-07T03:15:00+00:00" and cur["minutes_remaining"] == 105
    assert cur["tags"] == {"FLASH FLOOD": "RADAR INDICATED", "FLASH FLOOD DAMAGE THREAT": "CONSIDERABLE"}
    assert cur["rain_already_fallen_in"] == [3, 5] and cur["additional_rain_possible_in"] == [3, 5]
    assert sorted(cur["county_fips"]) == ["01073", "01117"]
    first = cur["superseded_products"][0]
    assert first["vtec_action"] == "NEW" and first["issued_utc"] == "2021-10-07T00:17:00+00:00"
    assert first["additional_rain_possible_in"] == [1, 3]
    split = as_of._split_warnings(list(w.values()))
    assert "KBMX.FF.W.0060" in [x["event"] for x in split["ended_warnings"]]
    assert all(x["status"] in ("in_effect", "not_yet_in_effect") for x in split["flood_warnings"])
    old = w["KBMX.FF.W.0060"]
    assert old["status"] == "expired" and old["hours_since_end"] == 19.5 and "latest_product_text" not in old


def test_dallas_new_warning():
    w = warnings("dallas_ffw_2024_09", "01047")["KBMX.FF.W.0018"]
    assert w["status"] == "in_effect" and w["minutes_remaining"] == 165 and w["minutes_since_latest_update"] == 14
    assert w["rain_already_fallen_in"] == [2, 5] and "additional_rain_possible_in" not in w
    assert w["tags"] == {"FLASH FLOOD": "RADAR INDICATED"}   # no damage threat tag in this product
    assert w["source_text"] == "Radar"


def test_selma_river_statement():
    w = warnings("selma_river_2020_03", "01047")["KBMX.FL.W.0067.SELA1"]
    r = w["river"]
    assert w["status"] == "in_effect" and w["latest_update_utc"] == "2020-03-06T10:28:00+00:00"
    assert w["ends_utc"].startswith("until further notice")
    assert r["observed_stage_ft"] == 46.1 and r["observed_time_utc"] == "2020-03-06T09:00:00+00:00"   # 3 AM CST
    assert r["flood_stage_ft"] == 45.0 and r["forecast_crest_utc"] == "2020-03-10T05:00:00+00:00"
    assert "51.5 feet" in r["forecast_text"] and len(r["impact_statements"]) == 2
    assert w["event_number"] == "0067" and r["current_category"] == "minor" and r["forecast_category"] == "moderate"
    prev = w["superseded_products"][-1]
    assert prev["issued_utc"] == "2020-03-06T05:26:00+00:00" and prev["river"]["observed_stage_ft"] == 44.7
    assert prev["river"]["observed_time_utc"] == "2020-03-06T04:00:00+00:00"


if __name__ == "__main__":
    for name, f in list(globals().items()):
        if name.startswith("test_"):
            f()
            print("ok", name)
