# Production Guardrail Gates

Use these as minimum readiness gates before launch.

Default profile: `independent-vibe-coder` (1-person team).

## Guardrails

- Auth present
- RBAC enforced
- Audit logging enabled
- Backup and restore path documented
- Observability (logs/metrics/alerts) in place
- Runbook exists for incidents
- Rollback path tested
- Secrets managed outside source code
- Integration retries and idempotency handled
- Error budget/SLO defined

## Severity

- `independent-vibe-coder` blockers:
  - auth, backup, observability, rollback, secrets, integration retries/idempotency
- `strict` blockers:
  - all guardrails
- Non-blocker failures require explicit risk acceptance to launch.

## Script

`scripts/production_guardrail_check.py`

Example:

`python3 scripts/production_guardrail_check.py --profile independent-vibe-coder --fail "audit,runbook,error_budget"`

Returns non-zero exit code when blockers exist so it can be used as a launch gate.
