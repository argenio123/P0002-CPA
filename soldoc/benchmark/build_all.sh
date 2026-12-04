#!/bin/sh
# Rebuild the single Sthenara report ("Sthenara Site Benchmark and Build", owner 4 Dec 2026):
# the benchmark data, the build-report data, then the combined page, combined-report.html.
# Publish combined-report.html to https://claude.ai/artifact/N514bcDKzk3ddWpTHpRcDf.
set -e
cd "$(dirname "$0")"
sh build.sh >/dev/null
python -I update_build_2026_12_03.py >/dev/null
python -I combine_reports.py
python -I build_custom.py combined-report-data.json combined-report.html
# Same score-bar fix as build.sh: the fill must be a block to show its width.
sed -i 's#\.bar \.fill{height:100%;#.bar .fill{display:block;height:100%;#' combined-report.html
grep -c 'bar .fill{display:block' combined-report.html
