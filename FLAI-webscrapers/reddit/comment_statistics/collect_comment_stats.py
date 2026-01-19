import json
import argparse
from pathlib import Path
from collections import Counter

# Map theme_id -> readable name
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

def analyze_file(path: Path):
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

            # Theme handling
            if theme_id is None or theme_id == 0:
                noise += 1
                theme_counts["Unrelated"] += 1
                continue  # treat as noise; skip from relevant stats

            theme_name = THEME_NAMES.get(theme_id, f"Theme_{theme_id}")
            theme_counts[theme_name] += 1

            # Sentiment handling (only for relevant comments)
            if isinstance(sentiment_id, int) and 1 <= sentiment_id <= 5:
                sentiment_counts[sentiment_id] += 1
            else:
                sentiment_counts["missing"] += 1

    relevant = total - noise

    print("---- Data Overview ----")
    print(f"Total comments processed: {total}\n")

    # Thematic counts (only relevant themes)
    print("---- Thematic Code Counts (Frequency) ----")
    print("theme_name")
    for theme_name, count in theme_counts.items():
        if theme_name == "Unrelated":
            continue
        print(f"{theme_name:16} {count}")
    print()

    # Thematic percentages
    print("---- Thematic Code Percentages (Distribution) ----")
    print("theme_name")
    for theme_name, count in theme_counts.items():
        if theme_name == "Unrelated":
            continue
        pct = (count / relevant * 100) if relevant else 0.0
        print(f"{theme_name:16} {pct:5.2f}")
    print()

    # Sentiment counts
    print("---- Sentiment Counts (Relevant Only) ----")
    print("sentiment_id")
    for s in range(1, 6):
        count = sentiment_counts.get(s, 0)
        print(f"{s}: {count}")
    if "missing" in sentiment_counts:
        print(f"missing: {sentiment_counts['missing']}")
    print()

    # Sentiment percentages
    print("---- Sentiment Percentages (Relevant Only) ----")
    for s in range(1, 6):
        count = sentiment_counts.get(s, 0)
        pct = (count / relevant * 100) if relevant else 0.0
        print(f"{s}: {pct:5.2f}")
    print()

def main():
    parser = argparse.ArgumentParser(
        description="Summarize theme and sentiment distributions from final JSONL."
    )
    parser.add_argument(
        "--input",
        required=True,
        help="Path to JSONL file with theme_id and sentiment_id fields.",
    )
    args = parser.parse_args()

    path = Path(args.input)
    if not path.exists():
        raise SystemExit(f"Input file not found: {path}")

    analyze_file(path)

if __name__ == "__main__":
    main()
