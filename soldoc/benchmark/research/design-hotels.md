# Design Hotels (https://www.designhotels.com)

How it was read: **home page only.** On 1 Dec 2026 the home page was read live in two ways: the raw HTML (fetched with curl as a normal desktop browser) and headless Chrome screenshots at 1440 and 390 wide. Every other page was **blocked**. WebFetch got HTTP 403 from the first request. After the first browser visits, Cloudflare served "Performing security verification … Performance and Security by Cloudflare" for every URL, including `/themes/beach/`, `/hotels/` and `/hotels/guatemala/antigua-guatemala/good-hotel-antigua/`, and later the home page too. Evidence: `shots/design-hotels-blocked-cloudflare-desktop.png`. The Wayback Machine has copies from the last 12 months (`/themes/beach/` 25 Oct 2026, `/hotels/` 23 Oct 2026, `/offers/` 26 Oct 2026, Good Hotel Antigua 20 May 2026), but this session's tool permissions refused fetching them, so none were read. The hero is a video that headless Chrome did not render, so the hero area shows grey or white in the screenshots.
Screenshots: `shots/design-hotels-home-desktop.png`, `shots/design-hotels-home-desktop-scrolled.png`, `shots/design-hotels-home-desktop-full.png`, `shots/design-hotels-home-phone.png`.
What it is: a Marriott-owned curated collection of independent design-led hotels. The site is a magazine-style portal that sells and books "350+ independent hotels rooted in design, locality, and culture". (The Marriott link is general knowledge. No mention of Marriott or Bonvoy was found in the home-page HTML.)

Owner's claims checked:
- Magazine-style photo grid: **confirmed** (https://www.designhotels.com/). The home page mixes editorial blocks: "New Member Hotels" (a large image plus tabbed hotel list), "Design Hotels picks", "Directions" (story cards), "Originals" (founder quotes), "Explore Our World" (a region map) and "Popular Destinations". See `design-hotels-home-desktop-full.png`.
- Search with destination, dates and guests in the header: **confirmed** (https://www.designhotels.com/). The header holds a search capsule reading "Search Destination | Check-in - Check-out | Guests" with a black "Search" button. After scrolling it stays fixed at the top. Measured `position: fixed` at 2,500 px of scroll; see `design-hotels-home-desktop-scrolled.png`.
- Row of icon filters by trip type, said to be City, Beach, Mountain, Wellness, Family Friendly, Adults Only: **corrected** (https://www.designhotels.com/). The row has **16** icon tiles, not 6. Exact order: "All Hotels", "New Hotels", "City", "Beach", "Mountain", "Art & Culture", "Wellness", "Gastronomy", "Family Friendly", "Adults Only", "Countryside", "Honeymoon", "Interior Design", "Offbeat", "Historic", "Sustainable". At 1440 px only the first 11 fit, and the row scrolls sideways with a ">" arrow. The hamburger menu uses different words for some of the same themes: "Well-being" (row says "Wellness"), "Gastronomy Hotels" ("Gastronomy"), "Offbeat Destinations" ("Offbeat") and "History" ("Historic").
- How the filters work: **checked from the HTML only.** Each tile is a plain link (`<a class="box70__link" href="/themes/<slug>/">`) to a separate theme landing page. Clicking one does not filter the home page in place. URL pattern: `/hotels/` for All Hotels, `/themes/new-hotels/`, `/themes/city/`, `/themes/beach/`, `/themes/mountain/`, `/themes/art-culture/`, `/themes/well-being/`, `/themes/gastronomy-hotels/`, `/themes/family-friendly/`, `/themes/adults-only/`, `/themes/countryside/`, `/themes/honeymoon/`, `/themes/interior-design/`, `/themes/offbeat-destinations/`, `/themes/history/`, `/themes/sustainable/`. What a theme page shows (listing layout, sort, map) **could not be checked** because Cloudflare blocked it.
- Buttons "View & book" and "Book now": **confirmed, with a correction** (https://www.designhotels.com/). Each "New Member Hotels" card has a "View & book" button. The single "Design Hotels picks" card (Good Hotel Antigua) says "Book now". Both go to the hotel page (for example `/hotels/austria/traunkirchen/post-am-see/`), not to a booking engine with the hotel pre-selected, so "Book now" promises more than it does.
- Owner's rank #2 overall: **could not check fully.** The hotel, rooms, offers, policies and events pages were all blocked.

## Evidence by dimension
### 1. First screen: score 8/10
- Full-screen hero video captioned with the hotel name and place, "Genji Kyoto / Kyoto, Japan", and a pause button (https://www.designhotels.com/).
- Positioning headline straight under the hero: "We are Design Hotels. A collection of 350+ independent hotels rooted in design, locality, and culture." (https://www.designhotels.com/)
- On a 1440x900 screen the search capsule and the theme icon row are both visible without scrolling, so a visitor can search or browse right away (https://www.designhotels.com/, `design-hotels-home-desktop.png`).
### 2. Booking entry: score 8/10
- Header search capsule: "Search Destination", "Check-in - Check-out", "Guests" and the button "Search". It stays fixed on scroll (https://www.designhotels.com/).
- The guest panel offers "Adults" (default 2), "Children", "Child 1 age < 11 years", "+ Add rooms", "Remove room" and "Promo code". The date panel shows "Clear dates", the legend "Exclusive Community Deal" and "No arrivals", and a nights count "([x] nights stay)" (https://www.designhotels.com/, HTML).
- The calendar has a price template, "Price per night: {C} {N}", plus "Minimum stay {N} nights" and "Maximum stay {N} nights", so prices and stay rules appear inside the date picker. The rendered output was not seen (https://www.designhotels.com/, HTML attributes on `.quick-booking`).
- There is no button labelled "Book" or "Reserve" in the header. The action is "Search" (https://www.designhotels.com/).
### 3. Form labels: score 4/10
- Field names live only inside the boxes. The destination input's placeholder is "Search for hotels or destinations", and the date boxes use the placeholders "Check-in" and "Check-out". No label sits above any field (https://www.designhotels.com/).
- Clear error text exists for a failed destination search: "We could not locate any hotel or destination, please edit your search." (https://www.designhotels.com/)
### 4. Navigation: score 8/10
- Desktop top bar: "Hotels", "Offers", "Magazine", a profile icon and "Menu". That is 3 plain words (https://www.designhotels.com/).
- The hamburger opens a large menu with groups "Hotels" (15 themes), "Magazine", "Offers" (11 offers), "Guides" (16 destinations), "Store", "About us", "Join Community" and "Travel Pro" (https://www.designhotels.com/, HTML).
- The label "Magazine" goes to `/directions/`, and the magazine is called "Directions" on the page itself. Two names for one section (https://www.designhotels.com/).
### 5. Labels and microcopy: score 5/10
- Two labels for the same action: "View & book" and "Book now". Both open the hotel page (https://www.designhotels.com/).
- Theme names differ between the icon row and the menu: "Wellness"/"Well-being", "Historic"/"History", "Offbeat"/"Offbeat Destinations" (https://www.designhotels.com/).
- The benefits list is specific: "Get up to 50% off at selected hotels with our Exclusive Community Deal" and "Enjoy the best room and late check-out, when available" (https://www.designhotels.com/).
- Some labels are in-house names a first-time visitor won't recognise: "Further", "Directions", "Originals", "Take me Further" (https://www.designhotels.com/).
### 6. Place cards: score 8/10
- "New Member Hotels" cards read: country tab ("Austria") → name ("Post am See") → place ("Traunkirchen, Austria") → one sentence ("Lake, mountain, and more than a little magic: Post am See is your Salzkammergut playground, with the water just steps away.") → "View & book" (https://www.designhotels.com/).
- "Design Hotels picks" card reads: kicker → name "Good Hotel Antigua" → place "Antigua Guatemala, Guatemala" → one sentence → "Book now" (https://www.designhotels.com/).
- The "Originals" list puts place above name: "Comporta, Alentejo, Portugal" above "Spatia Comporta" (https://www.designhotels.com/).
- Browse by trip type: 16 themes (see above). Browse by region: a world map with counts, "Africa 10", "Asia 60", "Australia/Pacific 1", "Caribbean 2", "Europe 199", "Middle East 1", "North America 85", "South America 4". Those counts add up to 362 (https://www.designhotels.com/).
### 7. Rooms presentation: not scored (could not check; hotel and rooms pages blocked)
### 8. Rates and offers: score 5/10 (home page evidence only)
- The menu lists named offers: "Exclusive Community Deals", "The Insider Sale", "Winter Savings by Design", "Beach Offers", "Urban Offers", "Great Outdoors Offers", "Weekend Escape Offers", "Be the First", "Advance Purchase", "Work and Wander" (https://www.designhotels.com/).
- Member price hook: "Get up to 50% off at selected hotels." (https://www.designhotels.com/)
- No "from" price on any home-page card. The offers page and its terms were blocked (https://www.designhotels.com/offers/).
### 9. Location and getting there: not scored (could not check; hotel pages blocked)
### 10. Experiences and dining: not scored (could not check at hotel level)
- The brand level carries a lot of editorial content: the "Directions" magazine, 16 destination guides and the "Happenings" event invitations (https://www.designhotels.com/).
### 11. Trust and proof: score 4/10
- No guest reviews or ratings on the home page. Proof comes from curation and founder voices: "Originals" quotes such as "“Don’t chase trends, don’t overbuild, and don’t dilute what makes a place special.”", and one card says "Michelin Key hospitality" (Ibagari Boutique Hotel) (https://www.designhotels.com/).
- The footer links to "Press". A book is linked: "Designed to Stay: The Design Hotels Book" (gestalten.com) (https://www.designhotels.com/).
### 12. Policies: not scored (could not check)
- The only policy item found is a footer link, "Cancel booking" (`/contact/cancel-booking/`) (https://www.designhotels.com/).
### 13. Groups and events: not scored (could not check)
- One menu link exists: "Meetings & Events" under "Travel Pro" (`/travel-professionals/meetings-events/`). The page was not read (https://www.designhotels.com/).
### 14. Visual design: score 9/10
- Monochrome UI over large photography and video, a black pill "Search" button, thin-line icons, an off-white editorial band background, and big serif headings ("Directions", "Originals") paired with small sans labels. Lots of white space (https://www.designhotels.com/, `design-hotels-home-desktop-full.png`).
### 15. Mobile: score 6/10 (home page only)
- Phone header (390 px): "Design Hotels" logo, an account icon and "Menu". No Book or Call button in the header (https://www.designhotels.com/, `design-hotels-home-phone.png`).
- The search capsule sits below the header over the hero, as a two-line pill: "Search Destination" above "Check-in - Check-out | Guests". The HTML flags `search-capsule-mobile="true"`. Whether the capsule sticks on scroll on a phone **could not be checked**: the scroll capture was blocked by Cloudflare.
- The theme icon row becomes a swipe row with large tap targets ("All Hotels", "New Hotels", "City", "Beach", …) (`design-hotels-home-phone.png`).
### 16. Brand story: score 8/10
- Clear reason to choose: "independent hotels rooted in design, locality, and culture", the "Originals" founder stories, and "Design Hotels is an unrivalled global community for design, architecture, and original hospitality experiences." (https://www.designhotels.com/)
- The About page (`/about/`) and Sustainability page were not read (blocked).

## Information matrix
1 Book/Reserve button in the desktop header: 1. The header has a "Search" button inside the search capsule, not a "Book" button (https://www.designhotels.com/)
2 Book button stays visible on scroll (sticky): 2. The search capsule and "Search" stay fixed (https://www.designhotels.com/)
3 Book button in the phone header: 0. The phone header shows only the logo, account icon and "Menu" (https://www.designhotels.com/)
4 Call/phone button in the phone header: 0 (https://www.designhotels.com/)
5 Search form: destination field: 2 (https://www.designhotels.com/)
6 Search form: dates field: 2 (https://www.designhotels.com/)
7 Search form: guests/rooms field: 2. Adults, children, child age and add rooms (https://www.designhotels.com/)
8 Form field labels sit above the box, not only as placeholder: 0. Placeholder only (https://www.designhotels.com/)
9 Top menu has 6 or fewer items: 2. "Hotels", "Offers", "Magazine", plus account and "Menu" (https://www.designhotels.com/)
10 Menu labels are plain words: 2 for the top bar. The hamburger adds in-house names "Further" and "Directions" (https://www.designhotels.com/)
11 Browse by trip type or theme: 2. 16 icon themes (https://www.designhotels.com/)
12 Places grouped by region: 2. Region map with counts and a "Popular Destinations" block (https://www.designhotels.com/)
13 Location label above place headlines or on cards: 2 (https://www.designhotels.com/)
14 Cards follow location → name → sentence → action: 1. The cards run country tab → name → place → sentence → action, so the name comes before the full place line (https://www.designhotels.com/)
15 Slideshow shows position or progress: 1. The "New Member Hotels" carousel uses 3 tabs with the active one underlined; there is no "1 / 3" counter (https://www.designhotels.com/)
16 Room photos per room type: null (blocked)
17 Room size shown: null (blocked)
18 Bed type and occupancy shown per room: null (blocked)
19 "From" price or member rate shown before the booking engine: null. The calendar has a "Price per night" template that was not seen rendered. No prices on home-page cards (https://www.designhotels.com/)
20 Offers page with plain terms: null. `/offers/` was blocked
21 Map or address on the hotel page: null (blocked)
22 Airport or transport directions: null (blocked)
23 Dining page per hotel with menus or hours: null (blocked)
24 Spa/wellness page: null at hotel level. Only a "Wellness" theme exists at brand level (https://www.designhotels.com/themes/well-being/, not read)
25 Guest reviews or rating shown: 0 on the home page; hotel pages not checked (https://www.designhotels.com/)
26 Check-in and check-out times: null (blocked)
27 Cancellation policy findable before booking: null. Only the footer link "Cancel booking" was found (https://www.designhotels.com/)
28 Weddings/meetings enquiry form: null. A "Meetings & Events" link exists; the page was not read (https://www.designhotels.com/travel-professionals/meetings-events/)
29 Brand story or history page: 1. Strong statement on the home page; `/about/` not read (https://www.designhotels.com/)
30 Language or currency switch: 1. The footer "Currency" picker has 60+ codes and defaulted to the visitor's local currency. No language switch was found; the only hreflang is `x-default` (https://www.designhotels.com/)

## Best at
- Browsing by trip type: 16 icon tiles straight under the hero, each a clean URL `/themes/<slug>/` (https://www.designhotels.com/)
- A persistent search capsule with destination, dates and guests that stays fixed while the editorial page scrolls (https://www.designhotels.com/)
- Editorial, magazine-style home page that mixes hotels, stories and founder quotes without feeling like a booking engine (https://www.designhotels.com/)
- Region map with hotel counts per continent as a second way to browse (https://www.designhotels.com/)
- One-line positioning that says exactly what the collection is: "350+ independent hotels rooted in design, locality, and culture" (https://www.designhotels.com/)

## Copy for Sthenara
- **Theme row with icons under the hero**: a single swipeable row of line icons with one-word labels, each linking to its own landing page. Applies to a multi-property home page, or to an experiences or room-type index on a single-hotel site (https://www.designhotels.com/)
- **Search capsule as the header's centre piece**: one pill holding "where | when | who" plus a solid "Search" button, staying fixed on scroll. Applies to the global header (https://www.designhotels.com/)
- **Prices and stay rules inside the date picker**: the calendar is built to show "Price per night" and "Minimum stay {N} nights". Applies to the booking date picker. Note: seen only in the HTML, not rendered (https://www.designhotels.com/)
- **Place cards with place, name, one sentence, action**: for example "Traunkirchen, Austria", "Post am See", one sentence, then "View & book". Applies to any hotel, room or experience card (https://www.designhotels.com/)
- **Founder or host quote blocks**: a short quote, a person, then "Read their story" and "See the hotel". Applies to the About page or the hotel story section (https://www.designhotels.com/)

## Weak spots
- Form fields carry no labels above the box, so the field name disappears once a value is chosen (https://www.designhotels.com/)
- "Book now" and "View & book" both open the hotel page rather than the booking engine. Sthenara should use one label that does what it says (https://www.designhotels.com/)
- Theme names are inconsistent between the icon row and the menu ("Wellness" vs "Well-being", "Historic" vs "History") (https://www.designhotels.com/)
- The top-bar "Magazine" goes to a section the page calls "Directions" (https://www.designhotels.com/)
- No Book or Call button in the phone header (https://www.designhotels.com/)
- No guest reviews or ratings anywhere on the home page (https://www.designhotels.com/)

## Could not check
- Everything beyond the home page. That covers the theme landing pages (what a filter shows, sorting, map), the hotel finder `/hotels/`, every individual hotel page, rooms, dining, location and directions, offers terms, policies, meetings and events, and the About page. Cause: Cloudflare bot verification (`shots/design-hotels-blocked-cloudflare-desktop.png`), and fetching Wayback Machine copies was not permitted in this session. Archive copies exist from 20 May to 26 Oct 2026 if another agent can read them.
- Whether the phone search capsule stays visible on scroll, and what the phone menu contains when open.
- The rendered hero video and whether date-picker prices actually display.
