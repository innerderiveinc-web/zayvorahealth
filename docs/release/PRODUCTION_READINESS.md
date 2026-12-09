# ZAYVORA Health OS 2.0 — Production Readiness Checklist

## Ready & Verified
- [x] Authentication & RBAC guards on clinical, AI, OCR, and governance routers
- [x] PostgreSQL RLS (`app.current_org_id`) wired across `clinical`, `therapeutic`, `ai`
- [x] Alembic migrations for V2 consultations, outbox, delivery receipts, and durable `agent_runs`
- [x] Safety Firewall `INSUFFICIENT_DATA` fail-closed state
- [x] `HMAC-SHA256` prescription signing & verification
- [x] Mobile offline queue honest sync status (no false-success)
- [x] Public website `netlify.toml` `404` locks for internal `/docs/*`, `/services/*`, `/private_vault/*`

## Required Before Live Clinical Patient Traffic
- [ ] Run `alembic upgrade head` across all 5 service schemas on managed PostgreSQL
- [ ] Provision production secrets (`JWT_PUBLIC_KEY_PEM`, `ZAYVORA_RX_SIGNING_SECRET`, `DATABASE_URL`, `REDIS_URL`)
- [ ] Run `npm install && npm run build` in `apps/web` and full Playwright/Pytest E2E suite on staging
- [ ] Complete backup/PITR restoration drill (`services/clinical/app/routers/dr.py`)
