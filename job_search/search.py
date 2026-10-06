"""Find fresh, relevant jobs and drop the ones you shouldn't waste time on.

Uses the Firecrawl search API (set FIRECRAWL_API_KEY) to query job boards for the last
24-48 hours, then filters out:
  * roles that need a language you don't speak, or a visa/citizenship you don't hold
  * seniority far above the target (director, head of, VP, principal)
  * companies you already applied to (read from the dashboard export or applied.json)

Run:
  export FIRECRAWL_API_KEY=fc-...
  python search.py --city Dublin --hours 24 --applied ../output/applied.json
"""
import argparse
import json
import os
import re

import requests

ROLES = [
    "sales development representative", "business development representative", "account executive",
    "account manager", "customer success", "digital marketing", "performance marketing", "marketing executive",
]
SITES = ["linkedin.com/jobs", "irishjobs.ie", "jobs.ie", "indeed.com"]

LANG = r"french|german|dach|italian|spanish|dutch|benelux|nordic|swedish|danish|norwegian|finnish|polish|portuguese|turkish|greek|ukrainian|speaker"
SENIOR = r"\b(senior|sr\.|lead|head of|director|vp|vice president|principal)\b"
VISA = r"stamp 4|eu passport|eu citizen|must hold .*citizenship"


def search(query, hours, key):
    tbs = "qdr:d" if hours <= 24 else "qdr:d2"
    r = requests.post("https://api.firecrawl.dev/v2/search",
                      headers={"Authorization": f"Bearer {key}"},
                      json={"query": query, "limit": 20, "tbs": tbs, "sources": ["web"]}, timeout=60)
    r.raise_for_status()
    return r.json().get("data", {}).get("web", [])


def keep(item, applied):
    text = f"{item.get('title','')} {item.get('description','')}".lower()
    if re.search(LANG, text) or re.search(SENIOR, item.get("title", "").lower()) or re.search(VISA, text):
        return False
    return not any(c.lower() in text for c in applied)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--city", default="Dublin")
    ap.add_argument("--hours", type=int, default=24)
    ap.add_argument("--applied", help="JSON list of company names already applied to")
    a = ap.parse_args()
    key = os.environ.get("FIRECRAWL_API_KEY")
    if not key:
        raise SystemExit("Set FIRECRAWL_API_KEY first.")
    applied = json.load(open(a.applied, encoding="utf-8")) if a.applied and os.path.exists(a.applied) else []

    seen, rows = set(), []
    for role in ROLES:
        q = f'{a.city} "{role}" job ' + " OR ".join(f"site:{s}" for s in SITES)
        for it in search(q, a.hours, key):
            if it["url"] in seen or not keep(it, applied):
                continue
            seen.add(it["url"])
            rows.append({"role_query": role, "title": it.get("title"), "url": it["url"]})
    for r in rows:
        print(f"- [{r['role_query']}] {r['title']}\n  {r['url']}")
    print(f"\n{len(rows)} fresh, relevant results")


if __name__ == "__main__":
    main()
