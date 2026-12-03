# Unplugged (https://unplugged.rest)
How it was read: live, 1 Dec 2026. Text from WebFetch, plus raw HTML pulled with curl. The FAQ answers sit in the page's embedded Next.js data, not in the visible HTML, so they were taken from there. Layout was checked in a live headless browser (Playwright Chromium) at desktop 1440x900 and phone 390x844 (iPhone 13 emulation). Screenshots are in `research/shots/unplugged-*.png`, and a `.txt` sidecar next to each lists header items, sticky elements and button positions. The date picker and "Where?" dropdown did not open in the headless browser, so the inside of the picker was not seen. No booking was submitted.
What it is: a UK digital-detox cabin brand founded in 2020. The cabins are off-grid (solar, wood burner, phone lockbox, a Nokia and no wifi) and sit on landowners' land 1-2 hours from UK cities. Every stay is 3 or 4 nights and most cabins sleep 2. It also links to a Spanish sister site.
Owner's claims checked (Unplugged is not in the owner's ranking, so only the shared-pattern claims are tested here):
- "One main booking button always in the same place": **confirmed on most pages, with one gap.** "Book a stay" sits top right in a sticky header on desktop (https://unplugged.rest/), and the phone header shows "Book" (https://unplugged.rest/). The search page has no Book button in its header (https://unplugged.rest/cabins, screenshot unplugged-booking-desktop.png). Cabin pages add a second sticky bar at the bottom of the screen: "Barclay  Stays are 3 or 4 nights  Check dates" (https://unplugged.rest/cabins/barclay).
- "Every form field labelled above the box": **corrected (partly true).** The home search shows icon plus placeholder-style text ("Where?", "When?", "2 Guests"), with no label above the box (https://unplugged.rest/). The cabin-page date box does have small labels "Check in" / "Check out" above "Add date" (https://unplugged.rest/cabins/barclay).
- "Short top menu of 3-6 plain words": **confirmed.** The menu has 6 items, "About", "Locations", "Cabin Collections", "Cabin Quiz", "Landowners" and "Gift a stay", plus the button "Book a stay" (https://unplugged.rest/).
- "Place cards: location, then name, then one sentence, then one action": **corrected.** Cards run name, then "Porlock, Somerset | Sleeps 2", then 4 tags ("Sea views", "Dog friendly", ...). They carry no sentence, and the whole card is the link (https://unplugged.rest/). Search-result cards add dates, a price and a "Book these dates" link (https://unplugged.rest/cabins).

## Evidence by dimension
### 1. First screen: score 8/10
- Headline "No screens, no scrolling, no emails. Just offline cabins in nature". Subline "Lock your phone away and switch off at your own digital detox cabin, hidden in the middle of nature. Just 1-2 hours from city life." (https://unplugged.rest/)
- The search bar sits in the hero, and a rating strip "4.8 from 2120 reviews" shows inside the first screen on desktop and phone (https://unplugged.rest/, shots unplugged-home-desktop.png / -phone.png).
- A promo strip runs above the hero: "ENDS TOMORROW: 20% off stays & gift cards →" (https://unplugged.rest/)
### 2. Booking entry: score 8/10
- Desktop header button "Book a stay" → /cabins. The header is `position: sticky` and stays visible on scroll (https://unplugged.rest/, unplugged-home-desktop-scrolled.txt).
- Hero form fields are "Where?", "When?", "2 Guests" and the button "Find your escape". On phone this collapses to a single pill, "Start your search" (https://unplugged.rest/).
- The search page repeats the form with the button "Search", plus "Filters", "Last minute" and "Hide map" (https://unplugged.rest/cabins).
- The cabin page has a booking box "Choose your dates" / "All stays are 3 or 4 nights", fields "Check in" and "Check out", and the button "Check dates". A sticky bottom bar repeats "Check dates". The price text reads "Choose dates to see price" (https://unplugged.rest/cabins/barclay).
### 3. Form labels: score 5/10
- Home search: icon plus placeholder-style text, no label above the box (https://unplugged.rest/).
- Cabin page: small labels "Check in" / "Check out" sit inside the box, above the value "Add date" (https://unplugged.rest/cabins/barclay, unplugged-cabin-dates-desktop-1.png).
- Error text: not checked (no booking submitted, and the picker did not open in headless).
### 4. Navigation: score 7/10
- The menu has 6 items plus a button. "Cabin Collections" opens a dropdown (dog-friendly, woodland, hot tubs, sea-view, duo cabins, per the nav data) (https://unplugged.rest/).
- "Landowners" in the guest menu is unusual: it is a supply-side link sitting in the main nav (https://unplugged.rest/got-land).
- The phone header carries only the logo, "Book" and "Open menu" (https://unplugged.rest/).
### 5. Labels and microcopy: score 8/10
- Card tags are concrete facts: "1hr from London", "75 mins from London", "Dog friendly", "No dogs", "Fully enclosed", "Hot tub" (https://unplugged.rest/).
- Plain rules sit at the point of booking: "All stays are 3 or 4 nights" and "Exact location sent after you book" (https://unplugged.rest/cabins/barclay).
- The site contradicts itself on the offer deadline. The home banner says "ENDS TOMORROW" on 1 Dec 2026 (https://unplugged.rest/), but the offer page says "Ends Tuesday 1st December at 11.59pm" (https://unplugged.rest/black-friday-2026). The search page says "20% OFF stays before April '27 with code: UPMBF2026" (https://unplugged.rest/cabins).
### 6. Place cards: score 7/10
- Card order is name ("Barclay"), then location ("Porlock, Somerset | Sleeps 2"), then tags, then a heart (save) icon. There is no sentence (https://unplugged.rest/).
- Location chips across the top: "London", "Bristol", "Birmingham", "Wales", "Hot tub", "Dog-friendly" (https://unplugged.rest/).
- The locations page splits into "Escape from" (8 cities) and "Escape to" (12 regions). It has no per-card sentence or drive time (https://unplugged.rest/cabin-locations).
- City page groups cards as "North of London" / "South of London" / "West of London" / "Map view" (https://unplugged.rest/locations/london).
- Search-result card: "Russell / Exmoor, Devon | Sleeps 2 / 2hrs from Bristol / Dog friendly / ... / 1st - 4th Dec / Tue - Fri, 3 nights / £465 / Book these dates" (https://unplugged.rest/cabins, unplugged-booking-desktop.png).
### 7. Rooms (cabin) presentation: score 7/10
- Gallery of 5 photos up front with "+7" and "Show all photos". "PERFECT FOR 2 GUESTS" (https://unplugged.rest/cabins/barclay).
- Amenities have icons: "Luxury king size bed with Piglet bedding", "Well equipped kitchen", "Hot shower, towels and toiletries", "Eco-composting toilet", "Wood burning stove", "Phone lockbox", "Instant camera with 10 pack of film". Behind them: "Show all 13 amenities" and "See full inventory" (https://unplugged.rest/cabins/barclay).
- The cabin-type page has labelled interior photos: "Dual gas hob, mini fridge", "Super comfy double or king-size bed", "Hot (and powerful) shower ... eco toilet" (https://unplugged.rest/about-the-cabins).
- Cabin size (sqm) is not shown on the cabin page or the about-the-cabins page (looked).
### 8. Rates and offers: score 7/10
- No "from" price on cabin pages: "Choose dates to see price" (https://unplugged.rest/cabins/barclay). The search listing shows totals for real dates, e.g. "£465" and "£430" for 3 nights (https://unplugged.rest/cabins).
- Gift prices are plain: "Any amount | from £100", "Midweek Stay | £420", "Weekend stay | £510" (https://unplugged.rest/gift-vouchers).
- Membership: "Only £90 /year", "15% off all full-price stays", "30% off newly launched cabins with 24 hour priority booking access" (https://unplugged.rest/memberships).
- The offer page has plain terms: "checking in on or before 31st March 2027", "Does not apply to extras" (https://unplugged.rest/black-friday-2026).
### 9. Location and getting there: score 8/10
- A general-area map: "The map shows the general area, not the exact spot. We'll send you the cabin's location after you book." (https://unplugged.rest/cabins/barclay)
- Getting there: "The closest train station is Taunton, which is about 1 hour away", "a steep 80m walk (maybe even classed as a hike) from the parking spot", "Bristol 2hrs / London 3hrs 40 mins" (https://unplugged.rest/cabins/barclay).
- FAQ: "a 5-30 minute taxi ride from the station"; "every cabin has a dedicated parking space for 1 or 2 cars"; "You will have a GooglePin to the parking/drop-off spot"; Turo "30% discount" (https://unplugged.rest/faqs).
### 10. Experiences and dining: score 7/10
- "Our highlights": "Beaches & Sauna" ("a wood-fired barrel sauna pops up every Monday and Friday"), "Exmoor National Park", "Great Pub Grub", "Locanda On The Weir" (https://unplugged.rest/cabins/barclay).
- Offline kit is presented as the experience: "Phone Lockbox", "Replacement Nokia ... And yes, it does have Snake!", "Map & Compass", "Conversation Cards" (https://unplugged.rest/about-the-cabins).
- Hampers only at some cabins: "You can add a breakfast hamper to Frank, Monty and Otto" (https://unplugged.rest/faqs).
### 11. Trust and proof: score 8/10
- "4.8 from 2120 reviews" (home) against "Rated 4.8* and loved by over 15,000 guests" (home section). These are two different measures; both are recorded (https://unplugged.rest/).
- Per-cabin reviews are dated and named: "4.8 · 13 reviews", "Ben, Guest at Barclay ... Nov 11, 2026" (https://unplugged.rest/cabins/barclay).
- Press logos: Telegraph, ITV News, Independent, Cosmopolitan, The Times (https://unplugged.rest/about-the-cabins).
- The site contradicts itself on size: "over 50 locations" (https://unplugged.rest/cabin-locations), "60+ cabins, 87% occupancy year-round" (https://unplugged.rest/got-land), "We have 40 beautiful cabins" (https://unplugged.rest/unplugged-out-of-office).
### 12. Policies: score 8/10
- "Check-in is at 3pm and check-out is at 10am", with early/late as paid add-ons at some cabins (https://unplugged.rest/faqs).
- Cancellation tiers: "28 days or more away ... full refund"; "14 to 27 days ... Move your stay ... or Receive a voucher"; "less than 14 days ... not able to cancel or amend"; "48 hour cooling off period" (https://unplugged.rest/faqs).
- Dogs: "Just add your dog to your booking at checkout (£40)". Deposit: "50% deposit if check-in is more than 14 days away" (https://unplugged.rest/faqs).
- Terms: "we may charge £25 per hour" for extra cleaning, and "£18" to post left items (https://unplugged.rest/terms-and-conditions).
- Wheelchair: "our cabins are unfortunately not accessible by wheelchair" (https://unplugged.rest/faqs).
### 13. Groups and events: score 4/10
- "Unplugged Out of Office" sells stay vouchers for employers: "Employees receive a unique code to book their 3 or 4 night stay at any cabin". It ends with "Let us know a few details about your company". The form was not in the server HTML, so it was not seen (https://unplugged.rest/unplugged-out-of-office).
- Groups: "our duo cabins Gruff & Basil are in the same meadow" (https://unplugged.rest/faqs). No weddings or events offer.
### 14. Visual design: score 8/10
- Warm cream paper-texture background, serif display headings (QuincyCF) with a sans body (Plus Jakarta Sans), dark-green and mustard accents, rounded cards and pill buttons (https://unplugged.rest/, unplugged-home-desktop.png, unplugged-booking-desktop.png).
- On a fresh load the cabin page's large photo grid partly rendered blank in headless; the main image loaded (unplugged-cabin-desktop.png).
### 15. Mobile: score 6/10
- The phone header is sticky with "Book" (72x40 px) and a 40x40 menu. There is no call button, only a floating "Chat to us" (https://unplugged.rest/, unplugged-home-phone.txt).
- Cabin page: sticky bottom bar "Check dates" plus an in-page jump bar "INCLUDED / LOCATION / DATES / FAQS / REVIEWS" (https://unplugged.rest/cabins/barclay, unplugged-cabin-phone-scrolled.txt).
- Horizontal overflow: at 390px the home page measured `scrollWidth` 511 against a 390 viewport, and the chat bubble sat at x=447, off-screen. This was seen in emulation only, not on a real device (https://unplugged.rest/).
### 16. Brand story: score 8/10
- "We're Hector and Ben ... We were victims of burn out ... clocking up 11 hours of screen time a day ... And so Unplugged was born in 2020" (https://unplugged.rest/our-story).
- One clear promise everywhere: "Lock your phone away", reached through a "3 or 4 night digital detox" (https://unplugged.rest/about-the-cabins).

## Information matrix
1 Book/Reserve button in the desktop header: 2 (https://unplugged.rest/) "Book a stay" (missing in header on https://unplugged.rest/cabins)
2 Book button stays visible on scroll (sticky): 2 (https://unplugged.rest/) sticky header, plus sticky "Check dates" bar on cabin pages (https://unplugged.rest/cabins/barclay)
3 Book button in the phone header: 2 (https://unplugged.rest/) "Book"
4 Call/phone button in the phone header: 0 (https://unplugged.rest/) only "Chat to us"
5 Search form: destination field: 2 (https://unplugged.rest/) "Where?"
6 Search form: dates field: 2 (https://unplugged.rest/) "When?"
7 Search form: guests/rooms field: 2 (https://unplugged.rest/) "2 Guests"
8 Form field labels above the box: 1 (https://unplugged.rest/cabins/barclay labelled "Check in"; https://unplugged.rest/ placeholder-style only)
9 Top menu has 6 or fewer items: 2 (https://unplugged.rest/) 6 plus button
10 Menu labels are plain words: 2 (https://unplugged.rest/)
11 Browse by trip type or theme: 2 (https://unplugged.rest/) "Cabin Collections", "Hot tub", "Dog-friendly", couples/solo pages
12 Places grouped by region: 2 (https://unplugged.rest/cabin-locations; https://unplugged.rest/locations/london "North/South/West of London")
13 Location label above place headlines or on cards: 2 (https://unplugged.rest/) "Porlock, Somerset"
14 Cards follow location → name → sentence → action: 1 (https://unplugged.rest/) name → location → tags; no sentence
15 Slideshow shows position or progress: 1 (https://unplugged.rest/) dots only; cabin gallery "+7" (https://unplugged.rest/cabins/barclay)
16 Room photos per room type: 2 (https://unplugged.rest/cabins/barclay)
17 Room size shown: 0 (https://unplugged.rest/cabins/barclay; https://unplugged.rest/about-the-cabins)
18 Bed type and occupancy shown: 2 (https://unplugged.rest/cabins/barclay) "Luxury king size bed", "PERFECT FOR 2 GUESTS"
19 "From" price before the booking engine: 1 (https://unplugged.rest/cabins) "£465" for dated 3-night slots; cabin page "Choose dates to see price"
20 Offers page with plain terms: 2 (https://unplugged.rest/black-friday-2026)
21 Map or address on the hotel page: 1 (https://unplugged.rest/cabins/barclay) general-area map, exact spot after booking
22 Airport or transport directions: 2 (https://unplugged.rest/cabins/barclay; https://unplugged.rest/faqs)
23 Dining page with menus or hours: 1 (https://unplugged.rest/cabins/barclay) local pubs in "Our highlights"; hampers in FAQ
24 Spa/wellness page: 1 (https://unplugged.rest/) Helix "Wellbeing Cabin / Sauna & ice bath"; hot-tub collection
25 Guest reviews or rating shown: 2 (https://unplugged.rest/cabins/barclay)
26 Check-in and check-out times: 2 (https://unplugged.rest/faqs) "3pm" / "10am"
27 Cancellation policy findable before booking: 2 (https://unplugged.rest/faqs)
28 Weddings/meetings enquiry form: 1 (https://unplugged.rest/unplugged-out-of-office) business voucher enquiry; form not seen in HTML
29 Brand story or history page: 2 (https://unplugged.rest/our-story)
30 Language or currency switch: 0 (https://unplugged.rest/) only a footer link "Unplugged Spain" to another site
31 Map or list of all cabin locations: 2 (https://unplugged.rest/cabin-locations list; https://unplugged.rest/cabins "Hide map")
32 Cabin spec shown: 2 (https://unplugged.rest/cabins/barclay; https://unplugged.rest/faqs "powered by solar", "only USB charging points"; https://unplugged.rest/got-land "Mains water, the rest is off-grid")
33 Exact location revealed before booking: 1 (https://unplugged.rest/cabins/barclay) town and area map before; "Exact location sent after you book"
34 Self check-in / how arrival works explained: 2 (https://unplugged.rest/faqs) "self check-in", welcome guide, "GooglePin"
35 Pet policy on the cabin or booking page: 2 (https://unplugged.rest/cabins/barclay; fee "£40" in https://unplugged.rest/faqs)
36 Gift cards or gifting: 2 (https://unplugged.rest/gift-vouchers)
37 "What to bring" / packing list: 2 (https://unplugged.rest/faqs) "What do I need to bring?" plus "a full recommended packing list" in the welcome guide
38 Distance or drive time on location cards: 2 (https://unplugged.rest/) "1hr from London", "2hrs from Manchester"

## Best at
- Drive time as a card tag ("1hr from London", "1hr 30 from Cardiff"), so the location question is answered on the card (https://unplugged.rest/).
- The "secret but not scary" location pattern: the town and a general-area map before booking, the exact pin after, said in plain words (https://unplugged.rest/cabins/barclay).
- One fixed stay rule shown at the booking box: "All stays are 3 or 4 nights" (https://unplugged.rest/cabins/barclay).
- A complete first-timer FAQ in 9 groups (cabin, phone, travel, prep, check-in, dogs, cancellation, deposits) (https://unplugged.rest/faqs).
- A landowner page that explains the movable-cabin supply model step by step (https://unplugged.rest/got-land).

## Copy for Sthenara
- **Drive-time tags on cabin and location cards** ("1hr from London"), with location chips by departure city ("London", "Bristol") above the grid. Applies to home and the locations finder (https://unplugged.rest/).
- **Location disclosure line plus general-area map** on each cabin page: "The map shows the general area, not the exact spot. We'll send you the cabin's location after you book." Applies to the location block of a cabin or site page (https://unplugged.rest/cabins/barclay).
- **"Getting to [cabin]" block** with nearest station and time, walk from parking in metres, and "Travelling from" city drive times. Applies to the location section (https://unplugged.rest/cabins/barclay).
- **Search results that show real dated slots with a total price** ("1st - 4th Dec / Tue - Fri, 3 nights / £465 / Book these dates") instead of a bare "from" price. Applies to the booking results page (https://unplugged.rest/cabins).
- **Cabin-type page with labelled interior photos** (kitchen, bed, shower and toilet, desk), plus a full inventory page. This lets a small brand show the same cabin once rather than per site. Applies to a "The cabin" page (https://unplugged.rest/about-the-cabins).

## Weak spots
- No cabin size anywhere, so a guest cannot compare space (https://unplugged.rest/cabins/barclay).
- The home search uses placeholder-style text with no visible labels (https://unplugged.rest/).
- Cards carry no one-line description, and some tags are cut off ("Easy by train and ta…") (https://unplugged.rest/locations/london).
- Inconsistent counts: "over 50 locations", "60+ cabins", "40 beautiful cabins" (https://unplugged.rest/cabin-locations, https://unplugged.rest/got-land, https://unplugged.rest/unplugged-out-of-office).
- The deadline copy conflicts ("ENDS TOMORROW" against "Ends Tuesday 1st December") (https://unplugged.rest/, https://unplugged.rest/black-friday-2026).
- The phone layout overflowed horizontally (511px content in a 390px viewport) in emulation (https://unplugged.rest/).
- No phone/call option in the header, only chat (https://unplugged.rest/).

## Could not check
- The inside of the date picker and "Where?" dropdown, availability calendar contents, guest/dog selectors in checkout, and error messages. The pickers did not open in headless, and no booking was submitted.
- Whether the "Map view" on location pages and the /cabins map render pins. The map is drawn client-side and the tiles did not render in the screenshot (https://unplugged.rest/locations/london, https://unplugged.rest/cabins).
- The Out of Office enquiry form fields (client-rendered).
- Whether cabins are ever moved between sites. The site does not say so. It says only that cabins are delivered onto landowners' land on "a 6 year lease": "We deliver, level and connect the cabin, and build the deck" (https://unplugged.rest/got-land), and "built with the circular economy approach so the building can live many lives" (https://unplugged.rest/faqs).
- Real-device phone rendering (emulation only). The London page timed out once in the browser and was read from its HTML instead.
