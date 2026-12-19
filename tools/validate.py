#!/usr/bin/env python3
"""Validate Terms Atlas data. No dependencies.

Checks (exit 1 on any failure):
  - data/terms.json parses; every term has the six required fields, non-empty
  - tier in {common, uncommon, obscure}; definition <= 60 chars, agent_hint <= 50
  - no duplicate (zh, domain) or (en.lower(), domain) keys
  - optional also_domains: list of known domain slugs, not containing the
    term's own domain, no duplicates; if the same zh exists in a listed
    domain, that row must list this domain back (reciprocal)
  - domains/<slug>.md exists for every domain in the data (and vice versa),
    its header counts match, and its zh set equals the JSON zh set per domain

Usage: python3 tools/validate.py
"""
import collections
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
REQUIRED = ("zh", "en", "domain", "tier", "definition", "agent_hint")
TIERS = {"common", "uncommon", "obscure"}
TIER_ZH = {"common": "常用", "uncommon": "非常用", "obscure": "偏门"}


def main():
    errors = []
    terms = json.loads((ROOT / "data" / "terms.json").read_text(encoding="utf-8"))
    if not isinstance(terms, list) or not terms:
        print("FAIL: terms.json is not a non-empty list")
        return 1

    domains = {t.get("domain") for t in terms}
    seen_zh, seen_en = set(), set()
    for i, t in enumerate(terms):
        label = f"#{i} {t.get('zh', '?')}/{t.get('domain', '?')}"
        for field in REQUIRED:
            if not isinstance(t.get(field), str) or not t[field].strip():
                errors.append(f"{label}: missing/empty {field}")
        extra = set(t) - set(REQUIRED) - {"also_domains"}
        if extra:
            errors.append(f"{label}: unknown fields {sorted(extra)}")
        if t.get("tier") not in TIERS:
            errors.append(f"{label}: bad tier {t.get('tier')!r}")
        if len(t.get("definition", "")) > 60:
            errors.append(f"{label}: definition > 60 chars")
        if len(t.get("agent_hint", "")) > 50:
            errors.append(f"{label}: agent_hint > 50 chars")
        key_zh = (t.get("zh"), t.get("domain"))
        key_en = ((t.get("en") or "").lower(), t.get("domain"))
        if key_zh in seen_zh:
            errors.append(f"{label}: duplicate zh+domain")
        if key_en in seen_en:
            errors.append(f"{label}: duplicate en+domain")
        seen_zh.add(key_zh)
        seen_en.add(key_en)
        also = t.get("also_domains", [])
        if not isinstance(also, list) or len(also) != len(set(also)):
            errors.append(f"{label}: also_domains not a unique list")
        else:
            for d in also:
                if d not in domains:
                    errors.append(f"{label}: also_domains unknown domain {d!r}")
                if d == t.get("domain"):
                    errors.append(f"{label}: also_domains contains own domain")

    by_zh_domain = {(t["zh"], t["domain"]): t for t in terms if t.get("zh")}
    for t in terms:
        for d in t.get("also_domains", []):
            other = by_zh_domain.get((t["zh"], d))
            if other is not None and t["domain"] not in other.get("also_domains", []):
                errors.append(
                    f"{t['zh']}: also_domains {t['domain']} -> {d} not reciprocal")

    md_files = {p.stem: p for p in (ROOT / "domains").glob("*.md")}
    if set(md_files) != domains:
        errors.append(
            f"domains/*.md {sorted(md_files)} != data domains {sorted(domains)}")
    for domain in sorted(domains & set(md_files)):
        rows = [t for t in terms if t["domain"] == domain]
        text = md_files[domain].read_text(encoding="utf-8")
        counts = collections.Counter(t["tier"] for t in rows)
        header = (f"共 {len(rows)} 词：常用 {counts['common']} · "
                  f"非常用 {counts['uncommon']} · 偏门 {counts['obscure']}")
        if header not in text:
            errors.append(f"{domain}.md: header mismatch, expected {header!r}")
        md_zh = set(re.findall(r"^\| ([^|]+?) \|", text, re.M)) - {"中文"}
        json_zh = {t["zh"] for t in rows}
        if md_zh != json_zh:
            errors.append(
                f"{domain}.md: zh set differs from JSON "
                f"(only md: {sorted(md_zh - json_zh)[:5]}, "
                f"only json: {sorted(json_zh - md_zh)[:5]})")

    tiers = collections.Counter(t["tier"] for t in terms)
    also_rows = sum(1 for t in terms if t.get("also_domains"))
    print(f"{len(terms)} terms · {len(domains)} domains · "
          f"common {tiers['common']} / uncommon {tiers['uncommon']} / "
          f"obscure {tiers['obscure']} · also_domains rows {also_rows}")
    if errors:
        print(f"FAIL: {len(errors)} error(s)")
        for e in errors[:50]:
            print(" -", e)
        return 1
    print("OK: all checks passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
