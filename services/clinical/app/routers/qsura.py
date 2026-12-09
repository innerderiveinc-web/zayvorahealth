from __future__ import annotations

from datetime import datetime, timezone
from typing import Any
from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field

from app.core.auth_dependency import CurrentUser, get_current_user, require_permission
from app.qsura.communication_broker import MESSAGE_TEMPLATES, QSURACommunicationBroker

router = APIRouter(prefix="/api/v1/qsura", tags=["qsura-clinical-communication"])

_QSURA_BROKER = QSURACommunicationBroker()
_DELIVERY_RECEIPTS: dict[str, dict[str, Any]] = {}


class NotificationSendRequest(BaseModel):
    channel: str = Field(pattern="^(whatsapp|sms|email|webhook)$")
    recipient: str = Field(min_length=3, max_length=100)
    message_type: str = Field(min_length=3, max_length=100)
    parameters: dict[str, Any]
    patient_consent_verified: bool = Field(default=False)


class DeliveryReceiptWebhook(BaseModel):
    provider_message_id: str = Field(min_length=3, max_length=120)
    status: str = Field(pattern="^(SENT|DELIVERED|READ|FAILED)$")
    provider_error: str | None = None


@router.post("/send")
def send_qsura_notification(
    payload: NotificationSendRequest,
    user: CurrentUser = Depends(require_permission("patient.write")),
):
    """Dispatches a compliant, templated clinical message to patients or clinicians.
    Never marks a message DELIVERED until provider webhook acknowledgement arrives."""
    try:
        record = _QSURA_BROKER.send_notification(
            channel=payload.channel,
            recipient=payload.recipient,
            message_type=payload.message_type,
            parameters=payload.parameters,
            patient_consent_verified=payload.patient_consent_verified,
        )
        if isinstance(record, dict):
            record["delivery_status"] = "QUEUED_FOR_PROVIDER_ACK"
        return record
    except (ValueError, PermissionError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


@router.post("/webhook/delivery-receipt")
def record_delivery_receipt(
    payload: DeliveryReceiptWebhook,
    user: CurrentUser = Depends(get_current_user),
):
    """Records provider webhook delivery acknowledgement (SENT/DELIVERED/READ/FAILED)."""
    receipt = {
        "provider_message_id": payload.provider_message_id,
        "status": payload.status,
        "provider_error": payload.provider_error,
        "acknowledged_at_utc": datetime.now(timezone.utc).isoformat(),
        "organization_id": user.organization_id,
    }
    _DELIVERY_RECEIPTS[payload.provider_message_id] = receipt
    return receipt


@router.get("/delivery-status/{provider_message_id}")
def get_delivery_status(
    provider_message_id: str,
    user: CurrentUser = Depends(require_permission("patient.read")),
):
    receipt = _DELIVERY_RECEIPTS.get(provider_message_id)
    if not receipt or receipt["organization_id"] != user.organization_id:
        return {"provider_message_id": provider_message_id, "status": "PENDING_PROVIDER_ACK"}
    return receipt


@router.get("/templates")
def list_qsura_templates(
    user: CurrentUser = Depends(require_permission("patient.read")),
):
    """Returns approved HSM / DLT templates with parameter definitions."""
    return MESSAGE_TEMPLATES


@router.get("/logs")
def list_qsura_logs(
    user: CurrentUser = Depends(require_permission("patient.read")),
):
    """Returns the dispatch audit log for the current organization."""
    return _QSURA_BROKER.dispatched_logs
