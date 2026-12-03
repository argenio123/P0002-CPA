# 05 — Postcard Cabins: Sthenara's main design reference

Knowledge file for the **Sthenara Brand Brain**. Written 2026-12-01. It records what one benchmark site does and turns that into **PROPOSED** rules for Sthenara's future website. Nothing here is settled until the owner approves it. `04-the-sthenara-system.md` wins on what the product is.

Source keys: [RES-PC] `soldoc/benchmark/research/postcard-cabins.md` (main evidence, read 1 Dec 2026) · [SHOT] `soldoc/benchmark/research/shots/postcard-cabins-*.png` · [RES] finished notes in `soldoc/benchmark/research/`, read 1 Dec 2026: `huttopia.md`, `under-canvas.md`, `cabn.md`, `unyoked.md`, `trailborn.md`, `unplugged.md`, `slow-cabins.md` (archive only; site gone), `autocamp.md` (blocked; nothing read), `market.md` (Philippines) · [RANK] `soldoc/benchmark/owner-ranking-2026-12-01.md` · [SYS] `04-the-sthenara-system.md`. The first version compared against raw page captures; §4-§6 now cite only the notes (changes listed in §4 "Replaced or removed").

## Rules for using this file

- Postcard Cabins is a **reference and a competitor**. It is never a partner, a model to name, or a source of facts about Sthenara.
- **Its numbers are its own.** Prices, fees, capacities, drive times, cabin counts, check-in times and cabin sizes below describe Postcard Cabins only. Never reuse them as Sthenara's specs, rates or claims. Sthenara has no price, size, site or drive time yet [SYS §6].
- **Its colours, fonts, logo, names and lines are its own.** They are listed so they can be avoided, not copied.
- Every finding carries its URL. A finding with no URL is not used.
- Never compare in public ("like…", "better than…", "unlike…") [SYS §6].

### Never print (inside the brain only)

| Group | Names |
|---|---|
| This benchmark and its owners | Postcard Cabins, Getaway (old name; getaway.house), Marriott, Marriott Bonvoy, Outdoor Collection by Marriott Bonvoy, RESET |
| Other cabin and outdoor benchmarks | Trailborn, AutoCamp, Under Canvas, Huttopia, Slow Cabins, Unplugged, CABN, Unyoked; their sub-brands and owners named in the notes (CABN X, CANVS, ULUM Moab, Castle Peak Holdings) |
| Hotel benchmarks | Ritz-Carlton, Ritz-Carlton Reserve, Design Hotels, citizenM, W Hotels, Westin, Tribute Portfolio, St. Regis, Marriott Vacation Clubs, EDITION, JW Marriott, The Luxury Collection, Autograph Collection |
| Philippine competitors | Every brand named in `soldoc/benchmark/research/market.md`: Cielo Alto Place, Di Bella Cabin, Domescape, Hillside Cabins Tanay, Cabin Dreams (Black Cabin), Triangle Palms Siargao, Cayo Coco Island Glamping; and the sites it left out: The Ledge Baguio, Nacpan Beach Glamping, Ten Cents to Heaven, Kings Landing, Mountain Lake Resort Caliraya |
| Supplier | The cabin supplier (unnamed so far) |
| Postcard's own lines and assets | "Adventure by day, comfort by night.", "Fetch. Stay. Repeat.", "Big adventure. Small footprint.", "Take the Scenic Route", "Outpost", "Design-forward stays", fonts Ltt Recoleta and futura-pt, its hex codes (listed in §3) |

## 1. The verdict in one paragraph

Postcard Cabins (formerly Getaway) rents small, identical cabins in groups it calls "Outposts", each sold by its drive time from a US city. Its website no longer exists as its own brand: postcardcabins.com 301-redirects to a Marriott brand page, and each site is booked through Marriott's standard hotel template (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi). What it does well is product clarity: one standard cabin described the same way everywhere, drive time as the first words of every location blurb, a calm "no front desk" arrival explanation, and an FAQ that states awkward limits plainly. Where it falls down is money and consistency: no nightly price anywhere before the booking engine, a daily fee whose amount is never stated, two disconnected websites, contradictions between pages, and a brand diluted by Marriott blocks. It is the closest benchmark to Sthenara's format (cabins on wheels, placed on sites near a city, self-run stays); CABN is closer in operating model (§4b). Sthenara should match its clarity and beat it on price, arrival detail and consistency. [RES-PC]

**What we could not see (UNCONFIRMED; do not fill in).** Every marriott.com outpost (property) page, the rooms pages, the offer pages and the booking engine returned "Access Denied" / HTTP 403 to automated reads. So these are **unconfirmed**: outpost-page layout and order, room size, per-room photos, address and map on the property page, airport directions, live nightly prices, check-in and check-out times, and cancellation terms. Search-engine summaries and travel-agency listings gave some of these figures; they were not verified on the source and are deliberately **not repeated here**. [RES-PC "Could not check"]

## 2. The range (what was read, with scores)

### Pages and status

| Page | URL | Read? | Notes |
|---|---|---|---|
| Old domain | https://postcardcabins.com | Yes (curl) | 301 → www.postcardcabins.com → 301 → Marriott brand page |
| Old Getaway domain | https://getaway.house/ | Yes (curl) | 301 → same Marriott brand page |
| Old /locations/ /faq/ /about/ /gift-cards/ /cabins/ | https://www.postcardcabins.com/faq/ (etc.) | Yes (curl) | All 302 → Marriott brand page; old pages gone |
| Brand page | https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi | Yes (rendered + [SHOT]) | Main source; cookie banner over every screenshot |
| Locations | https://www.marriott.com/brands/outdoor-collection/locations.mi | Yes | Map/List, "36 properties" (whole collection, not only cabins) |
| FAQs | https://www.marriott.com/brands/outdoor-collection/faqs.mi | Yes | The real spec sheet |
| Collection home | https://www.marriott.com/brands/outdoor-collection.mi | Yes | Guest quotes, offers |
| Regional "Road Trips" pages (5) | https://www.postcardcabins.com/greatlakes/ (also /hiddentrails/, /lonestar/, /heartland/, /pacificnorthwest/) | Yes | Separate CMS; drive-time blurbs |
| Outpost (property) pages and sub-pages | e.g. https://www.marriott.com/en-us/hotels/azobc-postcard-cabins-barber-creek-outdoor-collection-bonvoy/rooms/ | **No (blocked)** | UNCONFIRMED |
| Availability calendar / booking engine | https://www.marriott.com/search/availabilityCalendar.mi | **No (blocked)** | UNCONFIRMED |
| Offer pages | https://www.marriott.com/offers/fall-into-savings-save-up-to-25-mi-off-244501 | **No (blocked)** | UNCONFIRMED |
| Phone layout | [SHOT] `postcard-cabins-home-phone.png` | Low confidence | Capture rendered wider than 390 px |

### Scores (from [RES-PC], 0-10, brand-level pages only)

| # | Dimension | Score | Main reason (URL) |
|---|---|---|---|
| 1 | First screen | 7 | Real cabin, people, fire pit; 6-word line; host logo first (…/postcard-cabins.mi) |
| 2 | Booking entry | 5 | Search bar under hero; no header Book button; regional pop-up lists Miami hotels (https://www.postcardcabins.com/greatlakes/) |
| 3 | Form labels | 6 | Labels above boxes (…/postcard-cabins.mi) |
| 4 | Navigation | 7 | 4 plain items; two sites with two menus |
| 5 | Labels and microcopy | 7 | Clear tab and icon labels; typos on regional pages |
| 6 | Place cards | 7 | Drive-time sentence; two actions per card (https://www.postcardcabins.com/greatlakes/) |
| 7 | Rooms presentation | 6 | Tabs and icons; no size, no floor plan |
| 8 | Rates and offers | **3** | No "from" price; fee amount never stated (…/faqs.mi) |
| 9 | Location and getting there | 6 | Drive times and map; site map only by SMS on arrival day |
| 10 | Experiences and dining | 5 | "No restaurant or café on site" stated plainly |
| 11 | Trust and proof | 4 | Three unnamed quotes, no ratings (https://www.marriott.com/brands/outdoor-collection.mi) |
| 12 | Policies | 6 | Honest FAQ; times and cancellation missing |
| 13 | Groups and events | 6 | Three cards, "Inquire Now"; form not verified |
| 14 | Visual design | 7 | Consistent photography; Marriott template dilutes it |
| 15 | Mobile | 5 | Low confidence; no Book or call button seen |
| 16 | Brand story | 5 | About block only; no history |

## 3. What it does well (Sthenara should match)

| # | Strength | Evidence (verbatim where possible) | URL |
|---|---|---|---|
| 1 | Drive time is the first words of every location blurb | "Just 90 minutes from Chicago, explore canyons and waterfalls…"; "Only 45 minutes from St. Louis"; "Just over an hour from Seattle" | https://www.postcardcabins.com/greatlakes/, https://www.postcardcabins.com/heartland/, https://www.postcardcabins.com/pacificnorthwest/ |
| 2 | Finder organised by the city guests leave from, not by cabin name | "Featured destinations by region" lists "Chicago", "Milwaukee", "Detroit"…; search dropdown grouped by metro area | https://www.marriott.com/brands/outdoor-collection/locations.mi |
| 3 | Calm self check-in explanation | "There's no front desk at Postcard Cabins™. All key details—including your cabin access code—will be sent via SMS…" | https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi |
| 4 | "What happens after you book" timeline | Confirmation email, then SMS on arrival day with access code, arrival details and Outpost map | https://www.marriott.com/brands/outdoor-collection/faqs.mi |
| 5 | Honest limits stated plainly | "In cold weather, hot water may be limited to 5-minute showers with a 30-minute recharge time."; "There is no restaurant or café on site"; "Sorry, but we only allow dogs for now." | https://www.marriott.com/brands/outdoor-collection/faqs.mi |
| 6 | One standard cabin story, repeated everywhere | Same "Step inside your cabin" paragraph on all 5 regional pages; bed, bathroom, kitchenette, fire pit on every page | https://www.postcardcabins.com/greatlakes/ |
| 7 | Cabin explained in small, labelled blocks | 4 tabs "Our cabins / Our surroundings / Room for more / Doggy stays"; 4 icons "Queen bed / Dog friendly / Campfire / Kitchenette"; 3 blocks "Sleep soundly / The comforts of home / Outside your door" | https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi |
| 8 | FAQ works as a spec sheet | "AC and heat", "Kitchen with stove, mini fridge, and basic cookware", "All cabins include power outlets", "Each cabin has one designated parking spot." | https://www.marriott.com/brands/outdoor-collection/faqs.mi |
| 9 | Hero photo captioned with the place it shows | Pin icon + outpost name, linked to that outpost | https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi |
| 10 | Short plain menu | "Locations", "Postcard Cabins", "Trailborn Hotels", "FAQs" (4 items) | https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi |
| 11 | Labels above form fields | "DESTINATION" above "Where can we take you?"; "1 NIGHT" above dates | [SHOT] `postcard-cabins-home-desktop-full.png`, https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi |
| 12 | Packing advice by traveller type | "Solo traveler", "Couples retreat", "Family adventures" | https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi |
| 13 | Fee stated in the same block as the offer it belongs to | Pet block: "($50 cleaning fee applies)" next to the dog copy (Postcard's figure; never reuse) | https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi |
| 14 | One consistent photo style | Autumn woods, dark cabins, firelight, interior shots looking out of the window; trailer wheels visible in the hero | [SHOT] `postcard-cabins-home-desktop.png` |

**Visual habits (theirs; recorded to avoid, never to copy).** Regional pages: headings 'Ltt Recoleta', body "futura-pt", text #212322, cream #f3efea, green rgba(24,64,41), base 18px, line-height 1.6 (https://www.postcardcabins.com/greatlakes/). Brand page (Marriott template): charcoal #1c1c1c, olive-brown #66614e, pill buttons, small uppercase eyebrows (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi). Sthenara's palette and fonts are PROPOSED elsewhere in the brain and must not match these.

**Note on wheels.** Postcard's cabins are on trailers too; the chassis shows in its hero photo ([SHOT] `postcard-cabins-home-desktop.png`). The research note records no copy about the wheels. Sthenara's hierarchy already says: lead with the stay and the place, not the trailer [SYS §3].

## 4. Where it falls short (Sthenara must beat)

"Who does it better" cites a finished notes file in `soldoc/benchmark/research/` and the URL that note gives. Their figures are theirs: never reuse them as Sthenara's. Where a peer fails the same way, the cell says so. [RES]

| # | Weakness | Evidence | URL | Who does it better (notes file, URL) |
|---|---|---|---|---|
| 1 | **No nightly price before the booking engine** on any readable page | Checked brand page, Locations, FAQs, collection home, 5 regional pages | https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi | CABN cards: "4 x CABNs \| From $315 \| Sleeps 2 - 4"; "Nightly rates start from $270 and range up to $595…" (`cabn.md`, https://cabn.life/location-overview/). Huttopia cards: "Font Romeu / CABANE WITH WOOD STOVE FROM 96€/NIGHT" (`huttopia.md`, https://europe.huttopia.com/en/). Unyoked: "REQUEST FROM $490" (`unyoked.md`, https://bookings.unyoked.co/au/). Same failure: Under Canvas, Trailborn (`under-canvas.md`, `trailborn.md`). Philippines: own sites show "starting" rates only (`market.md` gap 7) |
| 2 | **Daily "Destination Fee" amount never stated**; two pages list its contents differently | Brand page vs FAQ wording differ | https://www.marriott.com/brands/outdoor-collection/faqs.mi | Unyoked puts the fee inside the price: "Prices are inclusive of a 1.65% booking fee." (`unyoked.md`, https://bookings.unyoked.co/au/lucia#/accom/147620). Trailborn names a "$50" daily resort fee and what it covers, FAQ only (`trailborn.md`, https://www.trailborn.com/jackson-hole/faq/). Philippines: deposit amounts unstated (`market.md` gap 2) |
| 3 | **No cabin size, floor plan or virtual tour** on brand-level pages | — | https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi | Huttopia: "CABANE / Up to 6 people - 50 m²", sections "INVENTORY", "ACCOMMODATION PLAN", "PHOTO GALLERY", "VIRTUAL TOUR", "double bed (140x200)" (`huttopia.md`, https://europe.huttopia.com/en/hebergement/cabane-camping/?sites%5B0%5D=872). No size at CABN, Unyoked, Unplugged, Under Canvas, Trailborn (their notes) or any Philippine site (`market.md` gap 4) |
| 4 | **Exact location and site map only by SMS on arrival day**; directions sit on blocked property pages | "…Outpost map … will be sent via SMS on the day of arrival" | https://www.marriott.com/brands/outdoor-collection/faqs.mi | Unyoked: town, drive time and approximate-area map before booking, exact spot after (§4c, `unyoked.md`). CABN: "Distance 25 Minutes East 25 Kilometres from Adelaide CBD"; address emailed "10 days prior" (`cabn.md`, https://cabn.life/location/cabn-hahndorf/, https://cabn.life/faqs/). Under Canvas: "DIRECTIONS & TRAVEL INFO", "FIND US ON GOOGLE", "CAMP MAP", "If you reach Zion National Park, you've gone too far." (`under-canvas.md`, https://www.undercanvas.com/camps/zion/) |
| 5 | **Check-in/out times and cancellation terms absent** from every brand-level page | — | https://www.marriott.com/brands/outdoor-collection/faqs.mi | Unyoked on the cabin page itself: "Check In: 15:00\|Check Out: 11:00" (`unyoked.md`, https://bookings.unyoked.co/au/lucia#/accom/147620). CABN: "Self-check-in is from 3pm and check out is by 10am"; changes "at least 30 days prior" (`cabn.md`, https://cabn.life/faqs/). Huttopia names three rate types, "Zen rate", "Classic rate", "No Flex rate" (`huttopia.md`, https://europe.huttopia.com/en/frequently-asked-questions/) |
| 6 | **No Book button in the header** (desktop or phone); booking is a search bar under the hero | Header: "Help", "English", "MARRIOTT BONVOY", "Sign In Or Join" | https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi, [SHOT] `postcard-cabins-home-desktop.png` | CABN: "BOOK NOW" top right, fixed on scroll, desktop and phone (`cabn.md`, https://cabn.life/). Unplugged: sticky "Book a stay" on desktop, "Book" on phone; missing on its search page (`unplugged.md`, https://unplugged.rest/). Trailborn: sticky phone cells Menu \| phone \| logo \| "BOOK" (`trailborn.md`, https://www.trailborn.com/). Unyoked fails: header scrolls away (`unyoked.md`) |
| 7 | **Two disconnected sites**; regional "Book Now" pop-up lists Miami hotels, no cabins | "CitizenM Miami Brickell", "W Miami"… | https://www.postcardcabins.com/greatlakes/ | Trailborn (same parent) keeps its own site; its Book pop-up "The Trailborn Collection" lists only its own properties (`trailborn.md`, https://www.trailborn.com/). CABN books each location inside its own domain (`cabn.md`, https://cabn.life/cabn-hahndorf-booking/). Avoid Unyoked's split: "Gift" goes to /gift on one site, /prescriptions on the other (`unyoked.md`) |
| 8 | **Contradictions between pages** | Bunks vs "two queen beds"; dogs only vs "Furry Friends are welcome (may vary by property)"; same outpost in "Columbus, OH" vs "Nelsonville, OH" | https://www.marriott.com/brands/outdoor-collection/faqs.mi, https://www.marriott.com/brands/outdoor-collection.mi, https://www.postcardcabins.com/hiddentrails/ | None clean. CABN pet fee "$50" vs "$40" (`cabn.md`, https://cabn.life/faqs/); Unyoked "1-2hrs" vs "1-3 hours" on one page (`unyoked.md`, https://unyoked.co/); Under Canvas 14 / 15 / 18 locations (`under-canvas.md`). Consistency is open ground |
| 9 | **Typos** | "Hartland Region"; "Novasota"; "About a hour from Austin" | https://www.postcardcabins.com/heartland/, https://www.postcardcabins.com/lonestar/ | None clean. CABN "CABN Kuitpo Forrest" (`cabn.md`, https://cabn.life/location-overview/); Under Canvas leaks "unc_location" (`under-canvas.md`, https://www.undercanvas.com/camps/) |
| 10 | **Brand diluted by the parent**: own name absent from the brand-page header; loyalty upsell blocks; 30-brand footer | — | https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi | Trailborn, same parent, mentions Marriott once: "Marriott Bonvoy Points Participation" (`trailborn.md`, https://www.trailborn.com/gatherings/) |
| 11 | **Thin proof**: three unnamed quotes, no ratings or counts | "GUEST AT POSTCARD CABINS" | https://www.marriott.com/brands/outdoor-collection.mi | Unplugged: "4.8 from 2120 reviews" in the first screen; per-cabin "Ben, Guest at Barclay ... Nov 11, 2026" (`unplugged.md`, https://unplugged.rest/cabins/barclay). CABN: "CABN Hahndorf 4.47 191 reviews" (`cabn.md`, https://cabn.life/accommodation/cabn-hahndorf/). Philippines: reviews sit only on Airbnb (`market.md` gap 1) |
| 12 | **No gifting path**: /gift-cards/ redirects away | — | https://www.postcardcabins.com/gift-cards/ | Unplugged: "Gift a stay" in the main menu; "Any amount \| from £100" (`unplugged.md`, https://unplugged.rest/gift-vouchers). CABN: "GIFT" beside "BOOK NOW" (`cabn.md`, https://cabn.life/gift/); but its 1 Dec first screen sells vouchers, not the stay: avoid |
| 13 | **No brand story**: /about/ redirects; no origin or "why" | — | https://www.postcardcabins.com/about/ | Unplugged: "We're Hector and Ben ... And so Unplugged was born in 2020" (`unplugged.md`, https://unplugged.rest/our-story). Unyoked: "Our mission's to help more people access nature more often." (`unyoked.md`, https://unyoked.co/about) |
| 14 | **Regional hero has nothing to act on**: full-height photo with "Take the Scenic Route" only | — | https://www.postcardcabins.com/greatlakes/, [SHOT] `postcard-cabins-greatlakes-desktop.png` | Unyoked: headline, "Just 1-2hrs from your door.", one button "Search for cabins" (`unyoked.md`, https://unyoked.co/). Unplugged: search bar in the hero (`unplugged.md`, https://unplugged.rest/) |

**Notes status.** All listed notes exist and were read. `autocamp.md`: blocked (Cloudflare "Just a moment...", HTTP 403); nothing read, so no comparison (https://autocamp.com/). `slow-cabins.md`: the site is gone (domain for sale); findings are from 2024 archives and the operators are listed bankrupt in registries, so it is used only as history, never as a live "does it better".

### Replaced or removed from the first version (raw captures)

| Old claim | Now | Why |
|---|---|---|
| Under Canvas camp page: "2026 Dates: March 12th – November 8th" (row 5) | Removed from row 5. The notes have season dates on the locations page: "2027 Dates", "Zion: March 11 – November 7" (`under-canvas.md`, https://www.undercanvas.com/camps/) | The 2026 line is not in the notes; season dates are not check-in times or terms anyway |
| Under Canvas "turn-by-turn routes from three approaches" (row 4) | Notes wording: "DIRECTIONS & TRAVEL INFO" by approach, plus the quote | "Three" is not in the notes |
| Huttopia "tabs" on the cabin page (row 3) | Notes call them "Sections"; bed size added | Notes wording |
| Unplugged "Book" in a sticky header (row 6) | Kept, with the gap the notes add: no Book button on https://unplugged.rest/cabins | Notes confirm it with that exception |
| "No benchmark shows a from price" `[TO CONFIRM]` (row 1) | Removed | CABN, Huttopia and Unyoked notes show "from" prices |
| AutoCamp raw challenge page | Replaced by `autocamp.md` (blocked) | Notes now exist |

### 4b. CABN: the closest operating model

CABN places cabins on land leased from private landowners, supplies the cabins and infrastructure, runs guest bookings, may move a cabin, and does not sell cabins. That is nearer to Sthenara [SYS §1, §2] than Postcard's format. Source for every line: `cabn.md`.

| Sthenara fact or open point [SYS] | CABN line (verbatim) | URL |
|---|---|---|
| Land: own, leased or landowner partners is **open** [SYS §7 #3] | "We lease land from private landowners in Australia." | https://cabn.life/faqs/ |
| Sthenara places the cabins on sites [SYS §2] | "We supply the CABNs and all associated infrastructure such as solar and water—and can even help prepare the site" | https://cabn.life/host-a-cabn/ |
| Sthenara looks after the guest [SYS §2] | "The CABN team handles all guest inquiries and bookings, managing every step of the customer journey" | https://cabn.life/host-a-cabn/ |
| The cabin can be moved [OWNER A8, SYS §4 step 6] | "Occasionally leases end, regulations change or property suitability changes and we may need to move a CABN to a new location. Therefore, when booking, we cannot guarantee a specific location. If there is a change of location, you will receive an email letting you know in advance." | https://cabn.life/faqs/ |
| Sthenara does not sell cabins [OWNER A5] | "Can I purchase a CABN? No, unfortunately we do not manufacture our CABNs for private sale. We purely build for our Australian owned accommodation business." | https://cabn.life/faqs/ |
| Site criteria: none set | "Land that's usually within 1–3 hours of a major city" | https://cabn.life/host-a-cabn/ |

- **Difference:** CABN builds its own cabins; Sthenara buys them from a supplier [SYS §2]. CABN's host page states no revenue split (`cabn.md`).
- **Weakness to beat:** the move line is buried in the cancellation answer; host and cabin pages never say "movable" (`cabn.md` Weak spots, https://cabn.life/faqs/).
- **Its numbers are its own** ("39 unique stays across 8 South Australian locations", "annual occupancy of over 90%", prices). Never reuse.
- **Others with landowners:** Unyoked "We provide the cabin, help coordinate setup…" (`unyoked.md`, https://unyoked.co/host); Unplugged "a 6 year lease", "We deliver, level and connect the cabin, and build the deck" (`unplugged.md`, https://unplugged.rest/got-land). Neither says cabins are moved.
- Like Postcard [SYS §5], CABN shows that a movable cabin does not by itself set Sthenara apart. The difference stays an owner decision.

### 4c. Approximate area before booking, exact spot after (Unyoked pattern)

| Brand | Before booking | After booking | Source |
|---|---|---|---|
| Unyoked | "2hrs N of Sydney, 1hr W of Newcastle / This is the approximate local area of your cabin's hiding spot to help with planning & directions. Exact location provided after booking." Reason: "to protect the privacy of our hosts" | "Field Guide" with "directions and the exact coordinates" | `unyoked.md`, https://bookings.unyoked.co/au/lucia#/accom/147620, https://help.unyoked.co/en/articles/13843946-where-are-the-cabins-located |
| Unplugged | "The map shows the general area, not the exact spot. We'll send you the cabin's location after you book." | "GooglePin to the parking/drop-off spot" | `unplugged.md`, https://unplugged.rest/cabins/barclay, https://unplugged.rest/faqs |
| CABN | Coordinates, "25 Minutes East" | Address emailed "10 days prior" | `cabn.md`, https://cabn.life/faqs/ |
| Postcard | Drive time on regional pages only | Map by SMS on arrival day | [RES-PC], https://www.marriott.com/brands/outdoor-collection/faqs.mi |

Why it fits Sthenara: a towable cabin's exact spot may change (`unyoked.md` "Copy for Sthenara" 1). Philippines: no local site gives drive time from Manila, and arrival is one line at most (`market.md` gaps 3, 5).

## 5. The ideas Sthenara takes (ranked, each with where it applies)

All **PROPOSED**. Basis: the pattern and URL named (URLs in §3, §4). Values (times, prices, places) stay `[TO CONFIRM]` until the owner decides them [SYS §7].

| Rank | Idea | Where it applies on Sthenara's site | Basis |
|---|---|---|---|
| 1 | Lead every location with travel time from the city guests leave from | Location cards, location-page intro, search dropdown | §3 #1, #2; Unplugged tags "1hr from London" (`unplugged.md`); no Philippine site does it (`market.md` gap 3) |
| 2 | Show the price before the booking step, every fee as a number, and a card stat line (cabins, from-price, sleeps) | Location cards, cabin page, booking summary | Beats §4 #1, #2; CABN stat line (`cabn.md`); base guests plus per-head fee is the local norm (`market.md`) |
| 3 | Explain arrival in 3 steps, on the location page and in the booking flow | Location page, booking confirmation, pre-arrival message | §3 #3, #4; beats §4 #4; `market.md` gap 5 |
| 4 | Approximate area before booking, exact spot after, with a stated send date | Location page, booking confirmation | §4c; Unyoked, Unplugged; beats §4 #4 |
| 5 | A "Getting there" block: last-mile road, parking, pick-up | Location page | Under Canvas, Huttopia access page (`under-canvas.md`, `huttopia.md`); priced pick-up (`market.md` copy 3) |
| 6 | One standard cabin description, word for word on every page | Cabin page, every location page | §3 #6, #7 |
| 7 | Publish the cabin spec: size, beds, bathroom, kitchen, power, water, aircon | Cabin page | §3 #8; beats §4 #3; Huttopia (`huttopia.md`); `market.md` gap 4 |
| 8 | Honest-limits FAQ, including signal and power | FAQ, cabin page | §3 #5; Under Canvas FAQ (`under-canvas.md`); signal honesty (`market.md` expect 13) |
| 9 | Times and terms visible before payment, including weather rebooking | Cabin page, location page, booking step 1 | Beats §4 #5; Unyoked, CABN; `market.md` copy 5 |
| 10 | Book button in the header on every page, desktop and phone | Global header | Beats §4 #6; CABN, Unplugged, Trailborn |
| 11 | Caption every hero photo with the place it shows | Home and location heroes | §3 #9 |
| 12 | One site, one menu of 3-6 plain words | Global navigation | §3 #10; beats §4 #7 |
| 13 | Say plainly that a cabin may move, and how guests are told | Booking terms, location page | CABN line (§4b); beats CABN's buried FAQ answer; **owner call** |
| 14 | Guest proof on Sthenara's own site, once real reviews exist | Home, cabin page | Beats §4 #11; Unplugged, CABN; `market.md` gap 1 |
| 15 | Packing list by traveller type | Location page or FAQ | §3 #12 |
| 16 | Gift a stay | Menu or footer, once booking exists | Beats §4 #12; Unplugged; **owner call** |
| 17 | A landowner ("host a cabin") page | Footer, about | CABN host page (§4b); **owner call**: land model open [SYS §7 #3] |

## 6. The Sthenara standard that follows

**PROPOSED** rules for Sthenara's website. Owner to approve each. None states a value; values are `[TO CONFIRM]`. Each names the strength it matches or the weakness it beats.

1. **Travel time on every location card.** The first words of every location card and intro give time from a named city: "[X] hours from [city]". Matches Postcard's drive-time blurbs (https://www.postcardcabins.com/greatlakes/) and Unplugged's card tags (`unplugged.md`, https://unplugged.rest/). Beats every Philippine site checked: none gives a drive time from Manila (`market.md` gap 3). Drive time or door-to-door time (flight or ferry included) is an **owner call**.
2. **Price before the booking step.** Every location card and cabin page shows a "from" nightly rate, the base guest count and any per-head fee; the booking summary shows every fee and the deposit as numbers before payment. Matches CABN's stat line (`cabn.md`, https://cabn.life/location-overview/). Beats Postcard: no price before its engine and an unstated daily fee (https://www.marriott.com/brands/outdoor-collection/faqs.mi); and local sites that leave the deposit amount blank (`market.md` gap 2).
3. **Arrival in 3 steps.** Every location page carries: 1) what you receive after booking and when; 2) how you get in (code, key or host); 3) who to contact, how, and at what hours. Matches Postcard's "no front desk" text (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi); beats it by placing it on the location page, not only the FAQ. Beats the local market, where arrival is one line at most (`market.md` gap 5).
4. **Approximate area before booking, exact spot after.** Before booking: town or area, travel time, an approximate-area map and one sentence saying the exact spot follows after booking and when. After booking: a pre-arrival guide with the pin, last-mile route and parking. Matches Unyoked (`unyoked.md`, https://bookings.unyoked.co/au/lucia#/accom/147620) and Unplugged (`unplugged.md`, https://unplugged.rest/cabins/barclay). Beats Postcard's arrival-day SMS map (https://www.marriott.com/brands/outdoor-collection/faqs.mi). If the owner shows the exact spot before booking, use Under Canvas's directions block instead (`under-canvas.md`, https://www.undercanvas.com/camps/zion/).
5. **One cabin story, one wording.** A single approved paragraph describing the Sthenara cabin, reused word for word on every page. Matches Postcard's repeated "Step inside your cabin" paragraph (https://www.postcardcabins.com/greatlakes/). Beats it by never contradicting itself (bunks vs two queens).
6. **Cabin spec published.** Floor area, beds and bed sizes, guests, bathroom, kitchen, aircon, power and water, on the cabin page. Matches Huttopia's unit page (`huttopia.md`, https://europe.huttopia.com/en/hebergement/cabane-camping/?sites%5B0%5D=872). Beats Postcard (no size, https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi) and every Philippine site (`market.md` gap 4). Waits on the cabin spec [SYS §7 #4].
7. **Times and terms before payment.** Check-in time, check-out time, cancellation terms and the bad-weather rule appear on the cabin or location page and booking step 1. Matches Unyoked's times on the cabin page (`unyoked.md`, https://bookings.unyoked.co/au/lucia#/accom/147620) and the local weather-rebooking norm (`market.md` copy 5). Beats Postcard: none on brand-level pages (https://www.marriott.com/brands/outdoor-collection/faqs.mi).
8. **Book in the header, always.** One Book button in the same place on every page, sticky on desktop and phone. Matches CABN (`cabn.md`, https://cabn.life/). Beats Postcard's header with no Book button (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi) and a local site that hides its button on phones (`market.md` gap 8).
9. **Honest limits in plain words.** The FAQ names what the stay lacks (food on site, hot water, signal, power, pets) in one sentence each. Matches Postcard's FAQ (https://www.marriott.com/brands/outdoor-collection/faqs.mi) and Under Canvas's "no electricity or outlets" answers (`under-canvas.md`, https://www.undercanvas.com/frequently-asked-questions/).
10. **One site, one voice, proof-read.** One domain, one menu, one location style per site (no "nearest city" on one page and "town" on another), and every figure checked against the others. Beats Postcard's two sites, typos and two location names for one outpost (https://www.postcardcabins.com/lonestar/, https://www.marriott.com/brands/outdoor-collection.mi); every cabin peer's notes also record a contradiction (§4 #8).
11. **Every photo captioned with its place.** Matches Postcard's pin caption (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi). Caption only real Sthenara sites; no site exists yet.
12. **Say plainly that a cabin may move.** One plain sentence in the booking terms and on the location page: whether a booked cabin can move, and how and when the guest is told. Matches CABN's line (`cabn.md`, https://cabn.life/faqs/); beats CABN, which buries it in the cancellation answer. Follow [SYS §3]: a fact about how Sthenara works, never the lead.
13. **Proof on our own site, only when real.** When real reviews exist, show them on Sthenara's site with name, date and source; until then show none [SYS §6]. Matches Unplugged and CABN (`unplugged.md`, https://unplugged.rest/cabins/barclay; `cabn.md`, https://cabn.life/accommodation/cabn-hahndorf/). Beats Postcard's unnamed quotes (https://www.marriott.com/brands/outdoor-collection.mi) and local sites whose reviews sit only on Airbnb (`market.md` gap 1).
14. **Landowner page, if the land model needs one.** States what Sthenara supplies, what it handles and the site criteria, with a short form. Matches CABN's host page (`cabn.md`, https://cabn.life/host-a-cabn/). Waits on the land decision [SYS §7 #3].

### Open decisions from this file

| # | Decision | Needed for rule | Status |
|---|---|---|---|
| 1 | Drive time or door-to-door travel time; from which city | 1 | Owner call `[TO CONFIRM]` |
| 2 | Rates, base guests, per-head fee, deposit, cancellation and weather terms | 2, 7 | Owner call (no plan exists) |
| 3 | Self check-in or host; contact channel and hours | 3 | Owner call [SYS §4 step 5] |
| 4 | Show exact location before or after booking; if after, how many days before arrival | 4 | Owner call |
| 5 | Cabin spec and name "the Sthenara cabin" | 5, 6 | Owner call [SYS §3, §7 #4] |
| 6 | Own booking engine, Messenger or Airbnb (decides whether rules 2, 7, 8 can be met on Sthenara's own site) | 2, 7, 8 | Owner call [SYS §7 #6] |
| 7 | Gift a stay; pets | §5 #16, rule 9 | Owner call |
| 8 | Can a booked cabin move; notice given to the guest | 12 | Owner call [SYS §4 step 6] |
| 9 | Land model: own, leased, or landowner partners (CABN pattern) | 14 | Owner call [SYS §7 #3] |

## 7. How to use this in work

### Ready prompts

1. **Location card.** "Using `05-postcard-cabins-design-reference.md` §6 rules 1, 2 and 11, draft a Sthenara location card: travel time first, place name, one sentence, price line, one Book action. Use `[TO CONFIRM]` for every time, price and place. Name no benchmark brand."
2. **Arrival block.** "Draft the 'How arrival works' block for a Sthenara location page following §6 rule 3 (three steps) and rule 4 (getting there). Plain second person. Leave contact channel, hours and access method as `[TO CONFIRM]`."
3. **Page review.** "Review this Sthenara page draft against `05-postcard-cabins-design-reference.md` §6 and the checklist in §7. List each rule as met / missing / not applicable, and flag any Never-print name or borrowed number."
4. **Honest FAQ.** "Write 8 FAQ questions for a Sthenara stay in the style of §3 #5 (one plain sentence per limit). Answers that need a fact we do not have stay `[TO CONFIRM]`. Do not reuse any Postcard figure (5-minute showers, $50 fee, parking spot)."

### Review checklist

- [ ] No name from the Never-print list appears in copy, alt text, file names or image prompts.
- [ ] No public comparison ("like…", "better than…", "unlike other cabin stays").
- [ ] No Postcard number reused: prices, fees, cabin size, guest counts, drive times, check-in times, shower limits.
- [ ] No Postcard line, font (Ltt Recoleta, futura-pt) or hex (#212322, #f3efea, #1c1c1c, #66614e) used.
- [ ] Every time, price, size and place is either sourced from [OWNER] or marked `[TO CONFIRM]`.
- [ ] Travel time leads each location card (rule 1).
- [ ] Price shows before the booking step, fees as numbers (rule 2).
- [ ] Arrival explained in 3 steps on the location page (rule 3).
- [ ] Check-in/out times and cancellation terms visible before payment (rule 7).
- [ ] Book button in the header on desktop and phone (rule 8).
- [ ] Cabin described in the one approved wording; no page contradicts another (rules 5, 10).
- [ ] The trailer is not the lead; the stay and the place are [SYS §3].
- [ ] No unsourced claims: "eco-friendly", "off-grid", reviews, ratings, awards, guest numbers [SYS §6].
- [ ] Anything marked UNCONFIRMED in §1 is not presented as known about the benchmark.
