# Unyoked (https://unyoked.co)

**How it was read:** live, on 1 Dec 2026.
- The main site (unyoked.co) is a client-rendered React app, so curl and WebFetch return only the menu. I read it in a live headless Chrome 158 with a desktop user agent: screenshots plus the rendered text of each page.
- The booking site (bookings.unyoked.co) and the help centre (help.unyoked.co, which is where "FAQ" goes) were read the same way, and the help articles also with curl.
- Screenshots are in `research/shots/unyoked-*.png`: home desktop/phone, full home page, home scrolled desktop/phone, search desktop/phone, region page with map, and cabin page desktop/phone.
- The /about page came out blank in the screenshot, but its rendered text was captured.
- The "Unyoked at Work" page rendered no content at all (see "Could not check").

**What it is:** Unyoked rents private off-grid cabins placed on landowners' properties. The cabins are custom-designed and solar powered, and are booked through a separate booking site.
- Founded in 2016 ("Back in 2016… that's why we created Unyoked", https://help.unyoked.co/en/articles/13843941-a-message-from-our-co-founders).
- Size: "over 85 cabins across New South Wales, Victoria, Queensland, Western Australia, and South Australia" (https://bookings.unyoked.co/au/).
- Countries: it now also operates in New Zealand and the **United Kingdom**, not only Australia and NZ ("AUS · NZ · UK", https://unyoked.co/gift; "We now have cabins in Australia, New Zealand and the United Kingdom", https://help.unyoked.co/en/articles/13843946-where-are-the-cabins-located).

### Is the location revealed only after booking? Yes.
- **Before booking**, a guest sees the town and state, a rough drive time, and the approximate area on a map. The cabin page says: "Pokolbin, NSW, Pokolbin NSWAustralia / 2hrs N of Sydney, 1hr W of Newcastle / This is the approximate local area of your cabin's hiding spot to help with planning & directions. Exact location provided after booking." (https://bookings.unyoked.co/au/lucia#/accom/147620)
- The help centre gives the reason: "We keep the exact location up our sleeve until you've booked to protect the privacy of our hosts." (https://help.unyoked.co/en/articles/13843946-where-are-the-cabins-located)
- **After booking**, the exact spot comes in a "Field Guide" linked from the confirmation email: "including directions and the exact coordinates for your specific cabin … our cabin sites don't have full addresses" (https://help.unyoked.co/en/articles/13843965-where-do-i-find-my-cabin-directions).

### Landowners, movable cabins, cabin sales
- **Landowners: yes.** The host page says: "We partner with land owners like you to unlock the wilderness on underutilised areas of your property to help you generate additional income". It also says: "We provide the cabin, help coordinate setup and make sure you're insured with public liability for hosting guests on your property. We can even help with site preparation works". The steps are "1. Fill out an Enquiry Form below 2. Show us your property 3. Roll out cabins". (https://unyoked.co/host)
- **Movable cabins:** none of the pages I read say whether cabins are moved or relocated. The help centre search runs in the browser and I could not query it; a web search found nothing.
- **Cabin sales:** I found no offer to sell cabins. The store sells apparel, books, gear and records (https://store.unyoked.co/collections/unyoked-merchandise, linked from https://bookings.unyoked.co/au/).

**Owner's claims checked:** Unyoked is not in the owner's ranking. I checked the owner's claimed shared patterns:
- **"One main booking button always in the same place": corrected.**
  - Home desktop has "Book Now" at the top right, but the header does not stay on scroll (shots/unyoked-home-scrolled-desktop.png, https://unyoked.co/).
  - On phone there is no book button in the header. A full-width "Book" bar appears at the bottom after scrolling (shots/unyoked-home-scrolled-phone.png).
  - The booking site has no "Book" button in its header at all, only "My Account" (https://bookings.unyoked.co/au/).
- **"Every form field labelled above the box": corrected.** The search boxes show only values or placeholders ("1 Dec - 2 Dec", "2 Guests", "Location", "Search"). The labels "Date", "Guests" and "Location" exist in the page code but are not shown (https://bookings.unyoked.co/au/; shots/unyoked-search-desktop.png).
- **"Short top menu of 3-6 plain words": corrected.** The home header has 8 items: "The Science", "About", "Journal", "Gift", "Cabin Quiz", "Host", "Login / Sign Up", "Book Now" (https://unyoked.co/).
- **"Place cards show location, then name, then one sentence, then one action": corrected.** The cards show name, then a pin with the town, then one action, with no sentence ("Lucia / Pokolbin / REQUEST FROM $490") (https://bookings.unyoked.co/au/).

## Evidence by dimension

### 1. First screen: score 8/10
- A full-bleed photo of one cabin in a clearing at sunset, with the headline "Switch off and slow down" and the line "In your own private off-grid cabin secluded in nature. Just 1-2hrs from your door." (https://unyoked.co/; shots/unyoked-home-desktop.png)
- One primary button, "Search for cabins", and one alternative link, "or, get personalised picks with our Cabin Quiz" (https://unyoked.co/).
- Just under the fold: "22,451 5-star reviews" (https://unyoked.co/; shots/unyoked-home-full-desktop.png).

### 2. Booking entry: score 8/10
- The hero "Search for cabins" button goes to https://bookings.unyoked.co/au/.
- That page has a search bar with dates, guests, location, name search and filters ("1 Dec - 2 Dec", "2 Guests", "Location", "Search", "More Filters"), plus list/grid toggles and a "View map" button (shots/unyoked-search-desktop.png).
- The header "Book Now" points to "#" in the code, so it opens something on the page rather than a new page (https://unyoked.co/).
- Cabin pages repeat the date and guest boxes next to the price ("From $490", "Maximum of 4 guests allowed per cabin"), then "Reserve Now" (https://bookings.unyoked.co/au/lucia#/accom/147620).
- On phone, a "RESERVE NOW" bar sits at the bottom of the cabin page (shots/unyoked-cabin-phone.png).
- **The booking labels are inconsistent:**
  - the search card says "REQUEST FROM $490";
  - the cabin page button says "Reserve Now";
  - the sort/filter controls include "Instant Book".
  
  A guest cannot tell whether a stay is confirmed instantly or only requested (https://bookings.unyoked.co/au/; https://bookings.unyoked.co/au/lucia#/accom/147620).
- Unavailable cabins show "CHANGE DATES" instead of a price (https://bookings.unyoked.co/au/).

### 3. Form labels: score 4/10
- No visible labels on the search boxes, only placeholders and values. The labels exist in the code but are hidden (https://bookings.unyoked.co/au/; shots/unyoked-search-phone.png).
- In the newsletter form the labels sit above the boxes: "First Name", "Email", "Location" (https://unyoked.co/).
- I did not see any error text, because I submitted nothing.

### 4. Navigation: score 5/10
- Home header: 8 items, with "Book Now" as an outlined button (https://unyoked.co/).
- Booking site header: "The Science", "About", "Journal", "Gift", a heart icon and "My Account", plus a banner: "Try our Cabin Quiz to be matched with the right cabin for you" (https://bookings.unyoked.co/au/).
- "The Science" and "Journal" are vague labels.
- The footer "Escape From" menu is excellent. It lists cities: "Adelaide", "Brisbane", "Byron", "Canberra", "Gold Coast", "Hunter Valley", "Melbourne", "Perth", "Sydney". It lists themes: "Romantic Getaways", "Pet Friendly Stays", "Cabins With Outdoor Bath". It also has NZ and UK regions (https://bookings.unyoked.co/au/).

### 5. Labels and microcopy: score 7/10
- The cabin page leads with a difficulty line: "Adventure Level - Mild. Hike - 100m." (https://bookings.unyoked.co/au/lucia#/accom/147620).
- The help centre explains the chilli scale: "Mild / Medium / Spicy / Extra Spicy", graded on walk length, steepness and remoteness (https://help.unyoked.co/en/articles/13843951-if-you-only-read-one-article-before-you-book-make-it-this-one).
- The tone is playful and consistent: "Check in 3pm / Late check out at 11am / Because, sleep-ins." (cabin page); "Nature, prescribed" (https://unyoked.co/gift).
- The booking labels conflict ("REQUEST FROM" / "Reserve Now" / "Instant Book"), as noted under dimension 2.

### 6. Place cards: score 8/10
- Region landing pages such as "Cabin Stays Near Sydney" show cards next to a Google map with numbered clusters ("18", "7", "4", "3", "2") and a "Hide map" toggle (https://bookings.unyoked.co/au/sydney; shots/unyoked-region-desktop.png).
- Each card has a photo carousel with dots, the cabin name, a pin with the town, and a price/action button.
- Theme pages: https://bookings.unyoked.co/au/romantic-getaways, /pet-friendly-accommodation, /outdoor-bath-accommodation (linked from https://bookings.unyoked.co/au/).
- The Cabin Quiz on the home page asks "How far do you want to travel?" with "< 1 hour", "< 2 hours", "< 3 hours", "Over 3 hours" and "Don't care" (https://unyoked.co/; shots/unyoked-home-scrolled-desktop.png).
- Cards carry no sentence and no drive time.

### 7. Rooms presentation: score 7/10
- Each cabin has its own page with a large photo, 4 thumbnails, "+ 5 photos", and in-page tabs "Book / Details / Images / Location" (https://bookings.unyoked.co/au/lucia#/accom/147620; shots/unyoked-cabin-desktop.png).
- "Features": "Pet Friendly", "Easy Access / Shorter Walk", "Full Reception", "Air Conditioning".
- Amenities are grouped by area: "Amenities Included In Every Cabin - Kitchen / - Cabin / - Bathroom / - Outside", including "Composting Toilet", "Hot Shower", "Self Check-in" and "Queen Bed" (same URL).
- Bed size is given in the help centre ("queen size 153xm x 203cm"), but no floor area is given (https://help.unyoked.co/en/articles/13843957-what-size-are-your-beds).

### 8. Rates and offers: score 6/10
- Dated prices on cards ("REQUEST FROM $490") and on the cabin page ("From $490"), with the line "Prices are inclusive of a 1.65% booking fee." (https://bookings.unyoked.co/au/lucia#/accom/147620).
- The gift page lists discounts: "1 week night — AUD $275 Gift Card. was A$275, now A$249." (https://unyoked.co/gift).
- I found no offers page in the menu or footer. The only offer I saw was a T&Cs heading, "Oct - Dec 2026 Midweek Offer: Terms and Conditions" (https://unyoked.co/terms-and-conditions).

### 9. Location and getting there: score 7/10
- The cabin page gives the town, the drive time and the approximate area, with exact coordinates after booking (see the location section above).
- Getting there: "you can't drive directly to the cabin at any of our locations … We have wheelbarrows and a torch at your designated parking space" (https://help.unyoked.co/en/articles/13843951-if-you-only-read-one-article-before-you-book-make-it-this-one).
- Public transport: "If you are in Australia or New Zealand we don't recommend relying on public transport" (same article).
- No airport distance is given.

### 10. Experiences and dining: score 5/10
- Content is lifestyle rather than activities: "The Remedy Journal", "The Science", "Field Recordings", "Wellness" (https://bookings.unyoked.co/au/ footer).
- Self-catering, with the kitchen kit listed: "a 2-burner gas stove, mini-fridge … a cast iron pan and even a jaffle maker" (help article above).
- The "Worries, Sorted" add-on includes "Late check out at 12pm (instead of 11am)" and "Rubbish removal" (same article).
- I saw no local experiences listed on the cabin page.

### 11. Trust and proof: score 6/10
- The home page shows "22,451 5-star reviews", while the gift page shows "★4.8 22,451 reviews". The same number is presented two ways (https://unyoked.co/ vs https://unyoked.co/gift).
- Press claim: "covered in over 500 publications and reached an audience of over 120 million people in the last year alone" (https://unyoked.co/host).
- One quote on the home page: "You don't realise how much noise you're carrying until it's gone". - James, after staying at Miguel." (https://unyoked.co/).
- I saw no per-cabin reviews in the rendered cabin page.

### 12. Policies: score 8/10
- Times on the cabin page: "Check In: 15:00|Check Out: 11:00"; "2-night min, Fri/Sat/Sun."; "Bring your four-legged friend for an extra $40." (https://bookings.unyoked.co/au/lucia#/accom/147620).
- Cancellation, in tiers: "at least 30 days prior … no cancellation fee … refund minus our processing fee of 5%"; "15-30 days prior … cancellation fee of 50%"; "within the 15 days … no refund" (https://help.unyoked.co/en/articles/13844012-can-i-reschedule-or-cancel-my-stay).
- The help centre has 11 collections, including "Things to know before you book" (29 articles) (https://help.unyoked.co/en).

### 13. Groups and events: score 3/10
- "Unyoked at Work" is linked in the footer, but the page rendered empty in my browser (https://unyoked.co/unyoked-at-work).
- Group booking is mentioned on cabin pages: "She shares the property with Hazel, Lila & Veigo … you can book them together as a group" (https://bookings.unyoked.co/au/lucia#/accom/147620).
- There is a help article "Can I stay with friends or book as a group?" (https://help.unyoked.co/en/collections/18663054-things-to-know-before-you-book).
- I found no weddings offer.

### 14. Visual design: score 8/10
- Strong landscape photography with a single cabin small in the frame, and a cream and forest-green palette (shots/unyoked-home-desktop.png).
- A typewriter-style monospace face for body copy on the booking site, which is distinctive but harder to read (shots/unyoked-search-desktop.png).
- In my capture, three feature images in "Intentionally designed for presence, not performance." showed alt text instead of photos ("Close Enough to Reach"). This may be a lazy-loading effect in the headless browser (shots/unyoked-home-full-desktop.png).

### 15. Mobile: score 8/10
- The phone header has a hamburger and the logo (https://unyoked.co/; shots/unyoked-home-phone.png).
- A full-width "Book" bar is fixed to the bottom after scrolling (shots/unyoked-home-scrolled-phone.png).
- On the cabin page, the dates, guests, price and "RESERVE NOW" are fixed at the bottom (shots/unyoked-cabin-phone.png).
- The search fields stack into 2 columns (shots/unyoked-search-phone.png).
- The Intercom chat bubble overlaps the bottom bar.

### 16. Brand story: score 8/10
- The About page states: "Our mission's to help more people access nature more often." It follows with four numbered reasons ("1. Nature helps you feel better." …) and links to scientific studies (https://unyoked.co/about).
- The co-founders' letter is signed "Chris & Cam" (https://help.unyoked.co/en/articles/13843941-a-message-from-our-co-founders).
- Tagline: "Human nature needs nature." (https://help.unyoked.co/en).

## Information matrix
1 Book/Reserve button in the desktop header: 2 (https://unyoked.co/ "Book Now")
2 Book button stays visible on scroll: 0 (https://unyoked.co/; shots/unyoked-home-scrolled-desktop.png, the header scrolls away)
3 Book button in the phone header: 1 (https://unyoked.co/; not in the header, but a bottom "Book" bar appears on scroll)
4 Call/phone button in the phone header: 0 (https://unyoked.co/; looked: there is only an Intercom chat bubble)
5 Search form: destination field: 2 (https://bookings.unyoked.co/au/ "Location" plus a name "Search")
6 Search form: dates field: 2 (https://bookings.unyoked.co/au/)
7 Search form: guests/rooms field: 2 (https://bookings.unyoked.co/au/ "2 Guests")
8 Form labels above or beside the box: 0 (https://bookings.unyoked.co/au/; the labels are hidden)
9 Top menu has 6 or fewer items: 1 (https://unyoked.co/ has 8; https://bookings.unyoked.co/au/ has 4 plus the account link)
10 Menu labels are plain words: 1 (https://unyoked.co/ "The Science", "Journal")
11 Browse by trip type or theme: 2 (https://bookings.unyoked.co/au/romantic-getaways)
12 Places grouped by region: 2 (https://bookings.unyoked.co/au/sydney)
13 Location label above place headlines or on cards: 2 (https://bookings.unyoked.co/au/; town with a pin under each name)
14 Cards follow location → name → sentence → action: 1 (https://bookings.unyoked.co/au/; name → town → action, no sentence)
15 Slideshow shows position: 1 (https://bookings.unyoked.co/au/; dots on card photos and "+ 5 photos", no number counter)
16 Room photos per room type: 2 (https://bookings.unyoked.co/au/lucia#/accom/147620)
17 Room size shown: 0 (https://bookings.unyoked.co/au/lucia#/accom/147620; searched, only the bed size is given, in the help centre)
18 Bed type and occupancy per room: 2 (https://bookings.unyoked.co/au/lucia#/accom/147620 "Queen Bed", "Maximum of 4 guests allowed per cabin")
19 "From" price before the booking engine: 2 (https://bookings.unyoked.co/au/ "REQUEST FROM $490")
20 Offers page with plain terms: 0 (looked in the menus and footer; the only offer found was in the T&Cs, https://unyoked.co/terms-and-conditions)
21 Map or address on the hotel page: 1 (https://bookings.unyoked.co/au/lucia#/accom/147620; approximate area only, by design)
22 Airport or transport directions: 1 (https://help.unyoked.co/en/articles/13843951-if-you-only-read-one-article-before-you-book-make-it-this-one; drive times on the cabin page)
23 Dining page per hotel with menus or hours: 0 (self-catering, not applicable)
24 Spa/wellness page: 0 (https://unyoked.co/wellness is journal content, not a spa; I did not read it in full)
25 Guest reviews or rating shown: 1 (https://unyoked.co/; a total count only, presented two ways, with no per-cabin reviews seen)
26 Check-in and check-out times: 2 (https://bookings.unyoked.co/au/lucia#/accom/147620)
27 Cancellation policy findable before booking: 2 (https://help.unyoked.co/en/articles/13844012-can-i-reschedule-or-cancel-my-stay)
28 Weddings/meetings enquiry form: null (https://unyoked.co/unyoked-at-work did not render)
29 Brand story or history page: 2 (https://unyoked.co/about)
30 Language or currency switch: 1 (https://bookings.unyoked.co/au/; country switch AU/NZ/UK by URL and the footer, which sets the currency)
31 Map or list of all cabin locations: 2 (https://bookings.unyoked.co/au/ "View map"; https://bookings.unyoked.co/au/sydney)
32 Cabin spec shown: 2 (https://bookings.unyoked.co/au/lucia#/accom/147620 "Composting Toilet", "Hot Shower"; power at https://help.unyoked.co/en/articles/13843956-do-the-cabins-have-electricity-and-charging-ports "All our cabins are solar powered")
33 Exact location revealed before booking (or only after): 2, clearly stated: **only after booking** (https://bookings.unyoked.co/au/lucia#/accom/147620 "Exact location provided after booking.")
34 Self check-in / how arrival works explained: 2 (https://help.unyoked.co/en/articles/13843972-how-do-i-check-in-and-check-out "either a lockbox with a key or keypad")
35 Pet policy on the cabin or booking page: 2 (https://bookings.unyoked.co/au/lucia#/accom/147620 "Bring your four-legged friend for an extra $40.")
36 Gift cards or gifting: 2 (https://unyoked.co/gift; NZ vouchers are by email only: "Our NZ vouchers have gone off grid")
37 "What to bring" / packing list: 2 (https://help.unyoked.co/en/articles/13843966-what-to-pack-for-all-seasons)
38 Distance or drive time from the nearest city on location cards: 1 (https://bookings.unyoked.co/au/lucia#/accom/147620 "2hrs N of Sydney, 1hr W of Newcastle" on the cabin page; not on the cards)

## Best at
- A first screen with one job: a headline, a one-line promise including the distance, and one search button (https://unyoked.co/).
- A clear, friendly approach to hidden locations: "approximate local area of your cabin's hiding spot … Exact location provided after booking." (https://bookings.unyoked.co/au/lucia#/accom/147620).
- The "Adventure Level" chilli scale combined with walk length ("Hike - 100m"), which tells a first-time guest how remote the cabin is (https://bookings.unyoked.co/au/lucia#/accom/147620).
- Browsing by "Escape From" city, with a map that clusters cabins (https://bookings.unyoked.co/au/sydney).
- A deep help centre written for first-timers: "If you only read one article before you book.. make it this one" (https://help.unyoked.co/en/articles/13843951-if-you-only-read-one-article-before-you-book-make-it-this-one).

## Copy for Sthenara
1. **Approximate area before booking, exact spot after.** Show the town, "2hrs N of [city]" and an approximate-area map on each cabin page, with one sentence saying the exact location arrives after booking. This suits movable cabins, whose exact spot may change. It applies to the cabin page's location section (https://bookings.unyoked.co/au/lucia#/accom/147620).
2. **A difficulty or walk label.** Put a short scale (for example Mild to Extra Spicy) plus the walk distance at the top of each cabin's details. It applies to cabin pages and cards (https://bookings.unyoked.co/au/lucia#/accom/147620; scale explained at https://help.unyoked.co/en/articles/13843951-if-you-only-read-one-article-before-you-book-make-it-this-one).
3. **Browse by "Escape From" city, with a map.** Let guests start from where they live, not from where the cabin is. It applies to the location finder (https://bookings.unyoked.co/au/sydney).
4. **A one-question quiz on the home page.** "How far do you want to travel?" with "< 1 hour" … "Don't care" gives an easy entry for first-time guests. It applies to the home page, just below the hero (https://unyoked.co/).
5. **A "Field Guide" for arrival.** Send one digital guide after booking with directions, coordinates, the cabin's quirks and recipes, and name it on the site. It applies to the FAQ and the confirmation step (https://help.unyoked.co/en/articles/13843965-where-do-i-find-my-cabin-directions).

## Weak spots
- **Booking labels conflict.** "REQUEST FROM", "Reserve Now" and "Instant Book" appear together, so a guest cannot tell whether the stay is confirmed instantly (https://bookings.unyoked.co/au/, https://bookings.unyoked.co/au/lucia#/accom/147620).
- **The review figure is presented two ways:** "22,451 5-star reviews" on the home page and "★4.8 22,451 reviews" on the gift page (https://unyoked.co/, https://unyoked.co/gift).
- **The distance promise contradicts itself on one page:** the hero says "Just 1-2hrs from your door", while lower down the same page says "Just 1-3 hours from your doorstep" (https://unyoked.co/).
- **The search fields have no visible labels** (https://bookings.unyoked.co/au/).
- **No floor area is shown, and the cards have no descriptive sentence** (https://bookings.unyoked.co/au/).
- **There is no book button in the phone header**, and the desktop header does not stay on scroll (https://unyoked.co/).
- **Gift links go to different pages:** "Gift" points to /gift on the main site but to /prescriptions on the booking site (https://unyoked.co/, https://bookings.unyoked.co/au/).

## Could not check
- **The Unyoked at Work / groups page:** it rendered empty (https://unyoked.co/unyoked-at-work).
- **Whether cabins are ever relocated:** none of the pages I read say so, and I could not query the help centre search.
- **Steps after "Reserve Now":** I submitted nothing, so I did not see the add-ons, the checkout or any error text.
- **The T&Cs sections:** they are collapsed accordions and I did not expand them.
- **The /wellness page:** I did not read it in full.
- **The broken home feature images:** possibly a headless lazy-load artifact, not confirmed for real visitors.
