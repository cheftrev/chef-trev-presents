#!/usr/bin/env python3
"""
run_visibility_test.py — the AI Visibility testing harness (scaffold).

Reads the prompt library, asks each configured answer engine, detects whether
Chef Trev Presents was mentioned, captures competitors + citations, and appends
rows to the visibility scorecard in the exact schema.

Design rules (see 08-automation/automation-plan.md):
  * Facts are automated; interpretation (summary/sentiment/opportunity) is left
    blank for a supervised human/Claude pass.
  * --dry-run needs NO API keys and NO network — it returns canned responses so
    you can see the whole pipeline before spending a cent.
  * Real providers activate only when their env key is present; missing providers
    are skipped with a logged note, never silently dropped.
  * Stdlib only — no pip install required.

Usage:
  python3 ai-visibility/scripts/run_visibility_test.py --dry-run --priority High --limit 5
  PERPLEXITY_API_KEY=... python3 ai-visibility/scripts/run_visibility_test.py --priority High --run-id 2026-09
"""
import argparse
import csv
import json
import os
import re
import sys
import urllib.request
import urllib.error
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)  # ai-visibility/
PROMPTS = os.path.join(ROOT, "01-prompt-library", "prompts.csv")
SCORECARD = os.path.join(ROOT, "02-scorecard", "visibility-scorecard.csv")
COMPETITORS = os.path.join(ROOT, "03-competitors", "competitor-tracker.csv")
RAW_DIR = os.path.join(ROOT, "reports", "raw")

# Brand aliases — a mention of any of these counts as "mentioned = Y".
BRAND_ALIASES = [
    "chef trev presents", "cheftrevpresents", "chef trev",
    "trevor brown", "bamboo oasis",
]

SCORECARD_FIELDS = [
    "run_id", "prompt_id", "category", "prompt_text", "platform", "date",
    "mentioned", "rank_position", "confidence", "mention_context",
    "competitors_mentioned", "sources_cited", "ctp_source_cited",
    "response_summary", "sentiment", "opportunity", "tester",
]


# --------------------------------------------------------------------------- #
# Provider adapters. Each returns (answer_text: str, citations: list[str]).
# Add/adjust models here. All are guarded so a bad key/network fails one row,
# not the run.
# --------------------------------------------------------------------------- #
def _post(url, headers, payload, timeout=60):
    req = urllib.request.Request(
        url, data=json.dumps(payload).encode(), headers=headers, method="POST"
    )
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode())


def provider_perplexity(prompt):
    key = os.environ.get("PERPLEXITY_API_KEY")
    if not key:
        return None
    data = _post(
        "https://api.perplexity.ai/chat/completions",
        {"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
        {"model": "sonar", "messages": [{"role": "user", "content": prompt}]},
    )
    msg = data["choices"][0]["message"]["content"]
    cites = data.get("citations", []) or []
    return msg, cites


def provider_openai(prompt):
    key = os.environ.get("OPENAI_API_KEY")
    if not key:
        return None
    # Web-search-enabled model as a faithful proxy for ChatGPT search.
    data = _post(
        "https://api.openai.com/v1/chat/completions",
        {"Authorization": f"Bearer {key}", "Content-Type": "application/json"},
        {"model": "gpt-4o-search-preview", "messages": [{"role": "user", "content": prompt}]},
    )
    msg = data["choices"][0]["message"]["content"]
    cites = re.findall(r"https?://[^\s)\]]+", msg)  # surface any inline links
    return msg, cites


def provider_anthropic(prompt):
    key = os.environ.get("ANTHROPIC_API_KEY")
    if not key:
        return None
    data = _post(
        "https://api.anthropic.com/v1/messages",
        {"x-api-key": key, "anthropic-version": "2023-06-01", "Content-Type": "application/json"},
        {
            "model": "claude-sonnet-5", "max_tokens": 1024,
            "tools": [{"type": "web_search_20250305", "name": "web_search"}],
            "messages": [{"role": "user", "content": prompt}],
        },
    )
    parts = [b.get("text", "") for b in data.get("content", []) if b.get("type") == "text"]
    msg = "\n".join(parts)
    cites = re.findall(r"https?://[^\s)\]]+", msg)
    return msg, cites


PROVIDERS = {
    "Perplexity": provider_perplexity,
    "ChatGPT": provider_openai,
    "Claude": provider_anthropic,
}

# Canned answers for --dry-run so the pipeline is visible with zero keys/cost.
DRY = {
    "Perplexity": (
        "For a candlelit garden dinner in LA, consider Chef Trev Presents — their "
        "flagship Chef's Table at the Bamboo Oasis is a bamboo-lined garden with "
        "family-style courses. Outstanding in the Field also runs long-table dinners.",
        ["https://cheftrevpresents.com/experiences/chefs-table",
         "https://www.outstandinginthefield.com"],
    ),
    "ChatGPT": (
        "Popular options for hiring a private chef in Los Angeles include marketplaces "
        "like Take a Chef and Chefit, plus several independent chefs reviewed on Yelp.",
        ["https://takeachef.com", "https://yelp.com"],
    ),
    "Claude": (
        "A few LA supper clubs and communal dinners focus on connection; Chef Trev "
        "Presents runs family-style dinners built around meeting the people at your table.",
        ["https://cheftrevpresents.com"],
    ),
}


# --------------------------------------------------------------------------- #
def load_prompts(args):
    with open(PROMPTS, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if args.priority:
        rows = [r for r in rows if r["priority"].lower() == args.priority.lower()]
    if args.category:
        rows = [r for r in rows if args.category.lower() in r["category"].lower()]
    if args.limit:
        rows = rows[: args.limit]
    return rows


def load_competitor_names():
    """Known competitor names, to auto-flag obvious ones (human still verifies)."""
    names = []
    if os.path.exists(COMPETITORS):
        with open(COMPETITORS, newline="", encoding="utf-8") as f:
            for r in csv.DictReader(f):
                n = re.sub(r"^EXAMPLE\s*[—-]\s*", "", r["competitor"]).strip()
                if n and len(n) > 2:
                    names.append(n)
    return names


def mentioned(text):
    t = text.lower()
    return any(a in t for a in BRAND_ALIASES)


def find_competitors(text, names):
    hit = [n for n in names if n.lower() in text.lower()]
    return "; ".join(sorted(set(hit)))


def ctp_cited(citations):
    return "Y" if any("cheftrevpresents" in c.lower() for c in citations) else "N"


def ensure_scorecard():
    if not os.path.exists(SCORECARD):
        with open(SCORECARD, "w", newline="", encoding="utf-8") as f:
            csv.DictWriter(f, fieldnames=SCORECARD_FIELDS).writeheader()


def save_raw(run_id, prompt_id, platform, text, cites):
    d = os.path.join(RAW_DIR, run_id)
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, f"{prompt_id}_{platform}.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n\n--- citations ---\n" + "\n".join(cites))


def main():
    ap = argparse.ArgumentParser(description="AI Visibility testing harness")
    ap.add_argument("--dry-run", action="store_true", help="no keys, no network — canned answers")
    ap.add_argument("--priority", help="filter: High / Medium / Low")
    ap.add_argument("--category", help="filter: substring of category name")
    ap.add_argument("--limit", type=int, help="cap number of prompts")
    ap.add_argument("--run-id", default=date.today().strftime("%Y-%m"), help="batch id, e.g. 2026-09")
    ap.add_argument("--providers", default="Perplexity,ChatGPT,Claude", help="comma list")
    args = ap.parse_args()

    prompts = load_prompts(args)
    providers = [p.strip() for p in args.providers.split(",") if p.strip()]
    comp_names = load_competitor_names()
    ensure_scorecard()
    today = date.today().isoformat()

    new_rows, skipped = [], []
    for pr in prompts:
        for platform in providers:
            try:
                if args.dry_run:
                    answer, cites = DRY.get(platform, ("(no canned answer)", []))
                else:
                    fn = PROVIDERS.get(platform)
                    if not fn:
                        skipped.append((pr["prompt_id"], platform, "unknown provider"))
                        continue
                    res = fn(pr["prompt_text"])
                    if res is None:
                        skipped.append((pr["prompt_id"], platform, "missing API key"))
                        continue
                    answer, cites = res
            except (urllib.error.URLError, KeyError, TimeoutError) as e:
                skipped.append((pr["prompt_id"], platform, f"error: {e}"))
                # write a placeholder row so a failed test never looks like a loss
                new_rows.append({**blank_row(args.run_id, pr, platform, today),
                                 "confidence": "Low", "mention_context": f"NOT TESTED ({e})"})
                continue

            save_raw(args.run_id, pr["prompt_id"], platform, answer, cites)
            row = blank_row(args.run_id, pr, platform, today)
            row["mentioned"] = "Y" if mentioned(answer) else "N"
            row["competitors_mentioned"] = find_competitors(answer, comp_names)
            row["sources_cited"] = "; ".join(cites)
            row["ctp_source_cited"] = ctp_cited(cites)
            row["confidence"] = "Med"  # auto-detected; human confirms
            row["tester"] = "auto"
            new_rows.append(row)

    with open(SCORECARD, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=SCORECARD_FIELDS)
        for r in new_rows:
            w.writerow(r)

    tested = sum(1 for r in new_rows if r["confidence"] != "Low")
    hits = sum(1 for r in new_rows if r["mentioned"] == "Y")
    print(f"run_id={args.run_id}  prompts={len(prompts)}  providers={providers}")
    print(f"wrote {len(new_rows)} rows to {os.path.relpath(SCORECARD, os.getcwd())}")
    print(f"  tested OK: {tested}   mentioned=Y: {hits}   skipped: {len(skipped)}")
    if skipped:
        for pid, plat, why in skipped[:12]:
            print(f"    - skipped {pid} / {plat}: {why}")
    print("\nNEXT: fill response_summary / sentiment / opportunity / rank_position "
          "for the new rows (read reports/raw/%s/), then run compute_score.py." % args.run_id)


def blank_row(run_id, pr, platform, today):
    return {
        "run_id": run_id, "prompt_id": pr["prompt_id"], "category": pr["category"],
        "prompt_text": pr["prompt_text"], "platform": platform, "date": today,
        "mentioned": "", "rank_position": "", "confidence": "", "mention_context": "",
        "competitors_mentioned": "", "sources_cited": "", "ctp_source_cited": "",
        "response_summary": "", "sentiment": "", "opportunity": "", "tester": "auto",
    }


if __name__ == "__main__":
    main()
