# Competitor Tracking — schema & method

Every time we run the scorecard, the answer engines hand us a free gift: **the exact list of businesses they recommend instead of, or alongside, us.** That's the `competitors_mentioned` column. This folder turns that stream into a standing intelligence file — who keeps showing up, where, how they're positioned, and why the machine trusts them.

**File:** [`competitor-tracker.csv`](./competitor-tracker.csv) — one row per competitor. Ships with two `EXAMPLE —` rows (a national pop-up and a marketplace) showing the shape; replace them as real names accumulate.

---

## Why track competitors for AEO (it's different from SEO)

In SEO you track who outranks you on a keyword. In AEO you track **who the model reaches for** — because the model's recommendation set is small (often 3–7 names), and every slot a competitor holds is a slot we don't. Understanding *why* the machine trusts them (review volume? Wikipedia? press? a category-defining name?) tells us exactly what corroboration we're missing.

Three competitor archetypes will dominate our results, and each is beaten differently:

1. **Marketplaces** (Take a Chef, Chefit, Hire a Chef, Thumbtack). Win on review volume + category-name SEO. **Beat them on story and experience**, not on their turf — we'll rarely displace them on bare "private chef LA," but we out-answer them on "candlelit garden dinner," "supper club," "dinner where guests connect."
2. **National experience brands** (Outstanding in the Field, traveling pop-ups). Win on brand recognition + editorial/Wikipedia footprint. **Beat them on LA-local + private + no-ticket** specificity.
3. **Local chefs & caterers** (individual private chefs, boutique LA caterers). Our truest peers. Win or lose on Google Business Profile, Yelp reviews, and neighborhood pages. **This is the fight the content roadmap is built to win.**

Log which archetype each competitor is (`type`) — the counter-move follows from it.

---

## Field dictionary

| Field | How to fill it |
|-------|----------------|
| `competitor` | Business/brand name as the AI says it. |
| `type` | Archetype: `Private-chef marketplace` · `National pop-up / experience brand` · `Local private chef` · `Local caterer` · `Restaurant / venue` · `Event planner`. |
| `markets` | Where they operate / where they beat us (LA, national, specific neighborhoods). |
| `times_seen` | Running count of scorecard rows they appear in. Increment each run. **The frequency metric.** |
| `categories_seen_in` | Which prompt categories they surface in (Private Chef, Farm-to-table…). Shows where they threaten us. |
| `typical_position` | Where they usually land in ranked answers (1, 1–2, 3–5…). |
| `positioning_angle` | The one-line promise the AI attributes to them ("book a vetted chef in minutes"). |
| `messaging_hooks` | Specific phrases/claims the machine repeats about them. Tells us what language earns the mention. |
| `strengths` | Why the model trusts/recommends them (reviews, press, Wikipedia, name recognition, SEO). |
| `weaknesses` | Where they're beatable — the wedge for our positioning and content. |
| `recurring_citations` | The sources the AI keeps citing for them (Yelp, NYT, own site, Reddit). **This is the corroboration map to reverse-engineer.** |
| `threat_level` | High / Med / Low — how directly they contest our High-priority prompts. |
| `notes` | Free text — our counter-move, changes over time, anything worth remembering. |
| `last_seen` | Date of the most recent run they appeared in. Lets us spot rising and fading rivals. |

---

## The method (monthly, ~15 minutes)

1. After a scorecard run, pull every name from `competitors_mentioned` across the new rows.
2. For each: if they're already in the tracker, **increment `times_seen`, update `last_seen`, and note any new category or citation.** If they're new, add a row.
3. Once a quarter, actually *look* at the top 3–5 by `times_seen`: read the sources the AI cites for them (`recurring_citations`). That citation list is a literal to-do list of corroboration we could also earn — the Yelp presence, the directory listing, the press angle, the Reddit thread.
4. Update `threat_level` and `notes` with the counter-move.

## Reading the tracker

- **Rising `times_seen` + High `threat_level`** on our core prompts → a competitor to actively counter this quarter (usually via content + reviews, occasionally via a positioning tweak).
- **A citation source that appears for 3+ competitors** (e.g. a specific "best private dining LA" listicle) → a backlink/placement worth pursuing ourselves. Add it to the [content roadmap](../05-content/content-roadmap.md) backlink section.
- **Fading `last_seen`** → deprioritize; the machine cooled on them.

The competitor tracker's whole job is to convert "we lost this prompt" into "here's the specific source that beat us, and here's how we earn our own." That conversion is the [content roadmap](../05-content/content-roadmap.md).
