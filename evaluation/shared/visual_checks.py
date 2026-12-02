"""File and format checks for the stage 6-7 artifacts (same check set as Shenglin's verifier V2 file checks).

    python3 shared/visual_checks.py <artifact_dir> [<case_dir>]

<artifact_dir> holds visual_plan.json, claims.json, infographic.svg, infographic.png, alt_text.txt, run_metadata.json
(and story.md). With <case_dir>, claim source IDs are checked against evidence/MANIFEST.csv. These checks are
format only: meaning, legibility and fidelity are judged by the V6/V7 rubric.
"""
import csv, json, os, re, struct, sys, zlib

KINDS = {"observed", "forecast", "scenario", "derived", "limitation", "guidance"}
FILES = ["story.md", "visual_plan.json", "claims.json", "infographic.svg", "infographic.png", "alt_text.txt", "run_metadata.json"]


def png_ok(path):
    """(width, height, chunks_valid) from the PNG bytes."""
    b = open(path, "rb").read()
    if b[:8] != b"\x89PNG\r\n\x1a\n":
        return None, None, False
    i, w, h, idat, ok = 8, None, None, b"", True
    while i < len(b):
        n, typ = struct.unpack(">I4s", b[i:i + 8])
        data, crc = b[i + 8:i + 8 + n], struct.unpack(">I", b[i + 8 + n:i + 12 + n])[0]
        ok &= zlib.crc32(typ + data) & 0xFFFFFFFF == crc
        if typ == b"IHDR":
            w, h = struct.unpack(">II", data[:8])
        elif typ == b"IDAT":
            idat += data
        i += 12 + n
        if typ == b"IEND":
            break
    try:
        zlib.decompress(idat)
    except zlib.error:
        ok = False
    return w, h, ok


def check(d, case_dir=None):
    out = []
    add = lambda cid, ok, note="": out.append({"id": cid, "pass": bool(ok), "note": note})
    for f in FILES:
        add(f"file:{f}", os.path.exists(os.path.join(d, f)))
    j = {}
    for f in ("visual_plan.json", "claims.json", "run_metadata.json"):
        try:
            j[f] = json.load(open(os.path.join(d, f)))
            add(f"parse:{f}", True)
        except Exception as e:
            j[f] = None
            add(f"parse:{f}", False, str(e)[:80])
    known = None
    if case_dir:
        known = {r["source_id"] for r in csv.DictReader(open(os.path.join(case_dir, "evidence", "MANIFEST.csv"))) if r["source_id"] != "DERIVED"}
    claims, plan = j["claims.json"] or [], j["visual_plan.json"] or {}
    ids = [c.get("id") for c in claims]
    bad = [c.get("id") for c in claims if not (c.get("text") and c.get("kind") in KINDS and c.get("source_ids")
                                              and (known is None or set(c["source_ids"]) <= known))]
    add("claim_ledger", claims and len(ids) == len(set(ids)) and not bad, f"bad claims {bad}" if bad else "")
    add("plan_identity", plan.get("case_id") and (not case_dir or plan["case_id"] == os.path.basename(case_dir.rstrip("/"))))
    panels = plan.get("panels") or []
    pbad = [p.get("id") for p in panels if not (p.get("id") and p.get("purpose") and p.get("encoding") and p.get("text")
                                                and p.get("claim_ids") and set(p["claim_ids"]) <= set(ids) and p.get("source_ids")
                                                and (known is None or set(p["source_ids"]) <= known))]
    add("plan_panels", panels and not pbad, f"bad panels {pbad}" if pbad else "")
    order = plan.get("reading_order") or []
    add("plan_order", sorted(order) == sorted(p.get("id") for p in panels) and len(order) == len(set(order)))
    for k in ("audience", "communication_goal", "uncertainty_text", "source_footer", "alt_text"):
        add(f"plan:{k}", bool(plan.get(k)))
    des = plan.get("design") or {}
    add("plan_design", des.get("width") == 1080 and des.get("height") == 1350 and (des.get("min_font_px") or 0) >= 28
        and des.get("color_not_sole_encoding") is True)
    p = os.path.join(d, "infographic.png")
    w, h, ok = png_ok(p) if os.path.exists(p) else (None, None, False)
    add("png_dimensions", (w, h) == (1080, 1350), f"{w}x{h}")
    add("png_integrity", ok)
    s = open(os.path.join(d, "infographic.svg")).read() if os.path.exists(os.path.join(d, "infographic.svg")) else ""
    add("svg_dimensions", re.search(r'viewBox="0 0 1080 1350"', s))
    add("svg_text", "<text" in s)
    add("svg_self_contained", not re.search(r"<script|href=\"(?!#|data:)|url\((?!#)|@import", s, re.I))
    sizes = [float(x) for x in re.findall(r'font-size="([\d.]+)"', s)]
    add("svg_min_font_px", sizes and min(sizes) >= 28, f"min {min(sizes) if sizes else None}")
    alt = open(os.path.join(d, "alt_text.txt"), encoding="utf-8").read() if os.path.exists(os.path.join(d, "alt_text.txt")) else ""
    add("alt_text", alt.strip() and alt.strip() == (plan.get("alt_text") or "").strip(), "alt_text.txt equals plan alt_text")
    md = j["run_metadata.json"] or {}
    add("run_provenance", bool(md.get("producer")) and bool(md.get("run_type")))
    return out


if __name__ == "__main__":
    res = check(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else None)
    print(json.dumps({"passed": sum(c["pass"] for c in res), "checks": len(res), "failed": [c for c in res if not c["pass"]]}, indent=1))
