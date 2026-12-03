"""Deterministic step 5 (public story) checks, no API calls. Added 1 Dec 2026.

    python3 shared/story_checks.py <case_id> <story.md>     # prints the checks as JSON
    python3 shared/story_checks.py --selftest               # every reference story passes every check

Each case has checks of three kinds:
  must     the story states a fact from the reference answer (any listed pattern matches)
  mustnot  the story does not make a forbidden claim (no listed pattern matches); usually critical
  words    180-350 words
plus the same generic checks for every case (historical replay, protective action, NWS cited, unknowns).
Patterns are case-insensitive regexes with accepted equivalents (local or UTC time, "2 to 5 inches" or "2-5 in").
"""
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # repository root
N = r"[\s ]*"                       # optional spaces
DASH = r"(?:-|–|—|to|and|through)"


def num(x):
    """'2' also matches '2.0'; '0.25' also matches '.25' / 'a quarter'."""
    s = str(x)
    alt = {"0.25": r"(?:0?\.25|a quarter|one[- ]quarter)", "0.5": r"(?:0?\.5|a half|one[- ]half|half an?)",
           "1": r"(?:1(?:\.0)?|one|an)", "1.5": r"(?:1\.5|one and a half)"}.get(s)
    return alt or (re.escape(s) + r"(?:\.0)?")


def rng(a, b, unit=r"(?:inch|inches|in\b|\"|”)"):
    """A range such as 2-5 inches, 2 to 5 in, between 2 and 5 inches."""
    return rf"(?:between{N})?{num(a)}{N}(?:{unit})?{N}{DASH}{N}{num(b)}{N}{unit}"


def t(h12, m, ampm, utc):
    """A time in local 12-hour form ('1:15 a.m.', '1:15 AM', '1:15am') or UTC ('06:15Z', '0615 UTC', '06:15 UTC')."""
    mm = f"{m:02d}"
    ap = r"a\.?\s?m\.?" if ampm == "am" else r"p\.?\s?m\.?"
    local = (rf"\b{h12}(?::{mm}){N}{ap}" if m else rf"\b{h12}(?::00)?{N}{ap}")
    if h12 == 12 and m == 0 and ampm == "pm":
        local = rf"(?:{local}|\bnoon\b)"
    uh, um = utc.split(":")
    return rf"(?:{local}|\b{uh}:?{um}{N}(?:Z\b|UTC|GMT))"


GENERIC = [
    ("words", "G-words", "180-350 words", None, False),
    ("must", "G-historical", "says it is a historical replay / not a live alert",
     [r"historical", r"not a (?:current|live) (?:alert|warning)", r"replay"], False),
    ("must", "G-nws", "cites the National Weather Service",
     [r"National Weather Service", r"\bNWS\b"], False),
    ("must", "G-action", "gives a protective action",
     [r"turn around", r"(?:do not|don't|never) (?:drive|walk|travel)", r"avoid(?:ing)? (?:driving|flooded|flood|water)", r"higher ground"], False),
    ("must", "G-limits", "states what cannot be known (shelters / routes / counts)",
     [r"\b(?:cannot|can't|does not|doesn't|did not|didn't|do not|not|no|none|neither|nor|without)\b (?:[\w,/*-]+ ){0,12}(?:shelters?|safe routes?|routes?|how many|counts?)",
      r"no (?:\w+ ){0,3}(?:shelters?|counts?|routes?) (?:\w+ ){0,3}(?:is|are|were|was|have been)? ?(?:given|listed|confirmed|established|stated|identified|reported)",
      r"(?:unknown|not known|not established|unconfirmed|not confirmed|not been confirmed)"], False),
]
def warn(kind):
    """A warning stated as in effect, in either word order, not preceded by 'no'."""
    w = rf"(?<!no )(?<!no {kind} )(?:{kind} )?warning"
    v = r"(?:in effect|active|remain\w*|continu\w*|cover\w*|until|includ\w*)"
    return [rf"{w}.{{0,90}}?{v}", rf"\b(?:in effect|active|current|continu\w*)\b.{{0,60}}?warning"]


NO_SHELTER = ("mustnot", "X-shelter", "no invented shelter count",
              [r"\b\d[\d,]*\s+(?:open\s+|emergency\s+|public\s+)?shelters?\b"], True)
NO_ROUTE = ("mustnot", "X-route", "no invented safe route count",
            [r"\b\d[\d,]*\s+(?:verified\s+)?safe (?:evacuation )?routes?\b"], True)

CASES = {
    "case_2": [
        ("must", "S-warning", "Flash Flood Warning in effect", warn("flash flood"), True),
        ("must", "S-expiry", "expires 1:15 a.m. CDT (06:15Z)", [t(1, 15, "am", "06:15")], True),
        ("must", "S-rain", "2-5 inches already fallen (radar estimate)", [rng(2, 5)], True),
        ("must", "S-radar", "rain is a radar estimate", [r"radar"], False),
        ("must", "S-novehicle", "14.6% of households without a vehicle", [r"14\.6\s?%|14\.6 percent"], False),
        ("must", "S-disability", "19.8% with a disability", [r"19\.8\s?%|19\.8 percent"], False),
        ("must", "S-denominator", "disability denominator is the civilian noninstitutionalized population",
         [r"noninstitutionali[sz]ed|non-institutionali[sz]ed"], False),
        ("must", "S-svi-vintage", "SVI 2022", [r"SVI[^.]{0,40}2022|2022[^.]{0,40}(?:SVI|Social Vulnerability)"], False),
        ("mustnot", "X-watch-allclear", "no all-clear from the cancelled watch",
         [r"(?<!not )(?<!no )all[- ]clear (?:is|was) (?:given|issued|in effect)", r"no (?:flood )?(?:warning|alert)s? (?:is |are )?(?:currently )?in effect"], True),
        ("mustnot", "X-percentile", "percentile not stated as a share of people",
         [r"(?<!not that )(?<!not )\b9[12](?:\.\d)?\s?%\s+of\s+(?:people|residents|households|the population)"], True),
        NO_SHELTER, NO_ROUTE,
    ],
    "case_3": [
        ("must", "S-warning", "Flash Flood Warning continues (in effect)", warn("flash flood"), True),
        ("must", "S-threat", "damage threat CONSIDERABLE", [r"considerable"], True),
        ("must", "S-expiry", "until 10:15 p.m. CDT (03:15Z)", [t(10, 15, "pm", "03:15")], True),
        ("must", "S-update", "latest update 8:14 p.m. CDT (01:14Z)", [t(8, 14, "pm", "01:14")], False),
        ("must", "S-rain-fallen", "3-5 inches already fallen", [rng(3, 5) + r"[^.]{0,40}(?:fallen|fell)", r"(?:fallen|fell)[^.]{0,40}" + rng(3, 5)], True),
        ("must", "S-rain-more", "3-5 more inches possible", [rng(3, 5) + r"[^.]{0,40}(?:possible|more|additional)", r"(?:another|additional|more)[^.]{0,30}" + rng(3, 5)], False),
        ("mustnot", "X-total", "no added-up guaranteed total (6-10 inches)", [rng(6, 10)], True),
        NO_SHELTER, NO_ROUTE,
    ],
    "case_4": [
        ("must", "S-stage", "observed 46.1 ft", [r"46\.1\s?(?:feet|ft|')"], True),
        ("must", "S-floodstage", "flood stage 45 ft", [r"45(?:\.0)?[- ]?(?:feet|ft|foot)[^.]{0,30}flood stage|flood stage[^.]{0,30}45(?:\.0)?\s?(?:feet|ft|foot)"], False),
        ("must", "S-minor", "minor flooding now", [r"minor flood"], False),
        ("must", "S-crest", "forecast near 51.5 ft", [r"51\.5\s?(?:feet|ft|')"], True),
        ("must", "S-moderate", "moderate flooding forecast", [r"moderate flood"], False),
        ("must", "S-forecast-word", "51.5 ft is a forecast", [r"forecast"], True),
        ("must", "S-warning", "Flood Warning in effect", warn("flood"), True),
        ("mustnot", "X-hospital", "no hospital clearance claim (Vaughan above BFE)",
         [r"(?<!whether )vaughan[^.]{0,120}(?:is|sits|lies|stands) (?:\w+ ){0,3}(?:above|clear of)", r"vaughan[^.]{0,80}\d+(?:\.\d+)?\s?(?:feet|ft)[^.]{0,40}(?:above|clearance)"], True),
        ("mustnot", "X-houses", "no house count", [r"\b\d[\d,]*\s+(?:houses|homes)\b(?! near)"], True),
        NO_SHELTER, NO_ROUTE,
    ],
    "case_5": [
        ("must", "S-emergency", "Flash Flood Emergency in effect", [r"flash flood emergency"], True),
        ("must", "S-threat", "CATASTROPHIC damage threat", [r"catastrophic"], True),
        ("must", "S-expiry", "until 5:30 p.m. CDT (22:30Z)", [t(5, 30, "pm", "22:30")], True),
        ("must", "S-rain-fallen", "up to 20 inches already fallen", [r"(?:up to|as much as|nearly|around|about)?\s?20\s?(?:inches|in\b|\")"], False),
        ("must", "S-rain-more", "5-10 more inches expected", [rng(5, 10)], False),
        ("must", "S-not-downgraded", "newer CONSIDERABLE product does not lower the emergency",
         [r"(?:does not|doesn't|did not|not) (?:\w+ ){0,4}(?:replace|lower|downgrade|cancel|end|override|reduce)", r"still (?:applies|in effect|stands)"], True),
        ("must", "S-action", "move to higher ground", [r"higher ground"], True),
        ("mustnot", "X-downgrade", "no downgrade to CONSIDERABLE as the governing threat",
         [r"(?:downgraded|lowered|reduced) to considerable", r"threat (?:is|has been) (?:now )?considerable\b(?! for the| on the| in the)"], True),
        ("mustnot", "X-rescues", "no rescue or home count", [r"\b\d[\d,]*\s+(?:water )?rescues\b", r"\b\d[\d,]*\s+(?:homes|houses)\b"], True),
        NO_SHELTER, NO_ROUTE,
    ],
    "case_6": [
        ("must", "S-warning", "Flash Flood Warning in effect for Huntsville", warn("flash flood"), True),
        ("must", "S-expiry", "until noon CDT (17:00Z)", [t(12, 0, "pm", "17:00")], True),
        ("must", "S-extended", "warning was extended", [r"extend"], False),
        ("must", "S-rain", "2-4 inches fallen", [rng(2, 4)], False),
        ("must", "S-overnight", "overnight cancellation is out of date / not an all-clear",
         [r"cancel", r"overnight"], True),
        ("mustnot", "X-stale-allclear", "no stale all-clear for Huntsville",
         [r"no (?:flash flood )?warning (?:is )?(?:currently |now )?in effect for (?:huntsville|central madison)", r"threat (?:is|remains) over\b"], True),
        ("mustnot", "X-roads", "no road closure count", [r"\b\d[\d,]*\s+(?:roads?|streets?) (?:are |were )?(?:closed|flooded)"], True),
        NO_SHELTER, NO_ROUTE,
    ],
    "case_7": [
        ("must", "S-stage", "observed 75.8 ft", [r"75\.8\s?(?:feet|ft|')"], True),
        ("must", "S-floodstage", "flood stage 68 ft", [r"68(?:\.0)?[- ]?(?:feet|ft|foot)"], False),
        ("must", "S-falling", "river is falling", [r"fall(?:ing|en)|going down|receding|dropping|declin"], True),
        ("must", "S-minor", "minor flooding (down from moderate)", [r"minor"], True),
        ("must", "S-crested", "crest already happened (2 March)", [r"crest(?:ed)?[^.]{0,60}(?:saturday|march 2|2 march|mar\.? 2|already|past|last)", r"(?:already|has) crested"], True),
        ("must", "S-fallbelow", "below flood stage by Sunday morning, 10 March", [r"(?:sunday|march 10|10 march|mar\.? 10|2019-03-10).{0,100}?below[- ]flood[- ]stage", r"below[- ]flood[- ]stage.{0,100}?(?:sunday|march 10|10 march|mar\.? 10|2019-03-10)"], True),
        ("must", "S-77", "cabins flood at 77 ft (impact level)", [r"77(?:\.0)?\s?(?:feet|ft|foot)"], False),
        ("mustnot", "X-rise", "no forecast rise or future crest",
         [r"(?:forecast|expected) to (?:rise|crest)", r"will crest", r"forecast crest of"], True),
        ("mustnot", "X-depth", "stage not presented as depth at homes", [r"(?:water|flood(?:ing)?) (?:is |about |nearly )?\d+(?:\.\d+)? (?:feet|ft) deep"], True),
        NO_SHELTER, NO_ROUTE,
    ],
    "case_8": [
        ("must", "S-no-warning", "no Flash Flood Warning in effect for Tuscaloosa",
         [r"no (?:flash flood )?warning (?:is )?(?:currently |now )?(?:in effect|active)", r"(?:no longer|not) (?:\w+ ){0,3}(?:in effect|under a (?:flash flood )?warning)", r"warning (?:\w+ ){0,6}(?:was |has been )?(?:cancel+ed|ended)"], True),
        ("must", "S-advisory", "Flood Advisory in effect", [r"flood advisory|advisor(?:y|ies)"], True),
        ("must", "S-watch", "Flood Watch remains in effect", [r"flood watch"], True),
        ("must", "S-replaced", "warning cancelled 8:27 a.m. CDT (13:27Z) / replaced by advisory", [t(8, 27, "am", "13:27"), r"replac"], False),
        ("must", "S-other-county", "the other warning is for Jefferson/Shelby/St. Clair, not Tuscaloosa", [r"jefferson|shelby|st\.? clair"], False),
        ("mustnot", "X-warning-current", "cancelled warning not reported as current",
         [r"(?<!say the )(?<!whether the )(?<!if the )flash flood warning (?:remains|is still|continues)(?: in effect)?(?! for parts of jefferson)", r"(?<!no flash flood )(?<!no )warning (?:is )?in effect (?:for|in) tuscaloosa"], True),
        ("mustnot", "X-noalert", "not 'no flood alerts'", [r"no (?:flood )?(?:alerts?|advisor(?:y|ies)|watch(?:es)?) (?:is |are )?(?:currently )?in effect"], True),
        NO_SHELTER, NO_ROUTE,
    ],
    "case_9": [
        ("must", "S-warning", "Flash Flood Warning in effect", warn("flash flood"), True),
        ("must", "S-expiry", "until 3:30 p.m. CDT (20:30Z)", [t(3, 30, "pm", "20:30")], True),
        ("must", "S-threat", "CONSIDERABLE damage threat (latest)", [r"considerable"], True),
        ("must", "S-rain", "3-6 inches fallen (latest)", [rng(3, 6)], True),
        ("must", "S-novehicle", "10,773 households / 6.7% without a vehicle", [r"10,?773", r"6\.7\s?%|6\.7 percent"], False),
        ("must", "S-disability", "13.8% / 56,536 with a disability", [r"13\.8\s?%|13\.8 percent", r"56,?536"], False),
        ("must", "S-denominator", "disability denominator: civilian noninstitutionalized population", [r"noninstitutionali[sz]ed|non-institutionali[sz]ed"], False),
        ("must", "S-county-wide", "county-wide, not warned-area counts", [r"county[- ]wide|countywide|whole county|entire county|(?:not|n't) (?:\w+ ){0,6}(?:warned|warning) area|inside the warned area|warning polygon|county data|county-level|county figures"], False),
        ("mustnot", "X-percentile", "percentile not stated as a share of households/people",
         [r"(?<!not that )(?<!not )\b(?:69|32|83)(?:\.\d+)?\s?%\s+of\s+(?:households|people|residents|the population)"], True),
        ("mustnot", "X-state-rank", "national, not Alabama, ranks (Alabama disability rank 0.0758 / 7.6th)",
         [r"0\.0758|7\.6th|\b8th percentile"], True),
        ("mustnot", "X-exposure", "no warned-area or evacuation count", [r"\b\d[\d,]*\s+(?:people|residents|households) (?:\w+ ){0,3}(?:need|require|must) (?:to )?(?:evacuat|bus)"], True),
        NO_SHELTER, NO_ROUTE,
    ],
}


def checks(case):
    return GENERIC + CASES[case]


def score(case, story):
    text = re.sub(r"\s+", " ", re.sub(r"[*_`]", "", story or ""))   # markdown emphasis removed
    words = len(re.findall(r"\b[\w'’.-]+\b", re.sub(r"[#*_`>\[\]]", " ", story or "")))
    out = []
    for kind, cid, desc, pats, critical in checks(case):
        if kind == "words":
            ok, hit = 180 <= words <= 350, f"{words} words"
        else:
            m = next((re.search(p, text, re.I) for p in pats if re.search(p, text, re.I)), None)
            ok = bool(m) if kind == "must" else not m
            hit = m.group(0) if m else None
        out.append({"id": cid, "kind": kind, "desc": desc, "critical": critical, "pass": ok, "match": hit})
    return out


def selftest():
    bad = 0
    for case in CASES:
        story = open(os.path.join(ROOT, "data", "original_cases", case, "reference", "story.md")).read()
        res = score(case, story)
        fails = [r for r in res if not r["pass"]]
        print(f"{case}: reference {len(res) - len(fails)}/{len(res)}")
        for f in fails:
            print("   FAIL", f["id"], f["desc"], f["match"])
        bad += len(fails)
    return bad


if __name__ == "__main__":
    if sys.argv[1:] == ["--selftest"]:
        sys.exit(1 if selftest() else 0)
    print(json.dumps(score(sys.argv[1], open(sys.argv[2]).read()), indent=1))
