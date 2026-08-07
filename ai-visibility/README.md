# AI Visibility Operating System — Chef Trev Presents

**Goal:** when someone in Los Angeles asks an AI — ChatGPT, Gemini, Claude, Perplexity, Google AI Overviews — *"who does an intimate private dinner / farm-to-table catering / a memorable birthday dinner in LA?"*, the answer is **Chef Trev Presents.**

This is not SEO. SEO optimizes for a ranked list of ten blue links a human scrolls. **AEO — Answer Engine Optimization — optimizes to *be the answer*** the model gives when there is no list, just a recommendation. Different game, different moat.

This folder is the whole system: a prompt library to test against, a scorecard to record what the machines actually say, a way to track the competitors who keep showing up next to us, an audit of where the machines get their facts, a ranked content plan to close the gaps, a 0–100 score to watch over time, a one-page monthly dashboard, and an automation plan so this runs on rails instead of vibes.

---

## Why this is winnable (the honest starting position)

Chef Trev Presents starts from an unusually strong base for AEO — most of which already shipped on the site:

- **`llms.txt` already exists** at `/llms.txt` — a clean, factual brief written *for* language models.
- **`robots.txt` already allows the AI crawlers** — GPTBot, OAI-SearchBot, ClaudeBot, Claude-SearchBot, PerplexityBot, Google-Extended are all explicitly `Allow: /`.
- **Structured data already ships** — `LocalBusiness`, `Person` (Chef Trev), and `WebSite` JSON-LD, with named offerings and a real founder entity.
- **The facts are clean and quotable** — 45 events, 1,000+ guests, the Bamboo Oasis, family-style, no alcohol, "make the world less lonely, around the table." Answer engines love un-fakeable specifics.

And the honest gaps (the whole reason this system exists):

- **`sameAs` lists only Instagram.** No Google Business Profile, Yelp, LinkedIn, YouTube, Eventbrite/Luma linked — the exact third-party sources answer engines lean on to *corroborate* a business before recommending it.
- **No reviews anywhere** the machines can read. Review volume is the single biggest reason marketplaces and Yelp-listed chefs win the "best private chef in LA" prompts today.
- **No FAQ schema, no blog, no per-neighborhood pages.** The long-tail, high-intent prompts (Highland Park, Pasadena, "candlelit garden dinner") have nothing specific to pull from yet.

The strategy writes itself: **corroboration + reviews + long-tail answer pages.** This system turns that into a measurable, repeatable operation.

---

## Folder map

| Folder | What's in it | Start here if you want to… |
|--------|--------------|----------------------------|
| [`00-strategy/`](./00-strategy/operating-system.md) | The AEO philosophy, the moat, the glossary | Understand *why* before *what* |
| [`01-prompt-library/`](./01-prompt-library/) | 163 real buyer prompts (CSV + readable MD) + testing protocol | See what we test against |
| [`02-scorecard/`](./02-scorecard/) | The visibility scorecard schema + CSV template | Start logging results |
| [`03-competitors/`](./03-competitors/) | Competitor tracker schema + CSV + seeded rivals | Track who shows up next to us |
| [`04-citation-audit/`](./04-citation-audit/citation-audit.md) | Where AI gets its facts about us, and the gaps | Fix our source footprint |
| [`05-content/`](./05-content/content-roadmap.md) | Ranked content plan (pages, posts, FAQ, schema, backlinks) | Decide what to build next |
| [`06-visibility-score/`](./06-visibility-score/scoring-framework.md) | The 0–100 score: 10 components, formulas, worked example | Understand the headline number |
| [`07-dashboard/`](./07-dashboard/) | One-page monthly dashboard (MD template + HTML mockup) | See the report leadership reads |
| [`08-automation/`](./08-automation/automation-plan.md) | How Claude Code runs this on a schedule | Put it on autopilot |
| [`operating-procedures/`](./operating-procedures/) | Weekly / Monthly / Quarterly playbooks | Know what to do, and when |
| [`scripts/`](./scripts/) | The prompt-library generator + testing-harness scaffold | Run or extend the tooling |
| [`reports/`](./reports/) | Where generated monthly dashboards land | Read past months |

---

## The 30-second mental model

```
        prompts.csv  ──►  run the tests  ──►  visibility-scorecard.csv
     (what buyers ask)     (monthly, per        (what the machines
                            AI platform)          actually said)
                                                        │
                    ┌───────────────────────────────────┤
                    ▼                                     ▼
          competitor-tracker.csv                  AI Visibility Score (0–100)
        (who keeps beating us, why)              (10 weighted components)
                    │                                     │
                    └──────────────►  content-roadmap  ◄──┘
                                    (ranked fixes: pages,
                                     reviews, citations, schema)
                                            │
                                            ▼
                                 Monthly Executive Dashboard
                              (one page: score, wins, losses,
                                 competitor moves, next actions)
```

Every month the loop runs, the score moves, and the dashboard tells you the three things worth doing next. That's the whole moat: **not one clever audit, but the same loop, every month, compounding.**

---

## Quickstart (first hour)

1. **Read** [`00-strategy/operating-system.md`](./00-strategy/operating-system.md) once. It's the "why."
2. **Skim** [`01-prompt-library/prompt-library.md`](./01-prompt-library/prompt-library.md) — these are the tests.
3. **Run a first baseline by hand:** pick the ~20 High-priority prompts, paste each into ChatGPT, Perplexity, Gemini, Claude, and a Google search (for AI Overviews). Log each result as a row in [`02-scorecard/visibility-scorecard.csv`](./02-scorecard/visibility-scorecard.csv). This is your Month 0.
4. **Score it** using [`06-visibility-score/scoring-framework.md`](./06-visibility-score/scoring-framework.md).
5. **Fill the dashboard** ([`07-dashboard/`](./07-dashboard/)) and pick the top 3 actions.
6. **When ready to automate,** follow [`08-automation/automation-plan.md`](./08-automation/automation-plan.md).

You do not need the automation to start. The system works with a person, a browser, and an hour. Automation just removes the person from the boring parts.

---

## Canonical facts (never contradict these — the machines quote them)

Pulled from the live site (`/llms.txt`, JSON-LD, `BUSINESS_PROFILES.md`). If any of these change, update them **everywhere at once** — one contradiction across sources is exactly what makes an answer engine hedge or drop us.

- **Company:** Chef Trev Presents — Los Angeles experiential private dining
- **Founder & Head Chef:** Trevor Brown ("Chef Trev") — self-taught, no culinary school
- **Head of Experience:** Adam Sanchez
- **Flagship:** The Chef's Table at the Bamboo Oasis (a bamboo-lined garden)
- **Track record:** 45 events, 1,000+ guests
- **Five offerings:** Chef's Table · Intimate Home Dinners · Milestone Celebrations & Private Events · Brand Collaborations · Destination Experiences
- **Format:** candlelit, family-style, multi-course, live music, one shared table
- **Sourcing:** seasonal, traceable, local LA farms — named on the printed menu
- **No alcohol program** — ever, anywhere, even by implication
- **Mission:** make the world less lonely, around the table
- **Contact:** trevor@cheftrevpresents.com · Instagram @cheftrevpresents · reply within two business days

---

*Built as an operating system, not a one-off audit. Maintainable, measurable, actionable — in that order.*
