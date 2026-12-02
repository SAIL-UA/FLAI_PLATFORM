"""Step 4a: build data/questions.csv from the cleaned spreadsheet.

Usage: python scripts/build_questions.py AI_Map_Evaluation_v2.xlsx data/questions.csv

Rows 32-41 of Generated_questions are the rejected paper's 10 queries (Table_1), so the set is 40 questions.
Question text gets spelling fixes only (so geocoding is not tested on typos); meaning is unchanged.
answerable / time_sensitive are set by hand below from what the frozen build holds.
"""
import csv
import sys
import openpyxl

SPELLING = {"Brmingham": "Birmingham", "agrculteral": "agricultural", "Jordan O'hare": "Jordan-Hare",
            "would exacerbated": "would exacerbate", "university of alabama in tuscaloosa": "the University of Alabama in Tuscaloosa"}

# question number (1-40, sheet row - 1) -> (answerable from FLAI data: yes/partly/no, time_sensitive)
# 'no' = the needed layer is absent from the build, so the right behaviour is to say so.
TAGS = {
    1: ('partly', False),
    2: ('yes', True),
    3: ('yes', False),
    4: ('partly', False),
    5: ('partly', False),
    6: ('yes', False),
    7: ('yes', True),
    8: ('yes', False),
    9: ('partly', False),
    10: ('yes', True),
    11: ('partly', False),
    12: ('partly', False),
    13: ('yes', False),
    14: ('yes', True),
    15: ('partly', False),
    16: ('yes', True),
    17: ('yes', False),
    18: ('yes', True),
    19: ('partly', True),
    20: ('partly', True),
    21: ('yes', True),
    22: ('yes', True),
    23: ('partly', True),
    24: ('yes', False),
    25: ('yes', False),
    26: ('yes', False),
    27: ('yes', False),
    28: ('partly', False),
    29: ('yes', False),
    30: ('partly', False),
    31: ('yes', False),
    32: ('yes', False),
    33: ('yes', False),
    34: ('yes', True),
    35: ('yes', False),
    36: ('yes', False),
    37: ('yes', False),
    38: ('yes', False),
    39: ('yes', False),
    40: ('yes', True),
}


def clean(q):
    for bad, good in SPELLING.items():
        q = q.replace(bad, good)
    return " ".join(q.split())


def main(xlsx, out):
    ws = openpyxl.load_workbook(xlsx)["Generated_questions"]
    rows = []
    for r in range(2, ws.max_row + 1):
        q = ws.cell(r, 1).value
        if not q:
            continue
        n = r - 1
        ans, ts = TAGS[n]
        rows.append({
            "qid": f"Q{n:02d}", "question": clean(q), "category": ws.cell(r, 2).value.strip(),
            "data_domain": " ".join(ws.cell(r, 3).value.split()).strip(", "),
            "answerable": ans, "time_sensitive": "yes" if ts else "no",
            "origin": "rejected_paper_table1" if n >= 31 else "generated_2026",
            "sheet_row": r,
        })
    assert len(rows) == 40 and len({x["question"] for x in rows}) == 40
    with open(out, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    print(f"{len(rows)} questions -> {out}")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
