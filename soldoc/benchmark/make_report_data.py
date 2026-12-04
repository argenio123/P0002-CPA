"""Build report-data.json for the Sthenara benchmark from the research notes.

    python -I make_report_data.py            (run from soldoc/benchmark/)

Scores and information-matrix values are read from research/<key>.md, so the
report always matches the notes. The written analysis below cites those notes.
A site is scored only if its notes hold all 16 numeric scores.
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
RES = HERE / "research"

DIMS = [
    ("First screen", "what the visitor sees and understands in the first screen"),
    ("Booking entry", "the main book button (label, place, does it stay visible) and the date/guest search"),
    ("Form labels", "every field labelled above the box, placeholders vs labels, error text"),
    ("Navigation", "top menu: number of items and how plain the words are"),
    ("Labels and microcopy", "button wording, card labels, benefit labels, vagueness"),
    ("Place cards", "location, name, one sentence, one action; grouping by region or trip type"),
    ("Cabin and room pages", "photos, size, beds, amenities, one page per unit type"),
    ("Rates and offers", "'from' prices before the booking step, offers with plain terms"),
    ("Location and getting there", "map, area, drive time, directions, last mile"),
    ("Experiences and dining", "food, activities and what to do there"),
    ("Trust and proof", "reviews, ratings, press, guarantees"),
    ("Policies", "check-in/out, cancellation, pets, fees, findable before booking"),
    ("Groups and events", "barkada, family, weddings, meetings, enquiry path"),
    ("Visual design", "type, imagery, white space, polish"),
    ("Mobile", "phone layout, phone header, sticky book button"),
    ("Brand story", "a clear reason to choose this brand"),
]
N = len(DIMS)

# key -> (display name, url, note on how it was read)
SITES = {
    "postcard-cabins": ("Postcard Cabins", "marriott.com/brands/outdoor-collection/postcard-cabins.mi", "Reference. Brand pages live; outpost pages, booking and offers blocked."),
    "unplugged": ("Unplugged", "unplugged.rest", "Live, desktop and phone screenshots."),
    "unyoked": ("Unyoked", "unyoked.co", "Live, desktop and phone screenshots."),
    "huttopia": ("Huttopia", "europe.huttopia.com/en", "Live, real browser; Americas home spot-checked."),
    "cabn": ("CABN", "cabn.life", "Live, desktop and phone screenshots."),
    "under-canvas": ("Under Canvas", "undercanvas.com", "Live, real browser."),
    "trailborn": ("Trailborn", "trailborn.com", "Live, screenshots, booking engine to room list."),
    "ritz-carlton": ("The Ritz-Carlton", "ritzcarlton.com", "Live browser, 30 screenshots."),
    "ritz-carlton-reserve": ("Ritz-Carlton Reserve", "ritzcarlton.com/en/reserve", "Live browser, lighter read."),
    "w-hotels": ("W Hotels", "whotels.com", "Live; hotel pages from archive copies."),
    "westin": ("Westin", "marriott.com/brands/westin.mi", "Live; hotel overview pages blocked."),
    "citizenm": ("citizenM", "marriott.com/brands/citizenm.mi", "Live; own site closed Dec 2025."),
    "tribute-portfolio": ("Tribute Portfolio", "tribute-portfolio.marriott.com", "Live; fonts and images failed in render."),
    "st-regis": ("St. Regis", "st-regis.marriott.com", "Live; hotel pages blocked."),
    "marriott-vacation-clubs": ("Marriott Vacation Clubs", "themarriottvacationclubs.marriott.com", "Live text; screenshots blocked."),
    "edition": ("EDITION", "editionhotels.com", ""),
    "jw-marriott": ("JW Marriott", "jw-marriott.marriott.com", ""),
    "luxury-collection": ("The Luxury Collection", "the-luxury-collection.marriott.com", ""),
    "autograph-collection": ("Autograph Collection", "autograph-hotels.marriott.com", ""),
}

ROWS = [
    "Book button in the desktop header", "Book button stays visible on scroll", "Book button in the phone header",
    "Call button in the phone header", "Search: destination field", "Search: dates field", "Search: guests field",
    "Field labels above the box (not placeholder only)", "Top menu of 6 items or fewer", "Menu labels are plain words",
    "Browse by trip type or theme", "Places grouped by region", "Location label on cards or headlines",
    "Cards: location, name, sentence, action", "Slideshow shows position (1 / 9)", "Photos per room or cabin type",
    "Room or cabin size (sqm / sq ft)", "Beds and guest count per unit", "'From' price before the booking step",
    "Offers page with plain terms", "Map or address on the place page", "Airport or transport directions",
    "Dining with menus or hours", "Spa or wellness page", "Guest reviews or rating shown", "Check-in and check-out times",
    "Cancellation policy before booking", "Weddings or meetings enquiry form", "Brand story or history page",
    "Language or currency switch", "Map or list of all locations", "Cabin spec: bed, bath, kitchen, cooling, power, water",
    "Exact location shown before booking", "Arrival or self check-in explained", "Pet policy on the place or booking page",
    "Gift cards", "'What to bring' list", "Drive time from a city on location cards",
]

MATRIX_COLS = ["postcard-cabins", "unplugged", "unyoked", "huttopia", "cabn", "under-canvas", "trailborn",
               "ritz-carlton", "w-hotels", "westin", "design-hotels"]

# Philippine operators: values copied from research/market.md "Information matrix" (P and n/a -> null).
PH_MATRIX = {
    "Cielo Alto (PH)": [2, 2, 0, None, None, None, None, None, 2, 2, None, None, None, None, None, 2, 0, 2, 2, None,
                        2, 1, 1, None, 0, 2, 1, None, None, None, None, 1, 2, 0, 1, None, None, 0],
    "Di Bella (PH)": [1, 1, None, None, None, 2, 2, 1, 2, 2, None, None, None, None, None, 1, 0, 1, 2, None,
                      1, 0, None, None, 0, 2, 1, 1, None, None, None, 1, 1, None, 2, None, None, 0],
}


def parse(path):
    text = path.read_text(encoding="utf-8")
    scores = re.findall(r"^###\s?\d+\.[^:\n]*:\s*score\s*([^/\s]+)", text, re.M)
    m = re.search(r"^## Information matrix\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    matrix = {}
    if m:
        for line in m.group(1).splitlines():
            mm = re.match(r"^\**(\d+)\b.*?:\s*\**\s*(2|1|0|null|n/a)\b", line.strip())
            if mm and int(mm.group(1)) not in matrix:
                v = mm.group(2)
                matrix[int(mm.group(1))] = None if v in ("null", "n/a") else int(v)
    return scores, matrix


parsed = {p.stem: parse(p) for p in RES.glob("*.md") if not p.name.startswith("_")}


def full_scores(key):
    sc = parsed.get(key, ([], {}))[0]
    if len(sc) != N:
        return None
    try:
        return [int(s) for s in sc]
    except ValueError:
        return None


sites = [{"k": "sthenara", "name": "Sthenara", "url": "not built yet", "scores": [1] * N}]
unscored = []
for key, (name, url, _) in SITES.items():
    sc = full_scores(key)
    if sc:
        sites.append({"k": key, "name": name, "url": url, "scores": sc})
    elif (RES / f"{key}.md").exists():
        unscored.append(name)
scored_keys = {s["k"] for s in sites}

# ---------- information matrix ----------
col_names = ["Sthenara"] + [SITES.get(k, ("Design Hotels",))[0] for k in MATRIX_COLS] + list(PH_MATRIX)
info_rows = []
for i, row in enumerate(ROWS, start=1):
    vals = [0]  # Sthenara: no site exists, so every fact is missing.
    for k in MATRIX_COLS:
        vals.append(parsed.get(k, ([], {}))[1].get(i))
    for arr in PH_MATRIX.values():
        vals.append(arr[i - 1])
    info_rows.append([f"{i}. {row}", vals])

# ---------- SEO rows ----------
seo_rows = [{"site": "Sthenara", "status": "no site", "description": "-", "canonical": "-", "share_image": "-",
             "h1": "-", "structured_data": "-", "sitemap": "-"}]
for r in json.loads((RES / "seo.json").read_text(encoding="utf-8")):
    seo_rows.append({k: str(r.get(k, "")) for k in ("site", "status", "description", "canonical", "share_image",
                                                    "h1", "structured_data", "sitemap")})

C = "<code>{}</code>".format

improve = [
    {"d": 0, "target": 8,
     "now": "There is no site. Postcard Cabins opens on a real cabin with its trailer wheels visible and says what it is in six words; Unyoked gives the first screen one job: a headline, a promise with the distance, and one search button.",
     "acts": [
         "Home first screen: one photo of a real Sthenara cabin on its site, a headline that names the stay, one line with the drive time from Manila (once the first site is chosen), and one \"Book\" button. Nothing else above the fold.",
         "Do not open on gift vouchers or a promotion. CABN's first screen sells December vouchers instead of the stay (<a href=\"https://cabn.life/\">cabn.life</a>).",
         "Under the photo, a three-item row answering the first questions: where (area + drive time), what (the cabin, sleeps N), from what price per night.",
         "Build it in " + C("Sthenara_FE") + " as the home route; the first-screen copy comes from " + C("soldoc/brand/brand-brain/02-voice-rules.md") + ".",
     ],
     "ref": "Unyoked 8 (unyoked.co), Unplugged 8, Postcard Cabins 7 (hero)"},
    {"d": 1, "target": 9,
     "now": "There is no booking path. Only 4 of the 14 hotel and cabin sites read keep one book button in the header on both desktop and phone. Westin, Tribute, St. Regis, citizenM and Postcard Cabins have no header book button at all.",
     "acts": [
         "One button label everywhere: \"Book\". Ritz-Carlton switches between \"Reserve Now\", \"Reservations\" and \"RESERVE\"; Unyoked mixes \"REQUEST FROM\", \"Reserve Now\" and \"Instant Book\". Pick one word and never vary it.",
         "Desktop: \"Book\" in the header, sticky on scroll. Phone: a four-cell sticky header, [Menu] [Call] [Logo] [Book], as on <a href=\"https://www.trailborn.com/\">trailborn.com</a>.",
         "On each location page, a sticky bar with the site name, \"View map\", phone and \"Book\"; on phones it becomes a full-width bottom bar (Ritz-Carlton hotel overview pages).",
         "\"Book\" opens a panel with the location already chosen, then dates and guests. Under Canvas does not pre-select the camp you are on; beat it.",
         "Owner decision first: what \"Book\" opens (own booking engine, Airbnb, or a Messenger enquiry). See decisions.",
     ],
     "ref": "Trailborn 7, The Ritz-Carlton 8, W Hotels 8, Unyoked 8"},
    {"d": 2, "target": 8,
     "now": "No forms exist. Placeholder-only search boxes are common in the set: Design Hotels, Unyoked, Unplugged and Huttopia's booking engine.",
     "acts": [
         "Every field gets a visible label above the box, in small caps: \"LOCATION\", \"DATES (2 NIGHTS)\", \"GUESTS\". The night count sits inside the label, as on Ritz-Carlton's booking panel.",
         "Use placeholder text only for an example (\"e.g. 2 adults\"), never as the label.",
         "Write error messages in plain words next to the field (\"Pick a check-out date after check-in\").",
         "The groups enquiry form asks only what is needed to quote: dates, headcount, contact. Ritz-Carlton's wedding form demands \"Company/Association*\" and a full postal address.",
     ],
     "ref": "The Ritz-Carlton 8, Westin 7, W Hotels 7"},
    {"d": 3, "target": 8,
     "now": "No menu exists. The plainest menus in the set have 3-5 items: Marriott Vacation Clubs \"Destinations / Ownership / Offers\"; Postcard Cabins 4 items. Vague labels to avoid: Trailborn \"Keep Extraordinary\", St. Regis \"Culture\" and \"Iconic Gatherings\".",
     "acts": [
         "Top menu of at most five plain words. PROPOSED for launch with one site: \"The cabin\", \"Location\", \"Before you go\", \"Groups\", plus the \"Book\" button. Add \"Locations\" when there is more than one site.",
         "No slogan as a menu label. If a page needs a brand name (a programme, a ritual), put the plain word first.",
         "Footer: contact (phone, Viber, Messenger), policies, FAQ, landowners page if the owner chooses that model.",
     ],
     "ref": "Marriott Vacation Clubs 7, Westin 8, Tribute Portfolio 8"},
    {"d": 4, "target": 8,
     "now": "No copy exists. The voice rules in the brand brain are all PROPOSED. Strong patterns in the set: Westin's two-word benefits (\"Sleep Well\", \"Eat Well\", \"Move Well\"); Under Canvas's \"SLEEPS / BATHROOM / GREAT FOR\".",
     "acts": [
         "A three-fact row on every cabin block: \"Sleeps\", \"Bathroom\", \"Good for\" (Under Canvas tent accordions).",
         "Short benefit labels for the stay, two or three words each, with one sentence under each (Westin brand page).",
         "Name the hidden-location rule in one sentence wherever a map appears: Unplugged's \"The map shows the general area, not the exact spot. We'll send you the cabin's location after you book.\"",
         "Keep one name for each thing: the same count of cabins and sites on every page. Unplugged says \"over 50 locations\", \"60+ cabins\" and \"40 beautiful cabins\"; Under Canvas says 14, 15 and 18 locations.",
     ],
     "ref": "Westin 7, Unplugged 8, Unyoked 7"},
    {"d": 5, "target": 8,
     "now": "No cards exist. The best cabin cards put the drive time on the card: Unplugged \"1hr from London\"; Huttopia \"3H30 FROM NEW YORK\"; CABN's stat line \"4 x CABNs | From $315 | Sleeps 2 - 4\".",
     "acts": [
         "Location card order: area label (e.g. the province) → site name → drive time from Manila → one sentence → \"See the site\". Owner to supply names and drive times.",
         "Add a stat line under the name: \"N cabins | From ₱X | Sleeps 2-4\" (CABN location overview).",
         "When there are several sites, browse by departure city (\"From Manila\", \"From Cebu\"), as Unyoked's \"Escape From\" and Postcard Cabins' city list do.",
         "Never truncate card tags; Unplugged cuts \"Easy by train and ta…\".",
     ],
     "ref": "Unplugged 7, Unyoked 8, Huttopia 8, CABN 7"},
    {"d": 6, "target": 9,
     "now": "No cabin page. Huttopia is the standard: one cabin page reused at every site, with \"Up to 6 people - 50 m²\", exact bed sizes, inventory, floor plan and virtual tour. No Philippine operator read shows a cabin size.",
     "acts": [
         "One \"The cabin\" page for the standard Sthenara cabin, linked from every location with that location pre-selected (Huttopia " + C("?sites[0]=872") + " pattern).",
         "Lead with the facts in one line: guests, floor area in sqm, bed sizes. Then labelled interior photos (bed, bathroom, kitchen) as on <a href=\"https://unplugged.rest/about-the-cabins\">unplugged.rest/about-the-cabins</a>.",
         "A full spec block: bed, bath, kitchen, aircon or fan, power, water, Wi-Fi and phone signal. No Philippine competitor lists all of these together (market.md gap 4).",
         "An honest-limits block, the way Under Canvas and CABN do it: what the cabin does not have and what backs it up.",
         "Needs the cabin spec from the owner (supplier data). Never print the supplier's name.",
     ],
     "ref": "Huttopia 9, Under Canvas 7, Unyoked 7, Unplugged 7"},
    {"d": 7, "target": 8,
     "now": "No rates shown anywhere. Most of the set hides price until the booking engine: Postcard Cabins, Ritz-Carlton, Trailborn and Under Canvas show no 'from' price. Local own-site rivals do show one (Cielo Alto \"₱5,000/ night\").",
     "acts": [
         "Show \"From ₱X per night for 2\" on every location card and the cabin page, with the extra-guest fee per head, the way Philippine guests expect (market.md norms).",
         "Weekday and weekend/holiday rates stated, if they differ.",
         "Search results show real dated slots with a total price, as on <a href=\"https://unplugged.rest/cabins\">unplugged.rest/cabins</a> (\"1st - 4th Dec … £465 / Book these dates\").",
         "Any fee stated with its amount. Postcard Cabins describes a daily Destination Fee but never prices it.",
         "Rates are an owner decision; until then the pages carry no number.",
     ],
     "ref": "Huttopia 7, CABN 7, Unplugged 7"},
    {"d": 8, "target": 9,
     "now": "No location page. No Philippine competitor gives a drive time from Manila. Best patterns: Huttopia's getting-there page per site; Unplugged's \"Getting to [cabin]\" block; Hillside Cabins Tanay's priced pick-up from the public transport drop-off.",
     "acts": [
         "Each location page has a fact strip under the hero: area, number of cabins, drive time from Manila, weather (CABN location pages).",
         "Approximate-area map before booking, exact pin after, said in one sentence (Unyoked, Unplugged). This suits cabins that can move.",
         "A \"Getting there\" block: by car with drive time, last-mile road condition, parking distance, public transport drop-off and any pick-up price.",
         "State clearly that a cabin may move and how guests are told (CABN hides this in its cancellation FAQ; put it in the booking terms and on the location page).",
     ],
     "ref": "Huttopia 9, Unplugged 8, Under Canvas 7, Unyoked 7"},
    {"d": 9, "target": 7,
     "now": "Nothing on food or activities. Postcard Cabins sells fire pits and kitchenettes; Philippine guests look for a cook-your-own setup, grills and breakfast for base guests (market.md expectations 2 and 10).",
     "acts": [
         "On the location page: what to do within 30 minutes, with honest distances.",
         "On the cabin page: what the guest can cook with (stove, grill, utensils) and whether breakfast is included.",
         "A packing list page by traveller type (Postcard Cabins) adapted to the Philippines: insect repellent, rain gear in the wet season, power bank.",
     ],
     "ref": "Trailborn 8, The Ritz-Carlton 8, Huttopia 7"},
    {"d": 10, "target": 7,
     "now": "No proof exists and none may be claimed. In the Philippines, reviews live only on Airbnb (Domescape 4.81 from 290 reviews); neither local own-site operator shows any.",
     "acts": [
         "Collect reviews from the first guests and show them on Sthenara's own site with date and first name, once real ones exist. This fills market gap 1.",
         "If Airbnb is used, show the Airbnb rating with a link, stated exactly. Never round it up.",
         "Until then, show nothing in this slot. No placeholder quotes, no \"loved by guests\".",
     ],
     "ref": "Unplugged 8, Huttopia 4 (no reviews), Unyoked 6"},
    {"d": 11, "target": 9,
     "now": "No policies. No peso-priced site states a deposit amount or a refund schedule (market.md gap 2). Trailborn and CABN publish exact times, fees and windows.",
     "acts": [
         "One \"Before you go\" page: check-in and check-out times, deposit amount and how to pay (GCash, bank transfer), cancellation and rebooking windows, weather rebooking, pets, extra guests.",
         "Show the short version next to the booking button: deposit, rebooking window, weather rule.",
         "Give each rate type one name and one sentence of rules if there are flexible and prepaid rates (Huttopia's Zen / Classic / No Flex).",
         "All terms are owner decisions. Draft them only after the owner answers.",
     ],
     "ref": "Trailborn 8, CABN 8, Huttopia 8, Unplugged 8"},
    {"d": 12, "target": 7,
     "now": "No groups path. Philippine guests book by barkada and family headcount (Di Bella packages \"8–10 / 11–15 / 16–20 persons\"). Under Canvas states group rules in numbers.",
     "acts": [
         "A \"Groups\" page: how many cabins per site, how many guests in total, minimum nights, and one short enquiry form (dates, headcount, contact, Messenger or Viber).",
         "If buyouts are possible, say so with the numbers (Under Canvas: 10-tent minimum, 2-night minimum).",
     ],
     "ref": "Under Canvas 8, Trailborn 7"},
    {"d": 13, "target": 8,
     "now": "No design exists. A PROPOSED kit is in the brand brain: Lagoon " + C("#0F5C63") + " for the Book button, Basalt " + C("#1C2B30") + " text on Shell " + C("#F7F6F2") + ", Newsreader and Figtree.",
     "acts": [
         "Use the accent colour only for booking, as Trailborn reserves its peach for \"Book Now\".",
         "Serif headings with a plain sans for interface text (Ritz-Carlton, Trailborn).",
         "Real photos of the real cabin on its site; label concept images as such until real photos exist.",
         "Approve or change the kit first: " + C("soldoc/brand/brand-brain/01-brand-kit.md") + ".",
     ],
     "ref": "The Ritz-Carlton 9, Ritz-Carlton Reserve 9, Trailborn 8"},
    {"d": 14, "target": 9,
     "now": "No phone layout. Weak spots in the set: Huttopia's phone header and Book scroll away; Unplugged overflowed sideways (511px of content in a 390px screen); Cielo Alto hides its book button on phones.",
     "acts": [
         "Design phone first. The sticky four-cell header [Menu] [Call] [Logo] [Book] on every page (Trailborn).",
         "A full-width bottom booking bar on location and cabin pages (Ritz-Carlton hotel pages on phone).",
         "Test every page at 390px wide before launch: no sideways scroll, tap targets at least 44px.",
         "Call can be \"Messenger\" or \"Viber\" if that is how the owner wants enquiries. Owner decision.",
     ],
     "ref": "Trailborn 8, Unyoked 8"},
    {"d": 15, "target": 7,
     "now": "No story yet. The owner has not given the name's meaning or origin. Postcard Cabins tells no brand history; St. Regis uses a dated timeline (1830 to Today).",
     "acts": [
         "One short \"About\" page: who runs Sthenara, why towable cabins, and what the name means, once the owner gives it.",
         "Say what Sthenara does itself (chooses sites, places cabins, looks after guests) and that the cabin is made by a specialist maker. Never name the supplier.",
     ],
     "ref": "St. Regis 8, Unyoked 8, Unplugged 8"},
]

pages = {
    "intro": "Sthenara has no site yet, so every page below is new. Tier 1 is what a first site needs to take bookings. Each page names the competitor page to copy.",
    "items": [
        {"tier": 1, "name": "Home", "path": "/", "why": "Answers what, where, how much and how to book in one screen.",
         "has": ["Real cabin photo, one headline, drive time, one Book button", "Where / what / from-price row", "Short 'how a stay works' in 3 steps"],
         "refs": "Unyoked unyoked.co, Postcard Cabins brand page"},
        {"tier": 1, "name": "The cabin", "path": "/the-cabin", "why": "One page for the standard cabin, reused by every site.",
         "has": ["Guests, sqm, bed sizes in one line", "Labelled interior photos and floor plan", "Full spec and honest limits", "From price per night for 2, extra guest fee"],
         "refs": "Huttopia /hebergement/cabane-camping, Unplugged /about-the-cabins"},
        {"tier": 1, "name": "Location page (one per site)", "path": "/locations/<site>", "why": "Drive time and getting there are the gap no Philippine rival fills.",
         "has": ["Fact strip: area, cabins, drive time, weather", "Approximate-area map, exact pin after booking", "Getting there and last mile", "Sticky bar: name, map, call, Book"],
         "refs": "CABN /location/cabn-hahndorf, Unplugged /cabins/barclay, Huttopia itinerary pages"},
        {"tier": 1, "name": "Book", "path": "/book", "why": "The only path to revenue; must work on a phone.",
         "has": ["Location pre-selected, dates, guests, labels above fields", "Total price before payment", "Deposit and rebooking terms beside the button"],
         "refs": "Ritz-Carlton hotel booking panel, Unplugged /cabins results"},
        {"tier": 1, "name": "Before you go", "path": "/before-you-go", "why": "Policies, arrival and packing in one place; no local rival has this.",
         "has": ["Check-in/out, deposit, cancellation, weather rebooking, pets", "Arrival in 3 steps", "Packing list", "Honest-limits FAQ"],
         "refs": "Postcard Cabins /outdoor-collection/faqs.mi, Trailborn /jackson-hole/faq, Under Canvas /frequently-asked-questions"},
        {"tier": 2, "name": "Groups", "path": "/groups", "why": "Barkada and family trips are how Philippine cabins are booked.",
         "has": ["Headcount packages", "Buyout rules in numbers", "Short enquiry form"],
         "refs": "Under Canvas /events/weddings-events-camps, Di Bella /our-cabins"},
        {"tier": 2, "name": "About", "path": "/about", "why": "A reason to choose Sthenara over a single-site cabin.",
         "has": ["Who runs it", "Why towable cabins", "What the name means"],
         "refs": "Unyoked unyoked.co, St. Regis history page"},
        {"tier": 2, "name": "Locations (when more than one site)", "path": "/locations", "why": "Browse by departure city once there are several sites.",
         "has": ["Cards: area, name, drive time, sentence, action", "Map that clusters sites", "'From Manila' style filters"],
         "refs": "Unyoked bookings.unyoked.co/au/sydney, Postcard Cabins locations.mi"},
        {"tier": 3, "name": "Host a Sthenara cabin", "path": "/host", "why": "Only if the owner chooses the landowner model: CABN and Unplugged find sites this way.",
         "has": ["What Sthenara supplies and handles", "Site criteria", "Structured form with access and photos"],
         "refs": "CABN /host-a-cabn, Unplugged /got-land"},
        {"tier": 3, "name": "Gift a stay", "path": "/gift", "why": "Gifting is common in the set, but not the first need.",
         "has": ["Fixed-value or one-night gift", "Plain terms and expiry"],
         "refs": "Unyoked /gift, CABN /gift"},
    ],
}

fixes = [
    {"priority": "High", "problem": "Book button label changes between pages (seen: Ritz-Carlton \"Reserve Now\" / \"Reservations\" / \"RESERVE\"; Unyoked \"REQUEST FROM\" / \"Reserve Now\" / \"Instant Book\").", "where": "every page, header and cards", "fix": "One word, \"Book\", everywhere. Add a check to the site's review list."},
    {"priority": "High", "problem": "No price before the booking step (Postcard Cabins, Ritz-Carlton, Trailborn, Under Canvas).", "where": "/, /the-cabin, /locations/<site>", "fix": "Show \"From ₱X per night for 2\" with the extra-guest fee, once the owner sets rates."},
    {"priority": "High", "problem": "Book button missing or hidden on phones (Cielo Alto hides it; Huttopia's scrolls away; Ritz-Carlton phone home has none).", "where": "phone header, all pages", "fix": "Sticky [Menu] [Call] [Logo] [Book] header and a bottom bar on location pages."},
    {"priority": "High", "problem": "Deposit amount and refund terms not stated (Cielo Alto, Di Bella).", "where": "/before-you-go, /book", "fix": "State the deposit in pesos, the rebooking window and the weather rule beside the button."},
    {"priority": "Medium", "problem": "The same fact told differently on different pages (Under Canvas 14/15/18 locations; CABN pet fee $50 vs $40; Unyoked review count shown two ways).", "where": "site-wide copy", "fix": "Keep each number in one place in the site's data and render it everywhere from there."},
    {"priority": "Medium", "problem": "That a cabin can move is buried in a cancellation answer (CABN).", "where": "/locations/<site>, booking terms", "fix": "Say it plainly on the location page and in the terms, with how guests are told."},
    {"priority": "Medium", "problem": "Placeholder-only search fields (Design Hotels, Unyoked, Unplugged, Huttopia engine).", "where": "/book, home search", "fix": "Labels above every field."},
    {"priority": "Medium", "problem": "Phone page wider than the screen (Unplugged: 511px content in a 390px view).", "where": "all pages", "fix": "Test at 390px before every release."},
    {"priority": "Low", "problem": "Typos on live pages (Ritz-Carlton \"Ritz-Carlon, Berlin\"; Postcard Cabins \"Hartland\", \"Novasota\").", "where": "all copy", "fix": "Proofread before publishing; keep place names in one data file."},
    {"priority": "Low", "problem": "First screen spent on a promotion instead of the stay (CABN gift vouchers).", "where": "/", "fix": "Keep promotions below the first screen."},
]

decisions = [
    {"status": "Settled", "topic": "What Sthenara sells", "note": "Stays in its cabins, not the cabins (owner, 1 Dec 2026)."},
    {"status": "Settled", "topic": "Country", "note": "Philippines (owner, 1 Dec 2026). Region not given."},
    {"status": "Settled", "topic": "Cabins", "note": "Bought from a supplier, on wheels / trailer (owner, 1 Dec 2026). Supplier never named in public."},
    {"status": "Settled", "topic": "Reference site", "note": "Postcard Cabins (owner, 1 Dec 2026). The Marriott brand sites are the layout and labels reference."},
    {"status": "Open", "topic": "1. Main guest", "note": "Couples from Metro Manila, barkada and family groups, or digital-detox guests? Decides the home page, the groups page and the voice."},
    {"status": "Open", "topic": "2. Region and first site", "note": "Which province, and the drive time from Manila. Every location card and the 'getting there' block wait on this."},
    {"status": "Open", "topic": "3. Land", "note": "Own land, leased land, or landowner partners (the CABN and Unplugged model)? Decides whether a 'Host a cabin' page exists."},
    {"status": "Open", "topic": "4. Cabin spec", "note": "Floor area, beds, bathroom, kitchen, aircon, power, water, Wi-Fi and signal. Needed for the cabin page."},
    {"status": "Open", "topic": "5. Rates", "note": "Nightly rate for 2, extra-guest fee, weekday/weekend split. Local own-site rivals show ₱5,000 to ₱12,000+ per night."},
    {"status": "Open", "topic": "6. Booking method", "note": "Own booking engine, Airbnb, or Messenger/Viber enquiry with GCash or bank transfer? Decides what 'Book' opens."},
    {"status": "Open", "topic": "7. Deposit, cancellation, weather rebooking", "note": "Amounts and windows, so they can be printed beside the Book button."},
    {"status": "Open", "topic": "8. Exact location before booking?", "note": "Full address (Cielo Alto) or approximate area with the pin after booking (Unyoked, Unplugged)?"},
    {"status": "Open", "topic": "9. How often cabins move", "note": "Fixed sites that rarely change, or seasonal moves? Decides how the site talks about moving."},
    {"status": "Open", "topic": "10. What sets Sthenara apart", "note": "Towable is not a difference against Postcard Cabins, whose cabins are also on wheels. The market gaps (drive time, full spec, stated terms, own reviews) are promises Sthenara could make."},
    {"status": "Open", "topic": "11. Brand kit and voice", "note": "Approve or change the PROPOSED kit and voice in soldoc/brand/brand-brain/."},
    {"status": "Open", "topic": "12. Blocked sites", "note": "AutoCamp and most Design Hotels pages could not be read; archive copies were refused by this session's permissions. Allow web.archive.org fetches, or supply screenshots, to finish them."},
]

def total(k):
    return sum(next(s["scores"] for s in sites if s["k"] == k))

def ph_avg(col):
    import statistics
    rows = {"CAP": [6, 5, None, 8, 6, 5, 7, 7, 6, 5, 1, 6, None, None, 3, None],
            "DBC": [5, 6, 6, 7, 5, 4, 4, 6, 3, 5, 1, 5, 4, None, None, None],
            "DOM": [4, 7, None, None, 6, 5, 7, 2, 4, 3, 8, 5, 2, None, None, 6],
            "HCT": [4, 6, None, None, 7, 3, 5, 6, 7, 3, 5, 5, None, None, None, 4],
            "CDB": [4, 6, None, None, 6, 4, 7, 2, 5, 2, 8, 4, None, None, None, 5],
            "TPS": [4, 6, None, None, 6, 3, 6, 2, 6, 3, 8, 5, None, None, None, 5]}[col]
    vals = [v for v in rows if v is not None]
    return f"{statistics.mean(vals):.1f} ({len(vals)} of 16 scored)"

market = {
    "title": "Philippine market",
    "intro": "Six Philippine cabin, A-frame and dome stays that rent to local travellers, read live on 1 Dec 2026 (" + C("research/market.md") + "). Only two sell through their own website; the rest sell through Airbnb. Facebook and Instagram could not be read. Their scores are partial (Airbnb's own layout is not scored), so they are listed here, not in the main table.",
    "table": {
        "head": ["Operator", "Example rate (quoted)", "How you book", "Proof shown", "Average score"],
        "rows": [
            ["Sthenara", "Not set", "Not decided", "None yet", "No site"],
            ["Cielo Alto Place, Tanay, Rizal", "\"₱5,000/ night\" for 2 with breakfast; \"+₱500/head\"", "Own site; GCash or bank transfer; phone, Viber, Messenger", "None on site", ph_avg("CAP")],
            ["Di Bella Cabin, Bacolor, Pampanga", "\"From ₱12,000 per night\" weekdays, ₱15,000 weekends, 8–10 persons", "Own WooCommerce site; non-refundable reservation fee", "None on site", ph_avg("DBC")],
            ["Domescape, Nasugbu, Batangas", "No current price found", "Airbnb plus own Cloudbeds page", "4.81 from 290 reviews (Airbnb)", ph_avg("DOM")],
            ["Hillside Cabins Tanay", "Promo \"₱1,500/night (for two)\"; \"Family Cabin: ₱6,500/night\"", "Airbnb only", "4.86 from 7 reviews (Airbnb)", ph_avg("HCT")],
            ["Cabin Dreams, Itogon / Baguio", "No price without dates", "Airbnb only", "4.81 from 151 reviews (Airbnb)", ph_avg("CDB")],
            ["Triangle Palms, Siargao", "No price without dates", "Airbnb plus Instagram", "4.77 from 168 reviews (Airbnb)", ph_avg("TPS")],
        ],
        "own_row": 0,
    },
    "lists": [
        {"title": "What Philippine guests expect", "intro": "Each item is shown by at least one local site (URLs in market.md).", "items": [
            "Rate per night for a base number of guests, plus a per-head fee (Cielo Alto \"₱500/head/night\").",
            "Free breakfast for base guests (Cielo Alto).",
            "Aircon stated plainly or priced as an add-on (Cielo Alto \"+₱500 / night\").",
            "Weekday vs weekend and holiday rates (Di Bella, Hillside Cabins).",
            "GCash or bank transfer, and enquiry by phone, Viber or Messenger (Cielo Alto).",
            "Barkada and family headcounts (Di Bella \"8–10 / 11–15 / 16–20 persons\").",
            "Honest notes on signal, Wi-Fi, power and water (Hillside Cabins, Domescape).",
            "Free rebooking for bad weather (Cielo Alto).",
        ]},
        {"title": "Gaps no local competitor fills", "intro": "Among the six checked. Each is something Sthenara's site can do from day one.", "items": [
            "No guest reviews on an own website; ratings live only on Airbnb.",
            "No stated deposit amount or refund schedule on a peso-priced site.",
            "No drive time from Manila on any site.",
            "No complete cabin spec (bed, bath, cooling, kitchen, Wi-Fi, power, water and size together); no site gives a size in sqm.",
            "No step-by-step arrival page and no packing list page.",
            "No book button on phones where it could be checked (Cielo Alto hides it).",
            "No multi-location view; every operator is a single site.",
        ]},
    ],
}

reference = {
    "k": "postcard-cabins",
    "intro": "Postcard Cabins (formerly Getaway) is now part of Marriott's Outdoor Collection. postcardcabins.com and getaway.house redirect into marriott.com, and only five regional \"Road Trips\" pages remain on the old domain. Marriott blocked automated reads of every outpost page, the booking engine and the offers, so outpost layout, cabin size, live prices, check-in times and cancellation terms could not be confirmed. Notes: " + C("research/postcard-cabins.md") + ".",
    "strengths": [
        "Sells distance, not address: each outpost sentence starts with the drive time (\"Just 90 minutes from Chicago…\") and the finder lists departure cities (postcardcabins.com/greatlakes, marriott.com locations.mi).",
        "A calm no-front-desk arrival: the cabin code arrives by text, with text support during the stay (faqs.mi).",
        "One standard cabin explained the same way everywhere: tabs, a four-icon \"What's included\" row (\"Queen bed\", \"Dog friendly\", \"Campfire\", \"Kitchenette\"), packing lists by traveller type.",
        "An honest FAQ that names the limits: \"hot water may be limited to 5-minute showers\", dogs only, one parking spot.",
        "A short, plain menu of four items; labels above the search fields.",
    ],
    "weaknesses": [
        "No price anywhere before the booking engine; the daily Destination Fee is described but never priced.",
        "The brand is buried inside marriott.com: no Postcard logo in the header, a 30-brand footer, Bonvoy upsells.",
        "No Book button in the header on desktop or phone; booking is a search bar below the hero.",
        "Regional pages run on another system, and their \"Book Now\" pop-up lists Miami hotels instead of cabins.",
        "Typos and contradictions: \"Hartland\", \"Novasota\", \"About a hour\"; bunk beds vs \"two queen beds\"; one outpost placed in both Columbus and Nelsonville.",
        "No cabin size, floor plan, brand history, gift cards, ratings or cancellation terms on any readable page.",
    ],
    "copy": [
        "Drive time first on every location card and page (postcardcabins.com/greatlakes).",
        "A finder organised by departure city (locations.mi).",
        "A four-icon \"What's included\" row for the cabin (postcard-cabins.mi).",
        "Tabs that explain the one standard cabin: inside, bathroom and kitchen, outside (postcard-cabins.mi).",
        "A three-step arrival explainer: code by text, map on arrival day, text support (faqs.mi).",
        "Packing lists by traveller type (postcard-cabins.mi).",
        "An FAQ that names the limits plainly (faqs.mi).",
        "A short menu of four plain items (postcard-cabins.mi).",
        "Labels above every search field (postcard-cabins.mi).",
        "Same photo style everywhere: the cabin, the fire pit, the view through the bed window.",
        "Beat it: show a 'from' price and every fee amount before booking.",
        "Beat it: a Book button in the header on every page, desktop and phone.",
        "Beat it: give the cabin size and a floor plan.",
    ],
}

comp_text = {
    "unplugged": ("UK digital-detox cabins on landowners' sites.", ["Drive-time tags on cards (\"1hr from London\")", "General-area map before booking, exact spot after, said in one plain sentence", "Dated slots with a total price in search results"], ["Location disclosure line and map (unplugged.rest/cabins/barclay)", "Getting-to block with station, parking walk and drive times", "Labelled cabin interior page (unplugged.rest/about-the-cabins)"]),
    "unyoked": ("Wilderness cabins in Australia, New Zealand and the UK; exact location only after booking.", ["First screen with one job and the distance in the promise", "\"Adventure Level\" plus walk length", "Browse by \"Escape From\" city with a clustered map"], ["Approximate area before booking (bookings.unyoked.co)", "A one-question 'how far do you want to travel' quiz on the home page", "A field guide sent after booking"]),
    "huttopia": ("Cabin and tent campsites in Europe and North America.", ["Cabin pages with sqm, bed sizes, floor plan and virtual tour", "A getting-there page per site", "Drive time and 'from' price in card headlines"], ["One standard cabin page reused at every site", "Location card = place + drive time + unit + from-price", "Named rate types (Zen / Classic / No Flex)"]),
    "cabn": ("Off-grid cabins in Australia on leased private land; may move cabins; does not sell them. The closest operating model to Sthenara.", ["Card stat line \"4 x CABNs | From $315 | Sleeps 2 - 4\"", "Location fact strip with drive time and cabin count", "Landowner hosting page with a structured form"], ["Stat line on cards (cabn.life/location-overview)", "Say plainly that a cabin may move (cabn.life/faqs)", "Pre-arrival instructions sent before the stay"]),
    "under-canvas": ("Safari-tent camps near US national parks.", ["Honest 'what the tent does not have' FAQ", "Group rules in numbers", "Season dates per camp on one page"], ["\"SLEEPS / BATHROOM / GREAT FOR\" unit row", "Off-grid truths FAQ block", "Last-mile directions with a 'gone too far' landmark"]),
    "trailborn": ("Marriott Outdoor Collection hotels; Postcard Cabins' sister brand.", ["Sticky phone header [Menu] [Call] [Logo] [BOOK]", "One accent colour used only for booking", "FAQ with exact times, fees and windows"], ["The boxed sticky phone header (trailborn.com)", "Room cards with beds and guests linking into the engine", "Events page with numbers"]),
    "ritz-carlton": ("Luxury hotels; the owner's first pick for design.", ["Sticky hotel bar: name, map, phone, Reserve", "Small-caps labels above fields, night count in the label", "Room list with one spec line and size"], ["Sticky location bar, bottom bar on phone", "\"DATES (1 NIGHT)\" style labels", "Airport accordion with distance and transfer phone"]),
}
competitors = [{"k": k, "what": w, "best": b, "copy": c} for k, (w, b, c) in comp_text.items() if k in scored_keys]

method = [
    "Research run 1 December 2026 by 12 research agents working in parallel, each with the same 16 dimensions, scoring anchors and 38 information rows (" + C("research/_brief.md") + "). Every finding in the notes carries a URL.",
    "Sthenara has no website yet, so it scores 1 (absent) on every dimension and 0 on every information row. The report works as a launch plan: the cards and pages say what to build and whose page to copy.",
    "The owner's own ranking of 10 Marriott brand sites (" + C("owner-ranking-2026-12-01.md") + ") was treated as a hypothesis. Each claim was checked; the brand-brain file " + C("soldoc/brand/brand-brain/06-marriott-brands-layout-reference.md") + " lists what was confirmed and what was corrected.",
    "Blocked reads: marriott.com hotel, offer and booking pages returned 403 'Access Denied' to most agents, so hotel-level rows for Marriott brands are partly unchecked; scores on those dimensions are lower-confidence. One agent read W Hotels hotel pages from archive copies.",
    "Not scored: AutoCamp (Cloudflare blocked every read), Design Hotels (only the home page could be read; 6 of 16 dimensions unchecked, shown in the information matrix only), Slow Cabins (website gone, company listed as bankrupt; read from 2023-2024 archives as history)" + ("; " + ", ".join(unscored) if unscored else "") + ".",
    "EDITION, JW Marriott, The Luxury Collection and Autograph Collection loaded blank for the owner because a slow cookie-consent script (28 s) keeps the page hidden. Their first screens were rendered with a free cloud screenshot tool (Apify 'screenshot-url', run on the owner's connected Apify account); their hotel pages were read from web.archive.org copies dated Feb-Aug 2026. Lower page sections and live hotel pages stayed unchecked.",
    "Archive copies (web.archive.org) were refused by this session's permission checks for most agents. Allowing them, or supplying screenshots, would let AutoCamp and the Design Hotels inner pages be finished.",
    "Philippine operators were read by live fetch only; Facebook and Instagram could not be read, and live Airbnb prices need dates. Their scores are partial and shown in the market section.",
    "Search basics were checked with the skill's " + C("seo_check.py") + " (server HTML only; no speed tests). Ritz-Carlton and Trailborn draw their main headline as a styled div, with no h1.",
    "One point between two sites is noise; three points is a real difference.",
]

ref_total = total("postcard-cabins")
best = sorted((s for s in sites[1:]), key=lambda s: -sum(s["scores"]))
best_line = ", ".join(f"{s['name']} {sum(s['scores'])}" for s in best[:5])

data = {
    "meta": {
        "title": "Sthenara Site Benchmark",
        "lede": f"Sthenara will rent stays in towable cabins in the Philippines; its website is not built yet. This report scores {len(sites) - 1} cabin-stay and Marriott brand websites, with Postcard Cabins as the site to beat, and turns the gaps into a launch plan: which pages to build, what each must hold, and whose page to copy.",
        "run_note": "Research run 1 December 2026. Notes, screenshots and sources are in soldoc/benchmark/research/. Scores out of 160.",
    },
    "theme": {"light": {"own": "#0F5C63", "on_own": "#FFFFFF"}, "dark": {"own": "#7CC3C8", "on_own": "#0A2A2D"}},
    "dimensions": [{"name": n, "desc": d} for n, d in DIMS],
    "sites": sites,
    "summary": {
        "gaps": [
            {"title": "There is no site, and nothing to book.",
             "text": f"Sthenara scores 16 of 160. Postcard Cabins scores {ref_total}; the top five are {best_line}. The first site needs five pages to take bookings: home, the cabin, one location page, book, and before you go."},
            {"title": "The owner's answers block most of the pages.",
             "text": "Region, drive time, cabin spec, rates, booking method and deposit terms are all undecided. Every location card, price line and policy waits on them. The decisions list numbers them for a reply by number."},
            {"title": "\"Towable\" is not yet a reason to choose Sthenara.",
             "text": "Postcard Cabins' cabins are on wheels too, and CABN moves its cabins. What no Philippine rival does is: drive time from Manila, a full cabin spec, stated deposit and refund terms, and reviews on its own site. Those can be Sthenara's difference from day one."},
        ],
        "strengths": "Real strengths today are only the decisions already made: a clear product (stays, not cabin sales), a clear reference, and a clean start. A new site can avoid every trap the benchmark sites fell into: changing button labels, hidden prices, missing phone book buttons and contradictory numbers.",
        "rerate": json.loads((HERE / "rerate-2026-12-02.json").read_text(encoding="utf-8")),
    },
    "improve_intro": "Sthenara scores 1 on every dimension because no site exists. Each card says what the best sites do, the actions for Sthenara's first site, and who does it best. Code will live in " + C("Sthenara_FE") + " (front end) and " + C("Sthenara_BE") + " (back end).",
    "improve": improve,
    "pages": pages,
    "info": {"columns": col_names, "rows": info_rows},
    "reference": reference,
    "competitors": competitors,
    "market": market,
    "fixes_intro": "Sthenara has no site, so there is nothing to fix yet. These are traps the benchmark sites fell into, each with where it would sit on Sthenara's site and how to avoid it from day one.",
    "fixes": fixes,
    "seo": {"intro": "Search basics from server HTML for every benchmarked URL (" + C("research/seo.json") + ").",
            "note": "Speed was not tested. Tribute Portfolio's real address is tribute-portfolio.marriott.com (the unhyphenated one does not exist). Sites behind bot protection returned partial data.",
            "rows": seo_rows},
    "decisions_intro": "Answer by number. Settled items are the owner's answers of 1 December 2026; they beat any document.",
    "decisions": decisions,
    "method": method,
}

# 3 December 2026: bring the report up to the built site (see update_2026_12_03.py).
import importlib.util  # noqa: E402

_spec = importlib.util.spec_from_file_location("update_2026_12_03", HERE / "update_2026_12_03.py")
_upd = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_upd)
data = _upd.apply_update(data, HERE)

(HERE / "report-data.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"sites scored: {len(sites)}  unscored with notes: {unscored}")
print("ranking:", [(s["name"], sum(s["scores"])) for s in sorted(sites, key=lambda s: -sum(s["scores"]))])
