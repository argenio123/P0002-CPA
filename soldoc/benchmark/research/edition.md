# EDITION (https://www.editionhotels.com)

How it was read (1 Dec 2026, lighter depth: home, finder, offers, booking entry, one hotel page):
- **Brand site, live browser with screenshots.** Plain headless Chrome, normal user agent, no stealth, no proxy. On the first try both desktop and phone loads timed out at 60 s (the page never reached "DOMContentLoaded"). On a second try I waited for the first response only (not for the full load) and then 20-30 s: the site rendered (HTTP 200, about 4,900 characters of text). I then took screenshots with the DevTools capture call, because Playwright's own capture hung while waiting for web fonts. So the site did not refuse automated browsers in my runs. It is very slow to finish loading, and that alone can look like a block. Brand web fonts and icon fonts did not load in the headless captures, so the shots show fallback fonts and empty icon boxes. Judge the type from the logo and the live site, not from these shots.
- Live fetch (WebFetch and curl, HTTP 200) of the home, /destinations/, /special-offers/, /the-idea/ and /contact/ pages.
- **Hotel pages are not on editionhotels.com.** /london/, /new-york/ and /miami-beach/ each return "301 Moved Permanently" to marriott.com (for example https://www.marriott.com/en-us/hotels/loneb-the-london-edition/overview/). marriott.com refused me: WebFetch "403 Forbidden" with "Retry-After: 28800", curl 403, and headless Chrome 403 (shots/edition-hotel-london-BLOCKED403-*.png). I did not try to get around it. I read the **web.archive.org copy dated 20 Jul 2026** (http://web.archive.org/web/20260720095235/https://www.marriott.com/en-us/hotels/loneb-the-london-edition/overview/) as raw HTML.
- Screenshots: shots/edition-home-desktop.png, -desktop-scrolled.png, -phone.png, -phone-scrolled.png; shots/edition-finder-desktop.png and -phone.png; shots/edition-offers-desktop.png and -phone.png; shots/edition-booking-desktop.png and -phone.png (Reserve panel open).

What it is: Ian Schrager and Marriott's boutique luxury brand. The brand site is a thin WordPress shell: home, a region list, offers, the brand story and a Reserve panel. Every hotel link leaves for the shared marriott.com hotel template, and every booking leaves for marriott.com.

Owner's claims checked:
- "Not judged visually (blocks bots)": **corrected.** The brand site rendered in a normal headless browser once I stopped waiting for the full page load (see above). Only the marriott.com hotel pages answered 403 (https://www.marriott.com/en-us/hotels/loneb-the-london-edition/overview/).
- "May deserve a top-10 place": see the verdict at the end.
- Shared pattern "one main booking button always in the same place": **confirmed on desktop.** "RESERVE" sits top right and stays in the sticky black header after scrolling (shots/edition-home-desktop-scrolled.png, https://www.editionhotels.com/). **Partly on phone:** at load the phone header shows only "DESTINATIONS" and a hamburger, and "RESERVE" is a large button at the foot of the hero. After scrolling, a black "RESERVE" bar pins under the header (shots/edition-home-phone-scrolled.png).
- "Every form field labelled above the box": **corrected for EDITION.** The fields are placeholder-only: "Find a Location", "Arrival", "Departure", "Guests Per Room", "Rooms", "Rewards #", "Promotional Code". The only labels are visually hidden text (https://www.editionhotels.com/, shots/edition-booking-desktop.png).
- "Short top menu of 3-6 plain words": **confirmed, and shorter.** Two visible words, "DESTINATIONS" and "RESERVE", plus a hamburger. The hamburger holds 7 links: "The Idea", "Residences", "Shop", "Punch Room", "Offers", "Coming Soon", "Destinations" (https://www.editionhotels.com/).
- "Place cards: location, then name, then one sentence, then one action": **corrected.** EDITION has no hotel cards. Hotels are plain city-name text links grouped by region (https://www.editionhotels.com/destinations/).

## Evidence by dimension

### 1. First screen: score 6/10
- Desktop: a full-screen black video with the EDITION logotype, the region links "NORTH AMERICA", "EUROPE", "ASIA PACIFIC", "MIDDLE EAST & AFRICA", and a white "RESERVE" button at the bottom. The header has a hamburger, "DESTINATIONS" and "RESERVE". There is no sentence telling the visitor what EDITION is (https://www.editionhotels.com/, shots/edition-home-desktop.png).
- The first copy block sits below the fold: "EXTRAORDINARY STYLE & EXCEPTIONAL SERVICE … (the anti-hotel chain), representing a new generation of luxury." It has a typo: "social miliieu" (https://www.editionhotels.com/).
- A "NOW OPEN / THE CAPE TOWN EDITION / RESERVE" banner (https://www.editionhotels.com/).

### 2. Booking entry: score 6/10
- "RESERVE" in the header opens a full-screen panel with the fields "Find a Location", "Arrival", "Departure", "Guests Per Room" (1-6), "Rooms" (1-4), "Rewards #", "Promotional Code", "USE POINTS / CERTIFICATES", "MY DATES ARE FLEXIBLE" and a black "CHECK AVAILABILITY" button (shots/edition-booking-desktop.png and -phone.png, https://www.editionhotels.com/).
- The form posts to "https://www.marriott.com/reservation/availabilitySearch.mi" with target="_blank", so results open in a new tab on marriott.com (page HTML, https://www.editionhotels.com/).
- The button is sticky on desktop, and a pinned bar appears on phone after scrolling (see claims).

### 3. Form labels: score 3/10
- Every field is placeholder-only. "Departure" is even set as the field's value rather than as a placeholder. The labels exist only as screen-reader text, e.g. `<span class="visuallyhidden">Find a Location</span>` (https://www.editionhotels.com/).
- Error text: not checked (I did not submit).

### 4. Navigation: score 7/10
- Two visible items, "DESTINATIONS" and "RESERVE", plus a hamburger with 7 plain links (see claims). The words are plain. The hamburger hides "Offers" and "The Idea" (https://www.editionhotels.com/).

### 5. Labels and microcopy: score 6/10
- The action words are plain: "RESERVE", "CHECK AVAILABILITY", "Book Now" on every offer (https://www.editionhotels.com/special-offers/).
- Vague: "learn more" on the "Coming Soon" and "Special Offers" tiles (https://www.editionhotels.com/).
- The finder mixes a separate "NOW OPEN - COMING SOON" map list (Nashville, Scottsdale, Milan, Athens, Riyadh, Doha and others) with the bookable list, without marking which is which (https://www.editionhotels.com/destinations/).

### 6. Place cards: score 3/10
- No hotel cards. There are four region tiles ("North America", "Europe", "Asia Pacific", "Middle East & Africa"), each opening a list of city names such as "Miami Beach", "New York", "Lake Como", "Cape Town (Now Open)". The list has no photo, no sentence and no action per hotel (https://www.editionhotels.com/destinations/, shots/edition-finder-desktop.png).
- Restaurant cards on the home page show the name and city ("Berners Tavern, London") and a "RESTAURANT" tag, with a filter "All / RESTAURANT / BAR" (https://www.editionhotels.com/).

### 7. Rooms presentation: score 4/10
- Hotel page (archive, 20 Jul 2026): "173 individually designed guest rooms and suites, including 4 Premier Terrace rooms, 2 Terrace suites and a spectacular rooftop penthouse". The room carousel is filled by a script ("Author a room pool for which API response Exists" placeholder text in the copy), so I could not see per-room sizes or beds (https://www.marriott.com/en-us/hotels/loneb-the-london-edition/overview/, archive).

### 8. Rates and offers: score 4/10
- 4 offers: "ADVANCE PURCHASE" ("save up to 25% off your stay when you book 15 days or more in advance"), "GO AHEAD, STAY AWHILE" ("Stay 3 nights or more and up to 33% of your total stay is on us"), "BED AND BREAKFAST", "FAMILY STYLE". There are no prices, no travel dates and no cancellation terms, only a hotel dropdown and "Book Now" (https://www.editionhotels.com/special-offers/).
- The hotel page shows a Marriott banner, "Earn 3 Free Nights + 50,000 Bonus Points" (archive, https://www.marriott.com/en-us/hotels/loneb-the-london-edition/overview/).

### 9. Location and getting there: score 8/10 (marriott.com template)
- "10 Berners Street, London, England, United Kingdom, W1T 3NP", "Tel: +44 207-7810000", "VIEW MAP" (archive, https://www.marriott.com/en-us/hotels/loneb-the-london-edition/overview/).
- Airports with distances and costs: "Heathrow Airport Distance from Property: 25.6 KM", "This hotel does not provide shuttle service", "Private Chauffeur … £190.00 - One-way", Gatwick "53.0 KM" "£250.00". Nearby stations: "Tottenham Court Road station", "Oxford Circus station" (same page).

### 10. Experiences and dining: score 7/10
- The home page has a "DINING & ENTERTAINMENT" carousel of 11 venues with a RESTAURANT/BAR filter (https://www.editionhotels.com/).
- The hotel page names "Berners Tavern" ("Michelin-starred chef Jason Atherton"), "Punch Room" and "Lobby Bar", each with "Explore". Opening hours are vague ("open daily from morning coffees to evening cocktails") (archive, https://www.marriott.com/en-us/hotels/loneb-the-london-edition/overview/).
- The brand site has its own "Punch Room" page in the hamburger menu (https://www.editionhotels.com/punch-room/). I did not read it.

### 11. Trust and proof: score 7/10
- Home: "THE WORLD'S HOTTEST HOTEL BRAND - Forbes" (https://www.editionhotels.com/).
- The Idea page quotes press: "Defining the Decade" (Metro UK), "Consummate Service" (Sunday Telegraph), "Once Again Upping the Game" (Wallpaper) (https://www.editionhotels.com/the-idea/).
- Hotel page: an awards list by year, e.g. "U.S. News & World Report 2026 Best Hotels in Europe", "Forbes Travel Guide Four-Star Rating", "AA Five Star Hotel". A "Ratings & Reviews" block is present, but its score loads by script and is not in the archive copy (https://www.marriott.com/en-us/hotels/loneb-the-london-edition/overview/, archive).

### 12. Policies: score 7/10
- "Check-in: 3:00 pm", "Check-out: 12:00 pm", "Minimum Age to Check In: 18", "Pets Not Allowed", off-site parking "NCP Soho Brewer Street 0.4 KM", all repeated in an FAQ (archive, https://www.marriott.com/en-us/hotels/loneb-the-london-edition/overview/).
- Cancellation: not checked.

### 13. Groups and events: score 5/10
- The hotel page has a "Meetings & Events" tab and the copy "film premieres and product launches to board meetings" (archive, same page).
- The brand Contact page lists "EVENTS" / "GROUPS & EVENTS" phone numbers and emails per hotel, but has no enquiry form and does not mention weddings (https://www.editionhotels.com/contact/).

### 14. Visual design: score 8/10
- A strong black-and-white identity: a Didone logotype, full-bleed video, a black sticky header with a centred logo, and a large serif "SPECIAL OFFERS" heading over generous white space (shots/edition-home-desktop-scrolled.png, shots/edition-offers-desktop.png).
- Polish gaps: a jQuery/IE-era build that ships a "You are using an outdated browser" notice in the page, and the "miliieu" typo (https://www.editionhotels.com/). Hotel pages fall back to the generic Marriott look (archive hotel page).

### 15. Mobile: score 6/10
- Phone header: "DESTINATIONS" and a hamburger only. No book or call button at load. A large "RESERVE" button sits in the hero, and a pinned black "RESERVE" bar appears after scrolling (shots/edition-home-phone.png and -phone-scrolled.png, https://www.editionhotels.com/).
- The booking panel goes full screen with 2-column fields and a full-width "CHECK AVAILABILITY" button (shots/edition-booking-phone.png).

### 16. Brand story: score 7/10
- "The Idea": "Envisioned by Ian Schrager and Marriott International", "Hotels that don't act like hotels", "infuse emotion into a check-in/check-out world" (https://www.editionhotels.com/the-idea/).

## Information matrix
1 Book/Reserve button in desktop header: 2 (https://www.editionhotels.com/ "RESERVE" top right)
2 Book button sticky: 2 (same; visible in the header after scrolling, shots/edition-home-desktop-scrolled.png)
3 Book button in phone header: 1 (not at load; pinned "RESERVE" bar under the header after scrolling, shots/edition-home-phone-scrolled.png)
4 Call button in phone header: 0 (https://www.editionhotels.com/, shots/edition-home-phone.png)
5 Destination field: 2 ("Find a Location", https://www.editionhotels.com/)
6 Dates field: 2 ("Arrival" / "Departure")
7 Guests/rooms field: 2 ("Guests Per Room", "Rooms")
8 Labels above the box, not placeholder only: 0 (placeholder-only, https://www.editionhotels.com/)
9 Top menu 6 or fewer: 2 (2 visible items; hamburger holds 7, https://www.editionhotels.com/)
10 Plain menu words: 2 (same)
11 Browse by trip type: 0 (looked at home and destinations, https://www.editionhotels.com/destinations/)
12 Places grouped by region: 2 (https://www.editionhotels.com/destinations/)
13 Location label on cards: 1 (restaurant cards only, "Berners Tavern, London", https://www.editionhotels.com/)
14 Cards follow location, name, sentence, action: 0 (no hotel cards, https://www.editionhotels.com/destinations/)
15 Slideshow shows position: 1 (hotel page gallery "01 / 07" on the marriott.com template, archive; the brand home carousel has arrows only)
16 Room photos per room type: null (room carousel filled by script, not in the archive)
17 Room size: null
18 Bed type and occupancy: null
19 "From" price before booking engine: 0 (offers and home show no prices, https://www.editionhotels.com/special-offers/)
20 Offers page with plain terms: 1 (percentages, but no dates or cancellation terms, same URL)
21 Map or address on hotel page: 2 (archive, https://www.marriott.com/en-us/hotels/loneb-the-london-edition/overview/)
22 Airport/transport directions: 2 (same, distances and chauffeur prices)
23 Dining page per hotel with menus or hours: 1 (venues listed; hours vague, same)
24 Spa/wellness page: null (not checked; the London page shows a gym only)
25 Guest reviews or rating shown: 1 (block present; score not in the archive copy)
26 Check-in/out times: 2 ("Check-in: 3:00 pm", "Check-out: 12:00 pm", same)
27 Cancellation policy before booking: null
28 Weddings/meetings enquiry form: 1 (Meetings & Events tab; Contact page lists events emails, no form, https://www.editionhotels.com/contact/)
29 Brand story page: 2 (https://www.editionhotels.com/the-idea/)
30 Language switch: 2 ("English", "日本語", "Spanish", "中文", https://www.editionhotels.com/)

## Best at
- The shortest menu in the set: "DESTINATIONS" and "RESERVE", with everything else behind a hamburger (https://www.editionhotels.com/).
- One clear booking word in one place that stays visible ("RESERVE", sticky header on desktop, pinned bar on phone) (https://www.editionhotels.com/).
- A focused full-screen booking panel: one column, one black action, nothing else on screen (shots/edition-booking-desktop.png).
- A confident monochrome identity carried by the logotype, video and white space (https://www.editionhotels.com/special-offers/).

## Copy for Sthenara
- **Two-word header**: the destination list on the left and one booking word on the right, with the rest in a menu. Applies to the global header (https://www.editionhotels.com/).
- **Booking as a full-screen overlay** with a single submit button, opened from the header. Applies to the booking entry on every page. Sthenara should add visible labels above each box, which EDITION lacks (https://www.editionhotels.com/).
- **Pinned book bar on phone after the first scroll**. Applies to the mobile header (shots/edition-home-phone-scrolled.png, https://www.editionhotels.com/).
- **Venue carousel with a type filter** ("All / RESTAURANT / BAR"). Applies to a dining or experiences section (https://www.editionhotels.com/).
- **Getting-there block with real numbers** (airport distance in km, a transfer price, "does not provide shuttle service"). Applies to the hotel page location section (archive, https://www.marriott.com/en-us/hotels/loneb-the-london-edition/overview/).

## Weak spots
- Placeholder-only form fields, plus "Departure" stored as the field's value (https://www.editionhotels.com/).
- No hotel cards: a region list of bare city names, mixed with a separate coming-soon list (https://www.editionhotels.com/destinations/).
- Offers without prices, dates or terms (https://www.editionhotels.com/special-offers/).
- The brand experience stops at the hotel link: hotel pages and booking jump to the generic marriott.com template in a new tab (301 redirects from https://www.editionhotels.com/london/).
- Very slow page load (DOMContentLoaded did not arrive within 60 s in two headless runs), an outdated-browser notice in the page, and a copy typo (https://www.editionhotels.com/).

## Could not check
- The live marriott.com hotel pages (403); I used the 20 Jul 2026 archive instead. Rooms page, room sizes, beds, spa and cancellation policy not checked.
- Error text in the booking form (not submitted).
- Brand fonts as a visitor sees them: web fonts did not load in the headless captures.
- The review score on the hotel page (loads by script).

Top-10 verdict: **Borderline, and I would not add it.** On design and layout alone, EDITION has the strongest identity of the four brands I read, the plainest menu ("DESTINATIONS" / "RESERVE") and a booking button that stays in one place on desktop and phone. Those are the owner's first and third shared patterns. It fails the other two: the fields are placeholder-only, and there are no place cards (a bare city list). Its hotel pages are the generic marriott.com template, not EDITION pages. For "design, layout and labels", The Luxury Collection has the better claim to the one open slot (see luxury-collection.md), because it passes all four shared patterns. If the owner wants a pure visual-identity reference, EDITION could take #10 from Marriott Vacation Clubs instead, cited for the header, booking button and tone only. I did not review Marriott Vacation Clubs myself. That comparison rests on the owner's ranking of it as #10.
