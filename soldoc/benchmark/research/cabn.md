# CABN (https://cabn.life)

How it was read: live, on 1 Dec 2026. I fetched the raw HTML with curl and WebFetch, and used a live headless Chrome 158 with screenshots at 1440x900 desktop and 390x844 phone (mobile emulation). The RoomStay booking engine loaded fully, as far as the date picker; I submitted nothing. Screenshots are in `research/shots/cabn-*.png`: home desktop/phone, home scrolled desktop/phone, full home page, location page desktop/phone/scrolled phone, booking engine desktop/phone, and the full cabin page.

What it is: a South Australian brand of off-grid, architect-designed tiny cabins ("CABN", "CABN X", "CANVS" canvas pavilions). It places its cabins on land leased from private landowners. The footer says "CABN offers 39 unique stays across 8 South Australian locations." (https://cabn.life/faqs/). The site is WordPress/Elementor, with a RoomStay booking engine for each location.

### Movable cabins, landowner partnership, cabin sales (asked by the brief)
- **Movable: yes, stated as an operating fact. It is not a marketing feature.** The FAQ, under the cancellation policy, says: "We lease land from private landowners in Australia. Occasionally leases end, regulations change or property suitability changes and we may need to move a CABN to a new location. Therefore, when booking, we cannot guarantee a specific location. If there is a change of location, you will receive an email letting you know in advance." (https://cabn.life/faqs/). The About page says: "Prefabrication reduces the environmental impact of construction and limits the need for heavy machinery on-site." (https://cabn.life/about-cabn/). The Terms call each cabin "the tiny house" (https://cabn.life/terms-of-use/). The host page and the cabin pages never use the words "movable", "relocatable" or "transportable".
- **Landowner partnership: yes, with its own page and enquiry form.** The page is titled "Let's Collaborate - CABN Hosting Opportunities" (https://cabn.life/host-a-cabn/). Exact lines from it:
  - "We supply the CABNs and all associated infrastructure such as solar and water—and can even help prepare the site"
  - "The CABN team handles all guest inquiries and bookings, managing every step of the customer journey"
  - "We manage any required approvals"
  - "Land that's usually within 1–3 hours of a major city"
  - "We maintain annual occupancy of over 90% through offering desirable accommodation experiences"
  - The form asks: "Does anyone currently live on your property?", "Vehicle Access", "Are you interested in servicing or cleaning the CABNs after guests?" and "Could your site feature more than 4 CABNs?"
  - The page states no revenue split.
- **Sells cabins: no.** The FAQ says: "Can I purchase a CABN? No, unfortunately we do not manufacture our CABNs for private sale. We purely build for our Australian owned accommodation business." (https://cabn.life/faqs/)

Owner's claims checked: CABN is not in the owner's ranking. I checked the owner's four claimed shared patterns against this site:
- "One main booking button always in the same place": **confirmed.** "BOOK NOW" sits top right on every page and stays fixed on scroll, on desktop and phone (shots/cabn-home-scrolled-desktop.png, shots/cabn-location-scrolled-phone.png; https://cabn.life/).
- "Every form field labelled above the box": **corrected (partly).** The booking engine uses "Arrival > Departure" and "Adults / Children" steppers with labels beside the box, and "Promo Code" is placeholder-only (shots/cabn-booking-desktop.png). The group form labels two separate fields both as "date" (https://cabn.life/cabn-group-accommodation/).
- "Short top menu of 3-6 plain words": **confirmed, with one jargon item.** The menu is "Locations", "CABN Types", "Groups", "About CABN" and "Experiences", plus "GIFT" and "BOOK NOW" (https://cabn.life/).
- "Place cards show location, then name, then one sentence, then one action": **corrected.** Overview cards go: region heading, then name, then "4 x CABNs | From $315 | Sleeps 2 - 4", then a sentence, then two actions, "Book Now" and "More Information" (https://cabn.life/location-overview/).

## Evidence by dimension

### 1. First screen: score 5/10
- On 1 Dec the first screen is a seasonal gift-voucher push, not the product. A rust promo bar reads "20% OFF … Give the full value. Pay 20% less." and the hero reads "Gift nature this Christmas with a CABN voucher" with a button "Click here and save 20% on gift vouchers" (https://cabn.life/; shots/cabn-home-desktop.png).
- What CABN is only appears further down: "Welcome to CABN." "This isn't an escape from life. It's a return to it." (https://cabn.life/).
- At 1440 wide the hero headline sits behind the floating nav bar, and the hero image was still a grey block 12 s after load (shots/cabn-home-desktop.png). In the later full-page capture the image had loaded: an aerial of the Kangaroo Island cabins (shots/cabn-home-full-desktop.png).

### 2. Booking entry: score 7/10
- "BOOK NOW" sits top right in a pale box, next to a black "GIFT" box. It stays fixed on scroll on desktop and phone (https://cabn.life/; shots/cabn-home-scrolled-desktop.png, shots/cabn-location-scrolled-phone.png).
- "BOOK NOW" opens a panel headed "Where will you be found?" that lists locations ("Barossa", "Clare Valley", "Hahndorf", "Kangaroo Island", "Kuitpo Forest", "McLaren Vale", "Seppeltsfield CABN X", "Seppeltsfield CANVS"). Each item leads to that location's booking page (https://cabn.life/).
- The booking engine is RoomStay (https://cabn.life/cabn-hahndorf-booking/#/step/date/). It shows a stepper, "01 Select Date / 02 Choose CABN / 03 Add-Ons / 04 Confirmation", and a two-month calendar with a nightly price under every date ("$325", "$420", "$450"). It also shows "1 Adult, 0 Child, 1 CABN", "From (Per CABN) AU$0" and "Please select your dates" (shots/cabn-booking-desktop.png).
- **The stepper contradicts itself:** desktop shows 4 steps, phone shows "Step 1 of 5" (shots/cabn-booking-phone.png).
- There is no search form on the home page.

### 3. Form labels: score 5/10
- In the booking engine, "Arrival > Departure" heads the date area, and "Adults" / "Children" sit beside +/- steppers. "Promo Code" is a placeholder only (shots/cabn-booking-desktop.png, cabn-booking-phone.png).
- In the desktop capture the Promo Code box overlapped the Adults/Children rows. This may be an animation caught mid-state, so I am not counting it as a confirmed bug (shots/cabn-booking-desktop.png).
- The group form fields are "Name", "Occasion", "Email", "date", "date" and "Message". The two lowercase "date" labels do not say which one is arrival (https://cabn.life/cabn-group-accommodation/).
- I saw no error text, because I submitted nothing.

### 4. Navigation: score 7/10
- The top menu has 5 items, "Locations", "CABN Types", "Groups", "About CABN" and "Experiences", plus the "GIFT" and "BOOK NOW" buttons. Three of the items open dropdowns, with 24 labels in total (https://cabn.life/).
- "CABN Types" is brand jargon. The phone header shows only a small "CABN" logo box, "GIFT" and "BOOK NOW", with no visible hamburger icon (shots/cabn-home-phone.png).

### 5. Labels and microcopy: score 6/10
- The card stat line is excellent: "4 x CABNs | From $315 | Sleeps 2 - 4" (https://cabn.life/location-overview/).
- Vague buttons: "Learn More" on home cards, "LINK HERE" on blog cards, "More Information" (https://cabn.life/).
- The region heading has a typo: "CABN Kuitpo Forrest" (https://cabn.life/location-overview/).
- The FAQ voice is warm and specific, for example "Once you park the car, the off-grid adventure starts on foot." (https://cabn.life/faqs/).

### 6. Place cards: score 7/10
- The locations overview groups cards by region: Hahndorf, Kangaroo Island, Barossa Valley, Clare Valley, Kuitpo Forest and McLaren Vale. Each card has a stat line, a sentence, "Book Now" and "More Information" (https://cabn.life/location-overview/).
- The same page embeds an interactive map from Atlist (`my.atlist.com/map/34d3d6a8…`) under the line "Use the interactive map to explore off-grid cabin stays across South Australia" (https://cabn.life/location-overview/).
- Theme browsing sits under "CABN Types": "All Access CABNs", "Outdoor Baths", "Pet Friendly Stays" (https://cabn.life/cabn-pet-friendly-stays/).
- The home location slider shows one location at a time ("Seppeltsfield, SA" then a "Learn More" button), with arrows and no position counter (shots/cabn-home-full-desktop.png).
- There are no filters.

### 7. Rooms presentation: score 6/10
- Each cabin type has its own page. For example "Hahndorf Family CABN" shows "4 x CABNs | From $315 | Sleeps 2 - 4", a description, an amenity icon grid ("Bunk Bed", "Climate Control", "Indoor Fireplace", "Queen Bed", "Shower", "Solar Power", "Stovetop", "Weber Q" …) and an "Important Information" box. The page has 16 large images (https://cabn.life/accommodation/cabn-hahndorf/; shots/cabn-cabin-full-desktop.png).
- No floor area is given anywhere I looked. A search of the cabin and location pages for "sqm", "m2" and "square" found nothing.
- The FAQ promises parking distances "listed in each profile", but the Hahndorf profile does not show one (https://cabn.life/faqs/ vs https://cabn.life/accommodation/cabn-hahndorf/).

### 8. Rates and offers: score 7/10
- Every card shows a "From" price, and the overview has a Pricing section: "Nightly rates start from $270 and range up to $595, depending on location and amenities." Extra guests cost "$50 per person adult/per night", and "children 12 and under are $30 per person/per night" (https://cabn.life/location-overview/, https://cabn.life/faqs/).
- The calendar shows a price on every date (shots/cabn-booking-desktop.png).
- Mismatch: the Hahndorf cards say "From $315", but the lowest Dec–Jan calendar price was "$325" (https://cabn.life/location/cabn-hahndorf/ vs shots/cabn-booking-desktop.png).
- The Promotions page is stale. In December it reads "Escape this winter." with "Stay Three Nights, Pay for Two" on Kangaroo Island (https://cabn.life/promotions/).
- The gift offer is clear, with a price grid: "$450 gift value Pay $360 Save $90 · 20% off" (https://cabn.life/gift/).

### 9. Location and getting there: score 6/10
- The location page has a data strip: "Location Hahndorf, Adelaide Hills -35.014, 138.799", "9 CABNs", "Distance 25 Minutes East 25 Kilometres from Adelaide CBD". It also embeds an Atlist map (https://cabn.life/location/cabn-hahndorf/; shots/cabn-location-scrolled-phone.png).
- The street address is withheld by design: "Your guest arrival instructions are emailed 10 days prior to your stay, and contain important information including the address, directions to find the hidden location…" (https://cabn.life/faqs/).
- Parking: "Designated car parks are within 50-200 metres of a CABN … CABNs with a longer walk have a cart supplied" (https://cabn.life/faqs/).
- No airport distance is given.

### 10. Experiences and dining: score 5/10
- Each location page has three local experiences, for example "Jurlique Farm Tour", "'A Taste of Hahndorf' Gourmet Food & Wine E-Bike Tour" and "3-Day Hahndorf Immersion" (https://cabn.life/location/cabn-hahndorf/).
- Dining is a single tie-in: "a complimentary glass of local beer or wine with any main meal at the iconic Stanley Bridge Tavern" (https://cabn.life/location/cabn-hahndorf/).
- The stays are self-catering, and the kitchen contents are listed in the FAQ (https://cabn.life/faqs/).

### 11. Trust and proof: score 6/10
- The home page has a reviews carousel with headline, quote, name, month and source, for example "Blissful off grid experience" by Linda S, March 2024, Tripadvisor. The other sources are Google and Booking.com (https://cabn.life/).
- The cabin page has a review widget: "CABN Hahndorf 4.47 191 reviews" (https://cabn.life/accommodation/cabn-hahndorf/; shots/cabn-cabin-full-desktop.png).
- Sustainability counters on the About page: "17,243 kWh" of solar, "62,100 L" of rainwater and "4400" trees planted (https://cabn.life/about-cabn/).
- The host page claims "annual occupancy of over 90%" (https://cabn.life/host-a-cabn/).

### 12. Policies: score 8/10
- Times: "Self-check-in is from 3pm and check out is by 10am" (https://cabn.life/faqs/).
- Cancellation: "Changes can be made at least 30 days prior … Cancellations within 30 days … no rebooking, or credit voucher" (https://cabn.life/faqs/).
- Fees: "$35 booking amendment fee". Bond: "A $250 refundable bond" (https://cabn.life/faqs/).
- Minimum stay: "2 night minimum stay on weekends" (https://cabn.life/faqs/).
- **The pet fee contradicts itself:** the FAQ says "There is a $50 fee per stay", but the Hahndorf location page says "A $40 pet fee per stay applies" (https://cabn.life/faqs/ vs https://cabn.life/location/cabn-hahndorf/).

### 13. Groups and events: score 6/10
- The "CABN Group Accommodation" page has a "Request Group Rates" form and capacities per site, for example "Hahndorf - Adelaide Hills (9 cabins, max 26 people)" and "CABN Kuitpo – Fleurieu Peninsula (3 cabins, Max 12 people)" (https://cabn.life/cabn-group-accommodation/).
- There is a separate Corporate page (https://cabn.life/cabn-corporate/).
- I found no weddings offer.

### 14. Visual design: score 5/10
- Black, cream, lime and rust boxes, with good aerial photography of cabins in the landscape (shots/cabn-home-full-desktop.png).
- The nav is a floating black box that overlaps the hero headline at 1440 wide, and the promo bar pushes everything down (shots/cabn-home-desktop.png).
- The section rhythm feels like a template: blog cards with "LINK HERE".

### 15. Mobile: score 6/10
- The phone header ("CABN" logo box, "GIFT", "BOOK NOW") stays fixed on scroll (shots/cabn-location-scrolled-phone.png).
- The promo bar takes about 90 px of the first phone screen (shots/cabn-home-phone.png).
- The menu toggle is not a recognisable hamburger.
- The phone booking engine is clean: a one-month calendar with prices, and a hamburger menu (shots/cabn-booking-phone.png).

### 16. Brand story: score 6/10
- The About page tells the founder story, "CABN was founded by Michael Lamprell…", then covers sustainability (prefabrication, solar, rainwater) and supplier partners ("Who Gives a Crap", "Zero Co") (https://cabn.life/about-cabn/).
- The brand line is clear: "This isn't an escape from life. It's a return to it." (https://cabn.life/).

## Information matrix
1 Book/Reserve button in the desktop header: 2 (https://cabn.life/ "BOOK NOW")
2 Book button stays visible on scroll: 2 (https://cabn.life/; shots/cabn-home-scrolled-desktop.png)
3 Book button in the phone header: 2 (https://cabn.life/; shots/cabn-home-phone.png)
4 Call/phone button in the phone header: 0 (https://cabn.life/; looked; the booking engine header shows an email, "HELLO@CABN.LIFE", not a phone number)
5 Search form, destination field: 1 (https://cabn.life/; a location list in the BOOK NOW panel, not a field)
6 Search form, dates field: 2 (https://cabn.life/cabn-hahndorf-booking/; a calendar in the engine)
7 Search form, guests/rooms field: 2 (https://cabn.life/cabn-hahndorf-booking/ "Adults", "Children", "Add another CABN")
8 Form labels above or beside the box: 1 (https://cabn.life/cabn-hahndorf-booking/; promo code is placeholder-only; the group form has two "date" fields)
9 Top menu has 6 or fewer items: 2 (https://cabn.life/; 5 items plus GIFT and BOOK NOW)
10 Menu labels are plain words: 1 (https://cabn.life/; "CABN Types" is jargon)
11 Browse by trip type or theme: 2 (https://cabn.life/cabn-pet-friendly-stays/; "Outdoor Baths", "All Access CABNs")
12 Places grouped by region: 2 (https://cabn.life/location-overview/)
13 Location label above place headlines or on cards: 2 (https://cabn.life/location/cabn-hahndorf/ "Hahndorf, Adelaide Hills" above the H1)
14 Cards follow location → name → sentence → action: 1 (https://cabn.life/location-overview/; region heading, then name, stat line, sentence, and two actions)
15 Slideshow shows position: 0 (https://cabn.life/; arrows only)
16 Room photos per room type: 2 (https://cabn.life/accommodation/cabn-hahndorf/)
17 Room size shown: 0 (https://cabn.life/accommodation/cabn-hahndorf/; searched)
18 Bed type and occupancy per room: 2 (https://cabn.life/accommodation/cabn-hahndorf/ "Queen Bed", "Bunk Bed", "Sleeps 2 - 4")
19 "From" price before the booking engine: 2 (https://cabn.life/location-overview/)
20 Offers page with plain terms: 1 (https://cabn.life/promotions/; stale winter offer in December; the gift offer is plain, at https://cabn.life/gift/)
21 Map or address on the hotel page: 1 (https://cabn.life/location/cabn-hahndorf/; map and coordinates, no address by design)
22 Airport or transport directions: 1 (https://cabn.life/location/cabn-hahndorf/ "25 Minutes East"; full directions only by email 10 days before)
23 Dining page per hotel with menus or hours: 0 (https://cabn.life/location/cabn-hahndorf/; self-catering, not applicable)
24 Spa/wellness page: 1 (https://cabn.life/cabn-x/; private saunas in CABN X, no spa page)
25 Guest reviews or rating shown: 2 (https://cabn.life/; https://cabn.life/accommodation/cabn-hahndorf/ "4.47 191 reviews")
26 Check-in and check-out times: 2 (https://cabn.life/faqs/ "3pm", "10am")
27 Cancellation policy findable before booking: 2 (https://cabn.life/faqs/)
28 Weddings/meetings enquiry form: 1 (https://cabn.life/cabn-group-accommodation/; groups and corporate only, no weddings)
29 Brand story or history page: 2 (https://cabn.life/about-cabn/)
30 Language or currency switch: 1 (https://cabn.life/cabn-hahndorf-booking/; "English" and "AUD - Australian Dollars" in the booking engine only)
31 Map or list of all cabin locations: 2 (https://cabn.life/location-overview/; Atlist map and list)
32 Cabin spec shown: 2 (https://cabn.life/faqs/ "What does off grid mean?"; https://cabn.life/location/cabn-hahndorf/ "two-burner gas cooktop, bar fridge, flushing toilet")
33 Exact location before booking (or only after): 2, clearly stated: only after booking, sent 10 days before the stay (https://cabn.life/faqs/ "We keep the exact locations secret until shortly before each stay")
34 Self check-in / how arrival works explained: 2 (https://cabn.life/faqs/ "enter your personalised key code into the door or lock box")
35 Pet policy on the cabin or booking page: 2 (https://cabn.life/accommodation/cabn-hahndorf/ "Important Information"; fee contradiction noted above)
36 Gift cards or gifting: 2 (https://cabn.life/gift/)
37 "What to bring" / packing list: 2 (https://cabn.life/faqs/ "What can I bring to enhance my stay?")
38 Distance or drive time from the nearest city on location cards: 1 (https://cabn.life/location/cabn-hahndorf/ "25 Minutes East"; not on overview cards; the FAQ says "within a one to two-hour drive")

## Best at
- An honest FAQ about running off-grid cabins: bond, fire-danger season, parking distance, power limits ("Appliances that are not included at the CABN can not be used as they will damage the battery") (https://cabn.life/faqs/).
- A card stat line that answers three questions in one row: "4 x CABNs | From $315 | Sleeps 2 - 4" (https://cabn.life/location-overview/).
- The location fact strip: coordinates, weather, number of cabins, "25 Minutes East" (https://cabn.life/location/cabn-hahndorf/).
- A secret location turned into a selling point: "there are very few surprises left in life anymore and we aim to surprise and delight!" (https://cabn.life/faqs/).
- A clear landowner pitch with a structured enquiry form (https://cabn.life/host-a-cabn/).

## Copy for Sthenara
1. **A location fact strip on each site page.** Show region, number of cabins, drive time from the nearest city and the weather in one band under the hero. Sthenara could use it on each location page (https://cabn.life/location/cabn-hahndorf/).
2. **A stat line on cards.** Use "N x cabins | From $X | Sleeps 2 - 4" on location and cabin cards, so a first-time guest sees count, price and capacity before clicking. It applies to location lists and cabin cards (https://cabn.life/location-overview/).
3. **Say plainly that a cabin may move.** CABN puts this in the cancellation FAQ: "we may need to move a CABN to a new location … you will receive an email letting you know in advance." A movable-cabin brand needs this line, placed more visibly: in the booking terms and on the location page (https://cabn.life/faqs/).
4. **A hosting page for landowners.** Say what the brand supplies ("CABNs and all associated infrastructure such as solar and water"), what it handles ("all guest inquiries and bookings") and the site criteria ("within 1–3 hours of a major city"). Add a structured form with vehicle access, number of cabins and photo upload. It belongs in the footer and the about section (https://cabn.life/host-a-cabn/).
5. **Pre-arrival instructions sent 10 days before.** Explain on the site that the address, directions and a packing list arrive by email before the stay. This sets expectations for a hidden location (https://cabn.life/faqs/).

## Weak spots
- The home first screen sells December gift vouchers, not the stay (https://cabn.life/).
- The pet fee is "$50" in the FAQ and "$40" on the location page (https://cabn.life/faqs/, https://cabn.life/location/cabn-hahndorf/).
- The Promotions page shows a winter offer in December (https://cabn.life/promotions/).
- There is no cabin floor area, and the promised parking distance is missing from the profile (https://cabn.life/accommodation/cabn-hahndorf/).
- The booking stepper shows 4 steps on desktop but "Step 1 of 5" on phone (https://cabn.life/cabn-hahndorf-booking/).
- The movable-cabin fact is buried inside the cancellation answer (https://cabn.life/faqs/).
- The raw HTML of the gift page contains the string "A problem was detected in the following Form. Submitting it could result in errors." I did not confirm whether a visitor sees it (https://cabn.life/gift/).

## Could not check
- Steps 2-4 of the booking flow (Choose CABN, Add-Ons, Confirmation) and the error messages, because I submitted nothing.
- Whether the gift-form error text is visible to visitors.
- The revenue split for landowners (not published).
- The weddings offer: none found. I did not read the Corporate page beyond its link.
