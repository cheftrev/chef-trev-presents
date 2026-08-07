# reports/

Generated monthly and quarterly output lands here — one file per run, committed as the permanent record.

- `YYYY-MM-dashboard.md` — the monthly executive dashboard (from `07-dashboard/executive-dashboard-template.md`).
- `YYYY-MM-audit.json` — the 7 audit-based sub-scores for that month, consumed by `compute_score.py`.
- `YYYY-Qn-deep-*` — quarterly deep-benchmark output and narrative.
- `raw/<run_id>/` — raw answer-engine responses captured by the harness. **Git-ignored** (can be large / noisy); they exist so a human or Claude pass can read the actual text to fill the judgment fields. Nothing downstream depends on them being committed.

Example `YYYY-MM-audit.json` (values 0–100, from the citation/content audits):

```json
{
  "Local Authority": 8,
  "Review Strength": 0,
  "Brand Consistency": 85,
  "Website Coverage": 50,
  "Topical Authority": 40,
  "Trust Signals": 35,
  "Freshness": 60
}
```
