# ZAYVORA Health OS 2.0 — Prescription Governance

## State Machine (`consultations_v2.py`)
`NONE` → `AI_GENERATED` → `CLINICIAN_REVIEWED` → `PRESCRIPTION_APPROVED` → `PRESCRIPTION_SIGNED` → `PRESCRIPTION_RELEASED` → `PRESCRIPTION_DELIVERED`

## Non-Negotiable Invariants
- `AI_AGENT` is strictly blocked (`403`) from `PRESCRIPTION_APPROVED`, `PRESCRIPTION_SIGNED`, `PRESCRIPTION_RELEASED`, and `PRESCRIPTION_DELIVERED`.
- `SafetyVerdict` states `BLOCK`, `UNKNOWN`, and `INSUFFICIENT_DATA` block (`409`) transition to `PRESCRIPTION_APPROVED`, `PRESCRIPTION_SIGNED`, or `PRESCRIPTION_RELEASED`.
- Signed prescriptions use key-verified `HMAC-SHA256` envelopes (`sign_prescription_payload` / `verify_prescription_signature` in `services/prescription_core.py`); unsigned drafts render `UNSIGNED_DRAFT`.
- Schedule E(1) botanicals require `mudabbar_certified = True` at both Safety Firewall (`formulation_intelligence_engine.py`) and FEFO dispensary allocation (`dispensary_engine.py`).
