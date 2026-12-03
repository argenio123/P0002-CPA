# JW Marriott (https://jw-marriott.marriott.com/)

How it was read (1 Dec 2026, lighter depth: home, finder, one hotel page, booking entry):
- **Local headless browser: blank.** Chrome and Firefox (plain headless, normal user agent, no stealth, no proxy) both rendered only the copyright bar. Diagnosis: the page's own components (`pacsys-header`, `pacsys-footer`, the `#content` section) stay `visibility:hidden`. The console shows "Timed out waiting for OneTrust.getGeolocationData(). Ensure the OneTrust script is loaded." On this connection the cookie-consent script (otBannerSdk.js) took 28 s to download. This is a fragile dependency in the site, not a bot block (HTTP 200 every time). It is the likely cause of the owner's "loaded blank". The web.archive.org copy (26 Oct 2026) rendered blank in the browser for the same reason.
- **Cloud browser screenshots (Apify "apify/screenshot-url", own browser, Apify proxy turned off)** on 1 Dec 2026 rendered the header and first screen. Further down, scroll-triggered sections are still blank in full-page captures. Files: shots/jw-marriott-home-full-desktop.png (1440 wide), shots/jw-marriott-home-full-phone.png (390 wide; most sections render here), shots/jw-marriott-finder-full-desktop.png. The blank local captures are kept as shots/jw-marriott-home-desktop.png and -phone.png.
- **Live fetch (WebFetch and curl, HTTP 200)** of the home and /destinations/ pages. The full text and the booking-widget settings are in the server HTML.
- **Hotel page: archive only.** marriott.com returned 403 to WebFetch and curl. I read the web.archive.org copy of JW Marriott Grosvenor House London **dated 12 Aug 2026** (https://www.marriott.com/en-us/hotels/longh-jw-marriott-grosvenor-house-london/overview/).

What it is: Marriott's largest luxury brand ("over 125 distinctive properties in more than 38 countries and territories", https://jw-marriott.marriott.com/destinations/). The brand site is built on Marriott's shared brand-site platform (WordPress with "pacsys" components, the same platform as The Luxury Collection and Autograph Collection). It sells a well-being message ("STAY IN THE MOMENT"). Hotel pages and booking go to the marriott.com template.

Owner's claims checked:
- "Not judged visually (loaded blank)": **confirmed and explained.** The content is hidden until a slow cookie-consent script answers (see above). In a cloud browser the page renders (https://jw-marriott.marriott.com/).
- "One main booking button always in the same place": **confirmed on desktop.** A dark "Reserve Now" pill sits top right on the home and the finder (shots/jw-marriott-home-full-desktop.png, shots/jw-marriott-finder-full-desktop.png). Whether it stays visible on scroll: not checked. **Corrected on phone:** the phone header has the menu, the logo and "SIGN IN OR JOIN", with no book button. Booking starts from a "Destination" search box under the hero (shots/jw-marriott-home-full-phone.png).
- "Every form field labelled above the box": **confirmed.** The hero bar reads "BOOK A HOTEL", then "Destination" above a box with the placeholder "Where to?", then "Dates" above "Tue, Dec 01 — Wed, Dec 02", then "Reserve Now" (shots/jw-marriott-home-full-desktop.png).
- "Short top menu of 3-6 plain words": **partly.** 3 items: "DESTINATIONS", "NOURISH YOUR SOUL" (a dropdown holding "Be Mindful & Present", "Be Nourished", "Be Together", "Weddings") and "FAMILY BY JW™". Two of the three are slogans, not plain words (https://jw-marriott.marriott.com/).
- "Place cards: location, then name, then one sentence, then one action": **corrected.** Finder cards go name, then sentence, then action, with no location line. The action word changes from card to card (https://jw-marriott.marriott.com/destinations/).

## Evidence by dimension

### 1. First screen: score 7/10
- A large lifestyle photo, "STAY IN THE MOMENT", a photo caption "JW Marriott® Istanbul Marmara Sea", and a white "BOOK A HOTEL" bar overlapping the bottom of the hero (shots/jw-marriott-home-full-desktop.png, https://jw-marriott.marriott.com/).
- Then: "Well-being is more than one thing. It's the moments you need it to be. … JW MARRIOTT. STAY IN THE MOMENT®." (same).

### 2. Booking entry: score 7/10
- Header "Reserve Now" (trigger-text "Reserve Now") opens a dialog titled "Explore Our Hotels & Resorts" with "Destination" ("Where to?"), "Dates" ("Specific Dates" / "Flexible Dates"), "Rooms & Guests" ("Adults (Maximum: 6 guests/room)") and a "Reserve Now" submit button. Its accessible label reads "Submit dates and navigate to new window", so results open in a new window (widget settings in the HTML of https://jw-marriott.marriott.com/).
- The inline hero bar shows only Destination and Dates. Rooms and guests appear only in the dialog (shots/jw-marriott-home-full-desktop.png).
- The finder repeats the dialog and links "See All Hotels & Resorts" (https://jw-marriott.marriott.com/destinations/).

### 3. Form labels: score 7/10
- Labels sit above the boxes, separate from placeholders: "Destination" over "Where to?", and "Dates" (shots/jw-marriott-home-full-desktop.png; on phone "Destination" over "Where to?", shots/jw-marriott-home-full-phone.png).
- Error text: not checked.

### 4. Navigation: score 6/10
- 3 top items plus utilities ("SELECT LANGUAGE English", "SIGN IN OR JOIN", the Marriott Bonvoy logo). "NOURISH YOUR SOUL" and "FAMILY BY JW™" are brand phrases (https://jw-marriott.marriott.com/).

### 5. Labels and microcopy: score 4/10
- Finder actions vary for the same job: "Visit Hotel", "Discover More", "Explore More", "Uncover Grosvenor House", "See The Transformation", "A Meal You Won't Forget" (https://jw-marriott.marriott.com/destinations/).
- Home: "Connect With Nature" on a Frankfurt city hotel card, followed by "Explore All Properties". Other actions: "Learn More", "Read More", "Shop Now", "Listen Now" (https://jw-marriott.marriott.com/).

### 6. Place cards: score 3/10
- The finder has the sections "New Openings", "Find the Perfect Place – In Over 125 Locations" (a directory widget that did not render in any capture) and "Property Spotlight". There is no region grouping and no filters in the static page (https://jw-marriott.marriott.com/destinations/, shots/jw-marriott-finder-full-desktop.png).

### 7. Rooms presentation: score 4/10
- Hotel page (archive): a "Rooms and Suites" section and copy ("family hotel rooms and suites complete with plush pillowtop beds, elegant marble bathrooms"). The room list loads by script, so I could not see sizes or beds (https://www.marriott.com/en-us/hotels/longh-jw-marriott-grosvenor-house-london/overview/, archive 12 Aug 2026).

### 8. Rates and offers: score 3/10
- No prices on the brand site. The hotel page carries the Marriott banner "Earn 3 Free Nights + 50,000 Bonus Points" (archive, same URL). The brand home ends with a Marriott Bonvoy "Join Now" / "Sign In" block (https://jw-marriott.marriott.com/). I did not read an offers page.

### 9. Location and getting there: score 8/10
- "86-90 Park Lane, London, United Kingdom, W1K 7TN", "VIEW MAP", and airports with distances (21.6 KM, 14.4 KM, 39.7 KM). These come from the shared marriott.com template (archive, https://www.marriott.com/en-us/hotels/longh-jw-marriott-grosvenor-house-london/overview/).

### 10. Experiences and dining: score 7/10
- The hotel page lists 10 venues (JW Steakhouse, The Park Room "Live piano entertains our guests daily 2-6pm", Bourbon Bar, Corrigan's Mayfair and others) and Executive Lounge hours ("Everyday 6:00 AM-11:00 PM") (archive, same URL).
- The brand home has well-being pillars and a Flamingo Estate partnership (scent, playlists, honey) (https://jw-marriott.marriott.com/).

### 11. Trust and proof: score 5/10
- A Michelin mention ("MICHELIN-starred Man Ho Chinese Restaurant", https://jw-marriott.marriott.com/destinations/). The hotel page has a "Ratings & Reviews" block whose score loads by script (archive). The brand site shows no guest reviews.

### 12. Policies: score 7/10
- "Check-in: 3:00 pm", "Check-out: 12:00 pm", "Pets Welcome.", "Maximum Number of Pets in Room: 1" (archive, https://www.marriott.com/en-us/hotels/longh-jw-marriott-grosvenor-house-london/overview/). Cancellation: not checked.

### 13. Groups and events: score 6/10
- A "Weddings" page under "Nourish Your Soul" (https://jw-marriott.marriott.com/nourish-your-soul/weddings/, not read) and a "Wedding Possibilities" card on the home page. The hotel page has a "Meetings & Weddings" tab and a ballroom story ("seating up to 2000 guests") (archive). I did not check whether an enquiry form exists.

### 14. Visual design: score 7/10
- A calm, warm photography style, a thin sans-serif uppercase headline style, a white header with a single dark pill button, and a grey band behind the booking bar (shots/jw-marriott-home-full-desktop.png, shots/jw-marriott-home-full-phone.png). Polished where it renders. The page depends on one slow script to show anything at all.

### 15. Mobile: score 6/10
- Phone header: a hamburger on a rose-coloured block, the centred logo and "SIGN IN OR JOIN". No book or call button. A labelled "Destination" search box with a round search button sits right under the hero, on the first screen (shots/jw-marriott-home-full-phone.png).

### 16. Brand story: score 7/10
- "Our Heritage of Holistic Well-Being: Our founder, J. Willard Marriott, believed that taking care of himself allowed him to better care for others … over 100 JW Marriott hotels around the globe." (https://jw-marriott.marriott.com/). The finder says "over 125". Both versions are recorded (https://jw-marriott.marriott.com/destinations/).

## Information matrix
1 Book/Reserve button in desktop header: 2 ("Reserve Now", shots/jw-marriott-home-full-desktop.png, https://jw-marriott.marriott.com/)
2 Book button sticky: null (not checked)
3 Book button in phone header: 0 (shots/jw-marriott-home-full-phone.png)
4 Call button in phone header: 0 (same)
5 Destination field: 2 ("Destination" / "Where to?")
6 Dates field: 2 ("Dates")
7 Guests/rooms field: 1 (in the "Reserve Now" dialog only, "Rooms & Guests"; not in the hero bar)
8 Labels above the box: 2 (shots/jw-marriott-home-full-desktop.png)
9 Top menu 6 or fewer: 2 (3 items, https://jw-marriott.marriott.com/)
10 Plain menu words: 1 ("DESTINATIONS" is plain; "NOURISH YOUR SOUL" and "FAMILY BY JW™" are not)
11 Browse by trip type: 1 (well-being pillars "Be Mindful & Present", "Be Nourished", "Be Together"; no beach/city browse)
12 Places grouped by region: 0 (looked, https://jw-marriott.marriott.com/destinations/)
13 Location label on cards: 1 (photo captions like "JW Marriott Maldives Resort & Spa"; no location line on cards)
14 Cards follow location, name, sentence, action: 1 (name, sentence, action; no location)
15 Slideshow shows position: 2 (hotel page gallery "01 / 06", archive Grosvenor House)
16 Room photos per room type: null
17 Room size: null
18 Bed type and occupancy: null
19 "From" price before booking engine: 0 (home and finder, looked)
20 Offers page with plain terms: null (not checked)
21 Map or address on hotel page: 2 (archive, https://www.marriott.com/en-us/hotels/longh-jw-marriott-grosvenor-house-london/overview/)
22 Airport/transport directions: 2 (same)
23 Dining page per hotel with menus or hours: 1 (venues with some hours; menus not seen)
24 Spa/wellness page: null
25 Guest reviews or rating shown: 1 (block present; score loads by script)
26 Check-in/out times: 2 (same)
27 Cancellation policy before booking: null
28 Weddings/meetings enquiry form: 1 (Weddings page and Meetings & Weddings tab; form not checked)
29 Brand story or history: 2 (heritage section, https://jw-marriott.marriott.com/)
30 Language switch: 2 ("SELECT LANGUAGE"; /de-DE/, /fr-FR/, /ja-JP/, /zh-CN/ and others in the HTML)

## Best at
- A labelled booking bar on the first screen, with each label above its box and a placeholder that adds a hint ("Destination" / "Where to?") (shots/jw-marriott-home-full-desktop.png).
- A single dark "Reserve Now" pill as the only filled button in the header (https://jw-marriott.marriott.com/).
- A labelled search box on the phone's first screen (shots/jw-marriott-home-full-phone.png).

## Copy for Sthenara
- **Hero-overlap booking bar**: a white card that straddles the bottom edge of the hero, titled "BOOK A HOTEL", with "Destination" and "Dates" labels above the boxes. Applies to the home page first screen (https://jw-marriott.marriott.com/).
- **Label plus hint placeholder**: the label names the field ("Destination") and the placeholder asks a question ("Where to?"). Applies to all booking and enquiry fields (same).
- **Guest limits written into the field label**: "Adults (Maximum: 6 guests/room)". Applies to the rooms and guests picker (widget settings, https://jw-marriott.marriott.com/).

## Weak spots
- The whole page stays hidden until a third-party consent script answers. Visitors on a slow connection or with blockers can see a blank page (https://jw-marriott.marriott.com/).
- A different action word on every card ("Visit Hotel", "Discover More", "Explore More", "Uncover Grosvenor House") (https://jw-marriott.marriott.com/destinations/).
- The finder has no regions, no location lines and no filters in the static page (same).
- No book button in the phone header (shots/jw-marriott-home-full-phone.png).
- Hotel count contradiction: "over 100" (home) vs "over 125" (finder).

## Could not check
- Whether the header "Reserve Now" stays visible on scroll; the date picker and error text; the directory widget's results.
- Live marriott.com hotel pages (403; used the 12 Aug 2026 archive). Room detail, spa, offers and cancellation not checked.

Top-10 verdict: **No.** It does two of the owner's four patterns well: a labelled booking bar on the first screen and one "Reserve Now" in the header. That bar is worth citing as a component reference. But the menu uses slogans, the cards change their action word every time and lack a location line, the finder has no regions, and the phone header has no book button. The Luxury Collection runs on the same platform and the same booking widget and adds better cards and filters, so it is the stronger candidate for an open slot. JW Marriott does not displace anyone in the owner's top 10.
