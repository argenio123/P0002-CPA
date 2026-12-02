# Autograph Collection (https://autograph-hotels.marriott.com/)

How it was read (1 Dec 2026, lighter depth: home, finder, one hotel page plus its rooms page, booking entry):
- **Local headless browser: blank** (Chrome, plain headless, normal user agent, no stealth, no proxy). The page runs on the same pacsys platform as JW Marriott, with the same cause: components hidden while a script waits on the OneTrust consent script. HTTP 200, not a bot block. The phone capture showed only the cookie banner and footer. The web.archive.org copy (22 Nov 2026) was also blank in the browser.
- **Cloud browser screenshots (Apify "apify/screenshot-url", Apify proxy turned off)**, 1 Dec 2026: shots/autograph-collection-home-full-desktop.png (header and first row rendered; the rest blank), shots/autograph-collection-home-full-phone.png (most sections rendered), shots/autograph-collection-finder-full-desktop.png. The blank local captures are shots/autograph-collection-home-desktop.png and -phone.png.
- **Live fetch (WebFetch and curl, HTTP 200)** of the home, /locations/ and /about/ pages.
- **Hotel pages: archive only** (marriott.com 403). The Mayflower Hotel, Autograph Collection: overview **archived 16 Jul 2026** (https://www.marriott.com/en-us/hotels/wasak-the-mayflower-hotel-autograph-collection/overview/) and rooms page **archived 16 Feb 2026** (https://www.marriott.com/en-us/hotels/wasak-the-mayflower-hotel-autograph-collection/rooms/).

What it is: Marriott's collection of independent hotels. Each hotel gets a number ("No. 87 // The Mayflower Hotel"), and the line is "Exactly like nothing else". The brand site is on the shared pacsys platform. Hotel pages and booking are on marriott.com.

Owner's claims checked:
- "Not judged visually (loaded blank)": **confirmed and explained** (consent-script dependency). It renders in a cloud browser (shots/autograph-collection-home-full-phone.png).
- "One main booking button always in the same place": **confirmed on desktop.** A grey "Reserve Now" pill sits at the right end of the menu row on the home and the finder (shots/autograph-collection-home-full-desktop.png, shots/autograph-collection-finder-full-desktop.png). Sticky: not checked. **Corrected on phone:** the header has a hamburger, the logo and "SIGN IN OR JOIN US", with no book button (shots/autograph-collection-home-full-phone.png).
- "Every form field labelled above the box": **confirmed.** "Where" sits above "Choose a Destination", with a round search button (shots/autograph-collection-home-full-phone.png). The widget settings use the labels "Where" / "When" and the submit "EXPLORE" (https://autograph-hotels.marriott.com/).
- "Short top menu of 3-6 plain words": **partly.** 3 items: "AUTOBIOGRAPHY" (a brand pun for "About"), "LOCATIONS", "STORIES" (https://autograph-hotels.marriott.com/).
- "Place cards: location, then name, then one sentence, then one action": **partly.** Story cards come close: "Bankside Hotel, London, UK" / "Art Lovers Welcome" / one sentence / "Read More". The "New & Noteworthy" cards put the name and place in one caps line ("UNION CLUB, PURDUE, INDIANA"), then a long paragraph, then "Book Now" (https://autograph-hotels.marriott.com/).

## Evidence by dimension

### 1. First screen: score 6/10
- Desktop: the header, then a four-photo mosaic of interiors (shots/autograph-collection-home-full-desktop.png). Phone: one photo, "EXACTLY LIKE NOTHING ELSE", "A global collection of distinctive independent hotels carefully crafted to leave a lasting imprint.", "EXPLORE OUR LOCATIONS >", a 10-dot slideshow indicator, then the labelled "Where" search (shots/autograph-collection-home-full-phone.png).
- In the HTML, all 10 slides carry the same headline and sentence, so the slideshow repeats one message 10 times (https://autograph-hotels.marriott.com/).

### 2. Booking entry: score 6/10
- Header "Reserve Now" opens a dialog titled "EXPLORE THE UNEXPECTED" with "Destination" ("Where to?"), "Dates", "Rooms & Guests" and the submit "EXPLORE" (widget settings, https://autograph-hotels.marriott.com/).
- The home teaser has "Explore the unexpected" with "Where" ("Choose a Destination") and "When". The locations page has a "Collection Availability" dialog (submit "Submit") and a directory "Find a Hotel" (submit "Explore") (https://autograph-hotels.marriott.com/locations/ HTML).
- So the header button says "Reserve Now" but the form behind it says "EXPLORE": the words do not match.

### 3. Form labels: score 7/10
- Visible label above the box ("Where"), with a placeholder that gives an instruction ("Choose a Destination") (shots/autograph-collection-home-full-phone.png). Error text: not checked.

### 4. Navigation: score 6/10
- 3 items plus "SELECT LANGUAGE English", "SIGN IN OR JOIN US", the Bonvoy logo and "Reserve Now". "AUTOBIOGRAPHY" is not a plain word (https://autograph-hotels.marriott.com/).

### 5. Labels and microcopy: score 4/10
- **Placeholder Latin text in the live page HTML**: "Dolore Enim Ipsum laborum sit incididunt commodo quis excepteur cillum qui reprehenderit fugiat mollit…", inside a carousel content block under "STAYS THAT WILL LEAVE YOU SPEECHLESS" (https://autograph-hotels.marriott.com/, fetched 1 Dec 2026). It was not visible in my phone capture (that block showed the heading, one sentence and a video). I could not confirm whether any visitor sees it.
- The submit says "EXPLORE" instead of a booking word (see 2). Elsewhere the words are plain: "Book Now", "Read More", "View All Locations", "Explore the Hotels" (same).

### 6. Place cards: score 6/10
- Browse by theme on the locations page: "BEACHSIDE GETAWAYS", "RICH WITH HISTORY", "HIDDEN GEMS", "CENTERED IN THE ARTS", each with one sentence and "Explore" (https://autograph-hotels.marriott.com/locations/).
- The same four themes appear on the home page as "Curated For You" with "Explore the Hotels" (https://autograph-hotels.marriott.com/).
- No region grouping was visible. The directory widget ("Find a Hotel", "Select a property") did not render in any capture.
- Instagram cards show the hotel number: "No. 104 // Inn at Bay Harbor" (https://autograph-hotels.marriott.com/).

### 7. Rooms presentation: score 5/10
- The Mayflower rooms page (archive 16 Feb 2026) lists "Presidential Suite", "Deluxe Larger Room", "One Bedroom Suite" and "Deluxe One Bedroom Suite", each with a paragraph. Beds are stated for some ("Choose from one king or two double beds"; "a king bed"). Size is given once ("the magnificent Mayflower Suite boasting 2,200 square feet", overview). There is also a "Discover The Mayflower Hotel - 3D" tour link (https://www.marriott.com/en-us/hotels/wasak-the-mayflower-hotel-autograph-collection/rooms/).

### 8. Rates and offers: score 3/10
- No prices on the brand site. The rooms page has "MARRIOTT BONVOY Book this hotel and join Marriott Bonvoy free at checkout. Book Now" and the banner "Earn 3 Free Nights + 50,000 Bonus Points" (archive). No offers page in the brand menu.

### 9. Location and getting there: score 8/10
- "1127 Connecticut Avenue NW, Washington, District Of Columbia, USA, 20036", "VIEW MAP", three airports ("Ronald Reagan Washington National Airport … 4.3 Miles", Dulles, BWI) (archive overview).

### 10. Experiences and dining: score 6/10
- The hotel page has "Restaurants & Bars" and "Experiences" tabs (archive). The brand site carries hotel stories ("Grand Universe Lucca, Italy / Journey through the eras") and an "AUTOGRAPH COLLECTION ALL-INCLUSIVE" section (https://autograph-hotels.marriott.com/, https://autograph-hotels.marriott.com/locations/).

### 11. Trust and proof: score 5/10
- Instagram posts from guests and creators with credits ("Photo // @jwbarger"), and a "Ratings & Reviews" block on the hotel page with the score loaded by script (https://autograph-hotels.marriott.com/, archive). No review scores on the brand site.

### 12. Policies: score 7/10
- "Check-in: 4:00 pm", "Check-out: 12:00 pm", "Pets Not Allowed" (archive Mayflower overview). Cancellation: not checked.

### 13. Groups and events: score 5/10
- The hotel page has a "Meetings & Weddings" tab (archive). The brand home has no events entry. "Meetings" appears only in the footer (https://autograph-hotels.marriott.com/). The About page has a "Plan an Event" link (per WebFetch of https://autograph-hotels.marriott.com/about/). Form not checked.

### 14. Visual design: score 7/10
- An editorial look: a thin geometric sans in wide-tracked caps ("EXACTLY LIKE NOTHING ELSE"), a mosaic of moody interiors, teal accent links, and a grey "Reserve Now" pill (shots/autograph-collection-home-full-phone.png, shots/autograph-collection-home-full-desktop.png).
- The desktop cloud capture came out 1635 px wide at a 1440 px viewport. That suggests something overflows sideways, but I have not confirmed it.

### 15. Mobile: score 6/10
- Phone: a labelled search on the first screen, a slideshow with visible position dots (10), large tap targets for the arrows. No book or call button in the header (shots/autograph-collection-home-full-phone.png).

### 16. Brand story: score 7/10
- "AUTOBIOGRAPHY": "Discover a collection of independent hotels handpicked for originality and passion…", "Upon joining the collection, each hotel is appointed with a unique number honoring its individuality" (https://autograph-hotels.marriott.com/about/).

## Information matrix
1 Book/Reserve button in desktop header: 2 ("Reserve Now", shots/autograph-collection-home-full-desktop.png)
2 Book button sticky: null
3 Book button in phone header: 0 (shots/autograph-collection-home-full-phone.png)
4 Call button in phone header: 0 (same)
5 Destination field: 2 ("Where" / "Choose a Destination")
6 Dates field: 2 ("When" in the teaser; "Dates" in the dialog, https://autograph-hotels.marriott.com/ HTML)
7 Guests/rooms field: 2 ("Rooms & Guests" in the dialog)
8 Labels above the box: 2 (shots/autograph-collection-home-full-phone.png)
9 Top menu 6 or fewer: 2 (3 items)
10 Plain menu words: 1 ("LOCATIONS", "STORIES" plain; "AUTOBIOGRAPHY" is not)
11 Browse by trip type: 2 ("BEACHSIDE GETAWAYS", "RICH WITH HISTORY", "HIDDEN GEMS", "CENTERED IN THE ARTS", https://autograph-hotels.marriott.com/locations/)
12 Places grouped by region: null (not in the static page; the directory widget did not render)
13 Location label on cards: 1 (location inside the heading, "UNION CLUB, PURDUE, INDIANA"; story cards "Bankside Hotel, London, UK")
14 Cards follow location, name, sentence, action: 1 (story cards close; New & Noteworthy cards use long paragraphs)
15 Slideshow shows position: 2 (10 dots, shots/autograph-collection-home-full-phone.png)
16 Room photos per room type: null (photos not visible in the archive text)
17 Room size: 1 (one suite only, "2,200 square feet", archive overview)
18 Bed type and occupancy: 1 (beds for some rooms; occupancy not shown, archive rooms page)
19 "From" price before booking engine: 0 (home and locations, looked)
20 Offers page with plain terms: 0 (no offers link in the brand menu or footer)
21 Map or address on hotel page: 2 (archive Mayflower)
22 Airport/transport directions: 2 (archive Mayflower)
23 Dining page per hotel with menus or hours: 1 ("Restaurants & Bars" tab; not opened)
24 Spa/wellness page: null
25 Guest reviews or rating shown: 1 (block present; score loads by script)
26 Check-in/out times: 2 ("Check-in: 4:00 pm")
27 Cancellation policy before booking: null
28 Weddings/meetings enquiry form: 1 ("Meetings & Weddings" tab; form not checked)
29 Brand story or history: 2 (https://autograph-hotels.marriott.com/about/)
30 Language switch: 2 ("SELECT LANGUAGE English")

## Best at
- Browsing by trip type with four plainly named themes, each with one sentence (https://autograph-hotels.marriott.com/locations/).
- A slideshow that shows the visitor's position (dots), plus prev/next arrows (shots/autograph-collection-home-full-phone.png).
- A hotel identity device: every hotel gets a number ("No. 87 // The Mayflower Hotel") (https://autograph-hotels.marriott.com/).

## Copy for Sthenara
- **Trip-type tiles**: theme name in caps, one sentence, one action. Applies to a "ways to stay" or experiences section (https://autograph-hotels.marriott.com/locations/).
- **Slideshow with a visible position indicator** (dots or "1 / 10"). Applies to hero and gallery carousels (shots/autograph-collection-home-full-phone.png).
- **A label above the search box plus an instruction placeholder** ("Where" / "Choose a Destination"). Applies to search and booking fields (same).

## Weak spots
- Placeholder Latin text in the live home HTML (https://autograph-hotels.marriott.com/).
- The header says "Reserve Now" but the form says "EXPLORE". A booking path should use one word throughout (same).
- One headline repeated across 10 hero slides (same).
- No region grouping, no prices and no offers on the brand site. Blank until the consent script answers.
- No book button in the phone header.

## Could not check
- Sticky header behaviour, date picker, error text, the directory results.
- Whether the Latin placeholder text is ever visible to visitors.
- Whether the page really overflows sideways on desktop.
- Live hotel pages (403; used the 16 Jul 2026 and 16 Feb 2026 archives). Spa, dining menus and cancellation not checked.

Top-10 verdict: **No.** It has good parts: labelled search, trip-type browsing and a slideshow position indicator. But it breaks two basics the owner values: the menu uses a pun ("AUTOBIOGRAPHY"), and the booking words disagree ("Reserve Now" opens a form that submits "EXPLORE"). Live placeholder Latin in the HTML also counts against polish. The Luxury Collection runs on the same platform with better cards and plainer words. Autograph should be cited only for its trip-type tiles and does not displace anyone in the owner's top 10.
