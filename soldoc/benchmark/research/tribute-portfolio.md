# Tribute Portfolio (https://tribute-portfolio.marriott.com/)

How it was read (1 Dec 2026):
- Brand site pages, all live fetch (WebFetch):
  - home https://tribute-portfolio.marriott.com/
  - finder https://tribute-portfolio.marriott.com/hotel-locations/
  - about https://tribute-portfolio.marriott.com/about-us/
  - travel log https://tribute-portfolio.marriott.com/travel-log/
- Screenshots: headless Chrome at 1440 wide (home, home scrolled, home full page, locations full page) and 390 wide (home).
- The guessed URL https://tributeportfolio.marriott.com does not resolve (DNS "ENOTFOUND"). The real host has a hyphen.
- Rendering caveat: in my headless browser the web fonts (CSS asks for "Avenir" and "ProximaNova") and the icon font did not load, so text shows in a fallback serif and icons as empty boxes. Many lazy-loaded images below the hero stayed blank. Judge the typography and photos from the live site, not from these shots. The layout, labels and colours are reliable.
- Individual hotel pages are on marriott.com, e.g. https://www.marriott.com/hotels/travel/cvgtx-kinley-cincinnati-downtown-a-tribute-portfolio-hotel/. These returned 403 for marriott.com hotel URLs during this run, so no Tribute hotel page was read.

Screenshots:
- shots/tribute-portfolio-home-desktop.png
- shots/tribute-portfolio-home-desktop-scrolled.png
- shots/tribute-portfolio-home-desktop-full.png
- shots/tribute-portfolio-home-desktop-cards.png (crop)
- shots/tribute-portfolio-home-desktop-slideshow-counter.png (crop)
- shots/tribute-portfolio-home-phone.png
- shots/tribute-portfolio-locations-desktop-full.png

What it is: Tribute Portfolio is Marriott's collection of independent boutique hotels. The site is a stand-alone brand microsite on an older template, separate from the marriott.com brand template. It handles story and inspiration only. Booking, offers and hotel pages all hand off to marriott.com.

Owner's claims checked:
- **Big uppercase headlines with a location label above each: confirmed.** On the home page, "CINCINNATI, OH" sits above "STAY FOR THE STORY", "SANTA EULALIA DEL RIO, SPAIN" above "RIVER MEETS SEA", "MINNEAPOLIS, MN" above "A LANDMARK HOTEL" and "SCOTTSDALE, AZ" above "THE SCENE IN SCOTTSDALE" (https://tribute-portfolio.marriott.com/; shots/tribute-portfolio-home-desktop-cards.png).
  - Correction: the big headline is a slogan, not the hotel name. The name, when it appears at all, is inside the sentence ("Hotel Riomar is a place of balance...").
  - Note: the plain-text version of the page lists the location after the headline. Visually the location sits above it.
- **Bright yellow "Learn more" buttons: confirmed, with a correction to the label.**
  - The buttons are solid bright yellow with dark text, displayed as "LEARN MORE" in capitals (the source text is "Learn More") with an external-link icon.
  - Each one opens a marriott.com hotel page in a new window (https://tribute-portfolio.marriott.com/).
  - The same yellow is used for "VIEW ALL HOTELS" (https://tribute-portfolio.marriott.com/hotel-locations/) and for the footer app "LEARN MORE".
- **Menu "Locations, About Us, Travel Log, Offers": confirmed.** It is displayed as "LOCATIONS", "ABOUT US", "TRAVEL LOG", "OFFERS", with "ENGLISH" and "SIGN IN OR JOIN" above (https://tribute-portfolio.marriott.com/).
  - "Offers" leaves the site for the generic https://www.marriott.com/travel-deals.mi.
- **Shared pattern "one main booking button always in the same place": corrected.** There is no booking button or form. The hero's "FIND HOTELS" is a small text link to the locations page. The header does not stick on scroll (https://tribute-portfolio.marriott.com/; shots/tribute-portfolio-home-desktop-scrolled.png).
- **Shared pattern "every form field labelled above the box": partly.** There is no booking form. The finder's three dropdowns are labelled above: "REGION", "COUNTRY/REGION", "CITY" (https://tribute-portfolio.marriott.com/hotel-locations/).
- **Shared pattern "short top menu of 3-6 plain words": confirmed.** Four items (https://tribute-portfolio.marriott.com/).
- **Shared pattern "place cards: location, then name, then one sentence, then one action": partly.** The cards run location, then slogan headline (not the name), then a 1-3 sentence description, then "LEARN MORE" (https://tribute-portfolio.marriott.com/).

## Evidence by dimension

### 1. First screen: score 6/10
- Desktop: a full-bleed lobby photo, with a dark box holding "MEET TRIBUTE PORTFOLIO", the line "A FAMILY OF INDEPENDENT BOUTIQUE HOTELS BOUND BY THEIR INDIE SPIRIT AND HEART FOR CONNECTING PEOPLE AND PLACES." and a small "FIND HOTELS" link (https://tribute-portfolio.marriott.com/; shots/tribute-portfolio-home-desktop.png).
- It says clearly what the brand is, but offers no search and no dates.

### 2. Booking entry: score 2/10
- There is no booking form on the home page. "FIND HOTELS" links to /hotel-locations/ (https://tribute-portfolio.marriott.com/).
- There is no booking form on the finder either. The hand-off is "VIEW ALL HOTELS" or a hotel's marriott.com page (https://tribute-portfolio.marriott.com/hotel-locations/).

### 3. Form labels: score 5/10
- The finder's dropdowns have labels above them, "REGION", "COUNTRY/REGION" and "CITY", with "SELECT REGION", "SELECT COUNTRY/REGION" and "SELECT CITY" inside the boxes (https://tribute-portfolio.marriott.com/hotel-locations/; shots/tribute-portfolio-locations-desktop-full.png).
- There is no booking form to judge, and error text was not checked.

### 4. Navigation: score 8/10
- Four plain items: "LOCATIONS", "ABOUT US", "TRAVEL LOG", "OFFERS". Language and sign-in sit in a thin top row (https://tribute-portfolio.marriott.com/).
- Phone: a hamburger ("Menu button"), the logo and "SIGN IN OR JOIN" (shots/tribute-portfolio-home-phone.png).

### 5. Labels and microcopy: score 6/10
- Location labels are plain and specific ("SCOTTSDALE, AZ").
- Headlines are slogans ("STAY FOR THE STORY", "RIVER MEETS SEA"), and every action is the generic "LEARN MORE" (https://tribute-portfolio.marriott.com/).
- The pillars are short and clear: "DESIGN THAT CAPTIVATES", "SPACES WITH SPARK", "SINCERE SERVICE" (https://tribute-portfolio.marriott.com/). The About page names the same middle pillar "SPACES WITH SPIRIT", and the home link anchor is "#spaceswithspirit", so the site contradicts itself (https://tribute-portfolio.marriott.com/about-us/).
- A typo: "this hotels' would tell you over a century of Cincinnati history" (https://tribute-portfolio.marriott.com/; shots/tribute-portfolio-home-desktop-cards.png).

### 6. Place cards: score 6/10
- The home "FEATURED HOTELS" / "Handpicked For You" block has four alternating left/right blocks: location label, then big uppercase slogan, then a short paragraph, then a yellow "LEARN MORE" (https://tribute-portfolio.marriott.com/).
- The finder has Region > Country/Region > City dropdowns, a "Region" panel and "VIEW ALL HOTELS". The region panel stayed empty in my render, so I could not see the listing (https://tribute-portfolio.marriott.com/hotel-locations/).
- No browsing by trip type. The only theme is "Creative Cities" / "COLORFUL NEIGHBORHOODS" (same URL).

### 7. Rooms presentation: score 1/10 (brand site only; hotel pages blocked)
- I found no rooms content on the brand site pages I read (home, locations, about, travel log).
- Room detail lives on marriott.com hotel pages, which returned 403.

### 8. Rates and offers: score 2/10
- "OFFERS" goes to the generic Marriott deals page, with no Tribute filter. Deals there are grouped by destination, and terms appear only on each offer page (https://www.marriott.com/travel-deals.mi).
- No prices or member rates on the brand site (https://tribute-portfolio.marriott.com/).

### 9. Location and getting there: score 2/10
- Only city/state labels on the cards, plus the hero photo caption "THE MEMPHIAN, A TRIBUTE PORTFOLIO HOTEL, MEMPHIS, TENNESSEE" (https://tribute-portfolio.marriott.com/hotel-locations/).
- No map rendered on the finder in my read. No addresses or directions on the brand site.

### 10. Experiences and dining: score 3/10
- Experiences appear only as story snippets on About Us: a speakeasy "Straight Up" (Scottsdale), "Free 24/7 pantries on each floor" (Great Northern Hotel, London) and "The Keep Shop" (The Alida, Savannah) (https://tribute-portfolio.marriott.com/about-us/; https://tribute-portfolio.marriott.com/).
- There are no dining or spa pages on the brand site.

### 11. Trust and proof: score 4/10
- The Marriott Bonvoy block "Where Can We Take You?" reads "Over 30 hotel brands and 10,000 global destinations.", with "Sign In" / "Join Now" (https://tribute-portfolio.marriott.com/).
- No reviews, ratings, awards or press on the brand site.
- The Travel Log shows two articles and no dates ("Canal-Side Darling", "Warm Weather Destinations"), which looks stale (https://tribute-portfolio.marriott.com/travel-log/).

### 12. Policies: score 1/10
- No check-in, cancellation, pet or fee information on the brand site pages read (https://tribute-portfolio.marriott.com/, /hotel-locations/, /about-us/, /travel-log/).

### 13. Groups and events: score 2/10
- Only a footer link, "MEETINGS", to Marriott's generic meeting-planning page (https://tribute-portfolio.marriott.com/ links to https://www.marriott.com/meeting-event-hotels/meeting-planning.mi).
- No weddings content on the brand site.

### 14. Visual design: score 6/10
- Bold, editorial look: oversized uppercase headlines (H2 64px on home, 100px "Creative Cities" on the finder), lots of white space, one bright yellow accent and alternating left/right blocks (shots/tribute-portfolio-home-desktop-full.png; shots/tribute-portfolio-locations-desktop-full.png).
- Polish issues:
  - The fetched page text contains an unrendered Instagram template with "%username%", "%created_time%" and "%text%" (https://tribute-portfolio.marriott.com/, as fetched; not visible in my screenshots).
  - A cookie banner appears mid-page.
  - The fonts and images failed to load in my headless render (see the caveat above).

### 15. Mobile: score 5/10
- Phone header: hamburger, centred logo, "SIGN IN OR JOIN". There is no book or call button.
- The hero copy box fills most of the first screen, and "Handpicked For You" wraps over two very large lines (shots/tribute-portfolio-home-phone.png).

### 16. Brand story: score 7/10
- The About Us page states the reason to choose the brand clearly: "HOTELS WITH CHARACTER", "Individual personalities", "United by a sense of character". Three pillars follow, each with three named hotel examples, e.g. "The Vagabond Club, Singapore" and "Apollo Hotel Amsterdam" (https://tribute-portfolio.marriott.com/about-us/).
- No founding year or hotel count (same URL).

## Information matrix
1 Book/Reserve button in the desktop header: 0 (https://tribute-portfolio.marriott.com/)
2 Book button stays visible on scroll: 0 (https://tribute-portfolio.marriott.com/; the header does not stick, shots/tribute-portfolio-home-desktop-scrolled.png)
3 Book button in the phone header: 0 (https://tribute-portfolio.marriott.com/; shots/tribute-portfolio-home-phone.png)
4 Call/phone button in the phone header: 0 (https://tribute-portfolio.marriott.com/)
5 Search form, destination field: 1 (https://tribute-portfolio.marriott.com/hotel-locations/; Region/Country/City dropdowns, no free search)
6 Search form, dates field: 0 (https://tribute-portfolio.marriott.com/; https://tribute-portfolio.marriott.com/hotel-locations/)
7 Search form, guests/rooms field: 0 (same two URLs)
8 Form labels above the box: 2 (https://tribute-portfolio.marriott.com/hotel-locations/; "REGION", "COUNTRY/REGION", "CITY")
9 Top menu has 6 or fewer items: 2 (https://tribute-portfolio.marriott.com/)
10 Menu labels are plain words: 2 (https://tribute-portfolio.marriott.com/)
11 Browse by trip type or theme: 0 (https://tribute-portfolio.marriott.com/hotel-locations/; only a "Creative Cities" heading)
12 Places grouped by region: 1 (https://tribute-portfolio.marriott.com/hotel-locations/; region dropdown, but the list did not render)
13 Location label above place headlines or on cards: 2 (https://tribute-portfolio.marriott.com/; "CINCINNATI, OH")
14 Cards follow location, name, sentence, action: 1 (https://tribute-portfolio.marriott.com/; slogan in place of the name)
15 Slideshow shows position or progress: 2 (https://tribute-portfolio.marriott.com/; "1/3" counter next to the arrows, shots/tribute-portfolio-home-desktop-slideshow-counter.png)
16 Room photos per room type: null (rooms are on marriott.com hotel pages, which were blocked)
17 Room size shown: null (blocked)
18 Bed type and occupancy shown per room: null (blocked)
19 "From" price or member rate before the booking engine: 0 on the brand site (https://tribute-portfolio.marriott.com/)
20 Offers page with plain terms: 1 (https://www.marriott.com/travel-deals.mi; generic Marriott page, terms per offer)
21 Map or address on the hotel page: null (hotel pages blocked)
22 Airport or transport directions: null (blocked)
23 Dining page per hotel with menus or hours: null (blocked)
24 Spa/wellness page: 0 on the brand site (https://tribute-portfolio.marriott.com/)
25 Guest reviews or rating shown: 0 on the brand site (https://tribute-portfolio.marriott.com/)
26 Check-in and check-out times: null (hotel pages blocked; none on the brand site)
27 Cancellation policy findable before booking: null (blocked)
28 Weddings/meetings enquiry form: 1 (https://www.marriott.com/meeting-event-hotels/meeting-planning.mi via the footer "MEETINGS"; generic)
29 Brand story or history page: 2 (https://tribute-portfolio.marriott.com/about-us/)
30 Language or currency switch: 2 (https://tribute-portfolio.marriott.com/; English, Deutsch, Italiano, 日本語, Русский, Español, Français, Português)

## Best at
- A location label above every featured-hotel headline ("CINCINNATI, OH" over "STAY FOR THE STORY") (https://tribute-portfolio.marriott.com/).
- One loud accent colour used only for actions: every yellow box is something to click ("LEARN MORE", "VIEW ALL HOTELS") (https://tribute-portfolio.marriott.com/; https://tribute-portfolio.marriott.com/hotel-locations/).
- A four-word top menu with no slogans (https://tribute-portfolio.marriott.com/).
- A slideshow with a visible "1/3" position counter (https://tribute-portfolio.marriott.com/).
- A brand story told through named hotel examples under each pillar (https://tribute-portfolio.marriott.com/about-us/).

## Copy for Sthenara
- **Location eyebrow above the headline.** A small caps "CITY, REGION" line sits above each property or feature headline. Use it on home feature blocks, the destinations page and room or experience features (https://tribute-portfolio.marriott.com/).
- **One action colour.** Reserve a single bright accent for clickable buttons only, so the eye finds the action. Use it on all primary buttons (https://tribute-portfolio.marriott.com/; https://tribute-portfolio.marriott.com/hotel-locations/).
- **Finder with stacked labelled dropdowns.** "REGION" > "COUNTRY/REGION" > "CITY", each labelled above its box. Use it on a destinations page if there are several properties (https://tribute-portfolio.marriott.com/hotel-locations/).
- **Position counter on carousels.** Show "1/3" beside the arrows. Use it on any gallery or slideshow (https://tribute-portfolio.marriott.com/).
- **Pillar, then proof.** State each brand pillar in 2-3 words and back it with one named, specific example (e.g. "Free 24/7 pantries on each floor"). Use it on the about and brand story page (https://tribute-portfolio.marriott.com/about-us/).

## Weak spots
- No booking anywhere on the brand site. There is no dates or guests search, and "FIND HOTELS" is a small text link (https://tribute-portfolio.marriott.com/).
- The headline slot holds a slogan instead of the hotel name, so a visitor cannot tell which hotel a block is about without reading the paragraph (https://tribute-portfolio.marriott.com/).
- Every action reads "LEARN MORE" and leaves the site in a new window (https://tribute-portfolio.marriott.com/).
- "OFFERS" lands on generic Marriott deals with no Tribute filter (https://www.marriott.com/travel-deals.mi).
- The Travel Log is stale and undated, with only two articles (https://tribute-portfolio.marriott.com/travel-log/).
- Polish:
  - a typo, "this hotels' would" (https://tribute-portfolio.marriott.com/)
  - a pillar name that differs between pages, "SPACES WITH SPARK" vs "SPACES WITH SPIRIT" (https://tribute-portfolio.marriott.com/; https://tribute-portfolio.marriott.com/about-us/)
  - unrendered Instagram template placeholders in the page text (https://tribute-portfolio.marriott.com/)
- No phone book or call button (https://tribute-portfolio.marriott.com/).

## Could not check
- Any Tribute hotel page (rooms, rates, map, policies, dining), for example https://www.marriott.com/hotels/travel/cvgtx-kinley-cincinnati-downtown-a-tribute-portfolio-hotel/. marriott.com hotel URLs returned 403 during this run, and the Wayback Machine was not reachable with the tools here.
- The finder's hotel list and map: the region panel was empty in my headless render, and the plain-text fetch showed no listings (https://tribute-portfolio.marriott.com/hotel-locations/).
- The live typography and photography. Fonts and lazy images did not load in my headless render.
- What the phone menu contains when opened, and form error text.
- Whether the "%username%" Instagram placeholders are visible to visitors or only present in the page source.
