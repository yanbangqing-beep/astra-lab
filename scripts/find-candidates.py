#!/usr/bin/env python3
"""Find repos worth adding to catalog/02-projects.md — candidates only, never auto-commit.

The weekly scan in the README is otherwise a manual GitHub search. This does the searching
and the boring filtering: dedupe across queries, drop what is already in the catalog, drop
the categories this index does not carry (jailbreak packs, paid relays), and print a table
sorted by stars so the human picks.

    python3 scripts/find-candidates.py                  # default: 30+ stars, pushed in 30 days
    python3 scripts/find-candidates.py --min-stars 10 --days 60 --limit 40
    python3 scripts/find-candidates.py --json           # machine-readable

Requires `gh` on PATH and an authenticated session (`gh auth status`). Read-only: it calls
`gh api search/repositories` and reads the catalog; it never writes to the repo.
"""
import argparse
import json
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
CATALOG = ROOT / "catalog" / "02-projects.md"

# Queries are intentionally redundant: GitHub's search index lags on fresh repos, and the
# readme-scoped query catches projects that mention the model without putting it in the name.
QUERIES = [
    # Phrase-scoped: GitHub's search ORs loose terms, so `"astra" "gpt-6.3"` pulled in RSS
    # readers and system-prompt leaks. Keep every query narrow and re-check the output.
    '"gpt-6.3-astra" in:name,description',
    "astra in:name gpt in:description",
    "astra-embodied",
    "topic:gpt-6-3-astra",
]

# Ways of "using Astra" this index refuses to carry: prompt-injection packs and paid proxies.
BLOCK = re.compile(
    r"破甲|越狱|jailbreak|uncensored|无审查|中转|转发|镜像站|api[- ]?proxy|key[- ]?pool|合租|拼车",
    re.IGNORECASE,
)


def gh(args):
    out = subprocess.run(["gh", *args], capture_output=True, text=True)
    if out.returncode != 0:
        sys.exit(f"gh failed: {' '.join(args)}\n{out.stderr.strip()}")
    return json.loads(out.stdout or "[]")


def known_repos():
    """Every github.com/owner/repo already cited in the catalog, lowercased."""
    text = CATALOG.read_text(encoding="utf-8") if CATALOG.exists() else ""
    found = re.findall(r"github\.com/([A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+)", text)
    return {f.rstrip(".").lower() for f in found}


def search(query, limit, min_stars, cutoff):
    # pushed:>date keeps dead projects out without hard-coding a date in the script.
    q = f"{query} stars:>={min_stars} pushed:>{cutoff}"
    return gh(["api", "-X", "GET", "search/repositories", "-f", f"q={q}",
               "-f", "sort=stars", "-f", "order=desc", "-f", f"per_page={min(limit, 100)}",
               "--jq", "[.items[] | {full_name, stars: .stargazers_count, forks: .forks_count,"
                       " created: .created_at[0:10], pushed: .pushed_at[0:10],"
                       " desc: (.description // \"\"), topics: .topics}]"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--min-stars", type=int, default=30)
    ap.add_argument("--days", type=int, default=30, help="only repos pushed within N days")
    ap.add_argument("--limit", type=int, default=25, help="max results per query")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()

    import datetime
    cutoff = (datetime.date.today() - datetime.timedelta(days=args.days)).isoformat()

    seen, rows, skipped = set(), [], []
    known = known_repos()
    for q in QUERIES:
        for item in search(q, args.limit, args.min_stars, cutoff):
            name = item["full_name"]
            key = name.lower()
            if key in seen:
                continue
            seen.add(key)
            if key in known:
                skipped.append((name, item["stars"], "already in catalog"))
            elif BLOCK.search(name + " " + item["desc"]):
                skipped.append((name, item["stars"], "blocked category"))
            else:
                rows.append(item)

    rows.sort(key=lambda r: -r["stars"])
    if args.json:
        print(json.dumps({"candidates": rows, "skipped": skipped}, ensure_ascii=False, indent=2))
        return

    print(f"{len(rows)} candidates · min-stars {args.min_stars} · pushed since {cutoff} · "
          f"{len(known)} repos already in the catalog\n")
    print("| stars | created | repo | what it is |")
    print("| --- | --- | --- | --- |")
    for r in rows:
        desc = r["desc"].replace("|", "/").strip() or "—"
        print(f"| {r['stars']} | {r['created']} | {r['full_name']} | {desc[:110]} |")

    if skipped:
        print("\nskipped:")
        for name, stars, why in sorted(skipped, key=lambda s: -s[1]):
            print(f"  {stars:>6} {name} — {why}")


if __name__ == "__main__":
    main()
