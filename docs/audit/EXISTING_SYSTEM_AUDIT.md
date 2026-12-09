# ZAYVORA Health OS — Existing System Audit Report

**Status:** Baseline Verified (Post-Phase 0–7 Hardening)  
**Policy:** Non-destructive Preservation (Health OS 2.0 Master Blueprint §3 & §31)

---

## 1. Repository Architecture Inventory

| Layer | Path | Current State | Preservation Decision |
|---|---|---|---|
| **Public & Web OS Frontend** | `apps/web/` (`206` `page.tsx` routes) | Next.js App Router, Tailwind v4, middleware role gates, canonical `308` redirects, `lib/sitemap.ts` | **KEEP + CONSOLIDATE** |
| **Static / Edge Bundle** | `index.html`, `app.html`, `docs/` | Synced via `scripts/sync_all.py`; auto-login locked to `localhost`/`127.0.0.1`; Blueprint light tokens | **KEEP (Edge/Static Preview)** |
| **Mobile App** | `apps/mobile/` | React Native + Expo (`App.tsx`, 12 screens); `OfflineStorageService.ts` fixed to prevent false-success sync | **KEEP + MODERNIZE** |
| **API Gateway** | `services/gateway/app/main.py` | FastAPI reverse proxy + token-bucket rate limiter; routes all 5 upstream microservices | **KEEP + EXPAND** |
| **Identity Service** | `services/identity/app/` | OIDC/JWT auth, RBAC, tenancy (`organizations`, `roles`), Alembic `0001_initial_identity_schema.py` | **KEEP + HARDEN** |
| **Clinical Service** | `services/clinical/app/` | Patients, encounters, Mizaj, 12 Organ-Axis, Afaal, prescriptions, wearables, DR, RWE, QSURA; PostgreSQL RLS wired | **KEEP + HARDEN** |
| **Knowledge Service (ZKI)** | `services/knowledge/app/` | Source library, OCR/Vision, Mufradat, Pharmacopoeia, Evidence Graph, Governance Board, versioned Organ-Axis (`v4.0-12axis` vs `v3.0-9axis`) | **KEEP + EXPAND** |
| **Therapeutic Service (ZFIE)** | `services/therapeutic/app/` | Nuskha drafts, Care Plans, Tadbeer, Ghiza, Dispensary FEFO, Computational Twin, Safety Firewall (`INSUFFICIENT_DATA` guard), AYUSH/FSSAI separation | **KEEP + VALIDATE** |
| **AI Service (Hakeem Sahab)** | `services/ai/app/` | Hakeem Sahab AI, ZAPE 2.0, 8 Agentic classes (`agents.py`), Multimodal lab/signs, Security Guardrails, Eval Lab; PostgreSQL RLS wired | **KEEP + GOVERN** |
| **Clinic-Edge Monolith** | `services/live_api_server.py` + `database/zayvora_live.db` | SQLite single-file edge runtime | **ISOLATE (Clinic-Edge only, not cloud prod)** |

---

## 2. Database & Migration Map

Alembic migrations located in `database/migrations/`:
- `identity/versions/0001_initial_identity_schema.py`
- `clinical/versions/0001_initial_clinical_schema.py` .. `0004_add_composite_indexes.py` (includes `0003_enable_row_level_security.py` enforcing `app.current_org_id`)
- `knowledge/versions/0001_initial_source_library_schema.py` .. `0003_structured_clinical_knowledge_schema.py`
- `therapeutic/versions/0001_initial_therapeutic_schema.py` .. `0004_add_schedule_e1_mudabbar_constraint.py`
- `ai/versions/0001_initial_ai_schema.py`

---

## 3. Defects Resolved vs Remaining Roadmap

### Resolved in Hardening Baseline
1. Governance Board (`services/knowledge/app/routers/governance_board.py`) authenticated + role-bound.
2. Exposed AI, Clinical, and OCR routers (`multimodal.py`, `security.py`, `evaluation.py`, `predictive.py`, `wearables.py`, `dr.py`, `ocr_vision.py`, `agentic_routes.py`, `clinical_routes.py`) protected with `401` guards.
3. PostgreSQL transaction-local RLS (`SET LOCAL app.current_org_id`) wired into `clinical`, `therapeutic`, and `ai` `database.py` + `auth_dependency.py`.
4. `OfflineStorageService.ts` false-success catch block removed; unacknowledged mutations remain `QUEUED_OFFLINE` / `FAILED`.
5. `prescription_core.py` upgraded to key-verified `HMAC-SHA256` signature envelopes.
6. `SafetyVerdict.INSUFFICIENT_DATA` enforced so missing `egfr`/`alt_u_l` never silently returns `PASS`.
7. API Gateway `_resolve_target_service` updated for `/api/v1/zkb`, `/api/v1/agentic`, and taxonomy routes.

### Remaining Enterprise Transformation Milestones
1. **ZAYVORA VIVID™ Full Design System Rollout**: Upgrade `apps/web` components to VIVID™ palette (`#153C30`, `#07865E`, `#079E9A`, `#F6F1E7`, `#C7A66A`) & Original Visual Asset Studio.
2. **Consultation Desk V2 (`/api/v2/consultations/*`)**: Durable `agent_runs` persistence, multilingual clinical narrative, separate Unani/Biomedical/Integrative panels, and QSURA delivery webhook state machine.
3. **Production Acceptance**: Full Playwright/Jest/Pytest E2E suite against live PostgreSQL + Redis + Neo4j staging cluster.
