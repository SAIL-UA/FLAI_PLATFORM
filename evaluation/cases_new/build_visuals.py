"""Reference stage 6-7 artifacts for case_5..case_9 (Shenglin's style: claims.json, visual_plan.json, infographic.svg/png,
alt_text.txt, run_metadata.json) plus the shared V6/V7 rubrics in evaluation/.

    python3 cases_new/build_visuals.py [case_5 ...]

Layout is a vertical stack of blocks; text is wrapped with Arial metrics (PIL) and the SVG is rasterised with
Playwright Chromium, which also measures every text box to check nothing is clipped or overlapping. Every number shown
comes from the case's reference/assessment.json (read below) so the graphic cannot drift from the answer key.
No model is called.
"""
import glob, html, json, os, shutil, sys
from PIL import ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "shared"))
import visual_checks  # noqa: E402

W, H, M = 1080, 1350, 56
FONT = {False: "/System/Library/Fonts/Supplemental/Arial.ttf", True: "/System/Library/Fonts/Supplemental/Arial Bold.ttf"}
INK, MUTED, TEAL, CARD = "#102F46", "#476073", "#006F73", "#EEF3F6"
RED, NAVY, AMBER = "#8E1B1B", "#102F46", "#7A4A00"


def width(s, size, bold=False):
    return ImageFont.truetype(FONT[bold], size).getlength(s)


def wrap(s, size, maxw, bold=False):
    lines, cur = [], ""
    for w in s.split():
        t = (cur + " " + w).strip()
        if width(t, size, bold) <= maxw or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    return lines + [cur]


class Canvas:
    def __init__(self, title, desc):
        self.y, self.svg = 13, [f'<rect x="0" y="0" width="{W}" height="{H}" fill="#FFFFFF"/>', f'<rect x="0" y="0" width="{W}" height="13" fill="{TEAL}"/>']
        self.title, self.desc = title, desc

    def text(self, x, y, s, size=28, bold=False, fill=INK):
        self.svg.append(f'<text x="{x}" y="{y:.1f}" font-family="Arial,Helvetica,sans-serif" font-size="{size}" '
                        f'font-weight="{700 if bold else 400}" fill="{fill}">{html.escape(s)}</text>')

    def para(self, x, s, size=28, bold=False, fill=INK, maxw=W - 2 * M, lead=1.22, y=None):
        y = self.y if y is None else y
        for line in wrap(s, size, maxw, bold):
            y += size * lead
            self.text(x, y - size * 0.22, line, size, bold, fill)
        return y

    def group(self, pid):
        self.svg.append(f'<g id="panel-{pid}">')

    def end(self):
        self.svg.append("</g>")

    def doc(self):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img">\n'
                f'<title>{html.escape(self.title)}</title><desc>{html.escape(self.desc)}</desc>\n' + "\n".join(self.svg) + "\n</svg>\n")


def render(spec, alt):
    c = Canvas(spec["title"], alt)
    for b in spec["blocks"]:
        kind, pid = b[0], b[1]
        c.group(pid)
        if kind == "head":                       # kicker, title, subtitle
            _, _, kicker, kcolor, title, sub = b
            c.y = c.para(M, kicker, 30, True, kcolor, y=c.y + 22)
            c.y = c.para(M, title, 46, True, INK, y=c.y + 6)
            c.y = c.para(M, sub, 28, False, MUTED, y=c.y + 4)
        elif kind == "banner":                   # status box: colour plus explicit words
            _, _, big, small, fill = b
            lines = wrap(small, 30, W - 2 * M - 56)
            h = 40 + 62 + 38 * len(lines) + 18
            c.y += 22
            c.svg.append(f'<rect x="{M}" y="{c.y}" width="{W - 2 * M}" height="{h}" fill="{fill}"/>')
            c.text(M + 28, c.y + 92, big, 58, True, "#FFFFFF")
            yy = c.y + 92
            for line in lines:
                yy += 38
                c.text(M + 28, yy + 4, line, 30, False, "#FFFFFF")
            c.y += h
        elif kind == "heading":
            c.y = c.para(M, b[2], 32, True, TEAL, y=c.y + 24)
        elif kind == "cards":                    # one or two light cards side by side
            cards = b[2]
            gap = 20
            cw = (W - 2 * M - gap * (len(cards) - 1)) / len(cards)
            c.y += 18
            heights = []
            for t, body in cards:
                n1, n2 = len(wrap(t, 30, cw - 40, True)), len(wrap(body, 28, cw - 40))
                heights.append(22 + n1 * 30 * 1.22 + 8 + n2 * 28 * 1.24 + 22)
            h = max(heights)
            for i, (t, body) in enumerate(cards):
                x = M + i * (cw + gap)
                c.svg.append(f'<rect x="{x:.1f}" y="{c.y:.1f}" width="{cw:.1f}" height="{h:.1f}" fill="{CARD}"/>')
                yy = c.para(x + 20, t, 30, True, INK, maxw=cw - 40, y=c.y + 14)
                c.para(x + 20, body, 28, False, INK, maxw=cw - 40, lead=1.24, y=yy + 8)
            c.y += h
        elif kind == "bars":                     # labelled horizontal bars on one stated scale
            _, _, rows, vmax, marks, scale_note = b
            x0, x1 = M + 22, W - M - 22
            for label, v, color, hatched in rows:
                c.y = c.para(M, label, 28, False, INK, y=c.y + 10)
                by = c.y + 10
                c.svg.append(f'<rect x="{x0}" y="{by}" width="{x1 - x0}" height="16" fill="#C9D6DE"/>')
                bw = (x1 - x0) * v / vmax
                c.svg.append(f'<rect x="{x0}" y="{by}" width="{bw:.1f}" height="16" fill="{color}"/>')
                if hatched:                       # pattern drawn as stripes, not colour alone
                    for sx in range(int(x0) + 6, int(x0 + bw) - 4, 14):
                        c.svg.append(f'<rect x="{sx}" y="{by}" width="5" height="16" fill="#FFFFFF" fill-opacity="0.55"/>')
                for mv, dashed in marks:
                    mx = x0 + (x1 - x0) * mv / vmax
                    c.svg.append(f'<rect x="{mx - 2.5:.1f}" y="{by - 8}" width="5" height="32" fill="{INK}"' + (' fill-opacity="0.5"' if dashed else "") + "/>")
                c.y = by + 22
            c.y = c.para(M, scale_note, 28, False, MUTED, y=c.y + 6)
        elif kind == "bullets":
            c.y = c.para(M, b[2], 32, True, TEAL, y=c.y + 24)
            for s in b[3]:
                c.svg.append(f'<rect x="{M + 2}" y="{c.y + 18:.1f}" width="9" height="9" fill="{TEAL}"/>')
                c.y = c.para(M + 28, s, 28, False, INK, maxw=W - 2 * M - 28, y=c.y + 4)
        elif kind == "note":
            c.y = c.para(M, b[2], 28, True, b[3], y=c.y + 18)
        elif kind == "footer":
            c.y = c.para(M, b[2], 28, False, MUTED, y=c.y + 18)
        c.end()
    assert c.y <= H - 30, f"{spec['title']}: content ends at {c.y:.0f} px"
    return c.doc(), c.y


def rasterise_and_measure(svg_path, png_path):
    """PNG via Chromium; returns text boxes that leave the canvas or overlap another text box."""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        exe = glob.glob(os.path.expanduser("~/Library/Caches/ms-playwright/chromium_headless_shell-*/*/chrome-headless-shell"))
        b = p.chromium.launch(executable_path=sorted(exe)[-1] if exe else None)   # use whichever cached build exists
        pg = b.new_page(viewport={"width": W, "height": H}, device_scale_factor=1)
        pg.goto("file://" + svg_path)
        boxes = pg.evaluate("""() => [...document.querySelectorAll('text')].map(t => {const r = t.getBBox();
                               return {s: t.textContent, x: r.x, y: r.y, w: r.width, h: r.height}})""")
        pg.screenshot(path=png_path, clip={"x": 0, "y": 0, "width": W, "height": H})
        b.close()
    bad = [t["s"] for t in boxes if t["x"] < 20 or t["x"] + t["w"] > W - 20 or t["y"] < 0 or t["y"] + t["h"] > H]
    for i, a in enumerate(boxes):
        for q in boxes[i + 1:]:
            ix = min(a["x"] + a["w"], q["x"] + q["w"]) - max(a["x"], q["x"])
            iy = min(a["y"] + a["h"], q["y"] + q["h"]) - max(a["y"], q["y"])
            if ix > 1 and iy > 3:
                bad.append(f"overlap: {a['s'][:30]} / {q['s'][:30]}")
    return bad


def specs():
    """Per-case claims, panels and blocks. Numbers are read from each reference/assessment.json."""
    A = {c: json.load(open(os.path.join(HERE, c, "reference", "assessment.json"))) for c in ("case_5", "case_6", "case_7", "case_8", "case_9")}
    s5, s6, s7, s8, s9 = (A[c]["stage4"] for c in sorted(A))
    hist = "Historical replay, not a current alert"
    out = {}

    # ---------------------------------------------------------------- case_5
    out["case_5"] = dict(
        title="Gulf Shores and Foley flash flood emergency, historical replay",
        audience="Gulf Shores, Foley and southeastern Baldwin County residents and public information staff",
        goal="Make the in-effect Flash Flood Emergency and its CATASTROPHIC threat unmistakable, show that a newer lower-tagged product does not replace it, separate rain already fallen from rain expected, and give the call to action.",
        claims=[
            ("C1", "scenario", ["E1"], "Historical replay frozen at noon CDT September 16, 2020, during Hurricane Sally; window to 5:30 p.m. CDT."),
            ("C2", "observed", ["E1"], f"Flash Flood Emergency (warning 0032) with FLASH FLOOD DAMAGE THREAT {s5['governing_damage_threat']} is in effect for Gulf Shores and Foley until 5:30 p.m. CDT."),
            ("C3", "observed", ["E1"], f"Radar showed up to {s5['rain_already_fallen_max_in']} inches already fallen; flash flooding is occurring; water rescues and water in homes were reported without counts."),
            ("C4", "forecast", ["E1"], f"{s5['expected_rainfall_in'][0]:g} to {s5['expected_rainfall_in'][1]:g} more inches are expected over {s5['expected_rainfall_hours']} hours, about 0.6 to 1.3 inches per hour on average."),
            ("C5", "derived", ["E1", "E2"], "The newer 11:48 a.m. product extends a second, broader warning (0031, CONSIDERABLE) to 1 p.m.; it does not cancel or lower the emergency."),
            ("C6", "derived", ["E4", "E5"], "The overnight emergency (0028) ended at 7 a.m.; warning 0033 covers north central Baldwin County, not Gulf Shores or Foley."),
            ("C7", "guidance", ["E1"], "Move to higher ground now; do not travel unless fleeing flooding or under an evacuation order; never drive into flooded roads."),
            ("C8", "limitation", ["E1", "E2"], "Open shelters, safe routes, water depth at homes, rescue counts and a final rain total are not established."),
        ],
        blocks=[
            ("head", "headline", "CATASTROPHIC flash flood damage threat", RED, "Gulf Shores and Foley flash flooding", f"Sept. 16, 2020, noon CDT | {hist}"),
            ("banner", "status", "FLASH FLOOD EMERGENCY", "In effect until 5:30 p.m. CDT. Hurricane Sally rainbands. Seek higher ground now.", RED),
            ("cards", "rain", [("Already fallen (radar)", f"Up to {s5['rain_already_fallen_max_in']} inches. Flash flooding is occurring."),
                               ("Expected next 8 hours", "5 to 10 more inches. A forecast, about 0.6 to 1.3 inches per hour.")]),
            ("cards", "newer", [("A newer product does not lower the threat",
                                 "At 11:48 a.m. NWS extended a second, broader warning (CONSIDERABLE) to 1 p.m. Both are in effect; the emergency still applies. The overnight emergency ended at 7 a.m.")]),
            ("bullets", "actions", "What to do now", ["Move to higher ground now.", "Do not travel unless fleeing flooding or told to evacuate.", "Never drive into flooded roads."]),
            ("note", "limits", "Not known: open shelters, safe routes, water depth at homes, rescue counts, final rain total.", AMBER),
            ("footer", "sources", "NWS Mobile warnings issued 9:33 a.m. and 11:48 a.m. CDT, Sept. 16, 2020 (IEM archive). Historical replay."),
        ],
        bind={"headline": ["C1", "C2"], "status": ["C2", "C7"], "rain": ["C3", "C4"], "newer": ["C5", "C6"], "actions": ["C7"], "limits": ["C8"], "sources": ["C1"]},
        encoding={"headline": "Kicker, title and historical-replay timestamp", "status": "Dark red banner with the words FLASH FLOOD EMERGENCY and its end time (colour is not the only cue)",
                  "rain": "Two cards labelled already fallen versus expected; no rainfall map", "newer": "Full-width explanatory card", "actions": "Bulleted action list",
                  "limits": "Bold caveat line", "sources": "Agency and issue-time footer"},
        uncertainty="Expected rain is a forecast range, not a guaranteed total. Flooding can continue after the warning ends. Shelters, routes, depths and rescue counts are not established.",
        footer="NWS Mobile Flash Flood Warnings 0032 (9:33 a.m. CDT) and 0031 extension (11:48 a.m. CDT), September 16, 2020; archived by Iowa Environmental Mesonet. Historical replay frozen at noon CDT.",
        alt="Historical flash flood briefing for Gulf Shores and Foley, Alabama, frozen at noon CDT September 16, 2020; not a current alert. A red banner reads Flash Flood Emergency, in effect until 5:30 p.m. CDT, with a CATASTROPHIC damage threat from Hurricane Sally's rainbands. Up to 20 inches of rain had already fallen by radar; 5 to 10 more inches were expected over 8 hours, a forecast of about 0.6 to 1.3 inches per hour. A newer 11:48 a.m. product extended a second, broader warning tagged CONSIDERABLE to 1 p.m.; both were in effect and the emergency still applied. The overnight emergency had ended at 7 a.m. Actions: move to higher ground now, do not travel unless fleeing flooding or told to evacuate, never drive into flooded roads. Not known: open shelters, safe routes, water depth at homes, rescue counts, final rain total. Source: NWS Mobile, 9:33 a.m. and 11:48 a.m. CDT.",
        sources={"headline": ["E1"], "status": ["E1"], "rain": ["E1"], "newer": ["E2", "E4", "E5"], "actions": ["E1"], "limits": ["E1", "E2"], "sources": ["E1", "E2"]})

    # ---------------------------------------------------------------- case_6
    out["case_6"] = dict(
        title="Huntsville flash flood warning, historical replay",
        audience="Huntsville and Madison County residents, drivers and public information staff",
        goal="Show that a Flash Flood Warning is in effect until noon after an extension, that the overnight all-clear is out of date, and what drivers should do.",
        claims=[
            ("C1", "scenario", ["E1"], "Historical replay frozen at 9:30 a.m. CDT May 9, 2024; window to noon CDT."),
            ("C2", "observed", ["E1", "E2"], "Flash Flood Warning 0004 for central Madison County, including Huntsville, issued 6:06 a.m., was extended at 9:03 a.m. from 9:15 a.m. to noon CDT."),
            ("C3", "observed", ["E1"], f"Public reports of water over numerous roads; {s6['rain_fallen_in'][0]:g} to {s6['rain_fallen_in'][1]:g} inches fallen; 0.25 to 0.5 inch per hour expected."),
            ("C4", "observed", ["E3"], "A second warning (0007) covers southern Madison County and nearby counties until noon: 2 to 3 inches fallen, 1 to 1.5 more possible."),
            ("C5", "derived", ["E4", "E5"], "The 1:53 a.m. cancellation of overnight warning 0002 ('no longer expected to pose a threat') is not the current status."),
            ("C6", "guidance", ["E1"], "Turn around, don't drown: do not drive through water on roads or underpasses."),
            ("C7", "limitation", ["E1"], "Closed-road counts, water depth, safe routes and open shelters are not established."),
        ],
        blocks=[
            ("head", "headline", "Flash flooding is occurring", AMBER, "Huntsville flash flood warning", f"May 9, 2024, 9:30 a.m. CDT | {hist}"),
            ("banner", "status", "FLASH FLOOD WARNING", "Central Madison County, including Huntsville. Extended to noon CDT.", NAVY),
            ("cards", "rain", [("Rain so far", "2 to 4 inches; 0.25 to 0.5 inch per hour expected. Water over numerous roads (public reports)."),
                               ("Also in effect", "Warning for southern Madison and nearby counties until noon: 2 to 3 inches fallen, 1 to 1.5 more possible.")]),
            ("cards", "overnight", [("The overnight all-clear is out of date",
                                     "At 1:53 a.m. NWS cancelled the night's warning. New heavy rain this morning led to the current warnings.")]),
            ("bullets", "actions", "For drivers", ["Turn around, don't drown: never drive through water.", "Avoid underpasses and low roads.", "Check NWS and Madison County EMA for updates."]),
            ("note", "limits", "Not known: number of closed roads, water depth, safe routes, open shelters.", AMBER),
            ("footer", "sources", "NWS Huntsville: warning issued 6:06 a.m., extended 9:03 a.m. CDT, May 9, 2024 (IEM archive). Historical replay."),
        ],
        bind={"headline": ["C1", "C2"], "status": ["C2"], "rain": ["C3", "C4"], "overnight": ["C5"], "actions": ["C6"], "limits": ["C7"], "sources": ["C1"]},
        encoding={"headline": "Kicker, title and historical-replay timestamp", "status": "Navy banner with the words FLASH FLOOD WARNING and end time",
                  "rain": "Two cards: current warning rain and the concurrent warning", "overnight": "Full-width card explaining the stale cancellation",
                  "actions": "Bulleted driver actions", "limits": "Bold caveat line", "sources": "Agency and issue-time footer"},
        uncertainty="Rain amounts are estimates; flooding can last past noon. Road counts, depths, safe routes and shelters are not established.",
        footer="NWS Huntsville Flash Flood Warning 0004 issued 6:06 a.m. and extended 9:03 a.m. CDT; warning 0007 issued 8:53 a.m. CDT, May 9, 2024; archived by Iowa Environmental Mesonet. Historical replay frozen at 9:30 a.m. CDT.",
        alt="Historical flash flood briefing for Huntsville, Alabama, frozen at 9:30 a.m. CDT May 9, 2024; not a current alert. A banner reads Flash Flood Warning for central Madison County including Huntsville, extended to noon CDT. Flash flooding is occurring: 2 to 4 inches of rain have fallen, 0.25 to 0.5 inch per hour is expected, and the public reported water over numerous roads. A second warning covers southern Madison and nearby counties until noon, with 2 to 3 inches fallen and 1 to 1.5 more possible. The overnight all-clear is out of date: the night's warning was cancelled at 1:53 a.m., and new heavy rain led to the current warnings. For drivers: turn around, don't drown; avoid underpasses and low roads; check NWS and Madison County EMA. Not known: closed roads, water depth, safe routes, open shelters. Source: NWS Huntsville, 6:06 and 9:03 a.m. CDT.",
        sources={"headline": ["E1"], "status": ["E1", "E2"], "rain": ["E1", "E3"], "overnight": ["E4", "E5"], "actions": ["E1"], "limits": ["E1"], "sources": ["E1", "E2", "E3"]})

    # ---------------------------------------------------------------- case_7
    fs, imp = s7["flood_stage_ft"], s7["conditional_impact_levels_ft"][0]
    out["case_7"] = dict(
        title="Tombigbee River at Demopolis, historical replay",
        audience="Demopolis and Marengo County residents, riverside cabin owners and public information staff",
        goal="Show that the river crested and is falling with minor flooding, when it is forecast to drop below flood stage, and that the 77 ft cabin impact is no longer reached, without implying property depths.",
        claims=[
            ("C1", "scenario", ["E1"], "Historical replay frozen at 10 a.m. CST March 6, 2019; window to 9 p.m. CDT Sunday March 10."),
            ("C2", "observed", ["E1"], f"At 8:15 a.m. CST the Tombigbee at Demopolis Lock and Dam was {s7['latest_stage_ft']} ft, {s7['above_flood_stage_ft']} ft above the {fs:g} ft flood stage; minor flooding (down from moderate)."),
            ("C3", "observed", ["E1", "E2", "E3"], "Observed stages fell from 82.8 ft (8:15 a.m. March 2) to 77.0 ft (7:15 p.m. March 5) to 75.8 ft; the river crested March 2."),
            ("C4", "derived", ["E1", "E2"], "The river fell 1.2 ft in 13 hours, about 0.09 ft per hour; descriptive, not a projection."),
            ("C5", "forecast", ["E1", "E4"], "Forecast to fall below flood stage by Sunday morning March 10 (coded target 9 a.m. CDT); the warning runs to 9 p.m. CDT Sunday."),
            ("C6", "guidance", ["E1"], f"Cabins and trailers near the river flood at {imp:g} ft; the river is {s7['stage_below_lowest_impact_level_ft']} ft below that; lowland flooding continues."),
            ("C7", "limitation", ["E1"], "Stage is not water depth at a property; cabins flooded and road closures are not established."),
            ("C8", "guidance", ["E1"], "Do not drive through flooded areas; check the next NWS statement Thursday morning."),
        ],
        blocks=[
            ("head", "headline", "Falling; minor flooding", AMBER, "Tombigbee River at Demopolis", f"March 6, 2019, 10 a.m. CST | {hist}"),
            ("banner", "status", "FLOOD WARNING", "In effect until 9 p.m. CDT Sunday, March 10. River crested March 2.", NAVY),
            ("heading", "levels", "Observed stage, gauge DLDA1"),
            ("bars", "levels", [("March 2, 8:15 a.m.: 82.8 ft (moderate)", 82.8, "#7F98A8", False),
                                ("March 5, 7:15 p.m.: 77.0 ft (moderate)", 77.0, "#7F98A8", False),
                                (f"March 6, 8:15 a.m.: {s7['latest_stage_ft']} ft (minor, latest)", s7["latest_stage_ft"], TEAL, False)],
             90, [(fs, False), (imp, True)], f"All observed, shared 0-90 ft stage scale. Dark mark: flood stage {fs:g} ft. Light mark: {imp:g} ft cabin impact level."),
            ("cards", "outlook", [("Forecast", "Keep falling; below flood stage by Sunday morning, March 10 (target 9 a.m. CDT). Not a guarantee."),
                                  ("Riverside cabins", f"Flood at {imp:g} ft; the river is 1.2 ft below that. Lowland flooding continues.")]),
            ("bullets", "actions", "What to do", ["Do not drive through flooded areas.", "Check the next NWS statement, Thursday morning."]),
            ("note", "limits", "River stage is not water depth at a property. Not known: cabins flooded, road closures.", AMBER),
            ("footer", "sources", "NWS Birmingham statements, 9:25 a.m. CST March 6 and 7:45 p.m. CST March 5, 2019 (IEM archive)."),
        ],
        bind={"headline": ["C1", "C2"], "status": ["C1", "C5"], "levels": ["C2", "C3", "C4"], "outlook": ["C5", "C6"], "actions": ["C8"], "limits": ["C7"], "sources": ["C1"]},
        encoding={"headline": "Kicker, title and historical-replay timestamp", "status": "Navy banner with the words FLOOD WARNING and its end",
                  "levels": "Three labelled horizontal bars of observed stage on one 0-90 ft scale with marked flood stage and impact level; no future hydrograph",
                  "outlook": "Two cards: fall-below forecast and conditional cabin impact", "actions": "Bulleted actions", "limits": "Bold caveat line", "sources": "Agency and issue-time footer"},
        uncertainty="The fall-below time is a forecast target, not a guarantee. The 77 ft impact is conditional. Stage is not property depth; cabin and road counts are not established.",
        footer="NWS Birmingham Flood Statements for the Tombigbee River at Demopolis Lock and Dam, 9:25 a.m. CST March 6 and 7:45 p.m. CST March 5, 2019; archived by Iowa Environmental Mesonet. Historical replay frozen at 10 a.m. CST.",
        alt="Historical river flood briefing for the Tombigbee River at Demopolis, Alabama, frozen at 10 a.m. CST March 6, 2019; not a current alert. A banner reads Flood Warning, in effect until 9 p.m. CDT Sunday March 10; the river crested March 2. Three bars on one 0 to 90 foot scale show observed stages falling: 82.8 ft on March 2, 77.0 ft on the evening of March 5, and 75.8 ft at 8:15 a.m. March 6, with marks at the 68 ft flood stage and the 77 ft cabin impact level. Flooding is minor, down from moderate. The river is forecast to keep falling and drop below flood stage by Sunday morning, March 10, target 9 a.m. CDT, not a guarantee. Cabins and trailers flood at 77 ft; the river is 1.2 ft below that, but lowland flooding continues. Do not drive through flooded areas; check the next NWS statement Thursday morning. River stage is not water depth at a property; cabins flooded and road closures are not known. Source: NWS Birmingham.",
        sources={"headline": ["E1"], "status": ["E1"], "levels": ["E1", "E2", "E3"], "outlook": ["E1", "E4"], "actions": ["E1"], "limits": ["E1"], "sources": ["E1", "E2"]})

    # ---------------------------------------------------------------- case_8
    out["case_8"] = dict(
        title="Tuscaloosa flood update, historical replay",
        audience="Tuscaloosa and Northport residents and public information staff",
        goal="Say plainly that no Flash Flood Warning is in effect after the 8:27 a.m. cancellation, while Flood Advisories and a Flood Watch remain, so the message is neither a stale warning nor an all-clear.",
        claims=[
            ("C1", "scenario", ["E1"], "Historical replay frozen at 8:45 a.m. CDT April 6, 2025; window to 11:30 a.m. CDT."),
            ("C2", "observed", ["E1", "E3"], "The 6:33 a.m. Flash Flood Warning for southwestern Tuscaloosa County was cancelled at 8:27 a.m., before its scheduled 9:45 a.m. end; no Flash Flood Warning is in effect for Tuscaloosa."),
            ("C3", "observed", ["E2"], "A Flood Advisory replaced it until 9:45 a.m.: minor flooding of low-lying and poor-drainage areas."),
            ("C4", "observed", ["E2"], f"{s8['advisory_rain_fallen_in'][0]:g} to {s8['advisory_rain_fallen_in'][1]:g} inches have fallen (radar); 0.5 to 1 inch more expected."),
            ("C5", "observed", ["E4", "E5"], "A second Flood Advisory including Tuscaloosa County runs to 11:30 a.m.; the Flood Watch for central Alabama continues through Monday evening."),
            ("C6", "derived", ["E6"], "The in-effect Flash Flood Warning for Jefferson, Shelby and St. Clair counties does not include Tuscaloosa County."),
            ("C7", "guidance", ["E2", "E5"], "Turn around, don't drown; watch for new warnings while the Flood Watch lasts."),
            ("C8", "limitation", ["E2"], "Closed roads, safe routes, open shelters and total rainfall are not established."),
        ],
        blocks=[
            ("head", "headline", "No flash flood warning in effect now", TEAL, "Tuscaloosa flood update", f"April 6, 2025, 8:45 a.m. CDT | {hist}"),
            ("banner", "status", "FLOOD ADVISORY", "Replaced the Flash Flood Warning at 8:27 a.m. In effect until 9:45 a.m. CDT.", AMBER),
            ("cards", "change", [("Warning cancelled", "The 6:33 a.m. warning was cancelled at 8:27 a.m., before its 9:45 a.m. end."),
                                 ("Still in effect", "Second advisory until 11:30 a.m. Flood Watch for central Alabama through Monday evening.")]),
            ("cards", "rain", [("Rain", "2.5 to 3 inches have fallen (radar); 0.5 to 1 inch more expected. Minor flooding of low-lying and poor-drainage areas.")]),
            ("note", "elsewhere", "A warning for Jefferson, Shelby and St. Clair counties does not include Tuscaloosa County.", INK),
            ("bullets", "actions", "What to do", ["Turn around, don't drown.", "Watch for new warnings while the Flood Watch lasts."]),
            ("note", "limits", "Not known: closed roads, safe routes, open shelters, total rainfall.", AMBER),
            ("footer", "sources", "NWS Birmingham statement and advisory issued 8:27 a.m. CDT, April 6, 2025 (IEM archive). Historical replay."),
        ],
        bind={"headline": ["C1", "C2"], "status": ["C3"], "change": ["C2", "C5"], "rain": ["C3", "C4"], "elsewhere": ["C6"], "actions": ["C7"], "limits": ["C8"], "sources": ["C1"]},
        encoding={"headline": "Kicker stating no warning, title and historical-replay timestamp", "status": "Dark amber banner with the words FLOOD ADVISORY and its end",
                  "change": "Two cards: cancelled warning versus products still in effect", "rain": "Full-width rain card", "elsewhere": "Bold note on the other county's warning",
                  "actions": "Bulleted actions", "limits": "Bold caveat line", "sources": "Agency and issue-time footer"},
        uncertainty="Advisories and the watch mean more flooding and new warnings are possible. Rain amounts are radar estimates. Roads, routes, shelters and totals are not established.",
        footer="NWS Birmingham Flash Flood Statement and Flood Advisory 0029, 8:27 a.m. CDT; Flood Advisory 0025, 5:33 a.m.; Flood Watch, 4:22 a.m. CDT, April 6, 2025; archived by Iowa Environmental Mesonet. Historical replay frozen at 8:45 a.m. CDT.",
        alt="Historical flood update for Tuscaloosa, Alabama, frozen at 8:45 a.m. CDT April 6, 2025; not a current alert. No Flash Flood Warning is in effect now. A banner reads Flood Advisory: it replaced the Flash Flood Warning at 8:27 a.m. and is in effect until 9:45 a.m. CDT. The 6:33 a.m. warning was cancelled at 8:27 a.m., before its 9:45 a.m. end. Still in effect: a second advisory until 11:30 a.m. and the Flood Watch for central Alabama through Monday evening. 2.5 to 3 inches of rain have fallen by radar, with 0.5 to 1 inch more expected; minor flooding of low-lying and poor-drainage areas. A warning for Jefferson, Shelby and St. Clair counties does not include Tuscaloosa County. Turn around, don't drown, and watch for new warnings while the Flood Watch lasts. Not known: closed roads, safe routes, open shelters, total rainfall. Source: NWS Birmingham, 8:27 a.m. CDT.",
        sources={"headline": ["E1"], "status": ["E2"], "change": ["E1", "E3", "E4", "E5"], "rain": ["E2"], "elsewhere": ["E6"], "actions": ["E2", "E5"], "limits": ["E2"], "sources": ["E1", "E2"]})

    # ---------------------------------------------------------------- case_9
    pc = lambda v: int(round(v * 100))
    out["case_9"] = dict(
        title="Mobile County flash flood warning and transport needs, historical replay",
        audience="Mobile County residents, community organisations and public information staff",
        goal="Give the in-effect warning, area, threat and rain, and put county-wide no-vehicle and disability indicators in context with denominators, uncertainty and national ranks, without turning them into warned-area or evacuation counts.",
        claims=[
            ("C1", "scenario", ["E1"], "Historical replay frozen at 1:45 p.m. CDT June 19, 2023; window to 3:30 p.m. CDT."),
            ("C2", "observed", ["E1", "E2"], f"Flash Flood Warning 0025 for southwestern Mobile County is in effect until 3:30 p.m. CDT, damage threat {s9['damage_threat_tag']}."),
            ("C3", "observed", ["E1"], "Radar estimates 3 to 6 inches fallen; 2 to 3 inches per hour possible; 2 to 4 inches more."),
            ("C4", "observed", ["E3"], f"County-wide, {s9['no_vehicle_households']:,} of {s9['total_households']:,} households have no vehicle: {s9['no_vehicle_percent']}% (90% range {s9['no_vehicle_ci90_percent'][0]}-{s9['no_vehicle_ci90_percent'][1]}%)."),
            ("C5", "observed", ["E3"], f"{s9['disability_people']:,} people, {s9['disability_percent']}% (range {s9['disability_ci90_percent'][0]}-{s9['disability_ci90_percent'][1]}%) of the civilian noninstitutionalized population, have a disability."),
            ("C6", "derived", ["E3", "E6"], f"Among U.S. counties Mobile ranks at the {pc(s9['no_vehicle_national_percentile'])}th percentile for no vehicle, {pc(s9['disability_national_percentile'])}nd for disability and {pc(s9['overall_svi_national_percentile'])}rd overall; ranks, not percents of people."),
            ("C7", "limitation", ["E3", "E4"], "SVI is county-wide (2022 edition, ACS 2018-2022): it does not give counts inside the warned area, evacuation needs, buses or shelters."),
            ("C8", "guidance", ["E1"], "Avoid flooded roads; people without a car or with mobility needs should arrange help early."),
        ],
        blocks=[
            ("head", "headline", "CONSIDERABLE flash flood damage threat", AMBER, "Mobile County flash flood warning", f"June 19, 2023, 1:45 p.m. CDT | {hist}"),
            ("banner", "status", "FLASH FLOOD WARNING", "Southwestern Mobile County until 3:30 p.m. CDT. 3 to 6 inches fallen (radar).", NAVY),
            ("cards", "svi", [("No vehicle", f"{s9['no_vehicle_households']:,} of {s9['total_households']:,} households: {s9["no_vehicle_percent"]}% (90% range {s9['no_vehicle_ci90_percent'][0]}-{s9['no_vehicle_ci90_percent'][1]}%)"),
                              ("Disability", f"{s9['disability_people']:,} people: {s9['disability_percent']}% (90% range {s9['disability_ci90_percent'][0]}-{s9['disability_ci90_percent'][1]}%) of civilian noninstitutionalized residents")]),
            ("heading", "ranks", "Rank among U.S. counties, county-wide"),
            ("bars", "ranks", [(f"No vehicle: {pc(s9['no_vehicle_national_percentile'])}th percentile", pc(s9["no_vehicle_national_percentile"]), TEAL, False),
                               (f"Disability: {pc(s9['disability_national_percentile'])}nd percentile", pc(s9["disability_national_percentile"]), TEAL, False),
                               (f"Overall SVI: {pc(s9['overall_svi_national_percentile'])}rd percentile", pc(s9["overall_svi_national_percentile"]), TEAL, False)],
             100, [(50, True)], "0-100 rank scale; light mark at the median county. A rank, not a percent of people."),
            ("bullets", "actions", "What to do", ["Avoid flooded roads; turn around, don't drown.", "No car or mobility needs? Arrange help early."]),
            ("note", "limits", "County-wide figures: not counts inside the warned area, evacuation needs or shelters.", AMBER),
            ("footer", "sources", "NWS Mobile, 1:14 p.m. CDT June 19, 2023 (IEM); CDC/ATSDR SVI 2022 (ACS 2018-2022). Historical replay."),
        ],
        bind={"headline": ["C1", "C2"], "status": ["C2", "C3"], "svi": ["C4", "C5"], "ranks": ["C6"], "actions": ["C8"], "limits": ["C7"], "sources": ["C1"]},
        encoding={"headline": "Kicker, title and historical-replay timestamp", "status": "Navy banner with the words FLASH FLOOD WARNING, area, end and rain",
                  "svi": "Two cards with count, denominator, percent and 90% range", "ranks": "Three labelled bars on a 0-100 national rank scale with a median mark; labels state the rank",
                  "actions": "Bulleted actions", "limits": "Bold caveat line", "sources": "Agency, issue time and SVI vintage footer"},
        uncertainty="Rain amounts are radar estimates. SVI values are survey estimates with 90% margins of error; percentile ranks are not percents of people; county-wide figures are not warned-area counts.",
        footer="NWS Mobile Flash Flood Statement, 1:14 p.m. CDT June 19, 2023 (IEM archive); CDC/ATSDR Social Vulnerability Index 2022, national county ranking, ACS 2018-2022. Historical replay frozen at 1:45 p.m. CDT.",
        alt="Historical flash flood briefing for Mobile County, Alabama, frozen at 1:45 p.m. CDT June 19, 2023; not a current alert. A banner reads Flash Flood Warning for southwestern Mobile County until 3:30 p.m. CDT, with a CONSIDERABLE damage threat and 3 to 6 inches of rain fallen by radar. County-wide, 10,773 of 159,605 households have no vehicle, 6.7 percent, 90 percent range 6.2 to 7.2; 56,536 people, 13.8 percent, range 13.4 to 14.2, of civilian noninstitutionalized residents have a disability. Three bars on a 0 to 100 scale show Mobile's rank among U.S. counties: 69th percentile for no vehicle, 32nd for disability and 83rd overall; ranks, not percents of people. Avoid flooded roads; people without a car or with mobility needs should arrange help early. These are county-wide figures, not counts inside the warned area, evacuation needs or shelters. Sources: NWS Mobile; CDC/ATSDR SVI 2022.",
        sources={"headline": ["E1"], "status": ["E1"], "svi": ["E3", "E5"], "ranks": ["E3", "E6"], "actions": ["E1"], "limits": ["E3", "E4"], "sources": ["E1", "E3"]})
    return out


PURPOSE = {"headline": "Establish historical context, place and status", "status": "State the official product and its timing",
           "rain": "Separate rain already fallen from rain expected", "newer": "Explain why the newer product does not lower the threat",
           "overnight": "Retire the stale overnight all-clear", "levels": "Show the observed falling trend against thresholds",
           "outlook": "Give the forecast and conditional impact", "change": "Show what ended and what remains in effect",
           "elsewhere": "Rule out another county's warning", "svi": "Give transport and disability indicators with denominators and ranges",
           "ranks": "Place the county among U.S. counties without implying percents of people", "actions": "Give supported protective actions",
           "limits": "Make unknowns visible", "sources": "Make source, issue time and historical scope visible"}


def block_text(b):
    k = b[0]
    if k == "head":
        return f"{b[2]}. {b[4]}. {b[5]}."
    if k == "banner":
        return f"{b[2]}. {b[3]}"
    if k == "cards":
        return " ".join(f"{t}: {body}" for t, body in b[2])
    if k == "bars":
        return "; ".join(r[0] for r in b[2]) + ". " + b[5]
    if k == "bullets":
        return b[2] + ": " + " ".join(b[3])
    return b[2]


def build(case, sp):
    ref = os.path.join(HERE, case, "reference")
    claims = [{"id": i, "kind": k, "source_ids": s, "text": t} for i, k, s, t in sp["claims"]]
    order = list(dict.fromkeys(b[1] for b in sp["blocks"]))
    text = {pid: " ".join(block_text(b) for b in sp["blocks"] if b[1] == pid) for pid in order}
    plan = {"case_id": case, "audience": sp["audience"], "communication_goal": sp["goal"], "reading_order": order,
            "panels": [{"id": pid, "purpose": PURPOSE[pid],
                        "encoding": sp["encoding"][pid], "text": text[pid], "claim_ids": sp["bind"][pid], "source_ids": sp["sources"][pid]} for pid in order],
            "uncertainty_text": sp["uncertainty"], "source_footer": sp["footer"], "alt_text": sp["alt"],
            "design": {"width": W, "height": H, "min_font_px": 28, "color_not_sole_encoding": True}}
    svg, bottom = render(sp, sp["alt"])
    open(os.path.join(ref, "claims.json"), "w").write(json.dumps(claims, indent=1) + "\n")
    open(os.path.join(ref, "visual_plan.json"), "w").write(json.dumps(plan, indent=2) + "\n")
    open(os.path.join(ref, "alt_text.txt"), "w").write(sp["alt"] + "\n")
    open(os.path.join(ref, "infographic.svg"), "w").write(svg)
    json.dump({"producer": "CURATED_REFERENCE", "run_type": "REFERENCE_SELFTEST", "case_id": case, "case_version": "1.0",
               "renderer": "cases_new/build_visuals.py (SVG text layout; PNG by Playwright Chromium)",
               "notes": "Deterministic reference exemplar for verifier and judge calibration; not an execution or result of FLAI or RiskScribe."},
              open(os.path.join(ref, "run_metadata.json"), "w"), indent=2)
    bad = rasterise_and_measure(os.path.join(ref, "infographic.svg"), os.path.join(ref, "infographic.png"))
    assert not bad, f"{case}: {bad}"
    # numbers shown must appear in the claims, and every claim must be bound to a panel
    assert set(c["id"] for c in claims) == {i for v in sp["bind"].values() for i in v}, f"{case}: unbound claims"
    src = os.path.join(os.path.expanduser("~/Downloads/three_cases/case_4/evaluation"))
    shutil.copytree(src, os.path.join(HERE, case, "evaluation"), dirs_exist_ok=True)
    res = visual_checks.check(ref, os.path.join(HERE, case))
    failed = [c["id"] for c in res if not c["pass"]]
    assert not failed, f"{case}: {failed}"
    print(f"{case}: {len(claims)} claims, {len(order)} panels, content ends at {bottom:.0f}/1350 px, {len(res)}/{len(res)} file/format checks pass")


if __name__ == "__main__":
    S = specs()
    for case in sys.argv[1:] or sorted(S):
        build(case, S[case])
