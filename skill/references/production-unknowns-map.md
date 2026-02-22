# Production Unknowns Map (Vibe Coder Checklist)

Use this to surface hidden complexity before committing to build/borrow/buy decisions.

## 1) Identity and Access

- Authentication model (email/password, SSO, magic link, social)
- Authorization and RBAC
- Team/member permissions
- Audit trails for sensitive actions

## 2) Data Reliability

- Data model change strategy (migrations)
- Backup and restore
- Data retention/deletion rules
- Multi-tenant isolation, if applicable

## 3) Integrations

- Inbound/outbound API requirements
- Webhook handling and retries
- Idempotency for write operations
- Rate limits and error handling strategy

## 4) Operations and Reliability

- Deployment model and rollback
- Logging, metrics, and alerting
- Incident ownership and escalation
- Support workflows and SLAs

## 5) Security and Compliance

- Encryption at rest/in transit
- Secret management
- Compliance requirements (if any)
- Data residency requirements

## 6) Commercial and Vendor Risk

- Pricing scaling behavior
- Contract and lock-in constraints
- Export/migration path
- Vendor/repo long-term viability

## 7) Product Delivery Risk

- Time-to-production realism
- Internal skill match to required complexity
- Test strategy for critical flows
- Customer-facing failure modes

## Use in Decisions

- Mark each area as `Known`, `Unknown`, or `Blocked`.
- Prefer options that convert unknowns to knowns quickly.
- Reject options that leave critical unknowns unresolved near launch.
