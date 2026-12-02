# FLAI on eight cases: meeting brief (27 Nov 2026, verifier 1.2)

Your three cases (2-4) plus five new cases we wrote (5-9, `cases_new/`): Sally Flash Flood Emergency at Gulf Shores,
Huntsville after an overnight cancellation, the falling Tombigbee at Demopolis, a Tuscaloosa "no warning" control,
and Mobile County with SVI. Same conditions, models, adapter, verifier and judges as before; 2 runs each.

## Key findings (all 8 cases)

1. **FLAI (gpt-5.5) passes 96.4% of 294 checks with 0 critical failures**; gpt-5.5 + packet 99.8%; gpt-5.5 question
   only 38.1% with 35.5 critical failures per run.
2. **Your cases: FLAI = packet (100% vs 100%). Our cases: FLAI behind (94.3% vs 99.7%, p = 1.1e-5)**, all
   non-critical. Most misses need details from an earlier product of the same warning (original end time, first
   issuance's rain, previous statement's fall-below time); FLAI keeps only each warning's latest product.
3. **No trap caught FLAI**: no emergency downgrade, no stale all-clear, no false rise on a falling river, correct
   "no warning in effect", national not state SVI ranks. Briefings 20/20 on all five new cases.
4. **FLAI (gpt-5.5) still beats the cheap/mid models given the packet** over 8 cases (gpt-5.4-nano p < 0.001,
   gpt-5.4-mini p = 0.048, gpt-4.1-mini p = 0.040; gpt-4o n.s.) and trails gpt-5.4 + packet (99.0%, p = 0.006).
5. **New-case run cost $19.29** (cap $23). Stages 6-7 not run for cases 5-9.

| System | Your cases 2-4 | Our cases 5-9 | All 8 | Critical / run (all 8) | Briefing (all 8, of 20) |
|---|---|---|---|---|---|
| **FLAI (answer gpt-5.5)** | **100.0** | **94.3** | **96.4** | **0.0** | 18.4 |
| FLAI (answer gpt-5.4-mini) | 79.4 | 76.2 | 77.4 | 10.5 | 13.4 |
| gpt-5.5 + packet | 100.0 | 99.7 | 99.8 | 0.0 | 20.0 |
| gpt-5.4 + packet | 99.5 | 98.6 | 99.0 | 0.5 | 19.1 |
| gpt-4o + packet | 92.7 | 96.8 | 95.2 | 1.0 | 15.3 |
| gpt-5.4-mini + packet | 95.9 | 92.4 | 93.7 | 2.5 | 17.2 |
| gpt-4.1-mini + packet | 95.0 | 93.0 | 93.7 | 3.5 | 15.6 |
| gpt-5.4-nano + packet | 85.8 | 89.7 | 88.3 | 5.5 | 15.0 |
| gpt-5.5, question only | 43.6 | 34.9 | 38.1 | 35.5 | 3.1 |

Caveat: cases 5-9 were written by the FLAI team, so they are not independent of the system under test; your three
remain the independent set. One FLAI fix was made before the new runs (a parser crash on "up to X inches of rain have
fallen"). Verifier 1.2 adds two rules for every system (nested SVI fields in case_9; an areal Flood Warning our case_6
packet omitted). Details: `results.md` (Part B), `criteria.md`, `shared/PROTOCOL.md` 4c.

---

## Earlier brief on your three cases (unchanged)

### Key findings

1. **FLAI matches a frontier model reading the curated packet.** FLAI receives only the question, retrieves its own
   data, and uses gpt-5.5 to write the answer. It passes **100.0%** of the scored checks with **0 critical
   failures**. GPT-5.5 given your evidence packet also passes 100.0%, with no check where the two differ.
2. **Retrieval is where FLAI adds most.** The same model with the question only passes 43.6% and has 15 critical
   failures per run.
3. **FLAI with gpt-5.5 beats cheaper models even when they get the packet** (exact McNemar, unadjusted):
   - gpt-5.4-mini + packet: 95.9% (p = 0.004)
   - gpt-4.1-mini + packet: 95.0% (p = 0.001)
   - gpt-4o + packet: 92.7% (p < 0.0001)
   - gpt-5.4-nano + packet: 85.8% (p < 0.0001)
4. **FLAI needs a strong answer model.** With gpt-5.4-mini writing the answer, FLAI drops to 79.4%.
5. **The briefing gap is one case.** FLAI's briefing scores 15.8 / 20 against 20 / 20 for the packet run. The whole
   gap is Selma, where FLAI quoted bridge and hospital elevations from its own database. It also said clearance
   cannot be determined, but the task only allows packet evidence.

### Main table (2 runs × 3 cases; 109 scored checks per run)

| System | Checks % (95% CI) | Critical / run | Briefing (of 20) | Cost / case |
|---|---|---|---|---|
| **FLAI (answer gpt-5.5)** | **100.0** (100.0–100.0) | **0.0** | 15.8 | $0.53 |
| FLAI (answer gpt-5.4-mini) | 79.4 (69.4–90.2) | 4.5 | 12.5 | $0.07 |
| gpt-5.5 + packet | 100.0 (100.0–100.0) | 0.0 | 20.0 | $0.44 |
| gpt-5.4 + packet | 99.5 (98.4–100.0) | 0.0 | 19.2 | $0.21 |
| gpt-5.4-mini + packet | 95.9 (92.9–98.3) | 0.5 | 17.5 | $0.05 |
| gpt-4.1-mini + packet | 95.0 (90.2–98.0) | 1.5 | 16.7 | $0.03 |
| gpt-4o + packet | 92.7 (87.0–96.6) | 0.5 | 15.8 | $0.13 |
| gpt-5.4-nano + packet | 85.8 (78.4–90.6) | 2.5 | 13.3 | $0.02 |
| Best question-only (gpt-5.5) | 43.6 (38.6–51.1) | 15.0 | 2.5 | $0.22 |

### What changed in FLAI for this evaluation (branch shenglin-cases, not pushed)

- **Warning bulletins:** FLAI now fetches flash flood warnings and statements and flood warnings and statements from
  the IEM archive, with the same cutoff as your packets. All 12 of your raw bulletins match our fetch.
- **Warning decoding:** FLAI decodes warnings (VTEC, H-VTEC crest time, tags, rainfall wording, river stage) and labels
  each one current, superseded or ended, with minutes remaining.
- **SVI:** counts, margins of error and national county ranks for no-vehicle households and disability. A filter bug
  that hid them is fixed.
- **Geography:** an area named as parts of several counties is now geocoded to every county. Before, case 3 only
  looked at Shelby County.
- **Answer rules:**
  - no site clearance from a nearby flood elevation
  - fill every requested field
  - bare event numbers, plain flood categories
- **Guidance:** standard NWS/CDC safety and evacuation guidance is added to FLAI's context.
- **Answer model:** gpt-5.5 replaces gpt-4o.

### Our scoring kit (`shared/`)

- **`evaluate.py`** checks each answer against your `assertions.json` (exact match, tolerance, set equality, null).
  Your references pass 109/109.
- **Excluded checks:** 6 of your 115 assertions are dropped for all systems: the packet source-ID lists and the Texas
  distractor rejection. A retrieving system never sees the packet.
- **Equivalent answers (verifier 1.1), for all systems:** a full VTEC event string with the same number counts for
  `warning_event_id`; `false` counts as `0` for `future_observations_used`; and "follow official evacuation
  instructions" is optional in Dallas, since no evacuation order exists in the evidence.
- **Rubric:** our G1–G5 anchors plus your V6/V7 anchors.
- **Briefing judges:** gpt-5-mini and gpt-4.1, neither a system under test.

### Limitations

- **Judge noise:** κ = 0.72 between the two judges. gpt-4.1 missed 3 of 12 planted errors, including two stale
  all-clears. A single judge would be unreliable.
- **AI-only scoring:** no human review of briefings yet.
- **Packet vs retrieval:** packet runs are an upper bound with curated evidence. The "use only evidence/" rule
  penalises FLAI for its own valid data.
- **Infographic gap:** RiskScribe cannot take FLAI's answer, so stages 6–7 are not applicable to FLAI. A
  packet-model appendix is in `results.md`.
- **Small sample:** 3 cases × 2 runs.
- **Ceiling and post-hoc rules:** FLAI (gpt-5.5) and gpt-5.5 + packet both reach 100% under verifier 1.1, so the code
  checks can no longer separate the top systems; the briefing scores and harder cases must. The three equivalence
  rules were set after seeing the results. They apply to every system, and the version 1.0 scores are kept in
  `v1_scoring/`.
- **Cost correction:** earlier spend was under-reported because the scripts used old prices. The true project total
  is about $33.5, including $10.41 for this evaluation from exact tokens.

### Questions for you

1. **Case 1:** your numbering starts at case 2. Is there a case 1, and can we have it?
2. **Missing advisories:** two Flood Advisories were in effect at the decision times but are not in the packets:
   FA.Y.0120 for Dallas, until 03:45Z, and FA.Y.0191 for Jefferson, until 02:45Z. Was leaving them out deliberate?
3. **Format checks:** we now accept `false` for `future_observations_used`, the full VTEC string for
   `warning_event_id`, and treat "follow official evacuation instructions" as optional in Dallas. Every strong system
   tripped on these before. Do you agree, or would you rather tighten the instructions?
4. **Excluded checks:** do you agree with excluding the source-ID and Texas-distractor checks for systems that
   retrieve their own data?
5. **More cases:** can you author more? Coastal surge, a dry control, and a multi-county river event would test
   retrieval harder.
