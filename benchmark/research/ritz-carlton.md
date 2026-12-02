# The Ritz-Carlton (https://www.ritzcarlton.com)

How it was read: live browser with screenshots, 1 December 2026. I drove Google Chrome through Playwright (headless and headed) at 1440 px desktop and 390 px phone widths, scrolled each page, clicked menus, the booking panels, a room "View Details" pop-up and the FAQ and amenity sections, and saved page text. Nothing was submitted. On the wedding enquiry form I only typed into two fields and tabbed away, to see the error messages. Screenshots are in `research/shots/ritz-carlton-*.png`. Limits: the home-page hero is a Brightcove video that never played in the automated browser (a black or white box in every capture). The "Getting here" map area also rendered empty. Offer detail pages on marriott.com returned "Access Denied" to the automated browser, so offer terms were not read. The desktop menu dropdowns did not open on hover, so the sub-menu labels below come from the page's header code and the phone menu.

What it is: the brand site for The Ritz-Carlton (Marriott). It sits on Marriott's AEM platform but has its own design. Every hotel has its own sub-site under `/en/hotels/<code>-<name>/`, and booking hands over to Marriott's engine. Ritz-Carlton Reserve, Residences and Immersions live on the same domain. Yachts goes to a separate domain.

Flagship read in depth: The Ritz-Carlton New York, Central Park (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/). For events, which this hotel has no page for, I used The Ritz-Carlton New York, NoMad.

Owner's claims checked:
- "Ranked 1st overall": mostly confirmed. It is the most polished site I read in its type, booking panels, room detail and policies. It is weaker on prices, reviews and microcopy (see Weak spots).
- "One main booking button always in the same place": partly confirmed. On desktop, "Reserve Now" sits top-right and stays there on scroll (https://www.ritzcarlton.com/en/). On a hotel page, "RESERVE" sits at the right of a sticky hotel bar (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/). On a phone hotel page it is a full-width bar fixed to the bottom of the screen. Correction: the label changes. It reads "Reserve Now" on most brand pages, "Reservations" on the Reserve page (https://www.ritzcarlton.com/en/reserve/) and "RESERVE" on hotel pages. The phone home page has no booking button in the header at all. "Reserve Now" sits inside the hamburger menu.
- "Every form field labelled above the box": mostly confirmed. The labels are small letter-spaced capitals above each field: "DESTINATION", "DATES (1 NIGHT)", "ROOMS & GUESTS", "SPECIAL RATES". Correction: on the home search bar the date field's only label is the night count "1 NIGHT", not "Dates". The destination field also relies on the placeholder "Where can we take you?" for its prompt.
- "A short top menu of 3-6 plain words": the item count is confirmed (6 items). Correction on wording: the words are long and partly not plain. "ABOUT THE RITZ-CARLTON" is 3 words, and "IMMERSIONS" is a coined brand term (https://www.ritzcarlton.com/en/). The hotel menu has 9 items (overview page above).
- "Place cards show location, then name, then one sentence, then one action": confirmed on the Reserve page, where cards read "JIUZHAIGOU, CHINA" / "Rissai Valley, a Ritz-Carlton Reserve" / one line / "Explore the Reserve" (https://www.ritzcarlton.com/en/reserve/). Corrected for the home and finder carousels: there the small label above the name is a theme or an award, not a place. Examples: "ALPINE HOLIDAY TRADITIONS" (https://www.ritzcarlton.com/en/) and "TWO MICHELIN KEYS" (https://www.ritzcarlton.com/en/hotels-and-resorts/).

## Menus (verbatim)

Brand header, desktop (https://www.ritzcarlton.com/en/):
- Row 1 (utility): logo "The Ritz-Carlton" (left); globe "English"; outlined button "Sign in or Join" (right).
- Row 2 (main): "HOTELS & RESORTS" · "RITZ-CARLTON RESERVE" · "RESIDENCES" · "YACHTS" · "ABOUT THE RITZ-CARLTON" · "IMMERSIONS" · solid black button "Reserve Now" (right).
- On scroll, row 1 slides away. Row 2 and "Reserve Now" stay fixed at the top (header measured at y=8 after scrolling 3000 px).
- Sub-menus, from the header code and the phone menu chevrons. Under "Hotels & Resorts": "Hotels & Resorts", "New Hotels", "Meetings & Celebrations". Under "About The Ritz-Carlton": "About The Ritz-Carlton", "Our Legacy", "Sustainability", "Experiences", then "Club Level", "Suites & Villas", "Restaurants & Bars", "Spa & Wellness", "Beaches & Pools", "Family", "Golf".
- Phone (https://www.ritzcarlton.com/en/): hamburger, logo, globe icon, person icon. The menu opens to "Hotels & Resorts" (chevron) · "Ritz-Carlton Reserve" · "Residences" · "Yachts" · "About The Ritz-Carlton" (chevron) · "Immersions" · button "Reserve Now". The phone header is not sticky. Its links had all scrolled off-screen by scrollY 3411.
- Footer: "Careers" · "The Ritz-Carlton Club" · "Shops" · "The Ritz-Carlton Leadership Center" · "Marriott Bonvoy" · "Contact" · "Media Contact" · "Privacy Center" · "Your Privacy Choices" · "Terms of Use" · "BEIAN CN Site" · "Do Not Sell Information".

Hotel header (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/):
- Row 1: hamburger (top-left, accessible name "Menu text"); logo; hotel menu "Overview" · "Suites & Rooms" · "Signature Suites" · "Club" · "Dining" · "Destination & Activities" · "Holidays" · "Spa" · "Gallery" (9 items, sentence case, active item underlined in gold).
- Row 2 (sticky): hotel name in serif · gold pin icon + "VIEW MAP" (opens Google Maps) · gold phone icon + "+1 212-308-9100" · black button "RESERVE ⌄". On scroll only row 2 remains.
- The Reserve hotel Zadún swaps in its own menu items: "Signature Accommodations", "Sensei Wellness", "Experiences", "Meetings", "Weddings" (https://www.ritzcarlton.com/en/hotels/sjdzr-zadun-los-cabos-a-ritz-carlton-reserve/overview/).
- The phone hotel menu holds the hotel name, "VIEW MAP", the phone number and the 9 hotel links. Below them is a Marriott block: "Find & Reserve", "Deals & Packages", "Meetings & Events", "Our Brand", "About Marriott Bonvoy", "Our Credit Cards", "Careers at Marriott", "Help".

## Order of information on a hotel page (NYC Central Park overview, top to bottom)

URL: https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/
1. Header rows (above), with "RESERVE" in the sticky hotel bar.
2. Full-width photo slideshow: "‹ Previous", a progress line, "Next ›", the counter "01 / 06" and a "Gallery" link.
3. Italic serif greeting "Welcome to The Ritz-Carlton New York, Central Park", a large caps heading "EXPERIENCE LUXURY AT OUR HOTEL IN CENTRAL PARK", then one paragraph with the facts: "253-room hotel", "Forbes Five-Star and AAA Five Diamond".
4. "Reserve Unforgettable Experiences" + "Learn More".
5. "ROOMS & SUITES" intro + "Learn More", then a room carousel of 9 cards. Each card has a photo, the room name and "View Rates →", with the counter "01 / 09".
6. Seasonal feature "Holidays at The Ritz-Carlton New York Central Park" + "Learn More".
7. Video "A Central Park Experience" + "Learn More".
8. "CLUB LOUNGE / The Ritz-Carlton Club® Lounge" + "Learn More".
9. "LA PRAIRIE SPA & WELLNESS" + "Discover Spa" + a 4-slide carousel.
10. Neighbourhood tiles: "Central Park", "Broadway", "Museum Mile".
11. "SUBSCRIBE TO OUR NEWSLETTER" + "Register Here".
12. "Offers & Packages" + "View All Offers" (to marriott.com), then 6 photo cards, each a date range plus a title, e.g. "NOVEMBER 30, 2026 - DECEMBER 25, 2026 / Home for the Holidays".
13. "VACATIONS BY MARRIOTT BONVOY / Bundle Hotel + Flight to Save and Earn Points" + "Book a Package".
14. Restaurant "Contour Gastro Lounge and Bar" + "Explore".
15. "News Room" + "Learn More".
16. "CURATE YOUR STAY" + "Learn More".
17. "OUR LOCATION / GETTING HERE": name, address, "Tel: +1 212-308-9100", then accordions "LaGuardia Airport", "John F Kennedy International Airport", "Newark Liberty International Airport", "Other Transportation".
18. "AWARDS": "2026 Tripadvisor Travelers' Choice Award", "Forbes Five Star", "MICHELIN Key".
19. Brand carousel "Experience The World Of RITZ-CARLTON": "Hotels & Resorts", "Ritz-Carlton Reserve", "Yachts", "Safari", "Residences".
20. "PROPERTY DETAILS" accordions: "Featured Amenities", "Hotel Information", "General Information", "Accessibility Information", "Sustainability Information".
21. "FREQUENTLY ASKED QUESTIONS" (8 questions: check-in times, pets, parking, amenities, Wi-Fi, closest airport, EV charging, Club Lounge).
22. "Unlock your stay with the Marriott Bonvoy™ App".
23. Footer: the hotel menu again, address, "TOLL FREE: +1-800-542-8680", "FAX: +1 212-497-2796", social links.

## Evidence by dimension

### 1. First screen: score 7/10
- Home desktop: the two-row white header, then a full-width hero video, then the search bar ("DESTINATION", "1 NIGHT", "Find Hotels") along the bottom of the first screen. There is no headline in the first screen. The brand line "Journey into a world where wonders await around every corner. Welcome to the world according to The Ritz-Carlton." only appears after scrolling (https://www.ritzcarlton.com/en/, shots/ritz-carlton-home-desktop.png).
- The hotel page first screen is complete: hotel name, "VIEW MAP", phone, "RESERVE", a photo with "01 / 06", and the welcome heading (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/, shots/ritz-carlton-hotel-desktop.png).
- Phone home: the hero takes almost the whole first screen, and the search form starts at the bottom edge (shots/ritz-carlton-home-phone.png).
- Phone hotel: a logo and hotel-name block, the photo with a progress line and "01 / 06", and the fixed "RESERVE" bar (shots/ritz-carlton-hotel-phone.png).

### 2. Booking entry: score 8/10
- The desktop "Reserve Now" button is solid black, square-cornered, 13 px bold white, top-right, and stays fixed on scroll (https://www.ritzcarlton.com/en/).
- "Reserve Now" opens a pop-up with "DESTINATION" "Where can we take you?", "1 NIGHT" "Tue, Dec 1 – Wed, Dec 2", "Find Hotels", "1 ROOM, 1 GUEST ⌄", "LOWEST REGULAR RATE ⌄" and a "USE POINTS/CERTIFICATES" checkbox (https://www.ritzcarlton.com/en/, shots/ritz-carlton-reserve-now-panel-desktop.png).
- The inline home search bar has only destination, dates and "Find Hotels". Guests are not in it; they only appear in the "Reserve Now" pop-up (https://www.ritzcarlton.com/en/).
- The destination list opens grouped by region, starting "USA & CANADA", then "The Ritz-Carlton, Los Angeles"…, then "ASIA & PACIFIC"… The date picker has "EXACT DATES" / "FLEXIBLE DATES" tabs, "CHECK IN" / "CHECK OUT" labels, two months side by side and "Reset" / "Done" (https://www.ritzcarlton.com/en/).
- On the hotel page, "RESERVE ⌄" drops a full-width bar with "DATES (1 NIGHT)" "Tue, Dec 01 → Wed, Dec 02", "ROOMS & GUESTS" "1 Room, 1 Adult", "SPECIAL RATES" "Lowest Regular Rate" and "View Rates" (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/, shots/ritz-carlton-hotel-reserve-panel-desktop.png).
- The special-rate options are "Lowest Regular Rate", "Corp/Promo Code", "Senior Discount", "AAA/CAA", "Government & Military", "Group Code", "Marriott Bonvoy Points" (same URL, form code).
- Phone hotel: the fixed bottom "RESERVE" opens a full-screen sheet with a back arrow, the same three labelled fields and a full-width "View Rates" at the bottom (shots/ritz-carlton-hotel-reserve-panel-phone.png).
- Weakness: the button wording varies. It reads "Reserve Now", "Reservations" (https://www.ritzcarlton.com/en/reserve/), "RESERVE", "Find Hotels" and "View Rates".

### 3. Form labels: score 8/10
- Labels sit above the value in small letter-spaced caps (Swiss 721), with a gold icon on the brand form. The value is shown in larger type, with a single underline instead of a box (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/).
- Hotel panel labels: "DATES (1 NIGHT)", "ROOMS & GUESTS", "SPECIAL RATES". These are clear names (same URL).
- Brand search bar: "DESTINATION" is a real label, but the date label is only "1 NIGHT", and the destination prompt is the placeholder "Where can we take you?" (https://www.ritzcarlton.com/en/).
- The wedding enquiry form uses an outlined box with the label cut into the top border ("First Name*", "Email Address*"). Fields are grouped under numbered italic headings: "1.Ritz-Carlton Properties of Interest" … "6.Private Dining". Errors show in red under the field after tabbing away: "First Name is required", "Please enter valid email address" (https://www.ritzcarlton.com/en/hotels-and-resorts/meetings-and-celebrations/weddings/rfp/, shots/ritz-carlton-wedding-rfp-errors-desktop.png).

### 4. Navigation: score 7/10
- 6 top items plus a separate "Reserve Now" button. Uppercase and letter-spaced. "IMMERSIONS" and "ABOUT THE RITZ-CARLTON" are not plain or short (https://www.ritzcarlton.com/en/).
- The hotel menu has 9 items: "Overview", "Suites & Rooms", "Signature Suites", "Club", "Dining", "Destination & Activities", "Holidays", "Spa", "Gallery" (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/).
- The hotel hamburger mixes hotel links with Marriott links ("Our Credit Cards", "Careers at Marriott"), so the menu changes owner mid-list (same URL, phone menu).
- The hotel menu has no "Meetings" or "Weddings" item at NYC Central Park, and `/events/` returns "404 Error" (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/events/). Zadún does have "Meetings" and "Weddings" items (https://www.ritzcarlton.com/en/hotels/sjdzr-zadun-los-cabos-a-ritz-carlton-reserve/overview/).

### 5. Labels and microcopy: score 6/10
- Good, specific actions: "View Rates", "Book a Table", "Book Spa Services", "Book a Room Block", "Submit Your Request". Destination actions name the place: "Celebrate in Pune", "Meet in Riyadh", "Live in Hanoi" (https://www.ritzcarlton.com/en/hotels-and-resorts/meetings-and-celebrations/weddings/, https://www.ritzcarlton.com/en/residences/).
- The overview page leans on generic "Learn More" (about 8 times) and "Explore More" (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/).
- "Discover Spa" goes to `/experiences/`, not to the hotel's `/spa/` page (same URL, link list).
- Typos on live pages:
  - "The Ritz-Carlon, Berlin" (https://www.ritzcarlton.com/en/)
  - "The Ritz-Carlton New York, Central places you close to the heart of Broadway" (NYC overview)
  - "The Ritz-Carlton, Fukoka" and "tennis courses" (https://www.ritzcarlton.com/en/residences/)
  - spa image alt text "woman in spa relaxation ro sitting" (NYC overview)
- The hotel hamburger's accessible name is "Menu text", a leftover placeholder (NYC overview).

### 6. Place cards: score 8/10
- Reserve cards follow small caps location → serif name → one line → underlined action exactly: "JIUZHAIGOU, CHINA" / "Rissai Valley, a Ritz-Carlton Reserve" / "Discover a hidden Himalayan valley of Tibetan villages, mountain lakes and ancient traditions." / "Explore the Reserve" (https://www.ritzcarlton.com/en/reserve/).
- Home and finder carousels use the same card shape, but the eyebrow is a theme or award: "ALPINE HOLIDAY TRADITIONS" / "The Ritz-Carlton, Bachelor Gulch" / one line / "Explore More" (https://www.ritzcarlton.com/en/, shots/ritz-carlton-home-carousel-desktop.png), and "THREE MICHELIN KEYS" / "Nekajui, a Ritz-Carlton Reserve" (https://www.ritzcarlton.com/en/hotels-and-resorts/).
- The finder "OUR COLLECTION" has region tabs: "USA & CANADA", "ASIA & PACIFIC", "CARIBBEAN & LATIN AMERICA", "EUROPE", "MIDDLE EAST & AFRICA". There are "List View" / "Map View" toggles. The list shows a serif state or country heading over plain city links (e.g. "California" → "Half Moon Bay", "Laguna Niguel"…). It has no photos, no sentence and no trip-type filter (https://www.ritzcarlton.com/en/hotels-and-resorts/, shots/ritz-carlton-finder-desktop.png).
- Theme browsing exists under About → Experiences: "Beaches & Pools", "Family", "Golf", "Spa & Wellness" (https://www.ritzcarlton.com/en/about-the-ritz-carlton/experience/).

### 7. Rooms presentation: score 8/10
- The rooms page lists 24 room types. Each row has a photo, an optional tag "ACCESSIBLE OPTIONS", the name, one spec line, and "View Rates" + "View Details". Example spec line: "Park View Room / Guest room, 1 King, Central Park view". There is an "All Rooms" / "Accessible Rooms" filter (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/rooms/).
- "View Details" opens a pop-up with a 6-photo slideshow ("01 / 06"), the spec line as a heading, the amenities sentence including size ("1100sqft/102sqm", Premiere Park View Suite), "View Rates", and tabs "Room Overview" / "Beds and Bedding" (same URL, shots/ritz-carlton-room-details-desktop.png).
- Weakness: size is buried mid-sentence in a run-on amenity list, not shown on the card. The page note says "Please note: all room sizes are approximate." (same URL).
- Signature suites get their own long-form blocks with 5-photo slideshows (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/rooms/signature-suites/).

### 8. Rates and offers: score 4/10
- I found no "from" price on the hotel overview, the rooms page or any room card. Every price path is "View Rates" into the Marriott engine (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/rooms/).
- Offer cards show only a date range and a title, e.g. "JANUARY 15, 2026 - DECEMBER 30, 2026 / Stay & Valet". They link to marriott.com, which returned "Access Denied" to my browser, so the terms were not read (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/).
- There is no brand offers page: https://www.ritzcarlton.com/en/offers/ returns "Page Not Found".
- Points are visible: the "USE POINTS/CERTIFICATES" checkbox (https://www.ritzcarlton.com/en/) and the offer "Earn 5,000 Bonus Points Per Night" (https://www.ritzcarlton.com/en/hotels/sjdzr-zadun-los-cabos-a-ritz-carlton-reserve/overview/).

### 9. Location and getting there: score 7/10
- The sticky "VIEW MAP" opens Google Maps at the hotel's coordinates, and the phone number is always one tap away in the hotel bar (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/).
- "GETTING HERE" gives the address "50 Central Park South, New York, New York, USA, 10019". The "LaGuardia Airport" accordion opens to "Distance from Property: 7.0 Miles", "This hotel does not provide shuttle service.", "Private Transportation;reservation required", "Reservation Required: +1 212-521-6040". "Other Transportation" lists the subway lines "F - 57th Street" and "NRW - 5th Avenue/59th Street" (same URL).
- The pre-arrival page adds "Train: Pennsylvania Station" and "Metro/Subway: F - 57th Street" (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/what-to-expect/).
- The right half of "GETTING HERE" was empty in my capture. It is probably an embedded map that did not load, but I could not confirm (shots/ritz-carlton-hotel-getting-here-desktop.png).

### 10. Experiences and dining: score 8/10
- The dining page gives each restaurant a cuisine eyebrow "AMERICAN", the name "Contour Gastro Lounge And Bar", a sentence, "Everyday: 7:00 AM-12:00 AM", "Dress Code: Smart Casual", "Phone: +1 212-521-6125" and "Book a Table" (OpenTable). It also covers "In-Room Dining" ("24 hours a day"), "Manhattan Minute" ("Daily from 5:15 p.m. to 5:30 p.m.") and a 5-question FAQ. I found no menu link (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/dining/).
- The spa page has "Phone: +1 212-521-6135", "Everyday: 9:00 AM-7:00 PM", "Appointment Required", "Book Spa Services", "Visit Website", and featured treatments with durations ("60 min", "90-minute") but no prices. Fitness and "Movement Studio" are listed as "Open 7 days a week, 24 hours a day" (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/spa/).
- The experiences page covers "Picnic in the Park", "Ritz Kids", "Meet Our Concierge" (Les Clefs d'Or) and fitness (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/experiences/).
- The brand-level "Immersions" page groups experiences into "FAMILY IMMERSIONS" and "CULINARY IMMERSIONS" with films (https://www.ritzcarlton.com/en/immersions/).

### 11. Trust and proof: score 6/10
- The hotel "AWARDS" strip shows three gold-bordered tiles: "2026 Tripadvisor Travelers' Choice Award", "Forbes Five Star", "MICHELIN Key". The intro copy says "Forbes Five-Star and AAA Five Diamond" (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/).
- The finder leads with an "AWARD-WINNING STAYS" carousel whose eyebrows are the awards: "THREE MICHELIN KEYS", "TEXAS'S FIRST FORBES FIVE-STAR" (https://www.ritzcarlton.com/en/hotels-and-resorts/).
- I found no guest review score or review text on the hotel pages. The hotel `/reviews/` page loads with no reviews in it (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/reviews/).
- Loyalty: "Sign in or Join" goes to Marriott Bonvoy (https://www.ritzcarlton.com/en/).

### 12. Policies: score 7/10
- From "Hotel Information": "Check-in: 4:00 pm", "Check-out: 12:00 pm", "Minimum Age to Check In: 21", "Smoke Free Property".
- Pets: "Pets Welcome.", "2 pets, 60 pounds max per room with USD 300 per room fee", "Non-Refundable Pet Fee Per Stay: $300.00".
- Parking: "Valet … Daily: $135.00", "Oversize $165 for 24 hrs", "Garage Clearance 6'2".
- The FAQ repeats the check-in and pet answers in full sentences.
- All of the above: https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/.
- I found no cancellation policy on the overview, rooms, FAQ, Hotel Information or pre-arrival pages. I did not open the "General Information" or "Accessibility Information" accordions.

### 13. Groups and events: score 7/10
- The brand "MEETINGS & CELEBRATIONS" page leads to "Plan Your Gathering" (meetings) and "Begin Your Love Story" (weddings) (https://www.ritzcarlton.com/en/hotels-and-resorts/meetings-and-celebrations/).
- Both the meetings and weddings pages end in "Submit Your Request". It leads to an RFP form that promises "it will be our pleasure to contact you within one business day" (https://www.ritzcarlton.com/en/hotels-and-resorts/meetings-and-celebrations/meetings/, https://www.ritzcarlton.com/en/hotels-and-resorts/meetings-and-celebrations/weddings/rfp/).
- The wedding RFP asks for: up to 3 hotels ("Hotel 1*"), "Event Type" (Reception / Ceremony / Honeymoon), "Estimated Number of Attendees*", "Do you need guest rooms? *", "Preferred Dates*", "Are your dates flexible? *", a full postal address, and "Company/Association*". Making a company field required on a wedding form is odd (same URL).
- A hotel events page shows a stats strip: "6 Event Rooms", "10250 SQ FT Total Event Space", "275 Capacity Largest Space", "4 Breakout Rooms", plus "Capacity Chart | Floor Plans | Equipment and Services" and "Start Your Plan Here". The same page also says the ballroom holds "up to 283 guests", which contradicts the 275 (https://www.ritzcarlton.com/en/hotels/nycro-the-ritz-carlton-new-york-nomad/events/).
- The flagship NYC Central Park has no events page (404, see Navigation). Its rooms page offers "STAY TOGETHER / Book a Room Block / Contact Us to Get Started" (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/rooms/).

### 14. Visual design: score 9/10
- Two typefaces, both measured in the page. Headings are "Caslon540Std" serif, often a small italic eyebrow over a large uppercase heading: "The Season Of Celebration" over "HOLIDAY INDULGENCES". Interface text is "Swiss-721" (a Helvetica-style sans): 13 px bold buttons and letter-spaced uppercase nav (https://www.ritzcarlton.com/en/).
- Colours measured in the page:
  - text #1C1C1C (rgb 28,28,28)
  - white backgrounds
  - one gold accent #916E27 (rgb 145,110,39) for icons, the active tab underline and the slideshow progress fill
  - pale blue panels #E9F1FA
  - black buttons #1C1C1C with square corners and no shadow
  - The Reserve page switches to navy #06182A (https://www.ritzcarlton.com/en/, https://www.ritzcarlton.com/en/reserve/)
- A faint hexagonal line pattern in warm grey sits behind the brand intro on the home page (shots/ritz-carlton-home-intro-desktop.png).
- Lots of white space. Two-column section openers put the heading on the left and the paragraph on the right.

### 15. Mobile: score 7/10
- Phone hotel page: a fixed full-width "RESERVE" bar at the bottom, about 48 px tall. It opens a full-screen sheet with labelled fields and a full-width "View Rates" (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/, shots/ritz-carlton-hotel-phone.png, shots/ritz-carlton-hotel-reserve-panel-phone.png).
- Phone hotel header: a hamburger only. "VIEW MAP" and the phone number are inside the menu, so there is no call button in the header (shots/ritz-carlton-hotel-menu-phone.png).
- Phone home page: the header (hamburger, logo, globe, person icon) scrolls away with the page. No booking button is visible in it, and the search form sits below a hero that fills the first screen (https://www.ritzcarlton.com/en/, shots/ritz-carlton-home-phone.png, shots/ritz-carlton-home-phone-scrolled.png).
- Menu rows are large serif text rows, roughly 80-100 px tall at 2x (shots/ritz-carlton-home-menu-phone.png).

### 16. Brand story: score 8/10
- "Our Legacy" gives dated history: "The Ritz-Carlton, Boston — opened in 1927", "formed in 1983", "By 1992 … 23 properties … Malcolm Baldrige National Quality Award", "more than 100 hotels and resorts", "In 2009 … first Ritz-Carlton Reserve … Phulay Bay", "In 2022, Evrima, the first yacht" (https://www.ritzcarlton.com/en/about-the-ritz-carlton/our-legacy/).
- The About hub opens with "The Gold Standard" and "With a credo and corporate philosophy of unwavering commitment to service" (https://www.ritzcarlton.com/en/about-the-ritz-carlton/).
- Brand line: "Welcome to the world according to The Ritz-Carlton." (https://www.ritzcarlton.com/en/).

## Information matrix
1 Book/Reserve button in the desktop header: 2 (https://www.ritzcarlton.com/en/)
2 Book button stays visible on scroll (sticky): 2 (https://www.ritzcarlton.com/en/ and the hotel bar at https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/)
3 Book button in the phone header: 1. On hotel pages it is a fixed bottom bar, not in the header. On the home page it is only inside the menu (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/)
4 Call/phone button in the phone header: 0. The phone number is inside the hamburger menu only (same URL)
5 Search form: destination field: 2 (https://www.ritzcarlton.com/en/)
6 Search form: dates field: 2 (https://www.ritzcarlton.com/en/)
7 Search form: guests/rooms field: 1. It is in the "Reserve Now" pop-up and the hotel panel, but missing from the inline home search bar (https://www.ritzcarlton.com/en/)
8 Form field labels sit above the box, not only as placeholder: 2. The home date label is only "1 NIGHT" (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/)
9 Top menu has 6 or fewer items: 2 (6 brand items; the hotel menu has 9) (https://www.ritzcarlton.com/en/)
10 Menu labels are plain words (no slogans): 1 ("IMMERSIONS") (https://www.ritzcarlton.com/en/)
11 Browse by trip type or theme: 1. Under About → Experiences ("Beaches & Pools", "Family", "Golf"), not in the finder (https://www.ritzcarlton.com/en/about-the-ritz-carlton/experience/)
12 Places grouped by region: 2 (https://www.ritzcarlton.com/en/hotels-and-resorts/)
13 Location label above place headlines or on cards: 1. Yes on Reserve cards, but theme or award labels on home and finder cards (https://www.ritzcarlton.com/en/reserve/)
14 Cards follow location → name → sentence → action: 1 (same split) (https://www.ritzcarlton.com/en/)
15 Slideshow shows position or progress: 2 ("01 / 06" plus a gold progress line) (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/)
16 Room photos per room type: 2 (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/rooms/)
17 Room size shown: 1. In the "View Details" pop-up only ("1100sqft/102sqm") (same URL)
18 Bed type and occupancy shown per room: 1. Bed type is on every card ("1 King, Sofa bed"). I saw no maximum-occupancy number on cards (same URL)
19 "From" price or member rate shown before the booking engine: 0 (same URL)
20 Offers page with plain terms: 1. Offer cards with dates only, no brand offers page, terms on marriott.com not readable (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/)
21 Map or address on the hotel page: 2 (same URL)
22 Airport or transport directions: 2 (same URL)
23 Dining page per hotel with menus or hours: 2 (hours, dress code, phone; no menus) (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/dining/)
24 Spa/wellness page: 2 (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/spa/)
25 Guest reviews or rating shown: 0. Awards only (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/reviews/)
26 Check-in and check-out times: 2 (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/)
27 Cancellation policy findable before booking: 0 (same URL; two accordions not opened, see Could not check)
28 Weddings/meetings enquiry form: 2 (https://www.ritzcarlton.com/en/hotels-and-resorts/meetings-and-celebrations/weddings/rfp/)
29 Brand story or history page: 2 (https://www.ritzcarlton.com/en/about-the-ritz-carlton/our-legacy/)
30 Language or currency switch: 2 for language: English, Deutsch, Español, Français, Português, 日本語, 简体中文 on hotel pages. I did not check currency (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/)

## Best at
- The sticky hotel bar: hotel name, "VIEW MAP", phone and "RESERVE" in one strip that never leaves (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/).
- A booking panel that unfolds in place with labelled fields, and becomes a full-screen sheet on the phone (same URL).
- Room list as name plus one spec line, with a detail pop-up holding photos, size and bedding (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/rooms/).
- Real policy facts on the hotel page: check-in/out times, pet fee, parking price, airport distance (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/).
- A restrained type and colour system: serif headings, sans UI, one gold accent, square black buttons (https://www.ritzcarlton.com/en/).

## Copy for Sthenara
- A sticky hotel bar with name, map link, phone and one book button: the top of every hotel page, and the bottom bar on phone (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/).
- Small-caps labels above the value, with one underline instead of boxes, and the night count inside the label "DATES (1 NIGHT)": booking panels (same URL).
- A room card with the name, one spec line ("Guest room, 1 King, Central Park view"), "View Rates" and "View Details", plus an "Accessible Rooms" filter: the rooms page (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/rooms/).
- An airport accordion with distance, shuttle yes/no and the transfer phone number: the location section (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/).
- A restaurant block with cuisine eyebrow, hours, dress code, phone and "Book a Table": the dining page (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/dining/).

## Weak spots
- No "from" price anywhere before the Marriott engine, and offer cards show dates but no price or terms (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/rooms/).
- No guest reviews or rating, and the hotel `/reviews/` page is empty (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/reviews/).
- The booking button label changes ("Reserve Now" / "Reservations" / "RESERVE"), and the phone home page has no book button or sticky header (https://www.ritzcarlton.com/en/reserve/, https://www.ritzcarlton.com/en/).
- Room size is hidden inside a run-on amenity sentence in a pop-up (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/rooms/).
- Typos and leftover labels: "Ritz-Carlon, Berlin", "Central places you", "Fukoka", "tennis courses", "Menu text" (https://www.ritzcarlton.com/en/, https://www.ritzcarlton.com/en/residences/).
- The flagship hotel has no events page (404). On another hotel's events page, the capacity contradicts itself: "275" against "up to 283 guests" (https://www.ritzcarlton.com/en/hotels/nycro-the-ritz-carlton-new-york-nomad/events/).
- The wedding enquiry form requires "Company/Association*" and a full postal address (https://www.ritzcarlton.com/en/hotels-and-resorts/meetings-and-celebrations/weddings/rfp/).
- No cancellation policy found before booking (https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/).

## 15 things to copy
1. **Sticky hotel bar.** One strip holds the hotel name (serif, left), a gold pin + "VIEW MAP", a gold phone icon + the number, and a solid black "RESERVE ⌄" (right). It is the only part of the header that stays on scroll. https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/
2. **Booking panel that unfolds in place.** "RESERVE ⌄" drops a full-width row: "DATES (1 NIGHT)" → "ROOMS & GUESTS" → "SPECIAL RATES" → "View Rates". It uses no pop-up and no page change. Same URL.
3. **Full-screen booking sheet on phone.** A fixed full-width bottom bar "RESERVE" opens a sheet with a back arrow, the same three labelled fields, and a full-width "View Rates" pinned at the bottom. Same URL at 390 px.
4. **Label style.** Small letter-spaced caps label above, a large value below, one thin underline, and a gold chevron or arrow. The night count lives inside the label "DATES (1 NIGHT)", so guests see the length of stay without counting. Same URL.
5. **Two-level desktop header that collapses.** The utility row ("English", "Sign in or Join") hides on scroll. The main menu and the black "Reserve Now" stay. https://www.ritzcarlton.com/en/
6. **Slideshow position plus progress.** "‹ Previous", a thin line with a gold fill, "Next ›", and a zero-padded counter "01 / 06" under it. The same pattern is reused for hero, rooms, offers and Reserve cards. https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/
7. **Place card.** A white card overlapping a large photo, with a thin gold outline. Small caps location "JIUZHAIGOU, CHINA", serif name, one sentence, underlined action "Explore the Reserve". https://www.ritzcarlton.com/en/reserve/
8. **Section opener.** An italic serif eyebrow over a large uppercase serif heading on the left, and a short paragraph plus one outlined button on the right. Example: "The Journey" / "OF A LIFETIME" + "Explore Ritz-Carlton Reserve". https://www.ritzcarlton.com/en/
9. **Room list row.** Photo, an optional "ACCESSIBLE OPTIONS" tag, the name, one spec line ("1 Bedroom Suite, 1 King, Sofa bed, Central Park view"), then "View Rates" (solid) + "View Details" (outlined). There is an "All Rooms / Accessible Rooms" filter above. https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/rooms/
10. **Room detail pop-up.** Photo slideshow "01 / 06", the spec line as heading, an amenity text with size "1100sqft/102sqm", "View Rates" beside it, and tabs "Room Overview" / "Beds and Bedding". Same URL. Copy the structure, but put size on its own line.
11. **Getting-here accordions.** Address and phone, then one row per airport. Each opens to "Distance from Property: 7.0 Miles", shuttle yes/no, and a transfer phone. "Other Transportation" lists subway lines. https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/overview/
12. **Policy block written as facts.** "Check-in: 4:00 pm", "Check-out: 12:00 pm", "Minimum Age to Check In: 21", the pet fee and the parking fee, repeated as plain FAQ answers. Same URL. Add cancellation, which Ritz-Carlton lacks.
13. **Restaurant block.** Cuisine eyebrow "AMERICAN", name, one sentence, then "Everyday: 7:00 AM-12:00 AM", "Dress Code: Smart Casual", "Phone:", and "Book a Table". https://www.ritzcarlton.com/en/hotels/nyccp-the-ritz-carlton-new-york-central-park/dining/
14. **Events stats strip and enquiry promise.** Four big numbers ("6 Event Rooms", "10250 SQ FT Total Event Space", "275 Capacity Largest Space", "4 Breakout Rooms"), links "Capacity Chart | Floor Plans | Equipment and Services", and an RFP form that promises a reply "within one business day". https://www.ritzcarlton.com/en/hotels/nycro-the-ritz-carlton-new-york-nomad/events/ and https://www.ritzcarlton.com/en/hotels-and-resorts/meetings-and-celebrations/meetings/
15. **Enquiry form field style.** An outlined box with the label in the top border, "*" for required, numbered italic section headings ("1.Ritz-Carlton Properties of Interest"), and red inline errors under the field on blur ("First Name is required", "Please enter valid email address"). https://www.ritzcarlton.com/en/hotels-and-resorts/meetings-and-celebrations/weddings/rfp/

## Could not check
- The home and Reserve hero videos (Brightcove) never played in the automated browser, so the moving first screen was not seen.
- Offer terms and prices: marriott.com offer pages returned "Access Denied" (e.g. https://www.marriott.com/offers/stay-valet-off-207671/nyccp-the-ritz-carlton-new-york-central-park).
- Whether an embedded map renders in "GETTING HERE" (the area was empty in my captures).
- The desktop menu dropdowns did not open on hover. The sub-menu labels come from the header code and the phone menu.
- The "General Information" and "Accessibility Information" accordions were not opened. A cancellation note could sit there.
- Currency switch, the booking engine past "View Rates" / "Find Hotels" (not submitted), and whether a maximum occupancy appears in the "Beds and Bedding" tab.
- Yachts (separate domain https://www.ritzcarltonyachtcollection.com/) was read lightly. Its header has "Sign in", a phone number (it appeared localised to the visitor), "YACHTS", "DESTINATIONS", "YOUR EXPERIENCE", "PLAN YOUR VOYAGE", "REQUEST A CALL", and a voyage search "DESTINATIONS" / "DATES" / "DURATION". Its copy still says "our 2025 summer itineraries". Its screenshot timed out.
- Residences landing (https://www.ritzcarlton.com/en/residences/) was read from text only. Its cards read status "SELLING NOW" → name → one line → "Live in Hanoi".
