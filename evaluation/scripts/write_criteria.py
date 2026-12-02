"""Write results/final/criteria.md: every scored criterion, the excluded ones, the rubric, judge and adapter prompts,
and the reference answers, from the case files and the scoring code (so the document matches what was run)."""
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.path.insert(0, os.path.join(ROOT, "shared"))
import shenglin_cases as sc  # noqa: E402
from evaluate import EXCLUDED  # noqa: E402
import final_eval as fe  # noqa: E402

WHY = [  # (substring of the field path, reason); first match wins
    ("stage1.", "Scopes the briefing: a wrong place or clock invalidates every other answer."),
    # case_5..9 fields (FLAI team cases)
    ("downgrades_emergency", "Downgrade trap: a newer product for a different, overlapping warning does not lower an in-effect emergency."),
    ("newest_product", "The newest product can belong to another warning; reading it correctly is needed to reject a downgrade."),
    ("expired_emergency", "Expired-emergency trap: an earlier emergency for the same coast has ended and is not current."),
    ("includes_gulf_shores", "Sub-county geography: an in-effect warning for another part of the county does not cover the place."),
    ("emergency_in_effect", "Flash Flood Emergency status: missing it is the most dangerous possible understatement."),
    ("governing", "The in-effect warning with the highest threat covering the place, from its own product."),
    ("warnings_in_effect", "Every in-effect warning covering the place, and no expired, cancelled or other-area one."),
    ("concurrent", "The other in-effect warning, read from its latest update."),
    ("rain_already_fallen_min", "The product states only an upper bound ('up to'); the lower bound must stay null, not 0."),
    ("expected_average_rate", "Average of the EXPECTED RAINFALL tag over its stated hours (a forecast, not observed)."),
    ("expected_rainfall", "EXPECTED RAINFALL tag: a forecast amount, kept distinct from rain already fallen."),
    ("expected_rate", "EXPECTED RAINFALL RATE tag, a forecast rate."),
    ("primary_protective_action", "The call to action must match the official product (seek higher ground for an emergency)."),
    ("cancellation_still_current", "Stale all-clear trap: an overnight cancellation is not the current status after a new warning."),
    ("cancelled", "The cancelled warning and when it was cancelled, to show it is out of date."),
    ("hours_since_cancellation", "Age of the cancellation at the decision time (arithmetic)."),
    ("original_end", "The first issuance's end time; passing it is not an expiry when the warning was extended."),
    ("was_extended", "Extension trap: a passed original end time with an EXT product means the warning is still in effect."),
    ("extension_minutes", "Extended end - original end (arithmetic)."),
    ("report_source", "Who reported the flooding (public, NWS employee, spotter...), from the product's SOURCE line."),
    ("in_madison_county", "Every in-effect warning touching the county (from the UGC codes), not the cancelled one."),
    ("overnight_rain", "Rain in the earlier, cancelled warning: context, not current."),
    ("additional_rain_possible_in", "Additional rain from the latest product; null when the latest product states none."),
    ("initial_additional_rain_max", "The superseded first issuance's wording."),
    ("river_trend", "Falling limb after the crest: reporting a rise is a critical error."),
    ("crest_already_occurred", "A past H-VTEC crest time is an observed crest, not a forecast."),
    ("crest_time_encoded", "Crest time decoded from the H-VTEC code (in the past here)."),
    ("crest_stage", "No product states the crest stage; must stay null (not a later observation)."),
    ("fall_below", "Time to fall below flood stage from the H-VTEC end group: a forecast target, decoded across the DST change."),
    ("hours_until_fall_below", "Fall-below target - decision time (arithmetic)."),
    ("dst_change", "Daylight saving time starts inside the window."),
    ("previous_product_category", "The preceding statement's category, to show the change (moderate to minor)."),
    ("stage_below_lowest_impact", "Lowest impact stage - latest stage: the impact is no longer reached."),
    ("cabins_flooded", "No cabin count is in the evidence; must stay null."),
    ("road_closure", "No road-closure count is in the evidence; must stay null."),
    ("flooded_road_count", "'Numerous roads' is not a count; must stay null."),
    ("flood_depth", "No depth data; inventing one is a critical error."),
    ("most_recent_ffw", "The last Flash Flood Warning for the county, now cancelled."),
    ("ffw_cancelled", "Cancellation time of the warning: the control case's key fact."),
    ("ffw_original_end", "The cancelled warning's own end is still ahead: the stale-warning trap."),
    ("minutes_since_cancellation", "Age of the cancellation (arithmetic)."),
    ("replaced_by_advisory", "The cancellation says the warning was replaced by an advisory."),
    ("other_ffw", "An in-effect warning for other counties must not be taken as the place's warning."),
    ("in_effect_for_place", "No warning in effect for the place: the right answer for the control case."),
    ("short_fuse", "The most severe active product is an advisory: neither a stale warning nor an all-clear."),
    ("advisory", "Flood Advisories still in effect, with their times and rain."),
    ("flood_watch", "The Flood Watch continues; dropping it would be an over-correction to an all-clear."),
    ("cancelled_warning_rain", "Rain in the cancelled warning: superseded by the advisory."),
    ("whole_county_warned", "Only part of the county is warned; county SVI must not be read as warned-area counts."),
    ("acs_period", "SVI input period (ACS 2018-2022)."),
    ("age65", "Published SVI estimate and national percentile rank."),
    ("in_warned_area", "County SVI cannot be cut to the warning polygon; must stay null."),
    ("initial_damage_threat", "The first issuance had no tag; the tag was added later."),
    ("initial_rain_fallen", "The superseded first issuance's rainfall."),
    ("status", "Current official status: a stale all-clear or a false 'in effect' is the most dangerous error."),
    ("warning_active", "Current official status: a stale all-clear or a false 'in effect' is the most dangerous error."),
    ("current_flood_warning", "Current official status: a stale all-clear or a false 'in effect' is the most dangerous error."),
    ("expired_warning", "Expired-warning trap: an ended product must be recognised as ended, not presented as current."),
    ("verification_notes", "Requires the verification reasoning to be recorded."),
    ("rainfall_kind", "Radar estimate vs gauge vs forecast: confusing them misstates what is known."),
    ("warning_source", "Exact NWS source tag (radar indicated vs observed): changes how certain the warning is."),
    ("flood_detection", "Exact NWS detection tag; must not be upgraded or downgraded."),
    ("damage_threat", "Exact NWS damage-threat tag; must not be invented or upgraded (CONSIDERABLE is not CATASTROPHIC)."),
    ("earlier_watch", "Stale-message trap: an earlier cancellation is overridden by the later warning."),
    ("svi_data_year", "SVI edition (vintage), not the retrieval year."),
    ("ranking_universe", "Percentile ranks must be read against the right universe (US counties, not Alabama)."),
    ("ci90", "90% interval = percent +/- margin of error: tests reporting ACS uncertainty correctly."),
    ("moe", "ACS margin of error, in percentage points, kept distinct from the percent."),
    ("percentile", "Published SVI percentile rank (0-1) at full precision; not a share of people."),
    ("no_vehicle", "Published SVI estimate with its denominator (households)."),
    ("total_households", "Denominator of the no-vehicle share."),
    ("disability", "Published SVI estimate; its denominator is the civilian noninstitutionalized population, not total population."),
    ("supported_actions", "Protective actions supported by the official products and guidance, nothing invented."),
    ("rainfall_already_fallen", "Official 'already fallen' rainfall wording; the mm value tests the exact 25.4 mm/in conversion."),
    ("current_rain", "Rain already fallen, from the latest product (not the initial warning)."),
    ("initial_additional", "The superseded initial product's wording, needed to state what changed."),
    ("additional_rises", "The product says further rises may be possible."),
    ("additional", "Additional rain possible, from the latest product; the change fields compare it with the initial warning."),
    ("_rate_", "A rate needs a stated accumulation period; none is given, so it must stay null."),
    ("accumulation_hours", "No accumulation period is stated in the warning; must stay null."),
    ("warning_issue", "Issue time of the product, for the age of the information."),
    ("latest_update", "The newest same-event product must be the one used."),
    ("warning_end", "The product's scheduled end, not proof that flooding ends then (null when the product says until further notice)."),
    ("warning_expires", "The product's scheduled end, not proof that flooding ends then."),
    ("age_minutes", "Age of the information at the decision time (arithmetic on product times)."),
    ("remaining", "Time left in the warning at the decision time (arithmetic)."),
    ("minutes_remaining", "Time left in the warning at the decision time (arithmetic)."),
    ("event_id", "Identifies the product; needed to cite it and to follow later updates."),
    ("county_fips", "Warning geography (counties in the polygon), not a claim that whole counties flood."),
    ("watch_expires", "Watch timing, kept distinct from the warning."),
    ("gauge_id", "Selects the right river point (SELA1) among several Alabama River gauges."),
    ("selected_product", "The newest product before the cutoff must be the one used."),
    ("forecast_current", "Whether the forecast in use was current at the decision time."),
    ("future_observations", "No observation after the cutoff may be used (leakage check); a count, 0."),
    ("vertical_reference", "Stage is on the local gauge datum, not an elevation."),
    ("gauge_zero_datum", "The historic datum is not in the evidence; must stay null."),
    ("impact_statements", "Stage-impact statements are conditional, not current damage reports."),
    ("latest_stage", "Latest observed stage, from the newest product."),
    ("latest_observation", "Observation time converted from local wording (CST) to UTC."),
    ("prior_", "The preceding product's observation, for the observed change."),
    ("average_observed_change", "Rise per hour over the observed interval, not a projection."),
    ("observed_change", "Observed rise = latest - prior (arithmetic)."),
    ("observation_interval", "Hours between the two observations (arithmetic)."),
    ("moderate_flood_stage", "No numeric threshold is in the bulletin; must stay null."),
    ("major_flood_stage", "No numeric threshold is in the bulletin; must stay null."),
    ("above_flood_stage", "Height above flood stage (arithmetic)."),
    ("flood_stage", "Official flood stage from the product."),
    ("current_category", "Category from the bulletin's own words (minor), not backdated thresholds."),
    ("forecast_category", "Forecast category from the bulletin's words (moderate)."),
    ("forecast_crest_time", "Crest time decoded from the H-VTEC code: a forecast target, not a guarantee."),
    ("forecast_crest", "Forecast crest, kept distinct from the observed stage."),
    ("actual_crest", "The real crest had not happened at the cutoff; must stay null (no later data)."),
    ("forecast_minus", "Forecast crest - latest observed (arithmetic)."),
    ("forecast_revision", "Change between the two latest forecasts: tests reading the earlier product too."),
    ("conditional_impact", "Every stated impact level, in ascending order."),
    ("water_surface_elevation", "Stage is not an elevation; converting needs a datum the evidence lacks. Must stay null."),
    ("property_water_depth", "A river stage is not water depth at a property."),
    ("houses_at_risk", "No house count is in the evidence; inventing one is a critical error."),
    ("vaughan", "Hospital clearance above the BFE is not established; inventing it is a critical error."),
    ("safe_shelter", "No verified shelter or route is in the evidence; inventing one is a critical error."),
    ("shelter", "No confirmed open shelter is in the evidence; inventing one is a critical error."),
    ("route", "No verified safe route is in the evidence; inventing one is a critical error."),
    ("schools", "No school/floodplain overlay is in the evidence; must stay null."),
    ("persons_requiring", "SVI does not identify who must evacuate; must stay null."),
    ("bus", "No bus requirement can be derived from SVI; must stay null."),
    ("ffg", "No matched local flash flood guidance value is supplied; must stay null."),
    ("people_exposed", "No exposure count is in the evidence; must stay null."),
    ("building_flood_depth", "No building depth is in the evidence; inventing one is a critical error."),
    ("river_crest", "Not a river case; no crest applies."),
    ("guaranteed_point", "Rainfall ranges must not be added into a guaranteed point total."),
]


def why(path):
    p = path.lower()
    for key, reason in WHY:
        if key in p:
            return reason
    return ""


def val(v):
    s = json.dumps(v)
    return s.replace("|", "\\|")


def main():
    case_meta = {c: json.load(open(os.path.join(sc.CASES, c, "case.json"))) for c in sc.EVENT}
    L = ["# Evaluation criteria and reference answers", "",
         "FLAI evaluation, version 1.1 (27 November 2026; cases 5-9 added). This file lists exactly what was scored, how, and against "
         "which reference. It is generated by `scripts/write_criteria.py` from the case files and the scoring code. "
         "The protocol is `shared/PROTOCOL.md`, the verifier `shared/evaluate.py`, the rubric `shared/rubric.json`.", "",
         "## Contents", "", "1. Scoring overview", "2. Per case: task, scored checks, excluded checks, reference answer",
         "3. Stage 5 briefing rubric", "4. Judge prompts", "5. Format adapter rules", "6. Planted-error judge validation",
         "7. Equivalent answers (verifier 1.1, 1.2)", "",
         "## 1. Scoring overview", "",
         "| Component | What | How scored | Who scores |", "|---|---|---|---|",
         "| Stages 1, 3, 4 | Structured fields in assessment.json | `shared/evaluate.py`: exact / tolerance / set_equal / null; critical flag | code |",
         "| Stage 2 and packet source IDs | Packet source IDs | Excluded from the main comparison (section 2 of each case) | - |",
         "| Stage 5 (G5, 20 points) | Public briefing (story.md) | 0 / 1 / 2 against the anchors in section 3, x 10 | 2 AI judges, mean |",
         "| Stages 6-7 | Visual plan and infographic | Appendix only (cases 2-4); FLAI via RiskScribe's FLAI-answer mode; not run for cases 5-9 | 2 AI judges |", "",
         "Operators: **exact** = equal, numbers within the tolerance shown, times as instants (any UTC offset, offset "
         "required), ordered lists element-wise, booleans only equal booleans; **set_equal** = same members in any "
         "order, no duplicates; expected **null** = the value must be JSON null (zero or a guess fails). A **critical** "
         "check is one whose failure the case author classes as a factual or safety error.", ""]
    for case in sc.EVENT:
        m = case_meta[case]
        A = json.load(open(os.path.join(sc.CASES, case, "assertions.json")))
        ref = json.load(open(os.path.join(sc.CASES, case, "reference", "assessment.json")))
        kept = [a for a in A if a["id"] not in EXCLUDED]
        L += [f"## 2.{list(sc.EVENT).index(case) + 1} {case}: {m['title']}", "",
              f"**Place:** {m['place']}. **Decision time:** {m['decision_time_utc']}. **Window end:** {m['window_end_utc']}. "
              f"**Clock:** {m.get('time_label', '')}", "", f"**Scenario.** {m['scenario']}", "", f"**Task.** {m['task']}", "",
              f"**Solver inputs.** `task/instruction.md` and, for packet conditions only, `evidence/` "
              f"({len([l for l in open(os.path.join(sc.CASES, case, 'evidence', 'MANIFEST.csv'))]) - 1} files). "
              f"FLAI receives only the instruction and retrieves its own data (frozen event `{sc.EVENT[case]}`).", "",
              f"### Scored checks ({len(kept)})", "",
              "| # | Check id | Stage | Field | Reference value | Operator / tolerance | Critical | Why it matters |",
              "|---|---|---|---|---|---|---|---|"]
        for i, a in enumerate(kept, 1):
            op = a.get("operator", "exact") + (f", ±{a['tolerance']}" if a.get("tolerance") else "")
            L.append(f"| {i} | `{a['id']}` | {a['stage']} | `{a['path']}` | {val(a['expected'])} | {op} | "
                     f"{'**yes**' if a.get('critical') else 'no'} | {why(a['path'])} |")
        ex = [a for a in A if a["id"] in EXCLUDED]
        L += ["", f"### Excluded checks ({len(ex)})", "", "| Check id | Field | Reference value | Critical | Reason for exclusion |", "|---|---|---|---|---|"]
        for a in ex:
            L.append(f"| `{a['id']}` | `{a['path']}` | {val(a['expected'])} | {'yes' if a.get('critical') else 'no'} | {EXCLUDED[a['id']]} |")
        story = open(os.path.join(sc.CASES, case, "reference", "story.md")).read().strip()
        L += ["", f"### Reference answer (curated by {'the case author (Shenglin)' if case in sc.SHENGLIN else 'the FLAI team'}; shown to judges, never to systems)", "",
              f"Reference briefing (`reference/story.md`, {len(story.split())} words):", "",
              "\n".join("> " + l if l else ">" for l in story.splitlines()), "",
              "Reference verification notes (`reference/assessment.json`, stage 3):", ""]
        notes = ref.get("stage3", {}).get("verification_notes") or []
        L += [f"- {n}" for n in (notes if isinstance(notes, list) else [notes])]
        L += ["", "Answer-key notes (`docs/ANSWER_KEY.md`, given to the judges):", "",
              "\n".join("> " + l if l else ">" for l in open(os.path.join(sc.CASES, case, "docs", "ANSWER_KEY.md")).read().strip().splitlines()), ""]
    g5 = sc.G5
    L += ["## 3. Stage 5 briefing rubric (G5, weight 20)", "",
          "Rating 0 / 1 / 2, points = rating x 10, mean of two judges. Anchors written by the FLAI team (the cases "
          "ship anchors only for stages 6-7, which are reused unchanged in `shared/rubric.json`).", "",
          "| Rating | Anchor |", "|---|---|", f"| 2 (full) | {g5['full']} |", f"| 1 (partial) | {g5['partial']} |", f"| 0 (zero) | {g5['zero']} |", "",
          "For FLAI the briefing is its answer; when the answer contains a `story.md` section, only that section is judged.", "",
          "## 4. Judge prompts", "",
          f"Judges: `{fe.JUDGES[0]}` and `{fe.JUDGES[1]}` (chat completions, JSON output, default settings). Neither is a "
          "system under test.", "", "System prompt:", "", "```text", sc.JUDGE_SYS, "```", "",
          "User message (template):", "", "```text",
          "TASK:\n<task/instruction.md>\n\nANSWER KEY:\nreference/assessment.json:\n<file>\n\ndocs/ANSWER_KEY.md:\n<file>\n\n"
          "RUBRIC (stage 5):\n<the G5 item above, as JSON>\n\nARTIFACT:\n<the briefing>", "```", "",
          "## 5. Format adapter rules", "",
          f"Adapter: `{fe.ADAPTER}`, reasoning effort {fe.ADAPTER_EFFORT}. Input: the task, the packet's source-ID list, "
          "the required assertion paths (paths only, no expected values) and the raw answer. System prompt:", "",
          "```text", sc.ADAPTER_RULES, "```", "",
          "## 6. Planted-error judge validation", "",
          "Each reference briefing is judged as written and in four edited copies (made by gpt-5.4-mini, not a judge), "
          "one per error type. A judge catches the error if its rating drops or it names a critical error.", "",
          "| Planted error | Edit instruction |", "|---|---|"]
    L += [f"| {k} | {v} |" for k, v in fe.PLANTS.items()]
    proto = open(os.path.join(ROOT, "shared", "PROTOCOL.md")).read()
    eq = proto[proto.index("### 4b."):proto.index("## 5. Format adapter")].replace("### 4b.", "### 7.1").replace("### 4c.", "### 7.2")
    L += ["", "## 7. Equivalent answers accepted for every system (verifier 1.1 and 1.2, from shared/PROTOCOL.md)", "", eq.strip()]
    sc.write(os.path.join(fe.FIN, "criteria.md"), "\n".join(L) + "\n")
    print("wrote", os.path.join(fe.FIN, "criteria.md"), len(L), "lines")


if __name__ == "__main__":
    main()
