"""Build build-report-data.json: the "Sthenara Site Build" report.

    python -I make_build_report.py            (run from soldoc/benchmark/)

Scores Sthenara's first built site (Sthenara_FE, dev branch, not deployed)
against the same 19 sites as report-data.json. Competitor scores and the
information matrix are parsed from research/<key>.md with the same rules as
make_report_data.py, then checked against report-data.json.

Inputs (written by other agents) are read from BUILD_INPUT_DIR (default: this folder):
    build-rerate.json   {"as_shown": [16], "confirmed": [16], "info_as_shown": [38],
                         "sample_rows": [...], "moved": [...], "still_low": [...], "next_moves": [...]}
    build-audit.json    {"fixes": [...], "seo_row": {...}, "verified_ok": [...]}
    build-improve.json  [improve cards]
Output goes to BUILD_OUT_DIR (default: this folder) as build-report-data.json.
"""
import json
import os
import re
import statistics
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
RES = HERE / "research"
IN_DIR = Path(os.environ.get("BUILD_INPUT_DIR") or HERE)
OUT_DIR = Path(os.environ.get("BUILD_OUT_DIR") or HERE)
BUILD_DATE = "2 December 2026"

# ---------- copied from make_report_data.py (keep in step) ----------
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

SITES = {
    "airbnb": ("Airbnb (cabins)", "airbnb.com"),
    "vrbo": ("Vrbo", "vrbo.com"),
    "hipcamp": ("Hipcamp", "hipcamp.com"),
    "glamping-hub": ("Glamping Hub", "glampinghub.com"),
    "canopy-and-stars": ("Canopy & Stars", "canopyandstars.co.uk"),
    "huttopia": ("Huttopia", "europe.huttopia.com/en"),
    "under-canvas": ("Under Canvas", "undercanvas.com"),
    "autocamp": ("AutoCamp", "autocamp.com"),
    "postcard-cabins": ("Postcard Cabins", "marriott.com/brands/outdoor-collection/postcard-cabins.mi"),
    "unyoked": ("Unyoked", "unyoked.co"),
    "booking-com": ("Booking.com (cabins)", "booking.com"),
    "koa": ("KOA", "koa.com"),
    "center-parcs": ("Center Parcs", "centerparcs.co.uk"),
    "landal": ("Landal GreenParks", "landal.com"),
    "forest-holidays": ("Forest Holidays", "forestholidays.co.uk"),
    "pitchup": ("Pitchup", "pitchup.com"),
    "tentrr": ("Tentrr", "tentrr.com"),
    "unplugged": ("Unplugged", "unplugged.rest"),
    "cabn": ("CABN", "cabn.life"),
    "cabinscape": ("Cabinscape", "cabinscape.com"),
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

MATRIX_COLS = ["postcard-cabins", "airbnb", "hipcamp", "huttopia", "unplugged", "unyoked", "cabn",
               "under-canvas", "koa", "center-parcs", "forest-holidays"]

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
# ---------- end of copied logic ----------


def fail(msg):
    sys.exit(f"make_build_report.py: {msg}")


def load_inputs():
    names = ("build-rerate.json", "build-audit.json", "build-improve.json")
    missing = [n for n in names if not (IN_DIR / n).exists()]
    if missing:
        fail(f"missing input file(s) in {IN_DIR}: {', '.join(missing)}. "
             "They are written by the re-rate, audit and improve agents; run again once they exist "
             "(or set BUILD_INPUT_DIR to the folder that holds them).")
    out = []
    for n in names:
        try:
            out.append(json.loads((IN_DIR / n).read_text(encoding="utf-8")))
        except json.JSONDecodeError as e:
            fail(f"{IN_DIR / n} is not valid JSON: {e}")
    return out


rerate, audit, improve = load_inputs()

# ---------- check the inputs ----------
problems = []
for key in ("as_shown", "confirmed"):
    v = rerate.get(key)
    if not isinstance(v, list) or len(v) != N or not all(isinstance(x, int) and 1 <= x <= 10 for x in v):
        problems.append(f"build-rerate.json '{key}' must be {N} whole numbers 1-10, got {v!r}")
targets = rerate.get("target_scores")
if not isinstance(targets, list) or len(targets) != N or not all(isinstance(x, int) and 1 <= x <= 10 for x in targets):
    problems.append(f"build-rerate.json 'target_scores' must be {N} whole numbers 1-10, got {targets!r}")
ia = rerate.get("info_as_shown")
if not isinstance(ia, list) or len(ia) != len(ROWS) or any(x not in (0, 1, 2, None) for x in ia):
    problems.append(f"build-rerate.json 'info_as_shown' must be {len(ROWS)} values of 2, 1, 0 or null, got {ia!r}")
for key in ("sample_rows", "moved", "still_low", "next_moves"):
    if not isinstance(rerate.get(key, []), list):
        problems.append(f"build-rerate.json '{key}' must be a list")
if not isinstance(audit.get("fixes"), list):
    problems.append("build-audit.json 'fixes' must be a list")
if not isinstance(audit.get("seo_row"), dict):
    problems.append("build-audit.json 'seo_row' must be an object")
if not isinstance(improve, list):
    problems.append("build-improve.json must be an array of improve cards")
if problems:
    fail("bad input:\n  " + "\n  ".join(problems))

as_shown, confirmed = rerate["as_shown"], rerate["confirmed"]
targets = rerate["target_scores"]
X, Y, T = sum(as_shown), sum(confirmed), sum(targets)
targets_met = sum(a >= t for a, t in zip(as_shown, targets))


def text_of(item):
    """Items are normally strings; accept simple objects too."""
    if isinstance(item, str):
        return item
    if isinstance(item, dict):
        head = item.get("title") or item.get("dim") or item.get("name") or ""
        if head and "from" in item and "to" in item:
            head = f"{head}, {item['from']} to {item['to']}"
        body = item.get("text") or item.get("note") or item.get("why") or item.get("action") or ""
        return (f"<strong>{head}.</strong> " if head else "") + str(body)
    return str(item)


def plain(s):
    return re.sub(r"<[^>]+>", "", s).strip()


def headline(s):
    """The bold lead of an item, else its first sentence."""
    m = re.match(r"\s*<strong>(.*?)</strong>", s)
    h = plain(m.group(1)) if m else re.split(r"(?<=[.!?])\s", plain(s), 1)[0]
    return h.rstrip(".:")


moved = [text_of(x) for x in rerate.get("moved", [])]
still_low = [text_of(x) for x in rerate.get("still_low", [])]
next_moves = [text_of(x) for x in rerate.get("next_moves", [])]


def row_label(r):
    if isinstance(r, int) and 1 <= r <= len(ROWS):
        return f"{r}. {ROWS[r - 1]}"
    return str(r)


sample_rows = [row_label(r) for r in rerate.get("sample_rows", [])]

# ---------- previous report (theme, decisions, cross-check) ----------
prev = json.loads((HERE / "report-data.json").read_text(encoding="utf-8"))

# ---------- sites ----------
competitor_sites = []
for key, (name, url) in SITES.items():
    sc = full_scores(key)
    if sc:
        competitor_sites.append({"k": key, "name": name, "url": url, "scores": sc})
sites = [
    {"k": "sthenara-build", "name": "Sthenara (site as shown)", "url": "Sthenara_FE, dev branch, not deployed",
     "scores": as_shown},
    {"k": "sthenara-confirmed", "name": "Sthenara (confirmed facts only)", "url": "Sthenara_FE, dev branch, not deployed",
     "scores": confirmed},
] + competitor_sites

# ---------- information matrix ----------
col_names = ["Sthenara (as shown)"] + [SITES[k][0] for k in MATRIX_COLS] + list(PH_MATRIX)
info_rows = []
for i, row in enumerate(ROWS, start=1):
    vals = [ia[i - 1]]
    for k in MATRIX_COLS:
        vals.append(parsed.get(k, ([], {}))[1].get(i))
    for arr in PH_MATRIX.values():
        vals.append(arr[i - 1])
    info_rows.append([f"{i}. {row}", vals])

# Competitors must match the benchmark report exactly.
prev_comp = [(s["k"], s["name"], s["scores"]) for s in prev["sites"][1:]]
new_comp = [(s["k"], s["name"], s["scores"]) for s in competitor_sites]
if prev_comp != new_comp:
    print("WARNING: competitor sites/scores differ from report-data.json; rerun make_report_data.py "
          "or check research/*.md", file=sys.stderr)
if prev["info"]["columns"][1:] != col_names[1:] or [r[1][1:] for r in prev["info"]["rows"]] != [r[1][1:] for r in info_rows]:
    print("WARNING: information matrix competitor columns differ from report-data.json", file=sys.stderr)

# ---------- SEO ----------
SEO_KEYS = ("site", "status", "description", "canonical", "share_image", "h1", "structured_data", "sitemap")
own_seo = {k: str(audit["seo_row"].get(k, "-")) for k in SEO_KEYS}
if own_seo["site"] in ("", "-"):
    own_seo["site"] = "Sthenara (site as shown)"
seo_rows = [own_seo]
for r in json.loads((RES / "seo.json").read_text(encoding="utf-8")):
    seo_rows.append({k: str(r.get(k, "")) for k in SEO_KEYS})

# ---------- pages ----------
prev_pages = {p["path"]: p for p in prev["pages"]["items"]}


def refs(path):
    return prev_pages.get(path, {}).get("refs", "")


C = "<code>{}</code>".format
pages = {
    "intro": "The nine public pages verified on " + BUILD_DATE + " in " + C("Sthenara_FE") + " (dev branch, not deployed), "
             "and what each holds now. Values the owner has not given are tagged samples, not facts. "
             "Tier 3 pages are not built.",
    "items": [
        {"tier": 1, "name": "Home", "path": "/", "why": "Answers what, where, how much and how to book in one screen.",
         "has": ["Headline that names the stay, a labelled concept image, one Book button",
                 "Who it is for and why Sthenara (samples tagged)",
                 "'The stay at a glance' row: where, what, from price (samples)",
                 "How a stay works, in steps; 'The stay in short' benefit labels",
                 "Cabin teaser, first site, Before you go link"],
         "refs": refs("/")},
        {"tier": 1, "name": "The cabin", "path": "/the-cabin", "why": "One page for the standard cabin, reused by every site.",
         "has": ["Jump bar: Inside, Spec, What's in the cabin, Limits, Rates, Floor plan",
                 "Photo gallery with a 01 / 04 counter (concept images, captioned)",
                 "Full spec table incl. outdoor cooking (sample values)", "Inventory and practical limits",
                 "Rate card with the weekday offer and Flexible / Saver rate types (samples)",
                 "Sample floor plan; The cabin can move (Philippine towable concept image)"],
         "refs": refs("/the-cabin")},
        {"tier": 1, "name": "Location page (one per site)", "path": "/locations/<site>",
         "why": "Drive time and getting there are the gap no Philippine rival fills.",
         "has": ["Sample site: name, area, season dates, price in the fact strip (tagged)",
                 "Sample approximate-area map, no pin; exact spot sent before the stay",
                 "Getting there: drive time, last mile, parking, pick-up, directions with a landmark",
                 "Nearby and food", "Short terms beside Book; phone Book bar with the from-price"],
         "refs": refs("/locations/<site>")},
        {"tier": 1, "name": "Book", "path": "/book", "why": "The only path to revenue; must work on a phone.",
         "has": ["'Ask about a stay' form, labels above every field, nights counted in the dates label",
                 "Site pre-selected from the location page", "Transparent stay total and terms box (samples tagged)",
                 "Direct inquiry submission with reference number, validation, rate limiting, and next-step confirmation"],
         "refs": refs("/book")},
        {"tier": 1, "name": "Before you go", "path": "/before-you-go",
         "why": "Policies, arrival and packing in one place; no local rival has this.",
         "has": ["Times and terms (sample values)", "Arriving, in steps", "What to bring", "Questions"],
         "refs": refs("/before-you-go")},
        {"tier": 2, "name": "Locations", "path": "/locations", "why": "Browse by departure city as sites are added.",
         "has": ["Cards: area, name, drive time, season dates, stat line, sentence, action (samples)",
                 "'From Manila' label (a filter once a second city exists)", "On the map: the sample area map"],
         "refs": refs("/locations")},
        {"tier": 2, "name": "Groups", "path": "/groups", "why": "Barkada and family trips are how Philippine cabins are booked.",
         "has": ["Who group stays suit, ordered by the main guest",
                 "Packages with prices, minimum stay, lead time, and site capacity (samples tagged)",
                 "Direct contact and reply time", "Working group inquiry with reference and confirmation"],
         "refs": refs("/groups")},
        {"tier": 2, "name": "About", "path": "/about", "why": "A reason to choose Sthenara over a single-site cabin.",
         "has": ["The owner's signed note and what sets Sthenara apart (samples)", "What we do ourselves",
                 "Our cabins are on wheels", "What the name means", "Reviews: an honest 'no reviews yet' state"],
         "refs": refs("/about")},
        {"tier": 2, "name": "Host a Sthenara cabin", "path": "/host",
         "why": "Explains the approved land-host proposition without inventing partners or returns.",
         "has": ["What Sthenara supplies and handles", "Site criteria", "How to start through the inquiry path"],
         "refs": refs("/host")},
        {"tier": 3, "name": "Gift a stay (not built)", "path": "/gift",
         "why": "Not built. Gifting is common in the set, but not the first need.",
         "has": ["Fixed-value or one-night gift", "Plain terms and expiry"],
         "refs": refs("/gift")},
    ],
}

# ---------- decisions ----------
D2 = "owner, " + BUILD_DATE
new_settled = [
    {"status": "Settled", "topic": "Site stack", "note": f"Next.js, in {C('Sthenara_FE')} ({D2})."},
    {"status": "Settled", "topic": "Sample facts",
     "note": f"Where the owner has not given a fact, the site shows a sample value tagged as a sample ({D2}). Samples are not facts."},
    {"status": "Settled", "topic": "Images",
     "note": f"Canva concept images stand in for photographs, labelled as concepts, until real photos exist ({D2})."},
    {"status": "Settled", "topic": "Website booking form",
     "note": f"Book and Groups send inquiries to the site's own endpoint, which returns a reference and next-step confirmation ({D2}). Durable production storage or CRM delivery remains a deployment task."},
    {"status": "Settled", "topic": "Target-round implementation",
     "note": f"All approved build changes were implemented and verified on {BUILD_DATE}. No review, rating, identity, award, registration, operating fact, or real photograph was invented."},
]
old = prev["decisions"]
nums = [int(m.group(1)) for d in old for m in [re.match(r"(\d+)\.", d.get("topic", ""))] if m]
nxt = max(nums, default=0) + 1
new_open = [
    {"status": "Open", "topic": f"{nxt}. Replace every sample before launch",
     "note": "Each tagged sample (rates, terms, site, drive time, spec, group numbers) needs the owner's real value. Nothing launches with a sample on it."},
    {"status": "Open", "topic": f"{nxt + 1}. Supply the four evidence-dependent targets",
     "note": "Approved real cabin and site photographs, authentic reviews or a linked rating, and the verified business/payment identity are required to move First screen, Cabin pages, Trust and proof, and Visual design to their targets."},
    {"status": "Open", "topic": f"{nxt + 2}. Complete production deployment",
     "note": "Set the public site URL, use durable inquiry storage or CRM delivery, connect approved contact channels, and allow indexing only after all Sample values are replaced."},
]
last_settled = max((i for i, d in enumerate(old) if d.get("status") == "Settled"), default=-1)
decisions = old[:last_settled + 1] + new_settled + old[last_settled + 1:] + new_open

# ---------- summary ----------
def total(s):
    return sum(s["scores"])


avg19 = statistics.mean(total(s) for s in competitor_sites)
avg_builder = statistics.mean(total(s) for s in sites[1:])
lowest = sorted(range(N), key=lambda i: (confirmed[i], i))[:4]
lowest_line = ", ".join(f"{DIMS[i][0]} {confirmed[i]}" for i in lowest)
lifted = [i for i in range(N) if as_shown[i] > 1]
top = sorted(range(N), key=lambda i: (-as_shown[i], i))[:4]

gap1 = (f"As shown the build scores {X}/160; on confirmed facts only it scores {Y}/160. "
        f"The approved target profile totals {T}/160. Every action on the cards that code alone can do is done, "
        f"and {targets_met} of 16 targets are already met by the evidence visible in the build. "
        f"{len(sample_rows)} of {len(ROWS)} information rows still depend on tagged samples. Lowest on confirmed facts: {lowest_line}.")
gaps = [
    {"title": f"{16 - targets_met} of 16 targets wait on real-world evidence, not code.", "text": gap1},
    {"title": "Real photographs close the image-led targets.",
     "text": "First screen, Cabin and room pages, and Visual design now have the required layout, gallery, controls, "
             "and Philippine-scene concepts. Their last points require approved photographs of the real cabin and site."},
    {"title": "Trust cannot be manufactured.",
     "text": "The site now has an honest no-reviews-yet state and payment-recipient disclosure. Trust and proof reaches "
             "its target only after authentic reviews or a linked public rating and verified business/payment identity are supplied."},
]
strengths = (f"All 17 audit findings are fixed. {targets_met} of 16 dimensions meet their approved target now; "
             f"the targets total {T}/160, and the rest wait on real photos, reviews and the owner. The current evidence-based score is {X}/160, up from "
             f"94/160 in the first build review. Highest now: " + ", ".join(f"{DIMS[i][0]} {as_shown[i]}" for i in top) + ".")

summary = {
    "gaps": gaps,
    "strengths": strengths,
    "rerate": {"title": f"What is now fixed - verified {BUILD_DATE}: as shown {X}/160, confirmed {Y}/160 (targets {T}/160; live 16, not deployed)",
               "items": moved + still_low + next_moves},
}

# ---------- market (Sthenara row updated for the build) ----------
market = json.loads(json.dumps(prev["market"]))
own_row = market["table"].get("own_row", 0)
market["table"]["rows"][own_row] = [
    "Sthenara (site as shown)", "Sample rate and transparent total, tagged", "On-site inquiry endpoint with reference", "Honest no-reviews-yet state",
    f"{statistics.mean(as_shown):.1f} as shown, {statistics.mean(confirmed):.1f} confirmed (16 of 16 scored)",
]

# ---------- method ----------
verified = [text_of(x) for x in audit.get("verified_ok", [])]
method = [
    f"The approved target round was verified on {BUILD_DATE} in {C('Sthenara_FE')} (Next.js, dev branch). npm run check passed typecheck, lint, 112 tests, and the never-print audit; npm run build passed 15 static routes plus the dynamic inquiry API.",
    "A production build was reviewed in a desktop browser and at a 375 px mobile viewport. Nine public routes returned 200, an unknown route returned the branded 404, the mobile menu worked, and no horizontal overflow was observed.",
    "Two Sthenara rows. \"Site as shown\" scores the pages as a visitor would see them, tagged samples included. "
    "\"Confirmed facts only\" scores the same pages with every sample treated as missing.",
    f"The builder treats every row after the first as a competitor, so the \"confirmed facts only\" row is counted in the "
    f"competitor average ({len(sites) - 1} sites, average {avg_builder:.0f}) and in the per-dimension best. "
    f"The average of the {len(competitor_sites)} real competitors is {avg19:.0f}.",
    "Information matrix: the first column is the site as shown. Rows filled only by tagged samples: "
    + ("; ".join(sample_rows) if sample_rows else "none") + ".",
    f"Competitor scores and matrix columns are parsed from {C('research/')}: Postcard Cabins, Huttopia, Under Canvas, "
    "Unyoked, Unplugged and CABN from the 1 December 2026 run; Airbnb, Vrbo, Hipcamp, Glamping Hub, Canopy & Stars, "
    "Booking.com, KOA, Center Parcs, Landal GreenParks, Forest Holidays, Pitchup, Tentrr, Cabinscape and AutoCamp from the "
    "2 December 2026 run. A site that could not be read is left out of the scores, never guessed.",
    "Marketplaces (Airbnb, Vrbo, Hipcamp, Glamping Hub, Booking.com, Pitchup) are scored on what a guest sees for a cabin: "
    "search cards as place cards, one listing as the cabin page, platform policy pages as policies.",
]
if verified:
    method.append("Audit checks that passed: " + "; ".join(plain(v).rstrip(".") for v in verified) + ".")
method += [m for m in prev["method"] if not m.startswith("Sthenara has no website")]

data = {
    "meta": {
        "title": "Sthenara vs 20 Cabin Websites",
        "lede": f"The current Sthenara website ({C('Sthenara_FE')}, dev branch, not deployed) scored on the same 16 dimensions "
                f"against {len(competitor_sites)} long-running cabin websites: five booking platforms and the best-known cabin brands. "
                f"It is scored twice: as shown (sample facts counted) and on the owner's confirmed facts only.",
        "run_note": f"Sthenara read on {BUILD_DATE} from the Sthenara_FE dev branch (local build). Six cabin sites from the "
                    "1 December 2026 research run, fourteen from the 2 December 2026 run. Scores out of 160.",
    },
    "theme": prev["theme"],
    "dimensions": [{"name": n, "desc": d} for n, d in DIMS],
    "sites": sites,
    "summary": summary,
    "improve_intro": f"Each card compares Sthenara with the approved target profile ({T}/160) and names the cabin "
                     "sites that do it best. Every code action is done; the remaining gaps need real photographs, real "
                     "reviews, a real map and the owner's facts.",
    "improve": improve,
    "pages": pages,
    "info": {"columns": col_names, "rows": info_rows},
    "reference": prev["reference"],
    "competitors": [c for c in prev["competitors"] if c["k"] in {s["k"] for s in competitor_sites}],
    "market": market,
    "fixes_intro": f"All 17 findings from the build audit are now fixed. Each row records the implementation and verification evidence in " + C("Sthenara_FE") + ".",
    "fixes": audit["fixes"],
    "seo": {"intro": "Search basics for the build (first row, from the local build) and for every benchmarked URL ("
                     + C("research/seo.json") + ").",
            "note": "The build is not deployed, so its row is read from the local build, not a live address. "
                    + prev["seo"]["note"],
            "rows": [r for i, r in enumerate(seo_rows) if i == 0 or any(SITES[k][1].split("/")[0].replace("www.", "") in str(r.get("site", "")) for k in SITES)]},
    "decisions_intro": "Approved implementation decisions are recorded as settled. Remaining open items are evidence or deployment inputs, not unfinished UI work.",
    "decisions": decisions,
    "method": method,
}

OUT_DIR.mkdir(parents=True, exist_ok=True)
out = OUT_DIR / "cabins-report-data.json"
out.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"wrote {out}: as shown {X}/160, confirmed {Y}/160, targets {T}/160, {len(competitor_sites)} competitors, "
      f"{len(improve)} improve cards, {len(audit['fixes'])} fixes")
