# Monthly Operating Procedure — ~2–3 hours (or minutes, automated)

*The core loop. Run it on the 1st (or first working day). This is the run that moves the score and produces the dashboard leadership reads. Everything else in the system exists to feed this.*

`run_id` for the month = `YYYY-MM` (e.g. `2026-09`).

---

## Step 1 — Run the test (60 min by hand · 5 min automated)
Test the **full High-priority set (85 prompts)** on **Perplexity + ChatGPT**, plus a **rotating 15-prompt sample** on **Gemini, Claude, and Google AI Overviews**. Logged-out / incognito, exact prompt text, first answer, no coaching.

- **Automated:** `python3 ai-visibility/scripts/run_visibility_test.py --priority High --run-id 2026-09` (append the sample runs for the other platforms, or widen `--providers`). Use `--dry-run` first to sanity-check.
- **By hand:** work down `prompt-library.md`, logging each result as a scorecard row.

Always capture `competitors_mentioned` and `sources_cited` — they feed the other two systems.

## Step 2 — Fill the judgment fields (30 min)
For each new row, complete what the machine can't: `rank_position`, `confidence`, `mention_context`, `response_summary`, `sentiment`, `opportunity`. Read the raw captures in `reports/raw/<run_id>/` if the harness ran. **Log losses honestly** — they're the roadmap.

## Step 3 — Update the competitor tracker (15 min)
For every name in this month's `competitors_mentioned`:
- Existing → increment `times_seen`, update `last_seen`, note any new category or citation source.
- New → add a row (type, positioning, strengths, weaknesses, threat level).
- Flag any competitor whose `times_seen` jumped sharply, or any **new** name on a High-priority prompt — that goes on the dashboard.

## Step 4 — Score it (10 min)
1. Refresh the **7 audit-based sub-scores** (Local Authority, Review Strength, Brand Consistency, Website Coverage, Topical Authority, Trust Signals, Freshness) from the current reality — most change slowly; update only what moved. Save them as `reports/<run_id>-audit.json`.
2. `python3 ai-visibility/scripts/compute_score.py --run-id 2026-09 --audit ai-visibility/reports/2026-09-audit.json`
3. Note the total, the band, and the Δ vs last month.
4. Change detection: `python3 ai-visibility/scripts/compute_score.py --diff <last-month> 2026-09` → the N→Y wins and Y→N losses.

## Step 5 — Write the dashboard (30 min)
Copy `07-dashboard/executive-dashboard-template.md` → `reports/YYYY-MM-dashboard.md` and fill every section:
- Score + component deltas
- **Top 3 prompts won**, **top 3 lost** (with who won and why)
- Biggest competitor gains
- New citations discovered (✅ ours to reinforce / 🎯 theirs to pursue)
- Content opportunities surfaced
- **Exactly 3 priority actions** for next month — no more
- Expected business impact in plain language

## Step 6 — Act (rest of the month)
Do the **3 priority actions.** Before shipping any page/listing, note which prompts it should move; you'll verify the lift in a later run. Discipline beats volume: three real fixes a month compounds fast.

## Step 7 — Commit
Commit the month's scorecard rows, tracker updates, audit json, and dashboard to the working branch. Message: `chore(ai-visibility): 2026-09 monthly run`. Don't open a PR unless asked.

---

## First month is special: the baseline (Month 0)
The very first run has no prior to compare against — that's fine. Its job is to **establish the baseline** the framework estimates at ~31/100. Run steps 1–5, mark the score "baseline," and let month 2 be the first real trend point. Expect the estimated components to shift once you have real data — that's the system correcting toward truth, not a regression.

## Monthly done =
- [ ] High set tested on ≥2 platforms + rotating sample on the rest, logged
- [ ] Judgment fields filled; losses logged honestly
- [ ] Competitor tracker updated; sharp movers flagged
- [ ] Score computed with fresh audit sub-scores; Δ + change-diff noted
- [ ] `reports/YYYY-MM-dashboard.md` written with exactly 3 actions
- [ ] Committed to the working branch
