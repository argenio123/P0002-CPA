# Shared research brief: Sthenara hotel-site benchmark (Marriott Bonvoy brands)

Run date: 1 December 2026. Every research agent reads this file first.

## Purpose

Sthenara is a hospitality brand whose website is not built yet. The owner has picked Marriott Bonvoy brand sites as the design reference: what to copy for **layout, labels and booking**. Your notes feed (a) a scored benchmark report and (b) a "design benchmark" knowledge file for Sthenara's brand brain. Nothing about Sthenara itself is known yet, so do not write recommendations that assume facts about it (location, rooms, prices). Write "what to copy" as patterns, each tied to the exact page it comes from.

The owner's own first-pass ranking (from screenshots taken 1 Dec 2026) is below. Treat it as a hypothesis to check, not as fact. Confirm or correct each claim about your sites, with the URL.

1 Ritz-Carlton, 2 Design Hotels, 3 Ritz-Carlton Reserve, 4 Trailborn, 5 citizenM, 6 W Hotels, 7 Westin (best of the shared marriott.com template), 8 Tribute Portfolio, 9 St. Regis, 10 Marriott Vacation Clubs. Not judged visually: EDITION (blocks bots), JW Marriott, The Luxury Collection, Autograph Collection (loaded blank).

Owner's claimed shared patterns: one main booking button always in the same place; every form field labelled above the box; a short top menu of 3-6 plain words; place cards show location, then name, then one sentence, then one action.

## Honesty rules (must follow)

- Every finding has a URL. A finding without one is left out.
- Quote labels and numbers exactly, in quotation marks (button text, menu labels, prices).
- If a site contradicts itself, record both versions.
- Mark a matrix fact 0 (missing) only after looking for it. If you did not look, mark it null.
- Say how each site was read: live fetch, live browser with screenshots, archive (web.archive.org, give the date), or blocked (why).
- If something could not be checked, say so. Do not guess.
- Do not invent prices, room counts or stats.

## How to read the sites

- Use WebFetch for page HTML/text. For visual layout (button position, phone header, label placement) a browser screenshot is better: if a browser skill is available to you (for example `anthropic-skills:built-in-browser`, `anthropic-skills:chrome-browser` or `engineering-advanced-skills:full-page-screenshot`), take desktop (1440 wide) and phone (390 wide) screenshots of the home page and one hotel page, and save them to `research/shots/<key>-<page>-<desktop|phone>.png`. If no browser works, say so and judge from HTML only.
- If a site blocks you, try web.archive.org copies from the last 12 months and say so.
- Pages to read per brand: home, the hotel/destination finder, one individual hotel page (pick a flagship), its rooms page, its dining or experiences page, offers, the booking entry (as far as the date/guest picker; do not submit a booking), events/weddings enquiry, about/brand story.

## Dimensions (score every one, 1-10)

1. **First screen**: what the visitor sees and understands in the first screen
2. **Booking entry**: main book button (label, place, does it stay visible), the search form (destination, dates, guests)
3. **Form labels**: every field labelled above the box, clear placeholder vs label, error text
4. **Navigation**: top menu, number of items, plainness of the words
5. **Labels and microcopy**: button wording, card labels, benefit labels, vagueness
6. **Place cards**: location → name → one sentence → one action pattern; grouping by region or trip type; filters
7. **Rooms presentation**: room photos, size, beds, view, amenities, per-room page
8. **Rates and offers**: "from" prices, member rates, offers page clarity
9. **Location and getting there**: map, address, airport distance, directions
10. **Experiences and dining**: restaurants, spa, activities, how they are presented
11. **Trust and proof**: reviews, ratings, awards, press, loyalty
12. **Policies**: check-in/out times, cancellation, pets, fees findable
13. **Groups and events**: weddings, meetings, enquiry path
14. **Visual design**: typography, imagery, white space, polish
15. **Mobile**: phone layout, phone header, tap targets, sticky book button
16. **Brand story**: a clear reason to choose this brand

Anchors (same for every dimension):

| Score | Meaning |
|---|---|
| 1 | Absent. Nothing on the site addresses it. |
| 2-3 | Mentioned. A line or two, or only in an FAQ, with no real detail. |
| 4-5 | Present but thin. Own section, but key facts missing. |
| 6-7 | Solid. Clear, specific, easy to find; a guest can act on it. |
| 8-9 | Strong. Specific numbers, tools or proof; better than most of the category. |
| 10 | Category standard. The site others should copy on this dimension. |

Score what a visitor can find on the site. One point between two sites is noise; three points is real.

## Information matrix rows (mark each 2 shown clearly / 1 partly / 0 missing / null not checked, with URL)

1. Book/Reserve button in the desktop header
2. Book button stays visible on scroll (sticky)
3. Book button in the phone header
4. Call/phone button in the phone header
5. Search form: destination field
6. Search form: dates field
7. Search form: guests/rooms field
8. Form field labels sit above (or clearly beside) the box, not only as placeholder
9. Top menu has 6 or fewer items
10. Menu labels are plain words (no slogans)
11. Browse by trip type or theme (beach, city, wellness...)
12. Places grouped by region
13. Location label above place headlines or on cards
14. Cards follow location → name → sentence → action
15. Slideshow shows position (e.g. "1 / 9") or progress
16. Room photos per room type
17. Room size shown (sqm or sq ft)
18. Bed type and occupancy shown per room
19. "From" price or member rate shown before the booking engine
20. Offers page with plain terms
21. Map or address on the hotel page
22. Airport or transport directions
23. Dining page per hotel with menus or hours
24. Spa/wellness page
25. Guest reviews or rating shown
26. Check-in and check-out times
27. Cancellation policy findable before booking
28. Weddings/meetings enquiry form
29. Brand story or history page
30. Language or currency switch

## Notes format (one file per site, in research/<key>.md)

```
# <Site name> (<url>)
How it was read: live fetch / browser with screenshots / archive (dates) / blocked (why)
What it is: one or two sentences
Owner's claims checked: each claim from the owner's ranking about this site, marked confirmed / corrected / could not check, with URL
## Evidence by dimension
### <n>. <Dimension>: score <x>/10
- <finding> (<URL>) "<short quote or number>"
## Information matrix
<row number> <row name>: 2/1/0/null (<URL>)
## Best at (3-5 lines, each with a URL)
## Copy for Sthenara (3-5 patterns: what, and where on a hotel site it applies; each with the source URL)
## Weak spots (what Sthenara should beat; each with URL)
## Could not check
```

Return a short summary (under 200 words) in your final message: scores per dimension as one line of 16 numbers, the top 3 things to copy, and what you could not check. The full notes go in the file.

## ADDENDUM (1 Dec 2026, after owner answers): Sthenara is a movable-cabin stay brand

Owner's answers: Sthenara is a **movable cabin** brand; its reference is **Postcard Cabins** (Marriott's Outdoor Collection, with Trailborn). Price tier: "refer to references", i.e. Postcard Cabins level. No visual identity yet. Main guest not decided. Location not given: do not assume a country.

So the REFERENCE site is Postcard Cabins. The other Marriott brand sites remain the design/labels reference. Cabin-stay competitors are added. Agents reading cabin sites also mark these extra matrix rows:

31. Map or list of all cabin locations
32. Cabin spec shown (bed, bathroom, kitchen, heating/cooling, power/water off-grid or not)
33. Exact location revealed before booking (or only after)
34. Self check-in / how arrival works explained
35. Pet policy on the cabin or booking page
36. Gift cards or gifting
37. "What to bring" / packing list
38. Distance or drive time from the nearest city on location cards

For cabin sites, in "Copy for Sthenara", favour patterns that fit a small brand with movable cabins: how locations are presented, how the cabin itself is shown, how a first-time guest learns what the stay is like.

## ADDENDUM 2 (1 Dec 2026): owner answers on the product

- Sthenara **rents stays** in its cabins (like Postcard Cabins). It does not sell cabins.
- First cabins are in the **Philippines** (region not given yet).
- Cabins are **bought from a supplier** (not named; never print a supplier name).
- "Movable" means **on wheels / trailer**, towed between sites.
- Main guest: not decided. Brand identity: none yet (to be proposed).
