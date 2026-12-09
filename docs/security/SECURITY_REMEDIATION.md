# ZAYVORA Health OS — Security Remediation Log

**Scope:** Phase 0–7 Security & Clinical Integrity Hardening

---

## 1. Remediated Vulnerabilities

| ID | Vulnerability | Affected Files | Remediation Applied |
|---|---|---|---|
| **SEC-01** | Unauthenticated Knowledge Governance Board endpoints | `services/knowledge/app/routers/governance_board.py` | Enforced `get_current_user`, `governance.write` / `governance.publish`, and `user_id` + `roles` binding |
| **SEC-02** | Exposed clinical & agentic legacy routes | `services/routes/agentic_routes.py`, `services/routes/clinical_routes.py` | Enforced `401 UNAUTHORIZED` when `auth_ctx` is missing |
| **SEC-03** | Unauthenticated FastAPI AI, Clinical & OCR routers | `multimodal.py`, `security.py`, `evaluation.py`, `predictive.py`, `wearables.py`, `dr.py`, `ocr_vision.py` | Added `Depends(get_current_user)` on all endpoints |
| **SEC-04** | Missing PostgreSQL RLS session context | `services/clinical/app/core/database.py`, `services/therapeutic/app/core/database.py`, `services/ai/app/core/database.py` + `auth_dependency.py` | Wired `ContextVar` + SQLAlchemy `after_begin` hook executing `SET LOCAL app.current_org_id` |
| **SEC-05** | Mobile offline queue false-success synchronization | `apps/mobile/src/services/OfflineStorageService.ts`, `LifestyleTrackerScreen.tsx` | Removed `SYNCHRONIZED` fallback in `catch`; preserves `QUEUED_OFFLINE` / `FAILED` until server `ok === true` |
| **SEC-06** | Plain SHA-256 fallback on prescription slips | `services/prescription_core.py` | Added `sign_prescription_payload` & `verify_prescription_signature` (`HMAC-SHA256` + `hmac.compare_digest`); unsigned slips marked `UNSIGNED_DRAFT` |
| **SEC-07** | Silent `PASS` on missing patient labs in Safety Firewall | `services/therapeutic/app/engines/formulation_intelligence_engine.py` | Added `SafetyVerdict.INSUFFICIENT_DATA` when `egfr` or `alt_u_l` is missing |
| **SEC-08** | Public web access to internal `/docs/*` directories | `netlify.toml` | Added `404` force-redirects for `/docs/audit/*`, `/docs/ai/*`, `/docs/clinical/*`, `/docs/design/*`, `/docs/implementation/*`, `/docs/testing/*`, `/docs/release/*` |
