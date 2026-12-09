# ZAYVORA Health OS 2.0 — Target Architecture

**Runtime Profiles:**
1. **Cloud / Enterprise Edition (Canonical):** `apps/web` (Next.js) + `apps/mobile` (Expo) → `services/gateway` (FastAPI) → 5 Domain Services (`identity`, `clinical`, `knowledge`, `therapeutic`, `ai`) → PostgreSQL (RLS) + Neo4j + Redis + S3 Object Storage.
2. **Clinic / Edge Edition (Isolated):** `services/live_api_server.py` + SQLite (`database/zayvora_live.db`) for controlled single-clinic offline operation only.

## Architectural Rules
- Public applications never connect directly to clinical databases.
- Every upstream microservice enforces its own JWT verification (`auth_dependency.py`) and PostgreSQL RLS (`SET LOCAL app.current_org_id`).
- Domain events & patient messaging flow through `communication_outbox` + `delivery_receipts`.
- AI services remain clinician-assistive only and cannot sign prescriptions or bypass Safety Firewall.
