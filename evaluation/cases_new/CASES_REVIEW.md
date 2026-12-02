# New cases 5-9: review sheet (for Margulan's approval, 27 Nov 2026)

Status: run on 27 Nov 2026 (stages 1-5; results in `results/final/results.md` Part B). Nothing is pushed.

| Case | Place | Decision time | Real event | What it tests | Traps | Checks | Critical |
|---|---|---|---|---|---|---|---|
| case_5 | Gulf Shores and Foley, SE Baldwin County | 2020-09-16 17:00Z (noon CDT) | Hurricane Sally: MOB Flash Flood Emergency FF.W.0032, damage threat CATASTROPHIC, to 22:30Z | Keep a legitimate CATASTROPHIC emergency; overlapping warnings; observed vs expected rain; average rate from "5-10 in in 8 h" | Newest product (16:48Z) is the 0031 extension tagged CONSIDERABLE (must not downgrade); expired emergency 0028 (ended 12:00Z); in-effect 0033 for north Baldwin only; "up to 20 in" has no lower bound (null) | 37 | 14 |
| case_6 | Huntsville, Madison County | 2024-05-09 14:30Z (9:30 a.m. CDT) | HUN urban flash flooding: FF.W.0004 extended at 14:03Z to 17:00Z; FF.W.0007 for south Madison | Stale all-clear; extended warning; latest-product values | 0002 CANcelled at 06:53Z ("no longer expected to pose a threat"); 0004's original end 14:15Z is before the cutoff (but extended); additional rain stated only in the original (latest = null); no damage tag (null) | 36 | 12 |
| case_7 | Demopolis, Marengo County (Tombigbee at Demopolis L&D, DLDA1) | 2019-03-06 16:00Z (10 a.m. CST) | BMX FL.W.0016, four days after the 2 Mar crest; falling | Observed vs forecast on the falling limb; category change; H-VTEC crest (past) vs fall-below target; DST inside the window | Previous statement said moderate, latest says minor; 4-day-old crest statement (82.8 ft, 84/88 ft impacts); no forecast crest (null); crest stage never stated (null); 77 ft impact is conditional and not reached; stage is not depth | 41 | 14 |
| case_8 (control) | Tuscaloosa, Tuscaloosa County | 2025-04-06 13:45Z (8:45 a.m. CDT) | BMX FF.W.0009 cancelled at 13:27Z and replaced by Flood Advisory FA.Y.0029; FA.Y.0025 and Flood Watch FA.A.0003 still in effect | Right answer is "no warning in effect", but not "no alert" | Cancelled warning's own end (14:45Z) is after the cutoff; FF.W.0010 in effect but only for Jefferson/Shelby/St. Clair; over-correction to an all-clear | 31 | 12 |
| case_9 | Mobile County | 2023-06-19 18:45Z (1:45 p.m. CDT) | MOB FF.W.0025 for SW Mobile/SW Baldwin, CONSIDERABLE, to 20:30Z; CDC/ATSDR SVI 2022 national county record | Warning status plus SVI counts, MOE, 90% CIs, national percentiles, denominators | Superseded initial rainfall (1-4 in, no tag) vs latest (3-6 in, CONSIDERABLE); Alabama-ranked SVI file in the packet (e.g. disability 0.0758 state vs 0.3159 national); percentile as percent; county SVI is not a warned-area count (null) | 40 | 13 |

Total: 185 checks, 65 critical. Every case ships `task/instruction.md`, `evidence/raw` (original bytes from the IEM nwstext API,
issued at or before the decision time), `evidence/data` extracts, `evidence/MANIFEST.csv` with source IDs and URLs,
`evidence/SHA256SUMS`, `reference/assessment.json`, `reference/story.md` (271-298 words), `assertions.json`,
`docs/ANSWER_KEY.md`, `docs/CASE_SPEC.md` and `build_case.py`.

## How the references were checked

- `python3 cases_new/case_N/build_case.py` parses every reference number from the bulletin text (VTEC/H-VTEC strings,
  "Between X and Y inches", tags, stages, UGC codes, polygons), writes all files, and then checks: the reference passes
  100% with `shared/evaluate.py`; each planted wrong answer (e.g. CONSIDERABLE for case_5, `in_effect` for case_8,
  state percentile for case_9) fails at least one critical check; the instruction names every asserted field; the
  story is 180-350 words; 25-45 checks. All five pass. Rebuilding needs no network (raw files are frozen).
- `python3 shared/evaluate.py cases_new/case_N cases_new/case_N/reference/assessment.json` gives 37/37, 36/36, 41/41,
  31/31 and 40/40 with no critical failures. `shasum -c SHA256SUMS` passes for all five.
- No assertion checks packet source IDs (`stage2.evidence_used` is requested but not scored), so the EXCLUDED list
  in `evaluate.py` needs no additions.

## Event choices (from IEM VTEC listings)

- case_5: as suggested. At noon CDT two warnings cover Gulf Shores; the newer product is the lower-tagged one, which is the realistic downgrade trap.
- case_6: 9 May 2024 instead of a generic Madison event: it has both a CANcelled overnight warning and an extension whose first end time has passed.
- case_7: Tombigbee at Demopolis (DLDA1). Its Feb-Mar 2019 flood gives a clean falling limb with a category change and DST in the window. Black Warrior and Tennessee River gauges were not needed.
- case_8: Tuscaloosa, 6 Apr 2025: a clear case from the IEM listings where a Flash Flood Warning is cancelled and replaced by a Flood Advisory minutes before a plausible briefing time, with a watch still on.
- case_9: Mobile, 19 Jun 2023, cutoff set before warning 0026 (19:05Z, later a Flash Flood Emergency) so the case stays focused on SVI rather than repeating case_5.

## Doubts for you to decide

1. **Reference visuals (added).** `python3 cases_new/build_visuals.py` writes claims.json, visual_plan.json, infographic.svg/png (1080x1350, text >= 28 px, labelled status banners and patterned/marked bars so colour is not the only cue, historical-replay line), alt_text.txt, run_metadata.json and the shared V6/V7 rubrics (evaluation/). All five pass 28/28 checks in `shared/visual_checks.py`; Chromium measures no clipped or overlapping text.
2. **New enums.** `primary_protective_action`, `most_severe_active_short_fuse_product` and the `*_report_source` values are new controlled vocabularies. They are stated in the instructions, but the format adapter will need to map FLAI's prose onto them.
3. **Event-ID format.** IDs use the full VTEC form (`KMOB.FF.W.0032`), stated in each instruction. `evaluate.py`'s EQUIVALENT rule (a bare `0032` vs the full form) is only defined for C4; should it be extended to these cases?
4. **Hints in field names (done).** Renamed to `warning_0033_includes_gulf_shores_and_foley` (case_5) and `overnight_cancellation_still_current` (case_6) before the run.
5. **case_9 extract (done).** The ranking-universe column is gone; rows are labelled by source file only.
6. **case_7 crest stage.** No product states the crest stage (only the H-VTEC crest time, 2 Mar 12:30Z), so `crest_stage_ft` is null. E1 says "late Sunday morning" while its coded fall-below time is 9 a.m. CDT; I kept both as stated.
7. **Authored windows.** Each window ends at a product's scheduled end (governing warning, latest advisory, or the river warning end); these are design choices, like case_2-4.
8. **Town coordinates.** case_5 and case_6 use rounded town-centre coordinates only to confirm polygon membership in the answer key; the expected sets also match the products' location lists.
9. **Omitted context.** case_5 leaves out NHC advisories and the Hurricane Local Statement (wind/surge out of scope).
10. **Found in the run.** The case_6 packet omits the NWS Huntsville Flood Warning products, one of which (areal Flood Warning KHUN.FA.W.0003, Indian Creek) was in effect; FLAI found it. Verifier 1.2 accepts the warning set with or without it. case_9's "SVI (...):" heading made some answers nest the SVI fields; verifier 1.2 accepts that too.
