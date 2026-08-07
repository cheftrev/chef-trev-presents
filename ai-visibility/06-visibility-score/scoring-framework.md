# AI Visibility Score (0–100) — the framework

One number, tracked monthly, that answers: **"How recommendable is Chef Trev Presents to AI answer engines right now?"** It rolls ten weighted components into a single score so the trend is legible without reading every scorecard row. It is a **management instrument** — designed to move when we do the right work, and to show *which* lever moved it.

**Score = Σ (component sub-score 0–100 × weight)**, weights summing to 1.00.

---

## The ten components, weights, and what each measures

| # | Component | Weight | Measures | Data source |
|---|-----------|:------:|----------|-------------|
| 1 | **Mention Frequency** | **0.20** | Do we get named at all, for the prompts that matter? | Scorecard |
| 2 | **Competitive Share of Voice** | **0.15** | Of all the names the machines give, how many are ours? | Scorecard + competitor tracker |
| 3 | **Local Authority** | **0.12** | Do the local sources answer engines trust (GBP, Yelp, listings) exist, verified, consistent? | Citation audit |
| 4 | **Citation Quality** | **0.10** | When mentioned, how high are we placed, and is *our own* source cited? | Scorecard |
| 5 | **Review Strength** | **0.10** | Volume, rating, spread, and recency of real reviews. | Citation audit |
| 6 | **Brand Consistency** | **0.08** | Do our facts match across every source (no contradictions, no alcohol drift)? | Citation audit |
| 7 | **Website Coverage** | **0.08** | Is there an on-site page/FAQ that answers each buyer prompt cluster? | Content audit |
| 8 | **Topical Authority** | **0.07** | Depth/breadth of content proving genuine expertise. | Content audit |
| 9 | **Trust Signals** | **0.05** | Schema completeness, earned media, `sameAs` breadth, founder entity. | Citation audit |
| 10 | **Freshness** | **0.05** | How recently the footprint was meaningfully updated. | Site + scorecard |
| | **Total** | **1.00** | | |

**Why these weights.** Outcomes lead: *Mention Frequency* + *Share of Voice* (0.35 combined) are what visibility actually *is*. The next band — *Local Authority, Citation Quality, Review Strength* (0.32) — are the levers that most move those outcomes for a local, corroboration-thin business like ours. The remainder are enabling conditions. If a component ever stops changing decisions, cut its weight and redistribute; the framework is meant to be tuned, versioned, and dated.

---

## How each sub-score (0–100) is calculated

Components 1, 2, 4 are **computed from the scorecard** (objective). Components 3, 5, 6, 7, 8, 9, 10 are **checklist/rubric based** from the audits (repeatable, semi-objective). A helper can auto-compute the scorecard ones — see the [automation plan](../08-automation/automation-plan.md).

### 1. Mention Frequency — *from scorecard*
```
= 100 × (High-priority prompt×platform tests where mentioned = Y)
        ÷ (all High-priority prompt×platform tests this run)
```
The purest outcome metric. Compute over High-priority prompts only so the number reflects the fights that matter.

### 2. Competitive Share of Voice — *from scorecard*
```
= 100 × (our mentions) ÷ (our mentions + all tracked-competitor mentions)
```
across the tested prompts. 100 = we're the only name that ever comes up; 20 = we're one of ~five. Rising SOV = we're taking recommendation slots from rivals.

### 3. Local Authority — *checklist, sum to 100*
| Item | Points |
|------|:------:|
| Google Business Profile created **and verified** | 30 |
| Yelp business listing live | 15 |
| ≥1 event platform (Luma/Eventbrite) with real listings | 10 |
| Bing Places live | 10 |
| Apple Business Connect live | 5 |
| NAP + facts identical across all the above | 15 |
| ≥2 neighborhood/local pages live on-site | 15 |

### 4. Citation Quality — *from scorecard*
```
= 0.5 × PositionScore + 0.5 × (100 × ctp_source_cited rate among mentions)
```
where **PositionScore** averages, over rows where mentioned = Y:
`rank 1 → 100 · rank 2 → 80 · rank 3 → 60 · rank 4–5 → 40 · mentioned but unranked → 50`.
Rewards being placed *high* and, crucially, being backed by *our own* citation rather than described secondhand.

### 5. Review Strength — *rubric by real review footprint*
| State | Score |
|-------|:-----:|
| No machine-readable reviews anywhere | 0 |
| 1–9 real reviews, one platform | 20 |
| 10–24 reviews, ≥4.5 avg, one platform | 45 |
| 25–49 reviews, ≥4.6 avg, ≥2 platforms, some recent | 70 |
| 50+ reviews, ≥4.7 avg, ≥2 platforms, steady recency | 90 |
| Above + reviews actively cited by an answer engine (seen in scorecard) | 100 |
*Real reviews only. Fabrication scores 0 and is a brand violation.*

### 6. Brand Consistency — *checklist*
```
= 100 × (live sources where name + key facts + no-alcohol all match canonical)
        ÷ (all live sources)
```
Minus **20** if any source implies alcohol, and minus **15** if any core number contradicts (e.g. a stale "30 events" somewhere). Starts high while few third-party sources exist; the discipline is keeping it there as the footprint grows.

### 7. Website Coverage — *rubric*
```
= 60 × (prompt categories with a dedicated matching page/section ÷ 20)
+ 25 × (FAQ coverage of top buyer questions, 0–1)
+ 15 × (schema completeness: LocalBusiness ✓, Person ✓, FAQPage, per-offering Service, Review — fraction present)
```

### 8. Topical Authority — *rubric*
| Signal | Points (cap 100) |
|--------|:----------------:|
| 5 offering pages, each with real depth | 30 |
| Founder entity with dedicated page | 15 |
| Blog/journal: 1 pt per genuinely useful post, cap | 25 |
| Menu/sourcing content naming farms | 15 |
| Internal linking connecting clusters | 15 |

### 9. Trust Signals — *checklist, cap 100*
| Signal | Points |
|--------|:------:|
| `FAQPage` schema live | 15 |
| Full per-offering `Service` schema | 15 |
| `Review`/`aggregateRating` schema (real) | 15 |
| Strong `Person` (founder) entity + page | 15 |
| `sameAs` breadth: +8 per verified profile (GBP, Yelp, LinkedIn, YouTube, IG…), cap 30 | 30 |
| ≥1 earned media / press / podcast mention | 10 |

### 10. Freshness — *rubric by "months since meaningful update"*
| Most recent meaningful update (page, post, review, event date, profile edit) | Score |
|------|:-----:|
| ≤1 month | 100 |
| ≤3 months | 75 |
| ≤6 months | 50 |
| ≤12 months | 25 |
| >12 months | 0 |

---

## Score bands (how to read the headline number)

| Band | Label | What it means |
|------|-------|---------------|
| 0–30 | **Emerging** | The machines barely know us; wins are incidental. |
| 31–50 | **Building** | Real presence forming; corroboration still thin. |
| 51–70 | **Competitive** | We're a regular answer for our core prompts. |
| 71–85 | **Strong** | Usually named, often first, on our moat prompts. |
| 86–100 | **Dominant** | The default answer for LA experiential private dining. |

---

## Worked example — estimated Month 0 baseline

Using the current state (owned layer strong; no GBP/Yelp/reviews; schema partial). Scorecard components are **estimates** until the first real run replaces them.

| Component | Sub-score | Weight | Contribution | Note |
|-----------|:--------:|:------:|:-----------:|------|
| Mention Frequency | 25 | 0.20 | 5.0 | Named occasionally, mostly on niche "candlelit garden / supper club" prompts. |
| Competitive Share of Voice | 15 | 0.15 | 2.3 | Marketplaces + national brands hold most slots. |
| Local Authority | 8 | 0.12 | 1.0 | Site only; no GBP/Yelp/listings/local pages. |
| Citation Quality | 45 | 0.10 | 4.5 | When named, mid-rank; our page cited ~a third of the time. |
| Review Strength | 0 | 0.10 | 0.0 | None machine-readable. **The single biggest drag.** |
| Brand Consistency | 85 | 0.08 | 6.8 | Owned sources fully consistent; little third-party to contradict yet. |
| Website Coverage | 50 | 0.08 | 4.0 | Great offering pages; no FAQ, no local/answer pages, partial schema. |
| Topical Authority | 40 | 0.07 | 2.8 | Strong offerings + menu; no blog, no founder page. |
| Trust Signals | 35 | 0.05 | 1.8 | Good base schema; IG-only `sameAs`; no FAQ/Review schema, no press. |
| Freshness | 60 | 0.05 | 3.0 | Site recently updated but static. |
| **TOTAL** | | | **≈ 31 / 100** | **Band: Building (just over the line).** |

**The story the score tells:** the owned layer (Brand Consistency 85, Freshness 60, Coverage 50) is carrying almost the entire score, while the outcome and proof layers (Review Strength **0**, Local Authority **8**, Share of Voice **15**) sit near the floor. Translation: *we look great to anyone who visits our site, and nearly invisible to the machines that decide who to recommend.* Exactly the P0 roadmap — GBP, Yelp, reviews, FAQ, local pages.

### Projected after P0 + early P1 (illustrative target, ~2 quarters)
GBP+Yelp live and verified (Local Authority → ~55), 25+ real reviews (Review Strength → ~70), FAQ + 2 local pages + Service schema (Coverage → ~75, Trust → ~65), which lifts Mention Frequency → ~50 and SOV → ~30:

Recomputed total ≈ **58–62 / 100 → Band: Competitive.** Roughly *doubling* the score with weeks of mostly-low-effort work — because we're filling the components currently near zero, which is where the marginal points are cheapest.

---

## Rules that keep the score honest

1. **Same method every month.** The score only means something as a *trend*. Freeze the recipe; when you must change it, bump a version and note it, and don't compare across versions without recomputing history.
2. **Estimates are flagged, not hidden.** Until a real scorecard run exists, components 1/2/4 are estimates — label them so.
3. **The score serves the actions, not vice versa.** Never optimize the number by gaming a component (fake reviews, keyword pages). That corrupts the instrument and the brand. Move the real thing; the score follows.
4. **One decimal, no false precision.** Report as a whole number with a ±band. "31, Building" — not "31.14."
