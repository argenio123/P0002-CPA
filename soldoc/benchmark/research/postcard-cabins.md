# Postcard Cabins (https://postcardcabins.com) — REFERENCE SITE

How it was read (1 Dec 2026):
- **Live fetch (curl)** of the postcardcabins.com redirects and its sitemap; full HTML of the 5 regional "Road Trips" pages still served on www.postcardcabins.com.
- **Live headless Chrome (rendered DOM + screenshots)** of the marriott.com brand-level pages: Postcard Cabins brand page, Outdoor Collection home, Locations, FAQs. Screenshots are in `research/shots/postcard-cabins-*.png`. Every screenshot has the Marriott cookie banner over it. The "phone" captures were taken at a 390 px window, but headless Chrome seems to have drawn the page wider and cropped it (the header logo is cut off at the right), so treat the phone layout as low-confidence.
- **Blocked:** every marriott.com **property ("outpost") page** (`/en-us/hotels/<code>-postcard-cabins-.../overview/`), every **offer page** (`/offers/...`) and the **availability calendar / booking engine** (`/search/availabilityCalendar.mi`). They returned Akamai "Access Denied" to headless Chrome and HTTP 403 to WebFetch. Archive.org copies could not be fetched in this session (tool permission refused). So **outpost-page layout, rooms page, prices, check-in times and cancellation terms were NOT read first-hand.** Where a search-engine summary gave a property fact, it is labelled "(search summary, page not opened)". It is not scored as seen.

What it is: Postcard Cabins (formerly Getaway) is a brand of small design-led cabins in groups ("Outposts") of "dozens of premium cabins", each about 1-2 hours' drive from a US city. It now sits inside Marriott's "Outdoor Collection by Marriott Bonvoy" next to Trailborn. The brand no longer has its own website: postcardcabins.com redirects to one marriott.com brand page, and each cabin site is booked through Marriott's standard property and booking template.

## Redirects (recorded with curl, 1 Dec 2026)
- `https://postcardcabins.com` → 301 → `https://www.postcardcabins.com/` → 301 → `https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi`
- `https://getaway.house/` (old Getaway domain) → 301 → the same Marriott brand page
- `www.postcardcabins.com/locations/`, `/gift-cards/`, `/faq/`, `/about/`, `/cabins/` → all 302 → the same Marriott brand page. The old FAQ, gift-card and about pages are gone.
- Still live on www.postcardcabins.com, listed in its sitemap (https://www.postcardcabins.com/sitemap.xml, lastmod 2026-10-14): `/greatlakes/`, `/hiddentrails/`, `/lonestar/`, `/heartland/`, `/pacificnorthwest/`. These are regional "Road Trips" landing pages on a separate CMS (Vizergy, footer "POWERED BY MDS").

## Owner's claims checked
Postcard Cabins is not in the owner's top-10 ranking. Here are the owner's four "shared patterns" checked against this site:
- "One main booking button always in the same place": **corrected for this site.** The Marriott brand page header has no Book button. It has "Help", "English", "MARRIOTT BONVOY" and "Sign In Or Join" (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi, screenshot `postcard-cabins-home-desktop.png`). Booking is a search bar below the hero ("Find Stays"). The regional pages do put "Book Now" in the menu (https://www.postcardcabins.com/greatlakes/). The site contradicts itself.
- "Every form field labelled above the box": **confirmed on the brand page.** "DESTINATION" sits above the placeholder "Where can we take you?", and "1 NIGHT" sits above "Tue, Dec 1 - Wed, Dec 2" (screenshot `postcard-cabins-home-desktop-full.png`). The regional page widget labels "Arrival", "Departure", "Rooms", "Adults" and "Promo Code" (https://www.postcardcabins.com/greatlakes/).
- "Short top menu of 3-6 plain words": **confirmed.** "Locations", "Postcard Cabins", "Trailborn Hotels", "FAQs" (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).
- "Place cards: location, name, one sentence, one action": **partly.** Brand-page cards go location → name → arrow, with no sentence ("Wild Rose, WI" / "Postcard Cabins Wild Rose") (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi). Regional-page cards go name + town → one sentence → **two** actions ("Book Now" + "Explore Barber Creek") (https://www.postcardcabins.com/greatlakes/).

## Every menu label, verbatim
- Marriott brand page, top bar: "Help", "English", "Sign In or Join". Sub-menu: "Locations", "Postcard Cabins", "Trailborn Hotels", "FAQs". On phone: a hamburger ("Open Menu") (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).
- Regional pages: "Home", "Great Lakes Road Trips", "Hidden Trails Road Trips", "Lone Star Road Trips", "Heartland Road Trips", "Pacific Northwest Road Trips", "Book Now" (https://www.postcardcabins.com/greatlakes/).
- Brand-page section tabs: "Our cabins", "Our surroundings", "Room for more", "Doggy stays" (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).
- Locations page filters: "Locations", "Activities", "Amenities", "Property Type". View toggle: "Map" / "List". Count: "36 properties" (all Outdoor Collection, including Trailborn and RESET) (https://www.marriott.com/brands/outdoor-collection/locations.mi).

## Main button labels and whether they stay visible
- Brand page: hero button "View Destinations". It links to a Marriott search list of 29 Postcard Cabins codes, opened in map view. The search-bar button is "Find Stays". Section buttons are "Inquire Now" (groups), "View All FAQs", "Join Now", "Learn More" and "Download App" (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).
- Sticky: the brand page header shows no booking button at all. Whether the search bar stays visible on scroll could not be seen, because the full-page screenshot does not show scroll behaviour (null).
- Regional pages: "Book Now" is in the menu and opens a "RESERVATIONS" pop-up. The CSS has a `.scrolled #navContainer` state, which suggests the header changes on scroll, but this was not seen visually. Each outpost card has its own "Book Now", which deep-links to `marriott.com/search/availabilityCalendar.mi?propertyCode=AZOBC`, and a region-wide "Book Now Adventures in Great Lakes Region" goes to a multi-property list (https://www.postcardcabins.com/greatlakes/).

## Exact order of information
**Outpost (property) page on marriott.com: could not be read (Akamai block).** Search results show the template's sub-pages: `/overview/`, `/rooms/`, `/experiences`, `/plan-your-stay/` (e.g. https://www.marriott.com/en-us/hotels/azobc-postcard-cabins-barber-creek-outdoor-collection-bonvoy/rooms/, https://www.marriott.com/en-us/hotels/atlco-postcard-cabins-chattahoochee-outdoor-collection-bonvoy/plan-your-stay/). These are the generic Marriott property-template tabs, not a cabin-specific layout.

**Regional "location" page** (https://www.postcardcabins.com/greatlakes/; the other four regions use the same layout):
1. Header: "Postcard Cabins | Outdoor Collection" logo pair, region menu, "Book Now"
2. Full-height photo hero: "Take the Scenic Route" / "EXPLORE GREAT LAKES CABIN ESCAPES"
3. Intro: "Escape to nature" plus a 2-sentence paragraph, then the button "Book Now Adventures in Great Lakes Region"
4. "Discover our outposts". The subline is "Postcard Cabins makes it easy to unplug, recharge, and enjoy the outdoors without traveling far."
5. One card per outpost: photo (opens a larger view) → name + town/state ("Barber Creek Grand Junction, MI") → one sentence that **starts with the drive time from a city** → "Book Now" → "Explore Barber Creek" (goes to the marriott.com overview)
6. "Design-Forward Stays / Step inside your cabin": one paragraph listing everything in the cabin
7. "Limited Time Offer / SAVE UP TO 25%" with booking window and stay dates → "Book Now"
8. Footer: Marriott brand tiers ("Luxury", "Premium", "Select", "Midscale", "Longer Stays"), privacy, accessibility

**Brand page** (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi), order of headings:
1. Header (Outdoor Collection logo, the 4-item sub-menu)
2. Hero video/photo: "Adventure by day, comfort by night." / "Design-forward stays rooted in nature—with the comfort and confidence of Marriott Bonvoy®." / "View Destinations". **The photo has a pin-icon caption naming the outpost it shows ("Postcard Cabins Eastern Catskills"), and the caption links to that outpost.**
3. Search bar: "Destination" ("Where can we take you?"), "1 night" dates, "1 Room, 1 Guest", "Lowest Regular Rate" / "Use Points/Awards", "Find Stays"
4. "About Postcard Cabins", with 4 tabs (Our cabins / Our surroundings / Room for more / Doggy stays), each a photo plus text
5. "What's included at Postcard Cabins": 4 icon tiles: "Queen bed", "Dog friendly", "Campfire", "Kitchenette"
6. "Ways to enjoy your stay" carousel: "Sleep soundly", "The comforts of home", "Outside your door"
7. "Your cozy corner of the wild" photo carousel, with "Previous" / dots / "Next"
8. "Curated Cabins / Popular Postcard Cabins": 3 cards plus "Find Stays"
9. "Gather in the great outdoors" groups carousel: "Retreats & meetings", "Planning & support", "Celebrations", each with "Inquire Now"
10. "Get ready to disconnect": packing advice by traveller type: "Solo traveler", "Couples retreat", "Family adventures"
11. "Know before you go / Frequently asked questions": a 16-question accordion plus "View All FAQs"
12. Marriott Bonvoy benefits ("Earn points", "Explore benefits", "Get the App"), then the Marriott footer

## How prices appear
- **No nightly price was shown on any page that could be read.** The brand page, Locations, FAQs, Outdoor Collection home and all 5 regional pages show no "from" price. The only prices on them are fees and discounts:
  - "$50 cleaning fee" for dogs (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi, https://www.marriott.com/brands/outdoor-collection/faqs.mi)
  - "SAVE UP TO 25%" … "Book by December 15, 2026, for stays through January 30, 2027." (https://www.postcardcabins.com/greatlakes/, and the same text on /hiddentrails/, /lonestar/, /heartland/, /pacificnorthwest/)
  - Outdoor Collection offers: "Stay longer and save" and "Explore the outdoors with midweek savings", both labelled "MULTIPLE LOCATIONS" (https://www.marriott.com/brands/outdoor-collection.mi). The offer pages themselves were blocked.
  - Points: "10 Marriott Bonvoy Points per $1 USD eligible spend" (https://www.marriott.com/brands/outdoor-collection/faqs.mi)
- A daily **"Destination Fee"** is described by its contents but **its amount is never given** on the readable pages. The two pages describe the contents differently:
  - Brand page: "Three bundles of firewood with starters / A s'mores kit / Four servings each of coffee, tea, and hot chocolate / Two bottles of water / Snacks for your adventure" (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi)
  - FAQs page: "Three firewood bundles with fire starters, a s'mores kit, snack bundle with water, plus four servings each of coffee, tea, and hot chocolate—all replenished daily." (https://www.marriott.com/brands/outdoor-collection/faqs.mi)
- Live rates appear only inside the Marriott booking engine, which was blocked. No nightly rate was seen first-hand, so none is quoted here.

## How cabin interiors and specs are shown
- Brand-page tab "Our cabins": "Modern cabins with either a queen bed or bunk beds for a comfortable stay. Enjoy AC/heat, fresh linens, a private bathroom, kitchenette, workspace, and your own outdoor area with a fire pit." (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi)
- Tab "Room for more": "Just like our classic cabin but with two queen beds." The FAQ instead says "A queen bed or bunk bed for 2–4 guests". **The site contradicts itself** on whether the larger cabin has bunks or two queens (same URL; https://www.marriott.com/brands/outdoor-collection/faqs.mi).
- Icon row: "Queen bed", "Dog friendly", "Campfire", "Kitchenette". Then three short blocks: "Sleep soundly", "The comforts of home" ("Enjoy a kitchenette, private bathroom, hot shower, and included towels and toiletries."), "Outside your door" ("Campfire-ready cabins. Fire pit, grill, table, chairs. Firewood available.") (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi)
- The FAQ is the real spec sheet: "AC and heat", "Full bathroom with towels and biodegradable shower products", "Kitchen with stove, mini fridge, and basic cookware", "two-burner stovetop … a pot, and a pan", "A grill grate is also provided over the fire pit", "All cabins include power outlets", "In cold weather, hot water may be limited to 5-minute showers with a 30-minute recharge time.", "Each cabin has one designated parking spot." (https://www.marriott.com/brands/outdoor-collection/faqs.mi)
- Regional pages repeat one paragraph: "Your cabin comes with everything you need to settle in, including AC and heat, fresh linens, an en suite bathroom, a kitchenette with cookware and dishes, comfortable beds, and a workspace. Outside, enjoy a private fire pit, picnic table, outdoor seating, firewood and fire starters, and a Postcard s'mores kit for evenings around the fire." (https://www.postcardcabins.com/greatlakes/)
- **No cabin size (sq ft) on any page that could be read.** The per-property rooms page was blocked. Third-party OTAs list about 140 sq ft (search summary, not verified on marriott.com).

## How drive time from cities is shown
- On the regional pages, **every outpost sentence starts with drive time from a named city**:
  - "Just two hours from Chicago" (Barber Creek), "Just 90 minutes from Chicago" (Starved Rock), "Just an hour from Detroit" (The Thumb), "About 90 minutes from Milwaukee" (Wild Rose) (https://www.postcardcabins.com/greatlakes/)
  - "Only 45 minutes from St. Louis" (St Francois) (https://www.postcardcabins.com/heartland/)
  - "Just over an hour from Seattle" (Skagit Valley) (https://www.postcardcabins.com/pacificnorthwest/)
  - "Within reach of Pittsburgh" (Beaver Creek; vague, no number) (https://www.postcardcabins.com/hiddentrails/)
- Locations page: "Featured destinations by region" lists **city names, not cabin names**, under five regions: West ("Williams, AZ", "Los Angeles", "Mendocino, CA", "Portland, OR", "Seattle", "Jackson Hole"), Northeast, Southeast, Midwest ("Chicago", "Milwaukee", "Columbus", "St. Louis", "Detroit"), Southwest. Each city opens the outposts near it (https://www.marriott.com/brands/outdoor-collection/locations.mi).
- The search box's destination list is also grouped by metro area ("metroArea":"Chicago" → Postcard Cabins Barber Creek, Starved Rock; "Detroit" → The Thumb), from the page data (https://www.marriott.com/brands/outdoor-collection/locations.mi).
- Outdoor Collection home cards label outposts **by the nearest metro instead of the real town**: "Columbus, OH / Postcard Cabins Hocking Hills", "Minneapolis, MN / Postcard Cabins Kettle River" (https://www.marriott.com/brands/outdoor-collection.mi). The regional page gives Hocking Hills as "Nelsonville, OH". Two location styles are used for the same cabin.

## How arrival and check-in are explained
- "There's no front desk at Postcard Cabins™. All key details—including your cabin access code—will be sent via SMS, so it's essential to provide your mobile number when booking. You can also text us throughout your stay for support, special requests or questions." (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi)
- "You'll receive a confirmation email … key communications-your cabin access code, arrival and departure details, Outpost map, and Marriott Bonvoy® benefits-will be sent via SMS on the day of arrival and throughout your stay." (https://www.marriott.com/brands/outdoor-collection/faqs.mi). This means the site map of the Outpost arrives only on arrival day.
- "Daily housekeeping is not available. If you need anything during your stay, our support team is available 24/7 via the cabin's landline or SMS." (https://www.marriott.com/brands/outdoor-collection/faqs.mi)
- Check-in and check-out **times** are not on any brand-level page. A search summary of the Barber Creek marriott.com page gives "4:00 PM" / "11:00 AM" (page not opened).

## Brand voice (verbatim, with URL)
1. "Adventure by day, comfort by night." (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi)
2. "Fetch. Stay. Repeat." … "Dogs love the outdoors, too, and we've got your four-legged friend covered with essentials like a bowl and tie-out cable." (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi)
3. "Take on the trails with sturdy walking shoes and a reusable water bottle. Ready to unwind? Reach for a good book or your journal." (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi)
4. "Many of our guests enjoy the peaceful atmosphere of rainy days at our Outposts. We provide reading material and a deck of cards, and we recommend bringing board games, puzzles, a journal or other books to enjoy a cozy day inside." (https://www.marriott.com/brands/outdoor-collection/faqs.mi)
5. "Just 90 minutes from Chicago, explore canyons and waterfalls at nearby state parks, paddle at Heritage Harbor, then relax beneath the stars at your cabin." (https://www.postcardcabins.com/greatlakes/)
6. "Big adventure. Small footprint." (https://www.marriott.com/brands/outdoor-collection.mi)

What the voice does: it is warm and second-person. It uses short imperatives ("Fetch. Stay. Repeat."). It answers practical worries honestly ("5-minute showers", "Sorry, but we only allow dogs for now."). It follows a fixed rhythm: drive time → 2-3 nearby things to do → "then unwind around the fire". The outpost sentences are formulaic; nearly all end with "then … at your cabin" or "around the fire".

## Colours and type habits
- Regional pages (CSS on https://www.postcardcabins.com/greatlakes/): headings in **'Ltt Recoleta'** (a soft, rounded serif). Body, menu and buttons in **"futura-pt"**. A third font, "gelica", is declared but unused. Base size `html{font-size:18px}`, body `1.15rem` with line-height 1.6. Text and buttons are near-black `#212322`, intro blocks are warm cream `#f3efea`, and the scroll-to-top accent is forest green `rgba(24,64,41)`. The hero headline is set in sentence case, with the uppercase subline in Futura ("EXPLORE GREAT LAKES CABIN ESCAPES").
- Marriott brand page: Marriott's shared template, with dark charcoal `#1c1c1c` and an olive-brown `#66614e` (the band behind the search bar). Headlines use a high-contrast serif, and labels and eyebrows are small uppercase ("CURATED CABINS", "INSPIRATION, NATURALLY", "DIY TO WHITE GLOVE SERVICE"). Buttons are rounded pills. Icon tiles sit on warm beige squares (screenshot `postcard-cabins-home-desktop-full.png`).
- Photos: autumn woods, dark-clad cabins on wheels (the trailer chassis is visible in the hero), people round the fire pit, interior shots looking out through the big window by the bed. Same image style everywhere.

## Evidence by dimension

### 1. First screen: score 7/10
- Hero says what it is in 6 words and shows a real cabin (with visible trailer wheels), people and a fire pit. Button "View Destinations" (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi, `postcard-cabins-home-desktop.png`).
- The hero photo carries a pin-icon caption "Postcard Cabins Eastern Catskills" that links to that outpost (same URL).
- Minus: the Marriott and Outdoor Collection logo comes first and the Postcard Cabins name does not appear in the header. The cookie modal covers the centre. The regional page hero is full-height with only "Take the Scenic Route" and nothing to act on (`postcard-cabins-greatlakes-desktop.png`).

### 2. Booking entry: score 5/10
- Brand-page search bar sits under the hero: "Destination" / "1 night" / "1 Room, 1 Guest" / "Lowest Regular Rate" / "Find Stays" (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).
- The destination list groups outposts by nearest metro ("Chicago" → Barber Creek, Starved Rock) (https://www.marriott.com/brands/outdoor-collection/locations.mi).
- No Book button in the brand-page header (same URL).
- **Bug:** the regional-page "Book Now" pop-up's "Destinations" list holds Miami hotels ("CitizenM Miami Brickell", "W Miami", "JW Marriott Marquis Miami"…) and no cabins (https://www.postcardcabins.com/greatlakes/).
- Per-card "Book Now" deep-links straight to the property availability calendar (`availabilityCalendar.mi?propertyCode=AZOBC`) (same URL). The calendar itself was blocked.

### 3. Form labels: score 6/10
- "DESTINATION" label above the placeholder "Where can we take you?", and "1 NIGHT" above the date range (`postcard-cabins-home-desktop-full.png`, https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).
- Regional widget: "Arrival", "Departure", "Rooms", "Adults", "Promo Code" (https://www.postcardcabins.com/greatlakes/). Error text could not be checked.

### 4. Navigation: score 7/10
- 4 plain items: "Locations", "Postcard Cabins", "Trailborn Hotels", "FAQs" (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).
- Regional menu of 6 items, each ending in "Road Trips" (https://www.postcardcabins.com/greatlakes/).
- Minus: two separate websites with different menus. Nothing links back to postcardcabins.com regions from Marriott.

### 5. Labels and microcopy: score 7/10
- Tab labels "Our cabins / Our surroundings / Room for more / Doggy stays". Icon labels "Queen bed / Dog friendly / Campfire / Kitchenette" (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).
- Honest limits stated plainly: "In cold weather, hot water may be limited to 5-minute showers" (https://www.marriott.com/brands/outdoor-collection/faqs.mi).
- Minus, typos on the regional pages: "Adventures in Hartland Region" (https://www.postcardcabins.com/heartland/), "browse historic downtown Novasota", "About a hour from Austin" (https://www.postcardcabins.com/lonestar/), and in the meta keywords "Great Lakes road tip accommodations" (https://www.postcardcabins.com/greatlakes/). The Pacific Northwest title tag omits the brand: "Washington State Cabin Rentals" (https://www.postcardcabins.com/pacificnorthwest/).

### 6. Place cards: score 7/10
- Brand-page cards: location above name, "Wild Rose, WI / Postcard Cabins Wild Rose", photo-led, with an arrow (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).
- Regional cards: name + town, then one sentence starting with drive time, then "Book Now" and "Explore …" (https://www.postcardcabins.com/greatlakes/).
- Grouped by 5 regions and by nearest city. Filters "Locations / Activities / Amenities / Property Type" plus Map/List (https://www.marriott.com/brands/outdoor-collection/locations.mi).

### 7. Rooms presentation: score 6/10
- Two cabin types are explained in tabs with photos ("Our cabins", "Room for more"). Specs come from icons, three short blocks and the FAQ (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).
- No sq ft and no floor plan on readable pages. The per-property rooms page was blocked. The two-queen vs bunk contradiction is noted above.

### 8. Rates and offers: score 3/10
- No "from" price on any readable page. Destination Fee contents are listed but the amount is not (https://www.marriott.com/brands/outdoor-collection/faqs.mi).
- Offer has a plain booking window: "Book by December 15, 2026, for stays through January 30, 2027." (https://www.postcardcabins.com/greatlakes/). The offer detail pages were blocked.

### 9. Location and getting there: score 6/10
- Drive time from a city in every outpost blurb (https://www.postcardcabins.com/greatlakes/).
- Map of all properties on Locations (https://www.marriott.com/brands/outdoor-collection/locations.mi).
- Address, airport and directions sit on property pages, which were blocked. Exact Outpost map is sent by SMS on arrival day (https://www.marriott.com/brands/outdoor-collection/faqs.mi).

### 10. Experiences and dining: score 5/10
- No on-site food, stated plainly: "There is no restaurant or café on site, so we recommend bringing your own food" (https://www.marriott.com/brands/outdoor-collection/faqs.mi).
- Nearby activities are named per outpost ("hike the Ice Age Trail, fish nearby trout streams") (https://www.postcardcabins.com/greatlakes/).
- "Ways to enjoy your stay" and traveller-type cards (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi). Property "experiences" pages exist but were blocked.

### 11. Trust and proof: score 4/10
- Three guest quotes labelled "GUEST AT POSTCARD CABINS", e.g. "Exactly what I needed: peace and quiet in nature with my pup." (https://www.marriott.com/brands/outdoor-collection.mi).
- The Marriott Bonvoy loyalty programme is the main trust signal ("with the comfort and confidence of Marriott Bonvoy®") (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).
- No star ratings, review counts or press on the readable pages.

### 12. Policies: score 6/10
- FAQ covers dogs ("$50 cleaning fee", "Sorry, but we only allow dogs for now."), RVs (a long list of banned vehicle types; "Class B motorhomes (camper vans) are permitted"), housekeeping, cabins near friends ("cabin proximity is not guaranteed"), and the hot-water limit (https://www.marriott.com/brands/outdoor-collection/faqs.mi).
- **Contradiction:** the general FAQ says "Furry Friends are welcome (may vary by property)", while the Postcard section and the brand page say dogs only (https://www.marriott.com/brands/outdoor-collection/faqs.mi, https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).
- Check-in/out times and cancellation terms are not on brand-level pages. Property pages were blocked.

### 13. Groups and events: score 6/10
- "Gather in the great outdoors / Groups by Postcard Cabins offers a new way to host unforgettable events in nature." Three cards, "Retreats & meetings", "Planning & support", "Celebrations", each with "Inquire Now" (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).
- FAQ: "Simply reach out to sales@postcardcabins.com" (same URL). The "Inquire Now" buttons are JS-only (no link in the DOM), so the form behind them was not verified.

### 14. Visual design: score 7/10
- Consistent, strong photography (autumn forest, black cabins, firelight). Recoleta + Futura on the regional pages. Warm cream and charcoal palette (https://www.postcardcabins.com/greatlakes/, `postcard-cabins-home-desktop-full.png`).
- Minus: the Marriott template dilutes the brand (Bonvoy blocks, a footer listing 30 brands), and the regional pages use a different CMS and look.

### 15. Mobile: score 5/10 (low confidence)
- Phone header on the brand page: hamburger, "Outdoor Collection" logo, "MARRIOTT…" (cut off). No book or call button visible (`postcard-cabins-home-phone.png`). The headless capture probably rendered wider than 390 px; tap targets and sticky bar not verified.

### 16. Brand story: score 5/10
- "About Postcard Cabins": "Postcard Cabins bring a fresh take on the great outdoors—design-forward stays rooted in nature, now with the perks of Marriott Bonvoy." (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi)
- "Welcome to our neighborhood … each location is thoughtfully designed with dozens of premium cabins, private parking spaces and scenic on-site trails for an easy experience that offers both a sense of privacy and community." (same URL)
- No history page. The old `/about/` redirects away, and no readable page mentions Getaway, the founders or the "why".

## Information matrix
1 Book/Reserve button in the desktop header: 1. The brand page has none (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi). The regional pages have "Book Now" (https://www.postcardcabins.com/greatlakes/).
2 Book button stays visible on scroll: null on the brand page (not verifiable). The regional page has a `.scrolled` header CSS state but this was not seen (https://www.postcardcabins.com/greatlakes/).
3 Book button in the phone header: 0, seen on the brand-page phone capture, low confidence (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).
4 Call/phone button in the phone header: 0 (same URL, `postcard-cabins-home-phone.png`).
5 Search form, destination field: 2 ("Where can we take you?") (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).
6 Search form, dates field: 2 ("1 night", "Tue, Dec 1 - Wed, Dec 2") (same URL).
7 Search form, guests/rooms field: 2 ("1 Room, 1 Guest") (same URL).
8 Labels above the box: 2 ("DESTINATION", "1 NIGHT") (same URL). Regional widget: "Arrival", "Departure" (https://www.postcardcabins.com/greatlakes/).
9 Top menu has 6 or fewer items: 2 (4 items) (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).
10 Menu labels are plain words: 2 (same URL).
11 Browse by trip type or theme: 1. Filters "Activities", "Amenities", "Property Type" (https://www.marriott.com/brands/outdoor-collection/locations.mi). Traveller-type cards "Solo traveler / Couples retreat / Family adventures" are packing tips, not a browse (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).
12 Places grouped by region: 2 (West / Northeast / Southeast / Midwest / Southwest) (https://www.marriott.com/brands/outdoor-collection/locations.mi). Regional pages (https://www.postcardcabins.com/greatlakes/).
13 Location label on cards: 2 ("Wild Rose, WI" above the name) (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).
14 Cards follow location → name → sentence → action: 1. Brand cards have no sentence; regional cards have two actions (https://www.postcardcabins.com/greatlakes/).
15 Slideshow shows position: 1. Dots plus "Previous"/"Next", no "1 / 9" (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi). "1 / 5" exists only as an aria-label (https://www.marriott.com/brands/outdoor-collection/locations.mi).
16 Room photos per room type: 1. Tab photos for the classic cabin and "Room for more" (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi). Property rooms page blocked.
17 Room size shown: 0 on brand-level pages (checked brand page, FAQs, regional pages); null for the property rooms page (blocked) (https://www.marriott.com/brands/outdoor-collection/faqs.mi).
18 Bed type and occupancy per room: 2 ("A queen bed or bunk bed for 2–4 guests (depending on cabin type)") (https://www.marriott.com/brands/outdoor-collection/faqs.mi). Contradicts "two queen beds" on the brand page.
19 "From" price before the booking engine: 0 (checked brand, locations, FAQs, OC home, 5 regional pages) (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).
20 Offers page with plain terms: 1. The regional offer block states dates plainly (https://www.postcardcabins.com/greatlakes/); the offer pages were blocked (https://www.marriott.com/offers/fall-into-savings-save-up-to-25-mi-off-244501).
21 Map or address on the hotel page: 1. Brand-level map (https://www.marriott.com/brands/outdoor-collection/locations.mi); property page blocked.
22 Airport or transport directions: 1. City drive times only (https://www.postcardcabins.com/greatlakes/); airport info would be on property pages (blocked).
23 Dining page with menus or hours: 0, by design ("There is no restaurant or café on site") (https://www.marriott.com/brands/outdoor-collection/faqs.mi).
24 Spa/wellness page: 0 (none on brand-level pages) (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).
25 Guest reviews or rating: 1. Three quotes, no ratings (https://www.marriott.com/brands/outdoor-collection.mi).
26 Check-in and check-out times: 0 on brand-level pages; null on the property page (blocked; a search summary says 4:00 PM / 11:00 AM) (https://www.marriott.com/brands/outdoor-collection/faqs.mi).
27 Cancellation policy before booking: 0 on brand-level pages; null for property and booking (blocked) (https://www.marriott.com/brands/outdoor-collection/faqs.mi).
28 Weddings/meetings enquiry form: 1. "Inquire Now" buttons plus sales@postcardcabins.com; form not verified (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).
29 Brand story or history page: 1. About section only, `/about/` redirects away (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).
30 Language or currency switch: 2 for language ("English" picker with ~30 languages); currency not seen (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).
31 Map or list of all cabin locations: 2 (map plus "List" toggle, "36 properties", region lists) (https://www.marriott.com/brands/outdoor-collection/locations.mi).
32 Cabin spec shown: 2 (bed, full bathroom, kitchen with stove and mini fridge, AC/heat, electricity, hot-water limit; mains-connected, not off-grid) (https://www.marriott.com/brands/outdoor-collection/faqs.mi).
33 Exact location revealed before booking: 1. Town shown before booking ("Grand Junction, MI"); the Outpost map arrives by SMS on arrival day (https://www.postcardcabins.com/greatlakes/, https://www.marriott.com/brands/outdoor-collection/faqs.mi). A street address appears on the property page per a search summary (not opened).
34 Self check-in explained: 2 ("There's no front desk … cabin access code … sent via SMS") (https://www.marriott.com/brands/outdoor-collection/faqs.mi).
35 Pet policy on cabin or booking page: 2 ("Add your pup to your reservation ($50 cleaning fee applies)") (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).
36 Gift cards or gifting: 0. No gift mention on any readable page; `www.postcardcabins.com/gift-cards/` 302-redirects to the brand page.
37 "What to bring" / packing list: 2 ("Get ready to disconnect" traveller-type packing cards, plus the FAQ "What should I pack") (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).
38 Distance or drive time on location cards: 2 ("Just two hours from Chicago") (https://www.postcardcabins.com/greatlakes/).

## Best at
- Turning "no staff on site" into a clear, calm arrival promise: SMS access code, text support 24/7, no front desk (https://www.marriott.com/brands/outdoor-collection/faqs.mi).
- Selling distance, not address: every outpost leads with "X minutes from <city>", and the finder lists cities, not cabins (https://www.postcardcabins.com/greatlakes/, https://www.marriott.com/brands/outdoor-collection/locations.mi).
- An honest FAQ that names the awkward limits (5-minute showers, dogs only, no RVs, no café) (https://www.marriott.com/brands/outdoor-collection/faqs.mi).
- One repeated cabin story (bed, bathroom, kitchenette, fire pit) used the same way on every page, so the product feels standard and knowable (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).

## 15 things to copy
1. **Drive time as the first words of every location blurb**: "Just 90 minutes from Chicago, explore canyons and waterfalls…" (https://www.postcardcabins.com/greatlakes/). Put it on location cards and location-page intros.
2. **Finder organised by the city guests leave from**: "Featured destinations by region" → "Chicago", "Milwaukee", "Detroit"…, each opening the nearby sites (https://www.marriott.com/brands/outdoor-collection/locations.mi). It also fits movable cabins, because a site can change while the city stays the same.
3. **Destination search grouped by metro area**: the dropdown lists cabins under the nearest city ("Chicago" → Barber Creek, Starved Rock) (https://www.marriott.com/brands/outdoor-collection/locations.mi).
4. **Hero photo captioned with the place it shows**: a pin icon plus "Postcard Cabins Eastern Catskills", linked to that location (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).
5. **A 4-tab "About" block that answers the four first-timer questions**: "Our cabins / Our surroundings / Room for more / Doggy stays" (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).
6. **A 4-icon "What's included" row with one-word labels**: "Queen bed", "Dog friendly", "Campfire", "Kitchenette" (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).
7. **Three-part "Ways to enjoy your stay"** (inside / bathroom and kitchen / outside the door): "Sleep soundly", "The comforts of home", "Outside your door" (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi). A clear way to show a small cabin.
8. **One standard "Step inside your cabin" paragraph repeated on every location page**, so guests learn the product is the same everywhere (https://www.postcardcabins.com/greatlakes/).
9. **The "no front desk" arrival explainer**: access code by SMS, phone number required at booking, text support, 24/7 landline (https://www.marriott.com/brands/outdoor-collection/faqs.mi). Put it on location pages and in the booking flow, not only the FAQ.
10. **"What should I expect after booking"**: a timeline of email, then SMS on arrival day with code, arrival details and site map (https://www.marriott.com/brands/outdoor-collection/faqs.mi).
11. **Packing advice by traveller type**: "Solo traveler", "Couples retreat", "Family adventures", each with 2-3 concrete items (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).
12. **Honest-limits FAQ**: hot water "limited to 5-minute showers with a 30-minute recharge time", "no restaurant or café on site", "What can I do if it rains?" (https://www.marriott.com/brands/outdoor-collection/faqs.mi). Being honest about limits builds trust for a small cabin brand.
13. **Pet copy with a playful headline and the fee in the same block**: "Fetch. Stay. Repeat." + "($50 cleaning fee applies)" + "Sorry, but we only allow dogs for now." (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi)
14. **Per-card deep link straight to that site's availability calendar** ("Book Now" → `availabilityCalendar.mi?propertyCode=…`), next to an "Explore <name>" link (https://www.postcardcabins.com/greatlakes/).
15. **Groups section in three plain cards** (meetings / planning help / celebrations) with one enquiry button each and a direct sales email in the FAQ (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).

## Copy for Sthenara (top patterns for a small movable-cabin brand)
- Location cards and pages that lead with drive time from the guest's city, and a finder organised by departure city (https://www.postcardcabins.com/greatlakes/, https://www.marriott.com/brands/outdoor-collection/locations.mi).
- A home or cabin page that shows the one standard cabin through tabs, an icon row and inside / bathroom-kitchen / outside blocks (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).
- A self check-in explainer plus a "what happens after you book" timeline, placed on the location page and the booking confirmation (https://www.marriott.com/brands/outdoor-collection/faqs.mi).
- An honest-limits FAQ and packing lists by traveller type (https://www.marriott.com/brands/outdoor-collection/faqs.mi, https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).

## Weak spots (what Sthenara should beat)
- **No price before the booking engine**, and the Destination Fee amount is never stated (https://www.marriott.com/brands/outdoor-collection/faqs.mi). Sthenara can show a "from" price and an all-in fee line.
- **Brand dissolved into Marriott**: postcardcabins.com redirects; no Postcard logo in the brand-page header; a 30-brand footer; Bonvoy upsell blocks (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi). Outpost pages are the generic Marriott hotel template (sub-pages "overview / rooms / experiences / plan-your-stay", per search results).
- **Two disconnected sites**: the regional pages run on a different CMS, and their booking pop-up lists Miami hotels, not cabins (https://www.postcardcabins.com/greatlakes/).
- **Typos and inconsistencies**: "Hartland Region" (https://www.postcardcabins.com/heartland/); "Novasota", "About a hour" (https://www.postcardcabins.com/lonestar/); the same outpost placed in "Columbus, OH" vs "Nelsonville, OH" (https://www.marriott.com/brands/outdoor-collection.mi vs https://www.postcardcabins.com/hiddentrails/); two different Destination Fee contents lists; dogs-only vs "Furry Friends (may vary by property)"; bunk beds vs "two queen beds".
- **No cabin size, floor plan or 360° view** on brand-level pages (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).
- **Thin proof**: three anonymous quotes, no ratings or review counts (https://www.marriott.com/brands/outdoor-collection.mi).
- **No brand history**: the Getaway origin, founders and "why tiny cabins" are not told anywhere readable; `/about/` redirects.
- **Gift cards gone**: `/gift-cards/` redirects, with no gifting path on any readable page.
- **Check-in times and cancellation terms** are absent from every brand-level page (https://www.marriott.com/brands/outdoor-collection/faqs.mi).
- **The booking widget sits below the hero, not in the header**, and the header has no book button on desktop or phone (https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi).

## Could not check
- Every marriott.com outpost (property) page and its rooms, experiences and plan-your-stay sub-pages (Akamai "Access Denied" / HTTP 403). Archive copies could not be fetched in this session. As a result: the exact order of information on an outpost page, room size, per-room photos, address and map, airport directions, check-in/out times, cancellation policy and reviews on property pages are all unverified.
- The availability calendar and booking engine (blocked), so the date and guest picker inside the booking flow and live nightly prices were not seen.
- The offer detail pages (blocked).
- Where the "Inquire Now" group buttons go (JS-only, no link in the DOM).
- A real phone layout. The headless 390 px capture looks wider than 390, and the cookie banner covers all screenshots. Sticky behaviour on scroll was not observed.
- Third-party facts seen only in search summaries (not used for scores): check-in 4:00 PM / check-out 11:00 AM at Barber Creek; OTA cabin sizes of about 140-165 sq ft; destination fee about USD 38 per night on OTAs.
