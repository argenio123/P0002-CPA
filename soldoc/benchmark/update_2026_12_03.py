"""3 December 2026 update to the Sthenara benchmark report.

Loaded by make_report_data.py after the 1 December baseline is assembled. It brings the
report up to the built site (Sthenara_FE, dev branch, not deployed):

- the 3 December design round (full-width hero, motion, the 30-image concept gallery),
- a re-rate against the same anchors and evidence (no dimension moves; reasons given),
- standings and per-dimension gaps against the top 20 (19 benchmarked sites + Sthenara),
- improvement cards, pages and information matrix taken from the verified 2 December
  build round (build-improve.json, build-report-data.json, build-rerate.json),
- a status on every benchmark trap in "Fixes", checked in the code on 3 December.

The live score stays 16: nothing is deployed.
"""
import json
from pathlib import Path

DATE = "3 Dec"
BUILD_REPORT = "https://claude.ai/artifact/1WwKMXwrb47W6V1bBfpnFG"


def C(s):
    return f"<code>{s}</code>"


def ordinal(n):
    suffix = "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
    return f"{n}{suffix}"


def _load(here, name):
    return json.loads((here / name).read_text(encoding="utf-8"))


def _standings(sites, shown, confirmed):
    """Top 20 = the 19 scored benchmark sites plus the Sthenara build (as shown)."""
    rows = [(s["name"], sum(s["scores"]), False) for s in sites[1:]]
    rows.append(("Sthenara build, as shown (not live)", sum(shown), True))
    rows.sort(key=lambda r: -r[1])
    conf_rank = 1 + sum(1 for r in rows if not r[2] and r[1] > sum(confirmed))
    def tr(i, name, tot, own):
        cls = ' class="ownrow"' if own else ""
        label = f"<strong>{name}</strong>" if own else name
        return f'<tr{cls}><td class="tnum">{i}</td><td>{label}</td><td class="tnum">{tot}</td></tr>'

    body = "".join(tr(i, nm, t, own) for i, (nm, t, own) in enumerate(rows, 1))
    table = (
        "<div class=\"scroll\"><table><thead><tr><th>Rank</th><th>Site</th><th>Total / 160</th></tr></thead>"
        f"<tbody>{body}</tbody></table></div>"
    )
    rank = next(i for i, r in enumerate(rows, 1) if r[2])
    return table, rank, conf_rank, len(rows)


def _gap_table(dims, sites, shown, confirmed, targets, needed):
    rows = []
    for i, dim in enumerate(dims):
        best = max(sites[1:], key=lambda s: s["scores"][i])
        b = best["scores"][i]
        g = shown[i] - b
        if g > 0:
            status = f"<span class=\"pill p-good\">Ahead by {g}</span>"
        elif g == 0:
            status = "<span class=\"pill p-good\">Level</span>"
        else:
            status = f"<span class=\"pill {'p-bad' if g <= -3 else 'p-mid'}\">Behind by {-g}</span>"
        rows.append(
            f"<tr><td>{dim['name']}</td><td class=\"tnum\">1</td><td class=\"tnum\"><strong>{shown[i]}</strong></td>"
            f"<td class=\"tnum\">{confirmed[i]}</td><td class=\"tnum\">{targets[i]}</td>"
            f"<td>{best['name']} {b}</td><td>{status}</td><td>{needed[i]}</td></tr>"
        )
    return (
        "<div class=\"scroll\"><table><thead><tr><th>Dimension</th><th>Live</th><th>Build as shown</th>"
        "<th>Confirmed facts</th><th>Target</th><th>Best of the other 19</th><th>Build vs best</th>"
        "<th>Still needed</th></tr></thead><tbody>" + "".join(rows) + "</tbody></table></div>"
    )


# What each dimension still needs, from build-rerate.json "still_low" and the 3 Dec review.
NEEDED = [
    "A real photo of the cabin on its first site (decision 2).",
    "Nothing in code. Real Messenger, Viber and email to switch on the send buttons (decision 6).",
    "Nothing.",
    "Nothing.",
    "The owner's facts in place of the tagged samples (decisions 1, 4, 5, 10).",
    "Each site's own photo; a working city filter once a second site opens (decision 2).",
    "The supplier's real spec, real floor plan and real interior photos (decision 4).",
    "Nothing in code. Real rates replace the samples (decision 5).",
    "A real map of the approximate area and the owner's confirmed site details (decisions 2, 8).",
    "Real nearby places and distances for the chosen site (decision 2).",
    "Real guest reviews after the first stays; the owner's name and photo. Nothing can be made up.",
    "Nothing in code. Real deposit, cancellation and weather terms (decision 7).",
    "Real headcount packages and prices (decisions 1, 5).",
    "Real photographs and the owner's approval of colours, fonts and logo (decision 11).",
    "A test on a real phone; a real phone number if the owner wants calls (decision 6).",
    "The owner's real story, name meaning and what sets Sthenara apart (decision 10).",
]

# Extra 3 Dec actions, added to the matching improvement card (d index -> actions).
NEW_ACTS = {
    0: [
        f"<strong>Done {DATE}.</strong> The home first screen is now one full-width photo with the headline, drive time, "
        "who it is for and one Book button on a dark gradient, as the highest-scoring first screens in the set work "
        "(Unyoked, Unplugged). The words fade up in turn and the photo settles with a slow zoom. "
        f"{C('src/components/home/Hero.tsx')}. The photo is still a labelled concept image, so the score stays 7.",
        f"<strong>Done {DATE}.</strong> The Where / What / From cards now overlap the bottom edge of the hero, so the three "
        f"answers sit on the first screen's edge. {C('src/components/home/AtAGlance.tsx')}.",
    ],
    6: [
        f"<strong>Done {DATE}.</strong> One page per cabin type at {C('/the-cabin/<type>')}: Gable, Panorama, Barrel, Loft and "
        f"Basalt, all built on road trailers and towed by a pickup or light truck, each with a gallery, the inside facts, an "
        f"\"On wheels\" table and the sites where it stands; a \"Five cabins, all on wheels\" section on {C('/the-cabin')}. "
        f"All values are samples until the maker's specifications are in (decision 4). {C('src/content/cabins.ts')}, "
        f"{C('src/app/the-cabin/[type]/page.tsx')}.",
    ],
    8: [
        f"<strong>Done {DATE}.</strong> A real map (Leaflet 2 with OpenStreetMap tiles) on the site page shows the approximate area as a "
        f"shaded circle labelled \"Approximate area\", zoomed to the site; the exact spot still goes out before the stay. "
        f"{C('src/components/locations/AreaMap.tsx')}, {C('src/components/ui/Slots.tsx')}.",
    ],
    5: [
        f"<strong>Done {DATE}.</strong> Ten sites across the Philippines on /locations, filtered by region (Luzon, Visayas, "
        f"Mindanao), numbered cards that match numbered map markers, and \"Show on map\" on each card. One site is open; nine "
        f"are planned areas and say so. Sample content: decision 2. {C('src/content/areas.ts')}, "
        f"{C('src/components/locations/LocationsExplorer.tsx')}.",
        f"<strong>Done {DATE}.</strong> Location cards lift on hover and their photo zooms slightly, so the card reads as one "
        f"tap target. {C('src/components/ui/LocationCard.tsx')}. Each site still needs its own photo.",
    ],
    13: [
        f"<strong>Done {DATE}.</strong> Motion across the site: sections rise in as they scroll into view, cards lift on "
        "hover, page headers fade up on load. All of it is off for visitors who ask their device for reduced motion, and "
        f"browsers without scroll-driven animation simply show the content. {C('src/app/globals.css')}, "
        f"{C('src/components/ui/Section.tsx')}.",
        f"<strong>Done {DATE}.</strong> All 30 towable concept images are now in use: a sideways-scrolling strip "
        f"\"Places a cabin on wheels can go\" on the home page ({C('src/components/home/SceneryStrip.tsx')}) and a gallery on "
        f"{C('/about#concepts')} with filters by setting (Highlands, Coast, Farms and fields, Forest and water, On the road), "
        f"a masonry grid and a full-screen viewer with a \"07 / 30\" counter, arrow keys and Esc "
        f"({C('src/components/concepts/ConceptGallery.tsx')}). Every picture says \"Concept\" and the intro says the designs "
        "vary and none is the Sthenara cabin or a site. The score stays 7: the anchor for 8 needs real photographs.",
    ],
    15: [
        f"<strong>Done {DATE}.</strong> The \"why on wheels\" idea is now shown, not only told: the home strip and the "
        "/about gallery show the same small trailer cabin on highland ridges, coast, farms and rivers. It supports the "
        "story; the story itself is still a tagged sample until the owner gives it (decision 10).",
    ],
}


# Sites-and-map round, 3 Dec 2026 (Sthenara_FE: src/content/areas.ts, LocationsExplorer, AreaMap).
# Both moves rest on sample content (planned areas, estimated positions), so they lift the
# "once the samples are confirmed" score only; the confirmed-facts score does not move.
MAP_MOVES = {
    5: (8, "<strong>Place cards, 7 to 8 (with samples).</strong> /locations now lists ten sites across Luzon, the Visayas and "
           "Mindanao, browsed by region, each card with its own picture, its own map of the approximate area and its drive time "
           "from the nearest main city. Nine are planned areas, labelled so on every card."),
    6: (9, "<strong>Cabin and room pages, 8 to 9 (with samples).</strong> Five cabin types, all on wheels and towed by truck "
           "(Gable, Panorama, Barrel, Loft, Basalt), each with its own page: a large gallery, sleeps, beds, floor area, bathroom, "
           "kitchen and cooling, an \"On wheels\" table (trailer size, axles, weight, what tows it, set-up, LTO registration), "
           "a to-scale floor plan of its own, the sites where it stands, and the from-price."),
    8: (9, "<strong>Location and getting there, 8 to 9 (with samples).</strong> A real street-and-terrain map replaces the sketch "
           "on every /locations card and on the site page: each site is a shaded approximate area, never an exact pin."),
}


def maps_round(rr):
    rr = json.loads(json.dumps(rr))  # copy; build-rerate.json stays the 2 Dec record
    for d, (score, _) in MAP_MOVES.items():
        rr["as_shown"][d] = max(rr["as_shown"][d], score)
    rr["info_as_shown"][11] = 2  # row 12, places grouped by region
    rr["info_as_shown"][19] = 0  # row 20, offers page: the weekday offer left with the Rates section (owner, 3 Dec)
    if 12 not in rr["sample_rows"]:
        rr["sample_rows"] = sorted(rr["sample_rows"] + [12])
    return rr


def apply_update(data, here):
    rr = _load(here, "build-rerate.json")
    rr = maps_round(rr)
    improve = _load(here, "build-improve.json")
    build = _load(here, "build-report-data.json")
    prev = _load(here, "rerate-2026-12-02.json")

    shown, confirmed, targets = rr["as_shown"], rr["confirmed"], rr["target_scores"]
    dims, sites = data["dimensions"], data["sites"]
    st_table, rank, conf_rank, n = _standings(sites, shown, confirmed)
    best = max(sites[1:], key=lambda s: sum(s["scores"]))
    met = sum(1 for a, t in zip(shown, targets) if a >= t)
    ahead = sum(1 for i in range(len(dims)) if shown[i] >= max(s["scores"][i] for s in sites[1:]))

    data["meta"]["lede"] = (
        "Sthenara will rent stays in towable cabins in the Philippines. Its first site is built in "
        f"{C('Sthenara_FE')} but not deployed. This report scores 19 cabin-stay and Marriott brand websites, with "
        "Postcard Cabins as the site to beat, and tracks what the build has fixed and what it still needs against them."
    )
    data["meta"]["run_note"] = (
        "Research run 1 December 2026; build re-rated 2 and 3 December 2026 against the same anchors and evidence. "
        "Notes, screenshots and sources are in soldoc/benchmark/research/. Scores out of 160."
    )

    data["summary"]["gaps"] = [
        {"title": "Nothing is live yet.",
         "text": f"The scorecard shows the live site, 16 of 160, because the build is not deployed. The build scores "
                 f"{sum(shown)} as shown, {ordinal(rank)} of the top {n}, ahead of {best['name']} at {sum(best['scores'])}. "
                 "Deploying it is the single biggest move."},
        {"title": "Most of the build's points rest on samples.",
         "text": f"On the owner's confirmed facts alone the build scores {sum(confirmed)}, {ordinal(conf_rank)} of {n}. Rates, "
                 "site, drive time, cabin spec, terms and contacts are realistic samples tagged in the code. The decisions "
                 "list numbers them for a reply by number."},
        {"title": "Two scores need the real world: photos and reviews.",
         "text": "Every picture on the site is a labelled concept image, which holds First screen and Visual design at 7. "
                 "Trust and proof stays at 2 until real guests leave real reviews; none can be invented."},
    ]
    data["summary"]["strengths"] = (
        f"Real strengths: in the build, {ahead} of 16 dimensions score level with or above the best of the other 19 sites "
        "(form labels, navigation, policies, rates, mobile and booking among them). It avoids the traps the benchmark sites "
        "fell into: one \"Book\" label everywhere, prices before the booking step, a Book button in the phone header, and "
        "every number kept in one data file."
    )

    items = [
        f"<strong>Design round, 3 December: no score moves.</strong> The home page now opens on a full-width photo with "
        "the words on a dark gradient; the Where / What / From cards overlap its bottom edge; sections rise in on scroll, "
        "cards lift on hover and headers fade up, all off under reduced motion. All 30 towable concept images are now used: "
        "a scrolling strip on the home page and a filterable gallery with a full-screen viewer on /about. "
        "Checked with typecheck, lint, 112 tests, the never-print name check, a production build and the built HTML.",
        "<strong>Why nothing moved.</strong> A score moves only when a change adds what the next anchor needs. First screen "
        "and Visual design reach 8 only with real photographs (and the owner's approval of the brand kit); concept images, "
        "however well laid out, do not count as photos of the cabin. Brand story is already at its target of 7. Mobile "
        "needs a test on a real phone, which was not done this round. The layout and motion work is real and stays; it "
        "makes the 8 easy to reach once photos arrive.",
        f"<strong>Standings in the top {n}.</strong> The build as shown ranks {ordinal(rank)} of {n} with {sum(shown)}; on confirmed "
        f"facts it ranks {ordinal(conf_rank)} of {n} with {sum(confirmed)}. The live site, at 16, would rank below all of them. {met} of 16 targets "
        "are met." + st_table,
        "<strong>Each dimension against the best of the other 19.</strong> Green means level or ahead; amber 1-2 behind; "
        "red 3 or more behind." + _gap_table(dims, sites, shown, confirmed, targets, NEEDED),
        "<strong>Next three moves.</strong> (1) Deploy the build: live 16 to about 119 as shown. (2) Answer decisions 1 to "
        "11 so the samples become facts: confirmed 75 rises toward 119. (3) Photograph the real cabin on its first site: "
        "First screen and Visual design to 8, cabin page to 9, about +3. Then real reviews after the first stays, about +5.",
    ] + prev["items"]
    data["summary"]["rerate"] = {
        "title": f"Re-rated 3 December 2026 (not deployed): design round adds no points. Build {sum(shown)} as shown "
                 f"({ordinal(rank)} of the top {n}), {sum(confirmed)} on confirmed facts ({ordinal(conf_rank)} of {n}). Live score stays 16.",
        "items": items,
    }

    before_now = {c["d"]: c["now"] for c in data["improve"]}
    for card in improve:
        card["acts"] = card["acts"] + NEW_ACTS.get(card["d"], [])
    data["improve"] = improve
    data["improve_intro"] = (
        "Each card says what the build does today, every action with its status (finished, with its date, or waiting on the owner), "
        f"and who does it best. Code lives in {C('Sthenara_FE')} (front end, dev branch) and {C('Sthenara_BE')} (back end). "
        f"Full detail of the 2 December round: <a href=\"{BUILD_REPORT}\">Sthenara Site Build report</a>."
    )

    data["pages"] = build["pages"]
    for p in data["pages"]["items"]:
        if p["path"] == "/":
            p["has"] = ["Full-width hero: headline, drive time, who it is for, one Book button",
                        "Where / What / From across all sites and cabins: 10 sites, 5 cabins on wheels, from ₱4,500",
                        "How a stay works; the stay in short",
                        "Five cabins, all on wheels: the cabin type cards, linking to each cabin's page",
                        "\"Places a cabin on wheels can go\" concept strip: drag with the mouse or swipe",
                        "Where you'll stay: region filter and 4 large site cards with maps, \"See all 10 sites\"",
                        "Before you go link"]
        if p["path"] == "/about":
            p["has"] = p["has"] + [f"30-image concept gallery: filter by setting, full-screen viewer ({DATE})"]

    # Information matrix: add the build (as shown) as the second column; the first stays live.
    cols = data["info"]["columns"]
    data["info"]["columns"] = [cols[0], "Sthenara build"] + cols[1:]
    for row, v in zip(data["info"]["rows"], rr["info_as_shown"]):
        row[1] = [row[1][0], v] + row[1][1:]

    fix_status = [
        ("Avoided", "\"Book\" is the only booking label in the build (six Book buttons in the code, no other wording)."),
        ("Avoided", f"\"From ₱5,000 per night for 2\" (a tagged sample) shows on cards, the location page and the phone bar."),
        ("Avoided", "Sticky phone header [Menu] [Ask] [Sthenara] [Book]; a bottom Book bar on the location page."),
        ("Avoided", "Deposit (sample: 50% by GCash or bank transfer), rebooking and weather rule beside Book."),
        ("Avoided", f"Every fact comes from {C('src/content/site.ts')} and is rendered from there."),
        ("Avoided", "The location page has its own \"This cabin can move\" section."),
        ("Avoided", f"Every field has a visible label above it ({C('src/components/ui/Field.tsx')})."),
        ("Checked 2 Dec", "Every page was checked at 390 px on 2 December; not re-checked after the 3 December design round."),
        ("Not checked", "No proofreading pass on the final copy yet; place names live in one data file."),
        ("Avoided", "The home first screen holds no promotion; there is no gift or voucher on the home page."),
    ]
    for f, (status, note) in zip(data["fixes"], fix_status):
        f["status"] = f"{status} ({DATE})" if status == "Avoided" else status
        f["fix"] = f["fix"] + f" <em>Build: {note}</em>"
    data["fixes_intro"] = (
        "Traps the benchmark sites fell into, each with where it would sit on Sthenara's site and how to avoid it. "
        "The status says whether the build avoids it, checked in the code on 3 December 2026."
    )

    data["decisions"].append({
        "status": "Open",
        "topic": "13. Concept images in public",
        "note": "The site now shows 30 concept images of towable cabins in different designs, each labelled \"Concept\". "
                "May they stay public until real photos exist, or should they be cut to the few that look like the real cabin?",
    })

    data["method"].append(
        "Copy protection (3 Dec) deters casual copying only: page text stays in the HTML. It does not affect the scores."
    )
    data["method"].append(
        "3 December 2026, sites and map round: Place cards and Location were re-rated from the code and the production build. "
        "Both moves rest on sample sites and estimated positions, so they count only toward the score once the samples are confirmed."
    )
    data["method"].append(
        "3 December 2026: the build was re-rated from its code and production build only. Checks: TypeScript, ESLint, "
        "112 unit tests, the never-print name check, next build, and the built HTML of /, /about and the location page. "
        "No browser or phone screenshots were taken this round (owner's preference), so Mobile was not re-checked."
    )
    return layout_3dec(data, rr, before_now, rank, conf_rank, n)


# ---------------------------------------------------------------------------
# Second 3 Dec pass (owner request): shorter summary, before/after scorecard and
# cards, updated pages, Sthenara columns in the information table, and a proposed
# answer for every open owner decision, written to Philippine government rules.
# ---------------------------------------------------------------------------

# Proposed answers for now. They match the samples already on the site (src/content/site.ts)
# unless a government rule asks for more. Legal points were cross-checked on 3 Dec 2026;
# each says which office to confirm with.
PROPOSALS = {
    "1. Main guest": ("Couples and small groups (barkada, families up to 4) from Metro Manila. This is what the site shows now.", None),
    "2. Region and first site": ("One site in Tanay, Rizal, about 2 hours from Manila, with 6 cabins. Rizal is the closest highland to Manila and the market check found local cabin rivals there. The site also shows nine planned areas as samples (Benguet, Batangas, Zambales, Aurora, Palawan, Cebu, Bohol, Bukidnon, Davao): keep, change or remove each one.",
        "Before guests stay, the site needs a barangay clearance and the municipality's business (Mayor's) permit under the Local Government Code (RA 7160), plus the Bureau of Fire Protection's fire safety inspection. Ask the municipal business permit office for its order of steps."),
    "3. Land": ("Lease from private landowners with a written lease, and keep the \"Host a Sthenara cabin\" page for finding more sites.",
        "Ask the municipal planning office whether the land's zoning allows tourist accommodation (a locational or zoning clearance) before placing cabins."),
    "4. Cabin spec": ("Five types, all on trailers and towed by truck: Gable (2 guests, 20 m²), Panorama (2, 22 m²), Barrel (2, 16 m²), Loft (4, 24 m², needs a light truck), Basalt (2-3, 20 m²). The Gable is the standard: private toilet and hot shower, kitchenette, aircon, mains power with a backup battery, mobile signal, no Wi-Fi. Replace with the maker's figures; keep, change or drop each type.",
        "Fit smoke detectors and a fire extinguisher in every cabin; the fire safety inspection checks for them."),
    "5. Rates": ("₱5,000 a night for 2 on weekdays, ₱6,000 on weekends and holidays, ₱500 per extra guest. Prices shown include all taxes and fees.",
        "Seniors (RA 9994) and persons with disability (RA 10754) get a 20% discount and VAT exemption on lodging for their own use. Say so on the rate card and at booking. VAT registration applies above ₱3,000,000 a year in gross sales; ask the accountant which tax applies below that."),
    "6. Booking method": ("Inquiry on the site (already working, with a reference number), then confirmation by Messenger or Viber, payment by GCash or bank transfer. An own booking engine can come later.",
        "Issue a BIR-registered sales invoice for every stay; under the Ease of Paying Taxes Act (RA 11976) the invoice is the main document for a sale. Register the business with DTI (sole owner) or SEC (company) and with the BIR first."),
    "7. Deposit, cancellation, weather rebooking": ("50% deposit to confirm. Free rebooking with 7 days' notice. Free rebooking, or a refund, when PAGASA raises Tropical Cyclone Wind Signal No. 1 or higher for the site's province on any day of the stay.",
        "PAGASA's wind signals run from No. 1 to No. 5. Print the terms beside the Book button and in the invoice, so the guest agrees before paying."),
    "8. Exact location before booking?": ("Show the approximate area before booking; send the exact pin and directions 3 days before the stay.", None),
    "9. How often cabins move": ("A cabin stays at a site for at least one season (about 6 months). Guests booked across a move are told by message at least 14 days ahead and offered another site or a full refund.",
        "A cabin towed on public roads needs its trailer registered with the LTO; check the trailer's vehicle category with the LTO. Moving it is the supplier's or a licensed hauler's job."),
    "10. What sets Sthenara apart": ("The four promises no Philippine rival makes: the drive time from Manila on every card, the full cabin spec, deposit and refund terms stated in pesos, and real guest reviews on Sthenara's own site.", None),
    "11. Brand kit and voice": ("Approve the proposed kit as it stands on the site: the STHENARA wordmark (crest removed on 3 Dec), with \"CABIN STAYS · PHILIPPINES\" in the footer, Basalt and Lagoon colours, Newsreader and Figtree type, and the voice rules.", None),
    "12. Blocked sites": ("Leave AutoCamp and the Design Hotels inner pages unscored. Nineteen sites are enough to set the targets.", None),
    "13. Concept images in public": ("Keep them until real photos exist, each labelled \"Concept\", and replace them one by one as the photo shoot delivers.", None),
}

GOV_DECISIONS = [
    {"status": "Open", "topic": "19. Browser-tab and home-screen icon",
     "note": "The crest was removed from the site's logos on 3 Dec, but the tiny square icons (browser tab, phone home screen) still use it; the wide wordmark does not fit a square.",
     "proposal": "Keep the crest for these two icons only, or choose a serif S on the dark tile, or the small sunrise alone.",
     "gov": None},
    {"status": "Open", "topic": "18. Map provider before launch",
     "note": "The map runs on Leaflet 2 (a beta, 2.0.0-beta.5). The default street map uses OpenStreetMap's own tiles, as in the owner's snippet of 3 Dec; the Satellite view uses Esri World Imagery and the Terrain view OpenTopoMap. All three allow light use only, not heavy commercial traffic.",
     "proposal": "Keep OpenStreetMap tiles for the draft. Before launch, switch to a provider with a key and commercial terms (MapTiler or Stadia Maps, both with a free tier), keep the OpenStreetMap credit, and move to the stable Leaflet 2.0 release when it ships.",
     "gov": None},
    {"status": "Open", "topic": "14. DOT accreditation",
     "note": "Accommodation is a primary tourism enterprise, so DOT accreditation is required.",
     "proposal": "Apply to the Department of Tourism once the business permit is issued, and show the accreditation number in the footer when it arrives.",
     "gov": "Tourism Act of 2009 (RA 9593): accreditation is mandatory for primary tourism enterprises, which include accommodation establishments. Apply through the DOT regional office."},
    {"status": "Open", "topic": "15. Business registration and permits",
     "note": "The site already names a business that receives payment (sample: \"Sthenara Stays\").",
     "proposal": "Register the name with DTI or the company with SEC, then BIR (Certificate of Registration and invoices), then the barangay clearance and the municipal business permit with the fire safety inspection.",
     "gov": "Local Government Code (RA 7160) for the business permit; Fire Code (RA 9514) for the BFP fire safety inspection; BIR registration before the first sale."},
    {"status": "Open", "topic": "16. Senior citizen and PWD discount",
     "note": "Not shown on the site yet.",
     "proposal": "Add one line to the rate card and the booking check step: \"Seniors and persons with disability: 20% off and VAT-exempt on your own share of the stay. Bring your ID.\"",
     "gov": "RA 9994 (Expanded Senior Citizens Act) and RA 10754 (PWD benefits): 20% discount and VAT exemption on hotels and similar lodging establishments, for the holder's own use."},
    {"status": "Open", "topic": "17. Privacy notice on the forms",
     "note": "The inquiry, groups and host forms collect names, phone numbers and emails, and there is no privacy notice yet.",
     "proposal": "Add a short notice under each form and a /privacy page: what is collected, why (to answer the inquiry and run the stay), how long it is kept, and who to contact to see or delete it.",
     "gov": "Data Privacy Act of 2012 (RA 10173): tell people how their personal data is used and process it on a lawful basis. The National Privacy Commission enforces it."},
]


def layout_3dec(data, rr, before_now, rank, conf_rank, n):
    shown, confirmed = rr["as_shown"], rr["confirmed"]
    data["sites"][0]["name"] = "Sthenara before"

    # Scorecard and improvement cards: before (1 Dec, no site) and now (3 Dec build).
    data["compare"] = {
        "after_label": "Sthenara now",
        "potential_label": "Once the samples are confirmed",
        "after": shown,
        "confirmed": confirmed,
        "before_note": "1 Dec: no site yet, 1 on every dimension",
        "before_now": {str(k): v for k, v in before_now.items()},
        "intro": "Sthenara against the 19 other sites, before and now. \"Sthenara before\" is 1 December, when no site existed; it is also the live score until the build is deployed. \"Sthenara now\" is the 3 December build scored on confirmed facts only: that is the real score. The striped part of its bar is what the sample values on the site (rates, site, cabin spec, terms) would add once the owner confirms them; it is not a fact yet. Click a column heading to sort.",
    }

    # Shorter summary.
    data["summary"]["gaps"] = [
        {"title": "Samples are not facts yet.", "text": f"On confirmed facts the build scores {sum(confirmed)} ({ordinal(conf_rank)} of {n}). Confirming the samples through the decisions below would take it to {sum(shown)} ({ordinal(rank)} of {n})."},
        {"title": "Not deployed.", "text": "The live score stays 16 until the build goes online."},
        {"title": "Photos and reviews.", "text": "Real photos lift First screen and Visual design to 8; real reviews are the only way to lift Trust and proof from 2."},
    ]
    others = data["sites"][1:]
    lead = [d["name"].lower() for i, d in enumerate(data["dimensions"])
            if confirmed[i] >= max(o["scores"][i] for o in others)]
    lead_s = [d["name"].lower() for i, d in enumerate(data["dimensions"])
              if shown[i] >= max(o["scores"][i] for o in others)]
    data["summary"]["strengths"] = (
        f"On confirmed facts, {len(lead)} of 16 dimensions are already level with or ahead of the best other site "
        f"({', '.join(lead)}). Once the samples are confirmed that becomes {len(lead_s)} of 16."
    )
    data["summary"]["rerate"] = {
        "title": f"Re-rated 3 December 2026: confirmed facts still {sum(confirmed)}; with samples {sum(shown)}",
        "items": [
            "Later on 3 December (no score moves; site and polish changes): the crest was removed from the header, footer and "
            "share-image logos (wordmark only); the cabin page opens on the five cabins; Before you go lost its jump links and has a "
            "new intro; each location page has a much larger map; location cards lost their number badges; the home page's concept "
            "strip can be dragged with the mouse or swiped; the duplicate Book in the location site bar is gone; group packages are "
            "clickable and switch the numbers below them; copying page text and dragging images is blocked on every page except "
            "form fields, the inquiry reference and contact details. Groups and events stays at 8: the numbers were already shown.",
            "Rates section removed from /the-cabin (owner, 3 Dec): Rates and offers stays at 8 with samples, since from-prices remain on every location card and page, every cabin type and the /book total, and the Flexible and Saver rate types remain on /before-you-go; the weekday offer is no longer shown anywhere, so the information row \"Offers page with plain terms\" drops to missing.",
            "Design round: full-width hero, scroll motion on every page and a 30-image concept gallery. No score moved: First screen and Visual design need real photographs to reach 8.",
            "Sites, map and cabin types round: " + " ".join(t for _, t in MAP_MOVES.values()) + " Neither move counts as a fact until the owner names real sites (decision 2).",
            f"Next: answer the decisions below (facts {sum(confirmed)} toward {sum(shown)}), deploy (live 16 up to the facts score), then a photo shoot. Detail of the 2 December round: <a href=\"{BUILD_REPORT}\">Sthenara Site Build report</a>.",
        ],
    }

    # Pages: what is built, what is not.
    pages = data["pages"]
    pages["title"] = "Pages: built and still to build"
    pages["intro"] = ("Nine pages are built in " + C("Sthenara_FE") + " (dev branch, not deployed); two are still to build. "
                      "Use the filters to see each group. Values the owner has not given are tagged samples.")
    for p in pages["items"]:
        built = p["path"] != "/gift"
        p["built"] = built
        p["status"] = "Built 2 Dec" + (", updated 3 Dec" if p["path"] in ("/", "/the-cabin", "/about", "/locations/<site>", "/locations", "/before-you-go", "/groups") else "") if built else "Not built"
        p["name"] = p["name"].replace(" (not built)", "")
        if p["path"] == "/the-cabin":
            p["has"] = ["Opens on \"Five cabins, all on wheels\" (one heading; the repeated title block was merged in)",
                        "Five cabin types, all on wheels and towed by truck, as cards linking to their pages",
                        "How cabins move",
                        "Removed at the owner's request (3 Dec): photos, spec, inventory, limits and floor plan (now on each type's page), and the Rates section with the weekday offer"]
        if p["path"] == "/locations":
            p["has"] = ["Ten sites across the Philippines (one open, nine planned areas, samples)",
                        "Region filter: Luzon, Visayas, Mindanao",
                        "Large cards, two to a row, with a bigger photo (number badges removed, 3 Dec)",
                        "A real map of its own approximate area on every card (OpenStreetMap street map)",
                        "The country-wide map was removed at the owner's request (3 Dec)"]
        if p["path"] == "/locations/<site>":
            p["has"] = p["has"] + ["Large real map of the approximate area, nearly full width and most of the screen tall (3 Dec)",
                                   "Site bar: name, map, call and short terms; Book only in the header, so it is not shown twice (3 Dec)"]
        if p["path"] == "/before-you-go":
            p["has"] = p["has"] + ["New intro: \"Read this before you pack…\"; the row of jump links was removed (3 Dec)"]
        if p["path"] == "/groups":
            p["has"] = p["has"] + ["Clickable packages: choosing one switches guests per cabin, price per guest, minimum stay, "
                                   "whole-site use, extra guests, rebooking, lead time and the cabins box (3 Dec)"]
    pages["items"].insert(2, {
        "tier": 1, "name": "Cabin type pages (5)", "path": "/the-cabin/<type>", "built": True, "status": "Built 3 Dec",
        "why": "Guests compare unit types before they book; the top sites give each type its own page.",
        "has": ["Gable, Panorama, Barrel, Loft and Basalt, all on wheels and towed by truck",
                "Large gallery, sleeps, beds, floor area, bathroom, kitchen, cooling, from-price",
                "\"On wheels\" table: trailer size, axles, weight, what tows it, set-up, LTO registration",
                "A to-scale floor plan of its own (glass wall, porthole, loft, daybed or deck), with wheels and tow bar",
                "Where it stands (site links) and the other cabin types"],
        "refs": "Unit-type pages of the top benchmark sites (cabin, tent and room pages)",
    })
    pages["items"].insert(3, {
        "tier": 2, "name": "Planned area pages (9)", "path": "/locations/<area>", "built": True, "status": "Built 3 Dec",
        "why": "One page per planned area, in the same layout as the open site, so guests can read about an area before it opens.",
        "has": ["Planned-area banner: not open yet, ask about it now", "Concept photo, fact strip, real map of the approximate area",
                "Every detail filled with a sample for now (owner, 3 Dec): cabins, rate, roads, transport, pick-up, real nearby places with estimated times, food; directions are sent before the stay",
                "\"Ask about this area\" in place of Book; not offered in the booking form"],
        "refs": "Same template as /locations/first-site",
    })
    pages["items"].insert(5, {
        "tier": 1, "name": "Privacy notice", "path": "/privacy", "built": False, "status": "Not built",
        "why": "The forms collect names, phone numbers and emails; the Data Privacy Act (RA 10173) asks for a notice (decision 17).",
        "has": ["What is collected and why", "How long it is kept", "Who to contact to see or delete it", "A short version under each form"],
        "refs": "Not scored in this benchmark; a legal requirement for Sthenara (decision 17)",
    })

    # Information table: Sthenara before and now side by side.
    info = data["info"]
    info["columns"][0] = "Sthenara before"
    info["columns"][1] = "Sthenara now"
    info["own_cols"] = 2
    info["sample_rows"] = rr["sample_rows"]
    now = [r[1][1] for r in info["rows"]]
    full, part, miss = now.count(2), now.count(1), now.count(0)
    info["intro"] = (f"Each row is one piece of information a guest looks for. On 1 December Sthenara showed none of the {len(now)}. "
                     f"The build now shows {full} clearly, {part} partly and {miss} not at all; an \"s\" marks a row shown with a sample value. "
                     "Both Sthenara columns are shaded.")

    # Owner decisions: a proposed answer for now on every open item, plus the government items.
    for d in data["decisions"]:
        if d["status"] == "Open" and d["topic"] in PROPOSALS:
            d["proposal"], gov = PROPOSALS[d["topic"]]
            if gov:
                d["gov"] = gov
    data["decisions"] += [{k: v for k, v in d.items() if v is not None} for d in GOV_DECISIONS]
    num = lambda d: int(d["topic"].split(".")[0]) if d["topic"].split(".")[0].isdigit() else 0
    data["decisions"].sort(key=num)  # settled items (no number) first, then 1, 2, ... in order
    data["decisions_intro"] = ("Answer by number. Settled items are the owner's answers of 1 December 2026. Every open item now carries a "
                               "proposed answer to use for now, matching the samples on the site and the Philippine rules that apply; "
                               "the owner confirms or changes each one. Legal points are a starting list, not legal advice: confirm them "
                               "with the office named, or an accountant or lawyer.")
    return data
