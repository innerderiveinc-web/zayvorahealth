# ZAYVORA Health OS 2.0 — Database & Migration Map

**Primary Store:** PostgreSQL with Alembic migrations under `database/migrations/` and Row-Level Security (`app.current_org_id`).

| Domain | Migration Revisions | Key Tables |
|---|---|---|
| **Identity** | `0001_initial_identity_schema.py` | `organizations`, `users`, `roles`, `permissions` |
| **Clinical** | `0001_initial_clinical_schema.py` .. `0005_add_consultation_v2_and_outbox.py` | `patients`, `encounters`, `clinical_notes`, `prescriptions`, `appointments`, `mizaj_assessments`, `consultation_sessions`, `consultation_events`, `communication_outbox`, `delivery_receipts` |
| **Knowledge (ZKI)** | `0001_initial_source_library_schema.py` .. `0003_structured_clinical_knowledge_schema.py` | `sources`, `editions`, `ocr_records`, `mufradat`, `evidence_claims` |
| **Therapeutic (ZFIE)** | `0001_initial_therapeutic_schema.py` .. `0004_add_schedule_e1_mudabbar_constraint.py` | `nuskha_drafts`, `care_plans`, `inventory_batches`, `dispense_records` |
| **AI (Hakeem Sahab)** | `0001_initial_ai_schema.py` .. `0002_add_agent_runs.py` | `ai_consultations`, `agent_runs`, `agent_run_steps` |
