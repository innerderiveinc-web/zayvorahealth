# ZAYVORA Health OS 2.0 — Consultation Workflow Specification

**API:** `services/clinical/app/routers/consultations_v2.py` (`/api/v2/consultations/*`)  
**UI:** `apps/web/app/doctor/consultation-v2/page.tsx`

## 12-Step Clinical Flow
1. Patient selection & identity verification (`patient_id`).
2. Patient 360 history & allergies load.
3. Verbatim clinical narrative capture (`en`, `hi`, `ur`, `roman_ur`, `mixed`).
4. Structured intake (`POST /{id}/intake`, requires `clinician_confirmed`).
5. Durable agent orchestration (`agent_runs`, `agent_run_steps`).
6. Separate Unani, Biomedical, and Integrative Summary panels (`POST /{id}/perspectives`).
7. Evidence retrieval with E0–E6 provenance.
8. Deterministic Safety Firewall (`PASS`, `WARNING`, `BLOCK`, `UNKNOWN`, `INSUFFICIENT_DATA`).
9. Prescription Studio draft generation.
10. Clinician review & modification tracking.
11. Practitioner authorization & `HMAC-SHA256` signature (`services/prescription_core.py`).
12. Release & QSURA delivery (`QUEUED_FOR_PROVIDER_ACK` → webhook `DELIVERED`/`FAILED`).
