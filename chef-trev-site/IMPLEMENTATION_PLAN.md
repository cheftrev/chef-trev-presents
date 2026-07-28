# Chef Trev Presents — Implementation Plan
Companion to `CREATIVE_AUDIT.md`. Every recommendation from the audit, ranked by Impact × Effort, with reasoning, followed by a recommended sequence. Section numbers below (e.g. "2.1," "3.4") refer back to the matching finding in the audit.

**Framing note:** Home and About are already built. Experiences, Menu, Gallery, Contact, and NotFound are not. That split drives most of the categorization below — fixing/polishing what already exists is cheap because the files are small and the risk is contained; rebuilding a page that doesn't exist yet in final form is never a "quick win," because there's no way to do it properly in under an hour regardless of how simple any one piece looks in isolation.

Section 5 of the audit (site-wide principles) isn't re-ranked here as standalone tasks — those are standards applied *while* doing the work below, not separate line items. Each principle is tagged to the task(s) it governs.

---

## Quick Wins (under 30 minutes each)

**QW-1 — Fix the Navigation/mobile-menu color bug (audit 2.1).**
Two hardcoded `oklch(..._60/...)` values in `Navigation.tsx` (scrolled-state nav bg, mobile menu overlay bg) need to become the hue-152 equivalents. It's a two-line find/replace in one file, no layout risk, no judgment calls. **Impact: high** — it's a visible, live bug on every single page right now. **Effort: minimal.** Best ratio on the entire list; do this first, if only because it's currently corrupting how every other page looks during review.

**QW-2 — Swap Nav + Footer CTA to "Request Your Seat" (subset of 3.5).**
"Book an Experience" appears in the desktop nav, the mobile nav overlay, and possibly the footer — all three are the same one-line label change, in components already fully built. **Impact: medium-high** — this is the one piece of chrome present on every page, including the two already-finished ones, so it's currently the most visible remaining "old voice" artifact on Home and About. **Effort: minimal** — direct text swap already specified by the Fable pass.

**QW-3 — Footer copy pass (mission line, section labels, drop the 📍 emoji).**
Already fully specified by the Fable copy pass; this is pasting in already-approved lines. **Impact: low-medium** — footer is low-attention real estate, but it's on every page and the emoji is the one glyph in the whole site that breaks the type system. **Effort: minimal.**

**QW-4 — Fix Home's hero anchoring for mobile (2.2).**
Change the hero's flex alignment from vertically centered to bottom-anchored (matching every other hero on the site), confirm the gradient still reads well, re-screenshot at 390px. **Impact: high** — first thing a mobile visitor sees, and it's currently a real legibility failure. **Effort: minimal-to-low** — one class change plus a live mobile re-check, contained entirely to Home.tsx.

**QW-5 — Bump hero type size on Home + About only (subset of 3.1).**
Push both already-built heroes closer to the brief's 96–120px ceiling. Scoping this to the two finished pages (not the other four, which will get new heroes when rebuilt) keeps it genuinely quick — a class-level change, checked at two breakpoints, on two files. **Impact: medium-high** — directly answers the audit's biggest recurring note ("confidence"). **Effort: low.**

**QW-6 — Tighten Home's 3-photo grid on mobile (3.6).**
Adjust the grid to something less vertically heavy at 390px (shorter aspect ratio, or a 2-up mobile layout) — contained to one section of Home.tsx. **Impact: medium** — fixes a real pacing drag on mobile, the device most visitors will use. **Effort: low.**

**QW-7 — Apply the grain rule to Home + About (3.4).**
Once the rule is stated (full-bleed gets grain, framed/contained photo blocks don't), applying it is just adding/removing a class in a handful of already-identified spots across two files. **Impact: low-medium** — subtle, but it removes an inconsistency the audit called out by name. **Effort: minimal.**

**QW-8 — Rebuild NotFound (page-specific, section 4).**
It's a 30-line page with no images and no complex layout, and the Fable pass already wrote the full replacement copy ("This page isn't on the menu."). This is really a copy-paste plus maybe one small layout polish. **Impact: low-medium** — low-traffic page, but currently the single most generic-feeling page on the site relative to how cheap it is to fix. **Effort: minimal** — smallest page on the site, zero new assets needed.

*Quick Wins total: roughly 2–3 hours of work across eight items, all contained to files that already exist and are already approved.*

---

## High-Leverage (1–3 hours each)

**HL-1 — Section padding rhythm pass on Home + About (3.2).**
Go through both built pages and intentionally vary vertical padding — generous on quiet-moment beats (Mission-style statements, closing CTAs), tighter on denser multi-paragraph sections. Unlike the Quick Wins, this requires actual judgment per section and re-checking the feel at both breakpoints, not just a mechanical swap. **Impact: medium** — it's the difference between "restrained" and "templated," which is the audit's central theme. **Effort: medium** — no new content or components, but real design decisions section-by-section on two full pages.

**HL-2 — Gallery copy, caption, and H1 swap (page-specific, section 4).**
The Fable pass already rewrote all 24 captions/alt-text pairs and the new H1 ("Real nights."), so this is largely mechanical — but 24 individual edits plus verifying each still reads correctly across all four filter categories is real, bounded work, not a five-minute fix. Optionally also restyle the filter pills (audit notes they're generic UI-kit styling) if time allows within this window. **Impact: medium** — brings Gallery, which is already structurally close to the brief, the rest of the way to spec. **Effort: medium** — volume of edits + cross-filter QA, but zero structural risk since the masonry/lightbox scaffold is already right.

**HL-3 — Contact copy, microcopy, and form-logic updates (page-specific, section 4; folds in 2.4's "48 hours" fix).**
This is more than a copy swap: it includes replacing validation/error messages, standardizing the reply time to "two business days" (fixing the factual inconsistency flagged in 2.4), and removing the double success-message pattern (drop the toast, keep only the confirmation screen) — that last part is a real logic change in `handleSubmit`, not just text. **Impact: medium-high** — this is the site's actual conversion page; the wrong reply-time promise and a doubled success message are both trust-eroding details on the page where trust matters most. **Effort: medium** — touches component state/logic as well as copy, but no new layout or images needed.

*High-Leverage total: roughly 4–7 hours across three items, all still working with existing structure — no new page architecture yet.*

---

## Major Projects (page rebuilds — each effectively a half-day-plus)

**MP-1 — Menu page rebuild (2.3, folds in 2.4's "digestif" fix).**
The audit's own highest-leverage finding: the cream, black-on-cream "printed menu" treatment doesn't exist yet at all, the course names need replacing with the brief's real dishes, the hairline-divider list needs to become the one-course-at-a-time scroll reveal the motion spec calls for, and the digestif line — a live factual contradiction — needs to go. This is a full structural rebuild, not a polish pass: new section styling, a genuinely different visual register from every other page (light instead of dark), new motion behavior, and new copy, all at once. **Impact: highest on the list** — the audit specifically calls this the page where the brief gives the most differentiated art direction and where the current implementation is the most generic. **Effort: high** — new layout pattern, new color-mode section, new scroll-triggered motion, full copy replacement.

**MP-2 — Experiences page rebuild (page-specific, section 4).**
Currently a mix of three different section patterns stitched together (a numbered 3-card "how it works" grid, then two different two-column layouts for Brand Collaborations/Destination) covering only 3 of the brief's 5 offerings. Needs to become one consistent shape — five full-width alternating bands — which means new layout code, not adaptation of what's there. Also carries the two most on-the-nose "luxury template" phrases on the site ("Dining as Art," "White-Glove Experiences"), so nothing about this page can be a light touch-up. **Impact: high** — most structurally inconsistent page on the site today. **Effort: high** — effectively building five new sections in a new shared band component, plus copy and image selection for two offerings that don't currently have dedicated sections at all.

*Major Projects total: these are the two pages where "1–3 hours" isn't a credible estimate for doing it to the standard the rest of the audit sets — budget a genuine working session for each, not a quick pass between other tasks.*

---

## Recommended implementation order

1. **QW-1** (Nav color bug) — first, unconditionally. It's currently visible on every page you'll be looking at while doing everything else on this list, including your own review of each subsequent change.
2. **QW-4** (Home hero mobile anchor) — highest-impact remaining bug, fully contained, no dependencies.
3. **QW-2, QW-3** (Nav/Footer CTA + footer copy) — batch together, same components, same review pass.
4. **QW-5, QW-6, QW-7** (hero type size, 3-photo grid mobile pacing, grain rule) — batch together as one "Home + About polish pass," since all three touch the same two files and are best reviewed together rather than as five separate diffs.
5. **QW-8** (NotFound rebuild) — smallest page, clears it off the list entirely before moving to bigger work.
6. **HL-1** (padding rhythm pass, Home + About) — do this right after the polish pass above, while those two pages are already loaded in your attention; it's the natural last word on "are Home and About actually done."
7. **HL-3** (Contact) — ahead of Gallery, because it fixes a live factual/trust issue (reply-time inconsistency, doubled success message) and because Contact is the page every other page's CTA points to — worth locking down early.
8. **HL-2** (Gallery) — last of the High-Leverage tier; lowest risk of the three, closest to spec already, fine to do whenever it fits.
9. **MP-1** (Menu) — first Major Project. The audit calls it the single highest-leverage page on the site; it's also the page most likely to need iteration (new color-mode section, new motion pattern), so starting it earlier leaves more runway to refine before the whole site goes up for final review.
10. **MP-2** (Experiences) — last, once the "one page, one shape" principle has already been proven out once on Menu — building the second new structural pattern tends to go faster once the first one (Menu's cream treatment) has established the pattern of "how we build a page that doesn't reuse the two-column template."

This clears every quick and medium-effort item first — including the two live bugs and the one factual error — before either Major Project begins, so nothing gets touched twice and the two hardest pages get built against a fully clean, fully consistent foundation.
