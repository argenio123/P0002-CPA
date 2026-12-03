#!/bin/sh
# Rebuild the Sthenara benchmark page from the research notes.
# The skill's template draws the score-bar fill as an inline <span>, which ignores
# width/height, so the bars render empty. The sed line makes the fill a block.
set -e
cd "$(dirname "$0")"
python -I make_report_data.py
python -I "C:/Users/ROG/.claude/plugins/synced/adbce980-3661-495e-a98a-8d7576a51bd7_0f412de5-5f7f-4759-bc28-7a8d035633fb/site-benchmark~g2/skills/site-benchmark/scripts/build_report.py" report-data.json report.html
sed -i 's#\.bar \.fill{height:100%;#.bar .fill{display:block;height:100%;#' report.html
grep -c 'bar .fill{display:block' report.html
