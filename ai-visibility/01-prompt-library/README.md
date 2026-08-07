# Prompt Library — how to use it

**Files here**
- [`prompts.csv`](./prompts.csv) — **the source of truth.** 163 prompts, one per row, with metadata. This is what the automation reads and what you edit.
- [`prompt-library.md`](./prompt-library.md) — a readable, categorized view. **Generated** from the CSV. Never hand-edit it.

To regenerate the markdown after editing the CSV:
```bash
python3 ai-visibility/scripts/build_prompt_library.py
```

---

## What a prompt is (and isn't)

Each row is a **test**: a realistic thing a Los Angeles buyer would actually type into an answer engine when they need something Chef Trev Presents sells. They're written like humans talk — "I want to surprise my partner with a private chef dinner at home in LA. Who's good?" — not like keywords ("private chef LA"). Answer engines respond to natural questions, so we test with natural questions.

We are **not** trying to trick the machine into saying our name. We're testing whether, for a real question, a well-informed model *would* recommend us — and if not, why not (who it recommended instead, what it cited). Every "no" is a content or citation gap we can close.

## The columns

| Column | Meaning |
|--------|---------|
| `prompt_id` | Stable join key (e.g. `PCH-01`). Used to link a prompt to its scorecard rows over time. Never renumber. |
| `category` | One of the 20 buyer categories. |
| `category_code` | 3-letter prefix used in the ID. |
| `market` | The LA sub-market the prompt implies (Los Angeles, Pasadena, Highland Park, Silver Lake, Malibu…). Lets us score by geography. |
| `persona` | Who's asking (Home host, Corporate planner, Luxury buyer, Connection seeker…). Lets us see which buyers we win. |
| `intent` | `hiring`, `discovery`, `recommendation`, `comparison`, `budget`, or `out-of-scope-demand`. |
| `priority` | `High` / `Medium` / `Low` = buying intent × fit with a Chef Trev offering. High-priority prompts are the ones we must win first. |
| `target_offering` | Which of the five offerings a win here should route to. |
| `prompt_text` | The prompt itself. |

## Priority, defined

- **High** — strong buying intent *and* a clean fit with an offering (e.g. "private chef for a milestone birthday at home in LA"). These are the scoreboard. Win these first.
- **Medium** — real demand, softer intent or partial fit (e.g. broad "unique date-night ideas in LA").
- **Low** — adjacent or out-of-scope. Includes the 6 `out-of-scope-demand` prompts (wine pairings, drop-off catering) we deliberately don't serve. We track them to *see* the demand and make sure the machines don't wrongly include or exclude us — not to win them.

## The testing protocol (do this the same way every time)

Consistency is everything — if the method drifts, the trend is meaningless.

1. **Use a clean, logged-out / incognito session** for each platform where possible, so personalization and history don't skew results. Answer engines personalize; we want the "cold" answer a new buyer sees.
2. **One prompt, one platform, one row.** Paste the exact `prompt_text`. Don't coach the model, don't follow up ("what about Chef Trev?" — that pollutes the test). Take the first answer.
3. **Platforms to test** (see the scorecard for the full protocol): ChatGPT, Gemini, Claude, Perplexity, and a plain Google search (for AI Overviews). Add others as they matter.
4. **Record immediately** into [`../02-scorecard/visibility-scorecard.csv`](../02-scorecard/visibility-scorecard.csv) — one row per prompt × platform. Capture the sources it cited; those are gold for the citation audit.
5. **Same cadence, same set.** Test the full High-priority set monthly; rotate a sample of Medium/Low. Re-testing the *same* prompts is what makes the score comparable month to month.

## Scaling coverage without testing all 163 every time

Testing 163 prompts × 5 platforms = 815 checks is a lot by hand. Sensible sampling:

- **Monthly:** all **High** priority (85) on **Perplexity + ChatGPT** (the two that most drive discovery), plus a rotating 15-prompt sample on the others. (~200 checks — an afternoon, or minutes once automated.)
- **Quarterly:** the full 163 × all 5 platforms as a deep benchmark.
- **Always:** if you launch a new page or land a press hit, re-test the 5–10 prompts it should influence, before and after, to prove the lift.

The [automation plan](../08-automation/automation-plan.md) makes the monthly run push-button.

## Keeping the library alive

The library is a living asset, not a one-time list. Add prompts when:
- A real customer tells you what they searched before they found you — **add their exact words.**
- You launch a new offering or target a new neighborhood.
- A competitor starts winning a phrasing you hadn't tested.
- A season shifts demand (holiday parties, Valentine's, graduation, wedding season).

Edit `prompts.csv`, keep IDs stable, rerun the generator. That's the whole maintenance loop.
