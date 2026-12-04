"""Bring the "Sthenara Site Build" report up to 3 December 2026.

    python -I update_build_2026_12_03.py      (run from soldoc/benchmark/, after make_report_data.py)

Reads build-report-data.json (the 2 December build round, as published) and the benchmark's 3 December data
(report-data.json, built by make_report_data.py + update_2026_12_03.py), and writes
build-report-data-2026-12-03.json. Scores, pages, information rows and decisions come from the benchmark data,
so the two reports cannot disagree. Build the page with:

    python -I build_custom.py build-report-data-2026-12-03.json build-report.html
"""
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
BENCHMARK = "https://claude.ai/artifact/N514bcDKzk3ddWpTHpRcDf"

spec = importlib.util.spec_from_file_location("upd", HERE / "update_2026_12_03.py")
upd = importlib.util.module_from_spec(spec)
spec.loader.exec_module(upd)
C, DATE = upd.C, upd.DATE

build = json.loads((HERE / "build-report-data.json").read_text(encoding="utf-8"))
bench = json.loads((HERE / "report-data.json").read_text(encoding="utf-8"))
rr = upd.maps_round(json.loads((HERE / "build-rerate.json").read_text(encoding="utf-8")))
shown, confirmed, targets = rr["as_shown"], rr["confirmed"], rr["target_scores"]
met = sum(1 for a, t in zip(shown, targets) if a >= t)

data = build
data["meta"]["lede"] = (
    f"The Sthenara site build in {C('Sthenara_FE')} (Next.js, dev branch, not deployed), verified on 2 December 2026 and "
    "updated through 3 December 2026, scored against the same 19 sites as the benchmark. It records what is fixed, what "
    "meets target, and what still needs real-world evidence (photos, reviews, the owner's facts) rather than invented content."
)
data["meta"]["run_note"] = (
    "Site read on 2 and 3 December 2026 from the Sthenara_FE dev branch (local build, not deployed). Competitor scores are "
    f"from the 1 December 2026 research run. Scores out of 160. The benchmark itself: <a href=\"{BENCHMARK}\">Sthenara Site Benchmark</a>."
)

# Scores, the same way as the benchmark (owner, 3 Dec): one "Sthenara now" row on confirmed facts, with the samples
# shown as a striped extension of the same bar, and "Sthenara before" (1 Dec, no site) for comparison. The 2 Dec
# layout had a separate "as shown" row and a "confirmed facts" row competing in the ranking; both are replaced.
data["sites"] = [bench["sites"][0]] + data["sites"][2:]
data["compare"] = bench["compare"]

data["summary"]["gaps"] = [
    {"title": "Samples are not facts yet.",
     "text": f"Confirmed facts score {sum(confirmed)}/160; with the tagged samples confirmed the build scores {sum(shown)}/160 "
             f"(targets {sum(targets)}/160, {met} of 16 met). The owner decisions turn samples into facts."},
    {"title": "Real photographs close the image-led targets.",
     "text": "First screen and Visual design need approved photographs of the real cabins and sites; every picture is still a "
             "labelled concept image."},
    {"title": "Trust cannot be manufactured.",
     "text": "Trust and proof stays at 2 until real guests leave real reviews, or a linked public rating exists."},
]
data["summary"]["strengths"] = (
    f"Since 2 December: five cabin types on wheels with their own pages and floor plans, ten sites across the Philippines "
    f"with real maps, and the site-wide polish below. With samples the build now scores {sum(shown)}/160, up from 119."
)

moves = [t for _, t in upd.MAP_MOVES.values()]
later = [
    "<strong>Logo.</strong> The crest was removed from the header, footer and share-image logos at the owner's request; the "
    "STHENARA wordmark stands alone, with \"CABIN STAYS · PHILIPPINES\" in the footer. The browser-tab icon still uses the "
    "crest (decision 19).",
    "<strong>Cabins.</strong> /the-cabin opens on \"Five cabins, all on wheels\"; its standard-cabin sections, the Rates "
    "section with the weekday offer, and the jump bar were removed at the owner's request. Each type's page has its own "
    "gallery, spec, \"On wheels\" table and to-scale floor plan.",
    "<strong>Locations.</strong> Ten sites (one open, nine planned areas, all samples), a region filter, large cards with "
    "their own maps (number badges removed), a page per planned area with every detail filled as a sample, and a large map "
    "on every location page with Map, Satellite and Terrain views.",
    "<strong>Home.</strong> Full-width hero; Where / What / From across all sites and cabins; the five cabin cards; the "
    "concept strip, now draggable with the mouse or swipeable; four large site cards with a region filter.",
    "<strong>Motion and polish.</strong> Scroll reveal up and down on every page (ported from the BaseCamp site); hover "
    "lift on cards; a 30-image concept gallery on /about; one Book button on location pages (the site bar's duplicate was "
    "removed); clickable group packages that switch the numbers below them; Before you go without its jump links and with a "
    "new intro; copy protection on every page except form fields, the inquiry reference and contact details.",
]
data["summary"]["rerate"] = {
    "title": f"What is fixed, updated 3 December 2026: with samples {sum(shown)}/160, confirmed {sum(confirmed)}/160 "
             f"(targets {sum(targets)}/160; live 16, not deployed)",
    "items": [f"<strong>Scores moved on 3 Dec (with samples only).</strong> {' '.join(moves)}"]
    + later
    + ["<strong>From 2 December</strong> (as verified then):"]
    + data["summary"]["rerate"]["items"],
}

# Improvement cards: the 3 Dec actions, and 2 Dec actions the owner's later changes replaced.
SUPERSEDED = {
    3: ("Add a jump bar to /the-cabin", "Superseded 3 Dec: the jump bar was later removed with the Rates section, at the owner's request."),
    5: ("make the departure-city chips a real filter", f"Done {DATE}, differently: a region filter (Luzon, Visayas, Mindanao) on /locations and the home page."),
    6: ("Replace the sample floor plan", f"Done {DATE}, differently: each cabin type has its own to-scale floor plan on its page; real photos still wait on a shoot."),
    7: ("If there are promos", "Superseded 3 Dec: the rate card with the weekday offer was removed with the Rates section, at the owner's request."),
}
for card in data["improve"]:
    d = card["d"]
    card["acts"] = card["acts"] + upd.NEW_ACTS.get(d, [])
    if d in SUPERSEDED:
        needle, note = SUPERSEDED[d]
        card["acts"] = [a + f" <em>{note}</em>" if needle in a else a for a in card["acts"]]
NOW = {
    5: "Ten sites across the Philippines with a region filter, large cards, each with its own map and picture; nine are planned areas (samples).",
    6: "Five cabin types on wheels, each with its own page: gallery, inside facts, \"On wheels\" table and a to-scale floor plan.",
    8: "A real street, satellite and terrain map of each site's approximate area, large on every location page; real site details wait on the owner.",
    13: "Full-width hero, motion on every page, a 30-image concept gallery and the STHENARA wordmark logo; real photographs and the owner's sign-off are still needed.",
}
for card in data["improve"]:
    if card["d"] in NOW:
        card["now"] = NOW[card["d"]]

# Pages, information rows and decisions: the benchmark's 3 Dec versions.
data["pages"] = bench["pages"]
data["pages"]["title"] = "Pages built, and still to build"
data["info"] = bench["info"]
data["decisions"] = bench["decisions"]
data["decisions_intro"] = bench["decisions_intro"]

# Fixes found and fixed on 3 Dec.
data["fixes"] = [
    {"priority": "High", "status": f"Fixed {DATE}", "problem": "Map tiles did not show (grey map): React rewrote the map's container and wiped the map library's classes.",
     "where": "src/components/locations/AreaMap.tsx", "fix": "React now owns an outer frame; the map library owns an inner element."},
    {"priority": "High", "status": f"Fixed {DATE}", "problem": "Map crashed before drawing: it measured the area circles before the map had a view.",
     "where": "src/components/locations/AreaMap.tsx", "fix": "Bounds are worked out from each area's centre and radius."},
    {"priority": "Medium", "status": f"Fixed {DATE}", "problem": "Two Book buttons on location pages (header and site bar).",
     "where": "src/components/locations/SiteBar.tsx", "fix": "Book only in the header; the form already pre-selects the only bookable site."},
    {"priority": "Medium", "status": f"Fixed {DATE}", "problem": "The S monogram in the crest repeated the S of the wordmark.",
     "where": "soldoc/brand/assets/logo/make_logo.py", "fix": "Crest redrawn without a letter; later removed from the logos at the owner's request."},
    {"priority": "Low", "status": f"Fixed {DATE}", "problem": "Repeated heading on /the-cabin (\"The Sthenara cabin\" and \"Five cabins, all on wheels\").",
     "where": "src/app/the-cabin/page.tsx", "fix": "One opening block."},
    {"priority": "Low", "status": f"Fixed {DATE}", "problem": "Same concept picture twice on the home page.",
     "where": "src/components/home/SceneryStrip.tsx, src/content/cabins.ts", "fix": "Strip and card pictures no longer overlap."},
] + data["fixes"]
data["fixes_intro"] = "Fixes found while building, newest first: the 3 December fixes, then the 17 audit findings fixed on 2 December."

data["method"] = data["method"] + [
    "3 December 2026: re-rated from the code and the production build only (typecheck, lint, 124 unit tests, the never-print "
    "name check, next build, the built HTML of each page, and rendered previews of the logos and floor plans). No browser or "
    "phone screenshots (owner's preference). Moves that rest on samples count only toward the \"with samples\" score.",
]

(HERE / "build-report-data-2026-12-03.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
print("as shown", sum(shown), "confirmed", sum(confirmed), "targets met", met)
