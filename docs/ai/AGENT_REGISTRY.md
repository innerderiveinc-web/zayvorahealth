# ZAYVORA Health OS — AI Agent Registry

**Source of Truth:** `services/ai/app/agentic/agents.py`, `services/ai/app/agentic/tool_registry.py`, `services/ai/app/routers/hakeem.py`

---

## 1. Registered Agent Classes (`services/ai/app/agentic/agents.py`)

| Agent Class | Domain Responsibility | Safety & Governance Boundary |
|---|---|---|
| `ClinicalAgent` | Clinical narrative structuring, differential support, consultation drafting | Requires `get_current_user`; cannot sign prescriptions or bypass Safety Firewall |
| `KnowledgeAgent` | Unani Pharmacopoeia, Mufradat/Murakkabat, and classical source retrieval | Source provenance required; never fabricates classical citations |
| `EvidenceAgent` | Biomedical & E0–E6 evidence synthesis | Distinguishes traditional references from controlled clinical trials |
| `SensingAgent` | Physiological & wearable telemetry interpretation | Flags anomalies for clinician review; never diagnoses autonomously |
| `OperationsAgent` | OPD queue, scheduling, and workflow operational summaries | Restricted to operational metrics; no clinical prescribing rights |
| `PharmacyAgent` | Inventory, FEFO check, and formulation lookup | Explicitly excluded from final dispensing/QA release |
| `PatientAgent` | Patient-mode health navigation and educational adherence support | Cannot expose unapproved drafts or internal AI reasoning |
| `ResearchAgent` | Literature synthesis and de-identified RWE dataset support | Observational correlation never presented as causal proof |

---

## 2. Tool Registry Isolation (`services/ai/app/agentic/tool_registry.py`)

`CANONICAL_TOOLS` enforces strict role exclusions:
- Tools permitted for `AI_AGENT` are read/draft-scoped only.
- **Clinician Prescription Signing (`DOCTOR` only)**, **Pharmacy Dispensing (`PHARMACIST` only)**, and **Platform Admin (`ADMIN` only)** explicitly exclude `AI_AGENT`.

---

## 3. Hakeem Sahab AI & ZAPE 2.0 (`services/ai/app/routers/hakeem.py`)

- All consultations (`/consult`, `/refine`, `/personalize`) require `require_permission("hakeem.consult")`.
- Clinician sign-off loop is tracked via `POST /consultations/{consultation_id}/mark-reviewed` (`reviewed_by_clinician = True`).
- ZAPE 2.0 outputs carry explicit `[AI-ASSISTED DRAFT — Requires clinician review; does not auto-sign or alter locked prescriptions]` boundary markers.
