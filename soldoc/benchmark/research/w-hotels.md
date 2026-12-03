# W Hotels (https://www.whotels.com → https://whotels.com/)

How it was read: live, 1 Dec 2026. `https://www.whotels.com` returns **301 → https://whotels.com/**, W's own WordPress brand site (not the marriott.com template). I read the home, "Our Hotels", "About" and "Meetings & Events" pages live, with headless Chrome screenshots at 1440 and 390 wide, plus WebFetch, curl and DOM inspection.
- **Hotel pages are on marriott.com.** Every hotel link (for example "W New York – Union Square") goes to `https://www.marriott.com/en-us/hotels/nycnu-w-new-york-union-square/overview/`. Those returned **403 "Access Denied"** to headless Chrome, curl and WebFetch (Akamai bot block). The live offer page (`/offers/meet-us-here-off-180461`) was blocked too.
- For those I used web.archive.org raw HTML: hotel overview 20 May 2026, rooms 16 Dec 2025, dining 10 Dec 2025, offer page 12 Jul 2026. There are **no hotel-page screenshots** (the archive rendered blank).
- Images and the Vimeo embed often did not render in headless Chrome, so some screenshots show blank image areas. The phone capture showed only the header.

Screenshots: `shots/w-hotels-home-desktop.png` (first screen), `-desktop-offer-openings.png`, `-desktop-cards.png`, `shots/w-hotels-home-phone.png` (header only; content did not render).

What it is: Marriott's luxury lifestyle brand. "With 70+ hotels in 30+ countries" (home) or "65+ hotels in 30+ countries" (About); the site contradicts itself. A standalone, editorial brand site hands off to the standard Marriott hotel template for each hotel.

## Owner's claims checked

- **Strong uppercase type: confirmed.** Every h1-h3 uses font "W Supreme" with `text-transform: uppercase`: "YOUR LIST STARTS HERE", "BOOK YOUR STAY", "NEXT TIME, BE THERE.", "MEET US HERE", "RECENT OPENINGS", "OUR HOTELS", "W PRESENTS", "THE ANGLE". Note that it is a **high-contrast serif**, not a sans. Menu and body text are title case and sentence case. (https://whotels.com/)
- **Black-and-cream palette: confirmed.** Page background is `rgb(242, 240, 228)` (cream), with full-bleed black sections ("OUR HOTELS", "THE ANGLE") and black/cream buttons. (https://whotels.com/, shots/w-hotels-home-desktop-cards.png)
- **Opening video: corrected / could not confirm.** The first screen is a **4-slide carousel** (4 dots) with the heading "YOUR LIST STARTS HERE". In my capture it showed a still photo (a tray of cocktails). The other slides are "HOTEL TALES", "W HOTELS X THOMAS LÉLU" and "THE WORLD IS OUR CIRCUIT". The only video in the page code is a background Vimeo embed (`player.vimeo.com/video/1133150377?...autoplay=1&background=1&controls=0`) about 970px down, in the "NEXT TIME, BE THERE." block below the booking bar. So the video is below the first screen, not the opener, as far as the markup shows. (https://whotels.com/)
- **"Book" always in the header: confirmed, with a label difference.** Desktop header has a filled button, "Book Now" (`button.btn--book`, 128×45 at top right). It stays on screen at every scroll depth I tested (900-8,000px). Phone header shows "Book" next to "Menu", also sticky. Two labels for one action. (https://whotels.com/)
- **"Book your stay" straight after the opening photo: confirmed on desktop.** A cream bar sits directly under the hero, heading "BOOK YOUR STAY", with fields "Destinations", "Arrival" ("Choose date"), "Departure" ("Choose date") and a black "Search" button. Its top edge is visible inside the first 900px screen. (shots/w-hotels-home-desktop.png)
- **Owner rank 6 of 10:** reasonable. Booking access is better than citizenM's, but labels and offers are weaker.

## Evidence by dimension

### 1. First screen: score 7/10
- Black header with "W HOTELS" wordmark; menu "Locations", "About", "Happenings", "The Angle"; a search icon; "Book Now"; "English"; and the Marriott Bonvoy logo. Hero: "YOUR LIST STARTS HERE", "From après-ski in Aspen to sun-soaked escapes in Bali, there's still time to check a few more destinations off your bucket list…", button "Make Your List". The booking bar is visible at the bottom. (https://whotels.com/, shots/w-hotels-home-desktop.png)
- The headline is a seasonal campaign, not a statement of what W is.

### 2. Booking entry: score 8/10
- Sticky "Book Now" (desktop) and "Book" (phone) in the header. The header button controls an off-canvas booking panel whose labels are in the page code: "Destinations", "Rooms & Guests", "From", "to", "Special Rates", "Use Points", "Search". I could not visually confirm the panel opening in headless Chrome. (https://whotels.com/)
- Below the hero there is the "BOOK YOUR STAY" bar ("Destinations", "Arrival", "Departure", "Search"). The same booking widget repeats on "Our Hotels" and "Meetings & Events". (https://whotels.com/our-hotels/, https://whotels.com/meetings-events/)
- Guest limits contradict between sites. The W widget says "Adults (Maximum: 6 Guests/Room)"; the marriott.com hotel form says "Maximum 8 guests per room" and "(Max: 8 total guests/room)". (https://whotels.com/; archive 20 May 2026, https://www.marriott.com/en-us/hotels/nycnu-w-new-york-union-square/overview/)

### 3. Form labels: score 7/10
- Labels sit above the inputs ("Arrival" / "Departure" above "Choose date" placeholders). The header panel labels the same fields "From" and "to", so one form has two vocabularies. "Rooms & Guests" defaults to "1 Room, 1 Adult, 0 Children". Error text was not tested. (https://whotels.com/)

### 4. Navigation: score 6/10
- 4 top items: "Locations" ("Our Hotels", "W Residences", "Destination Guides"), "About" ("About W Hotels", "Meetings & Events", "The Store"), "Happenings" and "The Angle". "Happenings" and "The Angle" are brand words that do not say what is behind them. (https://whotels.com/)
- The hotel sub-nav on marriott.com uses branded labels too: "Overview, Gallery, Stay, Taste, Discover, Meetings & Events". (archive 20 May 2026, overview URL)

### 5. Labels and microcopy: score 5/10
- Vague call-to-action labels: "Make Your List", "See What Unfolds", "Where to Next?", "Explore Now", "Stay Connected". (https://whotels.com/)
- Each "Recent Openings" card has a "Book Now ↗" link that actually goes to the hotel **overview** page (e.g. `.../ruhwh-w-riyadh-kafd/overview/`), not to booking. The label promises more than the link does. (https://whotels.com/)
- The archived hotel pages show leaked CMS placeholder text: "Author a room pool for which API response Exists" (several times). (archive 20 May 2026 overview; 16 Dec 2025 rooms)

### 6. Place cards: score 8/10
- "RECENT OPENINGS" cards follow the full pattern: country ("Saudi Arabia") → NAME ("W RIYADH – KAFD") → sentence ("Bold design, elevated experiences, and W's signature social energy in the heart of Saudi Arabia's capital.") → "Book Now ↗". There are 18 cards in a carousel. (https://whotels.com/, shots/w-hotels-home-desktop-offer-openings.png)
- "Our Hotels" page:
  - Trip-type tabs: "All Hotels", "Alpine", "Beach", "Urban".
  - Hotels grouped by region with counts: "Asia: 18 Hotels", "Australia and Pacific: 3 Hotels", "Caribbean and Latin America: 8 Hotels", "Europe: 13 Hotels", "Middle East: 7 Hotels", "North America: 21 Hotels" (70 in total).
  - Featured cards show country, name and "Book Now" with no sentence. Region lists show name and country only. No map. (https://whotels.com/our-hotels/)
- The home "OUR HOTELS" carousel shows only hotel names with photos, and several hotels repeat (W Austin, W Toronto…). (https://whotels.com/)

### 7. Rooms presentation: score 6/10
- Hotel rooms page (archive 16 Dec 2025): the room data lists types "Standard", "Superior", "Deluxe Guest room", "Premier", "Premier Deluxe", "Studio Suite", "Deluxe Suite" and "Urban". Examples: "Standard Guest Room, 1 King Bed, 1 King, 275sqft/25sqm" and "Guest room, 1 Queen, Sofa bed … Maximum occupancy: 3". Occupancy runs 2-4. Image file names exist per suite type (e.g. "wh-nycnu-deluxe-king…", "wh-nycnu-ewow-suite…"). The text includes "Penthouse I Suite", a virtual tour link ("Take A Look Inside") and "Please note: all room sizes are approximate." (https://www.marriott.com/en-us/hotels/nycnu-w-new-york-union-square/rooms/)
- The rendered room list itself was not visible (script-loaded, page blocked live).

### 8. Rates and offers: score 4/10
- One offer on the home page: "MEET US HERE. Be part of the story with stylish suite accommodations and a curated beverage, followed by an experience only made possible at W Hotels. Available through December 31, 2026." with "Explore This Offer ↗". (https://whotels.com/)
- The offer page (archive 12 Jul 2026) shows only "Meet us here / Great stories couldn't happen anywhere else but at W Hotels. You'll want to be there. / Explore This Offer". No terms were in the archived HTML, and the live page was blocked. (https://www.marriott.com/offers/meet-us-here-off-180461)
- No prices on the brand site. The hotel page has a Bonvoy banner, "Earn 3 Free Nights + 50,000 Bonus Points", and "Offers & Packages / View All Offers". (overview archive)

### 9. Location and getting there: score 8/10
- Hotel address: "201 Park Avenue South, New York, New York, USA, 10003", "Tel: +1 212-253-9119", "VIEW MAP". Airports: "Newark Liberty International Airport … 10.0 Miles", "LaGuardia Airport … 10.0 Miles", "John F Kennedy International Airport … 20.0 Miles", each with a phone number and "This hotel does not provide shuttle service". Also listed: "14 St-Union Square Subway Station", "Penn Station - New York", "Grand Central Station", "Port Authority Bus Terminal", "Private Car Service". (archive 20 May 2026, overview URL)

### 10. Experiences and dining: score 8/10
- Each outlet is listed with hours:
  - "Seahorse / Seafood / Mon-Thu,Sun 6:30 AM-10:30 AM, 11:30 AM-2:30 PM, 2:30 PM-5:00 PM, 5:00 PM-10:00 PM"
  - "The Living Room Bar & Lounge / Wed-Sat 4:00 PM-11:00 PM"
  - "The Living Room Cafe / Everyday 7:00 AM-12:00 PM"
  - In-room dining with a "View Menus" button
- "MORE NEARBY OPTIONS" lists named restaurants with distances, for example "Boucherie Union Square 0.1 Miles". (archive 10 Dec 2025, https://www.marriott.com/en-us/hotels/nycnu-w-new-york-union-square/dining/)
- Brand-level content: "W PRESENTS" (live music), "The Angle" stories with filters "All Stories, Design, Hotel Tales, Music, Taste, Wellness", and "Hotel Tales" videos. (https://whotels.com/)

### 11. Trust and proof: score 4/10
- The hotel page has a "Ratings & Reviews" (Bazaar Voice) section, but no score or count is visible in the archive. No awards on About. There is a "Press Room" link to news.marriott.com. Loyalty is Marriott Bonvoy. Guest stories ("Avantika…", "Lexie Liu…") act as social proof. (https://whotels.com/about-w/, https://whotels.com/)

### 12. Policies: score 8/10
- "Check-in: 4:00 pm", "Check-out: 12:00 pm", "Minimum Age to Check In: 21", "Smoke Free Property".
- Pets: "Pets Welcome. Non-Refundable Pet Fee Per Stay: $250.00", "Per Night: $20.00", "Maximum Number of Pets in Room: 1".
- Parking: "Valet Daily: $100.00", "$100+tax per 24 hours, no in-and-out privileges. EV charging is available for $15."
- (archive 20 May 2026, overview URL)
- Cancellation policy was not found on the pages read.

### 13. Groups and events: score 4/10
- The brand "Meetings & Events" page has headings "Plan your next event with W Hotels", "Types of Events We Host" (weddings appear under "Celebrations") and "Distinct Destinations". Its button is "View The Portfolio". There is **no enquiry or RFP form** and no capacities. (https://whotels.com/meetings-events/)
- The hotel has a "Meetings & Events" sub-nav tab (not read), "Inspired Event Space / Meetings and More / Learn More" on the overview, and "Stay Together / Book a Room Block / Contact Us to Get Started" on rooms. (archives above)

### 14. Visual design: score 8/10
- Disciplined system: cream and black, uppercase serif display type, square buttons, generous margins. (shots/w-hotels-home-desktop.png)
- Weak points:
  - On scroll the header turns transparent with a gradient over content, so the menu text overlaps body copy (shots/w-hotels-home-desktop-cards.png).
  - The images are lazy-loaded.
  - The hotel pages lose the W look entirely (standard Marriott template).

### 15. Mobile: score 6/10
- Phone header: "W HOTELS" wordmark, "Book" (67×36 px) and "Menu" (36×35 px), sticky on scroll. Both tap targets are under 44px tall. No call button. Phone page content did not render in my headless capture, so I could not judge the phone layout below the header. (https://whotels.com/, shots/w-hotels-home-phone.png)

### 16. Brand story: score 7/10
- About page: "THIS IS LUXURY, LIBERATED.", "DISTINCT DESIGN", "WHATEVER, WHENEVER.", and "ICONIC SPACES" ("LIVING ROOM", "WET DECK", "FIT", "AWAY SPA", "SOUND SUITES", "W HOTELS THE STORE"). Founding is given only as "over two decades ago". It says "65+ hotels in 30+ countries", while the home page says "70+". (https://whotels.com/about-w/)
- The hotel page adds its own history: "W New York – Union Square stands as the second ever W built, worldwide." (overview archive)

## Information matrix
1 Book/Reserve button in the desktop header: 2 ("Book Now", https://whotels.com/)
2 Book button stays visible on scroll (sticky): 2 (still visible after scrolling 900-8,000px, https://whotels.com/)
3 Book button in the phone header: 2 ("Book", https://whotels.com/ at 390px)
4 Call/phone button in the phone header: 0 (only "Book" and "Menu", same)
5 Search form: destination field: 2 ("Destinations", https://whotels.com/)
6 Search form: dates field: 2 ("Arrival" / "Departure"; "From" / "to" in the header panel)
7 Search form: guests/rooms field: 2 ("Rooms & Guests" in the header Book panel and on https://whotels.com/our-hotels/; not in the home "BOOK YOUR STAY" bar)
8 Labels above the box, not only placeholder: 2 ("Arrival" above "Choose date", https://whotels.com/)
9 Top menu has 6 or fewer items: 2 (4 items)
10 Menu labels are plain words: 1 ("Locations", "About" are plain; "Happenings", "The Angle" are not)
11 Browse by trip type or theme: 2 ("Alpine", "Beach", "Urban", https://whotels.com/our-hotels/)
12 Places grouped by region: 2 ("Asia: 18 Hotels" … "North America: 21 Hotels", same)
13 Location label above place headlines or on cards: 2 ("Saudi Arabia" above "W RIYADH – KAFD", https://whotels.com/)
14 Cards follow location → name → sentence → action: 2 ("Recent Openings" cards, https://whotels.com/; the "Our Hotels" featured cards lack the sentence)
15 Slideshow shows position or progress: 1 (dots on the home hero; "01 / 03" gallery counter on the hotel page, archive 20 May 2026)
16 Room photos per room type: 2 (per-suite image files, rooms archive 16 Dec 2025; rendered layout not seen)
17 Room size shown: 2 ("275sqft/25sqm", rooms archive)
18 Bed type and occupancy shown per room: 2 ("1 King Bed", "Maximum occupancy: 3", rooms archive)
19 "From" price or member rate before the booking engine: 0 (none on the brand site; the hotel-page "From" figure is not in the archive. Looked on home, Our Hotels and the hotel overview)
20 Offers page with plain terms: 1 (home blurb gives "Available through December 31, 2026"; no terms found on the offer page archive of 12 Jul 2026)
21 Map or address on the hotel page: 2 ("201 Park Avenue South…", "VIEW MAP", overview archive)
22 Airport or transport directions: 2 (3 airports with distances, plus subway and train stations)
23 Dining page per hotel with menus or hours: 2 (hours per outlet and "View Menus", dining archive 10 Dec 2025)
24 Spa/wellness page: 1 ("AWAY SPA" on About and "Wellness" stories; the flagship has only the gym "FIT", "Open 7 days a week, 24 hours a day")
25 Guest reviews or rating shown: 1 ("Ratings & Reviews" section; score not visible in the archive)
26 Check-in and check-out times: 2 ("4:00 pm" / "12:00 pm")
27 Cancellation policy findable before booking: 0 (not on the brand pages or the hotel overview/rooms/dining read)
28 Weddings/meetings enquiry form: 1 (the brand M&E page has no form; "Book a Room Block / Contact Us to Get Started" on the hotel rooms page)
29 Brand story or history page: 2 (https://whotels.com/about-w/)
30 Language or currency switch: 2 ("English", "Français", "Deutsch", "日本語", "Español"; no currency switch)

## Best at
- A booking button that never leaves the header ("Book Now" desktop, "Book" phone), plus a full booking bar directly under the hero. (https://whotels.com/)
- Place cards that follow country → name → one sentence → action exactly ("Recent Openings"). (https://whotels.com/)
- A hotel directory with both trip-type tabs ("Alpine / Beach / Urban") and region groups with counts. (https://whotels.com/our-hotels/)
- A coherent, ownable type and colour system: uppercase serif on cream and black. (https://whotels.com/)
- Concrete hotel facts: opening hours per outlet, three airports with distances, and pet and parking fees in dollars. (archive 20 May 2026, https://www.marriott.com/en-us/hotels/nycnu-w-new-york-union-square/overview/)

## Copy for Sthenara
1. **Sticky header booking button**, filled and high-contrast, top right, on every page. Use one label everywhere (W uses "Book Now" on desktop but "Book" on phone; pick one). Source: https://whotels.com/.
2. **Booking bar directly under the hero**, with a short uppercase heading ("BOOK YOUR STAY") and labels above each field. Source: https://whotels.com/ (shots/w-hotels-home-desktop.png).
3. **Place card = country label → NAME → one sentence → action link.** Use it on any "our places" or "new openings" strip. Make the action label match the destination: say "View hotel" if the link goes to an overview. Source: https://whotels.com/ ("RECENT OPENINGS").
4. **Hotel finder with trip-type tabs plus region headings with counts** ("Europe: 13 Hotels"). Source: https://whotels.com/our-hotels/.
5. **Dining listing with day-by-day hours per outlet and a "View Menus" button**, on the hotel dining page. Source: archive 10 Dec 2025, https://www.marriott.com/en-us/hotels/nycnu-w-new-york-union-square/dining/.

## Weak spots
- "Book Now" on hotel cards leads to an overview page, not booking. (https://whotels.com/)
- The site contradicts itself on hotel count: "70+ hotels in 30+ countries" (https://whotels.com/) vs "65+ hotels in 30+ countries" (https://whotels.com/about-w/). It also contradicts itself on guest limits: "Maximum: 6 Guests/Room" (whotels.com) vs "Maximum 8 guests per room" (marriott.com hotel page).
- Field names differ within one site: "Arrival/Departure" vs "From/to". (https://whotels.com/)
- Vague labels: "Happenings", "The Angle", "Make Your List", "See What Unfolds", and hotel tabs "Stay / Taste / Discover". (https://whotels.com/; overview archive)
- No events enquiry form on the brand Meetings & Events page. (https://whotels.com/meetings-events/)
- Leaked CMS text "Author a room pool for which API response Exists" on archived hotel pages. (archives 20 May 2026 and 16 Dec 2025)
- The phone header tap targets are below 44px (67×36, 36×35). (https://whotels.com/)

## Could not check
- Live marriott.com hotel and offer pages (403 bot block). Archive HTML was used (overview 20 May 2026, rooms 16 Dec 2025, dining 10 Dec 2025, offer 12 Jul 2026), with no screenshots of hotel pages.
- Whether the hero slides contain video (only one Vimeo embed found, below the booking bar). The header Book panel opening visually.
- Phone layout below the header (did not render in headless Chrome).
- Review score and count, any "from" price, offer terms, cancellation policy, the hotel Meetings & Events tab, and form error text.
