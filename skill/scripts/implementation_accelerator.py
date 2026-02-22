#!/usr/bin/env python3
"""
Generate a first-sprint implementation plan from a build/borrow/buy decision.
"""

from __future__ import annotations

import argparse


def parse_csv(value: str) -> list[str]:
    return [x.strip() for x in value.split(",") if x.strip()]


def main() -> int:
    parser = argparse.ArgumentParser(description="Implementation accelerator for first sprint planning")
    parser.add_argument(
        "--profile",
        choices=("independent-vibe-coder",),
        default="independent-vibe-coder",
        help="Execution profile",
    )
    parser.add_argument("--idea", required=True, help="One-line product idea")
    parser.add_argument("--core", required=True, help="Comma-separated core capabilities")
    parser.add_argument("--commodity", required=True, help="Comma-separated commodity capabilities")
    parser.add_argument("--integrations", default="", help="Comma-separated integrations")
    parser.add_argument("--target-date", default="", help="Optional target production date")
    args = parser.parse_args()

    core = parse_csv(args.core)
    commodity = parse_csv(args.commodity)
    integrations = parse_csv(args.integrations)

    print("# First Sprint Implementation Plan")
    print("")
    print(f"- Profile: {args.profile}")
    print(f"- Idea: {args.idea}")
    if args.target_date:
        print(f"- Target date: {args.target_date}")
    print("")

    print("## Day 1-2: Foundation")
    print("- Lock scope to one production-thin slice")
    print("- Set WIP limit to 1 active stream (single-operator mode)")
    print("- Confirm buy/borrow components for commodity capabilities:")
    for item in commodity[:4]:
        print(f"  - {item}")
    print("- Set environment, secrets, and deployment skeleton")

    print("")
    print("## Day 3-5: Integrations")
    if integrations:
        for item in integrations[:5]:
            print(f"- Implement integration contract for: {item}")
    else:
        print("- Define and implement required integration contracts")
    print("- Add retry/idempotency behavior for outbound writes")

    print("")
    print("## Day 6-8: Core Value Slice")
    for item in core[:4]:
        print(f"- Ship core capability increment: {item}")
    print("- Add acceptance tests for the core user path")

    print("")
    print("## Day 9-10: Hardening and Launch Gate")
    print("- Add logging, metrics, and alerting for critical flows")
    print("- Verify rollback and backup/restore procedures")
    print("- Run production guardrail check and resolve blockers")

    print("")
    print("## Definition of Done (Sprint)")
    print("- One end-to-end user journey works in production-like environment")
    print("- Guardrail blockers are zero")
    print("- Deferred work is explicitly listed as milestone 2")
    print("- All tasks have single owner: Founder")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
