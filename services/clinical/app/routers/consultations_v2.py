"""
ZAYVORA HEALTH OS 2.0 — Consultation Desk V2 Router (Database-Backed)
Implements Health OS 2.0 Blueprint §9.3 & §22 additive consultation workflow:
- Verbatim multilingual narrative preservation (en, hi, ur, roman_ur, mixed)
- Separate Unani, Biomedical, and Integrative Clinical Summary panels
- Deterministic Safety Firewall gate (BLOCK / UNKNOWN / INSUFFICIENT_DATA prevent approval)
- Governed Prescription Lifecycle (AI_GENERATED -> CLINICIAN_REVIEWED -> APPROVED -> SIGNED -> RELEASED -> DELIVERED)
- Persistent SQLAlchemy storage with tenant isolation + PostgreSQL RLS
"""
from __future__ import annotations

import uuid
from datetime import datetime, timezone
from typing import Any, Literal

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.auth_dependency import CurrentUser, get_current_user, require_permission
from app.core.database import get_db
from app.models.clinical import ConsultationEvent, ConsultationSession

router = APIRouter(prefix="/api/v2/consultations", tags=["consultation-desk-v2"])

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


class ConsultationAttachmentPayload(BaseModel):
    filename: str = Field(..., min_length=1, max_length=200)
    media_type: Literal["pdf", "image", "audio_dictation", "lab_report", "prior_rx"]
    storage_uri: str = Field(..., min_length=3, max_length=500)
    notes: str | None = None


class AgentRunCreatePayload(BaseModel):
    agent_name: Literal["ClinicalAgent", "KnowledgeAgent", "EvidenceAgent", "SafetyReviewAssistant"]
    model_version: str = "hakeem-v2"
    prompt_version: str = "v2.0"


def _parse_cid(consultation_id: str) -> uuid.UUID:
    try:
        return uuid.UUID(consultation_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail="Consultation V2 session not found") from exc


def _get_org_consultation(db: Session, consultation_id: str, user: CurrentUser) -> ConsultationSession:
    cid = _parse_cid(consultation_id)
    rec = db.execute(
        select(ConsultationSession).where(
            ConsultationSession.id == cid,
            ConsultationSession.organization_id == user.organization_id,
        )
    ).scalar_one_or_none()
    if not rec:
        raise HTTPException(status_code=404, detail="Consultation V2 session not found")
    return rec


def _append_audit(
    db: Session,
    rec: ConsultationSession,
    action: str,
    user: CurrentUser,
    detail: str,
) -> None:
    ev = ConsultationEvent(
        organization_id=user.organization_id,
        consultation_id=rec.id,
        action=action,
        actor_user_id=user.user_id,
        actor_roles=list(user.roles),
        detail=detail,
    )
    db.add(ev)


def _serialize(db: Session, rec: ConsultationSession) -> dict[str, Any]:
    events = db.execute(
        select(ConsultationEvent)
        .where(
            ConsultationEvent.consultation_id == rec.id,
            ConsultationEvent.organization_id == rec.organization_id,
        )
        .order_by(ConsultationEvent.created_at.asc())
    ).scalars().all()
    return {
        "consultation_id": str(rec.id),
        "organization_id": rec.organization_id,
        "patient_id": rec.patient_id,
        "created_by_user_id": rec.created_by_user_id,
        "created_at_utc": rec.created_at.isoformat() if rec.created_at else datetime.now(timezone.utc).isoformat(),
        "original_narrative": rec.original_narrative,
        "narrative_language": rec.narrative_language,
        "structured_intake": rec.structured_intake,
        "perspectives": rec.perspectives,
        "safety_review": rec.safety_review,
        "prescription_state": rec.prescription_state,
        "intelligence_snapshot": {
            "organ_axis_version": "v4.0-12axis",
            "safety_firewall_version": "v2.0",
            "rx_signing_algorithm": "HMAC-SHA256",
            "dpdp_consent_scope": ["clinical_care"],
        },
        "audit_events": [
            {
                "timestamp_utc": ev.created_at.isoformat() if ev.created_at else "",
                "action": ev.action,
                "actor_user_id": ev.actor_user_id,
                "actor_roles": ev.actor_roles or [],
                "detail": ev.detail,
            }
            for ev in events
        ],
    }


@router.post("", status_code=201)
def create_consultation_v2(
    payload: ConsultationV2Create,
    db: Session = Depends(get_db),
    user: CurrentUser = Depends(require_permission("encounter.create")),
):
    rec = ConsultationSession(
        organization_id=user.organization_id,
        patient_id=payload.patient_id,
        created_by_user_id=user.user_id,
        original_narrative=payload.original_narrative,
        narrative_language=payload.narrative_language,
        structured_intake=None,
        perspectives={
            "unani_perspective": None,
            "biomedical_perspective": None,
            "integrative_summary": None,
        },
        safety_review={"verdict": "UNKNOWN", "findings": ["Safety Firewall evaluation pending"]},
        prescription_state="NONE",
    )
    db.add(rec)
    db.flush()
    _append_audit(db, rec, "CONSULTATION_CREATED", user, f"Verbatim narrative captured ({payload.narrative_language})")
    db.commit()
    db.refresh(rec)
    return _serialize(db, rec)


@router.get("/{consultation_id}")
def get_consultation_v2(
    consultation_id: str,
    db: Session = Depends(get_db),
    user: CurrentUser = Depends(get_current_user),
):
    rec = _get_org_consultation(db, consultation_id, user)
    return _serialize(db, rec)


@router.post("/{consultation_id}/intake")
def update_intake_v2(
    consultation_id: str,
    payload: IntakeStructuringPayload,
    db: Session = Depends(get_db),
    user: CurrentUser = Depends(require_permission("encounter.create")),
):
    rec = _get_org_consultation(db, consultation_id, user)
    rec.structured_intake = payload.model_dump()
    _append_audit(db, rec, "INTAKE_STRUCTURED", user, f"clinician_confirmed={payload.clinician_confirmed}")
    db.commit()
    db.refresh(rec)
    return _serialize(db, rec)


@router.post("/{consultation_id}/perspectives")
def update_perspectives_v2(
    consultation_id: str,
    payload: PerspectivesPayload,
    db: Session = Depends(get_db),
    user: CurrentUser = Depends(require_permission("encounter.create")),
):
    rec = _get_org_consultation(db, consultation_id, user)
    rec.perspectives = payload.model_dump()
    _append_audit(db, rec, "PERSPECTIVES_RECORDED", user, "Unani, Biomedical, and Integrative panels updated")
    db.commit()
    db.refresh(rec)
    return _serialize(db, rec)


@router.post("/{consultation_id}/safety-review")
def record_safety_review_v2(
    consultation_id: str,
    payload: SafetyReviewPayload,
    db: Session = Depends(get_db),
    user: CurrentUser = Depends(require_permission("encounter.create")),
):
    rec = _get_org_consultation(db, consultation_id, user)
    rec.safety_review = {
        "verdict": payload.verdict,
        "findings": payload.findings,
        "evaluated_by": payload.evaluated_by,
        "evaluated_at_utc": datetime.now(timezone.utc).isoformat(),
    }
    _append_audit(db, rec, "SAFETY_REVIEW_EVALUATED", user, f"verdict={payload.verdict}")
    db.commit()
    db.refresh(rec)
    return _serialize(db, rec)


@router.post("/{consultation_id}/prescription-lifecycle")
def transition_prescription_lifecycle_v2(
    consultation_id: str,
    payload: PrescriptionLifecyclePayload,
    db: Session = Depends(get_db),
    user: CurrentUser = Depends(get_current_user),
):
    rec = _get_org_consultation(db, consultation_id, user)
    current = rec.prescription_state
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
        verdict = (rec.safety_review or {}).get("verdict", "UNKNOWN")
        if verdict in BLOCKING_SAFETY_STATES:
            raise HTTPException(
                status_code=409,
                detail=f"Safety Firewall blocks transition to {target} while verdict is {verdict}.",
            )

    rec.prescription_state = target
    _append_audit(db, rec, f"RX_{target}", user, payload.notes or f"Transitioned {current} -> {target}")
    db.commit()
    db.refresh(rec)
    return _serialize(db, rec)


@router.post("/{consultation_id}/attachments")
def attach_document_v2(
    consultation_id: str,
    payload: ConsultationAttachmentPayload,
    db: Session = Depends(get_db),
    user: CurrentUser = Depends(require_permission("encounter.create")),
):
    """Records a validated PDF, image, lab report, or voice dictation attachment in the immutable audit trail."""
    rec = _get_org_consultation(db, consultation_id, user)
    _append_audit(
        db,
        rec,
        "ATTACHMENT_RECORDED",
        user,
        f"{payload.media_type}:{payload.filename} -> {payload.storage_uri}",
    )
    db.commit()
    db.refresh(rec)
    return _serialize(db, rec)


@router.post("/{consultation_id}/agent-runs", status_code=201)
def create_agent_run_v2(
    consultation_id: str,
    payload: AgentRunCreatePayload,
    db: Session = Depends(get_db),
    user: CurrentUser = Depends(require_permission("encounter.create")),
):
    """Registers a bounded, auditable AI agent run linked to the consultation session."""
    rec = _get_org_consultation(db, consultation_id, user)
    run_id = f"RUN-{uuid.uuid4().hex[:10].upper()}"
    _append_audit(
        db,
        rec,
        "AGENT_RUN_QUEUED",
        user,
        f"{run_id} agent={payload.agent_name} model={payload.model_version} prompt={payload.prompt_version}",
    )
    db.commit()
    return {
        "run_id": run_id,
        "consultation_id": str(rec.id),
        "agent_name": payload.agent_name,
        "model_version": payload.model_version,
        "prompt_version": payload.prompt_version,
        "status": "QUEUED",
    }
