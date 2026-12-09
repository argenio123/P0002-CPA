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

# --- The task list, 1 to 37, with status, reference from the top 20 and links (design_tasks.py, shared with the
# build report; owner 9 Dec 2026). Website work only; no 360-degree view and no map library upgrade (owner: do not add).
import sys as _sys
_sys.path.insert(0, str(Path(__file__).parent))  # python -I leaves this folder off the path
from design_tasks import DESIGN_TASKS_SECTION

data["design_tasks"] = DESIGN_TASKS_SECTION

(HERE / "combined-report-data.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
print(
    f'combined: {len(data["summary"]["rerate"]["items"])} summary items, {len(data["summary"]["gaps"])} gaps, '
    f'{len(data["fixes"])} fixes, {len(data["method"])} method notes, '
    f'{sum(len(d["items"]) for d in data["changelog"]["days"])} dated changes'
)
