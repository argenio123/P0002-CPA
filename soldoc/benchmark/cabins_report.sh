#!/bin/sh
# Build the "Sthenara Site Build" page from build-rerate.json, build-audit.json,
# build-improve.json and the research notes.
#   BUILD_INPUT_DIR  folder holding the three build-*.json inputs (default: this folder)
#   BUILD_OUT_DIR    folder for cabins-report-data.json and cabins-report.html (default: this folder)
# The skill's template draws the score-bar fill as an inline <span>, which ignores
# width/height, so the bars render empty. The sed line makes the fill a block.
set -e
cd "$(dirname "$0")"
OUT="${BUILD_OUT_DIR:-.}"
python -I make_cabins_report.py
python -I "C:/Users/ROG/.claude/plugins/synced/adbce980-3661-495e-a98a-8d7576a51bd7_0f412de5-5f7f-4759-bc28-7a8d035633fb/site-benchmark~g2/skills/site-benchmark/scripts/build_report.py" "$OUT/cabins-report-data.json" "$OUT/cabins-report.html"
sed -i 's#\.bar \.fill{height:100%;#.bar .fill{display:block;height:100%;#' "$OUT/cabins-report.html"
grep -c 'bar .fill{display:block' "$OUT/cabins-report.html"
# The template's section title assumes no site exists; this report is about a built site.
sed -i 's#<h2>Pages we need that we do not have</h2>#<h2>Pages built, and still to build</h2>#' "$OUT/cabins-report.html"
