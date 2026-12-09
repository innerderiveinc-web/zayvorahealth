# ZAYVORA Health OS — API Gateway & Service Dependency Map

**Gateway Entrypoint:** `services/gateway/app/main.py` (`_resolve_target_service`)

---

## 1. Upstream Service Routing Matrix

| Prefix | Target Microservice | Auth Requirement |
|---|---|---|
| `/.well-known/*`, `/api/v1/auth/*`, `/api/v1/organizations/*`, `/api/v1/roles/*`, `/api/v1/tenancy/*`, `/api/v1/users/*` | `identity_service_url` | Public for `/login`, `/register`, `/.well-known/*`; JWT for protected |
| `/api/v1/patients/*`, `/api/v1/encounters/*`, `/api/v1/clinical/*`, `/api/v1/clinical-notes/*`, `/api/v1/prescriptions/*`, `/api/v1/appointments/*`, `/api/v1/diagnostics/*`, `/api/v1/labs/*`, `/api/v1/mizaj/*`, `/api/v1/timeline/*`, `/api/v1/digital-twin/*`, `/api/v1/tasks/*`, `/api/v1/scribe/*`, `/api/v1/patient-portal/*`, `/api/v1/payments/*`, `/api/v1/research/*`, `/api/v1/governance/*`, `/api/v1/wearables/*`, `/api/v1/predictive/*`, `/api/v1/dr/*`, `/api/v1/cron/*`, `/api/v1/interop/*`, `/api/v1/qsura/*` | `clinical_service_url` | JWT Bearer + RBAC/ABAC + PostgreSQL RLS (`app.current_org_id`) |
| `/api/v1/taxonomy/*`, `/api/v1/mufradat/*`, `/api/v1/pharmacopoeia/*`, `/api/v1/evidence/*`, `/api/v1/graph/*`, `/api/v1/board/*`, `/api/v1/search/*`, `/api/v1/hybrid-rag/*`, `/api/v1/rag/*`, `/api/v1/knowledge/*`, `/api/v1/zkb/*`, `/api/v1/organ-axes*`, `/api/v1/mizaj-temperaments*`, `/api/v1/evidence-levels*`, `/api/v1/knowledge-worlds*` | `knowledge_service_url` | Read-only taxonomy public; write/governance/OCR endpoints require JWT + permission |
| `/api/v1/nuskha-drafts/*`, `/api/v1/tadbeer-plans/*`, `/api/v1/ghiza-plans/*`, `/api/v1/care-plans/*`, `/api/v1/dispensary/*`, `/api/v1/logistics/*`, `/api/v1/manufacturing/*` | `therapeutic_service_url` | JWT Bearer + permission + PostgreSQL RLS (`app.current_org_id`) |
| `/api/v1/ai/*`, `/api/v1/agentic/*`, `/api/v1/hakeem/*`, `/api/v1/multimodal/*`, `/api/v1/evaluation/*`, `/api/v1/security/*`, `/api/v1/zape/*` | `ai_service_url` | JWT Bearer + PostgreSQL RLS + Safety Firewall guardrails |

---

## 2. Inter-Service Dependencies

- **AI Service (`hakeem.py`)** → calls `clinical_client` (patient context) and `knowledge_client` (Mufradat/evidence retrieval) forwarding the caller's `Authorization` header.
- **Therapeutic Service (`nuskha.py`)** → enforces `SafetyFirewall` (`INSUFFICIENT_DATA` / `BLOCK` / `CAUTION` / `PASS`) before draft approval; `dispensary.py` enforces FEFO + Schedule E(1) Mudabbar release gates.
- **Clinical Service (`research.py`)** → exports de-identified RWE records tagged `OBSERVATIONAL_RWE`.
