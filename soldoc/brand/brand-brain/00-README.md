# Sthenara Brand Brain: setup guide

Lives in `soldoc/brand/brand-brain/`. A set of knowledge files for a Claude Project, so every chat started there already knows Sthenara. Built 2026-12-01 from the owner's answers of that day (`soldoc/brand/owner-answers-2026-12-01.md`) and a 12-agent benchmark of cabin-stay and Marriott brand websites (`soldoc/benchmark/`). Sthenara has no live website, approved copy, identity or business plan yet, so most of this brain is **PROPOSED** and waits on the owner. Since 2026-12-02 a first website exists in `Sthenara_FE/src` (committed on the `dev` branch, **not deployed**); its copy is PROPOSED and every unknown fact shows as a "To confirm" slot (later on 2 Dec: a realistic value tagged "Sample"; samples are examples, never facts). Updates go in the Changelog at the bottom.

## The 6 knowledge files

| File | What it gives Claude |
|---|---|
| `04-the-sthenara-system.md` | **Read first.** What Sthenara is: stays in towable cabins (on wheels, bought from a supplier) in the Philippines. Who does what, what may and may not be said. |
| `01-brand-kit.md` | PROPOSED visual identity: palette with hex codes and contrast ratios, Newsreader and Figtree, UI rules from the benchmark, photo rules and image briefs. |
| `02-voice-rules.md` | PROPOSED voice: five traits, the "Book" call to action, Philippine formats (pesos, rates per night for 2, GCash, Viber, Messenger), words never to use, truth rules. |
| `03-brand-dna.md` | The six DNA lines with `[TO CONFIRM]` where the owner has not decided, candidate guest segments, the competitor landscape, proof we do not have. |
| `05-postcard-cabins-design-reference.md` | The main design benchmark: what Postcard Cabins does well, where it falls short, the Sthenara standard that follows. **Never named in public copy.** |
| `06-marriott-brands-layout-reference.md` | Layout, labels and booking patterns from the Marriott brand sites, with the owner's ranking checked claim by claim. **Never named in public copy.** |

`brain.json` is the machine-readable manifest (read order, never-print names, banned phrases, owner corrections). `_writer-brief.md` holds instructions for agents and is not a source.

## Set it up (5 minutes)

1. **Project:** Claude → Projects → New project → "Sthenara Brand Brain".
2. **Brand kit:** upload `01-brand-kit.md`. No logo files exist yet (suggested paths are in the kit, §1).
3. **Voice:** upload `02-voice-rules.md`.
4. **Brand DNA:** upload `04-the-sthenara-system.md` and `03-brand-dna.md`.
5. **Knowledge:** upload `05-postcard-cabins-design-reference.md` and `06-marriott-brands-layout-reference.md` (internal only).
6. **Plan and research:** upload `soldoc/brand/owner-answers-2026-12-01.md` and `soldoc/benchmark/report-data.json` (internal only). There is no business plan, roadmap or rate card yet. Optional: `Sthenara_FE/src/content/site.ts` (the website's list of every fact, known or still to confirm; internal only).
7. **Project instructions:** paste the block below.

```
You are Sthenara's in-house creative team.
The product: stays in towable cabins (on wheels, bought from a supplier) set on chosen sites in the Philippines. Sthenara sells stays, not cabins.
Before writing or designing anything, follow the project files: 04-the-sthenara-system (what the product is; read first), 01-brand-kit (PROPOSED look), 02-voice-rules (PROPOSED voice), 03-brand-dna (guest and positioning, mostly to confirm), 05 and 06 (design benchmarks; never name them in public).
Rules: plain, specific, warm, second person, no superlatives. The main button always says "Book". Prices in pesos as "₱5,000", per night for a stated number of guests.
On the website, "Book" opens an enquiry form that hands the guest's message to Messenger, Viber or email (owner decision, 2 Dec 2026). There is no booking engine or online payment.
A draft website exists (Sthenara_FE, not live). Its copy is PROPOSED, and its "To confirm" slots are facts the owner has not set.
Website values tagged "Sample" are examples, never facts: never repeat one in a post, ad, listing or reply.
Never invent prices, cabin sizes, amenities, locations, drive times, guest counts, reviews or stats: none are set yet. Never name the cabin supplier. Never call any company a partner, dealer or "official" anything. Never say Sthenara sells cabins.
Never write: eco-friendly, sustainable, off-grid, zero impact, carbon neutral, luxury, world-class, best, hidden gem, Instagrammable, once-in-a-lifetime.
Never name Postcard Cabins, Getaway, Marriott or any brand in 05, 06 or the never-print lists, in public text, alt text, file names or image prompts.
Everything marked PROPOSED or [TO CONFIRM] is not settled; say so when you use it.
If a fact is not in the files, ask me instead of guessing.
```

## Current source documents (updated 2026-12-04)

| Document | Path | Status |
|---|---|---|
| Owner's answers (claims authority) | `soldoc/brand/owner-answers-2026-12-01.md` | current |
| Owner's Marriott ranking | `soldoc/benchmark/owner-ranking-2026-12-01.md` | current; owner's reading, claims checked in 06 |
| Benchmark notes (one file per site, market.md, seo.md) | `soldoc/benchmark/research` | current, internal |
| Benchmark report data | `soldoc/benchmark/report-data.json` | current, internal |
| Website copy and content model (PROPOSED, not live) | `Sthenara_FE/src` | PROPOSED, not live. Built 2026-12-02 on `dev`, not deployed. Facts in `Sthenara_FE/src/content/site.ts`; unknowns show as "To confirm" slots. Evidence that the rules can be written to, not approval of them |
| Front-end design spec | `Sthenara_FE/docs/superpowers/specs/2026-12-02-sthenara-frontend-design.md` | current, internal; only its "Owner decisions" table is settled (see below), the rest is PROPOSED. Names benchmark brands, so never public |
| Concept images (Canva, 2 Dec 2026) | `Sthenara_FE/public/images/concept` | PROPOSED, not live: six generated concept images and a hand-drawn sample floor plan, each captioned "Concept image" (or "Sample") on the site. Not photos of a real cabin or site. Listed in 01 §5 |
| Concept image map and alt text | `Sthenara_FE/src/content/images.ts` | PROPOSED, not live: which image fills which slot, with alt text |
| Cabin type photos (owner-supplied, 4 Dec 2026) | `Sthenara_FE/public/images/concept/cabins` | Concept images, not real photography: four 16:10 photos per cabin type (Gable, Panorama, Barrel, Loft, Basalt) and the home hero `panorama-cloud-ridge.webp`. Masters in `source-png/` (see open item 32) |
| Cabin types and sites (samples) | `Sthenara_FE/src/content/cabins.ts`, `Sthenara_FE/src/content/areas.ts` | PROPOSED samples (decisions 2 and 4): five cabin types, ten sites (one open sample site, nine planned areas). Not owner facts |
| Combined benchmark and build report | `soldoc/benchmark/combined-report-data.json` (built by `soldoc/benchmark/build_all.sh`; dated list of changes in `soldoc/benchmark/changelog.py`) | current, internal. Scored on the website as built (owner, 7 Dec 2026): 122/160, 1st of 20 |
| Philippine law used on the site (4 Dec 2026) | Data Privacy Act RA 10173; senior citizen and PWD discount RA 9994 and RA 10754; Gift Check Act RA 10962 | current as legal rules (checked with the AI council, 4 Dec); confirm the wording with a lawyer before launch |

Authorities: **identity**: none yet (01 is PROPOSED; the site applies it, which is not approval). **claims**: the owner's answers, plus the spec's "Owner decisions" table for the website. **plan** and **calendar**: none yet.

**Not sources:** `soldoc/benchmark/research/_brief.md` and `soldoc/brand/brand-brain/_writer-brief.md` (agent instructions); `Sthenara_FE/docs/superpowers/plans/2026-12-02-sthenara-frontend.md` (build plan for agents).

**Public paths** (`brain.json`, scanned by the audit for never-print names): `Sthenara_FE/src` and `Sthenara_FE/public`, the files that ship. `Sthenara_FE/docs` is internal and names benchmark brands on purpose.

**Superseded (do not use as a source):**
- The two separate reports, `soldoc/benchmark/report.html` (Site Benchmark) and `soldoc/benchmark/build-report.html` (Site Build): replaced on 4 Dec 2026 by the one combined report built from `soldoc/benchmark/combined-report-data.json`. `report-data.json` and `build-report-data-2026-12-03.json` remain only as its inputs.

## Step 5: start creating (starter prompts)

1. "Using 01 and 02, draft the home page first screen for Sthenara: headline, one line, button. Mark every fact we don't have as [TO CONFIRM]."
2. "Write the 'Before you go' page structure from 05 §6 and 02. Leave every amount and time as [TO CONFIRM]."
3. "Draft the 'The cabin' page layout from 01 §4 and 05, with empty slots for the spec we don't have yet."
4. "Review this copy against 02 and 04: list every banned word, unsourced claim or never-print name." (paste copy)
5. "Write an image-generation brief for the Sthenara cabin at dusk, following 01 §5."
6. "List the questions I must answer before the site can launch, from 03 and 04, ordered by how many pages each one blocks."
7. "Using 06, check this page layout for button wording, labels above fields and card order." (paste a screenshot or description)
8. "Draft a Facebook post announcing that Sthenara is coming, using only facts in 04."
9. "The owner has answered open item [N]. List every 'To confirm' slot in the draft site it fills, and the copy lines that change." (paste the answer)

## Owner decisions of 2026-12-02 (settled)

From the "Owner decisions" table in `Sthenara_FE/docs/superpowers/specs/2026-12-02-sthenara-frontend-design.md`. These are about the website only; they settle no rate, term or site.

| Topic | Decision | Touches |
|---|---|---|
| Stack | Next.js 16 App Router, React 19, Tailwind 4, TypeScript | 04 §2 (website row) |
| Unknown facts | ~~Shown as visible "To confirm" slots~~, all from one content file (`Sthenara_FE/src/content/site.ts`). **Superseded later on 2 Dec** by the samples row below | 02 §6 rule 1; open item 21 |
| Samples (later, 2 Dec) | Unknown facts show realistic **sample** values from the Philippine market research, each with a visible "Sample" tag; no link or hand-off is built from a sample. Samples are **not** owner facts: they settle no open item, and no claim may be made from them in any other channel | 02 §6 rule 12; 03 §7; 04 §6, §8; open item 22 |
| Images | Concept images generated in **Canva** (not Higgsfield) from the 01 §5 briefs, in `Sthenara_FE/public/images/concept`, each captioned "Concept image"; plus a hand-drawn sample floor plan. The towable image was the owner's own request ("a cabin that has wheels and can be hitched to a car") | 01 §5, §9 #17-#18; open item 23 |
| Book flow | Enquiry form → summary → hand-off to Messenger, Viber or email | Open item 6 (partly settled); 01 §9 #3; 02 §10 #3-#4; 04 §2, §7 #6 |
| Scope | Benchmark tiers 1 and 2: home, the cabin, locations, location page, book, before you go, groups, about. Tier 3 (host a cabin, gift a stay) is out | 03 §8 #12, #13, #15 |
| Git | Commit on `dev`; no push unless asked | Not deployed: no site copy is live |

## Owner decisions of 2026-12-03 and 2026-12-04 (settled)

From the owner's instructions while the site was built. They are about the website and its look; they settle no rate, term or site.

| Date | Topic | Decision | Touches |
|---|---|---|---|
| 3 Dec | Cabins | Every cabin is a cabin on wheels, towed to its site by truck; five cabin types, each with its own page and floor plan (samples, decision 4) | 04 §2, §4; `brain.json` R2b |
| 3 Dec | Logo | The crest is removed; the STHENARA wordmark stands alone, with "CABIN STAYS · PHILIPPINES" under it in the footer | 01 §1; open item 24 |
| 3 Dec | Sites | Ten sites across Luzon, the Visayas and Mindanao on real maps (one open sample site, nine planned areas, all samples) | 04 §8; open item 31 |
| 4 Dec | Map | Stay on Leaflet with the free OpenStreetMap tiles; a provider with a key (Stadia Maps, MapTiler) only if traffic grows | 01 §4 |
| 4 Dec | Reviews | Thirty example reviews on the site, each tagged "Example", until real reviews exist | 02 §6 rule 13; 03 §7; open item 27 |
| 4 Dec | Headline tone | "Built on wheels. Not on the land." was too aggressive; replaced by "A cabin on wheels, set where the view is." | 02 §1, §7 |
| 4 Dec | Imagery | Use the owner's cabin photos (`Sthenara_FE/public/images/concept/cabins`); hero is the Panorama on a ridge above the clouds. Rejected: a 360° view, whole-photo framing with blurred edges, a 4:3 cabin gallery | 01 §5 |
| 4 Dec | Reports | One combined report ("Sthenara Site Benchmark and Build") with a dated list of every change | Source register |
| 7 Dec | Scorecard | Score the website as built (pages, layout, images, booking flow, speed): 122/160, 1st of 20. Leave out anything that needs people: owner answers, real photos, videos, real reviews, DOT accreditation, legal review of the privacy policy and terms | 03 §7; 04 §8; benchmark report; governor briefing |

## Open items to confirm

Numbered and dated 2026-12-01; items 16-21 added 2026-12-02 from gaps the website exposed; items 22-23 added 2026-12-02 with the samples and concept images. The benchmark report's decisions list uses the same topics. The site's "To confirm" slots carry these numbers (1-11); it tags items 16-20 under 4, 5, 6, 7 or 11.

1. **Main guest:** couples from Metro Manila, barkada and family groups, or people who want a break from screens? Files: 03, 02.
2. **Region and first site:** province and drive time from Manila. Files: 04 §7, 03, 01 (location cards).
3. **Land:** own land, leased land, or landowner partners? Files: 04 §2, 03.
4. **Cabin spec:** floor area, beds, bathroom, kitchen, aircon, power, water, Wi-Fi and signal. Files: 04, 01 (cabin page), 05.
5. **Rates:** nightly rate for 2, extra-guest fee, weekday/weekend split. Files: 02, 03.
6. **Booking method:** own engine, Airbnb, or Messenger/Viber with GCash or bank transfer? Decides what "Book" opens. Files: 01, 02. **Partly settled 2026-12-02:** on the website, "Book" opens an enquiry form that hands off to Messenger, Viber or email. Still open: the contact details (item 16), payment methods, and whether an engine or listing comes later.
7. **Deposit, cancellation and weather rebooking terms.** Files: 02, 05 §6.
8. **Exact location before booking, or approximate area with the pin after?** Files: 05, 01.
9. **How often cabins move.** Files: 04 §4, 03.
10. **What sets Sthenara apart:** towable is not a difference against Postcard Cabins (also on wheels). Files: 04 §5, 03.
11. **Brand name meaning and origin.** Files: 03, 01 (logo).
12. **Approve or change the PROPOSED brand kit** (palette, fonts, UI rules). File: 01. The draft site applies it (2026-12-02); that is not approval.
13. **Approve or change the PROPOSED voice**, and answer the six voice-interview questions. File: 02. Since 2026-12-02 also: the candidate gold-standard lines and the site lines to retire in 02 §7.
14. **Spelling and language:** American English as default? Any Taglish? File: 02.
15. **Blocked benchmark sites:** AutoCamp and most Design Hotels pages could not be read; allowing web.archive.org fetches or supplying screenshots would finish them. Files: 05, 06.
16. **Contact details for the booking hand-off** (2026-12-02): phone number, Messenger page, Viber number and email address. Until set, the site's Send and Call buttons are disabled ("Not set up yet"). Files: 02 §4.2, 01 §9 #4; `Sthenara_FE/src/content/site.ts` (contact).
17. **Arrival** (2026-12-02): check-in and check-out times, self check-in or a host on site, and who guests call on the day. Files: 04 §4 step 5, 02 §5; site "Before you go" page.
18. **Group stays** (2026-12-02): most guests per site, minimum nights for groups, packages by headcount, and whole-site booking rules. Files: 03 §8 #12, 02 §5; site "Groups" page.
19. **Pets** (2026-12-02): allowed or not, and any fee. Files: 03 §8 #11; site FAQ "Can I bring my dog?".
20. **Who runs Sthenara** (2026-12-02): the name, people or team shown on the About page. Files: 03 §6; site "About" page.
21. **"To confirm" slots at launch** (2026-12-02): the owner chose visible slots for the draft; 02 §6 rule 1 says placeholders never go live. Before deployment, fill each slot or hide it (the site's `NEXT_PUBLIC_HIDE_PENDING=1` switch). Files: 02 §6, §10 #12. Later on 2 Dec the slots became samples: see item 22.
22. **Replace every sample before launch** (2026-12-02): each "Sample" value in `Sthenara_FE/src/content/site.ts` (site name, drive time, rates, spec, terms, contact details, name meaning, who runs Sthenara) and the sample floor plan must be replaced with the owner's fact or removed before deployment. Samples answer none of items 1-20. Files: 02 §6 rule 12, 03 §7, 04 §6.
23. **Resolved — every exterior concept image shows a towable cabin** (2026-12-02): the hero, coast, forest exterior, and dedicated Philippine tow scene now show a trailer chassis, road wheels, and readable towing hardware. The three exterior replacements were made with built-in ImageGen, not Higgsfield. Files: `Sthenara_FE/public/images/concept/*-towable.webp`, `cabin-towable-ph.webp`, and 01 §5, §9 #17-#18.

24. **Approve or change the PROPOSED logo** (2026-12-02; crest removed 2026-12-03, wordmark only): the roofline-and-sun mark and wordmark in `soldoc/brand/assets/logo/`, now used on the website. Files: 01 §1.
25. **Resolved 2026-12-03 — towable look everywhere** (owner: every cabin is on wheels and towed by truck). Original item (2026-12-02): the hero, coast and exterior concept images now show the trailer and hitch, which the 01 §5 rule keeps out of hero images. Keep the look everywhere, or keep the hitch to "can move" sections? **Owner call.** Files: 01 §5, §9 #19.

27. **Example reviews before launch** (2026-12-04): the site shows 30 reviews tagged "Example" (Tanay Ridge sample site). They must disappear when real reviews arrive and must never be quoted as guest words anywhere. Files: 02 §6 rule 13; `Sthenara_FE/src/content/reviews.ts`.
28. **Privacy notice draft** (2026-12-04): approve `/privacy` (12-month retention for unbooked inquiries, 15-working-day reply to requests: both proposals) and the business name in it. Files: `Sthenara_FE/src/app/privacy/page.tsx`.
29. **Gift card amounts** (2026-12-04): the four amounts follow the sample rates (decision 5); the no-expiry term is the law (RA 10962). Files: `Sthenara_FE/src/content/gift.ts`.
30. **Statement and headlines** (2026-12-04): approve "A new way to stay in cabins on wheels across the Philippines" and "A cabin on wheels, set where the view is." (PROPOSED). File: 02 §7.
31. **Real site list** (2026-12-04): the nine planned areas and all trip times are samples; replace with the real sites before launch. Files: `Sthenara_FE/src/content/areas.ts`; 04 §8.
32. **Resolved 2026-12-07 — master images moved out of the public folder** (to `Sthenara_FE/design-source/cabins/source-png`). Original item (2026-12-04): about 60 MB of PNG masters sit in `Sthenara_FE/design-source/cabins/source-png` and would ship; move them out of `public/` before launch. File: 01 §5.

26. **Samples look like facts on the website** (2026-12-02): the owner hid the "Sample" chips. Every sample value (rate, site, drive time, contacts, terms) must be replaced with a real fact before launch, and robots.txt must stay on "Disallow" until then. Files: 02 §6 rule 12; `Sthenara_FE/src/content/site.ts`.

## Mind map

`Sthenara-Brand-Brain-mindmap.svg` in this folder.

## Changelog

- 2026-12-01 Built from the owner's answers and the benchmark research (Build). Corrections R1-R3 recorded in `brain.json`.
- 2026-12-02 Update: added the unlaunched website (`Sthenara_FE/src`, PROPOSED copy) and its design spec to the source register; recorded the owner decisions of 2 Dec (stack, "To confirm" slots, enquiry hand-off, tiers 1-2); item 6 partly settled; new open items 16-21; 02 §7 now holds candidate gold-standard lines and site lines to retire; 01, 03 and 04 note the site and the Book decision; `public_paths` narrowed to `Sthenara_FE/src` and `Sthenara_FE/public` (the shipped files); mind map re-rendered (21 open items, Book hand-off). PDF not yet rebuilt.
- 2026-12-02 Website now shows realistic **sample values, each tagged "Sample"**, in place of the "To confirm" slots (owner decision, 2 Dec), and six Canva concept images plus a hand-drawn sample floor plan in `Sthenara_FE/public/images/concept`. Samples are examples from the market research, not owner facts: they do not settle any open item, and no claim may be made from them (Update).
- 2026-12-02 Update: recorded the owner decisions on **Sample** values and **Canva concept images**; source register adds `Sthenara_FE/public/images/concept` and `Sthenara_FE/src/content/images.ts`; 01 §5 lists the generated images (briefs 1-3 plus three extras and the sample floor plan, all PROPOSED) with a PROPOSED wheels-and-hitch exception and the alpine-scenery conflict (§9 #17-#18); 02 §6 rule 12 (Sample tag; samples never used as facts outside the website) and §7 refreshed (G7 reworded, G11-G12 added, X1, X2, X5 retired); 03 and 04 note that samples are not proof; 04 §6 bans repeating a sample as a fact; new open items 22-23; project instructions gain the samples line; mind map re-rendered (23 open items, concept images, samples). PDF rebuilt.
- 2026-12-02 Target round on the website (owner approved all improvement-card actions and audit fixes): working inquiry form, cabin gallery, sample area map, nearby, house rules, group packages, a host page, robots/sitemap, and the PROPOSED logo set (`soldoc/brand/assets/logo/`). Re-rated 119/160 as shown, 75/160 on confirmed facts; 9 of 16 targets met. Decision numbers in 04 §7 renumbered to match this README and the site. Open items 24-25 added (Update).
- 2026-12-02 Owner decision: "Sample" chips hidden on the website; samples remain examples, not facts (open item 26) (Update).
- 2026-12-03 Website round: five cabin types on wheels with pages and floor plans, ten sample sites on real maps, a 30-image concept gallery, copy protection; crest removed from the logo (item 24); item 25 resolved (towable everywhere); `brain.json` R2b (towed by truck) (Update).
- 2026-12-04 Update: owner decisions of 3-4 Dec recorded; source register adds the cabin type photos, cabin and site samples, the combined benchmark report and the Philippine laws used on the site, and marks the two separate reports superseded; 01 adds Cormorant Garamond (display, lining figures), the cabin photo set, rejected image treatments and the size guide; 02 adds the calm-headline rule and truth rule 13 (example reviews); 03 and 04 note the cabin types, ten sample sites, legal lines and the 4 Dec scores (confirmed 75/160, with samples 122/160, live 16); open items 27-32 added; mind map and PDF rebuilt (Update).
- 2026-12-07 Update: owner decision to score the website as built, with nothing that depends on people (122/160, 1st of 20); 03 §7, 04 §8, the source register and the mind map updated; governor briefing `soldoc/Sthenara-Governor-Briefing-7Dec.pdf`; PDF rebuilt (Update).
