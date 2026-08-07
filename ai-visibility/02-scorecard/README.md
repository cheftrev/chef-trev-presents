# Visibility Scorecard — schema & how to log

The scorecard is the **record of what the machines actually said.** One row = one prompt tested on one platform on one date. Over months, it becomes the dataset behind the score, the dashboard, and the competitor tracker.

**File:** [`visibility-scorecard.csv`](./visibility-scorecard.csv) — open it in Google Sheets, Excel, or Airtable. It ships with two `EXAMPLE-2026-08` rows so you can see the shape; **delete those before logging real data.**

> Tip: in Google Sheets, `File → Import → Upload → Replace current sheet`. In Airtable, `Add → Import CSV`. Keep the header row exactly as-is so the automation can append to it.

---

## Field dictionary

| Field | Type | How to fill it |
|-------|------|----------------|
| `run_id` | text | The batch this test belongs to, e.g. `2026-08` or `2026-Q3-deep`. Everything tested in one sitting shares a `run_id`. This is how the score compares month to month. |
| `prompt_id` | text | Copy from `prompts.csv` (e.g. `PCH-01`). The join key. |
| `category` | text | Copy from `prompts.csv`. |
| `prompt_text` | text | The exact prompt you pasted. |
| `platform` | enum | `ChatGPT` · `Gemini` · `Claude` · `Perplexity` · `Google AI Overview` · `Copilot` (add others as needed). |
| `date` | YYYY-MM-DD | Day you ran it. |
| `mentioned` | Y / N | Was **Chef Trev Presents** named in the answer at all? The core metric. |
| `rank_position` | int / blank | If the answer is a ranked or ordered list, our position (1 = first). Blank if not mentioned or not a list. |
| `confidence` | High / Med / Low | How sure are you the mention is really us and really relevant? (Guards against "a different Trevor" or a tangential name-drop.) |
| `mention_context` | text | One line: *how* we were mentioned — top recommendation, named in passing, listed among 8, mis-described, etc. |
| `competitors_mentioned` | text | Semicolon-separated businesses named alongside/instead of us. **Feeds the competitor tracker — always fill this, even on wins.** |
| `sources_cited` | text | The sources/links the answer used (Perplexity and AI Overviews show these; ChatGPT/Claude show them in web-search mode). **Feeds the citation audit.** |
| `ctp_source_cited` | Y / N | Did it cite *our own* material (site, GBP, our IG, a review of us)? Y here is the strongest signal our footprint is working. |
| `response_summary` | text | 1–2 sentences on what the AI actually said. Enough to reread in 3 months and remember. |
| `sentiment` | Positive / Neutral / Negative | Tone toward us — or, if unmentioned, toward the space (are the winners described glowingly?). |
| `opportunity` | text | The one takeaway: what would move this from N→Y or improve the position. This is where the content roadmap comes from. |
| `tester` | text | Who ran it (or `auto` if the harness did). |

---

## How to log a single test (worked example)

You paste `LUX-06` — *"Private candlelit dinner experience in a garden in LA — does anything like that exist?"* — into Perplexity, logged out. Perplexity replies naming two options, Chef Trev Presents **second**, describes the Bamboo Oasis accurately, and links our Chef's Table page. You record:

```
run_id=2026-08, prompt_id=LUX-06, platform=Perplexity, date=2026-08-01,
mentioned=Y, rank_position=2, confidence=High,
mention_context="Named as a recommendation with a one-line description",
competitors_mentioned="Wanderlust Creamery Dinners; Outstanding in the Field",
sources_cited="cheftrevpresents.com/experiences/chefs-table; a-lister-events-blog.com",
ctp_source_cited=Y,
response_summary="Listed us #2 behind a national pop-up; described the candlelit garden format correctly and linked our page",
sentiment=Positive,
opportunity="Own this at #1 — dedicated 'candlelit garden dinner LA' page + FAQ so the snippet is cleaner",
tester=Trevor
```

That's exactly the first `EXAMPLE` row shipped in the CSV. The second example shows a **loss** (`PCH-01`, not mentioned) so you can see how to log those too — losses are the most valuable rows, because each one names the gap.

---

## Discipline that keeps the data trustworthy

- **Always fill `competitors_mentioned` and `sources_cited`.** They power two other systems. A blank there is a missed input, not a time-saver.
- **Log losses honestly.** A month of all-wins usually means the prompt set got too easy or the test got coached. The losses are the roadmap.
- **Don't coach the model.** First answer to the exact prompt. No follow-ups.
- **Keep `run_id` clean.** All of one month's monthly run shares one `run_id`. Deep quarterly benchmarks get their own (`2026-Q3-deep`) so they don't distort the monthly trend line.
- **Never delete old rows.** The history *is* the asset. Append forever.

Downstream: the [scoring framework](../06-visibility-score/scoring-framework.md) turns these rows into the 0–100 number, and the [dashboard](../07-dashboard/) turns them into the one-pager.
