#!/usr/bin/env python3
"""Evaluate production guardrails and fail when blockers exist.

Default profile is optimized for an independent vibe coder (1-person team).
"""

from __future__ import annotations

import argparse

ALL_GUARDS = {
    "auth": "Auth present",
    "rbac": "RBAC enforced",
    "audit": "Audit logging",
    "backup": "Backup and restore",
    "observability": "Observability",
    "runbook": "Runbook",
    "rollback": "Rollback path",
    "secrets": "Secrets management",
    "integration_retries": "Integration retries/idempotency",
    "error_budget": "Error budget/SLO",
}

PROFILE_BLOCKERS = {
    # Designed for one-person teams shipping initial production releases.
    "independent-vibe-coder": {
        "auth",
        "backup",
        "observability",
        "rollback",
        "secrets",
        "integration_retries",
    },
    # Strict enterprise launch gate.
    "strict": set(ALL_GUARDS.keys()),
}


def parse_csv(value: str) -> set[str]:
    out = set()
    for part in value.split(","):
        k = part.strip().replace("-", "_")
        if k:
            out.add(k)
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description="Production guardrail checker")
    parser.add_argument(
        "--profile",
        choices=("independent-vibe-coder", "strict"),
        default="independent-vibe-coder",
        help="Guardrail profile",
    )
    parser.add_argument(
        "--fail",
        default="",
        help=(
            "Comma-separated failing controls. "
            "Keys: auth,rbac,audit,backup,observability,runbook,rollback,secrets,"
            "integration_retries,error_budget"
        ),
    )
    args = parser.parse_args()

    failing = parse_csv(args.fail)
    unknown = [k for k in failing if k not in ALL_GUARDS]
    if unknown:
        print("ERROR: unknown guardrail key(s): " + ", ".join(sorted(unknown)))
        return 1

    checks = {k: (k not in failing) for k in ALL_GUARDS}
    blocker_set = PROFILE_BLOCKERS[args.profile]

    blockers = []
    warnings = []

    print("# Production Guardrail Check")
    print("")
    print(f"- Profile: {args.profile}")
    print("")
    print("| Guardrail | Status | Blocker |")
    print("|---|---|---|")

    for key, label in ALL_GUARDS.items():
        ok = checks[key]
        is_blocker = key in blocker_set and not ok
        status = "Pass" if ok else "Fail"
        blocker_col = "Yes" if is_blocker else "No"
        print(f"| {label} | {status} | {blocker_col} |")
        if not ok:
            if is_blocker:
                blockers.append(label)
            else:
                warnings.append(label)

    print("")
    print(f"- Blockers: {len(blockers)}")
    print(f"- Warnings: {len(warnings)}")
    if blockers:
        print("- Launch recommendation: NO-GO until blockers are resolved")
        for label in blockers:
            print(f"  - {label}")
        return 2

    if warnings:
        print("- Launch recommendation: CONDITIONAL GO (explicit risk acceptance required)")
        for label in warnings:
            print(f"  - {label}")
        return 0

    print("- Launch recommendation: GO")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
