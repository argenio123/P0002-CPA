# citizenM (https://www.citizenm.com → https://www.marriott.com/brands/citizenm.mi)

How it was read: live, 1 Dec 2026. `https://www.citizenm.com` returns **301 → https://www.marriott.com/brands/citizenm.mi**, so the old brand site no longer exists. I read the brand pages on marriott.com (home, locations, faqs) live, with headless Chrome screenshots at 1440 and 390 wide, plus WebFetch and curl for the HTML. marriott.com **hotel** pages (`/en-us/hotels/nyczt-.../`) returned **403 "Access Denied"** to headless Chrome, curl and WebFetch (Akamai bot block, "Retry-After: 28800"). For those I used web.archive.org raw HTML: overview 6 Jun 2026, rooms 25 Jan 2026, dining 11 Aug 2026. The archive pages rendered blank in the browser, so there are **no hotel-page screenshots**; hotel-page findings come from HTML text only. Flagship used: citizenM New York Times Square (NYCZT).

Screenshots: `shots/citizenm-home-desktop.png`, `-desktop-full.png` (with cookie banner), `-desktop-tabs.png`, `-desktop-cards.png`, `-desktop-scrolled.png`, `citizenm-home-phone.png`, `-phone-full.png`, `-phone-scrolled.png`, `citizenm-locations-desktop.png`.

What it is: a compact-room "affordable luxury" city-hotel brand that joined Marriott Bonvoy. Its own site and app are gone. The brand now lives as a skinned brand page on marriott.com, and its hotels use the standard Marriott hotel template.

## Owner's claims checked

- **Bold lowercase voice with red accents: confirmed, with limits.** Headings are lowercase: "a new breed of hotels in the center of it all", "we do things a bit differently around here", "iconic stays in iconic cities", "a brand for the people", "bigger bed = better dreams", "the four M's". The heading font is ChaletNewYorkNineteenSixty, 40px, weight 500. Red appears in the logo, the "view all hotels" and "find hotels" buttons, and the active-tab underline. But the Marriott chrome (header, footer, Bonvoy block) uses standard capitalisation ("Sign In Or Join", "Help"). Small labels are UPPERCASE ("DESTINATION", "OUR COMMUNITY", "FRANCE"), so the page is not lowercase throughout. (https://www.marriott.com/brands/citizenm.mi)
- **Tabs explaining the product: confirmed.** The exact tab labels, in order, are "bedrooms", "check-in", "canteenM", "living spaces", "art collection", under the heading "we do things a bit differently around here" and the line "Think compact rooms, speedy self-check-in, and smart design made for you." The tab sub-headings are "small room, big control", "self-check-in with just a tap", "24/7 snacks & beverages", "just like home (but better)" and "earth without art is just 'eh'". Bedrooms tab body: "Compact in size, big on comfort. Every room is built around one wall-to-wall XL king bed. Control lights, blinds, temperature & entertainment from a smart tablet." (https://www.marriott.com/brands/citizenm.mi)
- **Hotel cards with country, name and an arrow: confirmed, with a correction.** Each card is a photo with a small uppercase place label, a name and a chevron: "FRANCE / Paris Charles de Gaulle hotel", "IRELAND / Dublin St. Patrick's hotel", "NETHERLANDS / Rotterdam hotel", "TEXAS / Austin Downtown hotel", "DISTRICT OF COLUMBIA / Washington DC NoMa hotel". Correction: the label is a country for European hotels but a **state** for US hotels, so it is inconsistent. There is no sentence. There are 5 cards in a carousel with dots. (https://www.marriott.com/brands/citizenm.mi)
- **Moved onto the shared marriott.com template: confirmed.**
  - The brand page is the marriott.com brand template with a citizenM skin. It has the Marriott Bonvoy header ("Help", "English", "MARRIOTT BONVOY", "Sign In Or Join"), the "citizenM joins Marriott Bonvoy™" block, the "Your Lifelong Travel Partner for Every Journey" brand directory and the Marriott footer.
  - Hotel pages are the standard Marriott hotel template. They have the "Find & Reserve / Special Offers / Meetings & Events / Vacations / Our Brands" header, "Check Availability", "View Rates" and the standard FAQ block. Only the hotel sub-nav keeps one brand word: "Overview, Gallery, Bedrooms, Dining, Experiences". (archive 6 Jun 2026, https://www.marriott.com/en-us/hotels/nyczt-citizenm-new-york-times-square/overview/)
  - The FAQ states it outright: "The citizenM app and website are no longer available as of December 2025." (https://www.marriott.com/brands/citizenm/faqs.mi)
- **Owner rank 5 of 10:** plausible for brand voice. The site is weaker than its rank on booking and on navigation, which has only 2 brand menu items (see below).

## Evidence by dimension

### 1. First screen: score 6/10
- First screen on desktop is a full-width photo with the heading "a new breed of hotels in the center of it all", the line "Marriott Bonvoy welcomes citizenM, tech-forward hotels with style, location, and value." and one red button, "view all hotels". It is clear what the brand is. (https://www.marriott.com/brands/citizenm.mi, shots/citizenm-home-desktop.png)
- The search form is **below the fold** on desktop at 1440×900 (it starts about 1,000px down). On phone it shows at the bottom of the first screen: "DESTINATION Where next?" and "DATES Add dates". (shots/citizenm-home-phone.png)

### 2. Booking entry: score 4/10
- There is **no Book/Reserve button in the header**. Header items: "Help", "English", "MARRIOTT BONVOY", "Sign In Or Join"; brand sub-nav: "locations", "faqs". (https://www.marriott.com/brands/citizenm.mi)
- The form shows "DESTINATION" (placeholder "Where can we take you?"), "1 NIGHT" ("Tue, Dec 1 - Wed, Dec 2" or "Add dates") and a red "find hotels" button. "Rooms & Guests", "Special Rates" and "Use Points/Awards" are in the page code (WebFetch) but did not show in the form state I captured. (https://www.marriott.com/brands/citizenm.mi, shots/citizenm-home-desktop-full.png)
- The header stays on screen when scrolling (it was still at top=0 after scrolling 1,800px), but it has no booking action.
- Hotel pages use the Marriott "Check Availability" form: "DATES", "Rooms & Guests", "Special Rates", "View Rates", "Find a Room". (archive 6 Jun 2026, overview URL above)

### 3. Form labels: score 6/10
- Labels sit above the value in small caps with an icon: "DESTINATION", "DATES" on phone, "1 NIGHT" on desktop. The placeholders are different text: "Where can we take you?" and "Where next?". (https://www.marriott.com/brands/citizenm.mi, https://www.marriott.com/brands/citizenm/locations.mi)
- The dates field is labelled "1 NIGHT" on desktop but "DATES" on phone, so the same field has two labels.
- Error text was not tested.

### 4. Navigation: score 5/10
- The brand menu has 2 items, "locations" and "faqs", both plain. There are no menu items for rooms, offers, meetings or about. Everything else is Marriott utility links. (https://www.marriott.com/brands/citizenm.mi)

### 5. Labels and microcopy: score 7/10
- Tab labels are concrete nouns ("bedrooms", "check-in"), backed by specifics: "XL king bed", "self-check-in". The "four M's" are named and explained: "canteenM: Hungry? Thirsty? Whatever you crave, we've got you covered 24/7.", "societyM: Creative meeting and coworking spaces for your next big idea.", "cloudM: Rooftop bars…", "collectionM: Curated chaos with inspiring art…". (https://www.marriott.com/brands/citizenm.mi)
- Some lines are wit with no information: "earth without art is just 'eh'". The FAQ gives hard numbers: "it takes just 60 seconds to check in and 30 seconds to check out". (https://www.marriott.com/brands/citizenm/faqs.mi)

### 6. Place cards: score 5/10
- Cards show place label → name → chevron, with no sentence. The label is a country or a US state (inconsistent). (https://www.marriott.com/brands/citizenm.mi)
- The locations page has "explore locations" with "Map" and "List" tabs and a "featured hotels" carousel ("citizenM Dublin St Patrick's hotel", "citizenM Rotterdam hotel", "citizenM Washington DC NoMa hotel"). **The map and list did not load in headless Chrome** (spinner only; clicking "List" added nothing), so I could not check grouping by region. There is no trip-type browse. (https://www.marriott.com/brands/citizenm/locations.mi, shots/citizenm-locations-desktop.png)

### 7. Rooms presentation: score 6/10
- Brand page: "bigger bed = better dreams. Every room is comfy and cleverly designed for up to two adults with an XL king bed, wall-to-wall window, power shower and super-fast Wi-Fi." The section has a 5-photo carousel. (https://www.marriott.com/brands/citizenm.mi)
- Hotel rooms page (archive 25 Jan 2026): the room data lists one type, "Guest room", described as "1 King, Mini fridge, 150sqft/14sqm", with "maxOccupancy":2. The page also says "Please note: all room sizes are approximate." (https://www.marriott.com/en-us/hotels/nyczt-citizenm-new-york-times-square/rooms/)
- FAQ: "Are citizenM rooms small?" Answer: "compact by design". (https://www.marriott.com/brands/citizenm/faqs.mi)

### 8. Rates and offers: score 3/10
- No offers on the brand pages. The hotel page has "Rooms From / Night Rates vary by date & room type" but **no number in the archived HTML** (it is filled in by script). It also has "Offers & Packages / View All Offers" and a Bonvoy banner, "Earn 3 Free Nights + 50,000 Bonus Points". I did not read the offers page. (archive 6 Jun 2026, overview URL)
- Loyalty rate: "earning power: Join today and start earning 10 points per $1 USD spent and 1 Elite Night Credit for every night on a per stay basis at citizenM." with a "join now" button. (https://www.marriott.com/brands/citizenm.mi)

### 9. Location and getting there: score 6/10
- Hotel address: "218 West 50th Street, New York, New York, USA, 10019", "Tel: +1 212-4613638", "View Map". Airport: "John F Kennedy International Airport, Distance from Property: 20.0 Miles", "This hotel does not provide shuttle service." The description adds "eight subway lines are just outside your door" and "LaGuardia just 42 minutes away by car". (archive 6 Jun 2026, overview URL)

### 10. Experiences and dining: score 6/10
- Dining page lists "canteenM", "Multiple cuisines" ("24/7 bar-restaurant"), and "cloudM Rooftop Bar", "Everyday 4:00 PM-12:00 AM", "All 21+ are welcome", with a "Book a Table" button. FAQ: "No, room service is not offered" and "Buffet breakfast is available … for a fee." No menus seen. (archive 11 Aug 2026, https://www.marriott.com/en-us/hotels/nyczt-citizenm-new-york-times-square/dining/)
- No spa. Gym: "Our gym is open 24/7". (overview, archive)

### 11. Trust and proof: score 4/10
- The hotel page has a "Ratings & Reviews" section ("Bazaar Voice"), but the score and count are loaded by script and **not visible in the archive**. Also listed: "Certifications: Breeam Certified". No awards or press on the brand pages. Loyalty is through Marriott Bonvoy. (overview archive, https://www.marriott.com/brands/citizenm.mi)

### 12. Policies: score 7/10
- Hotel page: "Check-in: 2:00 pm", "Check-out: 11:00 am", "Minimum Age to Check In 18", "Pets Not Allowed", "No on-site parking, we suggest Spothero.com for parking options. Parking Fees apply." These are repeated in the FAQ. (overview archive)
- Cancellation: no policy found. The brand FAQ says only "go to Marriott reservation lookup". (https://www.marriott.com/brands/citizenm/faqs.mi)

### 13. Groups and events: score 4/10
- FAQ questions: "Do citizenM hotels have meeting rooms?" (answer: "Select citizenM hotels offer societyM meeting rooms."), "I want to make a group booking at citizenM.", "I want to book a meeting room at citizenM." (https://www.marriott.com/brands/citizenm/faqs.mi)
- The hotel rooms page has "Stay Together / Book a Room Block / Contact Us to Get Started". There is no Meetings & Events tab in the hotel sub-nav and no wedding content. (rooms archive)

### 14. Visual design: score 7/10
- Strong art direction: red logo and buttons, art-filled interiors, generous white space, rounded cards. The Marriott Bonvoy wordmark and "Sign In Or Join" pill take more header space than the brand. (shots/citizenm-home-desktop.png)

### 15. Mobile: score 5/10
- Phone header: hamburger "Open Menu" (50×56), citizenM logo, MARRIOTT BONVOY wordmark, account icon. It stays at the top on scroll. **No Book or Call button.** The search card sits right under the hero. (shots/citizenm-home-phone.png, https://www.marriott.com/brands/citizenm.mi)

### 16. Brand story: score 7/10
- "a brand for the people" has three panels: "OUR COMMUNITY / mobile citizens", "OUR PEOPLE / our ambassadors" and "OUR HERITAGE / reinventing an industry". The heritage panel reads "During his days in fashion, citizenM founder Rattan Chadha sent designers to the world's fashion capitals, and all returned with the same complaint: uninspiring hotels." The page also has "the four M's". There is no separate about page. (https://www.marriott.com/brands/citizenm.mi)

## Information matrix
1 Book/Reserve button in the desktop header: 0 (https://www.marriott.com/brands/citizenm.mi; only "Sign In Or Join")
2 Book button stays visible on scroll (sticky): 0 (the header is sticky but has no book button; same URL)
3 Book button in the phone header: 0 (same URL, phone)
4 Call/phone button in the phone header: 0 (same URL, phone)
5 Search form: destination field: 2 ("DESTINATION", same URL)
6 Search form: dates field: 2 ("1 NIGHT" / "DATES", same URL)
7 Search form: guests/rooms field: 1 (in page code; not visible in the brand form state captured. Shown on hotel pages: "Rooms & Guests", overview archive 6 Jun 2026)
8 Labels above the box, not only placeholder: 2 (small-caps labels above the values, same URL)
9 Top menu has 6 or fewer items: 2 (2 items: "locations", "faqs")
10 Menu labels are plain words: 2 (same)
11 Browse by trip type or theme: 0 (looked on home and locations; none)
12 Places grouped by region: null (the locations map and list did not load, https://www.marriott.com/brands/citizenm/locations.mi)
13 Location label above place headlines or on cards: 2 ("FRANCE", "TEXAS"…, https://www.marriott.com/brands/citizenm.mi)
14 Cards follow location → name → sentence → action: 1 (no sentence; a chevron instead of a worded action)
15 Slideshow shows position or progress: 1 (dots and "Previous / Next"; no "1 / n", same URL)
16 Room photos per room type: 1 (room photo carousel on the brand page; only one room type; rooms-page photos not seen in archive HTML)
17 Room size shown: 2 ("150sqft/14sqm", rooms archive 25 Jan 2026)
18 Bed type and occupancy shown per room: 2 ("1 King", "maxOccupancy":2 / "up to two adults")
19 "From" price or member rate before the booking engine: 1 ("Rooms From / Night" label with no figure in the archive; "10 points per $1 USD" on the brand page)
20 Offers page with plain terms: null (offers page not read)
21 Map or address on the hotel page: 2 (address and "View Map", overview archive)
22 Airport or transport directions: 2 (JFK "20.0 Miles", subway lines, "no shuttle")
23 Dining page per hotel with menus or hours: 1 (hours for cloudM; canteenM "24/7"; no menus; dining archive 11 Aug 2026)
24 Spa/wellness page: 0 (gym only, overview archive)
25 Guest reviews or rating shown: 1 ("Ratings & Reviews" section present; score not visible in the archive)
26 Check-in and check-out times: 2 ("2:00 pm" / "11:00 am")
27 Cancellation policy findable before booking: 0 (not on the hotel overview or the FAQ; the FAQ points to reservation lookup)
28 Weddings/meetings enquiry form: 1 ("Book a Room Block / Contact Us to Get Started"; the FAQ mentions meeting rooms; no wedding path)
29 Brand story or history page: 1 (heritage section on the brand home; no separate page)
30 Language or currency switch: 2 ("English" selector: Español, Français, Italiano, Nederlands; https://www.marriott.com/brands/citizenm.mi)

## Best at
- Explaining an unusual product in five plain tabs ("bedrooms", "check-in", "canteenM", "living spaces", "art collection"), each with one concrete fact. (https://www.marriott.com/brands/citizenm.mi)
- A consistent, recognisable voice (lowercase heads, red accents) that survives even inside the Marriott template. (same URL)
- An honest room promise up front: "up to two adults with an XL king bed", and the FAQ "Are citizenM rooms small?" answered directly. (https://www.marriott.com/brands/citizenm/faqs.mi)
- Hard service numbers in the FAQ: "60 seconds to check in and 30 seconds to check out". (same FAQ)

## Copy for Sthenara
1. **A "how we do it" tab strip on the home page.** 4-6 one-word tabs, each showing a photo, a short heading and 2-3 sentences of fact. Use it to explain what is different about the stay (rooms, arrival, food, shared spaces). Source: https://www.marriott.com/brands/citizenm.mi ("we do things a bit differently around here").
2. **Small-caps field labels with an icon above a friendly placeholder.** For example "DESTINATION" with "Where can we take you?". Use one label per field everywhere; citizenM uses "1 NIGHT" on desktop and "DATES" on phone, so avoid that. Source: https://www.marriott.com/brands/citizenm/locations.mi.
3. **Answer the doubt directly in the FAQ.** Name the worry ("Are … rooms small?") and answer it with a fact. Put this on the rooms page and the FAQ. Source: https://www.marriott.com/brands/citizenm/faqs.mi.
4. **Named venues with one-line jobs.** canteenM, cloudM, societyM, collectionM each get one sentence saying what it is for. Use this pattern on the dining and experiences hub. Source: https://www.marriott.com/brands/citizenm.mi ("the four M's").
5. **A short founder or heritage panel inside the home page** instead of a hidden about page. Source: same URL ("OUR HERITAGE / reinventing an industry").

## Weak spots
- No book button in the header on desktop or phone, and the search form sits below the fold on desktop. (https://www.marriott.com/brands/citizenm.mi)
- The brand menu has only 2 items. There is no path to offers, meetings or rooms from the brand page. (same URL)
- Place cards mix countries and US states ("FRANCE" vs "TEXAS") and have no sentence. (same URL)
- The locations map and list failed to load in my browser, leaving only 3 featured hotels visible. (https://www.marriott.com/brands/citizenm/locations.mi)
- The brand voice vanishes on hotel pages, which become the generic Marriott template ("Find & Reserve", "View Rates"). (archive 6 Jun 2026, https://www.marriott.com/en-us/hotels/nyczt-citizenm-new-york-times-square/overview/)
- No cancellation policy was findable. (https://www.marriott.com/brands/citizenm/faqs.mi)

## Could not check
- Live marriott.com hotel pages (403 bot block). Hotel overview, rooms and dining came from Wayback raw HTML (6 Jun 2026, 25 Jan 2026, 11 Aug 2026), with no screenshots.
- Review score and count, and the "From" price figure (both loaded by script).
- The locations map and list grouping (did not load).
- The offers page, the booking flow past the form, and form error text.
- The experiences page and hotel gallery.
