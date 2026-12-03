"""Step 5 code checks for the cases added 3 Dec 2026 (cases 10-21); same form as shared/story_checks.py.
Each check: (kind, id, description, patterns, critical); kind 'must' = one pattern matches, 'mustnot' = none does."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from story_checks import GENERIC, warn  # noqa: E402

BASE = GENERIC[:2]          # 180-350 words, says it is a historical replay (data-only cases)
NWS = GENERIC               # plus cites the NWS, a protective action, states what is unknown
FT = r"\s*(?:feet|ft\b|foot|')"

CASES = {
    "case_10": BASE + [
        ("must", "S-count", "gives 5 flood events", [r"\b(?:5|five)\s+(?:[\w-]+\s+){0,3}(?:flood|events?|records?)"], True),
        ("must", "S-flash", "4 of them flash floods", [r"\b(?:4|four)\s+(?:[\w-]+\s+){0,3}flash"], False),
        ("must", "S-source", "names the Storm Events database", [r"storm events", r"\bNCEI\b", r"National Centers for Environmental"], False)],
    "case_11": BASE + [
        ("must", "S-total", "gives 0.16 inch", [r"0?\.16\s*(?:inch|in\b|\"|”)"], True),
        ("must", "S-mm", "gives about 4 mm", [r"\b4(?:\.1)?\s*(?:mm|millimet)"], False),
        ("must", "S-dry", "says it was far drier than usual", [r"\bdr(?:y|ier|iest)\b", r"below (?:the )?(?:average|normal|mean|usual)", r"(?:much|far) less"], False)],
    "case_12": BASE + [
        ("must", "S-basin", "says Colbert drains to the Tennessee River", [r"tennessee river"], True),
        ("must", "S-march", "says March is the wettest month", [r"march\b.{0,80}(?:wettest|wetter|wet|highest|most rain)", r"(?:wettest|highest).{0,40}march"], False)],
    "case_13": BASE + [
        ("must", "S-answer", "says the relation is negative or weak, not more floods",
         [r"negative", r"inverse", r"(?:fewer|lower|less)\b.{0,40}flood", r"\bno\b.{0,30}(?:positive|clear|evidence)"], True),
        ("must", "S-top", "names Madison County among the most events", [r"madison"], False)],
    "case_14": BASE + [
        ("must", "S-crowd", "names crowded housing", [r"crowd"], True),
        ("must", "S-disab", "names disability", [r"disabilit"], False),
        ("must", "S-educ", "names lack of a high school diploma", [r"high[- ]school", r"diploma", r"education"], False)],
    "case_15": BASE + [
        ("must", "S-overall", "says Mobile is more vulnerable overall",
         [r"mobile\b.{0,100}(?:more|higher|greater)\s+(?:\w+\s+){0,3}(?:vulnerab|svi|overall)", r"(?:more|most) vulnerable.{0,60}mobile"], True),
        ("must", "S-household", "names the household characteristics gap", [r"household"], False)],
    "case_16": NWS + [
        ("must", "S-pct", "gives 3.4 percent", [r"3\.4\s*(?:%|percent)"], True),
        ("must", "S-people", "gives about 3,129 people", [r"3,?129", r"(?:about|roughly|nearly|some) 3,?1\d\d"], False),
        ("must", "S-ffw", "says the flash flood warning is in effect", warn("flash flood"), True)],
    "case_17": NWS + [
        ("must", "S-near", "gives the nearest listed shelter about 1.7 km away", [r"1\.7\s*(?:km|kilomet)", r"1\.1\s*mi"], False),
        ("must", "S-open", "says listed shelters are not confirmed open",
         [r"(?:not|no|none|isn't|aren't)\b.{0,60}(?:open|confirmed|activated)", r"\bclosed\b", r"unconfirmed"], True),
        ("must", "S-adv", "says flood advisories are in effect", [r"advisor(?:y|ies)"], False)],
    "case_18": NWS + [
        ("must", "S-none", "says no flood records in 2020-2023",
         [r"\bno\b.{0,50}(?:records?|flood events?|reported floods?)", r"\b(?:zero|0)\s+(?:\w+\s+){0,3}(?:records?|events?)"], True),
        ("must", "S-ffw", "says a flash flood warning is in effect", warn("flash flood"), True)],
    "case_19": NWS + [
        ("must", "S-stage", "gives 42.0 feet", [r"\b42(?:\.0)?" + FT], True),
        ("must", "S-crest", "gives the 44.2 ft forecast crest", [r"44\.2" + FT + "?"], False),
        ("must", "S-fs", "gives flood stage 35 ft", [r"\b35(?:\.0)?" + FT], False)],
    "case_20": NWS + [
        ("must", "S-crest", "gives the 136.9 ft crest", [r"136\.9"], True),
        ("must", "S-answer", "answers no", [r"\bno\b", r"\bnot\b.{0,40}above", r"below (?:the )?(?:forecast )?crest", r"lower than"], False)],
    "case_21": NWS + [
        ("must", "S-cof", "gives 42.9 ft at Coffeeville", [r"42\.9"], True),
        ("must", "S-ler", "gives 30.9 ft at Leroy", [r"30\.9"], False),
        ("must", "S-map", "says no inundation map is available",
         [r"(?:no|not|isn't|without)\b.{0,50}(?:inundation|flood(?:ed)? extent|map)"], True),
        ("must", "S-hosp", "mentions the hospitals", [r"hospital"], False)],
}
