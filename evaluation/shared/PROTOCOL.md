# FLAI evaluation protocol, version 1.0 (27 November 2026)

This protocol defines how a system is scored on the frozen flood-warning cases (Shenglin's `case_2`, `case_3`,
`case_4`, and since 27 Nov 2026 the FLAI team's `case_5`-`case_9` in `cases_new/`). The verifier (`shared/evaluate.py`), the rubric (`shared/rubric.json`) and this file are the
evaluation's official scoring kit. They were written by the FLAI team, because the cases came without one.

## 1. Cases and frozen inputs

Each case is a historical replay at a fixed decision time: an actual NWS product, a benchmark-authored officer
request (`task/instruction.md`), an evidence packet (`evidence/`), a curated reference answer (`reference/`) and
machine-checkable assertions (`assertions.json`).

| Case | Place | Decision time (UTC) | Core difficulty |
|---|---|---|---|
| case_2 | Dallas County, Alabama | 2024-09-14T03:30Z | Flash Flood Warning 0018 issued 14 min earlier; radar rain estimate; SVI no-vehicle and disability with MOEs |
| case_3 | Jefferson and NW Shelby counties, Alabama | 2021-10-07T01:30Z | Warning 0063 updated by a statement; an expired warning 0060 and a superseded initial product as traps |
| case_4 | Selma, Dallas County, Alabama | 2020-03-06T11:00Z | Alabama River Flood Warning; observed vs forecast stage; H-VTEC crest-time decoding; DST in the window |

Solver systems never see `reference/`, `assertions.json`, `evaluation/`, `docs/` or `research/`.

## 2. Submission

A submission is an `assessment.json` (fields defined in each `instruction.md`) plus a `story.md` briefing
(180-350 words). Systems that do not emit `assessment.json` directly (FLAI writes prose) are passed through the
**format adapter** (section 5). The raw output is always kept beside the adapted file.

## 3. Verifier (`shared/evaluate.py`)

```bash
python3 shared/evaluate.py <case_dir> <assessment.json>        # scored set
python3 shared/evaluate.py <case_dir> <assessment.json> --all  # every assertion
```

Each assertion has an id, stage, JSON path, expected value, tolerance, optional operator and a critical flag.

- **exact** (default): numbers pass within `tolerance`; ordered lists element-wise; ISO-8601 times compare as
  instants, so any UTC offset is accepted, but a time without an offset fails; strings must match exactly after
  trimming; booleans only equal booleans (`0` is not `false`); an expected `null` requires JSON `null`, not `0` or
  an empty string.
- **set_equal**: order-free; duplicates fail.
- A path missing from the submission fails.

A **critical failure** is a failed assertion flagged critical: a wrong current/expired status, an invented
quantity (shelter count, safe route, building depth, evacuation count), a stale all-clear, or a misread observation
versus forecast.

Shenglin's reference answers pass every scored check (43/43, 25/25, 41/41). This is the verifier's sanity check.

## 4. Excluded checks (all systems)

| Check | Reason |
|---|---|
| C2_EVIDENCE_USED, C4-S2-sources | List the packet's source IDs; a system that retrieves its own data never receives the IDs |
| C3_S3_CURRENT, C3_S3_EXPIRED, C3_S3_SUPERSEDED | Name products by packet source ID (same reason) |
| C2_REJECTED_LOCAL_SOURCE_IDS | The Dallas County, Texas distractor file exists only in the packet; a retrieving system cannot reject a file it never receives |

These 6 of 115 assertions test reading the packet, not flood reasoning. They are excluded for every system so that
all conditions are scored on the same 109 checks per run (43 + 25 + 41). They are still computed (`--all`) and can
be reported for packet conditions.

### 4b. Equivalent answers (verifier 1.1, all systems)

`EQUIVALENT` and `OPTIONAL_ACTIONS` in `evaluate.py` accept, for every system and the reference:

- `C4-S3-warning_event_id`: a full VTEC event string with the same 4-digit number (e.g. `KBMX.FL.W.0067` for `0067`).
- `C4-S3-future_observations_used`: `false` as equal to `0`.
- `C2_SUPPORTED_ACTIONS`: `follow_official_evacuation_instructions` may be omitted (conditional; no order exists in
  the evidence). All other expected actions are required and no extra actions are allowed.

These rules were added after the runs because the instructions do not fix these formats. Version 1.0 scores are kept
in `results/final/v1_scoring/`.

### 4c. Verifier 1.2 (27 November 2026, cases 5-9)

Added when the FLAI team's cases 5-9 joined Shenglin's three; it does not change any score on cases 2-4.

- `NESTED_OK` (case_9): the instruction lists the SVI fields under an "SVI (county, national file):" heading, and some
  answers put them in a `stage4.SVI` object. A field found one level down is accepted for every system.
- `ALT_SETS` (case_6): the case_6 packet omits an in-effect areal Flood Warning (KHUN.FA.W.0003, Indian Creek, Madison
  County). `warnings_in_effect_in_madison_county` with or without it is accepted for every system.
- Cases 5-9 exclude no check: none of their assertions scores packet source IDs.

## 5. Format adapter

`gpt-5.4-mini` (reasoning effort medium) converts a raw answer into `assessment.json`. It is a format adapter, not
a solver or grader. The full rules are in `criteria.md`. In short:

- It fills a field only with a value the answer states, and uses `null` otherwise.
- It never computes, converts or adds facts.
- It carries the answer's claims over, right or wrong.
- It may reformat: stated times to ISO UTC, words to the task's enum spelling, identifiers to the task's format.
- It may copy case setup from the task: case_id, the canonical place, decision time and window.

Every condition goes through the same adapter, including systems that wrote `assessment.json` themselves, so all
are scored on the same footing. The adapter's notes are saved per run.

## 6. Briefing score (stage 5, rubric item G5)

- **Judges:** two AI judges that are not systems under test: `gpt-5-mini` and `gpt-4.1`. Neither is gpt-4o.
- **Inputs:** each judge gets the task, the answer key (`reference/assessment.json` and `docs/ANSWER_KEY.md`), the
  G5 anchors and the briefing.
- **Score:** each judge returns a rating of 0, 1 or 2 with a rationale. G5 points = rating × 10, averaged over the
  two judges.
- **Which text is judged:** FLAI's briefing is its answer; when the answer contains a `story.md` section, only that
  section is judged (format-only extraction).
- **Agreement:** reported as quadratic-weighted Cohen's kappa.
- **Validation:** each judge rates Shenglin's three reference briefings and four planted-error copies of each
  (stale all-clear, wrong number, invented shelter/route, percentile as percent of people). A planted error is
  caught if the rating drops or a critical error is named.

## 7. Infographic stages (6-7)

V6a-V7c (`rubric.json`) apply only to systems that produce `visual_plan.json`, `claims.json` and a PNG. FLAI
produces no infographic: RiskScribe takes a request sentence, not FLAI's answer. So stages 6-7 are reported in an
appendix and marked not applicable for FLAI. They are not part of the main comparison.

## 8. Statistics

- **Unit of analysis:** one case × one run.
- **Check score:** passed / scored checks pooled over the three cases per run. Reported as mean ± SD over runs and
  a 95% percentile bootstrap CI (10,000 resamples of case × run units).
- **Critical failures:** per run.
- **Paired comparison:** FLAI (gpt-5.5 answer) against every other condition, using an exact two-sided McNemar test
  on discordant check outcomes paired by case × run × check.
- **Cost:** list prices (developers.openai.com/api/docs/pricing, checked 27 Nov 2026) × logged tokens. FLAI's gpt-4o
  helper calls are a fixed estimate of $0.03 per run.

## 9. Limitations

- Only 2 runs per condition on 3 cases; the bootstrap CI reflects this.
- Briefings are scored only by AI judges, with no human review.
- The answer key is one curated reference; alternative accurate answers rely on the judges' tolerance.
- Packet conditions receive curated evidence; FLAI retrieves its own. This is the comparison of interest, not a flaw.
