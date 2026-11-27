"""Convert a RiskScribe FLAI-answer-mode run into the benchmark's stage 6-7 contract files (host side).

    python3 to_contract.py <bridge_out_dir> <answer_dir> <dest_dir> --case case_4

Writes infographic.svg (RiskScribe's native-size SVG nested unchanged in a 1080x1350 viewBox, scaled to fit),
infographic.png (Chromium), claims.json and visual_plan.json (from RiskScribe's Step 5 bindings and FactPacket),
alt_text.txt (the visible bound texts in reading order) and run_metadata.json. Format conversion only: no text is
added to the graphic and nothing in RiskScribe's output is repaired. The plan's design block reports what was
measured (smallest rendered text) rather than the target values.
"""
import argparse, glob, json, os, re
from pathlib import Path

W, H = 1080, 1350


def browser():
    from playwright.sync_api import sync_playwright
    pw = sync_playwright().start()
    exe = glob.glob(os.path.expanduser("~/Library/Caches/ms-playwright/chromium_headless_shell-*/*/chrome-headless-shell"))
    return pw, pw.chromium.launch(executable_path=sorted(exe)[-1] if exe else None)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run", type=Path)
    ap.add_argument("answer", type=Path)
    ap.add_argument("dest", type=Path)
    ap.add_argument("--case", required=True)
    a = ap.parse_args()
    d = a.dest
    d.mkdir(parents=True, exist_ok=True)
    step2 = json.loads((a.run / "step2_story_spec.json").read_text())
    step5 = json.loads((a.run / "step5_scaffold_binding.json").read_text())
    man = json.loads((a.run / "phase4" / "render_manifest.json").read_text())
    story = (a.answer / "story_extracted.md").read_text()
    facts = {f["fact_id"]: f for f in step2["fact_packet"]["facts"]}
    m = re.search(r"Sources?:\**\s*(.+)", story)
    line = m.group(1).strip().strip("*").strip() if m else ""
    ids = sorted(set(re.findall(r"\b[A-Z][A-Z0-9_]*\d\b(?!\.\w)|\b[A-Z]{2,}_[A-Z_]+\b", line)))
    sources = ids if ids and not re.search(r"[a-z]{4}", line) else [x.strip(" .") for x in line.split(";") if x.strip(" .")]
    sources = sources or ["FLAI_ANSWER"]

    # --- SVG: nest the native canvas, unchanged, scaled to the 1080-wide contract canvas
    inner = (a.run / "phase4" / "infographic.svg").read_text()
    inner = re.sub(r"^<\?xml[^>]*\?>", "", inner).strip()
    cw, ch = man["canvas"]["width"], man["canvas"]["height"]
    s = min(W / cw, H / ch)
    w, h = cw * s, ch * s
    inner = re.sub(r"^<svg\b([^>]*?)\s(width|height)=\"[^\"]*\"", r"<svg\1", inner, count=1)
    inner = re.sub(r"^<svg\b([^>]*?)\s(width|height)=\"[^\"]*\"", r"<svg\1", inner, count=1)
    inner = inner.replace("<svg ", f'<svg x="{(W - w) / 2:.1f}" y="{(H - h) / 2:.1f}" width="{w:.1f}" height="{h:.1f}" ', 1)
    alt_parts = []
    bindings = [b for b in step5["content_bindings"] if b.get("status") == "bound"]
    order = {r: i for i, r in enumerate(step5.get("story_order") or step2["story_spec"]["reading_order"])}
    bindings.sort(key=lambda b: (order.get(b.get("story_role"), 9), (b.get("region") or {}).get("bbox_norm", {}).get("y1", 0)))
    for b in bindings:
        alt_parts.append(str(b.get("content_summary") or "").strip().rstrip(".") + ".")
    alt = "Infographic rendered by RiskScribe from FLAI's answer. " + " ".join(alt_parts)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img">\n'
           f'<title>RiskScribe infographic from FLAI answer, {a.case}</title><desc>{alt.replace("&", "&amp;").replace("<", "&lt;")}</desc>\n'
           f'<rect x="0" y="0" width="{W}" height="{H}" fill="#FFFFFF"/>\n{inner}\n</svg>\n')
    (d / "infographic.svg").write_text(svg)
    pw, b = browser()
    pg = b.new_page(viewport={"width": W, "height": H})
    pg.goto("file://" + str((d / "infographic.svg").resolve()))
    pg.wait_for_timeout(500)
    sizes = pg.evaluate("""() => [...document.querySelectorAll('text, tspan')].filter(t => t.textContent.trim())
                           .map(t => parseFloat(getComputedStyle(t).fontSize) * (t.getScreenCTM() ? t.getScreenCTM().a : 1))""")
    pg.screenshot(path=str(d / "infographic.png"), clip={"x": 0, "y": 0, "width": W, "height": H})
    b.close(); pw.stop()
    min_font = round(min(sizes), 1) if sizes else None

    # --- claims and plan from RiskScribe's own bindings
    claims, panels = [], []
    for i, bnd in enumerate(bindings, 1):
        ids = bnd.get("fact_ids") or []
        tags = {t for f in ids for t in (facts.get(f, {}).get("claim_tags") or [])}
        kind = ("guidance" if bnd["block_type"] == "checklist" else "scenario" if bnd["block_type"] == "footer"
                else "forecast" if "forecast" in tags else "observed")
        cid = f"C{i}"
        claims.append({"id": cid, "text": str(bnd.get("content_summary") or ""), "kind": kind, "source_ids": sources,
                       "fact_ids": ids})
        bb = (bnd.get("region") or {}).get("bbox_norm") or {}
        panels.append({"id": bnd.get("block_id") or f"panel_{i}", "purpose": f"{bnd['story_role']} role", "encoding":
                       f"RiskScribe {bnd['block_type']} block in LayoutBank region x {bb.get('x1', 0):.2f}-{bb.get('x2', 0):.2f}, y {bb.get('y1', 0):.2f}-{bb.get('y2', 0):.2f}",
                       "text": str(bnd.get("content_summary") or ""), "claim_ids": [cid], "source_ids": sources})
    plan_n = step2["narrative_contract"]["plan"]
    unc = [s for s in re.split(r"(?<=[.!?])\s+", re.sub(r"\s+", " ", re.sub(r"\*\*|\[[^\]]*\]", "", story)))
           if re.search(r"\b(not|possible|estimate|uncertain|unknown|cannot|unestablished)\b", s)][:2]
    footer = next((b["content_summary"] for b in bindings if b["block_type"] == "footer"), "")
    plan = {"case_id": a.case, "audience": "Public readers (RiskScribe default audience)", "communication_goal": plan_n.get("angle"),
            "reading_order": [p["id"] for p in panels], "panels": panels,
            "uncertainty_text": " ".join(unc) + " (from FLAI's answer; not shown on the graphic unless bound above)",
            "source_footer": footer, "alt_text": alt,
            "design": {"width": W, "height": H, "min_font_px": min_font, "color_not_sole_encoding": None,
                       "note": f"RiskScribe native canvas {cw}x{ch} ({man['canvas'].get('document_id')}) scaled by {s:.3f}; min_font_px is the smallest rendered text measured in Chromium; RiskScribe does not declare a non-colour-cue policy."}}
    (d / "claims.json").write_text(json.dumps(claims, indent=1) + "\n")
    (d / "visual_plan.json").write_text(json.dumps(plan, indent=2) + "\n")
    (d / "alt_text.txt").write_text(alt + "\n")
    if not (d / "story.md").exists():
        (d / "story.md").write_text(story)
    usage = {"narrative_gpt-5.4-mini": step2["narrative_contract"].get("usage"),
             "decoration_gpt-5.4-mini": ((man.get("mutable") or {}).get("decoration_contract") or {}).get("usage")}
    for f in ("generated_image_contract.json", "generated_design_plate_contract.json"):
        p = a.run / "phase4" / f
        if p.exists():
            usage[f.replace("_contract.json", "") + "_gpt-image-2"] = json.loads(p.read_text()).get("usage")
    (d / "run_metadata.json").write_text(json.dumps({
        "producer": "FLAI+RiskScribe", "run_type": "FLAI_ANSWER_TO_RISKSCRIBE",
        "flai_answer": str(a.answer), "riskscribe_run": str(a.run), "riskscribe_layout": man["canvas"].get("document_id"),
        "models": {"narrative": "gpt-5.4-mini", "decoration": "gpt-5.4-mini", "image": "gpt-image-2"}, "usage": usage,
        "bridge": "FLAI_PLATFORM riskscribe_bridge/flai_answer_mode.py + to_contract.py (branch shenglin-cases)",
        "notes": "FLAI answer re-used, not re-run. RiskScribe retrieval skipped; FactPacket built from FLAI's stated fields."}, indent=2) + "\n")
    print(json.dumps({"case": a.case, "min_font_px": min_font, "canvas": [cw, ch], "claims": len(claims), "usage": usage}))


if __name__ == "__main__":
    main()
