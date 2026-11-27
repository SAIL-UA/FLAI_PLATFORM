"""RiskScribe "FLAI answer" input mode: render FLAI's answer as a RiskScribe infographic without RiskScribe's own retrieval.

Runs inside the flai-riskscribe container (clearvis importable):

    python flai_answer_mode.py <answer_dir> <out_dir> [--request "<sentence>"] [--no-render] [--no-llm]

<answer_dir> holds FLAI's saved answer: adapted_assessment.json (the format adapter's field extraction of FLAI's
answer; it only carries values FLAI stated) and story_extracted.md (FLAI's own briefing text).

What it does, and what it does not:
- Step 1 (topic/location parsing) runs as usual on the request sentence.
- Step 2 is replaced: the FactPacket is built from FLAI's stated fields, not from RiskScribe retrieval. RiskScribe's
  narrative planner (gpt-5.4-mini, the same model and numeric-grounding validator it always uses) phrases the
  headline, KPI label and context from those facts only. Protective actions are FLAI's own sentences. No chart is
  built because FLAI supplies no data rows.
- Steps 3-5 (framework, variant, region binding) and Phase 4 (decoration and fact-locked SVG render) run unchanged.
- The output is converted to the benchmark contract: infographic.svg (1080x1350 viewBox, RiskScribe's native canvas
  scaled to fit), infographic.png, visual_plan.json, claims.json, alt_text.txt, run_metadata.json.
No retrieval, no new facts: every bound number traces to a fact_id whose value came from FLAI's answer.
"""
import argparse, copy, json, re, sys
from pathlib import Path

from clearvis.phase3_fact_packet import _fact, sha256_json
from clearvis.phase3_narrative_llm import baseline_narrative_contract, generate_llm_narrative
from clearvis.phase3_step1_entities import build_phase3_step1
from clearvis.phase3_step2_story_spec import (
    DEFAULT_LAYOUTBANK_FEATURES, compile_target_profile, completeness_audit, compute_layoutbank_stats,
    step1_record_from_payload,
)
from clearvis.phase3_step3_framework_match import build_phase3_step3
from clearvis.phase3_step4_variant_match import build_phase3_step4
from clearvis.phase3_step45_visual_role_tagger import build_phase3_step45
from clearvis.phase4_layout_preflight import select_compatible_layout

# KPI must be one number (RiskScribe's KPI renders a scalar; a [lower, upper] range renders as 0)
HERO_KEYS = ["latest_stage_ft", "warning_minutes_remaining", "remaining_warning_minutes", "governing_minutes_remaining",
             "rain_already_fallen_max_in", "no_vehicle_percent"]
SKIP = {"interpretation", "verification_notes", "evidence_used"}
ACTION = re.compile(r"^(Avoid|Follow|Do not|Don't|Never|Turn around|Move|Seek|Check|Monitor|Prepare|Plan|Arrange|Stay|Keep|Report|Watch|Confirm|Use)\b|\b(should|must)\b(?! not be)")


def write(path, obj):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2, ensure_ascii=False) + "\n")


def fmt(v):
    if isinstance(v, bool):
        return "yes" if v else "no"
    if isinstance(v, list):
        return " to ".join(fmt(x) for x in v) if len(v) == 2 and all(isinstance(x, (int, float)) for x in v) else ", ".join(map(fmt, v))
    if isinstance(v, float):
        return f"{v:g}"
    return str(v)


def unit_of(key):
    for suffix, unit in (("_ft", "ft"), ("_in", "in"), ("_mm", "mm"), ("_minutes", "minutes"), ("_hours", "hours"),
                         ("_percent", "%"), ("_utc", None)):
        if key.endswith(suffix) or suffix + "_" in key:
            return unit
    return None


def flai_facts(adapted):
    """One fact per non-null stage3/stage4 field FLAI stated. Labels are the field names; nothing is computed."""
    facts = []
    for stage in ("stage4", "stage3"):
        for key, val in (adapted.get(stage) or {}).items():
            if key in SKIP or val is None or val == [] or isinstance(val, dict) or (isinstance(val, list) and any(isinstance(x, dict) for x in val)):
                continue
            if isinstance(val, str) and len(val) > 160:
                continue
            tag = "forecast" if "forecast" in key or "additional" in key or "expected" in key else (
                "observation_time" if key.endswith("_utc") else "observation_value")
            unit = unit_of(key)
            label = re.sub(r"_(ft|in|mm|utc|minutes|hours|percent)$", "", key).replace("_", " ")
            if tag == "forecast" and "forecast" not in label:
                label += " (forecast)"
            elif re.search(r"(stage|rain|rainfall).*(ft|in)$", key) and "forecast" not in key:
                label += " (observed or estimated, not forecast)"
            val = fmt(val) if isinstance(val, bool) else val   # "yes"/"no": RiskScribe's baseline narrator iterates fact values
            facts.append(_fact(f"flai.{key}", kind="flai_answer_field", label=label, value=val, unit=unit,
                               display=f"{label}: {fmt(val)}{' ' + unit if unit and unit not in label else ''}",
                               source_ref="flai_answer", claim_tags=[tag]))
    return facts


def story_parts(story):
    body = re.sub(r"^#.*$|^\*\*Sources?:.*$|^```.*$|^---.*$", "", story, flags=re.M)
    sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", re.sub(r"\s+", " ", re.sub(r"\*\*|\[[^\]]*\]", "", body))) if s.strip()]
    actions = [s for s in sents if ACTION.search(s) and len(s) < 220][:4]
    m = re.search(r"Sources?:\**\s*(.+)", story)
    line = m.group(1).strip().strip("*").strip() if m else ""
    ids = sorted(set(re.findall(r"\b[A-Z][A-Z0-9_]*\d\b(?!\.\w)|\b[A-Z]{2,}_[A-Z_]+\b", line)))
    return actions, (ids if ids and len(", ".join(ids)) < len(line) + 1 and not re.search(r"[a-z]{4}", line) else [x.strip(" .") for x in line.split(";") if x.strip(" .")])


def build_step2(request, step1_payload, adapted, story, use_llm):
    step1_record, raw_request = step1_record_from_payload(step1_payload)
    facts = [
        _fact("request.topic", kind="topic", label="Topic", value=step1_record.get("topic"), display=str(step1_record.get("topic") or "flooding").replace("_", " ").title(), source_ref="phase3_step1_record", claim_tags=["topic"]),
        _fact("request.location", kind="location", label="Location", value=adapted["stage1"]["place"], display=adapted["stage1"]["place"], source_ref="flai_answer", claim_tags=["location"]),
        _fact("request.type", kind="request_type", label="Requested communication", value="risk_brief", display="risk brief", source_ref="phase3_step1_record", claim_tags=["request_scope"]),
        _fact("observation.time", kind="observation_time", label="Historical replay time", value=adapted["stage1"]["decision_time_utc"], display=f"Historical replay frozen at {adapted['stage1']['decision_time_utc']}", source_ref="flai_answer", claim_tags=["observation_time", "historical_scope"]),
    ]
    answer_facts = flai_facts(adapted)
    scalar = {f["fact_id"] for f in answer_facts if isinstance(f["value"], (int, float))}
    hero_key = next((k for k in HERO_KEYS if f"flai.{k}" in scalar), None)
    hero = next(f for f in answer_facts if f["fact_id"] == (f"flai.{hero_key}" if hero_key else min(scalar)))
    hero_fact = dict(copy.deepcopy(hero), fact_id="hero.value", kind="hero_value")
    facts += [hero_fact] + [f for f in answer_facts if f["fact_id"] != hero["fact_id"]]
    required = [f["fact_id"] for f in answer_facts if re.search(r"(warning|flood_warning).*(status|active|in_effect)|^flai\.current_flood_warning$|official_flash", f["fact_id"])][:1]
    second = [f["fact_id"] for pat in (r"(expires|end)_utc$", r"forecast_crest_ft$", r"category$", r"damage_threat")
              for f in answer_facts if re.search(pat, f["fact_id"]) and f["fact_id"] not in required]
    required += second[:1]
    packet = {
        "schema": "clearvis_fact_packet_v1", "raw_request_sha256": sha256_json(raw_request), "facts": facts,
        "data_target_hashes": {"flai_answer": sha256_json(adapted)},
        "freshness_gate": {"requested_current": False, "status": "historical_replay", "current_claim_allowed": False,
                           "observed_at": adapted["stage1"]["decision_time_utc"], "target_id": "flai_answer", "downgraded": False,
                           "reason": "Historical replay of FLAI's answer; nothing is current."},
        "requested_time_context": {"status": "present", "bucket": "historical", "label": "historical replay", "date": adapted["stage1"]["decision_time_utc"][:10], "source": "flai_answer"},
        "effective_time_context": {"status": "present", "bucket": "historical", "label": "historical replay", "date": adapted["stage1"]["decision_time_utc"][:10], "source": "flai_answer",
                                   "requested_bucket": "historical", "freshness_status": "historical", "current_claim_allowed": False, "downgraded": False},
        "allowed_claim_tags": sorted({t for f in facts for t in f["claim_tags"]}),
        "forbidden_claims": ["alarming", "currently", "live", "normal", "real-time", "safe", "today"],
        "narrative_policy": {"raw_records_visible_to_llm": False, "only_narratable_facts_visible_to_llm": True,
                             "numbers_units_dates_locations_are_immutable": True, "official_threshold_claims_require_official_threshold_facts": True,
                             "guidance_is_not_authored_by_narrative_llm": True},
        "intent_required_context_fact_ids": required,
    }
    packet["packet_sha256"] = sha256_json(packet)
    fallback = None
    try:
        narrative = generate_llm_narrative(packet) if use_llm else baseline_narrative_contract(packet)
    except Exception as exc:  # keep RiskScribe's own fact-safe baseline, as its pipeline does
        narrative, fallback = baseline_narrative_contract(packet), f"{type(exc).__name__}: {exc}"
    plan = narrative["plan"]
    actions, sources = story_parts(story)
    blk = lambda **k: dict(k, provenance_class="A", status="bound")
    roles = [
        {"role_id": 1, "role": "hook_situation", "communicative_job": "what, where, when", "filled_by": "FLAI answer facts + verified narrative",
         "blocks": [blk(block_id="hook_headline", block_type="headline", content=plan["headline"]["text"], source="verified_narrative_plan",
                        fact_ids=plan["headline"]["fact_ids"], claim_tags=plan["headline"]["claim_tags"], presentation="display", narrative_authority=narrative.get("authority")),
                    blk(block_id="hook_kpi", block_type="kpi", content={"status": "bound", "label": (plan.get("kpi_label") or {}).get("text") or hero["label"],
                                                                         "value": hero["value"], "unit": hero["unit"], "source_target": "flai_answer", "provenance_class": "A", "fact_ids": ["hero.value"]},
                        source="flai_answer", fact_ids=["hero.value"], claim_tags=["observation_value"], presentation="display")], "status": "bound"},
        {"role_id": 3, "role": "context", "communicative_job": "how unusual is this", "filled_by": "verified narrative context from FLAI facts",
         "blocks": [blk(block_id=f"context_narrative_{i + 1}", block_type="annotation", content=c["text"], source="verified_narrative_plan",
                        fact_ids=c["fact_ids"], claim_tags=c["claim_tags"], presentation="caption") for i, c in enumerate(plan.get("context_blocks") or [])],
         "status": "bound", "optional": True},
        {"role_id": 4, "role": "action", "communicative_job": "what to do", "filled_by": "FLAI answer's protective-action sentences",
         "blocks": [blk(block_id="action_guidance", block_type="checklist", items=actions, heading="What to do", guidance_mode="protective",
                        source="flai_answer", provenance_class_note="FLAI's own words")] if actions else [], "status": "bound" if actions else "missing"},
        {"role_id": 5, "role": "source", "communicative_job": "who says so", "filled_by": "FLAI's cited sources",
         "blocks": [blk(block_id="source_footer", block_type="footer", content="Sources cited by FLAI: " + (", ".join(sources) or "FLAI answer") + ". Historical replay.", source_tables=["flai_answer"])],
         "status": "bound"},
    ]
    story_spec = {"reading_order": [r["role"] for r in roles], "roles": roles,
                  "time_context": dict(packet["effective_time_context"]), "requested_time_context": packet["requested_time_context"],
                  "guidance_trace": {"flai": {"status": "used", "source": "flai_answer"}},
                  "fact_packet_sha256": packet["packet_sha256"], "narrative_plan_sha256": narrative.get("plan_sha256"),
                  "narrative_authority": narrative.get("authority")}
    target = compile_target_profile(story_spec, compute_layoutbank_stats(DEFAULT_LAYOUTBANK_FEATURES))
    audit = completeness_audit(step1_record, story_spec, target)
    return {"pipeline": "riskscribe_phase3_step2_story_spec_target_profile", "version": "0.2.0-flai-answer-mode",
            "status": "story_spec_ready" if audit["status"] == "pass" else "degraded_needs_review",
            "raw_request": raw_request, "step1_record": step1_record,
            "retrieval": {"method": "flai_answer_input_mode", "requested": False, "override_used": True,
                          "source_payload_sha256": sha256_json(adapted), "payload": {"data_retrieval": {"status": "skipped", "targets": {}}},
                          "class_policy": {"A": "Class A content comes only from FLAI's answer fields; RiskScribe retrieval is skipped."}},
            "fact_packet": packet, "narrative_contract": narrative, "story_spec": story_spec, "completeness_audit": audit,
            "target_profile": target,
            "handoff": {"next": "Phase 3 Step 3 framework match", "fact_packet_locked": True,
                        "narrative_plan_verified": (narrative.get("validation") or {}).get("status") == "pass", "multi_agent_checker_used": False},
            "provenance": {"phase3_step1": "computed", "hero_value": {"fact_id": hero["fact_id"], "value": hero["value"]},
                           "narrative_authority": narrative.get("authority"), "narrative_model": narrative.get("model"),
                           "narrative_fallback_reason": fallback, "input_mode": "flai_answer"}}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("answer_dir", type=Path)
    ap.add_argument("out_dir", type=Path)
    ap.add_argument("--request", default=None, help="Request sentence for Step 1; default: a flood brief for the answer's county")
    ap.add_argument("--no-render", action="store_true")
    ap.add_argument("--no-llm", action="store_true")
    a = ap.parse_args()
    out = a.out_dir.resolve()
    adapted = json.loads((a.answer_dir / "adapted_assessment.json").read_text())
    story = (a.answer_dir / "story_extracted.md").read_text()
    if not a.request:   # Step 1 needs a county and a request type; take the county from FLAI's place label
        county = re.search(r"([A-Z][a-z]+) (?:County|and)", adapted["stage1"]["place"]).group(1)
        a.request = f"Flood warning brief for {county} County, Alabama"
    step1 = build_phase3_step1(a.request, use_llm=False, require_gazetteer=False)
    write(out / "step1_entities.json", step1)
    step2 = build_step2(a.request, step1, adapted, story, not a.no_llm)
    write(out / "step2_story_spec.json", step2)
    step3 = build_phase3_step3(step2_payload=step2); write(out / "step3_framework_match.json", step3)
    step4 = build_phase3_step4(step3_payload=step3); write(out / "step4_variant_match.json", step4)
    step45 = build_phase3_step45(step4_payload=step4, step2_payload=step2); write(out / "step45_visual_roles.json", step45)
    pre = select_compatible_layout(step2_payload=step2, step4_payload=step4, step45_payload=step45)
    write(out / "phase4_layout_preflight.json", pre)
    step5 = pre.get("selected_step5_payload")
    status = {"step2": step2["status"], "step3": step3.get("status"), "step4": step4.get("status"), "step45": step45.get("status"),
              "preflight": pre.get("status"), "step5": bool(step5), "narrative": step2["narrative_contract"].get("authority"),
              "narrative_fallback": step2["provenance"]["narrative_fallback_reason"], "usage": step2["narrative_contract"].get("usage")}
    if step5:
        write(out / "step5_scaffold_binding.json", step5)
        if not a.no_render:
            from clearvis.phase4_renderer import render_phase4_from_files
            m = render_phase4_from_files(step5_path=out / "step5_scaffold_binding.json", step2_path=out / "step2_story_spec.json", output_dir=out / "phase4")
            status["phase4"] = m.get("status")
    write(out / "bridge_status.json", status)
    print(json.dumps(status))


if __name__ == "__main__":
    sys.exit(main())
