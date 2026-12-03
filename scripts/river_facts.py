"""River flood statements (FLW/FLS, 2019-2020 bullet format) for one gauge, from the IEM archive via nws_facts."""
import datetime as dt
import re
from zoneinfo import ZoneInfo

import nws_facts as nf

CT = ZoneInfo("America/Chicago")
HV = re.compile(r"^/([A-Z0-9]{5})\.(\w)\.(\w\w)\.(\d{6}T\d{4}Z)\.(\d{6}T\d{4}Z)\.(\d{6}T\d{4}Z)\.(\w\w)/", re.M)
DAYS = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
NUM = r"(\d+(?:\.\d+)?)"


def obs_time(t, issued):
    """'At 7 PM Wednesday' / 'AT 8:00 AM Monday' / 'At 12:00 PM Friday' -> UTC, the latest such time at or before issue."""
    m = re.search(r"\bAT\s+(\d{1,2})(?::(\d\d))?\s*([AP])\.?M\.?\s+(\w+day|today|this morning)?", t, re.I)
    if not m:
        return None
    h = int(m.group(1)) % 12 + (12 if m.group(3).upper() == "P" else 0)
    loc = issued.astimezone(CT)
    for back in range(0, 8):
        d = (loc - dt.timedelta(days=back)).date()
        day = (m.group(4) or "").lower()
        if day in DAYS and d.weekday() != DAYS.index(day):
            continue
        cand = dt.datetime(d.year, d.month, d.day, h, int(m.group(2) or 0), tzinfo=CT)
        if cand <= loc:
            return cand.astimezone(dt.timezone.utc)
    return None


def parse(seg, issued):
    t = " ".join(seg.split())
    g = lambda p: (re.search(p, t, re.I) or [None, None])[1]
    hv = HV.search(seg)
    cat_now = re.search(r"(Minor|Moderate|Major) flooding is occurring", t, re.I)
    cat_fc = re.search(r"(Minor|Moderate|Major|No) flooding is forecast", t, re.I)
    crest = (re.search(r"(?:rising|rise|crest)\w*\s+(?:to\s+)?(?:near|at|around)\s+" + NUM + r" feet", t, re.I))
    fl = lambda x: None if x is None else float(x)
    return {
        "lid": hv and hv.group(1), "severity": hv and hv.group(2),
        "hv_begin": hv and nf.vt(hv.group(4)), "hv_crest": hv and nf.vt(hv.group(5)), "hv_end": hv and nf.vt(hv.group(6)),
        "stage_ft": fl(g(r"stage was " + NUM + " feet")), "obs_utc": obs_time(t, issued),
        "flood_stage_ft": fl(g(r"Flood stage is " + NUM + " feet")),
        "current_category": cat_now.group(1).lower() if cat_now else None,
        "forecast_category": cat_fc.group(1).lower() if cat_fc else None,
        "forecast_crest_ft": fl(crest.group(1)) if crest else None,
        "impact_levels_ft": sorted({float(x) for blk in re.findall(r"(?:Impact\.\.\.|\* (?=At \d))(.*?)(?=\* |&&|$)", t, re.I)
                                    for x in re.findall(r"\bAt " + NUM + " feet", blk, re.I)}),
    }


def history(wfo, year, etn, lid, cutoff):
    """Every segment for the gauge in products of the event issued at or before the cutoff, oldest first."""
    out = []
    for p in nf.products(wfo, year, "FL", "W", etn):
        if p["issued"] > cutoff:
            continue
        for u, seg in nf.segments(p["text"]):
            v = nf.VTEC.findall(seg)
            if HV.search(seg) and HV.search(seg).group(1) == lid and any(int(x[4]) == etn and x[2] == "FL" for x in v):
                a = next(x for x in v if int(x[4]) == etn)
                out.append({"product_id": p["product_id"], "issued": p["issued"], "action": a[0], "end": nf.vt(a[6]),
                            "ugc": sorted(u), **parse(seg, p["issued"])})
    return out


if __name__ == "__main__":
    import sys
    wfo, year, etn, lid = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    for h in history(wfo, year, etn, lid, nf.T("2030-01-01T00:00:00Z")):
        print(h["product_id"][:12], h["action"], h["stage_ft"], nf.Z(h["obs_utc"]), h["flood_stage_ft"], h["current_category"],
              h["forecast_category"], h["forecast_crest_ft"], nf.Z(h["hv_crest"]), nf.Z(h["hv_end"]), nf.Z(h["end"]), h["impact_levels_ft"])
