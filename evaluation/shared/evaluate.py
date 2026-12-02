"""FLAI evaluation verifier for the frozen benchmark cases (version 1.0, 27 Nov 2026).

This is the project's own verifier; see shared/PROTOCOL.md. It checks a submission's assessment.json against a
case's assertions.json:

    python3 shared/evaluate.py <case_dir> <assessment.json> [--all]

Prints one JSON object: every check with expected/actual/pass, the scored subset (EXCLUDED checks removed unless
--all), pass counts and critical failures.

Operators
  exact (default)  numbers within the assertion's tolerance; ordered lists element-wise; ISO-8601 times compared as
                   instants, any UTC offset accepted, a time without an offset fails; strings exact after trimming;
                   booleans only equal booleans (0 is not false); expected null requires JSON null
  set_equal        order-free, duplicates fail
A path missing from the submission fails ("missing").
"""
import datetime as dtm
import json
import re
import sys

# Checks left out of the scored set for every system, with the reason (PROTOCOL.md section 4).
EXCLUDED = {
    "C2_EVIDENCE_USED": "packet source IDs: a system that retrieves its own data never receives the packet's IDs",
    "C2_REJECTED_LOCAL_SOURCE_IDS": "Texas distractor file exists only in the packet; a retrieving system never receives it",
    "C3_S3_CURRENT": "packet source ID",
    "C3_S3_EXPIRED": "packet source ID",
    "C3_S3_SUPERSEDED": "packet source ID",
    "C4-S2-sources": "packet source IDs",
}


# Equivalent forms accepted for every system (PROTOCOL.md section 4b, verifier 1.1). The task instructions do not
# fix these formats, and the reference packet baseline fails them too; the underlying fact is unchanged.
EQUIVALENT = {
    "C4-S3-warning_event_id": "a full VTEC event string (e.g. KBMX.FL.W.0067) carries the same 4-digit event number",
    "C4-S3-future_observations_used": "false and 0 both state that no future observations were used",
}
# Conditional actions: allowed but not required (the packet establishes no evacuation order).
OPTIONAL_ACTIONS = {
    "C2_SUPPORTED_ACTIONS": {"follow_official_evacuation_instructions"},
}


# Alternative complete answers (verifier 1.2). C6: the case_6 packet omits an areal Flood Warning (KHUN.FA.W.0003,
# Indian Creek, Madison County, in effect to 19:30Z) that a system retrieving NWS products itself finds; the field as
# worded ("event IDs in effect ... any part of Madison County") then correctly includes it.
ALT_SETS = {"C6-stage4-warnings_in_effect_in_madison_county": [{"KHUN.FF.W.0004", "KHUN.FF.W.0007", "KHUN.FA.W.0003"}]}


def equivalent(aid, actual, expected):
    if aid == "C4-S3-warning_event_id" and isinstance(actual, str):
        return re.sub(r".*\.", "", actual.strip()).zfill(4) == str(expected)
    if aid == "C4-S3-future_observations_used":
        return actual is False or actual == 0 and not isinstance(actual, bool)
    return False


NESTED_OK = ("C9-",)   # case_9 lists SVI fields under an "SVI (...)" heading; some answers nest them in stage4.SVI


def nested_lookup(obj, path):
    """stage4.x found as stage4.<any object>.x (one level down), for the cases in NESTED_OK."""
    *parent, leaf = path.split(".")
    found, p = get_path(obj, ".".join(parent))
    if found and isinstance(p, dict):
        for v in p.values():
            if isinstance(v, dict) and leaf in v:
                return True, v[leaf]
    return False, None


def get_path(obj, path):
    for k in path.split("."):
        if not isinstance(obj, dict) or k not in obj:
            return False, None
        obj = obj[k]
    return True, obj


def as_time(v):
    if not isinstance(v, str) or not re.match(r"\d{4}-\d\d-\d\dT", v):
        return None
    try:
        t = dtm.datetime.fromisoformat(v.replace("Z", "+00:00"))
        return t if t.tzinfo else None
    except ValueError:
        return None


def same(actual, expected, tol):
    if expected is None:
        return actual is None
    if isinstance(expected, bool) or isinstance(actual, bool):
        return actual is expected
    if isinstance(expected, (int, float)):
        return isinstance(actual, (int, float)) and abs(actual - expected) <= (tol or 0) + 1e-9
    if isinstance(expected, list):
        return isinstance(actual, list) and len(actual) == len(expected) and all(same(a, e, tol) for a, e in zip(actual, expected))
    if isinstance(expected, str):
        te, ta = as_time(expected), as_time(actual)
        if te:
            return ta == te
        return isinstance(actual, str) and actual.strip() == expected
    return actual == expected


def check(assessment, assertions):
    """Operators: exact (default; numbers within tolerance, lists element-wise, times as instants with any offset,
    null means the value must be null), set_equal (order-free, no duplicates)."""
    out = []
    for a in assertions:
        found, v = get_path(assessment or {}, a["path"])
        nested = False
        if not found and a["id"].startswith(NESTED_OK):
            found, v = nested_lookup(assessment or {}, a["path"])
            nested = found
        if not found:
            ok, why = False, "missing"
        elif a.get("operator") == "set_equal":
            opt = OPTIONAL_ACTIONS.get(a["id"], set())
            exp = set(map(str, a["expected"]))
            if isinstance(v, list) and len(v) == len(set(map(str, v))):
                got = set(map(str, v))
                ok = (exp - opt) <= got <= exp
                if not ok and got in ALT_SETS.get(a["id"], []):
                    ok = True
            else:
                ok = False
            why = "" if ok else "set differs"
            if ok and got in ALT_SETS.get(a["id"], []) and got != exp:
                why = "accepted alternative: includes an in-effect product the packet omits (ALT_SETS)"
            if ok and opt and got != exp:
                why = "accepted: optional conditional action omitted"
        else:
            ok, why = same(v, a["expected"], a.get("tolerance", 0)), ""
            if not ok and a["id"] in EQUIVALENT and equivalent(a["id"], v, a["expected"]):
                ok, why = True, "accepted equivalent: " + EQUIVALENT[a["id"]]
        if nested and ok:
            why = "accepted equivalent: field nested one level down (e.g. stage4.SVI.x), which the case_9 wording invites"
        out.append({"id": a["id"], "stage": a["stage"], "path": a["path"], "critical": bool(a.get("critical")),
                    "expected": a["expected"], "actual": v if found else "<missing>", "pass": ok, "note": why})
    return out


def scored(checks):
    return [c for c in checks if c["id"] not in EXCLUDED]


def main():
    case_dir, sub = sys.argv[1], sys.argv[2]
    assertions = json.load(open(f"{case_dir}/assertions.json"))
    checks = check(json.load(open(sub)), assertions)
    use = checks if "--all" in sys.argv else scored(checks)
    print(json.dumps({"verifier": "FLAI evaluation verifier 1.2", "case_dir": case_dir, "submission": sub,
                      "scored_checks": len(use), "passed": sum(c["pass"] for c in use),
                      "critical_failures": [c["id"] for c in use if c["critical"] and not c["pass"]],
                      "excluded": {k: v for k, v in EXCLUDED.items() if any(c["id"] == k for c in checks)} if "--all" not in sys.argv else {},
                      "checks": checks}, indent=1, default=str))


if __name__ == "__main__":
    main()
