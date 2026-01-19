import json
import argparse
from pathlib import Path
from collections import Counter
import matplotlib.pyplot as plt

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

def load_stats(path: Path):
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
    return theme_counts, sentiment_counts, total, noise, relevant

def plot_theme_distribution(theme_counts, relevant, output_prefix="theme_distribution"):
    themes = list(theme_counts.keys())
    counts = [theme_counts[t] for t in themes]
    percents = [(c / relevant) * 100 if relevant else 0 for c in counts]

    plt.figure(figsize=(10, 5))
    bars = plt.bar(themes, percents, color="#4DA8DA")

    # Set dynamic y-limit so labels never go outside the figure
    plt.ylim(0, max(percents) * 1.20)

    # Add percentage labels
    for bar, pct in zip(bars, percents):
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            height + (max(percents) * 0.02),
            f"{pct:.2f}%",
            ha="center",
            va="bottom",
            fontsize=10,
        )

    # plt.title("Thematic Code Distribution (Percent of Relevant Comments)")
    # plt.xlabel("Theme")
    plt.ylabel("Percentage (%)")
    plt.xticks(rotation=30, ha="right", fontsize=12)
    plt.tight_layout()
    plt.savefig(f"{output_prefix}.png", dpi=300)
    plt.close()



def plot_sentiment_distribution(sentiment_counts, relevant, output_prefix="sentiment_distribution"):
    sentiment_ids = sorted(sentiment_counts.keys())
    counts = [sentiment_counts[s] for s in sentiment_ids]
    percents = [(c / relevant) * 100 if relevant else 0 for c in counts]

    labels = [str(s) for s in sentiment_ids]

    plt.figure(figsize=(8, 4))
    bars = plt.bar(labels, percents, color="#F4A261")

    # Set dynamic y-limit so labels never go outside the figure
    plt.ylim(0, max(percents) * 1.20)

    # Add percentage labels
    for bar, pct in zip(bars, percents):
        height = bar.get_height()
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            height + (max(percents) * 0.02),
            f"{pct:.2f}%",
            ha="center",
            va="bottom",
            fontsize=10,
        )

    # plt.title("Sentiment Distribution (Percent of Relevant Comments)")
    plt.xlabel("Sentiment Value")
    plt.ylabel("Percentage (%)")
    plt.tight_layout()
    plt.savefig(f"{output_prefix}.png", dpi=300)
    plt.close()

def main():
    parser = argparse.ArgumentParser(
        description="Plot theme and sentiment distributions from final JSONL."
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

    theme_counts, sentiment_counts, total, noise, relevant = load_stats(path)

    print("---- Data Overview ----")
    print(f"Total comments processed: {total}")
    print(f"Noise / Unrelated comments: {noise}")
    print(f"Relevant comments: {relevant}\n")

    print("Theme counts:", theme_counts)
    print("Sentiment counts:", sentiment_counts)

    plot_theme_distribution(theme_counts, relevant)
    plot_sentiment_distribution(sentiment_counts, relevant)

    print("\nSaved figures:")
    print("  theme_distribution.png")
    print("  sentiment_distribution.png")

if __name__ == "__main__":
    main()
