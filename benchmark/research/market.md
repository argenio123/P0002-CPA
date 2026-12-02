# Philippine home market: cabin, A-frame, dome and tiny-house stays (research run 1 Dec 2026)

How it was read: live fetch only (WebFetch plus raw HTML via curl for header markup and Airbnb listing text). No browser screenshots were taken, so visual design and phone layout are judged from HTML only or marked n/c. Facebook and Instagram pages were not read (they block automated reads), so any claim that an operator "sells on Facebook" comes from that operator's own site or listing text, cited below.

What this covers: six Philippine operators that rent cabin-type stays to local travellers. Two sell through their own website. One sells through Airbnb plus its own Cloudbeds booking page. Three sell only through Airbnb (one also points guests to Instagram). One more own-site operator (Cayo Coco, Palawan) was read for its policies but is not scored, because it prices in US dollars and sells all-inclusive island packages rather than cabin nights to local travellers.

Owner's claims checked: the owner's ranking in `_brief.md` covers Marriott sites only, so no claim applies here.

Left out after looking: The Ledge Baguio (a B&B with rooms, https://hotels.cloudbeds.com/reservation/t7OI21). Nacpan Beach Glamping, Ten Cents to Heaven, Kings Landing and similar sites are tents only (listed at https://bestphilippinestravelguide.com/glamping-philippines/). Mountain Lake Resort Caliraya is a golf resort (https://mb.com.ph/2021/10/11/5-fun-and-relaxing-activities-to-do-at-mountain-lake-resort-caliraya-springs). Blog rate lists from 2021-2022 were not used as current prices.

Site keys used below:

| Key | Operator | Place | Type | Sales channel |
|---|---|---|---|---|
| CAP | Cielo Alto Place | Tanay, Rizal | A-frame cabins plus restaurant | Own website (Next.js), pay by GCash or bank transfer, Phone/Viber, Messenger |
| DBC | Di Bella Cabin | Bacolor, Pampanga | Private resort with "Smart A-Frame Cabins", rented whole | Own website (WordPress/WooCommerce booking form), Facebook |
| DOM | Domescape | Nasugbu, Batangas | Geodesic glamping domes, 6 units | Airbnb plus own Cloudbeds booking page, email/phone |
| HCT | Hillside Cabins Tanay | Tanay, Rizal | Small cluster of hillside cabins | Airbnb only |
| CDB | Cabin Dreams (Black Cabin) | Itogon, near Baguio | Two A-frame houses | Airbnb only |
| TPS | Triangle Palms Siargao | General Luna, Siargao | Five A-frame villas | Airbnb plus Instagram |

---

## 1. Cielo Alto Place, Tanay, Rizal (https://www.cieloaltoplacerizal.org/)
How read: live fetch of home, /rooms/regular-cabin, /rooms/loft-cabin, /reserve, /terms, /contact, plus raw HTML of home. The /reserve booking engine did not render for the fetcher ("Loading reservation experience..."), so its form could not be checked. The page `<title>` reads "Cielo Alto Place – Hotel & Restaurant | Tanay, Rizal", but the units sold are A-frame cabins.

- **Nightly rate and what it covers**
  - Regular Cabin: "₱5,000/ night", "Base Capacity" "2 Guests", "Max Extra Guests" "2 pax (+₱500/head)", "Breakfast Included" "Yes (Free)", "Fan Room", "Air Conditioning Upgrade" "+₱500 / night" (https://www.cieloaltoplacerizal.org/rooms/regular-cabin)
  - Loft Cabin: "₱8,000/ night", base "4 Guests", "Sleeps up to 8", "Free Breakfast for 4", extra person "₱500 per head per night", which includes bed and breakfast, AC upgrade "+₱500 / night" (https://www.cieloaltoplacerizal.org/rooms/loft-cabin)
  - Family Cabin: "₱7,500/nt" for 4 guests (home page, https://www.cieloaltoplacerizal.org/)
  - Home page: Regular Cabin "Starting from₱5,000/ night" and "free breakfast for base guests" (https://www.cieloaltoplacerizal.org/)
  - Terms: extra guests at "a rate of ₱500 per head per night", and "Mini Cabin is strictly good for 2 guests with no extra guests allowed" (https://www.cieloaltoplacerizal.org/terms)
- **Contradictions (both versions recorded)**
  - Bathroom: the home page amenities say "Private CR", but the Regular Cabin page says "Shared comfort room".
  - Cooling: the home page says "Fan or Air Conditioning available", but the room pages sell AC as a paid upgrade on a "Fan Room".
  - Sources: https://www.cieloaltoplacerizal.org/ and https://www.cieloaltoplacerizal.org/rooms/regular-cabin
- **Booking method**
  - Own booking page at /reserve. Header button "Book Your Escape". Room pages also have "Reserve This Cabin", "Reserve Now" and "Inquire via Phone / Viber".
  - Terms: "reservations must be made through our official website or direct inquiry". "payments and booking confirmations are handled strictly via official GCash or online Bank Transfer". "Full payment or the required deposit must be verified before check-in". The deposit amount or percentage is not stated (https://www.cieloaltoplacerizal.org/terms).
- **Cancellation and rebooking**
  - "Rescheduling requests must be communicated at least 5 days prior to your reserved check-in date."
  - For severe weather or force majeure, reservations "may be rebooked without penalty subject to date availability".
  - No cancellation or refund clause was found (https://www.cieloaltoplacerizal.org/terms).
- **Cabin shown with:** queen beds, private or shared CR (see contradiction above), fan with paid AC. Kitchen, Wi-Fi and power are not mentioned. There is an on-site restaurant "open daily 7:00 AM to 9:00 PM" (https://www.cieloaltoplacerizal.org/).
- **Drive time:** not stated. Address "Km 57 Marcos Highway, Sitio Mayagay, Tanay, Rizal". Directions: "From Masinag (Antipolo), take Marcos Highway" and "Ride a Tanay-bound bus or UV Express from Cubao (EDSA) or Masinag", with "Open in Google Maps" and "Navigate with Waze" links (https://www.cieloaltoplacerizal.org/contact).
- **Proof:** no reviews or ratings on any page read. Photos: Loft "View all 7 photos", Regular "View all 5 photos", about 11 images on the home page.
- **Messaging:** Phone/Viber "+63 995 385 5517", email (Gmail), "Official Facebook Page", "Message on Messenger" (an m.me link appears in the home HTML). WhatsApp and Instagram are not listed (https://www.cieloaltoplacerizal.org/contact).
- **Check-in/out:** "Check-in 2:00 PM · Check-out 12:00 Noon" (https://www.cieloaltoplacerizal.org/reserve)
- **Header (from HTML):**
  - Menu: "Accommodations", "Dining", "Activities", "About", "Contact & Location" (5 items).
  - The header has class `fixed top-0`, so it stays on screen when scrolling.
  - The "Book Your Escape" button sits in a `hidden md:flex` container, so it is hidden on phones. The phone header shows only "Open Navigation Menu" (https://www.cieloaltoplacerizal.org/).

## 2. Di Bella Cabin, Bacolor, Pampanga (https://dibellacabin.com/)
How read: live fetch of home, /our-cabins/, /product/new-cabin-1/, /terms-condition/, plus raw HTML.

- **Nightly rate and what it covers:** Package A "From ₱12,000 per night". Weekday ₱12,000, weekend/holiday ₱15,000. Covers "2 Villas (Pool Area)" for "8–10 persons", check-in 2PM, check-out 11AM. The kitchen is a "Fully equipped kitchen with refrigerator, microwave, water dispenser (free 10 gallons)" (https://dibellacabin.com/product/new-cabin-1/). Package B (11–15 persons) adds "1 Function Room", Package C (16–20 persons) adds "2 Function Rooms"; prices for these were not shown on the list page (https://dibellacabin.com/our-cabins/). Breakfast is not mentioned. Extra-person fee is not stated.
- **Booking method:** own WooCommerce booking form with field labels "Duration:", "Persons:", "Start Date:", "Check-in:", "Check-out:" (placeholder "Month / Day / Year") and a "Book now" button, plus a header "Cart". Other buttons: "BOOK NOW" (hero) and "INQUIRE NOW" (to contact) (https://dibellacabin.com/product/new-cabin-1/, https://dibellacabin.com/). Payment methods and deposit amount are not stated.
- **Cancellation and rebooking:** "Changes to bookings are allowed up to 10 days before the scheduled date, subject to availability." "Reservation fees are non-refundable." No cancellation schedule (https://dibellacabin.com/terms-condition/).
- **Cabin shown with:** Package C lists "private bathroom, air conditioning, free Wi-Fi, shower, pet friendly". The resort lists "Outdoor swimming pool (4–6 ft), mini farm ambiance, free Wi-Fi, 3 Smart TVs with Netflix", karaoke, billiards and grill. Power is not mentioned (https://dibellacabin.com/our-cabins/, https://dibellacabin.com/product/new-cabin-1/).
- **Drive time:** not stated. Location is given only as plus code "2JQ+8C, Bacolor, Pampanga" (https://dibellacabin.com/).
- **Proof:** no reviews. 16 gallery images on the home page. The package list page shows placeholder images. Package A shows 4 photos.
- **Messaging:** phone "+63 917 159 7409", Gmail, Facebook link. The HTML contains Instagram and WhatsApp icon references, but the fetcher found three social icons with no destination (https://dibellacabin.com/).
- **Pets:** "Pet owners are responsible..."; pets are barred from the pool, with a ₱1,000 penalty (https://dibellacabin.com/terms-condition/).
- **Menu:** "Home", "About Us", "Amenities", "Gallery", "Contact Us" (5). The Elementor header is set to sticky on desktop in the HTML.

## 3. Domescape, Nasugbu, Batangas (Airbnb https://www.airbnb.com/rooms/33087699 ; own booking page https://hotels.cloudbeds.com/reservation/MnLG7i)
How read: live fetch of the Airbnb listing (with and without dates) and the Cloudbeds page. The Klook page failed (connection reset). Rates come only from a third-party article dated "July 31, 2021" (https://www.windowseat.ph/?p=36280).

- **Nightly rate:** no current price was readable.
  - Airbnb shows "Add your travel dates for exact pricing". Even with dates in the URL, no price rendered for the fetcher.
  - The Cloudbeds page shows no prices.
  - 2021 article (dated): "Rates start at Php 7,006 per night" (Dome 2) to "Php 15,521 per night" (Twin Domes, up to 12).
  - Breakfast: not mentioned. It is a self-catering rental: "we do not have any bell service, housekeeping nor restaurant" (https://hotels.cloudbeds.com/reservation/MnLG7i).
- **Booking method:** Airbnb instant booking, plus a direct booking engine on Cloudbeds listing 6 domes with occupancy (for example Dome 1 "4–8 guests"). One unit is still titled "Twin Domes - OLD DO NOT USE" on the public page. Payment and deposit terms are not shown.
- **Cancellation:** not visible in either fetch (Airbnb shows it only at checkout).
- **Cabin shown with:**
  - "Our dome is fully air-conditioned and is equipped with mini-fridge, kettle heater, microwave oven, and humidifier fan."
  - Each dome has a "private natural swimming pool beside their dome".
  - Off-grid warning: "Please do not expect a fast cellular signal, hot water, strong water supply and continous electricity. (Though we do have a generator and deep well water source always on standby.)"
  - Sources: https://www.airbnb.com/rooms/33087699. Cloudbeds also lists outdoor kitchen, BBQ grill and bidets (https://hotels.cloudbeds.com/reservation/MnLG7i).
- **Drive time (contradiction):** Airbnb says "About 20 minutes from Tagaytay City proper", but the 2021 article says "about an hour away from the Tagaytay City proper". No time from Manila is given.
- **Proof:** Airbnb "4.81 out of 5 stars from 290 reviews". Cloudbeds lists 101 photos across the domes.
- **Messaging:** email domescape.ph@gmail.com and phone "+63 917 109 6444" (Cloudbeds). The 2021 article points to Facebook and Instagram, which were not verified.
- **Check-in/out:** Cloudbeds 15:00 / 12:00. Airbnb shows "Anytime" in the date widget.
- **Arrival:** "Our caretakers will just provide the keys and show you to your dome at check-in." The full address "590 Sitio Cebukawan, Nasugbu" is published on Cloudbeds before booking.

## 4. Hillside Cabins Tanay (Airbnb only: https://www.airbnb.com/h/beige-cabin-hillside)
How read: live fetch plus raw HTML of the listing (description text quoted from the page data).

- **Nightly rate:** no base price without dates. The listing text offers:
  - "𝐖𝐄𝐄𝐊𝐃𝐀𝐘 – 20% OFF (Sunday–Thursday). Holidays and long weekends adjacent to holidays are not included"
  - "𝐋𝐀𝐒𝐓 𝐌𝐈𝐍𝐔𝐓𝐄 – ₱1,500/night (for two) if your check‑in date is today or tomorrow"
  - Holiday promo: "Family Cabin: ₱6,500/night (up to 6 guests)" and "Gray Cabin: ₱5,500/night (up to 6 guests, including Tambayan)"
  - Breakfast and extra-person fee: not mentioned.
- **Booking:** Airbnb only: "To help protect your payment, always use Airbnb to send money and communicate with hosts." Contact is "through the Airbnb app or by mobile".
- **Cancellation:** not visible without dates.
- **Cabin shown with:** sleeps "up to 4 guests" on "1 double bed, 1 floor mattress", "Dedicated bathroom", kitchen. "There's no Wi-Fi, but Globe and Smart signals are strong." No AC is listed.
- **Getting there:**
  - "The last 600m to Hillside Cabins is only accessible by 4x4 or motorbike."
  - Pick-up: "From pay parking: ₱500 one way / ₱1,000 round trip" and "From Martessem (public transport drop-off): ₱700 one way / ₱1,400 round trip".
  - No drive time from Manila.
- **Proof:** "Rated 4.86 out of 5 stars" from 7 reviews. Host is a Superhost with 8 years of hosting. Five photos are visible behind "Show all photos".
- **What to bring:** "Don't forget to pack insect repellant." "Please bring all essentials—stores are not easily accessible."
- **Pets:** "We welcome pets, but please keep an eye on them".
- **Arrival:** "Our caretaker/driver (Rolly) lives in a separate cabin within the property."

## 5. Cabin Dreams, Black Cabin, Itogon/Baguio (Airbnb only: https://www.airbnb.com/h/cabindreamsph)
How read: live fetch plus raw HTML of the listing.

- **Nightly rate:** not shown without dates. Extra guest fee: not stated. The listing mentions a separate "1,000" charge per electric vehicle charging.
- **Booking:** Airbnb only. The listing links only to its sister Airbnb listing "The Blue Cabin" (https://www.airbnb.com/h/cabindreamsphblue). No website or social links were found.
- **Cancellation:** not visible without dates.
- **Cabin shown with:** "3-storey A-frame cabin with 3.5 bedrooms with a full toilet and bath in each bedroom". Beds are listed room by room ("Masters bedroom (2nd floor) Queen bed Bathroom"...). The listing also shows kitchen, Wi-Fi, dedicated workspace and parking ("2 vehicles inside and 2 more outside"). Heating was not in the visible text.
- **Distance:** "5-10 mins away from tourist areas like Mansion, Wright Park and Mines View". No time from Manila.
- **Exact location:** "the exact location will be provided after booking".
- **Proof:** 4.81 out of 5 from 151 reviews. Host is a Superhost.
- **Pets:** "We allow small/ medium sized pets but they are only allowed to stay on the ground floor."

## 6. Triangle Palms Siargao (Airbnb plus Instagram: https://www.airbnb.com/rooms/28232947)
How read: live fetch plus raw HTML of the listing.

- **Nightly rate:** not shown without dates.
- **Booking:** Airbnb. The description says "Follow us: @trianglepalmssiargao" (Instagram not read). No website.
- **Cancellation:** not visible.
- **Villa shown with:** "two queen beds, a fully-functioning bathroom, hot & cold shower, A/C for warm nights, fan for cool evenings, private porch", sleeps 4. Shared area has a "filtered water dispenser, an electric kettle, and a shared refrigerator" and "Free Fiber Internet". There is no kitchen in the villa.
- **Distance:** "a 5-minute ride to General Luna's bustling strip". Road note: "The route to Triangle Palms involves a brief unpaved road". No airport distance.
- **Arrival:** "Our staff will be available for a warm welcome, and for guests arriving after 5 pm, we will facilitate a convenient self-check-in process."
- **Proof:** 4.77 out of 5 from 168 reviews.
- **What to bring:** "shampoo, conditioner, and toothpaste are not included."

## Not scored: Cayo Coco Island Glamping, Palawan (https://cayococoisland.com/)
This is an own-site, all-inclusive island glamping operator, read for its policies only.
- "Book Now" goes to a Beds24 engine. Contact is by WhatsApp, email, Facebook, Instagram and a contact form.
- "24/7 solar power and high-speed Starlink Wi-Fi in guest areas". The trip takes "1.5 to 2 hours" from El Nido town by road and boat (https://cayococoisland.com/).
- Terms: rebooking "up to 14 days before your scheduled departure", with "A rebooking fee of $50 USD per person". Cancelling under 30 days out forfeits 50% of payment. "No refunds" within 14 days. "We cancel trips when a severe weather warning has been issued, and when the Coast Guard does not permit us to travel" (https://cayococoisland.com/privacy-policy-and-terms-and-conditions).
- It is the clearest written cancellation ladder found, but it is priced in USD for foreign guests.

---

## Booking norms in the Philippine cabin market (from the sites above)
- **Starting nightly rate tied to a base guest count, with a flat fee for each extra head.** CAP sells "₱5,000/ night" for 2 with "+₱500/head" (https://www.cieloaltoplacerizal.org/rooms/regular-cabin).
- **Weekday and weekend/holiday pricing.** DBC charges ₱12,000 / ₱15,000 (https://dibellacabin.com/product/new-cabin-1/). HCT gives weekday 20% off, with holidays excluded (https://www.airbnb.com/h/beige-cabin-hillside).
- **Payment by GCash or bank transfer, with a deposit "verified before check-in" whose amount is unstated** (https://www.cieloaltoplacerizal.org/terms). A **non-refundable reservation fee** (https://dibellacabin.com/terms-condition/).
- **Rescheduling is the norm instead of refunds.** CAP allows 5 days' notice and free weather rebooking. DBC allows 10 days' notice.
- **Inquiry by phone, Viber or Messenger runs alongside online booking** (https://www.cieloaltoplacerizal.org/contact).
- **Airbnb holds the proof.** Every review count found sits on Airbnb (290, 168, 151 and 7 reviews). Both own sites show none.

## What Philippine guests expect to see (each with the local site that shows it)
1. **Rate per night with base guests and a per-head extra fee.** CAP: "₱500/head/night (includes bed and breakfast)" (https://www.cieloaltoplacerizal.org/rooms/regular-cabin)
2. **Free breakfast for base guests.** CAP: "Free Breakfast for 4" (https://www.cieloaltoplacerizal.org/rooms/loft-cabin)
3. **Aircon stated plainly, or priced as an upgrade.** CAP "+₱500 / night" (https://www.cieloaltoplacerizal.org/rooms/loft-cabin); DOM "fully air-conditioned" (https://www.airbnb.com/rooms/33087699); TPS "A/C for warm nights" (https://www.airbnb.com/rooms/28232947)
4. **Weekday vs weekend/holiday rates and promos.** DBC (https://dibellacabin.com/product/new-cabin-1/); HCT (https://www.airbnb.com/h/beige-cabin-hillside)
5. **GCash or bank transfer.** CAP (https://www.cieloaltoplacerizal.org/terms)
6. **Phone, Viber and Messenger as an inquiry route.** CAP "Inquire via Phone / Viber", "Message on Messenger" (https://www.cieloaltoplacerizal.org/contact)
7. **Group (barkada / family) sizes with clear headcounts.** DBC Package A/B/C "8–10" / "11–15" / "16–20 persons" (https://dibellacabin.com/our-cabins/); DOM Twin Dome "8–12 guests" (https://hotels.cloudbeds.com/reservation/MnLG7i)
8. **Private pool and exclusive use.** DOM "private natural swimming pool" (https://www.airbnb.com/rooms/33087699); DBC pool "4–6 ft" (https://dibellacabin.com/product/new-cabin-1/)
9. **Entertainment in the unit.** DBC "3 Smart TVs with Netflix", karaoke (https://dibellacabin.com/product/new-cabin-1/)
10. **Cook-your-own setup.** DOM outdoor kitchen and BBQ grill (https://hotels.cloudbeds.com/reservation/MnLG7i); CDB charcoal grill (https://www.airbnb.com/h/cabindreamsph)
11. **Pets welcome, with rules.** HCT, CDB and DBC (URLs above)
12. **Road access warnings and a paid pick-up from the public transport drop-off.** HCT "From Martessem (public transport drop-off): ₱700 one way" (https://www.airbnb.com/h/beige-cabin-hillside)
13. **Mobile signal and Wi-Fi honesty.** HCT "no Wi-Fi, but Globe and Smart signals are strong" (https://www.airbnb.com/h/beige-cabin-hillside); DOM off-grid power and water note (https://www.airbnb.com/rooms/33087699)
14. **Bad-weather rebooking.** CAP "rebooked without penalty" (https://www.cieloaltoplacerizal.org/terms)

## Gaps no local competitor fills (among the six checked)
1. **No guest proof on an own website.** CAP and DBC show no reviews or ratings (https://www.cieloaltoplacerizal.org/, https://dibellacabin.com/). Ratings exist only inside Airbnb.
2. **No written deposit amount or cancellation and refund schedule on a peso-priced site.**
   - CAP says "required deposit" with no amount and has no cancellation clause (https://www.cieloaltoplacerizal.org/terms).
   - DBC's fee is "non-refundable" with no amount (https://dibellacabin.com/terms-condition/).
   - Only the USD-priced Cayo Coco publishes a full ladder.
3. **No drive time from Manila on any site.** CAP gives directions without a time. DOM contradicts itself between 20 minutes and an hour from Tagaytay.
4. **No complete cabin spec sheet.** Nobody lists bed, bathroom, cooling, kitchen, Wi-Fi/signal, power/water and size together.
   - CAP omits kitchen, Wi-Fi and power.
   - No site gives a cabin size in sqm.
   - DOM alone explains generator and water backup.
5. **No arrival explainer.** Arrival is one line at most: HCT caretaker, DOM keys from caretakers, TPS self check-in after 5 pm. No step-by-step page exists.
6. **No packing list page.** HCT has one line ("pack insect repellant") and TPS lists missing toiletries. Nothing is a dedicated page.
7. **No live price before dates.** The three Airbnb-only operators show no price until dates are entered. Own sites show "starting" rates only.
8. **No book button on phone.** CAP hides "Book Your Escape" on phones (HTML `hidden md:flex`, https://www.cieloaltoplacerizal.org/). The other sites could not be checked at phone width.
9. **No multi-location view.** Every operator is a single site. None shows a map of several locations, which a movable-cabin brand will need.

Not looked for on any site: gift cards (row 36), events enquiry forms (row 28 except DBC), language/currency switch on own sites. These are null below.

---

## Scores (1-10, brief anchors). n/c = could not check. P = Airbnb platform template, not the operator's choice (not scored)

| # | Dimension | CAP | DBC | DOM | HCT | CDB | TPS |
|---|---|---|---|---|---|---|---|
| 1 | First screen | 6 | 5 | 4 | 4 | 4 | 4 |
| 2 | Booking entry | 5 | 6 | 7 | 6 | 6 | 6 |
| 3 | Form labels | n/c | 6 | P | P | P | P |
| 4 | Navigation | 8 | 7 | P | P | P | P |
| 5 | Labels and microcopy | 6 | 5 | 6 | 7 | 6 | 6 |
| 6 | Place cards (cabin cards) | 5 | 4 | 5 | 3 | 4 | 3 |
| 7 | Rooms presentation | 7 | 4 | 7 | 5 | 7 | 6 |
| 8 | Rates and offers | 7 | 6 | 2 | 6 | 2 | 2 |
| 9 | Location and getting there | 6 | 3 | 4 | 7 | 5 | 6 |
| 10 | Experiences and dining | 5 | 5 | 3 | 3 | 2 | 3 |
| 11 | Trust and proof | 1 | 1 | 8 | 5 | 8 | 8 |
| 12 | Policies | 6 | 5 | 5 | 5 | 4 | 5 |
| 13 | Groups and events | n/c | 4 | 2 | n/c | n/c | n/c |
| 14 | Visual design | n/c | n/c | P | P | P | P |
| 15 | Mobile | 3 | n/c | P | P | P | P |
| 16 | Brand story | n/c | n/c | 6 | 4 | 5 | 5 |

Notes on the scores:
- **CAP 2 = 5:** the header "Book Your Escape" is sticky, but it is hidden on phones and the engine did not render for the fetcher.
- **CAP 15 = 3:** taken from the HTML class only.
- **DOM 11 = 8:** 290 reviews at 4.81, the largest proof found.
- **HCT 9 = 7:** the best getting-there detail found (4x4 leg, pick-up prices from parking and from the public transport drop-off).

## Information matrix (2 shown / 1 partly / 0 missing / null not checked / n/a not applicable to a single-site operator / P Airbnb platform)

Source pages:
- CAP: home, /rooms/*, /terms, /contact (https://www.cieloaltoplacerizal.org/...)
- DBC: home, /our-cabins/, /product/new-cabin-1/, /terms-condition/
- DOM: https://www.airbnb.com/rooms/33087699 and https://hotels.cloudbeds.com/reservation/MnLG7i
- HCT: https://www.airbnb.com/h/beige-cabin-hillside
- CDB: https://www.airbnb.com/h/cabindreamsph
- TPS: https://www.airbnb.com/rooms/28232947

| Row | Item | CAP | DBC | DOM | HCT | CDB | TPS |
|---|---|---|---|---|---|---|---|
| 1 | Book button in desktop header | 2 "Book Your Escape" | 1 "Book Now" (placement not seen visually) | P | P | P | P |
| 2 | Book button sticky | 2 (header `fixed top-0`, HTML) | 1 (Elementor sticky on desktop, HTML) | P | P | P | P |
| 3 | Book button in phone header | 0 (`hidden md:flex`) | null | P | P | P | P |
| 4 | Call button in phone header | null | null | P | P | P | P |
| 5 | Destination field | n/a | n/a | n/a | n/a | n/a | n/a |
| 6 | Dates field | null (engine did not render) | 2 "Start Date:" "Check-in:" "Check-out:" | 2 | 2 | 2 | 2 |
| 7 | Guests field | null | 2 "Persons:" | 2 | 2 | 2 | 2 |
| 8 | Labels above/beside box | null | 1 (labels present, placement not seen) | P | P | P | P |
| 9 | Top menu 6 or fewer | 2 (5 items) | 2 (5 items) | P | P | P | P |
| 10 | Plain menu words | 2 | 2 | P | P | P | P |
| 11 | Browse by trip type | n/a | n/a | n/a | n/a | n/a | n/a |
| 12 | Grouped by region | n/a | n/a | n/a | n/a | n/a | n/a |
| 13 | Location label on cards | n/a | n/a | n/a | n/a | n/a | n/a |
| 14 | Location→name→sentence→action cards | n/a | n/a | n/a | n/a | n/a | n/a |
| 15 | Slideshow position | null | null | P | P | P | P |
| 16 | Photos per cabin type | 2 ("View all 7 photos") | 1 (4 photos; placeholders on list) | 2 (101 photos by dome, Cloudbeds) | 1 | 1 | 1 |
| 17 | Cabin size | 0 | 0 (only lot "2818 m²") | 0 | 0 | 0 | 0 |
| 18 | Beds and occupancy per unit | 2 | 1 (persons only) | 2 | 2 | 2 | 2 |
| 19 | From price before engine | 2 "₱5,000/ night" | 2 "From ₱12,000 per night" | 0 | 1 (promo prices in text) | 0 | 0 |
| 20 | Offers page with plain terms | null | null | n/a | 1 (promos in listing text) | n/a | n/a |
| 21 | Map or address | 2 (address, Maps/Waze) | 1 (plus code) | 2 (Cloudbeds address) | 1 (Airbnb area) | 1 | 1 |
| 22 | Transport directions | 1 (bus/UV, no airport) | 0 | 1 | 2 (Martessem pick-up) | 0 | 1 |
| 23 | Dining with hours | 1 (7 AM-9 PM on home) | n/a | n/a (no restaurant) | n/a | n/a | n/a |
| 24 | Spa/wellness | null | null | n/a | n/a | n/a | n/a |
| 25 | Reviews or rating | 0 | 0 | 2 (4.81/290) | 2 (4.86/7) | 2 (4.81/151) | 2 (4.77/168) |
| 26 | Check-in/out times | 2 | 2 | 1 (Cloudbeds yes, Airbnb "Anytime") | 0 | 0 | 1 (process, no times) |
| 27 | Cancellation before booking | 1 (reschedule only) | 1 (reschedule + non-refundable fee) | null | null | null | null |
| 28 | Weddings/meetings enquiry | null | 1 (function-room packages, "INQUIRE NOW") | null | null | null | null |
| 29 | Brand story page | null | null | 1 (story in listing) | 0 | 1 | 1 |
| 30 | Language/currency switch | null | null | P | P | P | P |
| 31 | Map/list of all locations | n/a (one site) | n/a | 1 (list of 6 domes) | 1 (other cabins named) | 1 (links Blue Cabin) | n/a |
| 32 | Cabin spec (bed, bath, kitchen, cooling, power/water) | 1 (no kitchen/Wi-Fi/power) | 1 | 2 (incl. off-grid power/water note) | 2 (bath, kitchen, no Wi-Fi) | 1 | 2 |
| 33 | Exact location before booking | 2 (full address) | 1 (plus code) | 2 on Cloudbeds / hidden on Airbnb | 1 (after booking, Airbnb) | 0 ("provided after booking") | 1 (area "Catangnan") |
| 34 | Arrival / self check-in explained | 0 | null | 1 (caretakers hand keys) | 1 (caretaker on site) | null | 2 (self check-in after 5 pm) |
| 35 | Pet policy | 1 (owner responsibility) | 2 (rules + ₱1,000 penalty) | 1 ("Pets allowed") | 2 | 2 (ground floor only) | null |
| 36 | Gift cards | null | null | null | null | null | null |
| 37 | What to bring | null | null | null | 2 ("pack insect repellant") | null | 1 (toiletries not included) |
| 38 | Drive time on location card | 0 | 0 | 1 ("About 20 minutes from Tagaytay City proper") | 0 | 1 ("5-10 mins away from tourist areas") | 1 ("5-minute ride") |

## Copy for Sthenara (patterns from the local market)
1. **Rate card per cabin:** "Base Capacity", "Max Extra Guests", "Breakfast Included", extra head price, and aircon shown as a line item. Use it on each cabin page (https://www.cieloaltoplacerizal.org/rooms/loft-cabin).
2. **Honest off-grid note:** say what not to expect (signal, hot water, continuous power) and what backs it up (generator, deep well). Put it on the cabin page and in booking confirmation (https://www.airbnb.com/rooms/33087699).
3. **Getting-there block:** the last-mile road condition, plus priced pick-up from parking and from the public transport drop-off. Put it on each location page (https://www.airbnb.com/h/beige-cabin-hillside).
4. **Group packages by headcount** (8–10, 11–15, 16–20) for barkada and family trips. Put them on a groups page (https://dibellacabin.com/our-cabins/).
5. **Free weather rebooking** stated in the terms, which matters in typhoon season. Put it in the policies and next to the booking button (https://www.cieloaltoplacerizal.org/terms).

## Could not check
- Facebook and Instagram pages for any operator (blocked to automated reads).
- CAP's /reserve booking engine (did not render) and its about page.
- Live Airbnb prices and cancellation policies (only shown after dates in the browser).
- Domescape Cloudbeds prices.
- The Klook Domescape page (connection reset).
- All visual and phone-layout judgments except what the HTML classes show. No screenshots were taken.
