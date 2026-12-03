# The Luxury Collection (https://the-luxury-collection.marriott.com/)

How it was read (1 Dec 2026, lighter depth: home, finder, one hotel page, booking entry):
- **Local headless browser: blank.** Chrome (plain headless, normal user agent, no stealth, no proxy) rendered only the copyright bar. The page runs on the same platform as JW Marriott and has the same cause: its components stay `visibility:hidden` while a script waits on the OneTrust cookie-consent script. HTTP 200, so not a bot block. The web.archive.org copy (24 Nov 2026) was also blank in the browser.
- **Cloud browser screenshots (Apify "apify/screenshot-url", Apify proxy turned off)**, 1 Dec 2026. The header and the finder's first screen rendered, but most of the home body stayed blank (scroll-triggered sections). Files: shots/luxury-collection-home-full-desktop.png, shots/luxury-collection-home-full-phone.png, shots/luxury-collection-finder-full-desktop.png. The blank local captures are shots/luxury-collection-home-desktop.png and -phone.png.
- **Live fetch (WebFetch and curl, HTTP 200)** of the home, /our-hotels/ and /about/ pages. The full text and the booking-widget settings are in the server HTML.
- **Hotel page: archive only** (marriott.com 403). Hotel Imperial, a Luxury Collection Hotel, Vienna, **web.archive.org copy dated 10 Aug 2026** (https://www.marriott.com/en-us/hotels/vieil-hotel-imperial-a-luxury-collection-hotel-vienna/overview/).

What it is: Marriott's heritage-luxury collection ("the 130+ unique hotels in our global collection", https://the-luxury-collection.marriott.com/), tracing back to CIGA (1906). The brand site is on the shared pacsys platform. Hotel pages and booking are on marriott.com.

Owner's claims checked:
- "Not judged visually (loaded blank)": **confirmed and explained** (consent-script dependency, see above). It renders in a cloud browser (shots/luxury-collection-finder-full-desktop.png).
- "One main booking button always in the same place": **partly. The site contradicts itself.** On the finder, a dark "Reserve Now" pill sits top right (shots/luxury-collection-finder-full-desktop.png, https://the-luxury-collection.marriott.com/our-hotels/). On the home capture the header showed "OUR HOTELS", "EXPEDITIONS", "ABOUT", "STORE" and no visible button (shots/luxury-collection-home-full-desktop.png), although the home HTML defines the same header trigger "Reserve Now" (https://the-luxury-collection.marriott.com/). The phone header has no book button (shots/luxury-collection-home-full-phone.png).
- "Every form field labelled above the box": **confirmed on the finder**: "Region" above "Select Region", "Country/Region" above "Select Country/Region", "City" above "Select City" (shots/luxury-collection-finder-full-desktop.png). The booking widget settings pair labels and placeholders: "Destination" with "What will you discover?", and "Stay Dates" (https://the-luxury-collection.marriott.com/).
- "Short top menu of 3-6 plain words": **confirmed.** "OUR HOTELS" (dropdown; the HTML also lists "Destination Guides"), "EXPEDITIONS", "ABOUT", "STORE" (https://the-luxury-collection.marriott.com/).
- "Place cards: location, then name, then one sentence, then one action": **confirmed, with two actions.** Example: "New York, New York" / "The London" / "Our elegant suites offer a refined, residential experience…" / "Reserve Now" and "Learn More" (https://the-luxury-collection.marriott.com/our-hotels/). On the home page the same cards end in "View Property" (https://the-luxury-collection.marriott.com/).

## Evidence by dimension

### 1. First screen: score 6/10
- The home leads with a seasonal campaign: "THE WORLD IN SEASON", "Laila Gohar Advent Calendar", "Introducing Expeditions", "I Am The Luxury Collection … Justin Theroux". A visitor learns about the campaign before learning what the brand is (https://the-luxury-collection.marriott.com/). The hero imagery did not render in my captures, so I could not judge it visually.
- The finder's first screen is clear: a serif headline "Be Transformed", "A destination can change you forever", a photo, and directly below it the labelled Region / Country / City filters (shots/luxury-collection-finder-full-desktop.png).

### 2. Booking entry: score 6/10
- Header "Reserve Now" opens a dialog titled "Book A Hotel" with "Destination" ("What will you discover?"), "Dates" ("Flexible Dates" option), "Rooms & Guests" ("Adults (Maximum: 6 guests/room)") and a "Reserve Now" submit button (widget settings, https://the-luxury-collection.marriott.com/).
- The home also has an inline teaser "Book a Hotel" with "Destination" and "Stay Dates". The finder adds a second booking teaser whose placeholder is "Where to?", plus a directory submit "Reserve Now". Submit labels vary across these widgets ("Reserve Now" in some, "Submit" in others) (https://the-luxury-collection.marriott.com/our-hotels/ HTML).
- Not seen working in a render; sticky behaviour not checked.

### 3. Form labels: score 7/10
- Visible labels above boxes on the finder ("Region", "Country/Region", "City"), with dependent fields greyed out until a region is chosen (shots/luxury-collection-finder-full-desktop.png).
- The region dropdown shows counts: "Africa (1)", "Asia (27)" (same screenshot).
- Error text: not checked.

### 4. Navigation: score 8/10
- 4 plain items plus "SELECT LANGUAGE", "SIGN IN OR JOIN" and the Bonvoy logo. The active item is underlined on the finder (shots/luxury-collection-finder-full-desktop.png, https://the-luxury-collection.marriott.com/).

### 5. Labels and microcopy: score 6/10
- Plain and repeated: "Reserve Now", "Learn More", "View Property", "View All Locations" (https://the-luxury-collection.marriott.com/).
- Season cards carry "Learn More" twice in the text ("Learn More / Learn More"), which reads as a duplicated button (same).
- Hotel names follow a long pattern, "Koenigshof, a Luxury Collection Hotel, Munich". The card heading shortens it to "Koenigshof" (https://the-luxury-collection.marriott.com/our-hotels/).

### 6. Place cards: score 8/10
- 17 "New to the Collection" cards in a strict location / name / one sentence / "Reserve Now" + "Learn More" order. Examples: "Rhodes, Greece / Amoh, Rhodes", "Saint James, Barbados / Colony Club", "Halifax, Canada / Muir" (https://the-luxury-collection.marriott.com/our-hotels/).
- A Region > Country/Region > City filter with counts (shots/luxury-collection-finder-full-desktop.png).
- Inconsistency: location case varies ("PAROS, GREECE", "SEOUL, GANGNAM" vs "Madrid, Spain"), and one card has no country ("Seoul Gangnam") (same URL).

### 7. Rooms presentation: score 4/10
- The hotel page has "Accommodations" and "Suites" tabs. The room lists load by script and were not in the archive copy (https://www.marriott.com/en-us/hotels/vieil-hotel-imperial-a-luxury-collection-hotel-vienna/overview/, archive). The Imperial rooms page archive is from 10 Nov 2025, more than 12 months old, so I did not use it.
- The finder card mentions "up to 2,700 square feet of private accommodations" for The London (https://the-luxury-collection.marriott.com/our-hotels/).

### 8. Rates and offers: score 3/10
- No prices on the brand site. The hotel page carries the Marriott banner "Earn 3 Free Nights + 50,000 Bonus Points" (archive). No offers page was found in the brand menu.

### 9. Location and getting there: score 8/10
- "Kaerntner Ring 16, Vienna, Austria, 1010", "VIEW MAP", "Vienna International Airport, Distance from Property: 16.0 KM" (archive, https://www.marriott.com/en-us/hotels/vieil-hotel-imperial-a-luxury-collection-hotel-vienna/overview/).

### 10. Experiences and dining: score 7/10
- Rich seasonal experience copy per hotel ("Discover the iconic table dating back to the hotel's opening in 1873, savor the Imperial Torte"), "Destination Guides", "Expeditions", "Greek Islands" (https://the-luxury-collection.marriott.com/).
- The hotel page has "Dining", "Experiences" and "History" tabs, and "Hotel Imperial gains the coveted restaurant rating of 4 Toques by Gault&Millau Austria." (archive).

### 11. Trust and proof: score 5/10
- Awards on the hotel page (Gault&Millau), a "Ratings & Reviews" block with the score loaded by script (archive). A celebrity "Global Explorer" (Justin Theroux) on the home page. The brand site shows no guest reviews (https://the-luxury-collection.marriott.com/).

### 12. Policies: score 7/10
- "Check-in: 3:00 pm", "Check-out: 12:00 pm" (archive, Imperial).
- **The page contradicts itself on pets.** The FAQ says "Up to 2 pets are allowed per room … A non-refundable pet fee of €50.00 per stay applies". The pet section says "We permit one dog (36kg/80lbs) per room … a one time fee of € 50 and € 20 for each additional night" (same archive page).
- Cancellation: not checked.

### 13. Groups and events: score 5/10
- The hotel page has an "Events" tab (archive). There is no events link in the brand menu (https://the-luxury-collection.marriott.com/). I did not check for an enquiry form.

### 14. Visual design: score 7/10
- A warm off-white header, a serif display face ("Be Transformed") with small sans-serif labels, and generous white space around the filters (shots/luxury-collection-finder-full-desktop.png). Large parts of the home did not render in captures, so this score rests mostly on the finder.

### 15. Mobile: score 5/10
- Phone header: hamburger, logo, "SIGN IN OR JOIN". No book or call button. The rest of the home stayed blank in the phone capture (shots/luxury-collection-home-full-phone.png).

### 16. Brand story: score 7/10
- "Elevating Travel Today": "in 1906, the Compagnia Italiana Grandi Alberghi (CIGA) was founded … which became The Luxury Collection brand in 1994", "a gateway to the world's most exciting and desirable destinations" (https://the-luxury-collection.marriott.com/about/).

## Information matrix
1 Book/Reserve button in desktop header: 2 (finder, shots/luxury-collection-finder-full-desktop.png; not visible in the home capture, though defined in the home HTML)
2 Book button sticky: null
3 Book button in phone header: 0 (shots/luxury-collection-home-full-phone.png)
4 Call button in phone header: 0 (same)
5 Destination field: 2 ("Destination" / "What will you discover?", https://the-luxury-collection.marriott.com/)
6 Dates field: 2 ("Stay Dates" / "Dates")
7 Guests/rooms field: 2 ("Rooms & Guests" in the dialog)
8 Labels above the box: 2 (finder filters seen; widget labels in HTML)
9 Top menu 6 or fewer: 2 (4 items)
10 Plain menu words: 2 ("OUR HOTELS", "EXPEDITIONS", "ABOUT", "STORE")
11 Browse by trip type: 1 ("Destination Guides", "Expeditions", "Greek Islands"; no theme filter)
12 Places grouped by region: 2 (Region filter with counts, https://the-luxury-collection.marriott.com/our-hotels/)
13 Location label on cards: 2 ("New York, New York" above "The London")
14 Cards follow location, name, sentence, action: 2 (two actions: "Reserve Now" + "Learn More")
15 Slideshow shows position: null (not seen)
16 Room photos per room type: null
17 Room size: 1 (one card mentions "up to 2,700 square feet"; room pages not checked)
18 Bed type and occupancy: null
19 "From" price before booking engine: 0 (home and finder, looked)
20 Offers page with plain terms: 0 (no offers link in the brand menu or footer, https://the-luxury-collection.marriott.com/)
21 Map or address on hotel page: 2 (archive Imperial)
22 Airport/transport directions: 2 (archive Imperial, "16.0 KM")
23 Dining page per hotel with menus or hours: 1 (Dining tab; menus and hours not checked)
24 Spa/wellness page: null
25 Guest reviews or rating shown: 1 (block present; score loads by script)
26 Check-in/out times: 2 (archive Imperial)
27 Cancellation policy before booking: null
28 Weddings/meetings enquiry form: 1 (Events tab; form not checked)
29 Brand story or history: 2 (https://the-luxury-collection.marriott.com/about/)
30 Language switch: 2 ("SELECT LANGUAGE English", https://the-luxury-collection.marriott.com/)

## Best at
- The owner's card pattern done strictly and at scale: location line, short hotel name, one sentence, actions (https://the-luxury-collection.marriott.com/our-hotels/).
- A three-step labelled filter (Region > Country/Region > City) with hotel counts in the options (shots/luxury-collection-finder-full-desktop.png).
- A short, plain 4-word menu (https://the-luxury-collection.marriott.com/).

## Copy for Sthenara
- **Card order "City, Country / Name / one sentence / Reserve + Learn more"**. Applies to any list of places, rooms or experiences (https://the-luxury-collection.marriott.com/our-hotels/).
- **Short display name on the card, full legal name only in the alt text or page title** ("Koenigshof", not "Koenigshof, a Luxury Collection Hotel, Munich"). Applies to card headings (same).
- **Dependent filters with counts** ("Asia (27)"), with later fields disabled until the first is chosen. Applies to a finder or to experience and room filters (shots/luxury-collection-finder-full-desktop.png).
- **Placeholder as an invitation under a plain label** ("Destination" / "What will you discover?"). Applies to search fields (https://the-luxury-collection.marriott.com/).

## Weak spots
- The page stays blank until a consent script answers (same platform issue as JW Marriott) (https://the-luxury-collection.marriott.com/).
- The home leads with a seasonal campaign rather than what the brand is or how to book (same).
- Inconsistent submit labels across booking widgets ("Reserve Now" vs "Submit") and a header button missing from the home capture (https://the-luxury-collection.marriott.com/our-hotels/).
- Contradictory pet policy on one hotel page (archive Imperial).
- No offers and no prices anywhere on the brand site.

## Could not check
- The home page visually below the header; any sticky behaviour; date picker and errors; the directory results list.
- Live hotel pages (403; used the 10 Aug 2026 archive). Rooms, spa, dining menus and cancellation not checked.

Top-10 verdict: **Yes, at #10, displacing Marriott Vacation Clubs.** For design, layout and labels it is the only one of my four brands that passes all four of the owner's shared patterns. There is one "Reserve Now" in the header (on the finder). The labels sit above the boxes. The menu has 4 plain words. The place cards follow location, then name, then one sentence, then action, with a labelled region filter. Its finder is the best card-and-filter reference in this group. It should not rank higher, because the home page leads with a campaign, the phone header has no book button, and the page depends on a slow consent script to appear. I did not review Marriott Vacation Clubs myself. The swap rests on the owner's ranking of it as #10.
