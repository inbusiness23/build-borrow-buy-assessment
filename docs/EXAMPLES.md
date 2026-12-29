# Examples

## Plan an implementation

```bash
python3 skill/scripts/implementation_accelerator.py \
  --profile independent-vibe-coder \
  --idea "Service business estimating system" \
  --core "estimate scoring,margin checks" \
  --commodity "auth,notifications,billing" \
  --integrations "gohighlevel,quickbooks"
```

## Choose a launch profile

Pick the profile **before** assessing a release. The checker classifies the
failures you supply with `--fail`; it doesn't inspect a running system.
A control you leave out appears as passing, so verify all
[ten controls](../skill/references/guardrail-gates.md) first.

- Use `independent-vibe-coder` (the default) for an initial solo release
  where you can explicitly accept a warning. A missing backup still blocks it.
- Use `strict` when every control is required for launch, even on a solo
  project. Any reported failure blocks the release.

Try both from the repository root with the same missing controls:

```bash
python3 skill/scripts/production_guardrail_check.py \
  --profile independent-vibe-coder \
  --fail "audit,runbook,error_budget"

python3 skill/scripts/production_guardrail_check.py \
  --profile strict \
  --fail "audit,runbook,error_budget"
```

| Profile | Blockers | Warnings | Recommendation | Exit code |
| --- | ---: | ---: | --- | ---: |
| `independent-vibe-coder` | 0 | 3 | CONDITIONAL GO | 0 |
| `strict` | 3 | 0 | NO-GO | 2 |

An exit code of 0 alone doesn't mean an unconditional GO: read the
recommendation. The first result requires explicit risk acceptance.
For the strict release, address all three gaps and reassess before launch.
Exit code 1 indicates an unknown control name, not a launch decision.

`strict` applies to the production checker, not to
`implementation_accelerator.py`, which accepts only `independent-vibe-coder`.
