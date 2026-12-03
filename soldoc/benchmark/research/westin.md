# Westin (https://www.marriott.com/brands/westin.mi)

How it was read (1 Dec 2026):
- Brand home: live fetch (WebFetch) plus headless Chrome screenshots at 1440 and 390 wide. https://westin.marriott.com redirects with a 301 to https://www.marriott.com/brands/westin.mi, which is the URL read. https://www.marriott.com/en-us/brands/westin returned 404.
- Brand subpages: live fetch of /brands/westin/locations.mi (plus a desktop screenshot) and /brands/westin/experiences.mi.
- Hotel page, The Westin St. Francis San Francisco on Union Square (code SFOUW), only partly read. The main hotel template URL https://www.marriott.com/en-us/hotels/sfouw-the-westin-st-francis-san-francisco-on-union-square/overview/ returned 403 "Access Denied" to WebFetch and to headless Chrome (screenshot: shots/westin-hotel-desktop-access-denied.png). The same 403 came back for /hotels/travel/sfouw-..., /hotels/fact-sheet/travel/sfouw-..., /hotels/maps/travel/sfouw-... and for the Costa Navarino overview (klxwi). Two hotel subpages did load by live fetch: the rooms page https://www.marriott.com/hotels/hotel-rooms/sfouw-the-westin-st-francis-san-francisco-on-union-square/ and the dining page https://www.marriott.com/hotels/hotel-information/restaurant/sfouw-the-westin-st-francis-san-francisco-on-union-square/. The tools here could not reach web.archive.org. No screenshots exist of any hotel page.
- Offers: live fetch of https://www.marriott.com/travel-deals.mi.

Screenshots: shots/westin-home-desktop.png, westin-home-desktop-scrolled.png, westin-home-desktop-full.png, westin-home-phone.png, westin-home-phone-scrolled.png, westin-locations-desktop.png.

What it is: Westin is Marriott's wellness-positioned full-service brand. Its site is a brand page inside the shared marriott.com brand template, with hotel pages in the shared marriott.com hotel template.

Owner's claims checked:
- "Westin (best of the shared marriott.com template)": I could not check the ranking. I compared only the brand home of Sheraton, Le Méridien and Delta, by text (see the last section). Visually, Westin's home is clean and complete for the template.
- Main photo with a location tag: **confirmed.** The hero photo has a pin tag at top right, "The Westin Resort, Costa Navarino", which links to that hotel's overview (https://www.marriott.com/brands/westin.mi; shots/westin-home-desktop.png). The locations page uses the same pattern with "The Westin Singapore" (https://www.marriott.com/brands/westin/locations.mi).
- Booking bar: **confirmed, with a correction.** A white bar sits directly under the hero with "DESTINATION" (placeholder "Where can we take you?"), "1 NIGHT" (prefilled "Tue, Dec 1 - Wed, Dec 2") and "FIND HOTELS". No rooms/guests field is visible on the first screen, although the page text includes "Rooms & Guests", "Special Rates" and "Use Points/Awards". On phone the bar shows only "DESTINATION" ("Where next?") and "DATES" ("Add dates"), with no button in the first screen (https://www.marriott.com/brands/westin.mi).
- Photo cards: **confirmed.** "Featured Hotels & Resorts" is a 3-up carousel. Each card is a full photo with a caps location label, then the hotel name, then an arrow icon, e.g. "GEORGIA, UNITED STATES" / "The Westin Atlanta Gwinnett" (https://www.marriott.com/brands/westin.mi).
- Benefits named in two words: **confirmed.** The exact set under "Wellness Built into Your Stay" is "Sleep Well", "Eat Well" and "Move Well", three items (https://www.marriott.com/brands/westin.mi). The same pattern also gives the hero "Travel Well" and the section "Stay Well at Westin". The Experiences page repeats the three as tabs: "SLEEP WELL", "EAT WELL", "MOVE WELL" (https://www.marriott.com/brands/westin/experiences.mi).
- Shared pattern "one main booking button always in the same place": **corrected for Westin.** The only book action is "FIND HOTELS" in the bar under the hero. It is not in the header and does not stay visible on scroll: the header stays, but it holds only menu and sign-in (shots/westin-home-desktop-scrolled.png).
- Shared pattern "every form field labelled above the box": **confirmed.** "DESTINATION" and "1 NIGHT"/"DATES" sit above their inputs, and placeholders are separate (https://www.marriott.com/brands/westin.mi).
- Shared pattern "short top menu of 3-6 plain words": **confirmed.** The menu is "Locations", "Experiences", "Store", plus Help and language icons and "Sign In or Join" (https://www.marriott.com/brands/westin.mi).
- Shared pattern "place cards: location, then name, then one sentence, then one action": **partly.** The cards show location, then name, then an arrow icon. There is no sentence and no text action (https://www.marriott.com/brands/westin.mi).

## Evidence by dimension

### 1. First screen: score 7/10
- At 1440 wide the first screen holds a full-width photo, a serif headline "Travel Well", the subline "Explore hotels designed with your well-being in mind.", the location tag "The Westin Resort, Costa Navarino" and the booking bar, all above the fold (https://www.marriott.com/brands/westin.mi; shots/westin-home-desktop.png).
- On phone the photo, headline and the bar's two fields fit in the first screen, but the search button does not (shots/westin-home-phone.png).

### 2. Booking entry: score 6/10
- The bar has "DESTINATION", "1 NIGHT" (dates prefilled with tonight) and the button "FIND HOTELS", 364x52 px at desktop (https://www.marriott.com/brands/westin.mi).
- No Book/Reserve button in the header. The bar does not stick on scroll; the sticky header holds "Locations", "Experiences", "Store" and "Sign In or Join" (shots/westin-home-desktop-scrolled.png).
- "Rooms & Guests", "Special Rates" and "Use Points/Awards" appear in the page text but are not visible in the first-screen bar (https://www.marriott.com/brands/westin.mi).
- The hotel rooms page widget lists "Rooms & Guests", "Maximum 8 guests per room", "(Max: 3 Rooms/person)", "AGE OF CHILDREN (REQUIRED)", "Special Rates", "Lowest Regular Rate", "View Rates" and "Find a Room" (https://www.marriott.com/hotels/hotel-rooms/sfouw-the-westin-st-francis-san-francisco-on-union-square/).

### 3. Form labels: score 7/10
- Small caps labels sit above each box: "DESTINATION" over the placeholder "Where can we take you?", and "1 NIGHT" over the date value. On phone the labels are "DESTINATION" / "Where next?" and "DATES" / "Add dates" (https://www.marriott.com/brands/westin.mi).
- The phone label "DATES" becomes "1 NIGHT" on desktop. The night count stands in for the field name.
- Error text was not checked. I did not submit the form.

### 4. Navigation: score 8/10
- Desktop: "Locations", "Experiences", "Store", plus icon buttons for Help and language, the "MARRIOTT BONVOY" logo and "Sign In or Join" (https://www.marriott.com/brands/westin.mi).
- Phone: a hamburger ("Open menu"), the logo, the Marriott Bonvoy logo and an account icon (shots/westin-home-phone.png).

### 5. Labels and microcopy: score 7/10
- The two-word benefits are clear and parallel: "Sleep Well", "Eat Well", "Move Well", each with one sentence, e.g. "Recharge with restorative spaces and sleep-enhancing comforts." (https://www.marriott.com/brands/westin.mi)
- Some buttons are vague: "EXPLORE MORE" (it goes to Experiences) and "VIEW ALL" (it goes to Locations) (https://www.marriott.com/brands/westin.mi).
- A card label is misspelled: "The Westin Sao Paolo", while its link slug says "the-westin-sao-paulo" (https://www.marriott.com/brands/westin.mi).
- The loyalty earn rate is specific: "Earn 10 points per $1 USD spent and 1 Elite Night Credit for every 1 night stayed at Westin Hotels." (https://www.marriott.com/brands/westin.mi)

### 6. Place cards: score 5/10
- Home cards follow location label, then hotel name, then an arrow icon, with no sentence: "JAPAN" / "The Westin Yokohama". They sit in a carousel with dots and no position count (https://www.marriott.com/brands/westin.mi).
- The finder "Where Would You Like To Go?" shows a region selector ("Asia" was visible, with per-region counts "12", "18", "13", "9", "11"), filters "Locations", "Activities", "Amenities" and "Property Type", a "Map" / "List" toggle and "71 properties" (https://www.marriott.com/brands/westin/locations.mi).
- The finder also has "Explore Our Global Destinations" cards with a location label and name only: "LONDON" / "The Westin London City" (https://www.marriott.com/brands/westin/locations.mi).

### 7. Rooms presentation: score 5/10 (St. Francis rooms page only)
- Rooms are grouped as "Accommodations", "Newly Renovated Luxury Suites" (Bayview, Bridgeview, Windsor, Pacific, Union Square, Golden Gate), then "Chairman's Suite", "State Suite" and "MacArthur Suite" (https://www.marriott.com/hotels/hotel-rooms/sfouw-the-westin-st-francis-san-francisco-on-union-square/).
- Sizes appear only for some suites: Bayview "800 sq ft", Windsor "1,900 sq ft", Chairman's and State "750 sq ft". Standard rooms have no size, and the page notes "all room sizes are approximate" (same URL).
- The bed is given only as the "Westin Heavenly® Bed". Views are listed per suite, e.g. Bridgeview "Alcatraz, Golden Gate Bridge, North Bay, East Bay". The page also offers "Take an Immersive 3D Tour" (same URL).
- Accessibility: "No Accessible Rooms Available at this Hotel" (same URL, as fetched).

### 8. Rates and offers: score 5/10
- The rooms page shows no prices, only a banner "Save Now with a Marriott Bonvoy Member Rate" and the rate picker ("Lowest Regular Rate", "Senior Discount", "AAA/CAA", "Government & Military") (https://www.marriott.com/hotels/hotel-rooms/sfouw-the-westin-st-francis-san-francisco-on-union-square/).
- The brand home mentions "exclusive member rates and offers" with "JOIN NOW", and gives no prices (https://www.marriott.com/brands/westin.mi).
- The shared offers page "Marriott Hotel Deals & Special Offers" groups deals by destination (United States, Europe, Caribbean, Asia...) with a "Find Offers" search. Terms appear only on each offer's own page, as its FAQ says (https://www.marriott.com/travel-deals.mi).

### 9. Location and getting there: score 5/10
- The hotel rooms page shows the address "335 Powell Street", "San Francisco, California, USA, 94102", the phone "+1 415-397-7000" and a "VIEW MAP" link to Google Maps (https://www.marriott.com/hotels/hotel-rooms/sfouw-the-westin-st-francis-san-francisco-on-union-square/).
- I could not check airport or transport directions: the overview and maps pages returned 403.

### 10. Experiences and dining: score 7/10
- The Experiences page has three tabs (SLEEP WELL, EAT WELL, MOVE WELL). Each tab has three named cards, such as "THE WESTIN HEAVENLY BED", "EAT WELL MENU FOR KIDS" and "RUN CONCIERGE". The page also has "Heavenly Spa By Westin™" and "Wellness for the Whole Family" lists (https://www.marriott.com/brands/westin/experiences.mi).
- The hotel dining page lists venues with hours, e.g. Bourbon Steak "Mon–Thu and Sun, 5:00–9:00 PM", Café Rito "Everyday, 6:00 AM–9:00 PM". Only Café Rito has a "Menu" PDF. Booking goes through SevenRooms links (https://www.marriott.com/hotels/hotel-information/restaurant/sfouw-the-westin-st-francis-san-francisco-on-union-square/).

### 11. Trust and proof: score 5/10
- Loyalty is prominent: "Travel Better with Marriott Bonvoy" with tabs "PLAN YOUR STAY" / "TRAVEL SEAMLESSLY" / "ENJOY REWARDS" (https://www.marriott.com/brands/westin.mi).
- The hotel page has a "Ratings & Reviews" link, but the fetched text shows no star rating and no review count (https://www.marriott.com/hotels/hotel-rooms/sfouw-the-westin-st-francis-san-francisco-on-union-square/).
- No awards or press appear on the brand page (https://www.marriott.com/brands/westin.mi).

### 12. Policies: score 3/10 (low confidence; the main hotel page was blocked)
- The rooms page has no check-in/out times, pet policy or parking policy, as fetched. The only pet mention is the image alt text "Heavenly Dog Beds, Bowls, and Mats" (https://www.marriott.com/hotels/hotel-rooms/sfouw-the-westin-st-francis-san-francisco-on-union-square/).
- The overview page, where marriott.com normally puts policies, returned 403, so this score may be too low.

### 13. Groups and events: score 5/10
- The hotel sub-nav includes "Events" and "Weddings". The rooms page has "Stay Together" / "Book a Room Block" and a "Contact Us to Get Started" button (https://www.marriott.com/hotels/hotel-rooms/sfouw-the-westin-st-francis-san-francisco-on-union-square/).
- The shared Marriott events hub has "Ready to Begin Planning?" with a "Get Started" button, and Westin's card there reads "Wellness Meets Business" (https://www.marriott.com/event-reservations/hotelQuickView.mi?propertyId=SFOUW, which served the "Meeting Planning" page).
- I did not reach the hotel's own events or weddings enquiry form.

### 14. Visual design: score 8/10
- A serif display face (FreightDispPro, 40px for the H1) is paired with Swiss-721 sans body text, on a slate-grey header, white space and rounded image cards (https://www.marriott.com/brands/westin.mi; shots/westin-home-desktop-full.png).
- Imagery is calm and nature-led, and the page runs on a consistent grid.

### 15. Mobile: score 6/10
- The phone header holds the hamburger, logo, Bonvoy logo and account icon. There is no Book or Call button. The header stays on scroll (shots/westin-home-phone.png, westin-home-phone-scrolled.png).
- The booking bar collapses to two fields, Destination and Dates. Phone buttons are large, e.g. "EXPLORE MORE" and "JOIN NOW" pills (https://www.marriott.com/brands/westin.mi).

### 16. Brand story: score 6/10
- The wellness promise is clear and repeated: "Discover a place where your well-being is our top priority.", the three "Well" pillars, and "Spaces Inspired By Nature" on biophilic design (https://www.marriott.com/brands/westin.mi).
- There is no brand history or about page. The Experiences page "contains no brand story or history" (https://www.marriott.com/brands/westin/experiences.mi).

## Information matrix
1 Book/Reserve button in the desktop header: 0 (https://www.marriott.com/brands/westin.mi; the header has only Locations/Experiences/Store/Help/language/Sign In)
2 Book button stays visible on scroll: 0 (https://www.marriott.com/brands/westin.mi; shots/westin-home-desktop-scrolled.png; the header sticks, the booking bar does not)
3 Book button in the phone header: 0 (https://www.marriott.com/brands/westin.mi; shots/westin-home-phone.png)
4 Call/phone button in the phone header: 0 (https://www.marriott.com/brands/westin.mi; shots/westin-home-phone.png)
5 Search form, destination field: 2 (https://www.marriott.com/brands/westin.mi)
6 Search form, dates field: 2 (https://www.marriott.com/brands/westin.mi)
7 Search form, guests/rooms field: 1 (https://www.marriott.com/brands/westin.mi: not visible in the first-screen bar, only in page text. The hotel widget shows "Rooms & Guests" at https://www.marriott.com/hotels/hotel-rooms/sfouw-the-westin-st-francis-san-francisco-on-union-square/)
8 Form labels above the box: 2 (https://www.marriott.com/brands/westin.mi)
9 Top menu has 6 or fewer items: 2 (https://www.marriott.com/brands/westin.mi; 3 text items)
10 Menu labels are plain words: 2 (https://www.marriott.com/brands/westin.mi)
11 Browse by trip type or theme: 1 (https://www.marriott.com/brands/westin/locations.mi has filters "Activities"/"Amenities"/"Property Type"; https://www.marriott.com/brands/westin/experiences.mi has spa and family hotel lists)
12 Places grouped by region: 1 (https://www.marriott.com/brands/westin/locations.mi: region selector seen ("Asia" with counts), but I did not open the full list)
13 Location label above place headlines or on cards: 2 (https://www.marriott.com/brands/westin.mi; "GEORGIA, UNITED STATES" above the name)
14 Cards follow location, name, sentence, action: 1 (https://www.marriott.com/brands/westin.mi; no sentence, icon-only action)
15 Slideshow shows position or progress: 1 (https://www.marriott.com/brands/westin.mi; dots and "Previous"/"Next", no "1 / N")
16 Room photos per room type: 1 (https://www.marriott.com/hotels/hotel-rooms/sfouw-the-westin-st-francis-san-francisco-on-union-square/; images present, "several images are placeholders" as fetched)
17 Room size shown: 1 (same URL; only some suites, e.g. "800 sq ft")
18 Bed type and occupancy per room: 1 (same URL; only "Westin Heavenly® Bed" and "Maximum 8 guests per room")
19 "From" price or member rate before the booking engine: 1 (same URL; "Save Now with a Marriott Bonvoy Member Rate", no figure)
20 Offers page with plain terms: 1 (https://www.marriott.com/travel-deals.mi; terms only on each offer's page)
21 Map or address on the hotel page: 2 (https://www.marriott.com/hotels/hotel-rooms/sfouw-the-westin-st-francis-san-francisco-on-union-square/; address and "VIEW MAP")
22 Airport or transport directions: null (the overview and maps pages returned 403)
23 Dining page per hotel with menus or hours: 2 (https://www.marriott.com/hotels/hotel-information/restaurant/sfouw-the-westin-st-francis-san-francisco-on-union-square/)
24 Spa/wellness page: 2 (https://www.marriott.com/brands/westin/experiences.mi; the hotel sub-nav also has "Wellness")
25 Guest reviews or rating shown: 1 (https://www.marriott.com/hotels/hotel-rooms/sfouw-the-westin-st-francis-san-francisco-on-union-square/; "Ratings & Reviews" link, no count)
26 Check-in and check-out times: null (not on the rooms page; the overview page was blocked)
27 Cancellation policy findable before booking: null (blocked)
28 Weddings/meetings enquiry form: 1 (https://www.marriott.com/event-reservations/hotelQuickView.mi?propertyId=SFOUW; "Get Started" planning flow. The hotel's own form was not seen)
29 Brand story or history page: 1 (https://www.marriott.com/brands/westin/experiences.mi; wellness story, no history)
30 Language or currency switch: 2 (https://www.marriott.com/brands/westin.mi; language list by region, about 29 entries; currency not seen)

## Best at
- Two-word benefit labels that name the brand promise: "Sleep Well", "Eat Well", "Move Well", each with one plain sentence (https://www.marriott.com/brands/westin.mi).
- A location tag on the hero photo that tells you which hotel you are looking at and links to it: "The Westin Resort, Costa Navarino" (https://www.marriott.com/brands/westin.mi).
- A labelled, uncluttered search bar directly under the hero ("DESTINATION" / "1 NIGHT" / "FIND HOTELS") (https://www.marriott.com/brands/westin.mi).
- A finder with region counts, theme filters and a "Map" / "List" toggle, showing "71 properties" (https://www.marriott.com/brands/westin/locations.mi).
- Dining hours per venue, with a reservation link for each (https://www.marriott.com/hotels/hotel-information/restaurant/sfouw-the-westin-st-francis-san-francisco-on-union-square/).

## Copy for Sthenara
- **Hero location tag.** Put a small pin label on the main photo naming the property and place, linked to that page. Use it on the home page and on every destination page hero (https://www.marriott.com/brands/westin.mi).
- **Two-word benefit trio.** Name 3 benefits with one parallel verb pattern, give each one sentence, and repeat them as tabs on the experiences page. Use it on the home "why stay" block and the experiences page (https://www.marriott.com/brands/westin.mi; https://www.marriott.com/brands/westin/experiences.mi).
- **Labelled search bar under the hero.** Small caps labels above the inputs, a friendly placeholder ("Where can we take you?"), dates prefilled, and one wide button. Use it on the home page and hotel page heroes (https://www.marriott.com/brands/westin.mi).
- **Dining list with hours and one reservation link per venue.** Use it on the hotel dining page (https://www.marriott.com/hotels/hotel-information/restaurant/sfouw-the-westin-st-francis-san-francisco-on-union-square/).
- **Finder with counts and a map/list toggle.** Use it on a destinations page once there is more than one property (https://www.marriott.com/brands/westin/locations.mi).

## Weak spots
- No book button in the header and nothing sticky, so the only booking entry scrolls away. On phone the search button is below the first screen (https://www.marriott.com/brands/westin.mi).
- The guests/rooms field is hidden from the first-screen bar (https://www.marriott.com/brands/westin.mi).
- Place cards have no sentence and no text action, only an arrow, and the carousel shows dots instead of a position count (https://www.marriott.com/brands/westin.mi).
- Room sizes are missing for standard rooms, bed types are generic, and no prices appear before the booking engine (https://www.marriott.com/hotels/hotel-rooms/sfouw-the-westin-st-francis-san-francisco-on-union-square/).
- A misspelled card name, "The Westin Sao Paolo" (https://www.marriott.com/brands/westin.mi).
- There is no brand history page (https://www.marriott.com/brands/westin/experiences.mi).

## Westin hotel page (shared marriott.com hotel template): what could be recorded
- **Overview page** (https://www.marriott.com/en-us/hotels/sfouw-the-westin-st-francis-san-francisco-on-union-square/overview/): blocked, 403 "Access Denied" to both fetch and headless Chrome. Its section order, gallery counter, rates display, policies block and map could not be checked.
- **Rooms page** (https://www.marriott.com/hotels/hotel-rooms/sfouw-the-westin-st-francis-san-francisco-on-union-square/), live fetch, text only. This URL may be served by an older Marriott hotel-website layout rather than the newer /en-us/hotels/.../overview template.
  - Global nav: "Find & Reserve", "Special Offers", "Meetings & Events", "Vacations", "Our Brands", "Our Credit Cards", "About Marriott Bonvoy", "Careers at Marriott".
  - Hotel sub-nav: "Overview", "Accommodations", "Suites", "Club Lounge", "Dining", "Wellness", "Holidays", "Events", "Weddings", "Gallery".
  - Section order: hotel name, then H1 "Relax in our Hotel Suites in San Francisco", then "Accommodations" / "Newly Renovated Suites", "Empower Your Well-Being", "Newly Renovated Luxury Suites: Discover the Difference!" (six suites), "Chairman's Suite", "State Suite", "MacArthur Suite", "Frequently Asked Questions", "Take an Immersive 3D Tour", "Save Now with a Marriott Bonvoy Member Rate", "Elevate Your Stay" / "Club", "Stay Together" / "Book a Room Block", "Frequently Asked Questions", then a footer block with the hotel name.
  - Rooms presentation: named suites with a view list each, some sizes in sq ft, and the Heavenly Bed. No per-room price.
  - Rates display: no figures, only a member-rate banner and a rate-type picker ("Lowest Regular Rate" and others), with "View Rates" / "Find a Room".
  - Policies: none found on this page.
  - Map: address plus "VIEW MAP" (Google Maps) and a second "VIEW MAP" (Baidu Maps).
- **Dining page** (https://www.marriott.com/hotels/hotel-information/restaurant/sfouw-the-westin-st-francis-san-francisco-on-union-square/): intro, then "Eat Well and Drink Well", restaurant features with photo carousels and "Learn More", "At This Hotel" venue list with hours, "Offers & Packages", chef bios, "More Nearby Options", then FAQ.

## The shared marriott.com template
The brands below were confirmed by live fetch of their brand home pages on 1 Dec 2026, text only, no screenshots. Each shares the Westin home's structure: a hero headline (with a location tag on some), the same booking bar ("Destination", "Dates", "1 night", "Rooms & Guests", "Special Rates", "Use Points/Awards" and a find button), location-label-plus-name featured hotel cards, and the closing "Your Lifelong Travel Partner for Every Journey" brand grid.
- **Sheraton** (https://www.marriott.com/brands/sheraton.mi):
  - Menu: "DESTINATIONS", "ABOUT", "LOUNGE", "MEETINGS AND EVENTS", "STORE".
  - Hero "The World's Gathering Place" with location tag "Sheraton Phoenix Downtown"; button "FIND HOTELS".
  - Cards such as "Massachusetts" / "Sheraton Boston Hotel".
- **Le Méridien** (https://www.marriott.com/brands/le-meridien.mi):
  - Menu: "DESTINATIONS", "EXPERIENCES", "BOUTIQUE".
  - Hero "TRAVEL INSPIRED BY CULTURE & STYLE." with no location tag; button "FIND HOTELS".
  - Cards such as "AUSTRALIA" / "LE MERIDIEN MELBOURNE".
- **Delta Hotels** (https://www.marriott.com/brands/delta-hotels.mi):
  - Menu: "Locations".
  - Hero "Simple Made Perfect®" with no location tag; button "Find Hotels".
  - Cards such as "Turkey" / "Delta Hotels Istanbul Karakoy".
- **Tribute Portfolio, at the hotel level only**: its own brand site (https://tribute-portfolio.marriott.com/) is a separate older template, but each "Learn More" goes to a marriott.com hotel page, e.g. https://www.marriott.com/hotels/travel/cvgtx-kinley-cincinnati-downtown-a-tribute-portfolio-hotel/. I could not open that page (403), so this is inferred from the URL pattern only.
- Not confirmed: Renaissance (https://www.marriott.com/brands/renaissance-hotels.mi), Courtyard (https://www.marriott.com/brands/courtyard.mi), Aloft (https://www.marriott.com/brands/aloft-hotels.mi) and Four Points (https://www.marriott.com/brands/four-points.mi) all returned 403 to fetch on 1 Dec 2026. The 403s came after several marriott.com requests, so it looks like rate limiting.
- A variation within the template: only Westin had the "Travel Better with Marriott Bonvoy" app section. Sheraton, Le Méridien and Delta use their own loyalty blocks ("Better Together", "EARN WITH EVERY STAY", "Travel Your Way").

## Could not check
- The main hotel overview page template (section order, gallery counter, "from" rates, policies block, check-in/out, cancellation, airport directions): marriott.com returned 403 to fetch and to headless Chrome. I did not try to get around the block. The Wayback Machine was not reachable with the tools here.
- Hotel page screenshots, desktop or phone.
- The weddings/events enquiry form at hotel level, and form error text.
- Currency switch.
- Whether the booking bar's "Rooms & Guests" appears after a field is focused. I did not interact with the bar.
- Check-in 4:00 pm / check-out 11:00 am appeared only in a search-engine summary, not on a page I read, so it is not recorded as a finding.
