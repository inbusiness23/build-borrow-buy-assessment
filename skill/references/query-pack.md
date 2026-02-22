# Borrow Candidate Query Pack (GitHub, Production-First)

Use these query patterns to find open source "borrow" options that are more likely to survive production use.
Replace `<capability>` and `<domain>` placeholders.

## Core Queries

1. Exact capability language:

`"<capability>" in:name,description,readme archived:false is:public`

2. Capability plus implementation terms:

`<capability> api webhook sdk self-hosted in:name,description,readme archived:false is:public`

3. Capability plus product terms:

`<capability> template starter boilerplate in:name,description,readme archived:false is:public`

4. Capability plus domain:

`<capability> <domain> open source in:name,description,readme archived:false is:public`

## Production-Signal Queries

5. Operational maturity terms:

`<capability> production-ready monitoring logging docker terraform kubernetes in:name,description,readme archived:false is:public`

6. Security and access terms:

`<capability> auth rbac audit compliance in:name,description,readme archived:false is:public`

7. Integrations and enterprise readiness:

`<capability> api webhook sso scim export import in:name,description,readme archived:false is:public`

## Quality Filters

Append when needed:

- `stars:>50`
- `pushed:>=2025-02-22`
- `license:mit` or `license:apache-2.0`
- `language:TypeScript` (or your preferred language)
- `fork:false`

## Fast Triage Rules

- Keep repos with clear README setup and API/integration docs.
- Keep repos with recent maintenance activity.
- Drop repos with incompatible license or obvious abandonment.
- Prefer repos with explicit auth, backup, and observability guidance.
- Prefer repos with migration/upgrade notes and release discipline.
- Avoid selecting solely by star count.
