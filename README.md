# Build Borrow Buy Assessment

[![CI](https://github.com/inbusiness23/build-borrow-buy-assessment/actions/workflows/ci.yml/badge.svg)](https://github.com/inbusiness23/build-borrow-buy-assessment/actions/workflows/ci.yml)

Production-first decision skill for independent vibe coders.

This project helps solo builders decide what to `build`, what to `borrow` (open source), and what to `buy` so they can ship production software faster with fewer unknowns.

## Why this exists

AI can generate demos quickly, but production software fails on hidden complexity: auth, backups, observability, integrations, rollback, and ongoing ops.

This repo combines:
- A repeatable build/borrow/buy framework
- A first-sprint implementation accelerator
- A production guardrail checker

## Who this is for

Default profile: **independent vibe coder (1-person team)**.

Assumptions:
- Non-regulated business software
- No high-liability workflows
- Early production launch focus

## Quick Start

### 1) Validate skill structure

```bash
python3 scripts/validate_skill.py
```

### 2) Generate borrow candidates

```bash
python3 skill/scripts/search_borrow_candidates.py "project management estimating"
```

### 3) Generate first sprint plan

```bash
python3 skill/scripts/implementation_accelerator.py \
  --profile independent-vibe-coder \
  --idea "PM estimating platform" \
  --core "estimate scoring,margin intelligence" \
  --commodity "auth,notifications,storage" \
  --integrations "gohighlevel"
```

### 4) Run production guardrails

```bash
python3 skill/scripts/production_guardrail_check.py \
  --profile independent-vibe-coder \
  --fail "audit,runbook,error_budget"
```

This returns CONDITIONAL GO (exit 0), not a clean pass. See the
[profile comparison](docs/EXAMPLES.md#choose-a-launch-profile) for why
these same three failures block a `strict` release.

## Repo Structure

```text
skill/
  SKILL.md
  agents/openai.yaml
  references/
  scripts/
docs/
.github/
scripts/
```

## Usage in Codex

Copy `skill/` into your Codex skills directory as `build-borrow-buy-assessment`.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## Roadmap

See [ROADMAP.md](ROADMAP.md).

## Changelog

See [CHANGELOG.md](CHANGELOG.md).

## License

MIT. See [LICENSE](LICENSE).
