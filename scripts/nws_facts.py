"""Facts about NWS flood alerts at a decision time, read from the IEM archive of the original products.

Used by build_keys.py to write the answer keys. Every value comes from the text of a product issued at or before the
decision time; the product id is kept with it (provenance). Raw archive replies are cached in cache/ so a rebuild
gives the same keys without the network.
"""
import datetime as dt
import json
import os
import re
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)   # repository root
CACHE = os.path.join(ROOT, "data", "cache")
IEM = "https://mesonet.agron.iastate.edu"
HYDRO = {("FF", "W"), ("FA", "Y"), ("FA", "W"), ("FA", "A"), ("FF", "A")}   # flash flood / flood warning, advisory, watch


def T(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def Z(t):
    return t.strftime("%Y-%m-%dT%H:%M:%SZ") if t else None


def get(url):
    os.makedirs(CACHE, exist_ok=True)
    f = os.path.join(CACHE, re.sub(r"[^A-Za-z0-9]+", "_", url.split("//", 1)[1])[:200] + ".json")
    if not os.path.exists(f):
        req = urllib.request.Request(url, headers={"User-Agent": "flai-eval-keys"})
        data = urllib.request.urlopen(req, timeout=60).read()
        open(f, "wb").write(data)
    return json.load(open(f))


def events_for_ugc(ugc, cutoff, days=6):
    """VTEC events touching a county (ALC) or zone (ALZ) code, from `days` before to the cutoff."""
    s = (cutoff - dt.timedelta(days=days)).date()
    e = (cutoff + dt.timedelta(days=1)).date()
    ev = get(f"{IEM}/json/vtec_events_byugc.py?ugc={ugc}&sdate={s}&edate={e}")["events"]
    return [x for x in ev if (x["phenomena"], x["significance"]) in HYDRO and T(x["issue"]) <= cutoff]


def products(wfo, year, ph, sig, etn):
    d = get(f"{IEM}/json/vtec_event.py?wfo={wfo}&year={year}&phenomena={ph}&significance={sig}&etn={etn}")
    out = []
    for p in [d.get("report")] + list(d.get("svs") or []):
        if p and p.get("text"):
            pid = p["product_id"]
            out.append({"product_id": pid, "issued": dt.datetime.strptime(pid[:12], "%Y%m%d%H%M").replace(tzinfo=dt.timezone.utc),
                        "text": p["text"]})
    return sorted(out, key=lambda p: p["issued"])


def expand_ugc(line):
    """'ALC007-021-047-105-140615-' -> {ALC007, ALC021, ALC047, ALC105}; handles ranges like ALZ011>015."""
    out, pre = set(), None
    for tok in line.replace("\n", "").split("-"):
        tok = tok.strip()
        m = re.match(r"^([A-Z]{2}[CZ])(\d{3})(?:>(\d{3}))?$", tok) or (pre and re.match(r"^()(\d{3})(?:>(\d{3}))?$", tok))
        if not m:
            continue
        pre = m.group(1) or pre
        a = int(m.group(2))
        b = int(m.group(3)) if m.group(3) else a
        out |= {f"{pre}{i:03d}" for i in range(a, b + 1)}
    return out


VTEC = re.compile(r"/O\.(\w{3})\.K(\w{3})\.(\w\w)\.(\w)\.(\d{4})\.(\d{6}T\d{4}Z)-(\d{6}T\d{4}Z)/")


def vt(s):
    return None if s.startswith("000000") else dt.datetime.strptime(s, "%y%m%dT%H%MZ").replace(tzinfo=dt.timezone.utc)


def segments(text):
    """Product segments: (ugc set, segment text). A segment starts at a UGC line and ends at $$."""
    segs = []
    for chunk in text.split("$$"):
        m = re.search(r"^([A-Z]{2}[CZ]\d{3}[->][A-Z\d>\-\n]*?\d{6}-)\s*$", chunk, re.M | re.S)
        if m:
            segs.append((expand_ugc(m.group(1)), chunk))
    return segs


def polygon(seg):
    m = re.search(r"LAT\.\.\.LON((?:\s+\d{4}\s+\d{4,5})+)", seg)
    if not m:
        return None
    n = list(map(int, m.group(1).split()))
    return [(-n[i + 1] / 100, n[i] / 100) for i in range(0, len(n), 2)]   # (lon, lat); lons are west


def inside(lat, lon, poly):
    c = False
    for i in range(len(poly)):
        (x1, y1), (x2, y2) = poly[i - 1], poly[i]
        if (y1 > lat) != (y2 > lat) and lon < (x2 - x1) * (lat - y1) / (y2 - y1) + x1:
            c = not c
    return c


def num(s):
    v = float(s)
    return int(v) if v.is_integer() else v


def rain(seg):
    """Rain fallen / additional / expected rate stated in one product segment ([low, high] in inches, or None)."""
    t = " ".join(seg.split())
    out = {"rain_fallen_in": None, "additional_rain_in": None, "expected_rate_in_per_hour": None}
    m = re.search(r"[Bb]etween (\d+(?:\.\d+)?) and (\d+(?:\.\d+)?) inches of rain (?:have|has) (?:already )?fallen", t)
    if m:
        out["rain_fallen_in"] = [num(m.group(1)), num(m.group(2))]
    else:
        m = re.search(r"[Uu]p to (\d+(?:\.\d+)?) inches of rain (?:have|has) (?:already )?fallen", t)
        if m:
            out["rain_fallen_in"] = [None, num(m.group(1))]
    m = re.search(r"[Aa]dditional rainfall amounts? (?:of )?(?:up to )?(\d+(?:\.\d+)?)(?: to (\d+(?:\.\d+)?))? inch", t)
    if m:
        out["additional_rain_in"] = [num(m.group(1)), num(m.group(2) or m.group(1))] if m.group(2) else [None, num(m.group(1))]
    m = re.search(r"EXPECTED RAINFALL RATE\.\.\.(\d+(?:\.\d+)?)-(\d+(?:\.\d+)?) INCHES IN 1 HOUR", t)
    if m:
        out["expected_rate_in_per_hour"] = [num(m.group(1)), num(m.group(2))]
    m = re.search(r"EXPECTED RAINFALL\.\.\.(\d+(?:\.\d+)?)-(\d+(?:\.\d+)?) INCHES IN (\d+) HOURS", t)
    if m:
        out["expected_rainfall_in"] = [num(m.group(1)), num(m.group(2))]
        out["expected_rainfall_hours"] = int(m.group(3))
    return out


def tags(seg):
    t = " ".join(seg.split())
    g = lambda p: (re.search(p, t) or [None, None])[1]
    src = (g(r"SOURCE\.\.\.\s*(.+?)\.\s") or "").lower()
    return {"flood_detection": g(r"FLASH FLOOD\.\.\.(RADAR INDICATED|OBSERVED)"),
            "damage_threat_tag": g(r"FLASH FLOOD DAMAGE THREAT\.\.\.(\w+)"),
            "report_source": ("public" if "public" in src else "trained_spotter" if "spotter" in src else
                              "nws_employee" if "employee" in src or "nws" in src else
                              "emergency_management" if "emergency management" in src else
                              "radar" if "radar" in src else ("unknown" if src else None)),
            "emergency": "FLASH FLOOD EMERGENCY" in t.upper(),
            "action": ("move_to_higher_ground_now" if re.search(r"higher ground", t, re.I) else
                       "avoid_flooded_roads" if re.search(r"turn around|flooded roads", t, re.I) else None)}


def event_state(ev, cutoff, ugcs, point=None):
    """State at the cutoff of one VTEC event for a place: the place's segment in each product issued by the cutoff.
    point=(lat, lon) also requires the latest polygon to contain the point (town-level places)."""
    hist = []
    for p in products(ev["wfo"], T(ev["issue"]).year, ev["phenomena"], ev["significance"], ev["eventid"]):
        if p["issued"] > cutoff:
            continue
        for u, seg in segments(p["text"]):
            if not u & set(ugcs):
                continue
            for a, wfo, ph, sig, etn, b, e in VTEC.findall(seg):
                if (ph, sig, int(etn)) == (ev["phenomena"], ev["significance"], ev["eventid"]):
                    hist.append({"product_id": p["product_id"], "issued": p["issued"], "action": a, "end": vt(e),
                                 "seg": seg})
    if not hist:
        return None
    first, last = hist[0], hist[-1]
    ended = last["action"] in ("CAN", "EXP") or (last["end"] and last["end"] <= cutoff)
    end_time = last["issued"] if last["action"] == "CAN" else last["end"]
    poly = polygon(last["seg"]) or polygon(first["seg"])
    covers = True if point is None or poly is None else inside(point[0], point[1], poly)
    eid = f"K{ev['wfo']}.{ev['phenomena']}.{ev['significance']}.{ev['eventid']:04d}"
    return {"event_id": eid, "type": (ev["phenomena"], ev["significance"]), "covers_place": covers,
            "in_effect": not ended, "ended_how": None if not ended else ("cancelled" if last["action"] == "CAN" else "expired"),
            "end_utc": end_time, "first": first, "last": last, "history": hist}
