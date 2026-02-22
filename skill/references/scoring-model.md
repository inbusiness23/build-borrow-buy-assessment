# Build Borrow Buy Scoring Model (Vibe Coder, Production-First)

Use a 1-5 score per criterion, then apply weights.

Default profile: `independent-vibe-coder` (1-person team).
Assume non-regulated, non-high-liability use cases unless explicitly overridden.

## Scale

- `1`: poor fit or high risk
- `2`: below acceptable baseline
- `3`: acceptable with caveats
- `4`: strong fit
- `5`: excellent fit

## Criteria and Weights (Total 100)

- Core value focus (keeps custom effort on differentiation): `20`
- Unknown retirement (reduces production uncertainty): `20`
- Time to production (not just demo speed): `15`
- Operational burden (on-call, upgrades, reliability ownership): `15`
- Integration fit (CRM, payments, data flows, APIs/webhooks): `10`
- 3-year cost realism (build + run + maintain): `10`
- Lock-in and exit flexibility: `5`
- Ecosystem health (repo/vendor viability): `5`

## Hard Gate Penalties

Apply before final score:

- Missing security baseline (auth/RBAC/audit trail): `-20`
- No reliable backup/recovery path: `-15`
- No integration path for required systems: `-15`
- No observability/support path in production: `-10`

If any hard penalty is applied, confidence cannot be `High`.

## Formula

For each criterion:

`weighted_points = (score / 5) * weight`

Total option score:

`sum(weighted_points for all criteria)`

After hard penalties:

`final_score = total_option_score - penalties`

## Interpretation

- `80-100`: strong production candidate
- `65-79`: viable with explicit risk mitigations
- `50-64`: only with narrowed scope and short runway
- `<50`: reject for initial production path

## Evidence Required Per Option

- Evidence backing each major score (docs, APIs, references, POC results)
- Assumptions where evidence is missing
- Highest-risk unknowns and mitigation plan
- Clear statement of what the team must own in production
