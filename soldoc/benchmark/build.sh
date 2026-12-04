#!/bin/sh
# Rebuild the Sthenara benchmark page from the research notes.
# The skill's template draws the score-bar fill as an inline <span>, which ignores
# width/height, so the bars render empty. The sed line makes the fill a block.
set -e
cd "$(dirname "$0")"
python -I make_report_data.py
python -I build_custom.py report-data.json report.html
sed -i 's#\.bar \.fill{height:100%;#.bar .fill{display:block;height:100%;#' report.html
grep -c 'bar .fill{display:block' report.html
