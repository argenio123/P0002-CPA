# Ritz-Carlton Reserve (https://www.ritzcarlton.com/en/reserve)

How it was read: live browser with screenshots, 1 December 2026, lighter depth. I drove Google Chrome through Playwright at 1440 px desktop and 390 px phone widths, scrolled the landing page in screen-height steps and measured its colours and fonts. I also read one Reserve hotel (Zadún) overview and rooms page as text. Screenshots: `research/shots/ritz-carlton-reserve-home-desktop.png`, `-reserve-cards-desktop.png`, `-reserve-collection-desktop.png`, `-reserve-home-phone.png`, `-reserve-cards-phone.png`. The hero video did not play in the automated browser. The Nujuma photo did not load (empty frame).

What it is: the Reserve sub-brand section of ritzcarlton.com. It is one landing page for the 9 Reserve resorts, inside the main Ritz-Carlton header and footer, with its own dark styling. Each resort links to a normal Ritz-Carlton hotel sub-site.

Owner's claims checked:
- "Ranked 3rd": no ranking check made here. This is a single landing page plus the shared hotel template, so it is hard to rank as a separate site.
- "Dark navy with gold pattern": confirmed. The page background measured rgb(6,24,42) (#06182A). Behind the intro there is a thin gold-line diamond/lattice pattern. The carousel progress fill is the brand gold #916E27 (https://www.ritzcarlton.com/en/reserve/, shots/ritz-carlton-reserve-home-desktop.png).
- "Organised by region": confirmed. The page has three region sections in order, "ASIA & PACIFIC", "CARIBBEAN & LATIN AMERICA" and "MIDDLE EAST & AFRICA", each with a large serif heading and a one-paragraph intro on the right. A tabbed "EXPLORE THE COLLECTION" list at the bottom repeats the same three regions (same URL).
- "Cards with small location label + name + one line + 'Explore the Reserve'": confirmed for 8 of 9 resorts, e.g. "JIUZHAIGOU, CHINA" / "Rissai Valley, a Ritz-Carlton Reserve" / "Discover a hidden Himalayan valley of Tibetan villages, mountain lakes and ancient traditions." / "Explore the Reserve". Corrected for the ninth: the single Middle East resort breaks the card. Its location is a large italic line "The Red Sea, Saudi Arabia", its name is a very large uppercase heading "NUJUMA, A RITZ-CARLTON RESERVE", it has a 2-line sentence, and then "Explore the Reserve" (same URL, shots/ritz-carlton-reserve-nujuma-desktop.png).

## Evidence by dimension

### 1. First screen: score 6/10
- The white brand header sits above a framed hero video with a "1:21" player bar. The navy band with the headline "Reserved for the Rare" starts at the bottom of the first screen. The value line arrives only after scrolling: "A collection of rare sanctuaries, where awe-inspiring escape, cultural connection, and discreet luxury converge." (https://www.ritzcarlton.com/en/reserve/).
- On phone, the first screen is a navy block with the gold pattern and "Reserved for the Rare", with no image loaded at capture time (shots/ritz-carlton-reserve-home-phone.png).

### 2. Booking entry: score 7/10
- The header button reads "Reservations" here, against "Reserve Now" on the rest of the brand site. It is solid black, top-right, and stays fixed on scroll (https://www.ritzcarlton.com/en/reserve/, shots/ritz-carlton-reserve-cards-desktop.png).
- A search bar sits on navy after the intro: "DESTINATION" "Where can we take you?", "1 NIGHT" "Tue, Dec 1 – Wed, Dec 2". Its "Find Hotels" button is outlined white, not solid (same URL).
- The resort pages use the standard hotel bar: name, "VIEW MAP", "+52 624-1729000" and "RESERVE" (https://www.ritzcarlton.com/en/hotels/sjdzr-zadun-los-cabos-a-ritz-carlton-reserve/overview/).

### 3. Form labels: score 7/10
- The search bar is the same component as the brand site: small caps labels above with gold icons, but the date label is only "1 NIGHT" (https://www.ritzcarlton.com/en/reserve/).

### 4. Navigation: score 7/10
- The brand header is unchanged: "HOTELS & RESORTS", "RITZ-CARLTON RESERVE", "RESIDENCES", "YACHTS", "ABOUT THE RITZ-CARLTON", "IMMERSIONS" (https://www.ritzcarlton.com/en/reserve/).
- The page has region tabs ("ASIA & PACIFIC", "CARIBBEAN & LATIN AMERICA", "MIDDLE EAST & AFRICA") and "List View" / "Map View". The list shows the country as a serif heading and the resort name under it, e.g. "China" → "Rissai Valley, a Ritz-Carlton Reserve" (same URL, shots/ritz-carlton-reserve-collection-desktop.png).
- Zadún's hotel menu: "Overview", "Suites & Rooms", "Signature Accommodations", "Dining", "Sensei Wellness", "Experiences", "Holidays", "Meetings", "Weddings", "Gallery" (10 items) (https://www.ritzcarlton.com/en/hotels/sjdzr-zadun-los-cabos-a-ritz-carlton-reserve/overview/).

### 5. Labels and microcopy: score 7/10
- The action label is the same on every resort card: "Explore the Reserve". The experience tiles name the place: "Explore Zadún", "Explore Rissai Valley", "Explore Nujuma" (https://www.ritzcarlton.com/en/reserve/).
- The resort intros are concrete one-liners: "Limestone cliffs rise from the Andaman Sea at this secluded gateway to southern Thailand." (same URL).
- The name is spelled two ways: "Zadun Los Cabos, a Ritz-Carlton Reserve" in the hotel bar and address, and "Zadún" in the copy (https://www.ritzcarlton.com/en/hotels/sjdzr-zadun-los-cabos-a-ritz-carlton-reserve/overview/).

### 6. Place cards: score 9/10
- A white card with a thin gold outline overlaps a large landscape photo. Inside: a small caps location, the serif resort name, one centred sentence and the underlined action. Beside it are peek images of the previous and next resorts, and below are "‹ Previous", a gold progress line, "Next ›" and "1 / 4" (https://www.ritzcarlton.com/en/reserve/, shots/ritz-carlton-reserve-cards-desktop.png).
- On phone the card stacks below the photo, with arrows, the progress line and "1 / 4" (shots/ritz-carlton-reserve-cards-phone.png).
- The resorts listed by region:
  - Asia & Pacific (4): Higashiyama (Niseko), Phulay Bay (Krabi), Rissai Valley (Jiuzhaigou), Mandapa (Ubud)
  - Caribbean & Latin America (4): Nekajui (Guanacaste), Dorado Beach (Dorado), Zadún (Los Cabos), Siari (Riviera Nayarit)
  - Middle East & Africa (1): Nujuma (The Red Sea)
  - (https://www.ritzcarlton.com/en/reserve/)

### 7. Rooms presentation: score 7/10
- Zadún's rooms page uses the brand template: an "All Rooms" / "Accessible Rooms" filter, and cards with one spec line ("Guest room, 1 King, Plunge pool, Terrace", "2 Bedroom Villa, Bedroom 1: 1 King, Bedroom 2: 1 King, Sofa beds: 2, Private pool") plus "View Details". It also has a "Start Virtual Tour" link (https://www.ritzcarlton.com/en/hotels/sjdzr-zadun-los-cabos-a-ritz-carlton-reserve/rooms/).
- The overview's room carousel captions show only the view ("Ocean View", "Ocean Front", "Serene Garden View"), not room names (https://www.ritzcarlton.com/en/hotels/sjdzr-zadun-los-cabos-a-ritz-carlton-reserve/overview/).
- The overview copy gives the room count: "113 rooms, suites and villas" (same URL).

### 8. Rates and offers: score 3/10
- The landing page has no prices and no offers (https://www.ritzcarlton.com/en/reserve/).
- Zadún's offer cards show only dates and a title: "JANUARY 5, 2027 - APRIL 5, 2027 / More Days, More Memories: 3 Nights in Paradise", "NOVEMBER 1, 2026 - JUNE 30, 2027 / Earn 5,000 Bonus Points Per Night" (https://www.ritzcarlton.com/en/hotels/sjdzr-zadun-los-cabos-a-ritz-carlton-reserve/overview/).

### 9. Location and getting there: score 6/10
- The landing page has a "Map View" toggle and a location line on every card (https://www.ritzcarlton.com/en/reserve/).
- Zadún gives the address "Boulevard Mar de Cortez, San Jose del Cabo, Baja California Sur, Mexico, 23403" and accordions "Los Cabos International Airport" and "Other Transportation" (not opened) (https://www.ritzcarlton.com/en/hotels/sjdzr-zadun-los-cabos-a-ritz-carlton-reserve/overview/).

### 10. Experiences and dining: score 8/10
- The "Rare Experiences / REVEAL A NEW PERSPECTIVE" section has three tiles: "Encounter the Whales of the Sea of Cortés", "Step Inside the Living Traditions of Tibet", "Read the Red Sea Sky Through the Stories of the Stars" (https://www.ritzcarlton.com/en/reserve/).
- Zadún has "SENSEI AT ZADÚN" wellness, "Ambassadors of the Environment", golf and dining blocks, plus a "Contact A Personal Advisor" block with phone and email (https://www.ritzcarlton.com/en/hotels/sjdzr-zadun-los-cabos-a-ritz-carlton-reserve/overview/).

### 11. Trust and proof: score 6/10
- Zadún's awards: "2026 Michelin 2 Keys", "AAA 5 Diamond Inspected Clean", "Travel + Leisure 2026 World's Best Awards", plus a "Green Key Certified Hotel" block. I found no guest reviews (https://www.ritzcarlton.com/en/hotels/sjdzr-zadun-los-cabos-a-ritz-carlton-reserve/overview/).
- The landing page itself carries no awards or reviews (https://www.ritzcarlton.com/en/reserve/).

### 12. Policies: score 5/10
- Zadún has the same "PROPERTY DETAILS" accordions and an FAQ that includes "What are the check-in and check-out times at Zadun Los Cabos, a Ritz-Carlton Reserve?" and "Does Zadun Los Cabos, a Ritz-Carlton Reserve allow pets?". I did not open the answers (https://www.ritzcarlton.com/en/hotels/sjdzr-zadun-los-cabos-a-ritz-carlton-reserve/overview/).

### 13. Groups and events: score 6/10
- Zadún's hotel menu has "Meetings" and "Weddings" items (https://www.ritzcarlton.com/en/hotels/sjdzr-zadun-los-cabos-a-ritz-carlton-reserve/overview/).
- The brand weddings page features Zadún: "WHERE DESERT MEETS SEA" / "Celebrate in Los Cabos" (https://www.ritzcarlton.com/en/hotels-and-resorts/meetings-and-celebrations/weddings/).
- The landing page has no events path (https://www.ritzcarlton.com/en/reserve/).

### 14. Visual design: score 9/10
- Navy #06182A full-bleed background and a thin gold diamond lattice behind the intro. White type throughout. The headline is in "AvenirNextLTPro" (a light geometric sans, 60 px), which differs from the Caslon serif headings used elsewhere. The region headings stay in large Caslon uppercase, and the cards are white with a gold hairline frame (https://www.ritzcarlton.com/en/reserve/).
- The brand header stays white or light grey on top of the navy page (same URL).

### 15. Mobile: score 6/10
- The header shows a hamburger, logo, globe and person icon. The navy intro and pattern scale well, and the cards stack with arrows, progress and "1 / 4" (shots/ritz-carlton-reserve-home-phone.png, shots/ritz-carlton-reserve-cards-phone.png).
- I did not test sticky behaviour or a book button on the phone Reserve page. On the brand home page at the same width, the header is not sticky (https://www.ritzcarlton.com/en/).

### 16. Brand story: score 7/10
- The promise is clear: "Reserved for the Rare … For those seeking meaning over convention, Ritz-Carlton Reserve offers intimate, place-rooted experiences" (https://www.ritzcarlton.com/en/reserve/).
- The brand history dates Reserve's start: "In 2009 the company opened the first Ritz-Carlton Reserve property … Phulay Bay, Krabi, Thailand." (https://www.ritzcarlton.com/en/about-the-ritz-carlton/our-legacy/).

## Information matrix
1 Book/Reserve button in the desktop header: 2 ("Reservations") (https://www.ritzcarlton.com/en/reserve/)
2 Book button stays visible on scroll (sticky): 2 (same URL)
3 Book button in the phone header: null (not checked on this page)
4 Call/phone button in the phone header: null
5 Search form: destination field: 2 (same URL)
6 Search form: dates field: 2 (same URL)
7 Search form: guests/rooms field: 0 on the inline bar, which has only destination and dates (same URL)
8 Form field labels sit above the box: 2 ("DESTINATION", "1 NIGHT") (same URL)
9 Top menu has 6 or fewer items: 2 (same URL)
10 Menu labels are plain words: 1 ("IMMERSIONS") (same URL)
11 Browse by trip type or theme: 1. Only the three "Rare Experiences" tiles (same URL)
12 Places grouped by region: 2 (same URL)
13 Location label above place headlines or on cards: 2 (same URL)
14 Cards follow location → name → sentence → action: 2. 8 of 9 resorts; Nujuma's layout differs (same URL)
15 Slideshow shows position or progress: 2 ("1 / 4" plus a gold progress line) (same URL)
16 Room photos per room type: 2 (https://www.ritzcarlton.com/en/hotels/sjdzr-zadun-los-cabos-a-ritz-carlton-reserve/rooms/)
17 Room size shown: null (detail pop-up not opened at Zadún)
18 Bed type and occupancy shown per room: 1. Bed type is on cards, occupancy not seen (same URL)
19 "From" price or member rate shown: 0 (https://www.ritzcarlton.com/en/reserve/ and the Zadún overview)
20 Offers page with plain terms: 1. Offer cards with dates only (https://www.ritzcarlton.com/en/hotels/sjdzr-zadun-los-cabos-a-ritz-carlton-reserve/overview/)
21 Map or address on the hotel page: 2 (same URL)
22 Airport or transport directions: 1. The accordion exists but I did not open it (same URL)
23 Dining page per hotel with menus or hours: null
24 Spa/wellness page: 2 ("Sensei Wellness" menu item) (same URL)
25 Guest reviews or rating shown: 0 (same URL)
26 Check-in and check-out times: 1. The FAQ question is present; I did not read the answer (same URL)
27 Cancellation policy findable before booking: null
28 Weddings/meetings enquiry form: 1. "Meetings" and "Weddings" menu items; the brand RFP form exists at https://www.ritzcarlton.com/en/hotels-and-resorts/meetings-and-celebrations/weddings/rfp/
29 Brand story or history page: 1. The landing intro plus one line in the brand history (https://www.ritzcarlton.com/en/about-the-ritz-carlton/our-legacy/)
30 Language or currency switch: 2 for language: English, 日本語, 中文 offered on this page (https://www.ritzcarlton.com/en/reserve/)

## Best at
- The region-by-region structure, each with a one-paragraph mood line, then a card carousel (https://www.ritzcarlton.com/en/reserve/).
- The cleanest place card in the benchmark set so far: location, name, one line, one action (same URL).
- A sub-brand mood (navy, gold lattice, a different headline face) built without leaving the parent header, search bar or hotel template (same URL).

## Copy for Sthenara
- A dark collection page: full-bleed navy with a fine gold line pattern behind the opening statement. Use it for a signature collection or a "rare stays" landing page (https://www.ritzcarlton.com/en/reserve/).
- The place card with a small caps location label, serif name, one line and one consistent action. Use it on any destination or property listing (same URL).
- Region section openers: a large region name on the left and one evocative paragraph on the right, before each carousel (same URL).
- An experience tile with an action that names the place: "Encounter the Whales of the Sea of Cortés" + "Explore Zadún". Use it on an experiences strip (same URL).

## Weak spots
- The header button label differs from the rest of the site ("Reservations" against "Reserve Now") (https://www.ritzcarlton.com/en/reserve/).
- The single Middle East resort breaks the card pattern with a different, oversized layout (same URL).
- No prices, no reviews and no guest count in the search bar (same URL).
- The resort name is spelled two ways, "Zadun" and "Zadún" (https://www.ritzcarlton.com/en/hotels/sjdzr-zadun-los-cabos-a-ritz-carlton-reserve/overview/).
- The first screen spends its height on a video, and the promise "Reserved for the Rare" sits at the fold (https://www.ritzcarlton.com/en/reserve/).

## Could not check
- The hero video and the Nujuma photo did not load in the automated browser.
- Phone sticky header or book button on this page, Reserve hotel answers (check-in, pets, airport), cancellation, room sizes and dining at a Reserve resort.
- "Map View" contents (not opened on this page).
