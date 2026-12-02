# Trailborn (https://www.trailborn.com)

How it was read: live, on 1 Dec 2026. I used WebFetch for page text, curl for raw HTML, and headless Chrome screenshots at 1440 and 390 wide, with computed CSS read in the browser. Cookie banners were hidden with CSS and no consent was given. The booking engine was opened as far as the room list; nothing was submitted.
Screenshots: `shots/trailborn-home-desktop.png`, `shots/trailborn-home-desktop-scrolled.png`, `shots/trailborn-home-desktop-full.png` (lazy images did not all load), `shots/trailborn-home-phone.png`, `shots/trailborn-home-phone-scrolled.png`, `shots/trailborn-home-phone-menu.png`, `shots/trailborn-hotel-jackson-hole-desktop.png`, `shots/trailborn-hotel-jackson-hole-desktop-scrolled.png`, `shots/trailborn-hotel-jackson-hole-phone.png`, `shots/trailborn-hotel-jackson-hole-phone-scrolled.png`, `shots/trailborn-booking-engine-desktop.png` (rooms still loading). The hotel-page screenshots were taken before web fonts and video finished loading.
What it is: a small US outdoor-resort brand with 5 owned hotels plus 4 "Partner Property" listings, and a footer link to "Castle Peak Holdings". It is one of the launch brands of Marriott's "Outdoor Collection by Marriott Bonvoy" (press: https://www.hospitalitynet.org/news/4129179.html; Marriott lists "Trailborn Highlands, Outdoor Collection by Marriott Bonvoy" at https://www.marriott.com/en-us/hotels/avlhl-trailborn-highlands-outdoor-collection-bonvoy/rooms). The brand site itself mentions Marriott only once: "Marriott Bonvoy Points Participation" on https://www.trailborn.com/gatherings/. The About page does not mention Marriott, Bonvoy or the Outdoor Collection (https://www.trailborn.com/about/).

Owner's claims checked:
- Warm cream background: **confirmed**. The computed body background is `rgb(250, 246, 239)`. Hotel-page hero bands are a darker sand (https://www.trailborn.com/, https://www.trailborn.com/jackson-hole/).
- Tall serif: **confirmed**. Headings use "Domaine Display Condensed" at 70px, for example "Rediscover the beauty of America without having to rough it." Body and labels use the sans "FT Regola Neue" in spaced capitals (https://www.trailborn.com/).
- Peach "Book" button in the header and over the main photo: **confirmed**. Both read "BOOK NOW" with background `rgb(255, 199, 153)`. The header one is a full-height block at the top right. The hero one is a large pill centred low on the video (https://www.trailborn.com/, `trailborn-home-desktop.png`).
- Phone header with menu, phone, logo and Book: **confirmed**. Four boxed cells, left to right: hamburger "Menu", a phone icon (`tel:+18777358044` on the brand home; `tel:+18669128442` on the Jackson Hole pages), the logo mark, and a peach "BOOK". The header is sticky and is still there after 2,000 px of scroll (https://www.trailborn.com/, `trailborn-home-phone.png`). The desktop header has no visible phone number: the phone link is an icon whose hidden label is "Inquire & Explore".
- The vague "Keep Extraordinary" menu item: **confirmed**. It is the second item in the main menu, but the page is a conservation programme: "Let's help the great outdoors stay great … The Keep Extraordinary Initiative helps protect and preserve the special places our hotels call home." Trailborn donates "$1" for each stay booked on its website. The page title says "Conservation & Sustainability", but the menu label does not (https://www.trailborn.com/keep-extraordinary/).
- Owner's rank #4: largely supported on visual design and the mobile header. Weaker on rates, offer terms and reviews (see below).

## Evidence by dimension
### 1. First screen: score 7/10
- Full-bleed video of mountains and a lake. Headline "The Official Hotel of the Great Outdoors™" and one peach "BOOK NOW" pill (https://www.trailborn.com/, `trailborn-home-desktop.png`).
- The first screen does not say where the hotels are. The locations sit behind "DESTINATIONS +" and further down the page (https://www.trailborn.com/).
### 2. Booking entry: score 7/10
- One main button, "BOOK NOW", top right on every page. It stays put on scroll (`position: sticky`, checked at 2,500 px) (https://www.trailborn.com/, https://www.trailborn.com/jackson-hole/).
- On the brand home, Book opens a popup titled "The Trailborn Collection" listing each property: name, then location (for example "Trailborn Jackson Hole" / "Jackson Hole, Wyoming"), then "Learn More" and "Book Now". There is no date or guest search at brand level (https://www.trailborn.com/, `#booking-popup` HTML).
- On a hotel page, "Book Now" goes straight to that hotel's SynXis engine, opening on "SELECT A ROOM" with the fields "Guests 1 adult, 0 children", "Check-in Tue, Dec 1, 2026", "Check-out Wed, Dec 2, 2026" and "Special Codes or Rates" (https://book.jackson-hole.trailborn.com/?chain=29688&currency=USD&hotel=31626&level=hotel&rooms=1&tb_property=TJH&tb_page=tjbbtn).
- A mid-page band says "CHECK AVAILABILITY" and opens the same popup (https://www.trailborn.com/).
### 3. Form labels: score 6/10
- In the booking engine, labels sit above the values: "Guests", "Check-in", "Check-out" (https://book.jackson-hole.trailborn.com/…).
- The site's own forms are only the newsletter, with an "Enter Email" field (https://www.trailborn.com/). Event enquiry forms are on third-party sites and were not reviewed.
### 4. Navigation: score 6/10
- Brand header: "DESTINATIONS +", then "ABOUT", "KEEP EXTRAORDINARY", "BARS & RESTAURANTS", "OFFERS", "GATHERINGS", then "BOOK NOW". That is 6 menu items plus Book (https://www.trailborn.com/).
- The hotel header has 9 items: "OVERVIEW", "ROOMS +", "EXPLORE +", "EXPERIENCES +", "GALLERY", "EAT & DRINK +", "EMBER LILY SPA", "GATHERINGS +", "OFFERS", plus "BOOK NOW". The brand label "BARS & RESTAURANTS" becomes "EAT & DRINK" at hotel level (https://www.trailborn.com/jackson-hole/).
- The phone menu opens a "TRAILBORN DESTINATIONS" list with the location above each name: "WRIGHTSVILLE BEACH, NC" above "Surf & Sound" (`trailborn-home-phone-menu.png`).
### 5. Labels and microcopy: score 5/10
- Vague labels: "Keep Extraordinary" (a conservation programme), "Gatherings" (events, meetings and weddings), "Inquire & Explore" (a phone call), "Explore Extraordinary" (the footer logo text) (https://www.trailborn.com/).
- Offer buttons are vague: "Plan Your Next Adventure", "Save Up to 40%", "Book a Long Weekend" (https://www.trailborn.com/offers/).
- Inconsistent casing in the source text: "Visit Location" vs "Visit location", "Wrightsville Beach, Nc", "Jackson hole, WY" (https://www.trailborn.com/).
- One book label is used throughout: "Book Now" ("BOOK" on phone) (https://www.trailborn.com/).
### 6. Place cards: score 7/10
- "Our Trailborn Locations" cards: location label on top ("JACKSON HOLE, WY") → property logo → one sentence ("Alpine adventure awaits the whole pack at this Mountain West resort. …") → "VISIT LOCATION". Matches the owner's pattern, with the name shown as a logo (https://www.trailborn.com/).
- The booking popup uses a different order: name → location → "Learn More" + "Book Now" (https://www.trailborn.com/).
- No trip-type filter and no grouping by region. The portfolio is split only into owned hotels and ones marked "A Partner Property" (https://www.trailborn.com/).
### 7. Rooms presentation: score 6/10
- Jackson Hole rooms page lists 8 room types with bed type and occupancy, for example "Double Queen … 2 Queen Beds … 4 guests" and "Elk Bunk Room … 2 Queen Beds & 2 Single Beds … 6 guests". Each type has its own photo set of 6–9 images and a "Book Now" link carrying the room code (for example DBQQ) (https://www.trailborn.com/jackson-hole/rooms/).
- No room sizes (sq ft) and no per-room pages. One shared in-room amenity list, for example "55\" 4K Smart TV with screencasting", "Pet-friendly amenities with fee" (https://www.trailborn.com/jackson-hole/rooms/).
### 8. Rates and offers: score 4/10
- No "from" prices anywhere before the engine (https://www.trailborn.com/, https://www.trailborn.com/jackson-hole/rooms/).
- The offers page lists global offers ("Great Indoors Cyber Sale" "up to 40% off", "Stay More, Save More" "10% off for 5+ nights") and per-hotel packages ("Alpine Romance", "Family Adventure"). It gives no dates, blackout dates, cancellation terms or package prices. Promo codes such as "CYBER2026" appear only inside booking URLs (https://www.trailborn.com/offers/).
- Marriott Bonvoy points are mentioned only for groups (https://www.trailborn.com/gatherings/).
### 9. Location and getting there: score 5/10
- The hotel page gives the address "400 E Snow King Ave, Jackson, WY 83001" and the phone "(866) 912-8442", with a Google Maps link by coordinates. No embedded map (https://www.trailborn.com/jackson-hole/).
- Airport transport is vague: "Transportation to other destinations, including the airport, may be available upon request." No distance is given (https://www.trailborn.com/jackson-hole/faq/).
- There is a "Field Guide" for the local area (https://www.trailborn.com/jackson-hole/field-guide/).
### 10. Experiences and dining: score 8/10
- The Old Timer page has hours ("7:00-11:00am Daily" breakfast, "11:00am–3:00pm Daily" lunch, "5:00–9:00pm Daily" dinner), an on-page menu with prices ("Spiced French Toast" $17, "Steak Frites" $38) and an OpenTable button "Save Your Seat" (https://www.trailborn.com/jackson-hole/eat-drink/old-timer/).
- The site contradicts itself on breakfast: the FAQ says "Old Timer offers a breakfast from 6:30–11am daily", and the restaurant page says "7:00-11:00am Daily" (https://www.trailborn.com/jackson-hole/faq/ vs https://www.trailborn.com/jackson-hole/eat-drink/old-timer/).
- Spa page (https://www.trailborn.com/jackson-hole/ember-lily-spa/), an experiences calendar with deep links per activity (https://www.trailborn.com/jackson-hole/experiences/), and seasonal pages ("Holiday Happenings", "Winter Happenings").
### 11. Trust and proof: score 5/10
- "Trailborn in the News" press logos (Travel + Leisure, NYT, Condé Nast Traveler, Forbes, Sunset, Southern Living) and "Recent Awards" ("Boutique Hotelier’s Power List", "Gold Key Awards", "Top 24 Hotels in the South") (https://www.trailborn.com/).
- No guest reviews or star ratings on the home page, hotel page or rooms page (https://www.trailborn.com/jackson-hole/).
- Loyalty is barely visible: one line about Bonvoy points for groups (https://www.trailborn.com/gatherings/).
### 12. Policies: score 8/10
- The FAQ gives: "Check-in begins at 4 p.m., and checkout is at 11 a.m."; cancellation windows of 3, 7 or 14 days by season ("Cancellations within the windows below forfeit the entire stay."); "$65 pet cleaning fee per day"; a "$50" daily resort fee and what it covers (https://www.trailborn.com/jackson-hole/faq/).
- None of these appear on the rooms page (https://www.trailborn.com/jackson-hole/rooms/).
### 13. Groups and events: score 7/10
- Brand page with numbers: "38,252 sq ft" group space, "38+" event spaces, "657" guest rooms, "350" maximum guests, and capacity per property. Each property has an "Inquire Here" button (https://www.trailborn.com/gatherings/).
- The hotel weddings page lists venues with capacity and size, for example "Teton Meadow: max 500 guests, 12,063 sq ft". Enquiry forms are on external sites (app.monstercampaigns.com, tripleseat.com), not on the page (https://www.trailborn.com/jackson-hole/weddings/).
### 14. Visual design: score 8/10
- A tight system: cream `rgb(250, 246, 239)`, peach CTA `rgb(255, 199, 153)`, a condensed display serif with wide-tracked sans capitals, boxed header cells with hairline borders, and full-bleed nature video (https://www.trailborn.com/, `trailborn-home-desktop.png`).
### 15. Mobile: score 8/10
- Sticky phone header: Menu | phone | logo | "BOOK" in peach, as four equal-height tap cells about 66px tall. The hero also keeps a "BOOK NOW" pill (https://www.trailborn.com/, `trailborn-home-phone.png`, `trailborn-home-phone-scrolled.png`).
- On the hotel page, the location label sits above the name: "JACKSON HOLE, WY" above "Trailborn Jackson Hole" (https://www.trailborn.com/jackson-hole/, `trailborn-hotel-jackson-hole-phone.png`).
### 16. Brand story: score 7/10
- A clear promise: "The Official Hotel of the Great Outdoors™" and "Rediscover the beauty of America without having to rough it." The About page adds "Every Trailborn hotel and resort is one-of-a-kind and tells the story of its place." (https://www.trailborn.com/about/)
- The conservation programme backs the story with "$1" per direct booking (https://www.trailborn.com/keep-extraordinary/). No founders or history are named on the About page (https://www.trailborn.com/about/).

## Information matrix
1 Book/Reserve button in the desktop header: 2 ("BOOK NOW", top right) (https://www.trailborn.com/)
2 Book button stays visible on scroll (sticky): 2 (https://www.trailborn.com/, https://www.trailborn.com/jackson-hole/)
3 Book button in the phone header: 2 ("BOOK") (https://www.trailborn.com/)
4 Call/phone button in the phone header: 2 (phone icon, tel link) (https://www.trailborn.com/)
5 Search form: destination field: 1. A property-picker popup, not a field (https://www.trailborn.com/)
6 Search form: dates field: 1. Only inside the external engine (https://book.jackson-hole.trailborn.com/…)
7 Search form: guests/rooms field: 1. Only inside the external engine (https://book.jackson-hole.trailborn.com/…)
8 Form field labels sit above the box, not only as placeholder: 2 in the engine ("Guests", "Check-in", "Check-out") (https://book.jackson-hole.trailborn.com/…)
9 Top menu has 6 or fewer items: 1. Brand header has 6; hotel header has 9 (https://www.trailborn.com/, https://www.trailborn.com/jackson-hole/)
10 Menu labels are plain words (no slogans): 1. "Keep Extraordinary" and "Gatherings" are not plain (https://www.trailborn.com/)
11 Browse by trip type or theme: 0. Looked; there is only a destinations list (https://www.trailborn.com/)
12 Places grouped by region: 0. Looked; grouped only as owned vs "A Partner Property" (https://www.trailborn.com/)
13 Location label above place headlines or on cards: 2 (https://www.trailborn.com/, https://www.trailborn.com/jackson-hole/)
14 Cards follow location → name → sentence → action: 1. The location cards do (name as a logo); the booking popup uses name → location → actions (https://www.trailborn.com/)
15 Slideshow shows position or progress: 1. Swiper pagination dashes under "Browse our hotels & resorts"; no "1 / n" counter (https://www.trailborn.com/)
16 Room photos per room type: 2 (https://www.trailborn.com/jackson-hole/rooms/)
17 Room size shown: 0 (https://www.trailborn.com/jackson-hole/rooms/)
18 Bed type and occupancy shown per room: 2 (https://www.trailborn.com/jackson-hole/rooms/)
19 "From" price or member rate shown before the booking engine: 0 (https://www.trailborn.com/jackson-hole/rooms/)
20 Offers page with plain terms: 1. Discounts are stated; no dates or terms (https://www.trailborn.com/offers/)
21 Map or address on the hotel page: 2. Address plus a Google Maps link (https://www.trailborn.com/jackson-hole/)
22 Airport or transport directions: 1. "may be available upon request" (https://www.trailborn.com/jackson-hole/faq/)
23 Dining page per hotel with menus or hours: 2 (https://www.trailborn.com/jackson-hole/eat-drink/old-timer/)
24 Spa/wellness page: 2 (https://www.trailborn.com/jackson-hole/ember-lily-spa/)
25 Guest reviews or rating shown: 0 (https://www.trailborn.com/jackson-hole/)
26 Check-in and check-out times: 2 (https://www.trailborn.com/jackson-hole/faq/)
27 Cancellation policy findable before booking: 2 (in the FAQ) (https://www.trailborn.com/jackson-hole/faq/)
28 Weddings/meetings enquiry form: 1. An "Inquire Here" link to an external form (https://www.trailborn.com/jackson-hole/weddings/)
29 Brand story or history page: 2 (https://www.trailborn.com/about/)
30 Language or currency switch: 0. Looked; there is none, and the engine is fixed to `currency=USD` (https://www.trailborn.com/)

## Best at
- Phone header: Menu | Call | Logo | BOOK as four sticky cells, with Book in the accent colour (https://www.trailborn.com/)
- One accent colour reserved for booking: peach `rgb(255,199,153)` is used for every "Book Now" and almost nothing else (https://www.trailborn.com/)
- Restaurant pages with hours, a priced on-page menu and an OpenTable button (https://www.trailborn.com/jackson-hole/eat-drink/old-timer/)
- An events page with hard numbers: sq ft, capacities and room counts per property (https://www.trailborn.com/gatherings/, https://www.trailborn.com/jackson-hole/weddings/)
- FAQ with exact times, fees and cancellation windows (https://www.trailborn.com/jackson-hole/faq/)

## Copy for Sthenara
- **Boxed sticky phone header**: [Menu] [Call] [Logo] [BOOK in the accent colour]. Applies to every page on mobile (https://www.trailborn.com/)
- **Book button colour used only for booking**: one warm accent colour for "Book Now" in the header, over the hero and on room cards. Applies site-wide (https://www.trailborn.com/)
- **Room cards with bed type and occupancy, plus a deep link into the engine**: show "2 Queen Beds", "4 guests" and a photo set, with "Book Now" pre-selecting that room code. Add the room size, which Trailborn leaves out. Applies to the rooms page (https://www.trailborn.com/jackson-hole/rooms/)
- **Restaurant page pattern**: hours per meal, priced menu on the page, and one reservation button ("Save Your Seat"). Applies to dining pages (https://www.trailborn.com/jackson-hole/eat-drink/old-timer/)
- **Events page with numbers**: venue name, max guests, sq ft, then "Inquire Here". Applies to the weddings and meetings page (https://www.trailborn.com/jackson-hole/weddings/)

## Weak spots
- Vague menu labels: "Keep Extraordinary", "Gatherings", "Inquire & Explore". Sthenara should use plain words such as "Sustainability", "Events & Weddings" and "Call us" (https://www.trailborn.com/)
- No "from" prices, no room sizes and no guest reviews (https://www.trailborn.com/jackson-hole/rooms/)
- The offers page has no dates or terms, and promo codes are hidden in URLs (https://www.trailborn.com/offers/)
- Policies live only in the FAQ, not on the rooms or booking pages, and the breakfast hours contradict each other (https://www.trailborn.com/jackson-hole/faq/, https://www.trailborn.com/jackson-hole/eat-drink/old-timer/)
- Enquiry forms sit on third-party sites, and the Marriott Bonvoy link is nearly invisible (https://www.trailborn.com/gatherings/)
- On the brand home, Book opens a property list rather than a date search, which adds a step (https://www.trailborn.com/)

## Could not check
- The SynXis room list and rates: the engine page was still loading in the screenshot, and nothing was submitted.
- The content of the third-party enquiry forms (monstercampaigns.com, tripleseat.com).
- Other hotels' rooms and FAQ pages: only Jackson Hole was read in depth.
- The gallery page's slideshow counter (https://www.trailborn.com/jackson-hole/gallery/ was not opened).
