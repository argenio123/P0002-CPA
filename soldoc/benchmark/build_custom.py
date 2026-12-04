"""Build report.html with the skill's builder (same data checks) but this folder's
report-template.html, which adds the Sthenara before/after views, page statuses,
proposed owner answers and motion (3 Dec 2026).

    python -I build_custom.py report-data.json report.html
"""
import importlib.util
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SKILL = Path("C:/Users/ROG/.claude/plugins/synced/adbce980-3661-495e-a98a-8d7576a51bd7_0f412de5-5f7f-4759-bc28-7a8d035633fb/site-benchmark~g2/skills/site-benchmark/scripts/build_report.py")

spec = importlib.util.spec_from_file_location("build_report", SKILL)
br = importlib.util.module_from_spec(spec)
spec.loader.exec_module(br)
br.TEMPLATE = HERE / "report-template.html"
br.main()
