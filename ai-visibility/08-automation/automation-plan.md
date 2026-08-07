# Automation Plan — run this on rails with Claude Code

The system works with a person and a browser. This plan removes the person from the repetitive parts so the loop runs monthly whether or not anyone remembers. Automate in three tiers — **you get value at every tier, and never have to jump straight to the hardest one.**

```
Tier 0  Manual + assisted     browser + this repo + an afternoon        → works today, $0
Tier 1  Semi-automated        run_visibility_test.py hits provider APIs → minutes, ~$1–5/run
Tier 2  Fully scheduled       a Claude Code Routine runs Tier 1 monthly, → hands-off
                              scores it, writes the dashboard, commits
```

---

## What can honestly be automated (and what can't)

Be clear-eyed: you cannot script "open the ChatGPT app and read the answer." But you *can* query the same underlying models via API with web search enabled, which is a faithful proxy for what a buyer sees — and for Perplexity and Google AI Overviews there are APIs that return the actual answer **with citations**, which is exactly the data the scorecard wants.

| Platform | Automatable? | How | Notes |
|----------|:-----------:|-----|-------|
| **Perplexity** | ✅ Fully | [Sonar API](https://docs.perplexity.ai) | Returns answer **+ citations**. The best signal per dollar. Start here. |
| **ChatGPT (search)** | ✅ Proxy | OpenAI API, `gpt-4o-search-preview` / Responses API web-search tool | Not the consumer app UI, but the same model + live web. Faithful proxy. |
| **Claude (web)** | ✅ Proxy | Anthropic API with the web-search tool | Same as above. |
| **Google AI Overviews** | ⚠️ Via 3rd party | SerpApi's Google AI Overview endpoint (or manual) | No official API; SerpApi returns the Overview text + sources. Or check by hand monthly. |
| **Gemini** | ⚠️ Partial | Gemini API with Google Search grounding | Grounded responses ≈ the assistant, not the Search AI Overview. Good enough as a proxy. |
| **Copilot / others** | ➖ Manual | — | Add when they matter to buyers. |

**Recommended starting stack:** Perplexity Sonar (real citations) + OpenAI web-search + Anthropic web-search. Three keys, ~$1–5 per full High-priority run. Add SerpApi later only if Google AI Overviews prove to be a real buyer channel for us. Don't buy a tool that doesn't move a decision.

> **Off-the-shelf alternative.** Dedicated "AI visibility" trackers exist (Profound, Peec, Otterly, Scrutinly, etc.). They're real time-savers but run ~$100–500+/mo. Recommendation: **run the free/cheap harness here for 2–3 months first.** You'll know your real prompt set and cadence, and can judge whether a paid tool earns its price against this repo. Don't start with the subscription.

---

## Tier 1 — the testing harness

[`scripts/run_visibility_test.py`](../scripts/run_visibility_test.py) is a ready-to-extend scaffold that:

1. reads [`01-prompt-library/prompts.csv`](../01-prompt-library/prompts.csv) (filter by `--priority High`, `--category`, `--limit`),
2. sends each prompt to each configured provider,
3. detects whether **Chef Trev Presents** is mentioned (matches brand aliases: "Chef Trev Presents", "Chef Trev", "Trevor Brown", "Bamboo Oasis"),
4. captures competitors named and sources cited where the provider returns them,
5. appends rows to [`02-scorecard/visibility-scorecard.csv`](../02-scorecard/visibility-scorecard.csv) in the exact schema.

It ships with a **`--dry-run` mode that needs no API keys** (returns canned responses) so you can see the wiring end-to-end before spending a cent. Real providers activate when their env keys are present:

```bash
# See the plumbing with zero keys and zero cost:
python3 ai-visibility/scripts/run_visibility_test.py --dry-run --priority High --limit 5

# Real run (set only the keys you have; missing providers are skipped):
export PERPLEXITY_API_KEY=...   OPENAI_API_KEY=...   ANTHROPIC_API_KEY=...
python3 ai-visibility/scripts/run_visibility_test.py --priority High --run-id 2026-09
```

The harness deliberately leaves the **judgment fields blank** (`response_summary`, `sentiment`, `opportunity`, `rank_position` when ambiguous) — a human or a Claude Code pass fills those. Automation captures the *facts*; interpretation stays supervised. That's a feature: it keeps the data honest and stops us from trusting a regex to tell us how we were described.

## Scoring the run

[`scripts/compute_score.py`](../scripts/compute_score.py) reads the scorecard for a given `run_id` and computes the three **objective, scorecard-derived** components — Mention Frequency, Share of Voice, Citation Quality — plus a weighted total once you supply the seven audit-based sub-scores (as a small JSON, since those come from human judgment). It prints a dashboard-ready block:

```bash
python3 ai-visibility/scripts/compute_score.py --run-id 2026-09 --audit ai-visibility/reports/2026-09-audit.json
```

---

## Tier 2 — schedule it with a Claude Code Routine

Claude Code on the web can run a **Routine** (a scheduled trigger) that spins up a session on a cadence. That session can run the harness, score it, draft the dashboard, and commit — all unattended. This is the "wakes up on the first of the month and does the whole loop" tier.

**Suggested monthly Routine prompt** (fires on the 1st; adjust cadence to taste):

> Run the monthly AI Visibility loop for Chef Trev Presents.
> 1. `python3 ai-visibility/scripts/run_visibility_test.py --priority High --run-id $(date +%Y-%m)` (dry-run if no API keys are set).
> 2. For each new scorecard row, fill `response_summary`, `sentiment`, and `opportunity` by reading the captured response; set `rank_position` where the answer is an ordered list.
> 3. Update `03-competitors/competitor-tracker.csv`: increment `times_seen` / `last_seen` for names in `competitors_mentioned`, add new ones.
> 4. Run `compute_score.py`, then copy `07-dashboard/executive-dashboard-template.md` to `reports/<month>-dashboard.md` and fill it in — score, top 3 wins, top 3 losses, competitor gains, new citations, and **exactly three** priority actions.
> 5. Commit to branch `claude/remote-connection-check-75xbft` with message `chore(ai-visibility): <month> monthly run`. Do not open a PR unless asked. Flag anything that needs my decision at the top of the dashboard.

You can have this Routine fire into **this same session** (it continues the thread) or spawn a **fresh session** each month (clean slate). For an unattended monthly report, fresh-session is cleaner. *Say the word and I'll set the Routine up now.*

---

## The five automated behaviors you asked for — where each lives

| Behavior | How it's automated | Artifact |
|----------|--------------------|----------|
| **Recurring prompt testing** | Harness reads the library, hits providers, appends scorecard rows | `run_visibility_test.py` + monthly Routine |
| **Report generation** | Score computed, dashboard filled from template, committed to `reports/` | `compute_score.py` + Routine step 4 |
| **Trend analysis** | Each run is a `run_id`; score history is just past dashboards + scorecard rows. The Routine diffs this month vs last for every component and every prompt | Scorecard history + dashboard Δ columns |
| **Change detection** | Diff `mentioned` per `prompt_id` across the last two `run_id`s → surfaces N→Y (new wins) and Y→N (lost ground) automatically | `compute_score.py --diff` (see script TODO) + Routine |
| **Competitor alerts** | Any competitor whose `times_seen` jumps ≥ a threshold in one run, or any brand-new name on a High-priority prompt, gets flagged at the top of the dashboard | Routine step 3 + a threshold in the tracker |
| **Dashboard updates** | New `reports/<month>-dashboard.md` every run; the HTML mockup can be regenerated from the same data if you want a visual version | Routine step 4 |

---

## Guardrails for the automation

1. **Facts, not interpretation, are automated.** The harness records what was said and who was named. A supervised pass (human or Claude) writes the summary, sentiment, and opportunity. Never let a script decide sentiment silently.
2. **Same method every run.** Same prompt set, same providers, same brand-alias list. If you change the recipe, bump a version note in the dashboard so trends stay comparable.
3. **Log what was skipped.** If a provider key is missing or an API errors, the harness writes the row with `platform` and a note rather than silently dropping it — a missing test must never look like a loss.
4. **Cost ceiling.** Cap the monthly run (High-priority × 3 providers ≈ 255 calls ≈ a few dollars). Do the full 163 × 5 quarterly, not monthly.
5. **Never fabricate.** No synthetic reviews, no invented citations, no padding the scorecard. The whole moat is honesty; the automation inherits that rule.
6. **Commit the data, not the keys.** API keys live in env/secrets only. The scorecard, tracker, and reports are the committed record.
