# Weekly Operating Procedure — ~20 minutes

*The light touch. The heavy lifting is monthly; the weekly cadence keeps the system warm and catches fast-moving changes early. Do it the same day each week (e.g. Monday morning).*

## The checklist

### 1. Spot-check the movers (8 min)
Pick **5 rotating High-priority prompts** — ideally ones we're fighting for (recently N, or won at rank 2–3). Paste each into **Perplexity + ChatGPT**, logged out. Log the results into the scorecard with this week's date and `run_id = YYYY-Www` (e.g. `2026-W33`).
- Rotate the 5 so that over ~4 weeks you've touched most of the High set between monthly deep runs.
- Watching the *same contested prompts* week to week is how you feel momentum before the monthly score confirms it.

### 2. Capture real buyer language (3 min)
Did any inquiry, DM, or conversation this week reveal **how a customer actually searched** before finding (or nearly missing) us? Add their exact words to `prompts.csv` as a new prompt. Real phrasing is the most valuable prompt of all.
> Then: `python3 ai-visibility/scripts/build_prompt_library.py` to refresh the readable library.

### 3. Feed reviews (5 min) — *the compounding habit*
This is the highest-leverage recurring action in the entire system.
- For **every** dinner/event since last week, send the guest/host a one-tap request for a **Google review** (and Yelp once live).
- Make it effortless: a saved short link + one warm line in Trevor's voice ("If the night meant something, a line on Google helps the next stranger find our table").
- Log how many you asked and how many landed. Review volume is what flips the "best private chef in LA" prompts we lose today.

### 4. Glance for change (4 min)
- Any **new competitor name** you hadn't seen show up in this week's spot-checks? Add/increment it in `competitor-tracker.csv`.
- Any answer that **mis-described us** — wrong offering, implied alcohol, stale numbers? Note it as an `opportunity` on that scorecard row; it's a fact-consistency bug to fix at the source.

## What NOT to do weekly
- Don't recompute the full score (that's monthly — weekly noise isn't signal).
- Don't test all 163 prompts.
- Don't rewrite pages reactively off a single answer. One weird answer is noise; a pattern across the monthly run is signal.

## Weekly done =
- [ ] 5 contested prompts spot-checked on 2 platforms, logged
- [ ] Any new real buyer phrasing added to `prompts.csv`
- [ ] Every recent guest asked for a review; count logged
- [ ] New competitors / mis-descriptions noted
