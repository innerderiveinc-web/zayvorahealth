from __future__ import annotations

from datetime import datetime, timezone
from typing import Any
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.auth_dependency import CurrentUser, get_current_user, require_permission
from app.core.database import get_db
from app.models.clinical import CommunicationOutbox, DeliveryReceipt
from app.qsura.communication_broker import MESSAGE_TEMPLATES, QSURACommunicationBroker

router = APIRouter(prefix="/api/v1/qsura", tags=["qsura-clinical-communication"])

_QSURA_BROKER = QSURACommunicationBroker()


class NotificationSendRequest(BaseModel):
    channel: str = Field(pattern="^(whatsapp|sms|email|webhook)$")
    recipient: str = Field(min_length=3, max_length=100)
    message_type: str = Field(min_length=3, max_length=100)
    parameters: dict[str, Any]
    patient_consent_verified: bool = Field(default=False)
    patient_id: str | None = None


class DeliveryReceiptWebhook(BaseModel):
    provider_message_id: str = Field(min_length=3, max_length=120)
    status: str = Field(pattern="^(SENT|DELIVERED|READ|FAILED)$")
    provider_error: str | None = None


@router.post("/send")
def send_qsura_notification(
    payload: NotificationSendRequest,
    db: Session = Depends(get_db),
    user: CurrentUser = Depends(require_permission("patient.write")),
):
    """Dispatches a compliant, templated clinical message to patients or clinicians.
    Persists to communication_outbox and never marks DELIVERED until provider webhook ack arrives."""
    try:
        record = _QSURA_BROKER.send_notification(
            channel=payload.channel,
            recipient=payload.recipient,
            message_type=payload.message_type,
            parameters=payload.parameters,
            patient_consent_verified=payload.patient_consent_verified,
        )
    except (ValueError, PermissionError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    provider_msg_id = record.get("message_id") if isinstance(record, dict) else None
    outbox = CommunicationOutbox(
        organization_id=user.organization_id,
        patient_id=payload.patient_id,
        channel=payload.channel,
        recipient=payload.recipient,
        message_type=payload.message_type,
        payload=payload.parameters,
        delivery_status="QUEUED_FOR_PROVIDER_ACK",
        provider_message_id=provider_msg_id,
    )
    db.add(outbox)
    db.commit()
    db.refresh(outbox)

    if isinstance(record, dict):
        record["delivery_status"] = outbox.delivery_status
        record["outbox_id"] = str(outbox.id)
    return record


@router.post("/webhook/delivery-receipt")
def record_delivery_receipt(
    payload: DeliveryReceiptWebhook,
    db: Session = Depends(get_db),
    user: CurrentUser = Depends(get_current_user),
):
    """Records provider webhook delivery acknowledgement (SENT/DELIVERED/READ/FAILED)."""
    outbox = db.execute(
        select(CommunicationOutbox).where(
            CommunicationOutbox.provider_message_id == payload.provider_message_id,
            CommunicationOutbox.organization_id == user.organization_id,
        )
    ).scalar_one_or_none()
    if outbox:
        outbox.delivery_status = payload.status

    receipt = DeliveryReceipt(
        organization_id=user.organization_id,
        outbox_id=outbox.id if outbox else None,
        provider_message_id=payload.provider_message_id,
        status=payload.status,
        provider_error=payload.provider_error,
    )
    db.add(receipt)
    db.commit()
    db.refresh(receipt)

    return {
        "receipt_id": str(receipt.id),
        "provider_message_id": receipt.provider_message_id,
        "status": receipt.status,
        "provider_error": receipt.provider_error,
        "acknowledged_at_utc": receipt.acknowledged_at.isoformat() if receipt.acknowledged_at else datetime.now(timezone.utc).isoformat(),
        "organization_id": receipt.organization_id,
    }


@router.get("/delivery-status/{provider_message_id}")
def get_delivery_status(
    provider_message_id: str,
    db: Session = Depends(get_db),
    user: CurrentUser = Depends(require_permission("patient.read")),
):
    receipt = db.execute(
        select(DeliveryReceipt)
        .where(
            DeliveryReceipt.provider_message_id == provider_message_id,
            DeliveryReceipt.organization_id == user.organization_id,
        )
        .order_by(DeliveryReceipt.acknowledged_at.desc())
    ).scalars().first()
    if not receipt:
        return {"provider_message_id": provider_message_id, "status": "PENDING_PROVIDER_ACK"}
    return {
        "receipt_id": str(receipt.id),
        "provider_message_id": receipt.provider_message_id,
        "status": receipt.status,
        "provider_error": receipt.provider_error,
        "acknowledged_at_utc": receipt.acknowledged_at.isoformat() if receipt.acknowledged_at else "",
    }


@router.get("/templates")
def list_qsura_templates(
    user: CurrentUser = Depends(require_permission("patient.read")),
):
    """Returns approved HSM / DLT templates with parameter definitions."""
    return MESSAGE_TEMPLATES


@router.get("/logs")
def list_qsura_logs(
    db: Session = Depends(get_db),
    user: CurrentUser = Depends(require_permission("patient.read")),
):
    """Returns the persistent outbox dispatch log for the current organization."""
    rows = db.execute(
        select(CommunicationOutbox)
        .where(CommunicationOutbox.organization_id == user.organization_id)
        .order_by(CommunicationOutbox.created_at.desc())
        .limit(100)
    ).scalars().all()
    return [
        {
            "outbox_id": str(r.id),
            "provider_message_id": r.provider_message_id,
            "channel": r.channel,
            "recipient": r.recipient,
            "message_type": r.message_type,
            "delivery_status": r.delivery_status,
            "created_at_utc": r.created_at.isoformat() if r.created_at else "",
        }
        for r in rows
    ]
