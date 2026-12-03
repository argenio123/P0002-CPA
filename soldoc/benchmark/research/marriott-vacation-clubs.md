# Marriott Vacation Clubs (https://themarriottvacationclubs.marriott.com/ and https://www.marriottvacationclubs.com/)

How it was read: "Marriott Vacation Clubs" is two different sites, and both were read on 1 Dec 2026.
- **A. Stays brand site (Marriott Bonvoy brand page):** https://themarriottvacationclubs.marriott.com/. Its footer links to the sub-brand sites https://marriottvacationclub.marriott.com/, https://sheratonvacationclub.marriott.com/ and https://westinvacationclub.marriott.com/. Read by live fetch (WebFetch) only. The headless browser was **blocked by Cloudflare** ("Sorry, you have been blocked … You are unable to access cf04.milestonecms.net"), so there are no screenshots, colours or visual layout for site A.
- **B. Ownership (timeshare) sales site:** https://www.marriottvacationclubs.com/ (the URL in the task). Read by live fetch, plus browser screenshots of the home page (desktop 1440 and phone 390). Page load timed out, but the page did render: shots/marriott-vacation-clubs-ownership-home-desktop.png and shots/marriott-vacation-clubs-ownership-home-phone.png, both with a cookie banner covering the lower part.
- Individual resort pages are on www.marriott.com (for example https://www.marriott.com/HNLKO). That domain returned 403 to this agent for St. Regis, so they were not read and their matrix rows are null.

What it is: Marriott's vacation-ownership (timeshare) brands: Marriott Vacation Club, Sheraton Vacation Club and Westin Vacation Club. Site A sells villa stays and discounted packages and books them through marriott.com. Site B sells timeshare ownership through a lead form and a sales presentation. B states: "THIS ADVERTISING MATERIAL IS BEING USED FOR THE PURPOSE OF SOLICITING THE SALE OF TIMESHARE INTERESTS."

**How ownership changes the booking path.** There are three paths, and only the first is a normal booking:
1. **Stay:** On site A, the search panel ("Select a Destination", a "1 NIGHT" counter, "SEARCH") picks a *resort*, not a city or dates. Resort cards ("More Info") and offer buttons ("Book Now") hand off to marriott.com, for example https://www.marriott.com/HNLKO and https://www.marriott.com/offers/stay-longer-and-save-off-158597 (https://themarriottvacationclubs.marriott.com/, https://marriottvacationclub.marriott.com/).
2. **Package (stay plus sales pitch):** "VACATION PACKAGES FROM $299": "Book 3+ nights at select resorts and save up to 70%. Plus, receive 5,000 Marriott Bonvoy points." The catch is "A 90-minute Marriott Vacation Club Destinations® sales presentation is required." (https://themarriottvacationclubs.marriott.com/).
3. **Ownership:** This cannot be booked online. The main action is a lead form ("Request Information", "Submit Request for a Virtual Tour") or a phone call ("Call 888-204-0407"). The incentive is "Get Up to 20,000 Marriott Bonvoy® Points", and eligibility is set out in long terms, including "an annual income of $100,000 or more is required" (https://www.marriottvacationclubs.com/special-offers.html). Ownership prices appear only in the legal disclosures: "$3,780 to $4,730 per beneficial interest" (https://www.marriottvacationclubs.com/special-offers.html).

So the site's top actions are a lead form (B) and a resort picker that hands off to marriott.com (A), not one book button. Every "Ownership" and "Offers" item also points visitors toward a sales presentation.

Owner's claims checked:
- Ranked 10 of 10. **Confirmed as the weakest for Sthenara's purpose.** The booking path is split across three domains and mixed with timeshare sales (see above).
- "Only 3 top menu items Destinations, Ownership, Offers": **confirmed for site A**. The header menu is exactly "Destinations", "Ownership", "Offers", next to small utility links "Site map", "Privacy Policy" and "Corporate ADA" (https://themarriottvacationclubs.marriott.com/). The sub-brand site uses the same three items (https://marriottvacationclub.marriott.com/). **Site B differs:** "Experiences", "Ownership", "Vacation Life", "Special Offers", "Contact Us", plus a "Request Information" button and a "Login" menu (https://www.marriottvacationclubs.com/, shots/marriott-vacation-clubs-ownership-home-desktop.png).
- "Large search panel": **confirmed in HTML, not seen visually**. The panel has "Select a Destination" (a dropdown of resort names), "1 NIGHT" and "SEARCH". No date or guest field appears in the HTML, and the browser was blocked, so the size and any JS date picker could not be confirmed (https://themarriottvacationclubs.marriott.com/). Site B has no search panel; its hero is "Vacation More with Special Offers" with a "View Offers" button (https://www.marriottvacationclubs.com/).
- "Navy and copper palette": **partly confirmed**. Site B shows a dark navy hero panel, a dark navy "Request Information" header button and navy cookie buttons, with a muted grey-teal "View Offers" button. No copper was seen on B's first screen (shots/marriott-vacation-clubs-ownership-home-desktop.png). Site A's colours could not be checked (Cloudflare block, and no colour values in the fetched HTML).

## Evidence by dimension

### 1. First screen: score 5/10
- A: the hero "MORE TO LIFE", the line "The Marriott Vacation Clubs® elevate your vacations with a transcendent collection of premium resorts and city properties around the globe.", then the search panel (https://themarriottvacationclubs.marriott.com/, HTML only).
- B: a navy curved panel with "Vacation More with Special Offers" and "View Offers"; the top right has "Contact Us", "Login" and "Request Information" (https://www.marriottvacationclubs.com/, shots/marriott-vacation-clubs-ownership-home-desktop.png).

### 2. Booking entry: score 4/10
- A's panel picks a resort and a night count. It has no date or guest fields in the HTML, and the form target was not visible (https://themarriottvacationclubs.marriott.com/).
- "Book Now" buttons on offers go to marriott.com offer pages, for example https://www.marriott.com/offers/winter-2026-meo-off-252943 (https://themarriottvacationclubs.marriott.com/offers).
- B has no booking: its header button is "Request Information" (https://www.marriottvacationclubs.com/).

### 3. Form labels: score 4/10
- A: the destination field's label and placeholder are both "Select a Destination", and "1 NIGHT" has no label (https://themarriottvacationclubs.marriott.com/).
- B's request form has named fields ("First Name", "Last Name", "Country / Region of Residence", "Zip/Postal Code", "Phone Number", "Email Address", "Comments / Additional Details"), "All fields are required." and a specific error per field ("Please enter your first name", "Please enter a valid Phone Number"). One error reads oddly: "Please enter a Comments". Whether labels sit above the boxes was not visually confirmed (https://www.marriottvacationclubs.com/s/request-information).

### 4. Navigation: score 7/10
- A: 3 plain items, "Destinations", "Ownership", "Offers". The flyouts carry one sentence each, for example "Explore three unique brands and over 90 premium resorts and city properties worldwide." (https://themarriottvacationclubs.marriott.com/).
- B: 5 menu items plus a button. "Vacation Life" is vague. The "Ownership" sub-menu is plain: "Why Timeshare", "How Club Points Work", "Vacation Club Brands", "Ownership Stories" (https://www.marriottvacationclubs.com/).

### 5. Labels and microcopy: score 3/10
- Generic calls to action: "Learn More", "More Info", "Get Details", "Book Now" (https://themarriottvacationclubs.marriott.com/).
- Broken template copy on the destinations page: "xx Resorts found in destinationname", "0 result found" and "Sorry, We have results matching your search. Please try another selection." The header count says "20 Results" while about 91 cards render (https://themarriottvacationclubs.marriott.com/destinations).
- Other leaks and errors: the typo "Explore Accomodations" (https://www.marriottvacationclubs.com/experiences/resorts.html), the unfilled "{{phoneNumber}}" in the call link (https://www.marriottvacationclubs.com/special-offers.html), and "Enter the marriott Footer here" (https://www.marriottvacationclubs.com/).
- The presentation length contradicts itself: "90-minute … virtual sales presentation" (https://themarriottvacationclubs.marriott.com/ownership) vs "120 minutes, or 90 minutes for current Owners" (https://www.marriottvacationclubs.com/special-offers.html).

### 6. Place cards: score 6/10
- Sub-brand cards match the owner's pattern exactly: "Oʻahu, Hawai‘i", then "Marriott's Ko Olina Beach Club", then "Stay in a secluded island paradise.", then "More Info" (https://marriottvacationclub.marriott.com/).
- The destinations page has filters "Destination" (Asia, Australia, Europe, North America, South America), "Select Brands" and "I'm looking for" (trip types such as "Island & Beach", "Mountain & Ski", "Golf & Spa", "City & Town"), plus "Find Hotel", "Clear All" and a "Map View" toggle. Cards carry a resort phone number, for example "242-363-2000" (https://themarriottvacationclubs.marriott.com/destinations).
- Site A's home cards show location and name but no sentence ("Marriott's Canyon Villas", "Phoenix, Arizona", "Learn More") (https://themarriottvacationclubs.marriott.com/).

### 7. Rooms presentation: score 3/10
- Cards mention villa size in bedrooms only, for example "spacious and charming 1-3-Bedroom water-side villas" and "well-appointed 1-bedroom suites" (https://themarriottvacationclubs.marriott.com/destinations). There are no room pages on A or B; resort room pages are on marriott.com (not read).

### 8. Rates and offers: score 6/10
- Offers come with exact numbers and end dates: "Now through February 11, 2027, Marriott Bonvoy® members save 20%…", and "Enjoy 10% off a 3-night stay, 15% off a 4-night stay, and 20% off a 5-night stay or longer." (https://themarriottvacationclubs.marriott.com/offers).
- A "from" price is shown: "VACATION PACKAGES FROM $299" (https://themarriottvacationclubs.marriott.com/). It does not appear on the offers page fetched the same day (https://themarriottvacationclubs.marriott.com/offers).
- The ownership offer has full eligibility terms, points by time slot ("15,000 points for premier time slots, or 20,000 points for other slots") and the expiry "December 31, 2026" (https://www.marriottvacationclubs.com/special-offers.html).

### 9. Location and getting there: score 3/10
- Cards give the city or region and a resort phone number. A "Map View" toggle exists, but no map content was readable. There are no addresses or airport details on A or B (https://themarriottvacationclubs.marriott.com/destinations).

### 10. Experiences and dining: score 4/10
- Theme filters ("Cruise & Water", "Hiking & Wilderness", "Tours & Culture") and card lines such as "Make new friends on a whale-watching tour." (https://themarriottvacationclubs.marriott.com/destinations, https://marriottvacationclub.marriott.com/).
- Club Points can be used for experiences ("Access Experiences with Club Points") (https://www.marriottvacationclubs.com/ownership/how-club-points-work.html). There are no dining or spa pages on A or B; resort pages were not read.

### 11. Trust and proof: score 4/10
- Bonvoy points run through every offer (https://themarriottvacationclubs.marriott.com/offers).
- B's resorts page offers the sort options "Guest Rating" and "Number of Reviews", but the values did not render in the fetch (https://www.marriottvacationclubs.com/experiences/resorts.html).
- "Ownership Stories" menu item (https://www.marriottvacationclubs.com/). No ratings were shown on the pages that were read.

### 12. Policies: score 2/10
- Only the sales-offer terms are detailed (eligibility, exclusions, "Limit of one gift per household every 6 months") (https://www.marriottvacationclubs.com/special-offers.html). No check-in/out, cancellation, pet or fee information on A or B.

### 13. Groups and events: score 1/10
- No weddings, meetings or groups item in either menu, and no events form. B's only form is the timeshare lead form (https://themarriottvacationclubs.marriott.com/, https://www.marriottvacationclubs.com/, https://www.marriottvacationclubs.com/s/request-information).

### 14. Visual design: score 5/10
- B: a navy curved hero block, a serif-like display face for headings ("Discover Distinctive Vacation Club Brands"), and pill buttons (shots/marriott-vacation-clubs-ownership-home-desktop.png, https://www.marriottvacationclubs.com/). A was not seen visually (Cloudflare block).

### 15. Mobile: score 3/10
- B's phone header shows only a hamburger icon. There is no book, call or "Request Information" button in the phone header, and the navy hero carries "View Offers" (shots/marriott-vacation-clubs-ownership-home-phone.png, https://www.marriottvacationclubs.com/). A's phone layout could not be checked.

### 16. Brand story: score 6/10
- A clear explanation of the product: "your ownership in a beneficial Florida land trust gives you an annual allotment of Club Points", "The number of Club Points you own determines your benefit level", and levels "Owner, Select, Executive, Presidential, Chairman's Club, Reserve, Pinnacle" (https://www.marriottvacationclubs.com/ownership/how-club-points-work.html).
- A's tagline "More to Life", with three sub-brand blocks: "Be Inspired", "Be Together", "Vacation Well" (https://themarriottvacationclubs.marriott.com/).

## Information matrix
1 Book/Reserve button in the desktop header: 0 (https://themarriottvacationclubs.marriott.com/ : header is only Destinations/Ownership/Offers; B has "Request Information" instead, https://www.marriottvacationclubs.com/)
2 Book button stays visible on scroll (sticky): null (A blocked to browser; B scroll not captured)
3 Book button in the phone header: 0 for B (https://www.marriottvacationclubs.com/ : phone screenshot); A not checked
4 Call/phone button in the phone header: 0 for B (https://www.marriottvacationclubs.com/ : phone screenshot); A not checked
5 Search form: destination field: 2 (https://themarriottvacationclubs.marriott.com/ : "Select a Destination", resort list)
6 Search form: dates field: 1 (https://themarriottvacationclubs.marriott.com/ : "1 NIGHT" counter only; no date picker in HTML, render not seen)
7 Search form: guests/rooms field: 0 (https://themarriottvacationclubs.marriott.com/ : not in HTML; render not seen)
8 Form field labels above the box: 1 (https://themarriottvacationclubs.marriott.com/ : placeholder doubles as label, nights unlabelled; https://www.marriottvacationclubs.com/s/request-information has named fields)
9 Top menu has 6 or fewer items: 2 (https://themarriottvacationclubs.marriott.com/ : 3 items; B has 5 + button)
10 Menu labels are plain words: 2 (https://themarriottvacationclubs.marriott.com/ : "Destinations", "Ownership", "Offers"; B's "Vacation Life" is vague)
11 Browse by trip type or theme: 2 (https://themarriottvacationclubs.marriott.com/destinations : "I'm looking for" with 8 themes)
12 Places grouped by region: 1 (https://themarriottvacationclubs.marriott.com/destinations : region filter, flat list)
13 Location label above place headlines or on cards: 2 (https://marriottvacationclub.marriott.com/ : "Oʻahu, Hawai‘i")
14 Cards follow location → name → sentence → action: 2 (https://marriottvacationclub.marriott.com/ : Ko Olina card)
15 Slideshow shows position: null (not seen; A blocked to browser)
16 Room photos per room type: null (resort pages on marriott.com not read)
17 Room size shown: null (resort pages not read)
18 Bed type and occupancy shown per room: 1 (https://themarriottvacationclubs.marriott.com/destinations : bedroom count on cards only)
19 "From" price or member rate before the booking engine: 1 (https://themarriottvacationclubs.marriott.com/ : "VACATION PACKAGES FROM $299", with a sales presentation required)
20 Offers page with plain terms: 1 (https://themarriottvacationclubs.marriott.com/offers : exact % and end date, but "Conditions apply." and terms linked away)
21 Map or address on the hotel page: null (resort pages not read)
22 Airport or transport directions: null (resort pages not read)
23 Dining page per hotel with menus or hours: null (resort pages not read)
24 Spa/wellness page: null (resort pages not read; only a "Golf & Spa" filter on https://themarriottvacationclubs.marriott.com/destinations)
25 Guest reviews or rating shown: 1 (https://www.marriottvacationclubs.com/experiences/resorts.html : "Guest Rating" sort, values not seen)
26 Check-in and check-out times: null (resort pages not read)
27 Cancellation policy findable before booking: null (resort pages not read)
28 Weddings/meetings enquiry form: 0 (https://themarriottvacationclubs.marriott.com/, https://www.marriottvacationclubs.com/ : none)
29 Brand story or history page: 2 (https://www.marriottvacationclubs.com/ownership/how-club-points-work.html)
30 Language or currency switch: 1 (https://themarriottvacationclubs.marriott.com/ : footer "English" link only)

## Best at
- The shortest plain top menu in the set: "Destinations", "Ownership", "Offers" (https://themarriottvacationclubs.marriott.com/).
- Trip-type filters in plain words ("Island & Beach", "Mountain & Ski", "City & Town") alongside region and brand filters (https://themarriottvacationclubs.marriott.com/destinations).
- Cards that follow the location → name → one line → action pattern exactly (https://marriottvacationclub.marriott.com/).
- Offers stated with exact numbers and an end date (https://themarriottvacationclubs.marriott.com/offers).

## Copy for Sthenara
- **3-word top menu with one-sentence flyouts** (for example "Destinations" with the flyout "Explore three unique brands and over 90 premium resorts…") in the site header. Source: https://themarriottvacationclubs.marriott.com/
- **"I'm looking for" theme filter** next to the region filter on a places or stays page, using plain trip words. Source: https://themarriottvacationclubs.marriott.com/destinations
- **Place card: location, name, one short line, one action** ("Oʻahu, Hawai‘i" / "Marriott's Ko Olina Beach Club" / "Stay in a secluded island paradise." / "More Info") on home and listing pages. Source: https://marriottvacationclub.marriott.com/
- **Offer cards with the exact discount and an end date in the first line** ("Now through February 11, 2027 … save 20%") on an Offers page. Source: https://themarriottvacationclubs.marriott.com/offers
- **One error message per field that names the field** ("Please enter a valid Phone Number") on any enquiry form. Source: https://www.marriottvacationclubs.com/s/request-information

## Weak spots (what Sthenara should beat)
- The booking path is split across three domains (themarriottvacationclubs.marriott.com, marriottvacationclubs.com and marriott.com), and the search picks a resort and a night count with no visible dates or guests (https://themarriottvacationclubs.marriott.com/).
- Stays are mixed with a sales funnel: packages require a "90-minute … sales presentation", and the header button on B is "Request Information" (https://themarriottvacationclubs.marriott.com/, https://www.marriottvacationclubs.com/).
- Broken results copy: "xx Resorts found in destinationname", and "20 Results" shown against about 91 cards (https://themarriottvacationclubs.marriott.com/destinations).
- Conflicting facts: the presentation is "90-minute" on one page and "120 minutes" on another (https://themarriottvacationclubs.marriott.com/ownership vs https://www.marriottvacationclubs.com/special-offers.html). The phone number also differs by page: "888-204-0407" (https://www.marriottvacationclubs.com/), "888-978-0128" (https://themarriottvacationclubs.marriott.com/offers), and "800-226-0316" and "407-206-6000" (https://marriottvacationclub.marriott.com/).
- No events or weddings path at all (https://themarriottvacationclubs.marriott.com/).
- The phone header has only a hamburger icon: no book or call button (https://www.marriottvacationclubs.com/, phone screenshot).

## Could not check
- Site A visually: layout, palette (copper not confirmed), the size of the search panel, sticky behaviour and the phone header. Cloudflare blocked the headless browser.
- Whether site A's panel has a JS date picker or a guests field, and where "SEARCH" submits to.
- Resort pages on marriott.com (rooms, sizes, map, airport, dining, spa, check-in/out, cancellation, reviews). Not read; www.marriott.com returned 403 to this agent.
- Site B's scroll and sticky behaviour, and B's resort list cards (rendered by JS, not in the fetched HTML).
