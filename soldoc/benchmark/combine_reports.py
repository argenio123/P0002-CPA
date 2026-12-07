"""One report instead of two (owner, 4 Dec 2026): "Sthenara Site Benchmark and Build".

Reads the finished benchmark data (report-data.json, from build.sh) and the finished build-report data
(build-report-data-2026-12-03.json, from update_build_2026_12_03.py) and writes combined-report-data.json.
Rules: sections both reports share are taken once; where they differ, the newer build-report version is used
(improve, market, pages), and nothing is dropped where each holds its own content (summary gaps and box, fixes,
method). Run build_all.sh to rebuild everything and the combined page.
"""
import json
from pathlib import Path

HERE = Path(__file__).parent
bench = json.loads((HERE / "report-data.json").read_text(encoding="utf-8"))
build = json.loads((HERE / "build-report-data-2026-12-03.json").read_text(encoding="utf-8"))

data = json.loads(json.dumps(bench))  # shared sections come from here

# --- Title and opening
data["meta"] = {
    "title": "Sthenara Site Benchmark and Build",
    "lede": (
        "Sthenara will rent stays in cabins on wheels across the Philippines. Its site is built in <code>Sthenara_FE</code> "
        "(Next.js, dev branch, not deployed). This report scores 19 cabin-stay and Marriott brand websites, with Postcard "
        "Cabins as the site to beat; tracks what the build has fixed, what meets its target and what still needs the "
        "owner's facts, real photographs or real reviews; and lists every change by the day it was made."
    ),
    "run_note": (
        "Research run 1 December 2026; the build read and re-rated on 2, 3 and 4 December 2026 from the Sthenara_FE dev "
        "branch against the same anchors and evidence. Notes, screenshots and sources are in soldoc/benchmark/research/. "
        "Scores out of 160. Combined on 4 December 2026 from the Site Benchmark and the Site Build reports."
    ),
}

# --- Summary: the build report's "What is fixed" box, plus the benchmark's next steps; both sets of gaps; both strengths
bs, ss = bench["summary"], build["summary"]
next_steps = [i for i in bs["rerate"]["items"] if i.lstrip().startswith("Next:")]
data["summary"]["rerate"] = {"title": ss["rerate"]["title"], "items": ss["rerate"]["items"] + next_steps}
gaps = {g["title"]: g for g in bs["gaps"]}
samples = gaps.get("Samples are not facts yet.")
if samples:
    samples = dict(samples, text=samples["text"] + " Targets: 130/160, 12 of 16 met.")
data["summary"]["gaps"] = [g for g in (samples, gaps.get("Not deployed.")) if g] + [
    g for g in ss["gaps"] if g["title"] not in gaps
]
data["summary"]["strengths"] = f'{bs["strengths"]} {ss["strengths"]}'

# --- Newer build-report versions
for key in ("improve", "market", "pages"):
    data[key] = build[key]
data["improve_intro"] = f'{bench["improve_intro"]} {build["improve_intro"]}'

# The departure-city filter was built on 4 December: mark it done in the place-cards card.
for card in data["improve"]:
    for i, act in enumerate(card.get("acts", [])):
        if "departure-city chips a real filter" in act:
            card["acts"][i] = (
                "<strong>Done 4 Dec.</strong> A departure-city filter on /locations and the home page: From Manila, "
                "Cebu, Davao, Cagayan de Oro or Baguio keeps the sites with a sensible trip from that city, nearest "
                "first, and each card shows the trip; region and city sit in one filter bar of two dropdowns. "
                "<code>src/content/areas.ts</code> (routes), <code>src/components/locations/LocationsExplorer.tsx</code>. "
                "Like Unyoked's \"Escape From\" city pages "
                '(<a href="https://bookings.unyoked.co/au/sydney">bookings.unyoked.co/au/sydney</a>).'
            )

# --- Fixes: the build's own fixes first, then the traps on the benchmark sites and whether the build avoids them
data["fixes"] = build["fixes"] + bench["fixes"]
data["fixes_intro"] = (
    "Two lists in one table. First, the problems found while building and fixed, newest first (the 3 December "
    "fixes, then the 17 audit findings fixed on 2 December). Then the traps the benchmark sites fell into, each with "
    "where it would sit on Sthenara's site and whether the build avoids it (checked in the code on 3 December 2026)."
)

# --- Method: every note from both, the benchmark's first
seen, method = set(), []
for m in bench["method"] + build["method"]:
    if m not in seen:
        seen.add(m)
        method.append(m)
data["method"] = method

# --- Website-only scorecard (owner, 7 Dec 2026) -----------------------------------------------------------------
# One Sthenara score: the website as built (pages, layout, images, booking flow, speed). Nothing that depends on
# people is scored or listed: no owner answers, real photos, videos, guest reviews, DOT accreditation, or legal review
# of the privacy policy and terms.
import re as _re
HUMAN = _re.compile(
    r"Waiting on the owner|real photo|photograph|photo shoot|video|real review|guest review|first stays|"
    r"DOT|accreditation|lawyer|legal review|owner's facts|owner approve|the owner confirms|answer the decisions|"
    r"Replace the samples|samples are confirmed|confirmed facts|deploy|not deployed|real phone|Airbnb",
    _re.I,
)
cmp_ = data["compare"]
cmp_["mode"] = "website"
cmp_["confirmed"] = list(cmp_["after"])  # the website as built
cmp_["after_label"] = "Sthenara now (website)"
cmp_["now_label"] = "Now (4 Dec build)"
cmp_["before_note"] = "1 Dec: no website yet, 1 on every area"
cmp_["intro"] = (
    "Sthenara against the 19 other sites, before and now. \"Sthenara before\" is 1 December, when no website existed. "
    "\"Sthenara now\" scores the website as built on 4 December 2026: its pages, layout, images, booking flow and "
    "speed, judged the same way as every other site. Nothing that depends on people is part of this score. "
    "Click a column heading to sort."
)
shown = cmp_["after"]
others = data["sites"][1:]
best_by_dim = [max(o["scores"][i] for o in others) for i in range(len(shown))]
dims = [d["name"] for d in data["dimensions"]]
ahead = [dims[i] for i in range(len(dims)) if shown[i] > best_by_dim[i]]
level = [dims[i] for i in range(len(dims)) if shown[i] == best_by_dim[i]]
behind = [(dims[i], shown[i], best_by_dim[i]) for i in range(len(dims)) if shown[i] < best_by_dim[i]]
total = sum(shown)
rank = 1 + sum(1 for o in others if sum(o["scores"]) > total)
best_site = max(others, key=lambda o: sum(o["scores"]))

data["meta"]["lede"] = (
    "Sthenara will rent stays in cabins on wheels across the Philippines. Its website is built in <code>Sthenara_FE</code> "
    "(Next.js, dev branch, not online yet). This report scores the website against 19 cabin-stay and Marriott brand "
    "websites, with Postcard Cabins as the site to beat, on the website alone: pages, layout, images, booking flow and "
    "speed. It lists every change by the day it was made."
)
data["summary"]["rerate"] = {
    "title": f"The website as built, 4 December 2026: {total}/160, {rank}{'st' if rank == 1 else 'th'} of 20 (best other site {sum(best_site['scores'])})",
    "items": [i for i in data["summary"]["rerate"]["items"] if not HUMAN.search(i)],
}
data["summary"]["gaps"] = [
    {"title": f"Ahead of the best site in {len(ahead)} areas.", "text": ", ".join(ahead) + "."},
    {"title": f"Level with the best site in {len(level)} areas.", "text": ", ".join(level) + "."},
    {"title": f"Behind the best site in {len(behind)} areas.", "text": "; ".join(f"{n} {a} vs {b}" for n, a, b in behind) + "."},
]
data["summary"]["strengths"] = (
    f"Scored on the website alone, Sthenara is {rank}{'st' if rank == 1 else 'th'} of 20 with {total}/160, "
    f"{total - sum(best_site['scores'])} points ahead of {best_site['name']} ({sum(best_site['scores'])}); "
    f"it was last with 16 on 1 December, before the website existed."
)
for card in data["improve"]:
    card["acts"] = [a for a in card.get("acts", []) if not HUMAN.search(a)]
data["improve_intro"] = (
    "Each card says what the website does today and every action done on it, with its date, and who does it best. "
    "Scores are for the website as built. Code lives in <code>Sthenara_FE</code> (front end, dev branch)."
)
data["decisions"] = []  # owner decisions (registration, DOT, legal review, owner facts) are left out of this view
data["decisions_intro"] = ""


def _scrub(text):
    """Drop the sentences of a card or note that are about people-dependent work; keep the rest."""
    parts = _re.split(r"(?<=[.;])\s+(?=[A-Z<])", text)
    kept = [x for x in parts if not HUMAN.search(x)]
    return " ".join(kept).strip()


for card in data["improve"]:
    if card.get("now"):
        card["now"] = _scrub(card["now"]) or "Built on the website."
data["method"] = [m for m in (_scrub(x) for x in data["method"]) if m]
data["fixes"] = [f for f in data["fixes"] if not HUMAN.search(f.get("problem", "") + " " + f.get("fix", ""))]

# --- Design tasks 22 onward (owner, 7 Dec 2026: "what are the other tasks needed to improve the design based on the
# top 20 ... start from number 22"). Tasks 1-21 are the owner's own list; these follow it without repeating it. Website
# work only: no photos, videos, reviews, registration or accreditation, no 360-degree view (owner: do not add) and no
# map library upgrade (owner: do not add).
T = lambda n, task, where, src, area, pri: {"n": n, "task": task, "where": where, "from": src, "area": area, "priority": pri}
data["design_tasks"] = {
    "intro": (
        "Tasks 1 to 21 are on the owner's list. These follow on from 21: design work on the website only, each taken "
        "from what the best of the 19 other sites does, or going past them where none does it. They aim first at the "
        "six areas where Sthenara is still behind the best site (First screen, Place cards, Experiences and dining, "
        "Trust and proof, Visual design, Brand story). Left out on purpose: a 360&deg; view and the map library upgrade "
        "(owner: do not add), and anything that needs people, such as real photos or reviews."
    ),
    "items": [
        T(22, "A one-question trip finder on the home page, “How far do you want to go?” (under 3 hours, half a day, a flight away), that filters the place cards under it.",
          "New <code>src/components/home/TripFinder.tsx</code>; <code>src/components/home/FirstSite.tsx</code>",
          "Unyoked: one “how far do you want to travel” question on its home page", "First screen (7 vs 8)", "Build first"),
        T(23, "A stay search bar on the home hero with a label above each field (Where, Dates with the night count, Guests) that opens /book with those answers filled in.",
          "<code>src/components/home/Hero.tsx</code>, new <code>HeroSearch.tsx</code>; <code>src/app/book/page.tsx</code> reads them",
          "The Ritz-Carlton: “DATES (1 NIGHT)” labels; Postcard Cabins: a label above every search field", "First screen (7 vs 8), Booking entry", "Build first"),
        T(24, "One map of all ten areas beside the list on /locations: pointing at a card lights up its area on the map, and tapping an area scrolls to its card.",
          "<code>src/components/locations/LocationsExplorer.tsx</code>, <code>src/components/locations/AreaMap.tsx</code> (all-sites view)",
          "Unyoked: “Escape From” city pages with a clustered map", "Place cards (8 vs 9)", "Build first"),
        T(25, "A “A day here” block on each location page: morning, afternoon and evening, built from the Nearby list, the food answer and the grill.",
          "<code>src/app/locations/[site]/page.tsx</code>, values in <code>src/content/site.ts</code> and <code>src/content/areas.ts</code>",
          "Trailborn and The Ritz-Carlton: things-to-do pages per property", "Experiences and dining (7 vs 8)", "Build first"),
        T(26, "One photo style across the site: the same warm colour grade on every concept image and one crop per slot (cards 4:5, wide bands 16:9, heroes 3:2).",
          "<code>public/images/concept/</code> (re-export), the image slots in <code>src/components/</code>",
          "Postcard Cabins: the same photo style everywhere (cabin, fire pit, view through the bed window)", "Visual design (7 vs 9)", "Build first"),
        T(27, "A “How we look after you” band on the home page and /book: four short promises with icons (no payment until we confirm, free rebooking for a typhoon signal, a reply the same day, senior and PWD discount), from the existing terms.",
          "New <code>src/components/home/Promises.tsx</code>; <code>src/app/book/page.tsx</code>",
          "Unplugged: plain promises printed at its booking box", "Trust and proof (2 vs 8)", "Build first"),
        T(28, "Compare the five cabin types side by side on /the-cabin: sleeps, floor area, beds, loft, trailer length, from-price and who each suits.",
          "New <code>src/components/cabin/CompareTypes.tsx</code> in <code>src/app/the-cabin/page.tsx</code>",
          "The Ritz-Carlton: room list with one spec line and size; Huttopia: floor area and bed sizes per cabin", "Cabin and room pages (level, 9)", "Build next"),
        T(29, "A plain four-icon “What's included” row on each cabin type page (bed and linen, hot shower, kitchenette, grill on the deck), not clickable, like the Inside section.",
          "<code>src/app/the-cabin/[type]/page.tsx</code>, under the statement",
          "Postcard Cabins: four-icon “What's included” row; Under Canvas: “SLEEPS / BATHROOM / GREAT FOR” row", "Cabin and room pages (level, 9)", "Build next"),
        T(30, "Today's weather, the next three days, and sunrise and sunset times on each location page, from a free forecast service.",
          "New <code>src/components/locations/Weather.tsx</code> in <code>src/app/locations/[site]/page.tsx</code>",
          "Goes past the set: Huttopia and Under Canvas give only a fixed climate or season note", "Experiences and dining (7 vs 8)", "Build next"),
        T(31, "A “Tell me when it opens” sign-up on each planned area's page, saved like the inquiries, beside the waiting notes.",
          "New <code>src/components/locations/NotifyMe.tsx</code>; <code>src/app/api/</code>",
          "Goes past the set: no site lets guests follow a site that is not open yet", "Place cards (8 vs 9)", "Build next"),
        T(32, "A field guide page, /guide, with five short illustrated guides: how a cabin on wheels moves, packing for the highlands, a first night without Wi-Fi, cooking on the grill, and getting there by public transport.",
          "New <code>src/app/guide/</code>; footer and Before you go link to it",
          "Unyoked: a field guide for guests; Unplugged and Unyoked score 8 on Brand story", "Brand story (7 vs 8)", "Build next"),
        T(33, "One line-icon set (same stroke, Lagoon) used for facts, steps, policies, the included row and the footer, in place of the mixed dots and symbols.",
          "New <code>src/components/ui/Icon.tsx</code> (move the About icons there)",
          "The Ritz-Carlton and Ritz-Carlton Reserve: one consistent icon and type system (Visual design 9)", "Visual design (7 vs 9)", "Build next"),
        T(34, "After “Send inquiry”: “Add to calendar” (check-in 2 PM, check-out 11 AM) and a printable stay summary with the reference.",
          "<code>src/components/book/Handoff.tsx</code>, new <code>src/lib/ics.ts</code>",
          "Trailborn: exact times in its FAQ; Postcard Cabins: a three-step arrival explainer", "Booking entry (level, 8)", "Later"),
        T(35, "A “Which cabin suits you?” picker on /the-cabin: three questions (how many guests, stairs to a loft or not, view or budget) that point to one cabin type.",
          "New <code>src/components/cabin/CabinPicker.tsx</code>",
          "Unyoked: a one-question quiz that narrows the choice", "Labels and microcopy, Cabin and room pages", "Later"),
        T(36, "Smooth page-to-page transitions: a card's photo grows into the next page's hero; off for visitors who ask for reduced motion.",
          "<code>src/app/layout.tsx</code>, cards in <code>src/components/</code> (View Transitions)",
          "Ritz-Carlton Reserve and W Hotels: polished page changes (Visual design 9 and 8)", "Visual design (7 vs 9)", "Later"),
        T(37, "A live preview on /gift: the gift card redraws as the buyer types the name, the message and the stay, and can be saved as an image.",
          "<code>src/components/gift/GiftForm.tsx</code>, new <code>GiftCardPreview.tsx</code>",
          "Goes past the set: none of the 20 previews a gift before it is sent", "Rates and offers (ahead)", "Later"),
    ],
}

(HERE / "combined-report-data.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
print(
    f'combined: {len(data["summary"]["rerate"]["items"])} summary items, {len(data["summary"]["gaps"])} gaps, '
    f'{len(data["fixes"])} fixes, {len(data["method"])} method notes, '
    f'{sum(len(d["items"]) for d in data["changelog"]["days"])} dated changes'
)
