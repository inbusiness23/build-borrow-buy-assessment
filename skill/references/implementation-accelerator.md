# Implementation Accelerator Function

This function converts strategy output into a practical first sprint plan.

## Purpose

- Reduce "blank page" delay after decision-making.
- Force focus on a thin production slice.
- Keep teams shipping core value, not rebuilding commodity plumbing.
- Fit a one-person execution cadence by limiting WIP and handoff overhead.

## Script

`scripts/implementation_accelerator.py`

## Inputs

- `--profile`: default `independent-vibe-coder`
- `--idea`: one-line product idea
- `--core`: comma-separated core value capabilities
- `--commodity`: comma-separated commodity capabilities to borrow/buy
- `--integrations`: comma-separated required integrations
- `--target-date` (optional): target go-live date

## Output

- Day 1-2: foundation and environment setup
- Day 3-5: integration and data flow tasks
- Day 6-8: core value slice implementation
- Day 9-10: production hardening and launch gate

## Rule

Do not add more than 12 first-sprint tasks.
If there are more, split into milestone 2.
