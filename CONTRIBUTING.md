# Contributing

Thanks for contributing.

## Development workflow

1. Fork the repo
2. Create a branch
3. Make focused changes
4. Run checks locally:
   - `python3 scripts/validate_skill.py`
   - `python3 skill/scripts/implementation_accelerator.py --profile independent-vibe-coder --idea "test" --core "core" --commodity "auth"`
   - `python3 skill/scripts/production_guardrail_check.py --profile independent-vibe-coder --fail ""`
5. Open a PR

## What we accept

- Better production guardrails for solo builders
- Better scoring/decision heuristics backed by evidence
- Better examples and docs
- Bug fixes and reliability improvements

## PR quality bar

- Keep complexity low
- Keep defaults optimized for 1-person operators
- Document behavior changes in `CHANGELOG.md`
