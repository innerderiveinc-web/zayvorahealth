/**
 * ZAYVORA HEALTH OS 2.0 — Consultation Desk V2 API Client
 * Connects directly to /api/v2/consultations/* via API Gateway.
 */

const API_BASE_URL =
  process.env.NEXT_PUBLIC_GATEWAY_URL ||
  process.env.NEXT_PUBLIC_CLINICAL_API_URL ||
  "http://localhost:8000";

export type NarrativeLanguage = "en" | "hi" | "ur" | "roman_ur" | "mixed";
export type SafetyVerdictV2 = "PASS" | "WARNING" | "BLOCK" | "UNKNOWN" | "INSUFFICIENT_DATA";
export type PrescriptionLifecycleState =
  | "NONE"
  | "AI_GENERATED"
  | "CLINICIAN_REVIEWED"
  | "PRESCRIPTION_APPROVED"
  | "PRESCRIPTION_SIGNED"
  | "PRESCRIPTION_RELEASED"
  | "PRESCRIPTION_DELIVERED";

export interface ConsultationV2Session {
  consultation_id: string;
  organization_id: string;
  patient_id: string;
  created_by_user_id: string;
  created_at_utc: string;
  original_narrative: string;
  narrative_language: NarrativeLanguage;
  structured_intake: {
    chief_complaints: string[];
    duration?: string | null;
    severity?: string | null;
    associated_symptoms: string[];
    missing_information: string[];
    clinician_confirmed: boolean;
  } | null;
  perspectives: {
    unani_perspective: Record<string, unknown> | null;
    biomedical_perspective: Record<string, unknown> | null;
    integrative_summary: Record<string, unknown> | null;
  };
  safety_review: {
    verdict: SafetyVerdictV2;
    findings: string[];
    evaluated_by?: string;
    evaluated_at_utc?: string;
  };
  prescription_state: PrescriptionLifecycleState;
  audit_events: Array<{
    timestamp_utc: string;
    action: string;
    actor_user_id: string;
    actor_roles: string[];
    detail: string;
  }>;
}

async function v2Request<T>(path: string, token: string, options: RequestInit = {}): Promise<T> {
  const res = await fetch(`${API_BASE_URL}${path}`, {
    ...options,
    headers: {
      "Content-Type": "application/json",
      Authorization: `Bearer ${token}`,
      ...(options.headers || {}),
    },
  });
  if (!res.ok) {
    const errBody = await res.json().catch(() => ({}));
    throw new Error(errBody.detail || `Request failed (${res.status})`);
  }
  return res.json() as Promise<T>;
}

export function createConsultationV2(
  token: string,
  payload: { patient_id: string; original_narrative: string; narrative_language: NarrativeLanguage }
) {
  return v2Request<ConsultationV2Session>("/api/v2/consultations", token, {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

export function getConsultationV2(token: string, consultationId: string) {
  return v2Request<ConsultationV2Session>(`/api/v2/consultations/${consultationId}`, token);
}

export function updateIntakeV2(
  token: string,
  consultationId: string,
  payload: NonNullable<ConsultationV2Session["structured_intake"]>
) {
  return v2Request<ConsultationV2Session>(`/api/v2/consultations/${consultationId}/intake`, token, {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

export function updatePerspectivesV2(
  token: string,
  consultationId: string,
  payload: ConsultationV2Session["perspectives"]
) {
  return v2Request<ConsultationV2Session>(`/api/v2/consultations/${consultationId}/perspectives`, token, {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

export function recordSafetyReviewV2(
  token: string,
  consultationId: string,
  payload: { verdict: SafetyVerdictV2; findings: string[] }
) {
  return v2Request<ConsultationV2Session>(`/api/v2/consultations/${consultationId}/safety-review`, token, {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

export function transitionPrescriptionLifecycleV2(
  token: string,
  consultationId: string,
  payload: { target_state: Exclude<PrescriptionLifecycleState, "NONE">; notes?: string }
) {
  return v2Request<ConsultationV2Session>(
    `/api/v2/consultations/${consultationId}/prescription-lifecycle`,
    token,
    {
      method: "POST",
      body: JSON.stringify(payload),
    }
  );
}
