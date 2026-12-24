---
name: phone-check
description: Check the Chef Trev Presents site at iPhone size before saying a change is ready. Use after any edit to pages, components, CSS, photos or copy in chef-trev-site, and always before telling Trevor a preview is ready or a pull request can go live.
---

# Phone check

`DESIGN_MANIFESTO.md` §6 makes a look at 390px a required step before anything is called done. This is that step. Find the problem here, so Trevor doesn't find it on his phone.

1. From `chef-trev-site/`, build and check the pages you changed. If you changed a shared component or `index.css`, check them all.
   ```
   npx vite build
   node scripts/phone-check.mjs /menu /about   # some pages
   node scripts/phone-check.mjs                # every page
   ```
   If it says no browser is available, push the branch and use the **Phone check** run on the pull request. Its screenshots are attached to the run.
2. Fix every PROBLEM. Read each "Look at" note, then fix it or decide it's fine.
3. **Open the screenshots in `phone-check/` and look at them.** The script can't judge these:
   - Hero text is easy to read over the photo.
   - Photo crops keep faces and hands in frame.
   - Buttons sit on one line, with clear space above.
   - Nothing is cut off, cramped or overlapping. Padding still feels paced, not uniform (§7).
4. Run it again after fixing.
5. When you tell Trevor it's ready, say which pages you checked on a phone and what you fixed. Name anything you couldn't check. If you couldn't open the screenshots, say so and ask him to look.

It never submits the inquiry form, so the place card a guest sees after sending isn't covered. Check that by hand if you change `Contact.tsx`, and don't send a real inquiry to do it.
