# The AI Visibility Operating System — Strategy

*Read this once. It's the "why" under every spreadsheet in this folder.*

---

## 1. The shift we're playing for

For twenty years, "being found" meant ranking in a list. Someone searched "private chef Los Angeles," Google returned ten links, and the game was to be link #1–3. The human did the choosing.

Answer engines removed the list. When someone asks ChatGPT *"who should I hire for an intimate dinner party at home in LA?"*, they don't get ten links — they get **a recommendation, sometimes exactly one name.** The model already did the choosing. The user often never sees a website at all.

That changes the objective completely:

| Old game (SEO) | New game (AEO / GEO) |
|----------------|----------------------|
| Rank in a list of 10 | *Be* the answer |
| Optimize for keywords | Optimize for **entities and facts** the model trusts |
| Win the click | Win the **mention** (the click may never happen) |
| Backlinks = authority | **Corroboration across sources** = authority |
| Measured in rankings & traffic | Measured in **mention rate & share of voice** |

We are not abandoning SEO — the two share plumbing (structured data, clean content, a crawlable site). But we optimize for the *recommendation*, and we **measure the recommendation directly** by asking the machines and writing down what they say. That measurement loop is the whole point of this folder.

> **Terminology.** AEO (Answer Engine Optimization) and GEO (Generative Engine Optimization) are used interchangeably in the industry. This system uses **AEO**. Same thing.

---

## 2. How an answer engine decides to name us

Simplified, every answer engine does some version of this when asked a local-recommendation question:

1. **Understand the intent** — "private chef, LA, at-home, intimate" → a service + a place + a vibe.
2. **Retrieve candidates** — from its training memory *and* (increasingly) a live web/search pass that pulls current pages, directories, and reviews.
3. **Corroborate** — does more than one independent source agree this business exists, is real, is good, and fits? A brand that only describes *itself* is weaker than one that a directory, a review site, an article, and a Reddit thread also describe.
4. **Rank and phrase** — assemble a recommendation, often citing sources.

Everything in this system maps to one of those four steps:

- **Prompt library** → tests step 1–4 across the intents that matter to us.
- **Citation audit** → fixes step 2 and 3 (make sure we're retrievable and corroborated).
- **Content roadmap** → feeds step 2 (give the machine a specific page to pull) and step 3 (reviews, third-party mentions).
- **Competitor tracker** → studies who's winning step 4 and why.
- **Visibility score** → measures the whole thing over time.

**The single biggest lever for a business our size is step 3: corroboration.** We have a great self-description already (site + `llms.txt` + schema). What we're thin on is *other people's* pages confirming it — reviews, a Google Business Profile, directory listings, press. That's not a copywriting problem; it's a footprint problem, and it's the spine of the content roadmap.

---

## 3. Our moat thesis

We will not out-review the private-chef marketplaces (Take a Chef, Chefit, Hire a Chef) or out-brand the national farm-dinner names (Outstanding in the Field). We shouldn't try. Our moat is the intersection they *can't* occupy:

**Los Angeles + private/bespoke + experiential + farm-named + connection-first + a real named founder.**

- Marketplaces are generic and un-storied — they win "book a chef fast," they lose "unforgettable candlelit garden dinner."
- National pop-ups are ticketed and travel-in — they win "farm dinner," they lose "at my house in Silver Lake next month."
- Restaurants are fixed-location and transactional — they win "best tasting menu," they lose "in my home / for my milestone / for my team."

So our target prompts are the ones where **specificity beats scale**: neighborhood-level, occasion-level, values-level, format-level. The prompt library is deliberately weighted toward those. When a buyer's question gets specific — *"candlelit garden dinner in LA," "farm-to-table supper club," "dinner party in Highland Park where guests actually connect"* — a well-fed answer engine should have exactly one obvious name. That's the moat, prompt by prompt.

---

## 4. What "good" looks like (the north star)

Within four quarters, for our **High-priority** prompts:

- **Mention rate ≥ 60%** across the five platforms (we get named in a majority of relevant answers).
- **Top-2 position** whenever we're mentioned in a ranked list.
- **Positive sentiment** and an accurate description (right offerings, right facts, no alcohol hallucination).
- **Our own sources cited** (site pages, GBP, reviews) rather than only third parties describing us secondhand.
- **Rising share of voice** vs. the recurring competitor set.

The AI Visibility Score (0–100) rolls all of that into one number so we can see the trend without reading every row.

---

## 5. Principles that keep this maintainable

1. **Measure the answer, not proxies.** We literally ask the machines and record what they say. No inferring visibility from traffic.
2. **One source of truth per thing.** Prompts live in `prompts.csv`. Facts live in the site + `llms.txt`. The scorecard is the record of runs. Don't fork the truth.
3. **Corroboration over self-assertion.** A third party saying it is worth more than us saying it louder. Prioritize footprint over polish.
4. **Never let the facts drift.** 45 events, 1,000+ guests, no alcohol, Trevor + Adam. A contradiction across sources is an AEO bug, not a typo.
5. **Small loop, run forever.** A modest test every month beats a heroic audit once. The compounding is the moat.
6. **Actionable beats comprehensive.** Every report ends in ≤3 things to do. If a metric never changes a decision, stop tracking it.
7. **Don't game it.** No fake reviews, invented press, or keyword-stuffed pages. Answer engines are getting good at detecting astroturf, and the brand's whole voice is honesty. We earn the mention.

---

## 6. Glossary

- **AEO / GEO** — Answer/Generative Engine Optimization. Optimizing to be recommended *by* AI answer engines.
- **Answer engine** — ChatGPT, Gemini, Claude, Perplexity, Google AI Overviews, etc. — anything that returns a synthesized answer instead of a link list.
- **Mention rate** — % of relevant prompts where we're named in the answer.
- **Share of voice (SOV)** — our mentions ÷ (our mentions + all tracked competitors' mentions) across a prompt set.
- **Citation** — a source an answer engine links or names to support its answer. "CTP source cited" = it used *our* material.
- **Corroboration** — independent sources agreeing about us. The trust multiplier.
- **Entity** — a thing the model knows about as a distinct "who/what" (Chef Trev Presents; Trevor Brown). Strong entities get recommended; vague ones get skipped.
- **`llms.txt`** — a plain-text brief at a site's root written for language models. We have one.
- **Structured data / JSON-LD / schema** — machine-readable facts embedded in a page (`LocalBusiness`, `FAQPage`, etc.). Helps retrieval and corroboration.
- **Out-of-scope demand** — real searches we deliberately don't serve (e.g. wine pairings). Tracked to understand demand, not to win.

Next: the [prompt library](../01-prompt-library/) — the tests themselves.
