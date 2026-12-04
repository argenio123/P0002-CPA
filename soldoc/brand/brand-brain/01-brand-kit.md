# Sthenara Brand Brain — 01 Brand kit

Knowledge file for the Sthenara Brand Brain Claude Project. Visual identity only.
Compiled 2026-12-01. Read `04-the-sthenara-system.md` first; where this file disagrees with it on what the product is, it wins.

> **EVERYTHING IN THIS FILE IS PROPOSED.** Sthenara has no logo, colours, fonts or photos. The owner said "create your own" [OWNER A3]. Claude drafted this kit; the owner has approved none of it. Do not present any item here as the settled Sthenara identity until the owner signs it off. No asset file exists yet.

Identity authority: none exists. Basis for every visual choice: [OWNER A3] "create your own", plus benchmark patterns named per rule.

Source keys: [OWNER] `soldoc/brand/owner-answers-2026-12-01.md` · [SYS] `soldoc/brand/brand-brain/04-the-sthenara-system.md` · [RANK] `soldoc/benchmark/owner-ranking-2026-12-01.md` · [RES-PC] `soldoc/benchmark/research/postcard-cabins.md` · [RES-DH] `soldoc/benchmark/research/design-hotels.md` · [RES-TB] `soldoc/benchmark/research/trailborn.md` · [SHOT] `soldoc/benchmark/research/shots/` (screenshots not in the repo)
Added 2026-12-01 (all in `soldoc/benchmark/research/`): [RES-RC] `ritz-carlton.md` · [RES-RCR] `ritz-carlton-reserve.md` · [RES-CM] `citizenm.md` · [RES-W] `w-hotels.md` · [RES-WE] `westin.md` · [RES-TP] `tribute-portfolio.md` · [RES-SR] `st-regis.md` · [RES-MVC] `marriott-vacation-clubs.md` · [RES-HU] `huttopia.md` · [RES-UC] `under-canvas.md` · [RES-CABN] `cabn.md` · [RES-UY] `unyoked.md` · [RES-UP] `unplugged.md` · [RES-SC] `slow-cabins.md` (archive only; site gone) · [RES-MKT] `market.md`

Added 2026-12-02: [SPEC] `Sthenara_FE/docs/superpowers/specs/2026-12-02-sthenara-frontend-design.md` (its "Owner decisions" table is settled) · [SITE] `Sthenara_FE/src` (draft site, PROPOSED, not live). Update 2 Dec 2026: concept images now exist (generated in Canva, §5); still no logo file and no real photograph.

Benchmark colours, fonts and marks were read **only to stay clear of them**: near-black `#212322`, cream `#f3efea`, forest green `rgba(24,64,41)`, Recoleta and Futura [RES-PC, "Colours and type habits"]; charcoal `#1c1c1c`, olive-brown `#66614e`, pill buttons [RES-PC]; peach Book button `rgb(255, 199, 153)`, tall condensed serif "Domaine Display Condensed", spaced-capital sans "FT Regola Neue" [RES-TB], uppercase serif wordmark and star-like mark [SHOT `trailborn-home-desktop.png`, `trailborn-home-phone.png`]; dark green with pale yellow [SHOT `unyoked-cabin-phone.png`]; rust orange with pale lime [SHOT `cabn-home-phone.png`]. Sthenara uses none of these.

## 1. Logo (PROPOSED; no file exists)

**Mark idea: "roofline and sun".** A monoline gable (an open inverted V) sitting over a short horizon line, with a small solid circle under the peak. Read one way it is a sun rising behind a cabin roof; read another it is a wheel under a roof. It points to the place first and the movable cabin second, the order set in [SYS §3]. It is **not** built on the meaning of the name "Sthenara", because that meaning is open [SYS §7 #11].

| Element | Proposal |
|---|---|
| Mark | Gable + horizon + circle. Stroke weight equal to the wordmark's stem. Circle filled. Fits a square. |
| Wordmark | "Sthenara" in title case, Newsreader SemiBold (see §3), default tracking, then hand-adjusted spacing. Not all caps, so it stays clear of the uppercase serif wordmark seen in [SHOT `trailborn-home-desktop.png`]. |
| Horizontal lockup | Mark left, wordmark right, mark height = cap height × 1.6. Use in the site header. |
| Stacked lockup | Mark centred above wordmark. Use on social avatars' cover images, signage, print. |
| Mark only | Favicon, app icon, social avatar, cabin door plate. Minimum 16 px (favicon), otherwise 24 px. |
| Colourways | Basalt on Shell (default); Shell on Basalt or Lagoon (reversed); Mango circle only as an optional one-colour accent on Basalt. |
| Clear space | Height of the circle on all sides. |
| Minimum size | Horizontal lockup 110 px wide on screen, 30 mm in print. |

Suggested files (**none exist yet**; to be drawn and placed here):

| Path | Contents |
|---|---|
| `soldoc/brand/assets/logo/sthenara-mark.svg` | Mark, Basalt |
| `soldoc/brand/assets/logo/sthenara-mark-reversed.svg` | Mark, Shell |
| `soldoc/brand/assets/logo/sthenara-wordmark.svg` | Wordmark, outlined |
| `soldoc/brand/assets/logo/sthenara-lockup-horizontal.svg` | Header lockup |
| `soldoc/brand/assets/logo/sthenara-lockup-horizontal-reversed.svg` | Header lockup on dark |
| `soldoc/brand/assets/logo/sthenara-lockup-stacked.svg` | Stacked lockup |
| `soldoc/brand/assets/logo/favicon.svg`, `favicon-32.png`, `apple-touch-icon-180.png` | Mark only |

**Logo set created 2026-12-02 (PROPOSED, owner to approve).** Hand-built SVGs of the "roofline and sun" mark, the Newsreader SemiBold wordmark (outlined, no fonts needed), horizontal and stacked lockups in Basalt and Shell, a 16 px favicon and a 180 px app icon, all in `soldoc/brand/assets/logo/`, with a logo sheet (`soldoc/brand/assets/logo/logo-sheet.png`: sizes, clear space = sun diameter, minimum 110 px lockup / 24 px mark, three misuse examples). The website uses them: `Sthenara_FE/public/brand/`, `Sthenara_FE/src/app/icon.svg`, `Sthenara_FE/src/components/brand/Logo.tsx` (lockup in the desktop header and footer, mark alone in the phone header). Using it on the site is not approval.

**Redesign 2026-12-03: "hotel crest" (PROPOSED, owner to approve).** The owner asked for a logo "more designed and more like in the hotel management", in line with the top-20 benchmark brands [OWNER, 3 Dec 2026, in chat]. That request overrides the earlier rule above that the wordmark stays out of all caps. The new set replaces the roofline-and-sun mark in every file named above, under the same names, plus `sthenara-lockup-stacked-reversed.svg`:
- **Crest**: a gable-roofed frame (the cabin) drawn as a double engraved line (heavy outer line, hairline inside), with a hairline across the eaves like a pediment. Inside the walls, a rising sun with seven rays stands on the horizon above three shortening lines of water or rice terraces. The crest holds no letter: an S monogram was tried and dropped the same day because it repeated the S of the wordmark beside it (owner, 3 Dec).
- **Wordmark**: STHENARA in Cormorant Garamond SemiBold capitals, tracked 0.16-0.18 em, outlined (no font needed).
- **Descriptor** (stacked lockup only): CABIN STAYS · PHILIPPINES in Figtree SemiBold capitals between two hairlines.
- **Colourways**: Basalt on Shell; Shell on Basalt with a Mango sun. The favicon and app icon are a Basalt tile with a Shell crest and a Mango half sun on the horizon lines, without rays or hairline.
- **Where it is used**: horizontal lockup in the desktop header (40 px tall), crest alone in the phone header, stacked lockup in the footer and on the share image (`Sthenara_FE/src/app/opengraph-image.tsx`).
- **How it is made**: `soldoc/brand/assets/logo/make_logo.py` rebuilds every SVG from the two open-licence fonts. It stays clear of the benchmark marks listed at the top of this file: no star-like mark, and the capitals are wide classical Garamond letters, not the tall condensed serif Trailborn uses.

**Change 2026-12-03 (owner): crest removed from the site's logos.** The header shows the STHENARA wordmark alone; the footer and the share image show the wordmark over "CABIN STAYS · PHILIPPINES" between hairlines. The crest files (`sthenara-mark*.svg`) remain only for the browser-tab icon and app icon, pending the owner's choice. `make_logo.py` builds the new set.

Misuse: don't stretch, rotate, outline, add shadows or gradients; don't recolour outside the colourways above; don't put the logo on a busy photo without a Basalt scrim; don't add a tow hitch, trailer or tyre tread to the mark; don't pair it with any supplier's or benchmark brand's logo.

**Update 2026-12-03 (owner):** the crest is removed from the header, footer and share-image logos; the STHENARA wordmark stands alone, letter-spaced, with "CABIN STAYS · PHILIPPINES" under it in the stacked footer lockup. Files: `Sthenara_FE/public/brand/`. Still PROPOSED (open item 24). The browser-tab icon still uses the crest (report decision 19).

## 2. Colour palette (PROPOSED)

Basis: [OWNER A3]. Derived from Philippine landscape colours (sea and lagoon water, volcanic stone, rice-terrace green, ripe mango, shell sand), chosen to differ from every benchmark colour listed above. Hex codes are final proposals, not samples from a source.

| Name | Hex | Role | Use on |
|---|---|---|---|
| Basalt | `#1C2B30` | Ink. Body text, headings, footer background | Text on Shell, Tide, White; dark bands |
| Lagoon | `#0F5C63` | Primary action. The Book button, links, active tab | Button fill with White or Shell text; link text on light |
| Lagoon Deep | `#0A464C` | Hover / pressed state of Lagoon | Button hover; never a large area |
| Mango | `#F0A93B` | Accent. Mark's circle, icons on dark, focus ring on dark, small highlights | On Basalt only for text; never text on light backgrounds |
| Shell | `#F7F6F2` | Page background | Default canvas |
| Tide | `#DCEBE8` | Soft band. Section backgrounds, icon tiles, form field fill | Behind Basalt or Lagoon text |
| Terrace | `#4F6B2E` | Secondary. Location labels, tags, map pins | Small text on Shell; tag fill with White text |
| Slate | `#56636A` | Muted text. Captions, helper text, field hints | Text on Shell, Tide, White |

### Contrast (WCAG 2.x, computed with the relative-luminance formula, 1 Dec 2026)

| Text on background | Ratio | AA normal text (4.5:1) |
|---|---|---|
| Basalt on Shell | 13.51:1 | Pass |
| Basalt on Tide | 11.89:1 | Pass |
| Basalt on White | 14.61:1 | Pass |
| Basalt on Mango (and Mango on Basalt) | 7.26:1 | Pass |
| Shell on Basalt | 13.51:1 | Pass |
| White on Lagoon (Book button) | 7.69:1 | Pass (also AAA) |
| Shell on Lagoon | 7.11:1 | Pass |
| White on Lagoon Deep (hover) | 10.54:1 | Pass |
| Lagoon on Shell (links) | 7.11:1 | Pass |
| Lagoon on Tide | 6.26:1 | Pass |
| Slate on Shell | 5.73:1 | Pass |
| Slate on Tide | 5.04:1 | Pass |
| Terrace on Shell | 5.59:1 | Pass |
| Terrace on Tide | 4.92:1 | Pass |
| White on Terrace | 6.04:1 | Pass |
| **Mango on Shell** | **1.86:1** | **Fail: never use Mango for text or icons on light backgrounds** |
| **Mango on Lagoon** | **3.82:1** | **Fail for text**; passes the 3:1 non-text minimum only for large graphic shapes |

### Usage ratios (interpretation, not sourced)
Roughly 70% Shell and photography, 15% Basalt (text, footer), 8% Tide bands, 5% Lagoon (actions only), 2% Mango and Terrace. Lagoon is kept for things you can press, so the Book button is always the strongest colour on screen.

## 3. Typography (PROPOSED)

Basis: [OWNER A3]. The owner's top-ranked sites pair an elegant serif headline with plain sans labels (Ritz-Carlton "an elegant serif", Trailborn "a distinctive tall serif", St. Regis "elegant serif") [RANK]. Sthenara follows that pairing with different faces: not Recoleta, not Futura [RES-PC], not a tall condensed serif [SHOT `trailborn-home-desktop.png`].

| Role | Typeface | Fallback stack | Weights | Notes |
|---|---|---|---|---|
| Headings, wordmark | **Newsreader** (Google Fonts, SIL Open Font License) | Georgia, "Times New Roman", serif | 500, 600 | Has an optical-size axis (6–72); use `opsz` 36–72 for H1/H2. Sentence case. |
| Body, UI, labels, buttons | **Figtree** (Google Fonts, SIL Open Font License) | system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif | 400, 500, 600 | Labels and eyebrows: 600, uppercase, 0.08em tracking. Buttons: 600, sentence case. |

Both are free for web and print under the OFL. Self-host the WOFF2 files (or load from Google Fonts with `display=swap`); subset to Latin + Latin Extended so Filipino names with ñ display correctly.

| Step | Desktop size / line-height | Phone size | Face, weight |
|---|---|---|---|
| Display (hero line) | 56 px / 1.1 | 40 px | Newsreader 500 |
| H1 | 44 px / 1.15 | 34 px | Newsreader 500 |
| H2 | 34 px / 1.2 | 28 px | Newsreader 500 |
| H3 | 26 px / 1.25 | 22 px | Newsreader 600 |
| H4 | 20 px / 1.3 | 18 px | Figtree 600 |
| Body | 17 px / 1.6 | 16 px | Figtree 400 |
| Small / helper | 14 px / 1.5 | 14 px | Figtree 400, Slate |
| Label / eyebrow | 13 px / 1.3, +0.08em, uppercase | 13 px | Figtree 600 |
| Button | 16 px / 1, +0.01em | 16 px | Figtree 600 |

Body text measure: 60–72 characters. Never set body text below 16 px on phone.

**Display face added 2026-12-04 (PROPOSED):** **Cormorant Garamond** (the wordmark's typeface; Google Fonts, OFL), weights 500 and 600, for the home statement and the key figures only: uppercase, 0.04–0.08em tracking, in Mango on Basalt or Basalt on Shell. Always set figures with lining numerals (`font-variant-numeric: lining-nums`): its default old-style 1 reads as a capital I (owner, 4 Dec). Never for body text or labels.

## 4. UI components, layout and motion (PROPOSED)

Re-checked 2026-12-01 against every finished note in `soldoc/benchmark/research/` (closes §9 row 13). Each basis says which benchmarks do the pattern and which do not. A rule stays where it is still a sound PROPOSED rule, even when many benchmarks skip it.

### Rules taken from benchmark patterns

| # | Rule | Basis (research file, URL) |
|---|---|---|
| U1 | **One Book button, one label, always on screen.** Desktop: far right of the header, Lagoon fill, label "Book" on every page; the header stays fixed on scroll. Phone: in the header (U5), except on place and cabin pages, where it moves to the bottom bar (U8), so only one Book shows at a time. No second primary button in the header. Never switch the label ("Book Now", "Reserve", "Request"). | **Do:** Trailborn "BOOK NOW", sticky at 2,500 px, "BOOK" on phone [RES-TB; https://www.trailborn.com/]; W Hotels "Book Now" sticky from 900 to 8,000 px, "Book" on phone [RES-W; https://whotels.com/]; Under Canvas "BOOK NOW" fixed on desktop and phone [RES-UC; https://www.undercanvas.com/camps/zion/]; CABN "BOOK NOW" fixed on desktop and phone [RES-CABN; https://cabn.life/]; Unplugged "Book a stay" sticky, "Book" on phone, but missing from its search page header [RES-UP; https://unplugged.rest/, https://unplugged.rest/cabins]; Ritz-Carlton "Reserve Now" fixed on desktop [RES-RC; https://www.ritzcarlton.com/en/]. **Partly:** Huttopia sticky on desktop, phone header scrolls away [RES-HU; https://europe.huttopia.com/en/site/rambouillet-2/]; Unyoked header not sticky, no phone-header Book, a bottom bar instead [RES-UY; https://unyoked.co/]; Cielo Alto Place hides "Book Your Escape" on phones (`hidden md:flex`) [RES-MKT; https://www.cieloaltoplacerizal.org/]. **Do not:** no header Book at Westin [RES-WE; https://www.marriott.com/brands/westin.mi], Tribute Portfolio [RES-TP; https://tribute-portfolio.marriott.com/], St. Regis [RES-SR; https://st-regis.marriott.com/], citizenM [RES-CM; https://www.marriott.com/brands/citizenm.mi], Marriott Vacation Clubs [RES-MVC; https://themarriottvacationclubs.marriott.com/], the Postcard brand page [RES-PC; https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi], or the Ritz-Carlton phone home page [RES-RC]. **Label drift to avoid:** Ritz-Carlton "Reserve Now" / "Reservations" / "RESERVE" [RES-RC, RES-RCR; https://www.ritzcarlton.com/en/reserve/]; W "Book Now" / "Book" [RES-W]; Unyoked "REQUEST FROM" / "Reserve Now" / "Instant Book" [RES-UY; https://bookings.unyoked.co/au/]. Owner pattern [RANK]. |
| U2 | **A label above every form field, on phone too**, in the Label style (13 px, uppercase, Basalt). Placeholder text is only an example ("e.g. 2 adults"), never the label. Put the night count in the date label: "Dates (2 nights)". Errors sit under the field in plain words. | **Do:** Ritz-Carlton "DATES (1 NIGHT)", "ROOMS & GUESTS" above the values [RES-RC; https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/]; Westin "DESTINATION" above [RES-WE; https://www.marriott.com/brands/westin.mi]; Under Canvas "Location", "Check In", "Check Out" [RES-UC; https://www.undercanvas.com/camps/zion/]; Tribute finder "REGION", "COUNTRY/REGION", "CITY" [RES-TP; https://tribute-portfolio.marriott.com/hotel-locations/]; Postcard "DESTINATION" [RES-PC]. **Do not:** Huttopia drops its labels on phone [RES-HU; https://europe.huttopia.com/en/]; Unyoked hides them in code [RES-UY; https://bookings.unyoked.co/au/]; Unplugged home search is placeholder-style [RES-UP; https://unplugged.rest/]; CABN "Promo Code" is placeholder-only and two fields are both "date" [RES-CABN; https://cabn.life/cabn-group-accommodation/]; Design Hotels, scored 4/10 [RES-DH; https://www.designhotels.com/]. |
| U3 | **Top menu of 3–6 plain words.** Starting proposal: "Places", "The cabin", "How it works", "FAQ", then Book. No in-house, coined or slogan labels. | **Do:** Unplugged 6 plain items [RES-UP; https://unplugged.rest/]; Westin 3 [RES-WE]; W 4 [RES-W; https://whotels.com/]; Postcard 4 [RES-PC]. **Do not:** Ritz-Carlton "IMMERSIONS" [RES-RC; https://www.ritzcarlton.com/en/]; CABN "CABN Types" [RES-CABN; https://cabn.life/]; Huttopia "TRAVEL AGENCY LYON 2" [RES-HU; https://europe.huttopia.com/en/]; Unyoked 8 items incl. "The Science" [RES-UY; https://unyoked.co/]; Under Canvas 5 items plus a 5-link utility row [RES-UC; https://www.undercanvas.com/]; Design Hotels "Further" [RES-DH]; Trailborn "Keep Extraordinary" [RES-TB; https://www.trailborn.com/keep-extraordinary/]. |
| U4 | **Place cards in this order**: (1) location label (Terrace, Label style, e.g. province) → (2) place name (H3) → (3) drive time ("About [TO CONFIRM] hours from [city]") → (4) stat strip (U9) → (5) one sentence → (6) one action, a Lagoon text button "Check dates". Photo on top. One action only. | **Do (full order):** Ritz-Carlton Reserve "JIUZHAIGOU, CHINA" / name / one line / "Explore the Reserve" [RES-RC, RES-RCR; https://www.ritzcarlton.com/en/reserve/]; W "Recent Openings" [RES-W; https://whotels.com/]; Marriott Vacation Clubs Ko Olina card [RES-MVC; https://marriottvacationclub.marriott.com/]; Trailborn [RES-TB]. **Drive time on the card:** Unplugged "1hr from London" [RES-UP; https://unplugged.rest/]; Huttopia Americas "2H30 FROM BOSTON" [RES-HU; https://americas.huttopia.com/en/]; Postcard "Just two hours from Chicago" [RES-PC; https://www.postcardcabins.com/greatlakes/]. **Do not:** CABN two actions, "Book Now" + "More Information" [RES-CABN; https://cabn.life/location-overview/]; Unyoked name → town → action, no sentence [RES-UY; https://bookings.unyoked.co/au/]; Unplugged and Huttopia, no sentence [RES-UP, RES-HU]; Under Canvas photo + name only [RES-UC; https://www.undercanvas.com/camps/]; Ritz-Carlton home cards use a theme or award as the eyebrow [RES-RC; https://www.ritzcarlton.com/en/]. Owner pattern [RANK]. |
| U5 | **Phone header: menu, contact, logo, Book**, left to right, each a 48 px tap target, fixed on scroll. Book is the same Lagoon button as desktop. Contact is a call or chat icon (phone, Viber or Messenger) [TO CONFIRM]. | **Book in the phone header:** Trailborn [RES-TB; SHOT `trailborn-home-phone.png`], W at 67×36 px, under 44 px tall [RES-W; https://whotels.com/], Under Canvas [RES-UC], CABN [RES-CABN], Unplugged at 72×40 px [RES-UP; https://unplugged.rest/]. **Call button:** only Trailborn has one. None at Ritz-Carlton (number inside the menu), Under Canvas, CABN, Huttopia, Unyoked, Unplugged ("Chat to us" bubble) [RES-RC, RES-UC, RES-CABN, RES-HU, RES-UY, RES-UP]. Kept because Philippine operators take enquiries by "Inquire via Phone / Viber" and "Message on Messenger" [RES-MKT; https://www.cieloaltoplacerizal.org/contact]. |
| U6 | **"What's included" icon row for the cabin**: 4–6 tiles, each a 28 px line icon (1.5 px stroke, Basalt) on a Tide tile with 12 px radius, a one- or two-word label under it, and a "See full inventory" link to the cabin page (U10). Contents [TO CONFIRM]: the cabin spec is open [SYS §7 #4]. | Postcard "Queen bed", "Dog friendly", "Campfire", "Kitchenette" [RES-PC; https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi]; CABN icon grid "Queen Bed", "Climate Control", "Shower" [RES-CABN; https://cabn.life/accommodation/cabn-hahndorf/]; Unplugged icons plus "Show all 13 amenities", "See full inventory" [RES-UP; https://unplugged.rest/cabins/barclay]; Under Canvas "SLEEPS / BATHROOM / GREAT FOR" row [RES-UC; https://www.undercanvas.com/camps/zion/]. |
| U7 | **Caption the hero photo with the place it shows** (pin icon + place name, linked to that place), once real sites exist. Concept images get the caption "Concept image" instead. Pull the caption from the site record, never type it per page. | Postcard pin caption [RES-PC; https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi]; Westin pin tag "The Westin Resort, Costa Navarino", linked [RES-WE; https://www.marriott.com/brands/westin.mi]; St. Regis caption plus "1/4" [RES-SR; https://st-regis.marriott.com/]; Tribute caption [RES-TP; https://tribute-portfolio.marriott.com/hotel-locations/]. Warning: St. Regis gives one photo two different captions [RES-SR; https://st-regis.marriott.com/hotel-directory/]. |
| U8 | **Sticky bottom booking bar on phones** (place and cabin pages): full width, 56 px plus the safe-area inset, place or cabin name left, one stay rule in Small style (e.g. minimum nights [TO CONFIRM]), Lagoon "Book" right. It opens a full-screen sheet: back arrow, labelled fields (U2), full-width "Check dates" pinned at the bottom. Keep any chat bubble clear of the bar. | **Do:** Ritz-Carlton hotel page, fixed full-width "RESERVE" bar about 48 px tall, opening a full-screen sheet with a back arrow, labelled fields and a full-width "View Rates" [RES-RC; https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/, SHOT `ritz-carlton-hotel-reserve-panel-phone.png`]; Unplugged "Barclay  Stays are 3 or 4 nights  Check dates" [RES-UP; https://unplugged.rest/cabins/barclay]; Unyoked "RESERVE NOW" bar on the cabin page, where the Intercom bubble overlaps it [RES-UY; https://bookings.unyoked.co/au/lucia#/accom/147620]. **Do not:** Under Canvas, CABN and Huttopia keep Book in the header only [RES-UC, RES-CABN, RES-HU]. |
| U9 | **One-line cabin stat strip on cards**, under the name: `[N] cabins · From ₱[rate] · Sleeps [min]–[max]`, Small style, Slate. Every value [TO CONFIRM]; the strip stays off until the owner confirms counts, rates and capacity [SYS §6]. The "From" figure comes from the same rate table as the booking calendar. | CABN "4 x CABNs \| From $315 \| Sleeps 2 - 4" [RES-CABN; https://cabn.life/location-overview/], whose card said "From $315" while the calendar's lowest night was "$325" [RES-CABN; https://cabn.life/location/cabn-hahndorf/]; Huttopia "CABANE 6 pax \| 2 bedrooms + mezzanine \| Bathroom" [RES-HU; https://europe.huttopia.com/en/site/rambouillet-2/]; Unplugged "Porlock, Somerset \| Sleeps 2" [RES-UP; https://unplugged.rest/]. Local norm: rate tied to base guests, "₱5,000/ night", "2 Guests" [RES-MKT; https://www.cieloaltoplacerizal.org/rooms/regular-cabin]. **Do not:** no "from" price at Ritz-Carlton or Under Canvas [RES-RC; RES-UC; https://www.undercanvas.com/camps/]. |
| U10 | **One standard cabin page per cabin model, reused at every site**: headline "Up to [N] guests · [N] m²", bed sizes in cm, a floor-plan drawing, the full inventory, labelled interior photos, and the line "Photos show the cabin model; surroundings vary by site." Linked from each place page with that place pre-selected. Size, beds and plan [TO CONFIRM] [SYS §7 #4]. | Huttopia "CABANE / Up to 6 people - 50 m²", "INVENTORY", "ACCOMMODATION PLAN", "double bed (140x200)", "Illustrative photo: the layout and surroundings may vary from one Huttopia campsite to another." [RES-HU; https://europe.huttopia.com/en/hebergement/cabane-camping/?sites%5B0%5D=872]; Unplugged labelled interior photos [RES-UP; https://unplugged.rest/about-the-cabins]; Slow Cabins "(30-40 m²)", "queen-size bed (160×200)" [RES-SC; https://web.archive.org/web/20240221192804/https://www.slowcabins.be/en/faq/]. **Do not:** no floor area at CABN, Unyoked, Unplugged or Under Canvas [RES-CABN, RES-UY, RES-UP, RES-UC]; size hidden in a pop-up sentence at Ritz-Carlton [RES-RC]; no Philippine site gives sqm [RES-MKT "Gaps" #4]. |
| U11 | **Approximate area before booking** (if the owner keeps exact sites private): a map with a shaded circle, no pin, plus town, province and drive time, and one line: "This map shows the general area. We send the exact location after you book." If addresses are published, use a pin and the address. Choice [TO CONFIRM]. | **Area only:** Unyoked "approximate local area of your cabin's hiding spot … Exact location provided after booking." [RES-UY; https://bookings.unyoked.co/au/lucia#/accom/147620]; Unplugged "The map shows the general area, not the exact spot." [RES-UP; https://unplugged.rest/cabins/barclay]; CABN address emailed 10 days before, and a cabin may move [RES-CABN; https://cabn.life/faqs/]; Cabin Dreams "exact location will be provided after booking" [RES-MKT; https://www.airbnb.com/h/cabindreamsph]. **Full address:** Huttopia with GPS [RES-HU; https://europe.huttopia.com/en/itinerary-camping-rambouillet/]; Cielo Alto Place [RES-MKT; https://www.cieloaltoplacerizal.org/contact]. |
| U12 | **"Getting there" block on each place page**, as accordions: By car (from Manila or the nearest city, drive time, last-mile road), By bus or van (drop-off point), Pick-up (from where, price), Nearest airport (km, time), Walk from parking (metres), plus "Open in Google Maps" and "Open in Waze". All content [TO CONFIRM] per site. | Huttopia access page: GPS, "By car", "Station: Rambouillet (3 km) / Campsite shuttle available (10 min)", "Nearest airport: Orly (55 km)" [RES-HU; https://europe.huttopia.com/en/itinerary-camping-rambouillet/]; Hillside Cabins Tanay "The last 600m … only accessible by 4x4 or motorbike", "From Martessem (public transport drop-off): ₱700 one way" [RES-MKT; https://www.airbnb.com/h/beige-cabin-hillside]; Cielo Alto Place "Tanay-bound bus or UV Express from Cubao", "Open in Google Maps", "Navigate with Waze" [RES-MKT; https://www.cieloaltoplacerizal.org/contact]; Ritz-Carlton airport accordions "Distance from Property: 7.0 Miles" [RES-RC]; Unplugged "a steep 80m walk" [RES-UP]. Gap: no Philippine site states a drive time from Manila [RES-MKT "Gaps" #3]. |

### Components and layout (Claude's proposal, basis [OWNER A3])
- **Buttons**: 8 px radius (not pills, to stay clear of the pill buttons in [RES-PC], [RES-UP] and [SHOT `trailborn-home-desktop.png`]). Primary: Lagoon fill, White text, 48 px tall. Secondary: 1.5 px Lagoon outline, Lagoon text. Text button: Lagoon, underline on hover. Labels are verbs: "Book", "Check dates", "Send".
- **Fields**: Tide fill, 1 px Slate border, 8 px radius, 48 px tall; focus = 2 px Lagoon ring with 2 px offset (on Basalt bands, a Mango ring).
- **Cards**: White on Shell, no shadow, 1 px border `#E3E1DA`, 12 px radius on the photo top, 24 px inner padding.
- **Spacing**: 4 px base; steps 4, 8, 12, 16, 24, 32, 48, 64, 96.
- **Grid and breakpoints**: 12 columns, max content width 1200 px, gutters 24 px; phone < 600 px (1 column, 16 px side margins), tablet 600–959 px, desktop ≥ 960 px.
- **Motion**: 150–200 ms ease-out on hover and open/close; no auto-playing carousels; respect `prefers-reduced-motion`. Slideshows show their position as "1 / 6" in text, not only dots. Counters: Ritz-Carlton "01 / 06" [RES-RC], St. Regis "1/4" [RES-SR], Tribute "1/3" [RES-TP]. Dots or arrows only, a minus: Postcard [RES-PC matrix row 15], Westin, citizenM, Unyoked, Unplugged, CABN [RES-WE, RES-CM, RES-UY, RES-UP, RES-CABN].

## 5. Photography and imagery (PROPOSED)

Basis: [OWNER A3, A6, A8] and [SYS §3] (lead with the stay and the place, then the cabin; never the trailer as the subject). Re-checked 2026-12-01 against the cabin brands' notes and shots.

**No real photograph of a Sthenara cabin or site exists.** The cabin model, supplier and sites are all open [SYS §2, §7]. Until real photos exist, every image is a concept image: label it "Concept image" in the caption and in the file name folder `concept/`, and never present it as a real cabin, site or view a guest will get. Huttopia does the same for real photos: "Illustrative photo: the layout and surroundings may vary" [RES-HU; https://europe.huttopia.com/en/hebergement/cabane-camping/?sites%5B0%5D=872]. (not in the repo)

| Topic | Rule | Evidence |
|---|---|---|
| Subject order | Place first (the view you wake up to), then the cabin in it, then details inside. | Unyoked hero: "a single cabin small in the frame" [RES-UY §14; SHOT `unyoked-home-desktop.png`]; Unplugged cabin page leads with a lone cabin on a sea-view hill [SHOT `unplugged-cabin-desktop.png`]; CABN hero is an aerial of cabins in the landscape [RES-CABN §1, §14; SHOT `cabn-home-full-desktop.png`]. |
| Landscapes | Philippine highland pine ridges and sea of clouds, rice-terrace valleys, volcanic lakes, coconut-palm coastlines, after-rain green hills. Landscape types only; never caption a real place name until that site is confirmed. | [OWNER A6]; Claude's proposal. |
| Light | Early morning mist, golden hour, blue hour with warm window light, soft overcast after rain. Avoid harsh noon sun. | Unyoked hero at sunset with lit windows [SHOT `unyoked-home-desktop.png`]; Under Canvas hero at sunrise [SHOT `under-canvas-home-phone.png`]. |
| The cabin | Shown whole, level and settled on its site, with a small deck or step. A deck or skirt may cover most of the chassis; a wheel may show, but never retouch wheels out and never make them the subject. Never show the tow vehicle, hitch, highway or a cabin being towed in a hero image. **PROPOSED exception (2 Dec 2026):** one "cabin on its trailer, hitched" image (`Sthenara_FE/public/images/concept/cabin-towable-ph.webp` (replaced the alpine `cabin-towable.jpg`, removed), the owner's own request) may sit inside a "this cabin can move" section, beside the plain fact that the cabin is on wheels. Never as a hero, never as the first image on a page, never on a site card. Owner to confirm (§9 #18). | In the cabin-brand shots checked, no wheels are visible: cabins sit on decks, platforms or stilts [SHOT `unyoked-home-desktop.png`, `unyoked-cabin-desktop.png`, `unplugged-cabin-desktop.png`, `cabn-home-full-desktop.png`]. CABN moves cabins yet never shows it [RES-CABN "Movable"; https://cabn.life/faqs/]; Unplugged "We deliver, level and connect the cabin, and build the deck" [RES-UP; https://unplugged.rest/got-land]. Only the Postcard hero shows the trailer chassis [SYS §5; RES-PC]. |
| Inside, with the view | At least one interior per cabin model shows the landscape through a large window or open door. | CABN bathroom shot framing the land through a full-height window [SHOT `cabn-home-full-desktop.png`]; Under Canvas view framed by the tent door [SHOT `under-canvas-home-phone.png`]. |
| Cabin-model shot list | Exterior in setting; bed; kitchen; bathroom; window view; floor plan (U10). Caption each interior with what it shows. | Unplugged labelled interiors "Dual gas hob, mini fridge" [RES-UP §7; https://unplugged.rest/about-the-cabins]; Unyoked 4 interior thumbnails [SHOT `unyoked-cabin-desktop.png`]; Huttopia gallery plus plan [RES-HU §7]. |
| Colour grade | Natural greens and blues, warm whites; no heavy filters, HDR or teal-orange grading. | Claude's proposal. |
| People | None by default. When needed (e.g. a couple on the deck), show them from behind or small at a distance, relaxed, Filipino guests in everyday clothes; no posed smiles at the camera. | Unyoked hero couple small in the frame [SHOT `unyoked-home-desktop.png`]; Unyoked cabin page, one guest seated looking away [SHOT `unyoked-cabin-desktop.png`]. |
| Avoid | Snow, autumn leaves, US-style pine forests, campfire-and-people heroes [RES-PC "Colours and type habits"]; solar panels or water tanks that imply "off-grid" (unsourced claim [SYS §6]); fake crowds of identical cabins; any visible brand name. | As stated. |

**Owner override — towable exterior imagery (2 Dec 2026).** Every exterior concept image must show that the cabin is mobile: a mechanically credible trailer chassis, visible road wheels, and a readable tow bar or hitch. This rule applies to the hero, location/site cards, coastal and forest exteriors, and dedicated "can move" sections. Small removable steps or fold-down terraces are allowed; permanent foundations, fixed decks, and hidden towing hardware are not. Interior-only images are unchanged. The three replacement exterior images were created with built-in ImageGen, not Higgsfield. This instruction supersedes the earlier cabin-row limits and any original brief language that hides or de-emphasises the trailer.

### Image-generation briefs

**Brief 1: Hero, highland dawn.** Aspect ratio 16:9 (also crop a 4:5 phone version). Suggested path `soldoc/brand/assets/images/concept/hero-highland-dawn.jpg`. (not in the repo)
A single small modern timber cabin, clad in dark-stained vertical boards with one large picture window, sits level on a grassy ridge in the Philippine highlands at first light, small in the frame. Below and behind it, a sea of low clouds fills the valley, with pine-covered ridgelines fading into soft blue layers. The sky is pale gold near the horizon. A warm lamp glows through the window. A small wooden deck with two simple chairs faces the view; a timber skirt runs along the base, and one trailer wheel is just visible in the grass beside it, not emphasised. Camera at eye level from slightly below the ridge, 35 mm lens look, natural colour, calm and quiet. No people. No text, no logos, no watermarks.
*Generated 2 Dec 2026 in Canva:* `Sthenara_FE/public/images/concept/hero-highland-dawn.webp` (1600×1200, 4:3; the brief asked 16:9). **PROPOSED concept image**, not a real site.

**Brief 2: Inside, rain on the terraces.** Aspect ratio 4:5. Suggested path `soldoc/brand/assets/images/concept/interior-window-rain.jpg`. (not in the repo)
Inside a compact cabin, looking past the end of a neatly made bed with white linen and a woven throw towards a wide window. Outside, soft rain falls over green rice terraces stepping down a valley, with mist on the far hills. The interior is light wood panelling, a small reading lamp switched on, a mug on a narrow shelf. Daylight is soft and grey-green; the lamp adds a warm pool of light. Shallow depth of field on the bed, the view in clear focus. Simple, uncluttered, honest small-space comfort. No people. No text, no logos, no watermarks.
*Generated 2 Dec 2026 in Canva:* `Sthenara_FE/public/images/concept/interior-window-rain.webp` (1280×1600, 4:5). **PROPOSED concept image**, not the real cabin.

**Brief 3: Coast at blue hour.** Aspect ratio 3:2. Suggested path `soldoc/brand/assets/images/concept/coast-blue-hour.jpg`. (not in the repo)
A small timber cabin with warm-lit windows stands among tall coconut palms just behind a quiet beach in the Philippines at blue hour. The sea is calm and deep blue-teal, the sky fading from blue to a thin band of orange at the horizon. A short wooden boardwalk leads from the cabin's deck towards the sand; the deck hides the cabin's base. Palm fronds frame the top of the image. Wide shot from the beach, cabin in the right third, plenty of sky and water. Natural colour, no heavy grading. No people. No text, no logos, no watermarks.
*Generated 2 Dec 2026 in Canva:* `Sthenara_FE/public/images/concept/coast-blue-hour.webp` (1600×1600, square, not the 3:2 asked for). **PROPOSED concept image**, not a real site.

### Generated concept images (2 Dec 2026; all PROPOSED)

Owner decision of 2 Dec 2026 [SPEC "Owner decisions", Images]: the original concept set was generated in Canva; the three exterior replacements were created with built-in ImageGen, **not Higgsfield**. Assets are saved in `Sthenara_FE/public/images/concept`, and each is captioned "Concept image" on the site. The file-to-slot map and alt text are in `Sthenara_FE/src/content/images.ts`; the site's `PhotoSlot` prints "Concept image: [label]" on every one. None is a photo of a real Sthenara cabin or site (still none exist, §9 #12). The approval of each image is **owner call**.

| File | Shows (alt text in `images.ts`) | Brief | Used on the draft site | Status / note |
|---|---|---|---|---|
| `Sthenara_FE/public/images/concept/hero-highland-towable.webp` | Dark timber tiny cabin on a two-axle trailer with a visible tow hitch on a grassy ridge above a sea of clouds | Brief 1 plus owner towability override | Home hero; location page hero; cabin page photo set | APPROVED replacement; built-in ImageGen, not Higgsfield |
| `Sthenara_FE/public/images/concept/interior-window-rain.webp` | Made bed before a wide window on rice terraces in the rain | Brief 2 | Home cabin teaser; cabin page | PROPOSED |
| `Sthenara_FE/public/images/concept/coast-blue-hour-towable.webp` | Timber tiny cabin on a two-axle trailer with a tow bar beside coconut palms and a beach at blue hour | Brief 3 plus owner towability override | About page | APPROVED replacement; built-in ImageGen, not Higgsfield |
| `Sthenara_FE/public/images/concept/cabin-exterior-towable.webp` | Dark timber tiny cabin on a two-axle trailer with visible wheels and tow hitch in tropical light | Owner towability override | Home first-site card; cabin page | APPROVED replacement; built-in ImageGen, not Higgsfield |
| `Sthenara_FE/public/images/concept/interior-kitchenette.webp` | Compact kitchenette: two-burner stove, small fridge, kettle under a window | None (extra) | Cabin page | PROPOSED. Shows a kitchenette the owner has not confirmed (spec open, README item 4); it pictures a sample, not a fact |
| `Sthenara_FE/public/images/concept/cabin-towable-ph.webp` | Timber cabin on a two-axle trailer, hitched to an SUV, beside Philippine rice fields and coconut palms | Owner request: "a cabin that has wheels and can be hitched to a car" | "The cabin can move" (cabin page), "Our cabins are on wheels" (About), "This cabin can move" (location page) | APPROVED Philippine-scene replacement; all exterior imagery now follows the wheels-and-hitch rule |
| `Sthenara_FE/public/images/concept/floor-plan-sample.svg` | Hand-drawn sample plan, about 6.5 m by 3 m: queen bed, aircon, kitchenette, entry onto a small deck, toilet and shower; hitch shown dashed | U10 floor plan | Cabin page, captioned "Sample floor plan. The real layout depends on the cabin model." with a "Sample" tag | PROPOSED **sample**: matches the site's sample spec (`Sthenara_FE/src/content/site.ts`), not a real cabin model. Size and layout stay open (README item 4) |

**Image size guide for the site (written down 4 Dec 2026).** Photos on the site are WebP, at most 1,600 px on the longest side and about 400 KB or less each, so next/image can serve smaller versions from them without a heavy original. This matches the WebP set already on the site (54 files, 140–497 KB, longest side 1,254–1,600 px). On 4 Dec the last six concept JPGs were converted to WebP at quality 82, same size: `cabin-exterior` 463→250 KB, `cabin-towable-ph` 485→331 KB, `coast-blue-hour` 405→181 KB, `hero-highland-dawn` 239→94 KB, `interior-kitchenette` 273→90 KB, `interior-window-rain` 295→116 KB. Source PNGs (`Sthenara_FE/public/images/concept/cabins/source-png`) are masters, not served images.

### Cabin type photos and the hero (owner-supplied, 4 Dec 2026)

| What | Path | Format | Status |
|---|---|---|---|
| Four photos per cabin type: the same cabin in four Philippine settings | `Sthenara_FE/public/images/concept/cabins/<type>-01..04.webp` (Panorama gallery: `panorama-right-01..04.webp`) | 16:10 WebP, 1600×1000 | Concept images, captioned as such; masters in `Sthenara_FE/public/images/concept/cabins/source-png` (open item 32) |
| Home hero: the Panorama on a grassy ridge above a sea of clouds at sunset | `Sthenara_FE/public/images/concept/cabins/panorama-cloud-ridge.webp` | 16:10 WebP | Owner's choice, 4 Dec; text sits on the left over a dark fade |

**Image treatments the owner rejected (4 Dec 2026): do not propose again.** A 360° / virtual-tour viewer; whole-photo framing with a blurred copy filling the edges; a 4:3 cabin gallery. The cabin gallery stays 16:10, filling its frame.

## 6. Do / Don't

**Do**
- Mark every item in this kit PROPOSED until the owner approves it.
- Keep Lagoon for things you can press; keep exactly one Book button on screen, labelled "Book" on every page and screen size (header, or the phone bottom bar on place and cabin pages: U1, U8).
- Put a label above every form field.
- Order place cards: location label → name → drive time → one sentence → one action.
- Label all concept and AI images "Concept image".
- Check any new colour pair for 4.5:1 (text) or 3:1 (large graphics) before using it.

**Don't**
- Use any benchmark brand's colours, fonts, logo, button shape or lines (see the list at the top).
- Put Mango text or Mango icons on Shell, Tide or White (1.86:1 on Shell).
- Show amenities, prices, sizes, drive times or place names that the owner has not confirmed [SYS §6].
- Use placeholder text as a field label.
- Show the cabin being towed, or make the trailer the subject. (PROPOSED exception, 2 Dec 2026: the one hitched-cabin image inside a "this cabin can move" section, §5 cabin row.)
- Print the supplier's name or logo anywhere, including on photos of the cabin.

## 7. Never print (named here so Claude can avoid them)
Postcard Cabins, Getaway, Marriott, Marriott Bonvoy, Trailborn, Ritz-Carlton, Design Hotels, citizenM, W Hotels, Westin, Tribute Portfolio, St. Regis, Marriott Vacation Clubs, EDITION, JW Marriott, The Luxury Collection, Autograph Collection, AutoCamp, Under Canvas, Huttopia, Slow Cabins, Unplugged, CABN, Unyoked, the Philippine competitors in `market.md`, and the cabin supplier. These appear in this file only as research sources.

## 8. Quick tokens (copy-paste; PROPOSED)

Applied 2026-12-02 in the draft site as Tailwind 4 `@theme` tokens (`Sthenara_FE/src/app/globals.css`); all eight hex codes match §2, with Newsreader and Figtree loaded from Google Fonts by Next.js (`Sthenara_FE/src/app/layout.tsx`). The site applying them is not owner approval (§9 #1).

```css
:root {
  /* Colour (PROPOSED, owner to approve) */
  --sth-basalt: #1C2B30;       /* ink, headings, footer */
  --sth-lagoon: #0F5C63;       /* Book button, links */
  --sth-lagoon-deep: #0A464C;  /* hover / pressed */
  --sth-mango: #F0A93B;        /* accent; text only on basalt */
  --sth-shell: #F7F6F2;        /* page background */
  --sth-tide: #DCEBE8;         /* bands, icon tiles, field fill */
  --sth-terrace: #4F6B2E;      /* location labels, tags */
  --sth-slate: #56636A;        /* muted text */
  --sth-white: #FFFFFF;
  --sth-line: #E3E1DA;         /* card borders */

  /* Type */
  --sth-font-head: "Newsreader", Georgia, "Times New Roman", serif;
  --sth-font-body: "Figtree", system-ui, -apple-system, "Segoe UI", Roboto, Arial, sans-serif;
  --sth-text-display: 3.5rem;  /* 56px; 2.5rem on phone */
  --sth-text-h1: 2.75rem;      /* 44px; 2.125rem on phone */
  --sth-text-h2: 2.125rem;     /* 34px; 1.75rem on phone */
  --sth-text-h3: 1.625rem;     /* 26px; 1.375rem on phone */
  --sth-text-h4: 1.25rem;      /* 20px */
  --sth-text-body: 1.0625rem;  /* 17px; 1rem on phone */
  --sth-text-small: 0.875rem;  /* 14px */
  --sth-text-label: 0.8125rem; /* 13px, uppercase, 0.08em */

  /* Shape, space, motion */
  --sth-radius-button: 8px;
  --sth-radius-card: 12px;
  --sth-space-unit: 4px;
  --sth-tap-min: 48px;
  --sth-max-width: 1200px;
  --sth-motion: 180ms ease-out;
}
```

## 9. Conflicts and open decisions

| # | Topic | Source A says | Source B says | Resolution / owner to confirm |
|---|---|---|---|---|
| 1 | Whole visual identity | No identity exists [OWNER A3] | This kit proposes one | **Owner call**: approve, change or reject logo idea, palette, fonts |
| 2 | Logo meaning | Name meaning is open [SYS §7 #11] | Mark here is not based on meaning | Owner to say if "Sthenara" has a meaning the mark should carry |
| 3 | Book button target | Book always in header (U1) | Booking method undecided [OWNER open list; SYS §7 #6] | **Settled for the website 2026-12-02** (owner, [SYS §2]): Book opens an enquiry form that hands off to Messenger, Viber or email |
| 4 | Phone header call button | Call + Book pattern [RANK #4]; only Trailborn has it among benchmarks [RES-TB]; PH operators use Phone / Viber / Messenger [RES-MKT] | No phone number exists; channel may be Messenger | [TO CONFIRM] number (README item 16). The draft site builds [Menu] [Call] [Sthenara] [Book] with Call disabled until the number is set |
| 5 | "What's included" row | Icon row pattern [RES-PC] | Cabin spec open [SYS §7 #4] | [TO CONFIRM] tile contents once spec is known |
| 6 | Drive time on cards | Lead with drive time [RES-PC] | No site or region named [SYS §7 #2] | [TO CONFIRM] per site; cards stay unpublished until then |
| 7 | Booking in header, benchmark | No header Book: Postcard brand page, Westin, Tribute, St. Regis, citizenM, Marriott Vacation Clubs [RES-PC, RES-WE, RES-TP, RES-SR, RES-CM, RES-MVC] | Sticky header Book: Trailborn, W, Under Canvas, CABN, Unplugged, Ritz-Carlton desktop [RES-TB, RES-W, RES-UC, RES-CABN, RES-UP, RES-RC] | Follow the header-Book pattern with one fixed label (U1); PROPOSED |
| 8 | Form labels, benchmark | Labels above fields [RES-PC] | Placeholder only [RES-DH] | Follow labels above (U2); PROPOSED |
| 9 | Button shape | Benchmarks use rounded pills [RES-PC; RES-TB hero pill] | Kit uses 8 px radius to stay distinct | PROPOSED; owner to confirm |
| 10 | Menu labels | "Places / The cabin / How it works / FAQ" | Draft site (2026-12-02): "The cabin / Locations / Before you go / Groups / About" + Book (`Sthenara_FE/src/components/layout/nav.ts`) | PROPOSED both ways; **owner call** |
| 11 | Cabin name in UI | "the Sthenara cabin" is PROPOSED [SYS §3] | No owner approval | Owner call |
| 12 | Real photography | Kit needs real cabin and site photos | None exist; supplier photo rights unknown | [TO CONFIRM] who shoots, and whether supplier photos may be used |
| 13 | Benchmark notes still arriving | Kit used postcard-cabins, design-hotels, trailborn notes | All other notes and `market.md` now finished | **Resolved 2026-12-01**: §4 and §5 re-checked; U1–U7 bases corrected (do / do not per brand), U8–U12 added, imagery rules given evidence |
| 14 | Phone Book placement | Header Book on every page (U1, U5) | Bottom bar on place and cabin pages (U8) [RES-RC, RES-UP, RES-UY] | PROPOSED: bottom bar on those pages, header Book hidden there; owner to confirm |
| 15 | Exact location before booking | Area only, exact spot after booking [RES-UY, RES-UP, RES-CABN] | Full address published [RES-HU, RES-MKT] | **Owner call** (U11); depends on land deals [SYS §7 #3] |
| 16 | Cabin size, beds, floor plan, rates | Cabin page and stat strip need them (U9, U10) | Cabin spec and rates open [SYS §7 #4, §6] | [TO CONFIRM]; U9 and U10 stay unpublished until then. Since 2 Dec 2026 the draft site fills them with **Sample**-tagged values and a sample floor plan (owner decision [SPEC]); samples are not the spec |
| 17 | Towable image scenery (added 2026-12-02) | §5 Landscapes: Philippine landscape types only; Avoid: snow, US-style pine forests | `cabin-towable-ph.webp` now uses Philippine rice fields and coconut palms | **Resolved 2026-12-02** |
| 19 | Hero and exterior images show the trailer and tow hitch (added 2026-12-02) | §5 cabin row: never show the hitch in a hero image; wheels never the subject | Since 2 Dec the hero, coast and exterior concept images (`Sthenara_FE/public/images/concept/hero-highland-towable.webp`, `coast-blue-hour-towable.webp`, `cabin-exterior-towable.webp`) show a two-axle trailer with a visible hitch, matching the owner's request for cabins that can be hitched to a car | **Open, owner call**: keep the towable look everywhere (and rewrite the §5 rule), or keep the hitch to the "can move" sections only |
| 18 | Wheels and hitch in every exterior concept image (updated 2026-12-02) | Owner requires the cabin's mobility to be explicit in every exterior image | Hero, coast, forest exterior, and dedicated towable image all show wheels and towing hardware | **Approved and implemented 2026-12-02; built-in ImageGen, not Higgsfield** |
