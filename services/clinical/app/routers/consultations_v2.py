"""
ZAYVORA HEALTH OS 2.0 — Consultation Desk V2 Router
Implements Health OS 2.0 Blueprint §9.3 & §22 additive consultation workflow:
- Verbatim multilingual narrative preservation (en, hi, ur, roman_ur, mixed)
- Separate Unani, Biomedical, and Integrative Clinical Summary panels
- Deterministic Safety Firewall gate (BLOCK / UNKNOWN / INSUFFICIENT_DATA prevent approval)
- Governed Prescription Lifecycle (AI_GENERATED -> CLINICIAN_REVIEWED -> APPROVED -> SIGNED -> RELEASED -> DELIVERED)
"""
from __future__ import annotations

import uuid
from datetime import datetime, timezone
from typing import Any, Literal

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from app.core.auth_dependency import CurrentUser, get_current_user, require_permission

router = APIRouter(prefix="/api/v2/consultations", tags=["consultation-desk-v2"])

# Tenant-scoped in-memory session store (additive v2 workflow state machine)
_CONSULTATIONS_V2: dict[str, dict[str, Any]] = {}

VALID_RX_TRANSITIONS: dict[str, set[str]] = {
    "NONE": {"AI_GENERATED", "CLINICIAN_REVIEWED"},
    "AI_GENERATED": {"CLINICIAN_REVIEWED"},
    "CLINICIAN_REVIEWED": {"PRESCRIPTION_APPROVED", "AI_GENERATED"},
    "PRESCRIPTION_APPROVED": {"PRESCRIPTION_SIGNED"},
    "PRESCRIPTION_SIGNED": {"PRESCRIPTION_RELEASED"},
    "PRESCRIPTION_RELEASED": {"PRESCRIPTION_DELIVERED"},
    "PRESCRIPTION_DELIVERED": set(),
}

BLOCKING_SAFETY_STATES = {"BLOCK", "UNKNOWN", "INSUFFICIENT_DATA"}


class ConsultationV2Create(BaseModel):
    patient_id: str = Field(..., min_length=1)
    original_narrative: str = Field(..., min_length=1)
    narrative_language: Literal["en", "hi", "ur", "roman_ur", "mixed"] = "en"


class IntakeStructuringPayload(BaseModel):
    chief_complaints: list[str] = Field(default_factory=list)
    duration: str | None = None
    severity: str | None = None
    associated_symptoms: list[str] = Field(default_factory=list)
    missing_information: list[str] = Field(default_factory=list)
    clinician_confirmed: bool = False


class PerspectivesPayload(BaseModel):
    unani_perspective: dict[str, Any] = Field(default_factory=dict)
    biomedical_perspective: dict[str, Any] = Field(default_factory=dict)
    integrative_summary: dict[str, Any] = Field(default_factory=dict)


class SafetyReviewPayload(BaseModel):
    verdict: Literal["PASS", "WARNING", "BLOCK", "UNKNOWN", "INSUFFICIENT_DATA"]
    findings: list[str] = Field(default_factory=list)
    evaluated_by: str = "deterministic_safety_firewall"


class PrescriptionLifecyclePayload(BaseModel):
    target_state: Literal[
        "AI_GENERATED",
        "CLINICIAN_REVIEWED",
        "PRESCRIPTION_APPROVED",
        "PRESCRIPTION_SIGNED",
        "PRESCRIPTION_RELEASED",
        "PRESCRIPTION_DELIVERED",
    ]
    notes: str | None = None


def _get_org_consultation(consultation_id: str, user: CurrentUser) -> dict[str, Any]:
    rec = _CONSULTATIONS_V2.get(consultation_id)
    if not rec or rec["organization_id"] != user.organization_id:
        raise HTTPException(status_code=404, detail="Consultation V2 session not found")
    return rec


def _append_audit(rec: dict[str, Any], action: str, user: CurrentUser, detail: str) -> None:
    rec["audit_events"].append(
        {
            "timestamp_utc": datetime.now(timezone.utc).isoformat(),
            "action": action,
            "actor_user_id": user.user_id,
            "actor_roles": user.roles,
            "detail": detail,
        }
    )


@router.post("", status_code=201)
def create_consultation_v2(
    payload: ConsultationV2Create,
    user: CurrentUser = Depends(require_permission("encounter.create")),
):
    cid = f"CONS-V2-{uuid.uuid4().hex[:10].upper()}"
    now = datetime.now(timezone.utc).isoformat()
    rec: dict[str, Any] = {
        "consultation_id": cid,
        "organization_id": user.organization_id,
        "patient_id": payload.patient_id,
        "created_by_user_id": user.user_id,
        "created_at_utc": now,
        "original_narrative": payload.original_narrative,
        "narrative_language": payload.narrative_language,
        "structured_intake": None,
        "perspectives": {
            "unani_perspective": None,
            "biomedical_perspective": None,
            "integrative_summary": None,
        },
        "safety_review": {"verdict": "UNKNOWN", "findings": ["Safety Firewall evaluation pending"]},
        "prescription_state": "NONE",
        "audit_events": [],
    }
    _append_audit(rec, "CONSULTATION_CREATED", user, f"Verbatim narrative captured ({payload.narrative_language})")
    _CONSULTATIONS_V2[cid] = rec
    return rec


@router.get("/{consultation_id}")
def get_consultation_v2(
    consultation_id: str,
    user: CurrentUser = Depends(get_current_user),
):
    return _get_org_consultation(consultation_id, user)


@router.post("/{consultation_id}/intake")
def update_intake_v2(
    consultation_id: str,
    payload: IntakeStructuringPayload,
    user: CurrentUser = Depends(require_permission("encounter.create")),
):
    rec = _get_org_consultation(consultation_id, user)
    # Original narrative is immutable; structured intake is stored separately.
    rec["structured_intake"] = payload.model_dump()
    _append_audit(
        rec,
        "INTAKE_STRUCTURED",
        user,
        f"clinician_confirmed={payload.clinician_confirmed}",
    )
    return rec


@router.post("/{consultation_id}/perspectives")
def update_perspectives_v2(
    consultation_id: str,
    payload: PerspectivesPayload,
    user: CurrentUser = Depends(require_permission("encounter.create")),
):
    rec = _get_org_consultation(consultation_id, user)
    rec["perspectives"] = payload.model_dump()
    _append_audit(rec, "PERSPECTIVES_RECORDED", user, "Unani, Biomedical, and Integrative panels updated")
    return rec


@router.post("/{consultation_id}/safety-review")
def record_safety_review_v2(
    consultation_id: str,
    payload: SafetyReviewPayload,
    user: CurrentUser = Depends(require_permission("encounter.create")),
):
    rec = _get_org_consultation(consultation_id, user)
    rec["safety_review"] = {
        "verdict": payload.verdict,
        "findings": payload.findings,
        "evaluated_by": payload.evaluated_by,
        "evaluated_at_utc": datetime.now(timezone.utc).isoformat(),
    }
    _append_audit(rec, "SAFETY_REVIEW_EVALUATED", user, f"verdict={payload.verdict}")
    return rec


@router.post("/{consultation_id}/prescription-lifecycle")
def transition_prescription_lifecycle_v2(
    consultation_id: str,
    payload: PrescriptionLifecyclePayload,
    user: CurrentUser = Depends(get_current_user),
):
    rec = _get_org_consultation(consultation_id, user)
    current = rec["prescription_state"]
    target = payload.target_state

    if target not in VALID_RX_TRANSITIONS.get(current, set()):
        raise HTTPException(
            status_code=409,
            detail=f"Invalid prescription lifecycle transition: {current} -> {target}",
        )

    if "AI_AGENT" in user.roles and target in {
        "PRESCRIPTION_APPROVED",
        "PRESCRIPTION_SIGNED",
        "PRESCRIPTION_RELEASED",
        "PRESCRIPTION_DELIVERED",
    }:
        raise HTTPException(
            status_code=403,
            detail="AI_AGENT cannot approve, sign, release, or deliver a prescription.",
        )

    if target in {"PRESCRIPTION_APPROVED", "PRESCRIPTION_SIGNED", "PRESCRIPTION_RELEASED"}:
        verdict = (rec.get("safety_review") or {}).get("verdict", "UNKNOWN")
        if verdict in BLOCKING_SAFETY_STATES:
            raise HTTPException(
                status_code=409,
                detail=f"Safety Firewall blocks transition to {target} while verdict is {verdict}.",
            )

    rec["prescription_state"] = target
    _append_audit(rec, f"RX_{target}", user, payload.notes or f"Transitioned {current} -> {target}")
    return rec
