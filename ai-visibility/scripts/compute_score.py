#!/usr/bin/env python3
"""
compute_score.py — turn scorecard rows into the AI Visibility Score.

Computes the three OBJECTIVE, scorecard-derived components:
    Mention Frequency, Competitive Share of Voice, Citation Quality.
The other seven components come from human judgment (the audits), so you pass
them in a small JSON. With that, it prints the full weighted 0-100 score,
dashboard-ready. Also does N->Y / Y->N change detection between runs.

See 06-visibility-score/scoring-framework.md for the definitions.

Usage:
  python3 ai-visibility/scripts/compute_score.py --run-id 2026-09
  python3 ai-visibility/scripts/compute_score.py --run-id 2026-09 --audit reports/2026-09-audit.json
  python3 ai-visibility/scripts/compute_score.py --diff 2026-08 2026-09
"""
import argparse
import csv
import json
import os
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SCORECARD = os.path.join(ROOT, "02-scorecard", "visibility-scorecard.csv")
PROMPTS = os.path.join(ROOT, "01-prompt-library", "prompts.csv")

WEIGHTS = {
    "Mention Frequency": 0.20, "Competitive Share of Voice": 0.15,
    "Local Authority": 0.12, "Citation Quality": 0.10, "Review Strength": 0.10,
    "Brand Consistency": 0.08, "Website Coverage": 0.08, "Topical Authority": 0.07,
    "Trust Signals": 0.05, "Freshness": 0.05,
}
AUTO = {"Mention Frequency", "Competitive Share of Voice", "Citation Quality"}
POSITION_SCORE = {"1": 100, "2": 80, "3": 60, "4": 40, "5": 40}


def load(run_id):
    with open(SCORECARD, newline="", encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["run_id"] == run_id]
    return [r for r in rows if r.get("confidence", "") != "Low"]  # exclude NOT-TESTED


def priority_map():
    with open(PROMPTS, newline="", encoding="utf-8") as f:
        return {r["prompt_id"]: r["priority"] for r in csv.DictReader(f)}


def mention_frequency(rows, prio):
    hi = [r for r in rows if prio.get(r["prompt_id"]) == "High"]
    if not hi:
        return 0.0, "no High-priority rows"
    y = sum(1 for r in hi if r["mentioned"] == "Y")
    return 100 * y / len(hi), f"{y}/{len(hi)} High-priority tests mentioned us"


def share_of_voice(rows):
    ours = sum(1 for r in rows if r["mentioned"] == "Y")
    comp = 0
    for r in rows:
        names = [c.strip() for c in r.get("competitors_mentioned", "").split(";") if c.strip()]
        comp += len(names)
    denom = ours + comp
    if denom == 0:
        return 0.0, "no mentions of anyone"
    return 100 * ours / denom, f"{ours} ours vs {comp} competitor mentions"


def citation_quality(rows):
    mentioned = [r for r in rows if r["mentioned"] == "Y"]
    if not mentioned:
        return 0.0, "not mentioned anywhere"
    pos = []
    for r in mentioned:
        rp = str(r.get("rank_position", "")).strip()
        pos.append(POSITION_SCORE.get(rp, 50))  # mentioned-but-unranked -> 50
    position_score = sum(pos) / len(pos)
    ctp = sum(1 for r in mentioned if r.get("ctp_source_cited") == "Y")
    ctp_rate = 100 * ctp / len(mentioned)
    score = 0.5 * position_score + 0.5 * ctp_rate
    return score, f"pos={position_score:.0f}, own-source-cited={ctp_rate:.0f}%"


def total_score(components):
    return sum(components[k] * WEIGHTS[k] for k in WEIGHTS if k in components)


def band(score):
    for hi, label in [(30, "Emerging"), (50, "Building"), (70, "Competitive"),
                      (85, "Strong"), (101, "Dominant")]:
        if score <= hi:
            return label
    return "Dominant"


def cmd_score(args):
    rows = load(args.run_id)
    if not rows:
        print(f"No rows for run_id={args.run_id}. Run the harness first.")
        return
    prio = priority_map()
    comp, notes = {}, {}
    comp["Mention Frequency"], notes["Mention Frequency"] = mention_frequency(rows, prio)
    comp["Competitive Share of Voice"], notes["Competitive Share of Voice"] = share_of_voice(rows)
    comp["Citation Quality"], notes["Citation Quality"] = citation_quality(rows)

    audit = {}
    if args.audit and os.path.exists(args.audit):
        with open(args.audit) as f:
            audit = json.load(f)
    for k in WEIGHTS:
        if k not in AUTO:
            comp[k] = float(audit.get(k, 0))

    print(f"\nAI Visibility Score — run {args.run_id}\n" + "=" * 42)
    for k in WEIGHTS:
        tag = "(auto)" if k in AUTO else "(audit)" if k in audit else "(missing→0)"
        n = f"  {notes[k]}" if k in notes else ""
        print(f"  {k:<28} {comp.get(k,0):5.1f} × {WEIGHTS[k]:.2f} = "
              f"{comp.get(k,0)*WEIGHTS[k]:4.1f}  {tag}{n}")
    have_audit = bool(audit)
    total = total_score(comp)
    print("-" * 42)
    if have_audit:
        print(f"  TOTAL{'':23} {total:5.1f} / 100   → {band(total)}")
    else:
        auto_only = sum(comp[k] * WEIGHTS[k] for k in AUTO)
        print(f"  Auto components only: {auto_only:.1f} pts of "
              f"{sum(WEIGHTS[k] for k in AUTO)*100:.0f} possible.")
        print("  Pass --audit <json> with the 7 audit sub-scores for the full score.")
        print("  audit json keys:", [k for k in WEIGHTS if k not in AUTO])


def cmd_diff(args):
    a, b = args.diff
    ra = {r["prompt_id"] + "|" + r["platform"]: r for r in load(a)}
    rb = {r["prompt_id"] + "|" + r["platform"]: r for r in load(b)}
    gained, lost = [], []
    for k, r in rb.items():
        if k in ra:
            if ra[k]["mentioned"] == "N" and r["mentioned"] == "Y":
                gained.append(k)
            elif ra[k]["mentioned"] == "Y" and r["mentioned"] == "N":
                lost.append(k)
    print(f"\nChange detection: {a} → {b}\n" + "=" * 34)
    print(f"  NEW WINS (N→Y): {len(gained)}")
    for k in gained:
        print("    + " + k)
    print(f"  LOST GROUND (Y→N): {len(lost)}")
    for k in lost:
        print("    - " + k)
    if not gained and not lost:
        print("  No mention-state changes between these runs.")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--run-id")
    ap.add_argument("--audit", help="JSON with the 7 audit sub-scores (0-100)")
    ap.add_argument("--diff", nargs=2, metavar=("RUN_A", "RUN_B"))
    args = ap.parse_args()
    if args.diff:
        cmd_diff(args)
    elif args.run_id:
        cmd_score(args)
    else:
        ap.print_help()


if __name__ == "__main__":
    main()
