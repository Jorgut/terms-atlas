#!/usr/bin/env python3
"""Search Terms Atlas from the command line. No dependencies.

Usage:
  python3 tools/search.py 逆光
  python3 tools/search.py rim --domain design-space
  python3 tools/search.py --domain law --tier obscure
  python3 tools/search.py --list-domains
"""
import argparse
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "terms.json"


def load():
    return json.loads(DATA.read_text(encoding="utf-8"))


def main():
    ap = argparse.ArgumentParser(description="Search the Terms Atlas lexicon")
    ap.add_argument("query", nargs="?", default="", help="Chinese or English keyword")
    ap.add_argument("--domain", help="filter by domain slug, e.g. design-space")
    ap.add_argument("--tier", choices=["common", "uncommon", "obscure"])
    ap.add_argument("--limit", type=int, default=20)
    ap.add_argument("--list-domains", action="store_true")
    args = ap.parse_args()

    terms = load()
    if args.list_domains:
        from collections import Counter
        for domain, count in Counter(t["domain"] for t in terms).most_common():
            print(f"{domain:28s} {count}")
        print(f"{'TOTAL':28s} {len(terms)}")
        return

    q = args.query.lower()
    hits = [
        t for t in terms
        if (not q or q in t["zh"].lower() or q in t["en"].lower()
            or q in t["definition"].lower())
        and (not args.domain or t["domain"] == args.domain
             or args.domain in t.get("also_domains", []))
        and (not args.tier or t["tier"] == args.tier)
    ]
    for t in hits[: args.limit]:
        also = "".join(f" +{d}" for d in t.get("also_domains", []))
        print(f"{t['zh']} / {t['en']}  [{t['domain']}{also} · {t['tier']}]")
        print(f"  {t['definition']}")
        print(f"  选用：{t['agent_hint']}")
    print(f"\n{len(hits)} hit(s), showing {min(len(hits), args.limit)}")
    if not hits:
        sys.exit(1)


if __name__ == "__main__":
    main()
