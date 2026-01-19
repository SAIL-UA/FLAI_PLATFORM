import json
from pathlib import Path
from collections import Counter

THEME_NAMES = {
    0: "Unrelated",
    1: "Trust_Credibility",
    2: "Info_Quality",
    3: "Clarity_Jargon",
    4: "Needs_PreFlood",
    5: "Needs_DuringFlood",
    6: "Needs_PostFlood",
    7: "Reported_Behavior",
}

def load_stats(path_str):
    path = Path(path_str)
    theme_counts = Counter()
    sentiment_counts = Counter()
    total = 0
    noise = 0

    with path.open("r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                rec = json.loads(line)
            except json.JSONDecodeError:
                noise += 1
                total += 1
                continue

            total += 1
            theme_id = rec.get("theme_id")
            sentiment_id = rec.get("sentiment_id")

            if theme_id is None or theme_id == 0:
                noise += 1
                continue  # skip noise / unrelated

            theme_name = THEME_NAMES.get(theme_id, f"Theme_{theme_id}")
            theme_counts[theme_name] += 1

            if isinstance(sentiment_id, int) and 1 <= sentiment_id <= 5:
                sentiment_counts[sentiment_id] += 1

    relevant = total - noise
    print(json.dumps({
        "theme_counts": theme_counts,
        "sentiment_counts": sentiment_counts,
        "total": total,
        "relevant": relevant
    }, indent=2))

if __name__ == "__main__":
    load_stats("../final_themes_with_sentiment.jsonl")
