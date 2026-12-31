"""Instamart discount study: counts and charts from the two data files.

Run:  pip install pandas matplotlib
      python analysis.py
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

plt.rcParams["svg.fonttype"] = "none"
plt.rcParams["font.family"] = ["Arial", "Helvetica", "DejaVu Sans", "sans-serif"]
plt.rcParams["svg.hashsalt"] = "instamart"
DARK, YELLOW, GREY = "#1D2B26", "#F2B632", "#A9B5AB"


def bar_chart(counts, title, path):
    """Horizontal bars, largest on top, with the count and share on each."""
    counts = counts.sort_values()
    total = counts.sum()
    colors = [GREY] * (len(counts) - 1) + [YELLOW]
    fig, ax = plt.subplots(figsize=(9, 0.6 * len(counts) + 1.4))
    ax.barh(counts.index, counts.values, color=colors)
    for y, n in enumerate(counts.values):
        ax.text(n + counts.max() * 0.015, y, f"{n} ({n / total:.0%})", va="center", color=DARK)
    ax.set_title(title, loc="left", color=DARK, fontweight="bold", pad=14)
    ax.set_xlim(0, counts.max() * 1.18)
    ax.xaxis.set_visible(False)
    ax.spines[["top", "right", "bottom", "left"]].set_visible(False)
    ax.tick_params(left=False)
    fig.tight_layout()
    fig.savefig(path, facecolor="white", metadata={"Date": None})
    plt.close(fig)


reviews = pd.read_csv("data/review_themes.csv")
survey = pd.read_csv("data/survey_summary.csv")

# Reviews: how often did my theme and Claude's theme match?
match = reviews["my_theme"] == reviews["claude_theme"]
print(f"Reviews: {len(reviews)}")
print(f"Themes matched: {match.sum()} ({match.mean():.0%})\n")

themes = reviews["final_theme"].value_counts()
print("Final themes\n" + themes.to_string() + "\n")
print("Themes by star rating\n" + pd.crosstab(reviews["final_theme"], reviews["stars"]).to_string() + "\n")

# Survey: every question should add up to the 36 valid users.
assert (survey.groupby("question")["people"].sum() == 36).all()
stopped = survey[survey["question"] == "If discounts stopped"].set_index("answer")["people"]
print("If discounts stopped\n" + stopped.to_string())

bar_chart(stopped, "If Instamart stopped discounts (36 users)", "charts/if_discounts_stopped.svg")
bar_chart(themes, "What 199 reviews were mainly about", "charts/review_themes.svg")
