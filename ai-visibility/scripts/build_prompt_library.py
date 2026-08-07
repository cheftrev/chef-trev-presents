#!/usr/bin/env python3
"""
build_prompt_library.py
Regenerates 01-prompt-library/prompt-library.md from the canonical prompts.csv.

The CSV is the single source of truth. Never hand-edit the markdown — edit the
CSV and re-run this script so the two can't drift.

Usage:
    python3 ai-visibility/scripts/build_prompt_library.py
"""
import csv
import os
from collections import defaultdict, Counter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # ai-visibility/
CSV_PATH = os.path.join(ROOT, "01-prompt-library", "prompts.csv")
MD_PATH = os.path.join(ROOT, "01-prompt-library", "prompt-library.md")

# Preserve the category order the business thinks in, not alphabetical.
CATEGORY_ORDER = [
    "Private Chef", "Catering", "Corporate Events", "Birthday Parties",
    "Wellness Events", "Luxury Experiences", "Team Building", "Farm-to-table",
    "Date Night", "Anniversary", "Supper Club", "Immersive Dining",
    "Dinner Party", "Event Catering", "LA Recommendations", "Highland Park",
    "Pasadena", "Wedding Events", "Brand Activations", "Creative Events",
]


def load():
    with open(CSV_PATH, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    rows = load()
    by_cat = defaultdict(list)
    for r in rows:
        by_cat[r["category"]].append(r)

    cats = [c for c in CATEGORY_ORDER if c in by_cat]
    cats += [c for c in by_cat if c not in CATEGORY_ORDER]  # any stragglers

    pri = Counter(r["priority"] for r in rows)
    out = []
    out.append("# Prompt Library — Chef Trev Presents\n")
    out.append(
        "> **Generated file — do not edit by hand.** The source of truth is "
        "[`prompts.csv`](./prompts.csv). Edit that, then run "
        "`python3 ai-visibility/scripts/build_prompt_library.py` to rebuild this page.\n"
    )
    out.append(
        f"**{len(rows)} prompts** across **{len(cats)} categories** — the real "
        "questions Los Angeles buyers type into ChatGPT, Gemini, Claude, "
        "Perplexity, and Google AI Overviews when they need what Chef Trev "
        "Presents sells. Each is a test we want to win.\n"
    )
    out.append(
        f"Priority mix: **{pri.get('High',0)} High · {pri.get('Medium',0)} "
        f"Medium · {pri.get('Low',0)} Low.** Priority reflects buying intent × "
        "fit with a Chef Trev offering. `out-of-scope-demand` prompts are real "
        "searches we *deliberately* don't serve (e.g. alcohol/wine pairings) — "
        "tracked so we can see that demand and decide how to answer it, not to win it.\n"
    )

    # Table of contents
    out.append("## Categories\n")
    for c in cats:
        anchor = c.lower().replace(" ", "-").replace("/", "").replace("&", "")
        out.append(f"- [{c}](#{anchor}) ({len(by_cat[c])})")
    out.append("")

    # Per-category sections
    for c in cats:
        out.append(f"\n## {c}\n")
        # small facts line
        markets = ", ".join(sorted({r["market"] for r in by_cat[c]}))
        out.append(f"*Markets touched: {markets}*\n")
        out.append("| ID | Prompt | Persona | Intent | Priority | Target offering |")
        out.append("|----|--------|---------|--------|----------|-----------------|")
        for r in by_cat[c]:
            prompt = r["prompt_text"].replace("|", "\\|")
            out.append(
                f"| `{r['prompt_id']}` | {prompt} | {r['persona']} | "
                f"{r['intent']} | {r['priority']} | {r['target_offering']} |"
            )
        out.append("")

    with open(MD_PATH, "w", encoding="utf-8") as f:
        f.write("\n".join(out).rstrip() + "\n")
    print(f"Wrote {MD_PATH} ({len(rows)} prompts, {len(cats)} categories)")


if __name__ == "__main__":
    main()
