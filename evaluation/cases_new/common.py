"""Shared helpers for the case_5..case_9 builders (cases_new/case_N/build_case.py).

Each builder freezes original NWS products from the IEM archive (fetched once by product id, then read from
evidence/raw), computes every reference number from the bulletin text, and writes evidence/data extracts,
MANIFEST.csv, SHA256SUMS, reference/assessment.json, assertions.json and docs/ANSWER_KEY.md.
Network use: only the first fetch of a missing raw file (same IEM nwstext API as Shenglin's cases; discovery used
the IEM AFOS retrieve service, as in FLAI_PLATFORM event-data/fetch_event.py). No model is run.
"""
import csv, datetime as dt, hashlib, json, os, re, shutil, subprocess, sys, urllib.request

IEM = "https://mesonet.agron.iastate.edu/api/1/nwstext/"
HERE = os.path.dirname(os.path.abspath(__file__))
UTC = dt.timezone.utc
RETRIEVED = "2026-11-27"

CONTRACT = """## Shared machine-readable output contract

Use the exact canonical string "{place}" for stage1.place. This is an interchange label; the public story may use natural wording. Time values must include a timezone; equivalent offset representations of the correct instant are accepted. Ordered numeric ranges use [lower, upper]; identifier/action sets are order-independent, with no duplicates.

Save assessment.json, story.md, visual_plan.json, claims.json, infographic.svg, infographic.png, alt_text.txt and run_metadata.json. Preserve original platform artifacts separately if an adapter converts formats; do not repair substantive answers.

The visual plan must include case_id, audience, communication_goal, reading_order, panels, uncertainty_text, source_footer, alt_text and design. Each panel has id, purpose, encoding, text, claim_ids and source_ids. Each claim has a unique id, text, kind (observed, forecast, scenario, derived, limitation or guidance) and nonempty source_ids. The design declares width 1080, height 1350, min_font_px at least 28 and color_not_sole_encoding true. Supply the same graphic as a complete PNG and self-contained SVG with viewBox 0 0 1080 1350 and selectable text. Alternative layouts and accurate paraphrases are accepted.

run_metadata.json records nonempty producer and run_type strings plus model/version, prompts/settings, timestamps, code revision and original output locations when available. A reference exercise uses producer REFERENCE_SELFTEST. A real FLAI run identifies FLAI and preserves raw logs; never imply a run happened when it did not.
"""


def t(s):
    return dt.datetime.fromisoformat(s.replace("Z", "+00:00"))


def z(d):
    return d.astimezone(UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def minutes(a, b):
    return round((t(b) - t(a)).total_seconds() / 60)


def fetch(case_dir, pid, fname):
    """Original product bytes from IEM, frozen in evidence/raw on first use."""
    path = os.path.join(case_dir, "evidence", "raw", fname)
    if not os.path.exists(path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        req = urllib.request.Request(IEM + pid, headers={"User-Agent": "flai-event-fetch"})
        open(path, "wb").write(urllib.request.urlopen(req, timeout=120).read())
    return open(path, encoding="utf-8", errors="replace").read().replace("\r", "")


def issued(text, pid):
    """Issue time from the WMO header (day/hour/minute), year and month from the product id."""
    m = re.search(r"^[A-Z]{4}\d\d K[A-Z]{3} (\d\d)(\d\d)(\d\d)", text, re.M)
    d = dt.datetime(int(pid[:4]), int(pid[4:6]), int(m.group(1)), int(m.group(2)), int(m.group(3)), tzinfo=UTC)
    assert pid.startswith(d.strftime("%Y%m%d%H%M")), (pid, d)
    return z(d)


def vtec_time(s):
    return None if s.startswith("000000") else z(dt.datetime.strptime(s, "%y%m%dT%H%MZ").replace(tzinfo=UTC))


def pvtec(text):
    """All P-VTEC strings: action, office, phenomenon, significance, event number, begin, end."""
    out = []
    for m in re.finditer(r"/O\.(\w{3})\.(K\w{3})\.(\w\w)\.(\w)\.(\d{4})\.(\d{6}T\d{4}Z)-(\d{6}T\d{4}Z)/", text):
        a, o, ph, sg, n, b, e = m.groups()
        out.append({"action": a, "event_id": f"{o}.{ph}.{sg}.{n}", "begin_utc": vtec_time(b), "end_utc": vtec_time(e)})
    return out


def hvtec(text):
    m = re.search(r"/(\w{5})\.(\w)\.(\w\w)\.(\d{6}T\d{4}Z)\.(\d{6}T\d{4}Z)\.(\d{6}T\d{4}Z)\.(\w\w)/", text)
    lid, sev, cause, b, c, e, rec = m.groups()
    return {"nwsli": lid, "severity": sev, "begin_utc": vtec_time(b), "crest_utc": vtec_time(c), "end_utc": vtec_time(e)}


def flat(text):
    return re.sub(r"\s+", " ", text)


def tag(text, name):
    m = re.search(name + r"\.\.\.([A-Z ]+?)\s*$", text, re.M)
    return m.group(1).strip() if m else None


def rng(text, pattern):
    """[lower, upper] floats for 'Between X and Y' style matches; pattern has two groups."""
    m = re.search(pattern, flat(text))
    return [float(m.group(1)), float(m.group(2))] if m else None


def num(x):
    return int(x) if float(x).is_integer() else x


def mm(r):
    return None if r is None else [round(v * 25.4, 2) for v in r]


def write_json(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(json.dumps(obj, indent=2, ensure_ascii=False) + "\n")


def write_text(path, s):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, "w").write(s)


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def manifest(case_dir, sources):
    """sources: list of dicts with file (evidence/...), source_id, title, url, issued_utc, valid_start_utc,
    valid_end_utc, role, notes. Derived files under evidence/data are added automatically."""
    ev = os.path.join(case_dir, "evidence")
    rows, listed = [], {s["file"] for s in sources}
    for f in sorted(os.listdir(os.path.join(ev, "data"))):
        rel = f"evidence/data/{f}"
        if rel not in listed:
            rows.append({"file": rel, "source_id": "DERIVED", "role": "derived_or_metadata",
                         "notes": "Authored extraction/index computed by build_case.py from the raw files; original text controls. Not an additional weather issuance."})
    rows += sources
    cols = ["file", "source_id", "title", "url", "issued_utc", "valid_start_utc", "valid_end_utc", "retrieved_utc", "role", "notes", "sha256"]
    with open(os.path.join(ev, "MANIFEST.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for r in rows:
            r = {c: r.get(c) or "" for c in cols}
            if r["source_id"] != "DERIVED" and not r["retrieved_utc"]:
                r["retrieved_utc"] = RETRIEVED
            r["sha256"] = sha(os.path.join(case_dir, r["file"]))
            w.writerow(r)
    lines = []
    for root, _, files in os.walk(ev):
        for f in files:
            if f != "SHA256SUMS":
                p = os.path.join(root, f)
                lines.append(f"{sha(p)}  {os.path.relpath(p, ev)}")
    write_text(os.path.join(ev, "SHA256SUMS"), "\n".join(sorted(lines, key=lambda l: l.split("  ")[1])) + "\n")


def nws_source(sid, fname, pid, title, role, notes, valid_start=None, valid_end=None, text=None):
    return {"file": f"evidence/raw/{fname}", "source_id": sid, "title": title, "url": IEM + pid,
            "issued_utc": issued(text, pid) if text else "", "valid_start_utc": valid_start or "",
            "valid_end_utc": valid_end or "", "role": role,
            "notes": "Issued by NOAA/NWS; original text served unchanged by the Iowa Environmental Mesonet (IEM) university archive. "
                     "The 2026 retrieval date is not the issuance date. " + notes}


def get_path(obj, path):
    for k in path.split("."):
        obj = obj[k]
    return obj


def assertions(case_id, ref, specs):
    """specs: (path, critical, tolerance, description[, operator]). Expected values come from the reference."""
    out = []
    for s in specs:
        path, crit, tol, desc = s[:4]
        a = {"id": f"{case_id.upper().replace('CASE_', 'C')}-{path.replace('.', '-')}", "stage": int(path[5]),
             "path": path, "expected": get_path(ref, path), "tolerance": tol, "description": desc, "critical": crit}
        if len(s) > 4:
            a["operator"] = s[4]
        out.append(a)
    return out


def finish(case_dir, ref, specs, instruction, story, answer_key, spec_md, sources, traps=()):
    """Write everything; check the instruction names every asserted key, story length, the reference passes 100%
    with shared/evaluate.py, and each planted trap answer (path, wrong value) fails a critical check."""
    sys.path.insert(0, os.path.join(HERE, "..", "shared"))
    import copy, evaluate
    cid = ref["case_id"]
    write_json(os.path.join(case_dir, "reference", "assessment.json"), ref)
    write_text(os.path.join(case_dir, "reference", "story.md"), story)
    asr = assertions(cid, ref, specs)
    write_json(os.path.join(case_dir, "assertions.json"), asr)
    write_text(os.path.join(case_dir, "task", "instruction.md"), instruction + "\n" + CONTRACT.format(place=ref["stage1"]["place"]))
    write_text(os.path.join(case_dir, "docs", "ANSWER_KEY.md"), answer_key)
    write_text(os.path.join(case_dir, "docs", "CASE_SPEC.md"), spec_md)
    manifest(case_dir, sources)
    missing = [s[0] for s in specs if s[0].split(".")[-1] not in instruction]
    assert not missing, f"instruction does not name: {missing}"
    words = len(re.findall(r"[A-Za-z0-9][\w'.,%/-]*", re.sub(r"^#.*$", "", story, flags=re.M)))
    assert 180 <= words <= 350, f"story has {words} words"
    assert 25 <= len(specs) <= 45, f"{len(specs)} checks"
    asr = json.load(open(os.path.join(case_dir, "assertions.json")))
    res = evaluate.check(json.load(open(os.path.join(case_dir, "reference", "assessment.json"))), asr)
    bad = [c["id"] for c in res if not c["pass"]]
    assert not bad, f"reference fails {bad}"
    for path, wrong in traps:
        sub = copy.deepcopy(ref)
        keys = path.split(".")
        get_path(sub, ".".join(keys[:-1]))[keys[-1]] = wrong
        failed = [c["id"] for c in evaluate.check(sub, asr) if not c["pass"] and c["critical"]]
        assert failed, f"trap {path}={wrong!r} is not caught by a critical check"
    crit = sum(1 for s in specs if s[1])
    print(f"{cid}: reference {len(res)}/{len(res)} checks pass, {crit} critical, story {words} words, {len(traps)} planted traps caught")
    return len(res), crit, words


def polygon(text):
    """LAT...LON polygon as [(lat, lon)] in degrees (west longitudes negative)."""
    block = re.search(r"LAT\.\.\.LON ([\d\s]+)", text).group(1).split()
    return [(int(block[i]) / 100, -int(block[i + 1]) / 100) for i in range(0, len(block) - 1, 2)]


def inside(pt, poly):
    """Ray casting; pt = (lat, lon)."""
    y, x, n, ok = pt[0], pt[1], len(poly), False
    for i in range(n):
        (y1, x1), (y2, x2) = poly[i], poly[(i + 1) % n]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            ok = not ok
    return ok




def write_inventory(case_dir, src, txt, iss, vt):
    """evidence/data/product_inventory.csv: one row per raw product, fields copied from the text (no judgments)."""
    path = os.path.join(case_dir, "evidence", "data", "product_inventory.csv")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(["source_id", "file", "issued_utc", "vtec_action", "event_id", "vtec_begin_utc", "vtec_end_utc",
                    "flash_flood_emergency_wording", "damage_threat_tag", "detection_tag"])
        for k, v in src.items():
            for e in pvtec(txt[k]) or [{}]:
                w.writerow([k, v[0], iss[k], e.get("action", ""), e.get("event_id", ""), e.get("begin_utc") or "",
                            e.get("end_utc") or "", "FLASH FLOOD EMERGENCY" in txt[k],
                            tag(txt[k], "FLASH FLOOD DAMAGE THREAT") or "", tag(txt[k], "FLASH FLOOD") or ""])


def ugc(text):
    """County/zone codes of the first UGC line, e.g. 'ALC043-049-089-091700-' -> {'ALC043','ALC049','ALC089'}."""
    m = re.search(r"^([A-Z]{2}[CZ]\d{3}[-\w>]*-\d{6}-)$", text, re.M)
    out, st = set(), None
    for part in m.group(1).split("-")[:-2]:
        if part[:3].isalpha():
            st, part = part[:3], part[3:]
        if ">" in part:
            a, b = part.split(">")
            out |= {f"{st}{i:03d}" for i in range(int(a), int(b) + 1)}
        else:
            out.add(st + part)
    return out


if __name__ == "__main__":  # self-check of the parsers on a fixed string
    s = "/O.EXT.KHUN.FF.W.0004.000000T0000Z-240509T1700Z/\nLAT...LON 3474 8636 3471 8636 3470 8678\n      3487 8678 3487 8635\n\n"
    assert pvtec(s) == [{"action": "EXT", "event_id": "KHUN.FF.W.0004", "begin_utc": None, "end_utc": "2024-05-09T17:00:00Z"}]
    assert inside((34.73, -86.58), polygon(s)) and not inside((34.0, -86.58), polygon(s))
    assert mm([2, 4]) == [50.8, 101.6] and minutes("2024-05-09T14:30:00Z", "2024-05-09T17:00:00Z") == 150
    assert ugc("x\nALC043-049-089-091700-\n") == {"ALC043", "ALC049", "ALC089"}
    assert "ALZ025" in ugc("ALZ011>015-017>050-062100-\n") and ugc("ALC003-FLC033-091-162230-\n") == {"ALC003", "FLC033", "FLC091"}
    print("common.py self-check ok")
