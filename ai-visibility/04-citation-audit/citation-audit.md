# AI Citation Audit — where the machines get their facts

*Baseline audit, 2026-08. Re-run quarterly.*

An answer engine can only recommend what it can **retrieve and corroborate.** This audit maps every place an AI might learn about Chef Trev Presents, grades what's there today, and flags what's missing or inconsistent. It's the input to the highest-leverage half of the content roadmap.

**Method to re-run it:** for each source below, (a) check it exists and is claimed/verified, (b) check the facts match the [canonical set](../README.md#canonical-facts-never-contradict-these--the-machines-quote-them), (c) note whether it appears in the `sources_cited` column of the scorecard (i.e. an AI actually used it). Grade 🟢 solid / 🟡 exists-but-weak / 🔴 missing or inconsistent.

---

## Executive read

Chef Trev Presents has a **best-in-class owned footprint** and a **near-empty third-party footprint.** The site tells the machines exactly who we are; almost nobody else corroborates it. Answer engines reward corroboration, so this is precisely why we lose "who's the best…" prompts to marketplaces and Yelp-listed chefs today.

- **Owned & controlled (site, `llms.txt`, schema):** 🟢 Strong. Genuinely ahead of most SMBs.
- **Third-party directories (GBP, Yelp, Bing, Apple, event platforms):** 🔴 Largely absent — the #1 gap.
- **Reviews & social proof:** 🔴 None machine-readable — the #1 reason we lose ranked "best" prompts.
- **Earned media (press, podcasts, articles, Reddit):** 🔴 Thin — the long-game corroboration layer.
- **Social profiles:** 🟡 Instagram only, and only IG is linked in `sameAs`.

---

## 1. Owned sources (what we control)

| Source | Status | Findings | Fix |
|--------|--------|----------|-----|
| **Website** `cheftrevpresents.com` | 🟢 | Clean IA: Home, About, Experiences hub + 5 offering pages, Menu, Gallery, Contact. On-brand, factual, quotable copy. | Keep. Add the answer-page + FAQ layer (see roadmap) so long-tail prompts have a target. |
| **`/llms.txt`** | 🟢 | Present and excellent — factual brief written for models, with key facts, all page URLs, and contact. Rare and valuable. | Keep updated whenever facts change. Consider adding an `llms-full.txt` with FAQ-style Q&A. |
| **`robots.txt`** | 🟢 | Explicitly `Allow: /` for GPTBot, OAI-SearchBot, ClaudeBot, Claude-SearchBot, PerplexityBot, Google-Extended, Googlebot, Bingbot. We are *inviting* the AI crawlers. | Keep. Re-check when new crawlers appear (e.g. Applebot-Extended, Amazonbot). |
| **`sitemap.xml`** | 🟢 | All 12 primary URLs listed with lastmod 2026-07-11. | Update `lastmod` when pages change; add new answer pages as they ship. |
| **JSON-LD: `LocalBusiness`** | 🟢 | Rich: name, description, areaServed=Los Angeles, servesCuisine, priceRange `$$$`, knowsAbout, 5 `makesOffer` services, founder + employee entities, `sameAs`→Instagram. | Strengthen: see schema gaps below. |
| **JSON-LD: `Person` (Trevor Brown)** | 🟢 | Founder entity with alternateName "Chef Trev", jobTitle, knowsAbout, image. Entity home is `/about#trevor-brown`. | Ship a dedicated `/trevor` (or `/chef-trev`) page as the Person's canonical URL — strengthens the founder entity the machines tie us to. |
| **JSON-LD: `WebSite`** | 🟢 | Present. | Fine. |

**Owned-layer verdict:** 🟢 This is the strong half. The work here is *additive* (answer pages, FAQ schema, a founder page), not remedial.

### Schema gaps worth closing (owned, high-leverage)
- 🔴 **No `FAQPage` schema.** The single biggest structured-data win available — answer engines pull FAQ Q&A almost verbatim. (See roadmap.)
- 🟡 **Offerings are `Offer`→`Service` name-only.** Expand each to a full `Service` with `description`, `areaServed`, `serviceType`, and `provider` so each offering is its own retrievable entity.
- 🔴 **No `aggregateRating` / `Review` schema.** Correctly absent today (no real reviews — do **not** fabricate). Becomes available *after* we collect real reviews; wire it up then.
- 🟡 **No `BreadcrumbList`** on deep pages — minor, aids navigation understanding.
- 🟡 **No `Event` schema** for actual dinners. If any Chef's Table dates become public/bookable, `Event` schema makes them eligible for event-answer surfaces.

---

## 2. Third-party directories (what corroborates us) — the big gap

| Source | Status | Findings | Fix / Priority |
|--------|--------|----------|----------------|
| **Google Business Profile** | 🔴 | Not linked in `sameAs`; assume unclaimed/absent. GBP is the **primary** source Google AI Overviews + Gemini use for local recommendations, and a key corroboration signal everywhere. | **P0.** Create & verify. Paste the ready-made 746-char description from `BUSINESS_PROFILES.md §1`. Service-area business = Los Angeles. **No alcohol attributes.** This is the highest-ROI single action in the whole system. |
| **Yelp** | 🔴 | No presence; no Yelp citations in our favor. Marketplaces and chefs win "best private chef LA" largely *because* they're Yelp-reviewed. | **P0.** Create "From the Business" using `BUSINESS_PROFILES.md §2`. Then drive real reviews (see §3). |
| **Bing Places** | 🔴 | Absent. Feeds Bing + Copilot + partly ChatGPT search. | **P1.** Create using `BUSINESS_PROFILES.md §3`. |
| **Apple Business Connect** | 🔴 | Absent. Feeds Apple Maps + Siri; low AEO weight today, rising. | **P2.** Claim when convenient. |
| **Eventbrite / Luma** | 🔴 | No public event listings found. These are strong corroboration for an *events* business and are increasingly cited for "things to do" answers. | **P1.** List public Chef's Table dates on Luma (fits the audience) and/or Eventbrite. Real event pages = real third-party proof we run real dinners. |
| **The Infatuation / Eater LA / local listicles** | 🔴 | Not present in "best private dining LA" roundups. These listicles are cited constantly by answer engines. | **P2 (earned).** Pitch for inclusion; track in the backlink section of the roadmap. |

**Directory-layer verdict:** 🔴 This is where the visibility is being lost. GBP + Yelp + one event platform would move more prompts than any amount of on-site copy.

---

## 3. Reviews & social proof — the trust multiplier we don't have

| Source | Status | Findings | Fix |
|--------|--------|----------|-----|
| **Google reviews** | 🔴 | None (no GBP). | After GBP goes live, ask every past guest/host for a Google review. Even 15–25 real ones changes ranked "best" prompts materially. |
| **Yelp reviews** | 🔴 | None. | Same, post-listing. |
| **On-site testimonials / guestbook** | 🟡 | The brand has a real "guestbook" concept (`SIGNATURE_MOMENTS.md`) and 1,000+ guests, but no dated testimonials are shipped for machines to read. | Publish real, dated guestbook entries on-site (with `Review` schema once there are several). Honest and on-brand — not a fake carousel. |
| **Third-party review mentions** | 🔴 | None. | A natural byproduct of GBP/Yelp + press over time. |

**Do not fabricate reviews or ratings.** It violates the brand's core (honesty) and answer engines increasingly detect and discount astroturf. We earn these. The *system* is: make it effortless to leave a real one, and ask every single guest.

---

## 4. Earned media & mentions — the long game

| Source | Status | Findings | Fix |
|--------|--------|----------|-----|
| **Press / articles** | 🔴 | No press footprint linked. | Pitch LA food/lifestyle press with the un-fakeable hooks: self-taught, 45 events/1,000+ guests, "less lonely around the table," the Bamboo Oasis. Track targets in the roadmap. |
| **Podcasts / interviews** | 🔴 | None found. | Trevor's story is a great podcast segment (loneliness + food). Each appearance = a corroborating, often-transcribed source. |
| **YouTube** | 🔴 | No channel linked. | Even a handful of dinner/behind-the-scenes videos create a corroborating entity + `sameAs` target. |
| **Reddit / forums** | 🔴 | No organic mentions in r/LosAngeles, r/FoodLA, etc. | Reddit is cited heavily by Perplexity/Google AI Overviews for recommendations. Don't astroturf; do become genuinely mention-worthy and let real guests talk. |
| **LinkedIn (company)** | 🔴 | Not linked. | Create a company page (esp. for corporate/brand prompts) — corroborates the B2B offerings and adds a `sameAs`. |

---

## 5. Social profiles

| Source | Status | Findings | Fix |
|--------|--------|----------|-----|
| **Instagram** `@cheftrevpresents` | 🟢/🟡 | Exists, on-brand bio drafted, linked in `sameAs`. The one social entity the machines can currently tie to us. | Keep active. Ensure bio/name/link match canonical facts. |
| **TikTok** | 🔴 | None. | Optional; strong for discovery-persona prompts if capacity allows. |
| **Pinterest** | 🔴 | None. | Low priority; can surface for wedding/event visual searches. |

---

## 6. Consistency check (NAP + facts across sources)

Answer engines penalize contradiction. Today there's little to contradict *because* few third-party sources exist — but the moment we create GBP, Yelp, Bing, Luma, LinkedIn, everything must match **exactly.** Use `BUSINESS_PROFILES.md` as the single paste-source. The standing rules:

- ✅ **Name:** "Chef Trev Presents" everywhere (not "Chef Trevor Presents," not "Chef Trev").
- ✅ **Email:** trevor@cheftrevpresents.com. **Reply time:** "two business days" (never "48 hours").
- ✅ **Numbers:** 45 events, 1,000+ guests — update *together, everywhere* if they change.
- ✅ **Team:** Trevor Brown + Adam Sanchez only.
- 🚫 **No alcohol** word or implication on any profile, ever. Do not enable alcohol attributes on GBP/Yelp.
- 🚫 **No claimed reviews, ratings, awards, or press** that don't exist.
- ⚠️ **No phone number** is published today (email-only). If a phone is ever added, it must be identical on every profile — inconsistent NAP is a classic local-signal killer.

---

## 7. Prioritized fix list (this is the citation half of the roadmap)

| # | Action | Effort | Impact | Why |
|---|--------|--------|--------|-----|
| 1 | **Create + verify Google Business Profile** | Low | 🔥🔥🔥 | Primary local source for Google AI Overviews/Gemini; unlocks Google reviews. |
| 2 | **Create Yelp "From the Business" + start collecting reviews** | Low | 🔥🔥🔥 | The corroboration marketplaces beat us with. |
| 3 | **Systematic review collection** (Google + Yelp) — ask every guest | Med (ongoing) | 🔥🔥🔥 | Ranked "best" prompts hinge on review volume. |
| 4 | **Add `FAQPage` schema** answering the top buyer prompts | Low | 🔥🔥 | Pulled near-verbatim by answer engines. |
| 5 | **List public dinners on Luma/Eventbrite** | Low | 🔥🔥 | Third-party proof of real events; cited for "things to do." |
| 6 | **Bing Places + LinkedIn company page** | Low | 🔥 | Corroboration breadth; Copilot + B2B prompts. |
| 7 | **Expand `Service` + add `Review`/`aggregateRating` schema** (after reviews exist) | Med | 🔥🔥 | Each offering becomes its own retrievable, rated entity. |
| 8 | **Earn 2–3 press/podcast/listicle mentions** | High | 🔥🔥 | The durable corroboration layer; compounds. |

Items 1–5 are weeks of low-effort work that would plausibly move the AI Visibility Score more than anything else in this system. The [content roadmap](../05-content/content-roadmap.md) sequences these against the on-site content builds.
