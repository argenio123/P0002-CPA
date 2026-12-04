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

(HERE / "combined-report-data.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
print(
    f'combined: {len(data["summary"]["rerate"]["items"])} summary items, {len(data["summary"]["gaps"])} gaps, '
    f'{len(data["fixes"])} fixes, {len(data["method"])} method notes, '
    f'{sum(len(d["items"]) for d in data["changelog"]["days"])} dated changes'
)
