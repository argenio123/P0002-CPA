# Sthenara Brand Brain — 02 Voice rules

> **Status: every rule in this file is PROPOSED (or owner call). None is "followed".**
> Sthenara has no website, no posts, no listing and no written copy yet (repos hold a README only) [OWNER].
> So no rule can be checked against real copy. Each rule names its basis: an owner answer, or a benchmark
> pattern with its research file and URL. The owner approves, changes or rejects each one.
> Read `04-the-sthenara-system.md` first; where this file disagrees with it on what the product is, it wins.
>
> **Update 2 Dec 2026:** a first website now exists in `Sthenara_FE/src` (dev branch, **not deployed**). Its copy was
> written from this file and is itself PROPOSED. It shows the rules can be written to; it does not make any rule
> "followed" or approved. Candidate lines from it, and lines to retire, are in §7.
> Later on 2 Dec the site's unknown facts became **Sample**-tagged example values: see §6 rule 12.

Source keys: [SITE] `Sthenara_FE/src` (PROPOSED copy, not live) · [SPEC] `Sthenara_FE/docs/superpowers/specs/2026-12-02-sthenara-frontend-design.md` (its "Owner decisions" table, 2 Dec 2026, is settled) · [OWNER] `soldoc/brand/owner-answers-2026-12-01.md` · [SYS] `soldoc/brand/brand-brain/04-the-sthenara-system.md` · [RANK] `soldoc/benchmark/owner-ranking-2026-12-01.md` (owner's first-pass reading, not checked line by line) · [RES-PC] `soldoc/benchmark/research/postcard-cabins.md` · [RES-SEO] `soldoc/benchmark/research/seo.md` · [RES-MKT] `soldoc/benchmark/research/market.md` (six Philippine cabin operators, read live 1 Dec 2026) · [RES-TB] `soldoc/benchmark/research/trailborn.md` · [RES-W] `soldoc/benchmark/research/w-hotels.md`

Update (1 Dec 2026, second pass): `market.md` now exists. Philippine items it answers are rewritten below with the local site and URL; items it does not answer keep **[TO CONFIRM]** or **owner call**. Cabin-brand notes present and read: trailborn, citizenm, w-hotels, st-regis, marriott-vacation-clubs. Not yet written: autocamp, under-canvas, huttopia, slow-cabins, unplugged, cabn, unyoked. Limits of `market.md`: Facebook and Instagram pages were not read, and live Airbnb prices and cancellation terms were not visible [RES-MKT, Could not check].

Benchmark lines quoted here are **other brands' lines**, including the Philippine operators. They show a pattern. Sthenara must never reuse them, paraphrase them closely or name their brands in public (see §8).

## 1. How we sound

Basis for the whole set: the owner chose the Postcard Cabins level as the reference [OWNER A1, A2]; the research describes that voice as "warm and second-person", with "short imperatives" and practical worries answered "honestly" [RES-PC, Brand voice]. The owner's reading of the best sites is "plain words" for menus and buttons [RANK].

| # | Trait (PROPOSED) | What it means | Sounds like (draft, placeholders in brackets) | Not like |
|---|---|---|---|---|
| 1 | Place first | Lead with where you wake up and what you do there; the cabin comes second, the trailer last [SYS §3] | "Wake up to [view] at [site name]. About [X] hours from [city]." | "Our state-of-the-art towable unit on a steel chassis…" |
| 2 | Plain and specific | Name the real thing: bed, bathroom, fire pit, drive time. No adjectives doing the work of facts | "One queen bed, a private bathroom and a small kitchen." (only once the spec is confirmed) | "An unforgettable, world-class escape like no other." |
| 3 | Warm, second person | Talk to one guest as "you"; Sthenara is "we". Calm, never pushy | "You'll get your arrival details the day before you come." | "Guests are advised that check-in procedures must be followed." |
| 4 | Honest about limits | Say what is not there before the guest finds out [RES-PC, Best at]. Local operators do this too: signal, power and water limits stated up front [RES-MKT, expects #13] | "There's no restaurant on site, so bring your own food." (only if true) | Leaving out the limit, or "Everything you could ever need!" |
| 5 | Quietly premium | Premium through calm, care and detail, not through boasting [OWNER A2 price tier; no superlatives are sourced] | "Fresh linen, a made bed, firewood ready." (only if true) | "Luxury", "5-star", "the best cabin stay in the Philippines" |

We are not (PROPOSED): salesy, cute, jokey in every line, technical about the trailer, or vague about price and location.

Humour (PROPOSED, owner call): light and rare, for example one playful headline on a pet or rainy-day section, followed straight away by the plain facts. Pattern basis: a playful headline sits beside the fee in the same block [RES-PC, things to copy #13].

**Owner feedback, 2026-12-04:** "Built on wheels. Not on the land." was "too aggressive". Headlines invite; they do not argue. Prefer a calm statement about the cabin or the place ("A cabin on wheels, set where the view is.") over an "X. Not Y." put-down.

## 2. Words and phrases we use

### 2.1 Locked lines
None. Sthenara has no tagline, no product line names and no approved copy [OWNER A3; owner-answers "Not yet known"]. Do not invent a tagline and present it as approved.

| Line | Status |
|---|---|
| "the Sthenara cabin" (what we call the cabin) | **PROPOSED** [SYS §3], owner to approve |
| "a specialist cabin maker we work with" (if a guest asks who builds the cabins) | **PROPOSED** wording [SYS §3] |

### 2.2 Calls to action, one per surface (all PROPOSED)

| Surface | CTA (PROPOSED) | Basis | Note |
|---|---|---|---|
| Main header button, desktop and phone | **Book** | One word; the owner wants "one main booking button, always in the same place" [RANK #6; shared patterns]. Checked: the outdoor benchmark actually reads "BOOK NOW" on desktop and "BOOK" in the phone header, sticky on both (https://www.trailborn.com/) [RES-TB]. A local operator hides its book button on phones (`hidden md:flex`, https://www.cieloaltoplacerizal.org/) [RES-MKT, gap #8] | Same word, same place, every page, **including the phone header**. If booking is only by Messenger, owner call: "Book" still opens the booking path |
| Date / availability button (search bar, site page) | **Check dates** | Benchmark uses a search button ("Find Stays") under the hero [RES-PC, Main button labels]; Sthenara will start with few sites, so the guest is checking dates, not searching | Labels above every field: "Site", "Check-in", "Check-out", "Guests" [RANK shared patterns; RES-PC Form labels] |
| Hero (home) | **See the sites** | Benchmark hero button "View Destinations" [RES-PC] | Use only once at least one site exists [SYS §7 #2] |
| Site card | **See [site name]** | Owner pattern "location, then name, then one sentence, then one action" [RANK] | One action per card; booking stays on the header and site page |
| Chat / contact | **Ask on Messenger** | Messenger is a local enquiry route: "Message on Messenger" (https://www.cieloaltoplacerizal.org/contact) [RES-MKT §1] | **Owner call**: channel not decided [SYS §7 #6]. Use only if Sthenara runs a Messenger inbox |
| Phone / Viber contact | **Call or Viber** + number | Local operators put phone and Viber on one line: "Phone/Viber", "Inquire via Phone / Viber" (https://www.cieloaltoplacerizal.org/contact) [RES-MKT §1] | **Owner call**; only if the number is on Viber. Number format in §4.2 |
| Groups and events | **Ask about groups** | Benchmark uses "Inquire Now" per group card [RES-PC #13]; local "INQUIRE NOW" (https://dibellacabin.com/) [RES-MKT §2] | "Ask" is plainer than "Inquire" |
| FAQ preview | **All questions** | Benchmark "View All FAQs" [RES-PC] | |
| Social post | **Check dates: link in bio** | Same verb as the site button | Owner call |
| Messenger reply closing | "Send us your dates and how many guests, and we'll check." | Trait 3 | No hold, deposit or rate promise until booking terms exist [SYS §7 #6] |

Rules (PROPOSED): buttons are 1–3 words, sentence case, start with a verb. No "Now" ("Book", not "Book Now"); note that the benchmark and two local operators do use "Book Now" (§10 #1). Never two different words for the same action on one page. A phone link is labelled as a phone link ("Call or Viber"), never a vague label like the benchmark's "Inquire & Explore" (https://www.trailborn.com/) [RES-TB §5].

### 2.3 Vocabulary we reach for (PROPOSED)

| Use | Instead of | Why |
|---|---|---|
| stay | rental, unit, booking (in headlines) | Sthenara sells stays [OWNER A5] |
| cabin, the Sthenara cabin | unit, pod, trailer, tiny house | [SYS §3]; "trailer" only in the FAQ that explains why it moves |
| site | outpost, property, resort | "Outpost" is a benchmark brand's own term [RES-PC]; "resort" over-promises |
| on wheels, can be moved | mobile home, RV, caravan | [OWNER A8]; plain wording |
| guest, guests ("for 2 guests") | customer, client, user; "pax" on the website | Hospitality register. Local rate cards use both "2 Guests" and "2 pax" (https://www.cieloaltoplacerizal.org/rooms/regular-cabin) [RES-MKT]. "pax" in a Messenger reply only if the guest uses it: **owner call** |
| per head (extra guests) | per pax, per person (mixed) | Local wording: "₱500 per head per night" (https://www.cieloaltoplacerizal.org/terms) [RES-MKT] |
| bathroom, always with "private" or "shared" | "CR", "comfort room", or "bathroom" with no qualifier | One local site says "Private CR" on its home page and "Shared comfort room" on the cabin page (https://www.cieloaltoplacerizal.org/, /rooms/regular-cabin) [RES-MKT §1]. "CR" is the local word; using it on the website is **owner call** |
| air-conditioned / fan only (say which) | "cooling available", "fan or aircon" | Local sites state it plainly or price it as an upgrade (https://www.cieloaltoplacerizal.org/rooms/loft-cabin; https://www.airbnb.com/rooms/33087699) [RES-MKT expects #3] |
| rebook (move your dates) | reschedule, change, move (mixed on one page) | One local site uses both "Rescheduling" and "rebooked" in one terms page (https://www.cieloaltoplacerizal.org/terms) [RES-MKT]. One verb only |
| cancel (end the booking) | rebook, as if they were the same | Rebooking and cancelling are different promises; keep them apart |
| check-in, check-out | arrival procedure | Plain |
| about [X] hours from [city] | near, close to, within reach of | Drive time is the benchmark's strongest pattern [RES-PC, things to copy #1]; no local operator gives a time from Manila [RES-MKT, gap #3] |
| bring | make sure to pack | Short imperative |

## 3. Words we never say

| Word / phrase | Why | Sourced or inferred |
|---|---|---|
| eco-friendly, sustainable, green, off-grid, zero impact, low impact, carbon neutral | No source supports any environmental claim [SYS §6]. The benchmark cabin is mains-connected, "not off-grid" [RES-PC matrix #32] | Sourced [SYS] (first four); rest inferred |
| luxury, 5-star, world-class, best, #1, finest, unparalleled, ultimate | Luxury superlatives; no rating, award or review exists [SYS §6] | Sourced [SYS]; word list inferred |
| official partner, official, dealer, endorsed by, made by [company], in partnership with | No signed agreement on file [SYS §2, §6; brief ground rules]. A benchmark brand calls itself "The Official Hotel of the Great Outdoors(TM)" (https://www.trailborn.com) [RES-SEO]: the kind of claim we never make. Exception: "our official GCash / bank account" about Sthenara's own payment account (§4.1) | Sourced |
| for sale, buy a cabin, own a cabin, price of the cabin | Sthenara does not sell cabins [OWNER A5] | Sourced |
| like [benchmark brand], better than…, the Philippine [benchmark brand] | No public comparison [SYS §6] | Sourced |
| outpost, getaway (as a name), "Adventure by day…", "Fetch. Stay. Repeat.", "Big adventure. Small footprint.", "Take the Scenic Route", "Design-forward stays", "Get ready to disconnect" | Benchmark brands' own terms and lines [RES-PC] | Sourced |
| "Book Your Escape", "Smart A-Frame Cabins", "Reserve This Cabin" | Philippine operators' own labels (https://www.cieloaltoplacerizal.org/; https://dibellacabin.com/) [RES-MKT] | Sourced |
| "required deposit", "reservation fee" or "non-refundable" with no amount next to it | Local weak spot: deposit and fee named, amount never given (https://www.cieloaltoplacerizal.org/terms; https://dibellacabin.com/terms-condition/) [RES-MKT, gap #2] | Sourced |
| unplug, disconnect, no signal, digital detox | A benchmark phrase ("unplug, recharge") [RES-PC]; also a promise about phone signal nobody has checked | Inferred |
| hidden gem, Instagrammable, paradise, breathtaking, once-in-a-lifetime | Adjectives instead of facts (trait 2) | Inferred |
| glamping, staycation, tiny house | May misdescribe the product or the guest | Inferred, **owner call** |
| any price, size, amenity, place name, drive time or guest count as fact | None is known yet [SYS §6] | Sourced |

## 4. Sentence and formatting rules (all PROPOSED)

| Topic | Rule | Basis / status |
|---|---|---|
| Spelling | **American English** (color, center, traveler, favorite; "inquire", not "enquire") | **Owner call.** Local evidence leans American: "Inquire via Phone / Viber" (https://www.cieloaltoplacerizal.org/contact), "INQUIRE NOW" and a "Month / Day / Year" date field (https://dibellacabin.com/product/new-cabin-1/) [RES-MKT]. Two sites only |
| Language | English on the website. Philippine English words where they are the plain local word (see §2.3 for "per head", "CR", "pax") | PROPOSED. All six local operators write their sites and listings in English; local words appear ("pax", "per head", "CR", "Tambayan", "City proper"); no Taglish sentence was found (https://www.cieloaltoplacerizal.org/rooms/regular-cabin; https://www.airbnb.com/h/beige-cabin-hillside; https://www.airbnb.com/rooms/33087699) [RES-MKT] |
| Taglish | Allowed in social captions and Messenger replies if the guest writes in Taglish | **Owner call**, **[TO CONFIRM]**: Facebook and Instagram were not read, so there is no evidence either way [RES-MKT, Could not check] |
| Sentence length | Most sentences under 20 words. One idea per sentence | Trait 2 |
| Headlines | Sentence case, no full stop, under 8 words | Benchmark hero is sentence case [RES-PC, Colours and type habits] |
| Eyebrow / location labels | Small uppercase label above a headline or card name (e.g. "[PROVINCE]") | Owner pattern "a location label above every headline" [RANK #8]; benchmark phone header confirms "JACKSON HOLE, WY" above the name [RES-TB §15] |
| Buttons | 1–3 words, sentence case, verb first, no "Now" | §2.2 |
| Punctuation | No exclamation marks on the website; at most one per social post. Oxford comma (American style) | Trait 5 |
| Numbers | Numerals for all counts, sizes and times in UI and specs ("2 guests", "1 queen bed") | Scannable |
| Money | See §4.1 | PROPOSED, local format confirmed |
| Fees | Name every fee and its amount in the same block as the thing it pays for; say "non-refundable" next to the amount if it is | Benchmark pattern: "($50 cleaning fee applies)" next to the pet copy [RES-PC]; "Non-Refundable Pet Fee Per Stay: $250.00" [RES-W]; local pet penalty "₱1,000" stated in the terms (https://dibellacabin.com/terms-condition/) [RES-MKT] |
| Times | 12-hour, capital AM/PM, space before: "2 PM", "11:30 AM". "Noon" not "12 PM" | PROPOSED; format matches local use: "Check-in 2:00 PM · Check-out 12:00 Noon" (https://www.cieloaltoplacerizal.org/reserve), "check-in 2PM, check-out 11AM" (https://dibellacabin.com/product/new-cabin-1/) [RES-MKT]. Drop ":00". Sthenara's own times: **owner call** |
| Dates | Widgets: "Tue, Dec 1 – Wed, Dec 2". Body text: "December 15, 2026" | American order, matching the spelling call. Benchmark widget format [RES-PC]; local form placeholder "Month / Day / Year" (https://dibellacabin.com/product/new-cabin-1/) [RES-MKT] |
| Drive time | First words of a site blurb: "About [X] hours from [city] by car." Numerals. "About" every time, because traffic varies | Pattern [RES-PC, things to copy #1]. Do not copy the benchmark opener "Just [X] from". No local operator gives a time from Manila; one gives two different times for the same place (https://www.airbnb.com/rooms/33087699 vs a 2021 article) [RES-MKT, gap #3] |
| Distance / size units | Metric, space before the unit: "600 m", "2 km", "18 m²" | PROPOSED; local sites are metric: "The last 600m" (https://www.airbnb.com/h/beige-cabin-hillside), lot "2818 m²" (https://dibellacabin.com/product/new-cabin-1/) [RES-MKT]. No local site gives a cabin size [RES-MKT, gap #4] |
| One fact, one wording | Each fact (bathroom, cooling, drive time, hours) is written once and reused word for word on every page | Local and benchmark sites contradict themselves: bathroom and cooling (https://www.cieloaltoplacerizal.org/), drive time (https://www.airbnb.com/rooms/33087699), breakfast hours (https://www.trailborn.com/jackson-hole/faq/) [RES-MKT; RES-TB §10] |
| Emoji | None on the website. Social and Messenger: owner call (proposed: at most 1 per post, never in place of a word) | **Owner call** (interview Q5) |
| Hashtags | Social only, at most 3, brand tag first ("#Sthenara") | **Owner call** (interview Q5) |
| Brand name | Always "Sthenara", capital S, never all caps in running text, never abbreviated | [OWNER] name |

### 4.1 Money, rates, payment and rebooking (all PROPOSED; no Sthenara figure exists, never print one [SYS §6])

| Topic | Rule (placeholders in brackets) | Local evidence (other brands; never reuse) |
|---|---|---|
| Peso format | Peso sign, no space, comma for thousands, no decimals: **₱4,500**. Not "PHP", "Php", "P" or "₱4500" | "₱5,000/ night" (https://www.cieloaltoplacerizal.org/rooms/regular-cabin); "From ₱12,000 per night" (https://dibellacabin.com/product/new-cabin-1/); "₱1,500/night (for two)" (https://www.airbnb.com/h/beige-cabin-hillside). "Php 7,006" appears only in a dated 2021 third-party article (https://www.windowseat.ph/?p=36280) |
| "per night" | Words in sentences ("per night"); "/night" with no spaces only in tight rate cards | Local spacing is loose: "Starting from₱5,000/ night" (https://www.cieloaltoplacerizal.org/) |
| Rate line | "From ₱[X] per night for [2] guests". The base guest count sits in the same line as the price | Base count with price: "Base Capacity" "2 Guests" (https://www.cieloaltoplacerizal.org/rooms/regular-cabin); "(for two)" (https://www.airbnb.com/h/beige-cabin-hillside) |
| Extra guests | "Extra guest: ₱[X] per head per night, up to [N] more. Includes [bed, breakfast]." If none allowed: "Sleeps [2]. No extra guests." | "Max Extra Guests" "2 pax (+₱500/head)"; "₱500 per head per night, which includes bed and breakfast" (https://www.cieloaltoplacerizal.org/rooms/loft-cabin); "strictly good for 2 guests with no extra guests allowed" (https://www.cieloaltoplacerizal.org/terms) |
| What the rate covers | List inclusions and paid add-ons in the same card: "Included: [breakfast for 2]". "Aircon: +₱[X] per night" only if it is a paid add-on | "Breakfast Included" "Yes (Free)", "Air Conditioning Upgrade" "+₱500 / night" (https://www.cieloaltoplacerizal.org/rooms/regular-cabin) |
| Weekday / weekend | If rates differ, name the days: "Weekday (Sun–Thu)", "Weekend and holiday", and say whether long weekends count | "Sunday–Thursday", "Holidays and long weekends adjacent to holidays are not included" (https://www.airbnb.com/h/beige-cabin-hillside); weekday ₱12,000, weekend/holiday ₱15,000 (https://dibellacabin.com/product/new-cabin-1/) |
| Price before dates | Show the "from" rate before the guest enters dates | Airbnb-only operators show no price until dates are entered [RES-MKT, gap #7] |
| Payment words | Write "GCash" exactly (capital G and C, one word) and "bank transfer" (lowercase in running text). Name only methods Sthenara has chosen: **owner call** | "payments and booking confirmations are handled strictly via official GCash or online Bank Transfer" (https://www.cieloaltoplacerizal.org/terms) |
| Official account | Name the one GCash and bank account once, on the payment step, and say Sthenara never asks for payment to any other account | Local pattern of "official GCash" (same URL); on Airbnb, "always use Airbnb to send money" (https://www.airbnb.com/h/beige-cabin-hillside) |
| Deposit or reservation fee | Pick **one** word (owner call) and use it everywhere. Always give: the amount, whether it comes off the total, the payment deadline, whether it is refundable | Local words: "required deposit" (https://www.cieloaltoplacerizal.org/terms), "Reservation fees are non-refundable" (https://dibellacabin.com/terms-condition/). Neither states an amount [RES-MKT, gap #2] |
| Rebooking | "You can rebook up to [X] days before check-in, subject to open dates." The notice is a number of days, counted to check-in | "at least 5 days prior to your reserved check-in date" (https://www.cieloaltoplacerizal.org/terms); "up to 10 days before the scheduled date, subject to availability" (https://dibellacabin.com/terms-condition/). Rebooking, not refunds, is the local norm [RES-MKT, Booking norms] |
| Bad-weather rebooking | One plain line, next to the booking button and in the terms: "If [official weather warning] affects your dates, rebook at no charge." The trigger names an official warning, not "bad weather" | "may be rebooked without penalty subject to date availability" (https://www.cieloaltoplacerizal.org/terms); trigger tied to an official warning (https://cayococoisland.com/privacy-policy-and-terms-and-conditions) [RES-MKT]. Policy and which warning: **owner call**, **[TO CONFIRM]** |
| Cancellation | Publish a short ladder in days and pesos: "Cancel [X]+ days before check-in: [what you get back]. Less than [X] days: [what you lose]." | No peso-priced local site publishes one [RES-MKT, gap #2]. Patterns: USD ladder (https://cayococoisland.com/privacy-policy-and-terms-and-conditions); "Cancellations within the windows below forfeit the entire stay." (https://www.trailborn.com/jackson-hole/faq/) [RES-TB §12]. Terms: **owner call** |

### 4.2 Enquiry channels and contact details (PROPOSED; which channels Sthenara runs is **owner call** [SYS §7 #6])

| Topic | Rule | Local evidence |
|---|---|---|
| Channels guests expect | Phone, Viber and Messenger, alongside online booking | "Inquire via Phone / Viber", "Message on Messenger" (https://www.cieloaltoplacerizal.org/contact) [RES-MKT, Booking norms] |
| Phone number format | International format with spaces: **+63 9[XX] [XXX] [XXXX]** | "+63 995 385 5517" (https://www.cieloaltoplacerizal.org/contact); "+63 917 159 7409" (https://dibellacabin.com/); "+63 917 109 6444" (https://hotels.cloudbeds.com/reservation/MnLG7i) |
| WhatsApp | Not a lead channel for local guests | Not listed by any local operator read; used only by a USD-priced operator selling to foreign guests (https://cayococoisland.com/) [RES-MKT]. **Owner call** if foreign guests are targeted |
| Map links | Plain link labels: "Open in Google Maps", "Open in Waze" | "Open in Google Maps", "Navigate with Waze" (https://www.cieloaltoplacerizal.org/contact) |
| Getting there | Public transport by name, last-mile road condition, pick-up priced both ways: "Pick-up from [drop-off]: ₱[X] one way, ₱[X] round trip" | "Ride a Tanay-bound bus or UV Express from Cubao (EDSA) or Masinag" (https://www.cieloaltoplacerizal.org/contact); "The last 600m … only accessible by 4x4 or motorbike", "₱700 one way / ₱1,400 round trip" (https://www.airbnb.com/h/beige-cabin-hillside) |
| Signal and Wi-Fi | Name the networks once checked on site: "No Wi-Fi. [Globe / Smart] signal: [strong / weak]." | "There's no Wi-Fi, but Globe and Smart signals are strong." (https://www.airbnb.com/h/beige-cabin-hillside) |

## 5. Channel notes (all PROPOSED)

| Channel | Notes |
|---|---|
| Website | Order per page: place, then cabin, then how it works [SYS §3]. Site card: location label → name → one sentence starting with drive time → one action [RANK; RES-PC]. A "no front desk" style arrival explainer and a "what happens after you book" timeline, written for Sthenara's own process once it is decided [RES-PC #9, #10; SYS §4 step 5 open]; no local operator has one [RES-MKT, gap #5]. An honest-limits FAQ [RES-PC #12]. Rate card per cabin as in §4.1. Draft built 2 Dec 2026 in `Sthenara_FE/src`, not deployed; copy PROPOSED [SITE]. "Book" opens an enquiry form, then a summary, then a hand-off to Messenger, Viber or email (owner decision, 2 Dec 2026 [SPEC]). |
| Facebook / Instagram | Same voice, shorter. One idea per post, photo first, caption under 60 words, CTA "Check dates: link in bio". Only real photos of a real Sthenara cabin or site; concept images say "Concept image" on the image. Language and emoji: owner call; local social pages not yet read [RES-MKT]. |
| Messenger / Viber replies | Reply as a person: greet, answer the question asked, then one next step. Quote only confirmed rates and terms; if unsure, "Let me check and get back to you today." Payment words guests will expect are now known (GCash, bank transfer, deposit or reservation fee; §4.1), but **do not mention any until the owner chooses the booking method and terms** [SYS §7 #6]. Never promise a hold, deposit, refund or rebooking before then. |
| Booking confirmation / arrival messages | Plain checklist: dates, site, check-in time, how to get in, who to message, what to bring, the rebooking and weather line. Pattern: key details sent before arrival by SMS [RES-PC, arrival]; local arrival is one line at most (caretaker hands keys, self check-in after 5 pm) [RES-MKT, gap #5]. Channel (SMS, Messenger, Viber, email): owner call. |
| Airbnb or other listing (if used) | Title: place + cabin + drive time, no superlatives. House rules and limits listed plainly. Same facts as the website, word for word where possible. Using a listing at all: owner call [SYS §2]. Local reviews sit only on Airbnb [RES-MKT, Booking norms]. |
| Groups / events | Plain enquiry: "Ask about groups". Headcount ranges in numerals ("8–10 guests") if group packages are offered; local pattern "8–10" / "11–15" / "16–20 persons" (https://dibellacabin.com/our-cabins/) [RES-MKT]. Only once group stays are decided. |

## 6. Truth rules (non-negotiable)

1. No price, rate, fee, deposit, discount, cabin size, bed count, amenity, place name, drive time or guest count until the owner confirms it in writing [SYS §6; OWNER "Not yet known"]. Use `[TO CONFIRM]` placeholders in drafts; placeholders never go live. (The draft site shows them as visible "To confirm" slots by owner decision of 2 Dec 2026 [SPEC]; before launch, see §10 #12.) Later on 2 Dec the owner replaced the slots with **Sample**-tagged example values (rule 12); a sample is not a confirmation.
2. Any money figure from a plan or model is an **Estimate** and says so. None exists yet. Local competitor rates in this file are other brands' prices, never Sthenara's.
3. No reviews, ratings, guest numbers, awards, press or "as seen on" [SYS §6]. Guest quotes only when real, with the guest's permission. A platform rating (if Sthenara lists on one) is quoted only with its review count and platform.
4. No environmental claim (§3) [SYS §6].
5. The supplier is never named; no "official", "partner", "dealer" or "endorsed by" for any company [SYS §2, §6].
6. Never say or imply that Sthenara sells cabins [OWNER A5].
7. Never compare Sthenara with, or name, any benchmark brand in public, including the Philippine operators in §8 [SYS §6].
8. "Can be moved" is a fact about how Sthenara works, never an engineering or safety claim (no load, road-legal, typhoon-proof or similar) [SYS §3].
9. Concept or AI images are labelled "Concept image" wherever they appear; no concept image is described as a real site.
10. Limits are stated, not hidden: if something is missing (restaurant, Wi-Fi, hot water, signal), say so once it is known [RES-PC, Best at; RES-MKT expects #13].
11. No payment method, deposit, refund or rebooking term is named in public until the owner sets it [SYS §7 #6].
12. **Sample values (owner decision, 2 Dec 2026 [SPEC]).** On the website only, an unknown fact may show a realistic sample value from the Philippine market research (`Sthenara_FE/src/content/site.ts`). Each sample is followed by a visible "Sample" tag, in the same line, every time it appears; no call, Messenger, Viber or email link is built from a sample. A sample is **not** an owner fact: it settles no open item and is not proof. Never repeat a sample (rate, place name, drive time, size, term, contact detail, name meaning) as a fact in social posts, ads, listings, Messenger or Viber replies, emails or any other channel, tagged or not. Every sample is replaced or removed before launch (README item 22). PROPOSED wording; the rule itself is the owner's.
   **Update 2026-12-02 (owner):** the visible "Sample" chips are now hidden on the website (`Sthenara_FE/src/components/ui/ToConfirm.tsx`, switch `NEXT_PUBLIC_SHOW_SAMPLE_TAGS`). The rule above still holds: samples are examples, never facts, and must all be replaced before launch; with the chips hidden, the site must stay out of search engines (robots.txt) until then.

13. **Example reviews** (2026-12-04): reviews written to show the layout carry a visible "Example" tag and a line saying they are not from real guests. Never quote one as a guest's words in any channel (ads, social, decks), never count them as proof, and remove them when real reviews exist. Real reviews are published good and bad, unedited, only after they are checked against a booking. Legal lines on the site state the law as it stands and name the act: the senior citizen and PWD discount (RA 9994, RA 10754), the Gift Check Act (RA 10962), the Data Privacy Act (RA 10173).

## 7. Gold-standard lines

**Approved lines: none yet.** On 1 Dec 2026 Sthenara had no written copy, so there was no line to hold up as the standard. The first approved lines go here, verbatim, with their file path.

### Candidate gold-standard lines (PROPOSED, from the unlaunched site)

Read 2 Dec 2026 from `Sthenara_FE/src` (dev branch, not deployed) [SITE]. Quoted verbatim as the page renders them (where the source writes `&apos;` the rendered apostrophe is shown). Each follows the rules named. **PROPOSED**: none is approved until the owner says so (README open item 13).

| # | Line (verbatim) | File | Rules it follows |
|---|---|---|---|
| G1 | "Sending this does not book or hold your dates." | `Sthenara_FE/src/components/book/Summary.tsx` | Trait 4; §5 Messenger "never promise a hold"; §6 rule 11 |
| G2 | "We list what's missing here, so nothing surprises you when you arrive." | `Sthenara_FE/src/app/the-cabin/page.tsx` | Trait 4; §6 rule 10 |
| G3 | "Rebooking moves your stay to new dates. Cancelling ends the booking. Each has its own terms." | `Sthenara_FE/src/app/before-you-go/page.tsx` | §2.3 rebook vs cancel kept apart; sentences under 20 words |
| G4 | "Send us your dates and how many guests, and we'll check." | `Sthenara_FE/src/app/book/page.tsx` | §2.2 Messenger closing line, word for word; trait 3 |
| G5 | "Your details stay on this page until you choose how to send them." | `Sthenara_FE/src/app/book/page.tsx` | Trait 3 and 4: says plainly what happens to the guest's data |
| G6 | "The cabin sits on wheels and can be towed to a new site." | `Sthenara_FE/src/content/site.ts` | [OWNER A8] plain fact; §2.3 "on wheels"; §6 rule 8 (no engineering claim); 03 §9 conflict 6 |
| G7 | "Plain answers about the cabin and the stay. If an answer is not set yet, or is only a sample, it says so." (reworded 2 Dec 2026, commit b627bb2; was "…If an answer is not set yet, it says so.") | `Sthenara_FE/src/app/before-you-go/page.tsx` | Trait 4; §6 rules 1 and 12 |
| G8 | "These photos will show the cabin itself. The view outside depends on the site you book." | `Sthenara_FE/src/app/the-cabin/page.tsx` | Trait 2 and 4; §6 rule 9 (no image passed off as a real site) |
| G9 | "Sthenara offers stays in cabins in the Philippines." | `Sthenara_FE/src/components/layout/Footer.tsx` | 04 §6 "May say", word for word; correction R1 |
| G10 | "Add a mobile number or email so we can reply." | `Sthenara_FE/src/lib/enquiry.ts` | Error in plain words next to the field; trait 3 |
| G11 | "Anything marked Sample is an example, not a set term yet." (added 2 Dec 2026) | `Sthenara_FE/src/app/before-you-go/page.tsx` | §6 rule 12; trait 4 |
| G12 | "Sample floor plan. The real layout depends on the cabin model." (added 2 Dec 2026) | `Sthenara_FE/src/app/the-cabin/page.tsx` | §6 rules 9 and 12; sentences under 20 words |

**Added 2026-12-04 (PROPOSED, open item 30):** "A new way to stay in cabins on wheels across the Philippines." (home statement); "A cabin on wheels, set where the view is." (key figures headline); "It rests lightly on the land, and when the season changes, it can move somewhere new."

### Site lines to retire or check

- **Retired 2026-12-04 (owner: too aggressive):** "Built on wheels. Not on the land."

Listed only; the site is not edited from here. Quoted from the committed `dev` version (commit 34f7cf1, 2 Dec 2026). A review pass was changing the site the same day: X1, X2 and X5 are already gone from its uncommitted working copy. Retire them for good once that pass is committed. **Update 2 Dec 2026:** X1, X2 and X5 are gone from the committed site (commit 6538353); X3 and X4 remain (re-read after commit b627bb2).

| # | Line (verbatim) | File | Rule it breaks | Action |
|---|---|---|---|---|
| X1 | "That lets us place a cabin where a building could not go, and move it when a better site comes up." | `Sthenara_FE/src/app/the-cabin/page.tsx` | 03 §9 conflict 6: use the owner's plain fact ("towed between sites") until decision 9; "where a building could not go" is the PROPOSED 04 §3 wording, unsourced, and can read as a permit or engineering claim (§6 rule 8) | Retire; G6 already says what is sourced. **Retired** (commit 6538353, 2 Dec 2026) |
| X2 | "That lets us place a cabin where a building could not go, and move it when a better site appears." | `Sthenara_FE/src/app/about/page.tsx` | Same as X1; also §4 "one fact, one wording" (X1 and X2 word the same fact two ways) | Retire. **Retired** (commit 6538353, 2 Dec 2026) |
| X3 | "Every site lists its drive time from Manila first, so you can plan the trip." | `Sthenara_FE/src/app/locations/page.tsx` | §6 rule 1: Manila as the departure city is not confirmed (03 six-line 1A "[TO CONFIRM: Metro Manila or another]"; README item 2). The "From Manila" filter and the "drive time from Manila" slots make the same assumption | Owner call: keep if Manila is confirmed, else reword to "[city]". Still on the committed site; the sample values ("about 2 hours from Manila") lean on the same assumption |
| X4 | "The cabin itself comes from a specialist cabin maker we work with." | `Sthenara_FE/src/components/about/WhatWeDo.tsx` | 04 §3 gives this wording for when a guest asks; the site states it unprompted. Wording still owner to approve (03 §9 conflict 7) | Owner call. Still on the committed site |
| X5 | "e.g. +63 917 123 4567" (form placeholder) | `Sthenara_FE/src/components/book/EnquiryForm.tsx` | §4.2 format is right, but the digits could be a real subscriber's number; the group form uses "e.g. +63 917 000 0000" for the same field | Use one clearly fictional number. **Done**: both forms say "e.g. +63 917 000 0000" (commit 6538353) |

### Reference examples of patterns (OTHER BRANDS' LINES: never reuse, never paraphrase closely, never print the brand name)

| Pattern Sthenara may follow | Benchmark line (verbatim) | URL / source |
|---|---|---|
| Drive time as the first words of a site blurb | "Just 90 minutes from Chicago, explore canyons and waterfalls at nearby state parks, paddle at Heritage Harbor, then relax beneath the stars at your cabin." | https://www.postcardcabins.com/greatlakes/ [RES-PC] |
| Calm, plain arrival promise | "There's no front desk at Postcard Cabins™. All key details—including your cabin access code—will be sent via SMS, so it's essential to provide your mobile number when booking." | https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi [RES-PC] |
| Stating a limit honestly | "In cold weather, hot water may be limited to 5-minute showers with a 30-minute recharge time." | https://www.marriott.com/brands/outdoor-collection/faqs.mi [RES-PC] |
| Saying what is not there | "There is no restaurant or café on site, so we recommend bringing your own food" | https://www.marriott.com/brands/outdoor-collection/faqs.mi [RES-PC] |
| Turning bad weather into a plan | "We provide reading material and a deck of cards, and we recommend bringing board games, puzzles, a journal or other books to enjoy a cozy day inside." | https://www.marriott.com/brands/outdoor-collection/faqs.mi [RES-PC] |
| One-word "what's included" labels | "Queen bed", "Dog friendly", "Campfire", "Kitchenette" | https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi [RES-PC] |
| Fee in the same block as the offer | "Add your pup to your reservation ($50 cleaning fee applies)" | https://www.marriott.com/brands/outdoor-collection/postcard-cabins.mi [RES-PC] |
| Offer terms stated plainly | "Book by December 15, 2026, for stays through January 30, 2027." | https://www.postcardcabins.com/greatlakes/ [RES-PC] |
| Benefits in two words | "Sleep Well, Eat Well, Move Well" | Westin (marriott.com/brands/westin.mi) [RANK #7; owner's reading, not verified] |
| Short header button | "BOOK NOW" (desktop), "BOOK" (phone header) | https://www.trailborn.com [RES-TB; checked 1 Dec 2026] |
| Local: signal honesty by network | "There's no Wi-Fi, but Globe and Smart signals are strong." | https://www.airbnb.com/h/beige-cabin-hillside [RES-MKT] |
| Local: what not to expect, and the backup | "Please do not expect a fast cellular signal, hot water, strong water supply and continous electricity. (Though we do have a generator and deep well water source always on standby.)" | https://www.airbnb.com/rooms/33087699 [RES-MKT] |
| Local: priced pick-up | "From Martessem (public transport drop-off): ₱700 one way / ₱1,400 round trip" | https://www.airbnb.com/h/beige-cabin-hillside [RES-MKT] |
| Local: weather rebooking | reservations "may be rebooked without penalty subject to date availability" | https://www.cieloaltoplacerizal.org/terms [RES-MKT] |
| Local: rate card fields | "Base Capacity", "Max Extra Guests", "Breakfast Included", "Air Conditioning Upgrade" | https://www.cieloaltoplacerizal.org/rooms/regular-cabin [RES-MKT] |

Benchmark lines that show what **not** to do: "Within reach of Pittsburgh" (vague drive time, https://www.postcardcabins.com/hiddentrails/); "About a hour from Austin" (typo, https://www.postcardcabins.com/lonestar/); "Keep Extraordinary" and "Inquire & Explore" (vague labels, https://www.trailborn.com/) [RES-PC; RES-TB]. Local: "Private CR" on one page and "Shared comfort room" on another (https://www.cieloaltoplacerizal.org/); "Full payment or the required deposit must be verified before check-in" with no amount (https://www.cieloaltoplacerizal.org/terms); "Reservation fees are non-refundable" with no amount (https://dibellacabin.com/terms-condition/) [RES-MKT].

## 8. Never print

Named here so Claude knows what to avoid. Never in public copy, alt text, file names, hashtags or metadata.

| Name / phrase | Reason |
|---|---|
| Postcard Cabins, Getaway, Marriott, Marriott Bonvoy, Outdoor Collection, Trailborn | Benchmark brands [brief] |
| Ritz-Carlton, Ritz-Carlton Reserve, Design Hotels, citizenM, W Hotels, Westin, Tribute Portfolio, St. Regis, Marriott Vacation Clubs, EDITION, JW Marriott, The Luxury Collection, Autograph Collection, Lefay | Benchmarked brands [brief; RANK] |
| AutoCamp, Under Canvas, Huttopia, Slow Cabins, Unplugged, CABN, Unyoked | Benchmarked cabin brands [brief] |
| Cielo Alto Place, Di Bella Cabin, Domescape, Hillside Cabins Tanay, Cabin Dreams (Black Cabin, Blue Cabin), Triangle Palms Siargao, Cayo Coco Island Glamping | Philippine competitors in `market.md` [brief; RES-MKT] |
| The Ledge Baguio, Nacpan Beach Glamping, Ten Cents to Heaven, Kings Landing, Mountain Lake Resort Caliraya | Philippine operators named in `market.md` (looked at, not scored) [RES-MKT] |
| The cabin supplier (not named so far) | No agreement on file; never named [OWNER A7; SYS §3] |
| Any benchmark or local line in §7 or §3, in full or close paraphrase | Other brands' copy |
| "Outpost" as a name for a Sthenara site | Benchmark brand's own term [RES-PC] |

Booking and payment platforms (Airbnb, GCash, Viber, Messenger, Google Maps, Waze) and phone networks (Globe, Smart) are not competitors; name them only where Sthenara actually uses them, never as "partners" (§6 rule 5).

## 9. Voice interview: open items for the owner

From the brand-brain interview prompts, section B (no written copy yet). Ask in one batch. The proposed default is what this file assumes until the owner answers.

| # | Question | Proposed default in this file | Status |
|---|---|---|---|
| Q1 | Describe your brand as if it were a person: three adjectives. | Plain, warm, quietly premium (§1) | Open |
| Q2 | Paste 2–3 pieces of writing you like the sound of. Any brand counts. | Benchmark patterns in §7 (pattern only) | Open |
| Q3 | Three words or phrases you'd happily use, and three you'd never be caught saying. | Use: stay, site, about [X] hours from. Never: luxury, eco-friendly, official partner (§2.3, §3) | Open |
| Q4 | Formal or casual? Short or flowing? Humour: none, dry or playful? | Casual-calm, short, humour light and rare (§1) | Open |
| Q5 | British or American spelling? Emojis or hashtags? | American (local sites lean American, §4); no emoji on the website; up to 3 hashtags on social (§4) | Open |
| Q6 | Anything you must never claim (legal, medical, pricing)? | §3 and §6 | Open |

## 10. Source conflicts and open decisions

| # | Topic | Source A says | Source B says | Status |
|---|---|---|---|---|
| 1 | Main booking button wording | Owner: "one main booking button, always in the same place"; owner read the outdoor benchmark's button as "Book" [RANK #4, #6] | Checked: it reads "BOOK NOW" on desktop and "BOOK" on phone (https://www.trailborn.com/) [RES-TB]; local "Book Your Escape", "Book now" [RES-MKT]. The reference brand's own page has no header Book button [RES-PC] | PROPOSED: "Book" in the header everywhere, phone included; "Book" vs "Book now" is **owner call** |
| 2 | Actions per site card | Owner: "one action" [RANK] | Benchmark regional cards carry two ("Book Now" + "Explore…") [RES-PC] | PROPOSED: one action ("See [site name]") |
| 3 | What "Book" opens | — | Booking method not decided [SYS §7 #6] | **Settled for the website 2026-12-02** [SPEC]: an enquiry form, then a summary, then a hand-off to Messenger, Viber or email. Payment and any engine later: **owner call** |
| 4 | Enquiry channels (Messenger, phone/Viber, WhatsApp, email) | Local norm: phone, Viber and Messenger [RES-MKT] | Sthenara channels not decided [SYS §7 #6] | **Settled 2026-12-02** for the website hand-off: Messenger, Viber, email [SPEC]; the site also shows a Call link. Contact details still open (README item 16). WhatsApp not used |
| 5 | Payment words and terms (GCash, bank transfer, "deposit" vs "reservation fee", rebooking days, weather trigger, cancellation ladder) | Local words found [RES-MKT, §4.1] | No Sthenara terms; local sites give no amounts [RES-MKT, gap #2] | Words PROPOSED; every term **owner call** |
| 6 | Spelling, peso, time and unit formats | Proposed here | Local sites: ₱ with comma, 12-hour PM, "Noon", metric, US "inquire" and date order [RES-MKT] | PROPOSED, local evidence agrees; spelling still **owner call** |
| 7 | Taglish on social and Messenger | Proposed: allowed if the guest writes in Taglish | Local websites are English; Facebook and Instagram not read [RES-MKT] | **Owner call**, **[TO CONFIRM]** |
| 8 | "CR" and "pax" on the website | Local sites use them [RES-MKT] | Proposed "private/shared bathroom" and "guests" (§2.3) | **Owner call** |
| 9 | Cabin name "the Sthenara cabin" | [SYS §3] PROPOSED | — | **Owner call** |
| 10 | Brand name meaning (could shape the voice) | "Sthenara" | Origin not given [SYS §7 #11] | Open |
| 11 | Main guest (decides register: families, couples, barkada groups, remote workers) | Not decided [OWNER A4] | Local operators sell both couples' rates "for 2" and group packages "8–10" to "16–20 persons" [RES-MKT] | Open; revisit §1 and §5 when decided |
| 12 | "To confirm" slots on the site (added 2026-12-02) | §6 rule 1: placeholders never go live | Owner decision 2 Dec 2026: visible "To confirm" slots on the draft site [SPEC] | No conflict while the site is not deployed. Before launch: fill or hide every slot (README item 21). Later on 2 Dec the slots became **Sample** values (rule 12); same rule: replace every sample before launch (README item 22) |
| 13 | Site button labels vs §2.2 (added 2026-12-02) | §2.2: hero "See the sites", site card "See [site name]", date button "Check dates", chat "Ask on Messenger", phone "Call or Viber" | [SITE]: hero "Book", card "See the site" (name not set), form "Continue", hand-off "Send on Messenger" / "Send on Viber" / "Send by email", header "Call" | PROPOSED both ways; **owner call**. One label per action, whichever is chosen |
