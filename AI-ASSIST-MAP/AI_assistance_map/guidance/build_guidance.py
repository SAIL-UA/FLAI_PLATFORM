"""Fetch standard public flood-safety guidance (NWS, CDC) as plain text for FLAI's answer context.

    python3 AI_assistance_map/guidance/build_guidance.py      (from AI-ASSIST-MAP/)

Writes AI_assistance_map/guidance/guidance.json: one entry per page with url, title, retrieval time and the page's main text
(navigation removed). This is generic methodological guidance, not event data: it says what a watch and a warning
mean, what to do during a flood, what flash flood guidance (FFG) is, and how to plan evacuation for people with
disabilities. Same pages as the generic guidance in Shenglin's evaluation packets.
"""
import datetime as dt, html.parser, json, os, re, urllib.request

PAGES = {
    "nws_flood_safety": "https://www.weather.gov/safety/flood",
    "nws_flood_during": "https://www.weather.gov/safety/flood-during",
    "nws_watch_vs_warning": "https://www.weather.gov/safety/flood-watch-warning",
    "nws_flash_flood_guidance": "https://www.weather.gov/ohrfc/ffg",
    "cdc_accessible_evacuation": "https://www.cdc.gov/disability-emergency-preparedness/people-with-disabilities/sheltering-and-evacuating.html",
}
MAX_CHARS = 3000


class Text(html.parser.HTMLParser):
    """Text of <main> (or the body without nav/header/footer/script)."""
    SKIP = {"script", "style", "nav", "header", "footer", "noscript", "svg", "form"}

    def __init__(self):
        super().__init__()
        self.depth_skip, self.in_main, self.parts, self.main_parts, self.title = 0, 0, [], [], ""
        self._t = False

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self.depth_skip += 1
        if tag == "main" or dict(attrs).get("id") in ("content", "main-content", "main"):
            self.in_main += 1
        if tag == "title":
            self._t = True
        if tag in ("p", "li", "h1", "h2", "h3", "h4", "br", "tr"):
            (self.main_parts if self.in_main else self.parts).append("\n")

    def handle_endtag(self, tag):
        if tag in self.SKIP and self.depth_skip:
            self.depth_skip -= 1
        if tag == "title":
            self._t = False

    def handle_data(self, data):
        if self._t:
            self.title += data
        elif not self.depth_skip and data.strip():
            (self.main_parts if self.in_main else self.parts).append(data.strip() + " ")


def page_text(url):
    raw = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "flai-guidance-fetch"}), timeout=60).read()
    p = Text()
    p.feed(raw.decode("utf-8", errors="replace"))
    txt = "".join(p.main_parts or p.parts)
    lines = [re.sub(r"\s+", " ", l).strip() for l in txt.split("\n")]
    lines = [l for l in lines if len(l) > 25]          # drop menu items and short labels
    return p.title.strip(), "\n".join(lines)[:MAX_CHARS]


def main():
    out = {}
    now = dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%MZ")
    for key, url in PAGES.items():
        title, text = page_text(url)
        out[key] = {"url": url, "title": title, "retrieved_utc": now, "text": text}
        print(f"{key}: {len(text)} chars")
    json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "guidance.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
