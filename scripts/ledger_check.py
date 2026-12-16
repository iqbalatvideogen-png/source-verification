#!/usr/bin/env python3
"""Structural check of a research ledger (markdown table) before scripting.

It cannot tell whether a claim is true; it finds rows that are not ready to be stated as fact:
missing/invalid URLs, missing dates or quotes, unknown vocabulary, over-long quotes, 'verified' rows
backed only by tier-4 sources, open load-bearing rows, and (with --news) verified rows without two
independent domains.

The ledger table must have a header row containing at least: id, claim, source URL, status.
Optional recognised columns: evidence, pub date (or date), quote, tier, confidence, weight, notes.
Several rows may share an id prefix (C07a, C07b) to record multiple sources for one claim.

Usage:
  python3 ledger_check.py research/ledger.md [--news] [--json]
Exit code: 0 = no blocking issues, 1 = blocking issues found, 2 = cannot parse.
"""
import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlparse

CONFIDENCE = {"high", "medium", "low"}
STATUS = {"to-verify", "verified", "disputed", "unresolved", "rejected"}


def norm(h):
    h = h.strip().lower()
    h = re.sub(r"[^a-z ]", "", h)
    aliases = {"source url": "url", "url": "url", "source": "url", "pub date": "date", "date": "date",
               "published": "date", "quote": "quote", "tier": "tier", "confidence": "confidence",
               "status": "status", "id": "id", "claim": "claim", "evidence": "evidence", "weight": "weight",
               "notes": "notes", "accessed": "accessed", "q": "q"}
    return aliases.get(h, h)


def split_row(line):
    line = line.strip()
    if line.startswith("|"):
        line = line[1:]
    if line.endswith("|"):
        line = line[:-1]
    return [c.strip() for c in re.split(r"(?<!\\)\|", line)]


def parse_tables(text):
    rows, header = [], None
    for line in text.splitlines():
        if not line.strip().startswith("|"):
            header = None
            continue
        cells = split_row(line)
        if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
            continue
        keys = [norm(c) for c in cells]
        if {"id", "claim", "url", "status"} <= set(keys):
            header = keys
            continue
        if header:
            row = {header[i]: cells[i] if i < len(cells) else "" for i in range(len(header))}
            if row.get("id"):
                rows.append(row)
    return rows


def strip_md(v):
    v = v.strip().strip("`")
    m = re.search(r"\((https?://[^)\s]+)\)", v)
    if m:
        return m.group(1)
    return v


def base_id(i):
    m = re.match(r"([A-Za-z]*\d+)", i)
    return m.group(1) if m else i


def check(rows, news=False):
    issues = []

    def add(rid, level, msg):
        issues.append({"id": rid, "level": level, "msg": msg})

    seen = defaultdict(int)
    groups = defaultdict(list)
    for r in rows:
        rid = r.get("id", "?")
        seen[rid] += 1
        groups[base_id(rid)].append(r)
        status = r.get("status", "").strip().lower()
        conf = r.get("confidence", "").strip().lower()
        url = strip_md(r.get("url", ""))
        quote = r.get("quote", "").strip().strip('"“”`').strip()
        tier = r.get("tier", "").strip()
        weight = r.get("weight", "").strip().lower()
        placeholder = "<" in url or not url
        if status not in STATUS:
            add(rid, "block", f"unknown status '{r.get('status', '')}' (use {sorted(STATUS)})")
        if conf and conf not in CONFIDENCE:
            add(rid, "warn", f"unknown confidence '{conf}'")
        if placeholder:
            add(rid, "block" if status == "verified" else "warn", "missing or placeholder source URL")
        else:
            p = urlparse(url)
            if p.scheme not in ("http", "https") or not p.netloc:
                add(rid, "block" if status == "verified" else "warn", f"source URL is not http(s): {url}")
        if "date" in r and not r["date"].strip().strip("`"):
            add(rid, "warn", "missing publication date")
        if "quote" in r:
            if not quote or quote.startswith("<"):
                add(rid, "block" if status == "verified" else "warn", "missing verbatim quote / data point")
            elif len(quote.split()) > 40:
                add(rid, "warn", f"quote is {len(quote.split())} words (keep <= 40)")
        if status == "verified":
            if tier == "4":
                add(rid, "block", "verified on a tier-4 (context-only) source")
            if conf == "low":
                add(rid, "block", "status verified but confidence low")
        if weight.startswith("load") and status in ("to-verify", "unresolved"):
            add(rid, "block", f"load-bearing claim still {status}")
    for rid, n in seen.items():
        if n > 1:
            add(rid, "warn", f"duplicate id appears {n} times (use suffixes a/b for conflicting sources)")
    if news:
        for bid, grp in groups.items():
            if not any(r.get("status", "").lower() == "verified" for r in grp):
                continue
            if any(r.get("tier", "").strip() == "1" for r in grp):
                continue
            domains = {urlparse(strip_md(r.get("url", ""))).netloc.lower().removeprefix("www.") for r in grp}
            domains.discard("")
            if len(domains) < 2:
                add(bid, "block", "news: verified without a tier-1 source or 2 independent domains")
    return issues


def main(argv=None):
    ap = argparse.ArgumentParser(description="Check a research ledger markdown table for rows not ready to state as fact.")
    ap.add_argument("ledger", nargs="?", help="path to research/ledger.md")
    ap.add_argument("--news", action="store_true", help="apply the two-independent-sources rule")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    if not a.ledger:
        ap.print_help()
        return 0
    path = Path(a.ledger)
    if not path.is_file():
        print(f"error: {path} not found", file=sys.stderr)
        return 2
    rows = parse_tables(path.read_text(encoding="utf-8"))
    if not rows:
        print("error: no ledger table found (need header with id, claim, source URL, status)", file=sys.stderr)
        return 2
    issues = check(rows, a.news)
    counts = defaultdict(int)
    for r in rows:
        counts[r.get("status", "").lower() or "(blank)"] += 1
    blocks = [i for i in issues if i["level"] == "block"]
    if a.json:
        print(json.dumps({"rows": len(rows), "status_counts": counts, "issues": issues}, indent=2))
    else:
        print(f"Ledger: {path}  rows: {len(rows)}  " + ", ".join(f"{k}: {v}" for k, v in sorted(counts.items())))
        for i in issues:
            print(f"  [{i['level'].upper():5}] {i['id']}: {i['msg']}")
        print(f"{len(blocks)} blocking, {len(issues) - len(blocks)} warnings.")
    return 1 if blocks else 0


if __name__ == "__main__":
    sys.exit(main())
