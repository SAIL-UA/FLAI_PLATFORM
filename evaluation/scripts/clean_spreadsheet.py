"""Step 1: write a cleaned copy of Shenglin's AI_Map_Evaluation.xlsx. The original is never modified.

Usage: python scripts/clean_spreadsheet.py <original.xlsx> <out.xlsx>

Edits text only (typos, labels, stray quotes). Scores and system answers are left as recorded.
Every edit goes to a 'changes' sheet; scores that a gold check shows to be wrong go to a 'flags' sheet.
"""
import sys
import openpyxl

TYPOS = {  # applied to commentary cells only, never to questions or system answers
    "varable": "variable", "identitfy": "identify", "Corrrectly": "Correctly", "numericsto": "numerics to",
    "Doesnt": "Doesn't", "incorperates": "incorporates", "incorperation": "incorporation", "on ly": "only",
    "modeluses": "model uses", "retreive": "retrieve", "preperation": "preparation", "specifc": "specific",
    "analytcs": "analytics", "a all-in-one": "an all-in-one", "is build on": "is built on",
    "Correct retrieved": "Correctly retrieved", "Our modeluses": "Our model uses",
}

# (sheet, cell, new value, reason) for one-off label fixes
LABELS = [
    ("Table_1 query_list", "C9", "SVI", "trailing space"),
    ("Table_1 query_list", "E6", "Historical Hydrology & Climatology",
     "Q5 asks about past rainfall (Oct 2024), not real-time monitoring"),
    ("Table_1 query_list", "B2", "Data Translation", "Query_type written two ways (1 and '1 (Data translation)')"),
    ("Table_1 query_list", "B7", "Multi-Layer Synthesis", "Query_type written two ways"),
    ("Generated_questions", "C2", "Precipitation forecast, SVI, Elevation, Inundation forecast", "typo Inudation"),
    ("Generated_questions", "B25", "Flood Risk & Hazard Assessment",
     "asks whether a building is in a flood hazard area; was filed under Historical Hydrology"),
    ("Generated_questions", "B28", "Flood Risk & Hazard Assessment",
     "asks about schools in the FEMA floodplain; was filed under Real-Time Forecasting"),
]
for r in range(3, 12):
    if r != 7:
        LABELS.append(("Table_1 query_list", f"B{r}", "Data Translation" if r < 7 else "Multi-Layer Synthesis",
                       "Query_type written as a bare number"))

# Scores kept but not usable; evidence checked against AI-ASSIST-MAP seed files
FLAGS = [
    ("Generated_questions", 36, "FLAI said 8.26 in for Tuscaloosa County, Oct 2024; seed file says 0.16 in. Scored 5."),
    ("Generated_questions", 37, "FLAI said Dallas County Jan 2024 = 57.42 in; seed file says 9.91 in. Scored 5."),
    ("Generated_questions", 23, "FLAI said Colbert County Sep 2024 = 68.89 in; seed file says 9.01 in. Scored 4."),
    ("Generated_questions", 2, "County elevation in metres reported as feet (Dallas mean 62.12 m = 204 ft)."),
    ("Generated_questions", 7, "County elevation in metres reported as feet."),
    ("Generated_questions", 13, "County elevation in metres reported as feet."),
    ("Generated_questions", 17, "Tuscaloosa min elevation 17 m reported as ft and compared with gauge stage (different datum). Scored 5."),
    ("Generated_questions", 21, "Says 167.62 ft is 'significantly above' a median of 183.73 ft; the comparison is backwards."),
    ("Generated_questions", 31, "SVI percentile 0.9697 reported as '96.97% of the population' has limited English. Scored 5."),
    ("Generated_questions", 32, "SVI percentile 0.2121 reported as '21.21% lack a diploma'; ChatGPT's 10.8% is the actual share. Scored 5 vs 4."),
    ("Generated_questions", 8, "Annual 2025 gauge value reported as the current river level. Scored 5."),
    ("Generated_questions", 22, "Annual 2025 gauge value reported as the current river level. Scored 5."),
    ("Generated_questions", 24, "ChatGPT-5 answer cell holds the wetlands paragraph from row 18; its score is for the wrong text."),
    ("Generated_questions", 19, "ChatGPT-5 answer is about the Pea River at Elba, not the Tombigbee in Clarke County."),
    ("Generated_questions", 28, "Question says 'public schools'; both answers say 'elementary schools' (question edited after answering)."),
    ("Generated_questions", 2, "FLAI answer restates a different question ('which neighborhoods'); question edited after answering."),
    ("Query Response Grading", 2, "3 raters here; the paper's Table 2 averages need 5. Two raters' scores are missing."),
    ("Table_2 feature_list", 1, "Columns H and I both grade FLAI and disagree on 1.2, 2.1, 3.2."),
]

COMMENTARY_SHEETS = {"Query Response Grading", "Table_2 feature_list"}


def main(src, out):
    wb = openpyxl.load_workbook(src)
    changes = []

    def set_cell(ws, ref, new, reason):
        old = ws[ref].value
        if old != new:
            ws[ref].value = new
            changes.append((ws.title, ref, old, new, reason))

    for ws in wb:
        for row in ws.iter_rows():
            for c in row:
                v = c.value
                if not isinstance(v, str):
                    continue
                new = v
                if ws.title in COMMENTARY_SHEETS:
                    for bad, good in TYPOS.items():
                        new = new.replace(bad, good)
                # stray quote wrapping pasted answers
                if ws.title == "Generated_questions" and c.column_letter in "DE" and new.startswith('"'):
                    new = new[1:-1] if new.endswith('"') else new[1:]
                    new = new.strip()
                if new != v:
                    set_cell(ws, c.coordinate, new, "typo / stray quote")

    for sheet, ref, new, reason in LABELS:
        set_cell(wb[sheet], ref, new, reason)

    ws = wb.create_sheet("changes")
    ws.append(["sheet", "cell", "before", "after", "reason"])
    for ch in changes:
        ws.append([str(x) if x is not None else "" for x in ch])
    ws = wb.create_sheet("flags")
    ws.append(["sheet", "row", "issue"])
    for f in FLAGS:
        ws.append(list(f))
    ws = wb.create_sheet("notes")
    ws.append(["Question texts are left as answered (typos such as 'Brmingham' and 'Jordan O'hare' included), "
               "so they still match the recorded answers. Corrected wording is in the new test set (questions.csv)."])
    wb.save(out)
    print(f"{len(changes)} edits, {len(FLAGS)} flags -> {out}")
    return changes


if __name__ == "__main__":
    ch = main(sys.argv[1], sys.argv[2])
    assert all(c[0] != "Generated_questions" or c[1][0] != "A" for c in ch), "question text was edited"
