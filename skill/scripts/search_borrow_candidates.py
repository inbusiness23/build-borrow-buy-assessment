#!/usr/bin/env python3
"""
Search GitHub for open-source "borrow" candidates using gh CLI.

Usage:
    python3 search_borrow_candidates.py "project management estimating crm" --top 20
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import subprocess
import sys
from datetime import datetime
from typing import Dict, List

PRODUCTION_TERMS = (
    "auth",
    "rbac",
    "audit",
    "backup",
    "restore",
    "migration",
    "observability",
    "monitoring",
    "logging",
    "alerting",
    "sso",
    "scim",
    "webhook",
    "api",
    "docker",
    "kubernetes",
    "helm",
    "terraform",
    "security",
    "compliance",
)


def run(cmd: List[str]) -> str:
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.strip() or "command failed")
    return proc.stdout


def check_prereqs() -> None:
    if shutil.which("gh") is None:
        raise RuntimeError("GitHub CLI (gh) is required but not found in PATH.")
    run(["gh", "auth", "status"])


def build_queries(capability: str) -> List[str]:
    base = capability.strip()
    keys = keyword_set(base)
    queries = [
        f'"{base}" in:name,description,readme archived:false is:public fork:false',
        f"{base} open source self-hosted -awesome -list in:name,description,readme archived:false is:public fork:false",
        f"{base} api webhook sdk integration -awesome -list in:name,description,readme archived:false is:public fork:false",
        f"{base} template starter boilerplate assessment -awesome -list in:name,description,readme archived:false is:public fork:false",
    ]

    if keys:
        core = " ".join(keys[:3])
        queries.append(
            f"{core} open source -awesome -list in:name,description,readme archived:false is:public fork:false"
        )
    if len(keys) >= 2:
        for i in range(1, min(len(keys), 4)):
            queries.append(
                f"{keys[0]} {keys[i]} open source -awesome -list in:name,description,readme archived:false is:public fork:false"
            )

    # Preserve order and remove duplicates.
    deduped: List[str] = []
    seen = set()
    for q in queries:
        if q not in seen:
            deduped.append(q)
            seen.add(q)
    return deduped


def search(query: str, limit_per_query: int) -> List[Dict[str, str]]:
    raw = run(
        [
            "gh",
            "search",
            "repos",
            query,
            "--limit",
            str(limit_per_query),
            "--json",
            "fullName,description,stargazersCount,updatedAt,url",
        ]
    )
    return json.loads(raw)


def iso_date(value: str) -> str:
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00")).date().isoformat()
    except Exception:
        return value[:10]


def keyword_set(capability: str) -> List[str]:
    raw = re.findall(r"[a-zA-Z0-9]+", capability.lower())
    stop = {
        "the",
        "and",
        "for",
        "with",
        "tool",
        "tools",
        "software",
        "system",
        "app",
        "vs",
        "or",
        "to",
        "of",
        "in",
        "a",
        "an",
    }
    return [t for t in raw if len(t) > 2 and t not in stop]


def relevance(row: Dict[str, str], keys: List[str]) -> int:
    text = " ".join(
        [
            row.get("fullName", "").lower(),
            (row.get("description") or "").lower(),
        ]
    )
    return sum(1 for k in keys if k in text)


def production_signal_score(text: str) -> int:
    return sum(1 for term in PRODUCTION_TERMS if term in text)


def dedupe_rank(rows: List[Dict[str, str]], capability: str) -> List[Dict[str, str]]:
    merged: Dict[str, Dict[str, str]] = {}
    for row in rows:
        key = row["fullName"]
        if key not in merged:
            merged[key] = row
            continue
        prev = merged[key]
        if row.get("stargazersCount", 0) > prev.get("stargazersCount", 0):
            merged[key] = row
    keys = keyword_set(capability)
    generic = {
        "project",
        "management",
        "platform",
        "system",
        "tool",
        "tools",
        "framework",
        "solution",
        "software",
        "application",
        "apps",
        "app",
        "open",
        "source",
    }
    rare_keys = [k for k in keys if k not in generic]
    ranked = []
    for row in merged.values():
        row = dict(row)
        row["_match"] = relevance(row, keys) if keys else 0
        text = " ".join(
            [
                row.get("fullName", "").lower(),
                (row.get("description") or "").lower(),
            ]
        )
        row["_rare_match"] = sum(1 for k in rare_keys if k in text) if rare_keys else 0
        row["_is_awesome"] = 1 if "awesome" in text else 0
        row["_is_list"] = 1 if ("curated list" in text or "list of" in text) else 0
        row["_prod_signal"] = production_signal_score(text)
        ranked.append(row)

    min_match = 2 if len(keys) >= 3 else 1
    filtered = [r for r in ranked if r["_match"] >= min_match]
    filtered = [r for r in filtered if not r.get("_is_awesome") and not r.get("_is_list")]
    prod_filtered = [r for r in filtered if r.get("_prod_signal", 0) >= 1]
    if prod_filtered:
        filtered = prod_filtered
    if rare_keys:
        rare_filtered = [r for r in filtered if r.get("_rare_match", 0) >= 1]
        if rare_filtered:
            filtered = rare_filtered
    if not filtered:
        filtered = [r for r in ranked if r["_match"] >= 1]
        filtered = [r for r in filtered if not r.get("_is_awesome") and not r.get("_is_list")]
        prod_filtered = [r for r in filtered if r.get("_prod_signal", 0) >= 1]
        if prod_filtered:
            filtered = prod_filtered
        if rare_keys:
            rare_filtered = [r for r in filtered if r.get("_rare_match", 0) >= 1]
            if rare_filtered:
                filtered = rare_filtered
    ranked = filtered

    ranked.sort(
        key=lambda r: (
            r.get("_prod_signal", 0),
            r.get("_rare_match", 0),
            r.get("_match", 0),
            r.get("stargazersCount", 0),
            r.get("updatedAt", ""),
        ),
        reverse=True,
    )
    return ranked


def print_markdown(rows: List[Dict[str, str]], top: int) -> None:
    print("| Repo | Stars | Updated | Prod Signals | Notes |")
    print("|---|---:|---|---:|---|")
    for row in rows[:top]:
        name = row.get("fullName", "")
        stars = row.get("stargazersCount", 0)
        updated = iso_date(row.get("updatedAt", ""))
        prod = row.get("_prod_signal", 0)
        desc = (row.get("description") or "").replace("|", "/").replace("\n", " ").strip()
        if len(desc) > 80:
            desc = desc[:77] + "..."
        print(f"| [{name}]({row.get('url','')}) | {stars} | {updated} | {prod} | {desc} |")


def main() -> int:
    parser = argparse.ArgumentParser(description="Search borrow candidates on GitHub")
    parser.add_argument("capability", help="Capability statement, e.g. 'project management estimating'")
    parser.add_argument("--limit-per-query", type=int, default=25, help="Results per query")
    parser.add_argument("--top", type=int, default=20, help="Top rows to print")
    args = parser.parse_args()

    try:
        check_prereqs()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    all_rows: List[Dict[str, str]] = []
    queries = build_queries(args.capability)
    for q in queries:
        try:
            all_rows.extend(search(q, args.limit_per_query))
        except Exception as exc:
            print(f"WARN: query failed: {q}\n  {exc}", file=sys.stderr)

    if not all_rows:
        print("No results.")
        return 0

    ranked = dedupe_rank(all_rows, args.capability)
    if not ranked:
        print("No high-signal production candidates found for this broad query.")
        print("Tip: rerun with one capability block at a time (e.g. 'multi-tenant auth', 'proposal to invoice workflow', 'job scheduling').")
        return 0
    print_markdown(ranked, args.top)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
