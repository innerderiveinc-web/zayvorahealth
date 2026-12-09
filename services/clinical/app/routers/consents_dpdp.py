"""
ZAYVORA HEALTH OS — DPDP Act 2023 / Rules 2025 Purpose-Specific Consent Router
Maintains granular, revocable patient consent per processing purpose
(never treats consent as a blanket permission across clinical care, WhatsApp, and research).
"""
from __future__ import annotations

import uuid
from datetime import datetime, timezone
from typing import Literal

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from app.core.auth_dependency import CurrentUser, get_current_user, require_permission

router = APIRouter(prefix="/api/v1/consents", tags=["dpdp-consent-governance"])

ConsentPurpose = Literal["clinical_care", "whatsapp_notifications", "research_deidentified"]

# Tenant-scoped purpose consent ledger
_CONSENT_RECORDS: dict[tuple[str, str, str], dict] = {}


class ConsentUpdatePayload(BaseModel):
    patient_id: str = Field(..., min_length=1, max_length=64)
    purpose: ConsentPurpose
    granted: bool
    notice_version: str = Field(default="dpdp-v1.0", max_length=32)


@router.post("/record", status_code=201)
def record_purpose_consent(
    payload: ConsentUpdatePayload,
    user: CurrentUser = Depends(require_permission("patient.write")),
):
    key = (user.organization_id, payload.patient_id, payload.purpose)
    entry = {
        "consent_id": f"CNS-{uuid.uuid4().hex[:10].upper()}",
        "organization_id": user.organization_id,
        "patient_id": payload.patient_id,
        "purpose": payload.purpose,
        "granted": payload.granted,
        "notice_version": payload.notice_version,
        "recorded_by_user_id": user.user_id,
        "recorded_at_utc": datetime.now(timezone.utc).isoformat(),
    }
    _CONSENT_RECORDS[key] = entry
    return entry


@router.get("/patient/{patient_id}")
def list_patient_consents(
    patient_id: str,
    user: CurrentUser = Depends(get_current_user),
):
    purposes: tuple[ConsentPurpose, ...] = (
        "clinical_care",
        "whatsapp_notifications",
        "research_deidentified",
    )
    return {
        "patient_id": patient_id,
        "organization_id": user.organization_id,
        "consents": {
            p: _CONSENT_RECORDS.get(
                (user.organization_id, patient_id, p),
                {"purpose": p, "granted": False, "notice_version": None, "recorded_at_utc": None},
            )
            for p in purposes
        },
    }
