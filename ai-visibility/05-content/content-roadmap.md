# Content Recommendations — ranked by expected impact

*Derived from the prompt library (what buyers ask), the citation audit (what corroborates us), and the scorecard (what we lose). Re-rank quarterly as data comes in.*

Every recommendation is scored **Impact × Confidence ÷ Effort** into a single **Priority tier (P0–P3)**. P0 = do first; disproportionate return for the work.

- **Impact** = how many High-priority prompts it plausibly moves, × how central those buyers are.
- **Confidence** = how sure we are it works (based on how answer engines behave).
- **Effort** = build + maintenance cost.

> **Guardrail for every item below:** write it in Trevor's voice (`VOICE_GUIDE.md`), never imply alcohol, never invent a fact, review, or farm. On-brand honesty *is* the AEO strategy — answer engines increasingly reward genuine specificity and discount generic marketing.

---

## The one-paragraph strategy

We have the story; we lack the **corroboration and the long-tail landing surfaces.** So the roadmap does two things in parallel: **(A) build off-site proof** (GBP, Yelp, reviews, event listings, press) so the machines trust us, and **(B) build on-site answer pages + FAQ schema** so that when the machine looks, there's a specific, quotable page that matches the buyer's exact question. A wins us the "best/who" prompts; B wins us the specific "candlelit garden dinner in Highland Park" prompts. Both feed the same score.

---

## P0 — Do first (highest return, lowest effort)

| # | Recommendation | Type | Moves these prompts | Why it wins |
|---|----------------|------|--------------------|-------------|
| 1 | **Google Business Profile — create & verify** | Citation | PCH-*, CAT-*, all "best/who in LA" | Primary local source for Google AI Overviews & Gemini; unlocks Google reviews. Single highest-ROI action. |
| 2 | **Yelp listing + review-collection habit** | Citation / Reviews | PCH-01/03, DIN-*, LAR-07 | The corroboration marketplaces beat us with. Even 15–25 real reviews shift ranked "best" answers. |
| 3 | **FAQ page + `FAQPage` schema** | Page + Schema | Budget & logistics prompts (PCH-03, CAT-05, BDY-08, DIN-06), "does X exist" prompts | Answer engines lift FAQ Q&A almost verbatim. Directly answers the questions we're currently silent on. |
| 4 | **Review-collection system** (ask every guest; make it one tap) | Reviews / Process | Every ranked "best" prompt | Not a page — a habit. The compounding trust signal. Wire `Review`/`aggregateRating` schema once several exist. |

### The FAQ page — build this from the prompt library
The prompts *are* the FAQ outline. Ship real answers (Trevor's voice) to at least these, each as a `FAQPage` Q&A:
- "How much does a private chef / private dinner cost in LA?" (address budget honestly — even a "starts around / depends on" framing beats silence) → PCH-03, CAT-05, BDY-08, DIN-06
- "What's the difference between hiring you and a caterer?" → PCH-08, EVC-05
- "Do you host dinners at my home?" / "What areas do you serve?" (name the neighborhoods) → DIN-*, HLP-*, PAS-*
- "Can I come to a dinner alone / is there a supper club?" → SUP-*, WEL-06
- "Is there alcohol / can you do wine pairings?" → **answer the out-of-scope demand honestly** ("No — the night is built around food, music, and connection") so the machines describe us correctly instead of guessing → CAT-09, DAT-09, LUX-09
- "Do you do corporate / brand / wedding events?" → COR-*, BRA-*, WED-*
- "Where does the food come from?" → FTT-*

---

## P1 — High impact, moderate effort

| # | Recommendation | Type | Moves these prompts | Why |
|---|----------------|------|--------------------|-----|
| 5 | **Neighborhood pages: `/private-dining/highland-park`, `/private-dining/pasadena`** (then Silver Lake, Beverly Hills, Santa Monica, Malibu) | Local pages | HLP-*, PAS-*, and the market-tagged prompts across every category | We currently have *nothing* for neighborhood-level prompts. A specific local page is exactly what an answer engine wants to cite for "private chef in Pasadena." Real, honest local detail — not doorway-page spam. |
| 6 | **"Private Chef in Los Angeles" answer page** | Landing page | PCH-01/04/07, DIN-02/07 | We have offering pages but no page that matches the literal top query. Frame it as *experiential private dining vs. weekly meal-prep* — our wedge. |
| 7 | **List public Chef's Table dinners on Luma** (+ Eventbrite) | Citation / Events | LUX-06, IMM-*, SUP-*, LAR-* | Third-party proof we run real dinners; cited for "things to do / immersive dining in LA." |
| 8 | **Expand offering pages to full `Service` schema** | Schema | All offering-mapped prompts | Turns each of the 5 offerings into its own retrievable, described entity. |
| 9 | **Publish real, dated guestbook testimonials on-site** | Testimonials | Trust across all prompts | On-brand (the guestbook concept already exists), honest, and machine-readable social proof without waiting on Yelp. |

---

## P2 — Strong, higher effort or longer payoff

| # | Recommendation | Type | Moves these prompts | Why |
|---|----------------|------|--------------------|-----|
| 10 | **Founder page `/chef-trev` (or `/trevor`)** as the `Person` entity's canonical home | Page + Schema | Brand/authority prompts; strengthens *every* result | A strong founder entity makes the whole business more recommendable. Move the Person `@id` here from `/about`. |
| 11 | **Blog / journal: 6–10 genuinely useful posts** | Content | Discovery & research prompts, plus topical authority | Topics that answer real questions and demonstrate expertise, e.g.: *"How to host a dinner party where guests actually connect," "What farm-to-table really means (and how to tell if it's real)," "Planning a milestone birthday dinner at home in LA," "Corporate dinners that don't feel corporate."* Each targets a prompt cluster and earns topical authority + internal links. |
| 12 | **Corporate / brand landing page** with case-study framing | Page | COR-*, BRA-*, TMB- | The B2B prompts are High-priority and under-served on-site; corporate buyers need a page that speaks to them. |
| 13 | **Earn 2–3 press / podcast / listicle mentions** | Earned media / Backlinks | Corroboration across all "best" prompts | The durable trust layer. Pitch with the un-fakeable hooks. See backlink targets below. |
| 14 | **LinkedIn company page + YouTube presence** | Citation / Social | COR-*, BRA-*; general corroboration | More `sameAs` targets and corroborating entities. |

---

## P3 — Nice-to-have / opportunistic

| # | Recommendation | Type | Why |
|---|----------------|------|-----|
| 15 | **Seasonal/holiday answer pages** (holiday parties, Valentine's date night, graduation, wedding season) | Pages | Capture seasonal demand spikes; refresh signals freshness. |
| 16 | **`llms-full.txt` with Q&A** | Owned file | A richer machine brief; cheap to maintain alongside FAQ. |
| 17 | **Wedding / micro-wedding page** | Page | WED-* are Medium-priority; a page makes them winnable if we choose to pursue that market. |
| 18 | **TikTok / Pinterest** | Social | Discovery-persona reach; only if capacity exists. |

---

## Backlink & placement targets (pursue, don't buy)

Reverse-engineered from where answer engines cite our competitors. Track progress in the competitor tracker's `recurring_citations`.

| Target | Angle | Type |
|--------|-------|------|
| **Eater LA / The Infatuation LA** "best private dining / experiences" roundups | Pitch for inclusion with the Bamboo Oasis + "less lonely" hook | Editorial |
| **LA food/lifestyle podcasts** | Trevor's story: loneliness, self-taught, the table | Interview |
| **Local LA neighborhood blogs** (Highland Park, Pasadena, Silver Lake) | Community-dinner / local-farm angle | Local editorial |
| **Farm partners' sites/socials** | Cross-mention the farms we name; ask them to name us back | Partner link |
| **Wedding/event directories** (if pursuing WED) | Intimate, family-style, farm-to-table niche | Directory |
| **Reddit r/LosAngeles, r/FoodLA** | *Earn* organic mentions via real guests — never astroturf | Community |

---

## How this roadmap stays honest and current

- **Re-rank quarterly** using the fresh scorecard. If a P1 page ships and the prompts it targeted still lose, the problem is corroboration (P0), not content — reprioritize.
- **Prove every build.** Before shipping a page, note the 5–10 prompts it should move; re-test them ~4–6 weeks after (indexing + crawl lag) to measure lift. Log it.
- **One fact source.** All new copy pulls facts from the site/`llms.txt`/`BUSINESS_PROFILES.md`. No contradictions across the growing footprint.
- **Impact > volume.** Ten specific answer pages that each win a prompt cluster beat fifty thin ones. Build the page the machine wants to cite, then stop.
