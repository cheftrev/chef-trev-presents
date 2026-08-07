# Quarterly Operating Procedure — ~half a day

*The step back. Monthly runs the loop; quarterly asks whether the loop is still pointed at the right target. Do it at the end of each quarter, alongside that month's run.*

`run_id` for the deep benchmark = `YYYY-Qn-deep` (kept separate from the monthly trend so it doesn't distort the line).

---

## 1. The deep benchmark (2 hrs · automated: 20 min)
Run the **full 163 prompts × all 5 platforms** — the complete picture, not the monthly sample. This is the honest, wide-angle read of where we stand.
- Automated: `python3 ai-visibility/scripts/run_visibility_test.py --run-id 2026-Q3-deep` (all priorities, all providers).
- Score it as its own run. Compare to *last quarter's* deep benchmark, not to the monthly numbers.

## 2. Re-run the citation audit (1 hr)
Walk `04-citation-audit/citation-audit.md` top to bottom and re-grade every source (🟢/🟡/🔴):
- Did the P0/P1 fixes land? (GBP verified? Yelp live? reviews accumulating? FAQ schema shipped? local pages indexed?)
- Any new inconsistency creep in as the footprint grew? (A stale number, a new profile that contradicts another.)
- Update the prioritized fix list at the bottom.

## 3. Re-rank the content roadmap (45 min)
With a quarter of scorecard data, re-score `05-content/content-roadmap.md`:
- **Did shipped items move their target prompts?** Pull the before/after for each. If a page shipped and its prompts still lose → the bottleneck is corroboration (P0), not content. Reprioritize accordingly.
- Promote/demote items based on real lift, not guesses.
- Refresh backlink/press targets from the competitors' `recurring_citations`.

## 4. Competitor deep-read (30 min)
Take the top 3–5 competitors by `times_seen` and actually study them:
- Read the sources the engines cite for them. That citation list is a literal to-do list of corroboration we could also earn.
- Has a new archetype emerged (a new local chef, a new pop-up)? Adjust `threat_level`s.
- Is our **share of voice** trending up against them? That's the truest scoreboard.

## 5. Tune the system itself (30 min)
The framework is meant to be versioned, not frozen:
- **Prompt library:** prune prompts that never discriminate (always win or always lose uninformatively); add the real buyer phrasings collected weekly; adjust for seasonal demand (holidays, Valentine's, graduation, wedding season) next quarter.
- **Scoring weights:** if a component never changes a decision, cut its weight and redistribute. If you change the recipe, **bump a version note** and don't compare across versions without recomputing.
- **Platforms:** add/drop answer engines as buyer behavior shifts.
- **Automation:** decide whether the free harness still suffices or a paid tracker now earns its cost (see the automation plan's note — only after you know your real cadence).

## 6. Quarterly narrative + targets (30 min)
Write a short (½–1 page) summary at the top of the quarter's deep dashboard:
- Score trajectory across the three months + the deep benchmark.
- The 2–3 structural wins and the 1–2 things that didn't work.
- **Next quarter's targets:** a score goal and the 3–5 structural bets (not tactics — the monthly loop handles tactics).
- Whether the moat thesis still holds: are we winning the *specific* LA/occasion/values prompts we said we'd own?

## 7. Commit + (optionally) share
Commit the deep benchmark, updated audits, re-ranked roadmap, and quarterly narrative. This is the natural moment to share a summary with any stakeholder — the quarterly view is the one built for an outside reader.

---

## Quarterly done =
- [ ] Full 163 × 5 deep benchmark run and scored vs last quarter
- [ ] Citation audit re-graded; fix list updated
- [ ] Content roadmap re-ranked against real lift data
- [ ] Top competitors deep-read; SOV trend assessed
- [ ] Prompt library, weights, and platform set tuned (version bumped if changed)
- [ ] Quarterly narrative + next-quarter targets written and committed
