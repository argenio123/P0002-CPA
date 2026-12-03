# St. Regis (https://st-regis.marriott.com/)

How it was read: live fetch (WebFetch) of the brand site, plus a live headless browser (Playwright/Chrome) for desktop 1440 and phone 390 screenshots of the home page on 1 Dec 2026. https://www.stregis.com returns "301 Moved Permanently" to https://st-regis.marriott.com/, so the brand site is the marriott.com subdomain. Hotel pages on www.marriott.com were **blocked**: WebFetch got "HTTP 403 Forbidden", and the browser got "Access Denied" (screenshot: shots/st-regis-hotel-blocked403-desktop.png). A Wayback copy of the St. Regis New York overview exists (dated 18 Jul 2026), but downloading it was not permitted in this session, so it was not read. Hotel-level facts (rooms, map, policies, reviews, booking form) are therefore null. In the headless screenshots the brand web fonts and icon font did not finish loading and some lazy sections overlap, so the font was read from the computed CSS rather than from the pixels.

What it is: Marriott's top-tier luxury brand. The brand site is an editorial "culture" magazine (rituals, history, fashion collabs, weddings) that sends all booking to marriott.com.

Owner's claims checked:
- Ranked 9 of 10. **Broadly confirmed.** The brand storytelling is strong, but the brand site has no booking form, no prices and no hotel facts (https://st-regis.marriott.com/).
- "Elegant serif": **confirmed**. Headings use the custom serif "Roos St Regis Text" and body text uses "ProximaNova, sans-serif" (computed styles, https://st-regis.marriott.com/).
- "History timeline 1830 to Today": **confirmed**, on both the home page ("A Legacy in Time") and https://st-regis.marriott.com/culture/history-heritage/. There are 7 steps: "1830" "The Caroline Astor", "1904" "An Extraordinary Life", "1932" "A Captivating Addition", "1934" "The Original Bloody Mary", "1999" "An Evolving Legacy", "2010" "St. Regis Connoisseurs", "Today" "Live Exquisite". The 1830 step is about Caroline Astor, not the hotel. The hotel opens at "1904": "introduced The St. Regis New York in 1904".
- "Tabs for signature rituals": **confirmed**. The "Signature Rituals" tabs are "Bloody Mary", "Evening Ritual", "Afternoon Tea" and "Midnight Supper" (https://st-regis.marriott.com/ and https://st-regis.marriott.com/culture/). In the screenshot, the active tab is underlined in red.
- "Vaguer menu labels Culture and Iconic Gatherings": **confirmed**. The full desktop menu is "LOCATIONS", "CULTURE", "IMMERSIVE EXPERIENCES" and "ICONIC GATHERINGS" (4 items). "ICONIC GATHERINGS" has only one sub-item, "Weddings" (https://st-regis.marriott.com/).
- Shared pattern "one main booking button always in the same place": **corrected for this site**. The brand site has no Book/Reserve button. The only header link to booking is an unlabelled icon that goes to https://www.marriott.com/default.mi. The header is `position: absolute`, so it is not sticky (https://st-regis.marriott.com/).
- Shared pattern "short top menu of 3-6 plain words": **partly**. The menu has 4 items, but only "Locations" is a plain word.

## Evidence by dimension

### 1. First screen: score 5/10
- Desktop: the logo is top left, with "ENGLISH" and "SIGN IN OR JOIN" top right above the 4-item menu. Below is a full-bleed photo slideshow captioned "THE ST. REGIS MALDIVES VOMMULI RESORT, MALDIVES" with the counter "1/4". The H1 "Best Address" sits at the bottom edge of a 900px screen. There is no search or book action (https://st-regis.marriott.com/, shots/st-regis-home-desktop.png).
- Phone: the first screen shows a menu button, the logo and "SIGN IN OR JOIN", then the slideshow. The H1 is at y=781 (shots/st-regis-home-phone.png).

### 2. Booking entry: score 2/10
- The brand site has no booking form. A page-text search found "Find & Reserve", "Book Now", "Check-in", "Guests" and "Destination" 0 times each (https://st-regis.marriott.com/).
- The only route to booking is an unlabelled header icon that links to https://www.marriott.com/default.mi (https://st-regis.marriott.com/).
- On the Signature Suites page, "RESERVE NOW" for the Tiffany Suite links to http://www.stregisnewyork.com/rooms/tiffany-suite. That URL redirects (301) to the hotel overview on marriott.com, not to the suite (https://st-regis.marriott.com/experiences/signature-suites/).

### 3. Form labels: score 1/10
- The brand site has no forms at all: no search, no wedding enquiry, no contact form (https://st-regis.marriott.com/, https://st-regis.marriott.com/gatherings/weddings-celebrations/). The marriott.com booking form could not be checked (blocked).

### 4. Navigation: score 5/10
- 4 top items: "LOCATIONS", "CULTURE", "IMMERSIVE EXPERIENCES", "ICONIC GATHERINGS" (https://st-regis.marriott.com/).
- The sub-menus are long and brand-specific. "Culture" holds "Vogue x St. Regis", "Bloody Mary", "History", "Sabrage", "Butler Service", "Fashion & Glamour" and "Scent". "Immersive Experiences" holds "House of Celebration", "Live Exquisite in Italy", "Immersive Mexico", "Polo", "Family Traditions", "Spas" and "Signature Suites" (https://st-regis.marriott.com/).
- The "Locations" sub-menu ("Residences", "Resorts", "Estates") leads to style pages, not to a hotel list (https://st-regis.marriott.com/hotel-directory/).

### 5. Labels and microcopy: score 4/10
- The calls to action are generic: "Learn More", "Explore More", "VIEW MORE", "Explore the Experience" (https://st-regis.marriott.com/).
- Unfilled template tokens show up in the page content on most pages: "%name%", "%property_name%", "%description%" (https://st-regis.marriott.com/, https://st-regis.marriott.com/experiences/spas/).
- The site contradicts itself on hotel count: "Over 60 Hotels Worldwide" (https://st-regis.marriott.com/hotel-directory/) vs "more than 40 hotels and resorts around the world" (https://st-regis.marriott.com/culture/history-heritage/).

### 6. Place cards: score 4/10
- Home "new openings" cards come close to the owner's pattern: a location ("Budapest"), a type label ("New Hotel"), one sentence ("Set within the iconic Klotild Palace, The St. Regis Budapest offers timeless elegance..."), then "Explore More". The hotel name appears only inside the sentence (https://st-regis.marriott.com/).
- The directory groups by design style, not by region. Cards run image caption (location), then a tagline ("A Vision of Innovation & Style"), then a style name ("Glass House"), a sentence and "VIEW MORE". The directory has no filters, no map and no hotel list (https://st-regis.marriott.com/hotel-directory/).
- The same card has two different captions. "Journey's End" is captioned "The St. Regis Tianjin, China" in the directory (https://st-regis.marriott.com/hotel-directory/) and "The St. Regis Mardavall Mallorca Resort, Spain" on the resorts page (https://st-regis.marriott.com/hotel-directory/luxury-resorts/).
- The beach page "Paradise Found" lists real properties with "Discover" and "Explore" links into marriott.com, with no region headings (https://st-regis.marriott.com/hotel-directory/luxury-resorts/paradise-found/).

### 7. Rooms presentation: score 3/10
- Only the "Designer Suites" are shown: "The Tiffany Suite", "The Bentley Suite" and "The Dior Suite" in New York, and a "Bentley Suite" in Istanbul. No size, beds, occupancy or price is given (https://st-regis.marriott.com/experiences/signature-suites/). Per-hotel room pages are on marriott.com (blocked).

### 8. Rates and offers: score 2/10
- No prices and no offers page on the brand site. A few links go to marriott.com offer pages, for example "Explore" to https://www.marriott.com/offers/a-timeless-escape-to-the-tramuntana-off-147989/... (https://st-regis.marriott.com/hotel-directory/luxury-resorts/paradise-found/).

### 9. Location and getting there: score 2/10
- Photo captions name the place ("THE ST. REGIS MALDIVES VOMMULI RESORT, MALDIVES"). There is no map, address or airport information on the brand site (https://st-regis.marriott.com/). Hotel pages are blocked.

### 10. Experiences and dining: score 5/10
- Signature rituals in tabs ("Bloody Mary", "Evening Ritual", "Afternoon Tea", "Midnight Supper"), each with its own page, for example https://st-regis.marriott.com/culture/bloody-mary-ritual/ (https://st-regis.marriott.com/culture/).
- The spa page has one intro line, "Gift yourself the ultimate luxury– time for yourself, away from the complexities of life." Its listing is unfilled ("%name%", "%property_name%") (https://st-regis.marriott.com/experiences/spas/).
- "Introducing Café Ginori", Florence, with "Explore the Experience" (https://st-regis.marriott.com/). No restaurant names appear on the experiences page (https://st-regis.marriott.com/experiences/).

### 11. Trust and proof: score 3/10
- Loyalty: "SIGN IN OR JOIN" (Marriott Bonvoy) (https://st-regis.marriott.com/).
- Third-party proof is limited to a quote in the history timeline: *The New York Times* "the finest hotel in America" (https://st-regis.marriott.com/culture/history-heritage/). Plus brand collaborations: "Vogue x St. Regis", "STAUD for St. Regis", "Vilebrequin for St. Regis", and the Connoisseur "Nacho Figueras" (https://st-regis.marriott.com/).
- No guest reviews, ratings or awards on the brand site.

### 12. Policies: score 1/10
- No check-in/out, cancellation, pet or fee information on any brand page read (https://st-regis.marriott.com/, /culture/, /experiences/, /gatherings/). Hotel pages are blocked.

### 13. Groups and events: score 3/10
- "Iconic Gatherings" leads to "Gatherings" with "Weddings & Celebrations" and "Meetings" (https://st-regis.marriott.com/gatherings/).
- The weddings page has stories and designer profiles, but no enquiry form and no "request a proposal". Its calls to action are "Destinations" and "Learn More" (https://st-regis.marriott.com/gatherings/weddings-celebrations/).
- Meetings: "Learn More" goes to https://www.marriott.com/meeting-event-hotels/meeting-planning.mi (https://st-regis.marriott.com/gatherings/).

### 14. Visual design: score 7/10
- Custom serif headings ("Roos St Regis Text") over a sans body, a black and white palette with a red underline marking the active tab, full-bleed photography, generous white space, and a centred "A Legacy in Time" year bar (https://st-regis.marriott.com/, shots/st-regis-home-desktop.png, shots/st-regis-home-desktop-scrolled.png).
- Polish is hurt by leaked template tokens ("%property_name%") (https://st-regis.marriott.com/hotel-directory/).

### 15. Mobile: score 4/10
- The phone header shows a black menu button, the logo and "SIGN IN OR JOIN". There is no book button and no call button. After scrolling 2,500px no header controls remain at the top, so the header is not sticky (https://st-regis.marriott.com/, shots/st-regis-home-phone.png, shots/st-regis-home-phone-scrolled.png).
- The slideshow arrows are 65x62 px, a good tap size (browser measurement, https://st-regis.marriott.com/).

### 16. Brand story: score 8/10
- A 7-step timeline ("1830" to "Today") with dated, specific stories: "The St. Regis New York head bartender, Fernand Petiot, creates the iconic Bloody Mary cocktail" ("1934"), and "insisting that each room have its own telephone" ("1904") (https://st-regis.marriott.com/culture/history-heritage/).
- Rituals, butler service and scent are each named and given their own page (https://st-regis.marriott.com/culture/).

## Information matrix
1 Book/Reserve button in the desktop header: 0 (https://st-regis.marriott.com/ : only an unlabelled icon to marriott.com/default.mi)
2 Book button stays visible on scroll (sticky): 0 (https://st-regis.marriott.com/ : header position absolute, no book button)
3 Book button in the phone header: 0 (https://st-regis.marriott.com/ : phone screenshot)
4 Call/phone button in the phone header: 0 (https://st-regis.marriott.com/ : phone screenshot)
5 Search form: destination field: 0 (https://st-regis.marriott.com/ : no form on brand site; marriott.com not checked)
6 Search form: dates field: 0 (https://st-regis.marriott.com/)
7 Search form: guests/rooms field: 0 (https://st-regis.marriott.com/)
8 Form field labels above the box: 0 (https://st-regis.marriott.com/ : there is no form to label)
9 Top menu has 6 or fewer items: 2 (https://st-regis.marriott.com/ : 4 items)
10 Menu labels are plain words: 1 (https://st-regis.marriott.com/ : "LOCATIONS" plain; "CULTURE", "IMMERSIVE EXPERIENCES", "ICONIC GATHERINGS" vague)
11 Browse by trip type or theme: 1 (https://st-regis.marriott.com/hotel-directory/ : "Residences", "Resorts", "Estates"; beach page "Paradise Found")
12 Places grouped by region: 0 (https://st-regis.marriott.com/hotel-directory/ : grouped by design style)
13 Location label above place headlines or on cards: 2 (https://st-regis.marriott.com/ : "Budapest", "Cancun (Costa Mujeres)"; photo captions)
14 Cards follow location → name → sentence → action: 1 (https://st-regis.marriott.com/ : location → "New Hotel" → sentence → "Explore More"; name only inside the sentence)
15 Slideshow shows position: 2 (https://st-regis.marriott.com/ : "1/4")
16 Room photos per room type: 1 (https://st-regis.marriott.com/experiences/signature-suites/ : signature suites only)
17 Room size shown: 0 (https://st-regis.marriott.com/experiences/signature-suites/)
18 Bed type and occupancy shown per room: 0 (https://st-regis.marriott.com/experiences/signature-suites/)
19 "From" price or member rate before the booking engine: 0 (https://st-regis.marriott.com/)
20 Offers page with plain terms: 0 (https://st-regis.marriott.com/ : no offers page on brand site; marriott.com offers not checked)
21 Map or address on the hotel page: null (https://www.marriott.com/en-us/hotels/nycxr-the-st-regis-new-york/overview/ : 403)
22 Airport or transport directions: null (same, 403)
23 Dining page per hotel with menus or hours: null (hotel pages 403)
24 Spa/wellness page: 1 (https://st-regis.marriott.com/experiences/spas/ : page exists, listing unfilled)
25 Guest reviews or rating shown: 0 on brand site; hotel pages null (https://st-regis.marriott.com/)
26 Check-in and check-out times: null (hotel pages 403)
27 Cancellation policy findable before booking: null (hotel pages 403)
28 Weddings/meetings enquiry form: 0 (https://st-regis.marriott.com/gatherings/weddings-celebrations/ : no form; meetings link out to marriott.com)
29 Brand story or history page: 2 (https://st-regis.marriott.com/culture/history-heritage/)
30 Language or currency switch: 2 (https://st-regis.marriott.com/ : "ENGLISH" switch with 10 languages incl. "Deutsch", "Español", "中文 (简体)", "العربية"; no currency switch)

## Best at
- A dated heritage timeline with year tabs ("1830" … "Today") and one specific story per year (https://st-regis.marriott.com/culture/history-heritage/).
- Rituals as tabs: four named guest rituals, each with its own page (https://st-regis.marriott.com/culture/).
- Photo captions name the exact property and country, and the slideshow shows its position ("1/4") (https://st-regis.marriott.com/).
- A 10-language switch in the header (https://st-regis.marriott.com/).

## Copy for Sthenara
- **Heritage timeline with year tabs** on the About/Story page: a short row of years, each opening a one-paragraph story with a concrete fact. Source: https://st-regis.marriott.com/culture/history-heritage/
- **Signature-rituals tabs** on the Experiences or Dining page: 3-4 named house rituals as tabs, one image and two lines each, with a link to more. Source: https://st-regis.marriott.com/culture/
- **Hero slideshow caption with place name and position counter** ("THE ST. REGIS MALDIVES VOMMULI RESORT, MALDIVES" … "1/4") on the home and hotel hero. Source: https://st-regis.marriott.com/
- **Serif display face for headings with a plain sans for body text**, plus one accent colour used only to mark the active tab. Source: https://st-regis.marriott.com/

## Weak spots (what Sthenara should beat)
- No booking entry on the brand site: no Book button, no search form, no sticky header, and only an unlabelled icon to marriott.com (https://st-regis.marriott.com/).
- "RESERVE NOW" on a named suite lands on the hotel overview, not that suite (https://st-regis.marriott.com/experiences/signature-suites/ → http://www.stregisnewyork.com/rooms/tiffany-suite → 301 to marriott.com overview).
- The weddings page has no enquiry form (https://st-regis.marriott.com/gatherings/weddings-celebrations/).
- Vague menu words ("Culture", "Immersive Experiences", "Iconic Gatherings") and a "Locations" page that lists design styles, not places (https://st-regis.marriott.com/hotel-directory/).
- Leaked template tokens ("%name%", "%property_name%"), conflicting hotel counts ("Over 60" vs "more than 40") and the same card with two captions (Tianjin vs Mallorca) (https://st-regis.marriott.com/hotel-directory/, https://st-regis.marriott.com/culture/history-heritage/, https://st-regis.marriott.com/hotel-directory/luxury-resorts/).
- No spa listings: the spa page template is empty (https://st-regis.marriott.com/experiences/spas/).

## Could not check
- Every www.marriott.com hotel page (403 for both fetch and browser): the St. Regis New York overview, rooms, dining, map, airport, policies, reviews, the booking date and guest picker, and offers. The Wayback snapshot dated 18 Jul 2026 was found but not read (the download was not permitted in this session).
- Sticky behaviour and labels of the marriott.com booking widget.
- Rendered brand web fonts in the screenshots (fonts did not load headless; font names come from the computed CSS).
- The phone menu contents (hamburger not opened).
