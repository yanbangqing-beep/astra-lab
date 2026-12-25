#!/usr/bin/env python3
"""Fail if the counts in the prose drift from the files they describe.

The 768x1344 incident in the sibling H3 repo happened because a number was edited in one
table and carried to another by hand. Here the same class of bug is cheap to prevent: the
catalogue owns the entry count, and every "N 条（a 个案例 + b 个工具 + c 条研究）" in the
READMEs (English and Chinese) must both sum to that count and match it.

    python3 scripts/check-counts.py          # exit 1 on mismatch
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / "catalog" / "02-projects.md"
SOURCES = ROOT / "sources.md"
READMES = [ROOT / "README.md", ROOT / "README.zh-CN.md"]

catalog_text = CATALOG.read_text(encoding="utf-8")
entries = len(re.findall(r"^### \d+\.", catalog_text, re.M))
sources = len(re.findall(r"^\| S\d+ \|", SOURCES.read_text(encoding="utf-8"), re.M))

# "<total> 条（a 个案例 + b 个工具与基建 + c 条研究与测试）" / "N entries (a builds + b tools + c research)"
SPLIT = re.compile(
    r"(\d+)\s*(?:条|entries)\s*[（(]\s*"
    r"(\d+)\s*(?:个案例|builds)\s*\+\s*"
    r"(\d+)\s*(?:个工具与基建|tools and infrastructure|tools)\s*\+\s*"
    r"(\d+)\s*(?:条研究与测试|research and tests|research)\s*[）)]"
)

problems = []
found = 0
for path in READMES:
    for m in SPLIT.finditer(path.read_text(encoding="utf-8")):
        found += 1
        total, a, b, c = (int(x) for x in m.groups())
        label = f"{path.name}: '{m.group(0)[:46]}'"
        if total != entries:
            problems.append(f"{label} claims {total} entries, catalogue has {entries}")
        if a + b + c != total:
            problems.append(f"{label} parts sum to {a + b + c}, not the stated {total}")

# The catalogue's own header repeats the same breakdown.
for m in SPLIT.finditer(catalog_text):
    found += 1
    total, a, b, c = (int(x) for x in m.groups())
    if total != entries or a + b + c != total:
        problems.append(f"catalogue header: '{m.group(0)[:46]}' disagrees with {entries} entries")

if not found:
    problems.append("no count breakdown found — the checker would pass vacuously")

if problems:
    print("\n".join(problems))
    print(f"\ncatalog entries={entries} · sources={sources}")
    sys.exit(1)
print(f"OK — {entries} entries, {sources} sources, {found} count breakdowns agree")
