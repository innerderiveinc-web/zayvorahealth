"use client";

import React, { useState } from "react";
import { VIVIDCommandShell } from "@/components/VIVIDCommandShell";
import {
  ConsultationV2Session,
  NarrativeLanguage,
  PrescriptionLifecycleState,
  SafetyVerdictV2,
  createConsultationV2,
  recordSafetyReviewV2,
  transitionPrescriptionLifecycleV2,
  updateIntakeV2,
  updatePerspectivesV2,
} from "@/lib/consultationsV2Api";

const LIFECYCLE_STEPS: Exclude<PrescriptionLifecycleState, "NONE">[] = [
  "AI_GENERATED",
  "CLINICIAN_REVIEWED",
  "PRESCRIPTION_APPROVED",
  "PRESCRIPTION_SIGNED",
  "PRESCRIPTION_RELEASED",
  "PRESCRIPTION_DELIVERED",
];

export default function ConsultationDeskV2Page() {
  const [patientId, setPatientId] = useState("");
  const [language, setLanguage] = useState<NarrativeLanguage>("en");
  const [narrative, setNarrative] = useState("");
  const [complaintsText, setComplaintsText] = useState("");
  const [duration, setDuration] = useState("");
  const [missingInfoText, setMissingInfoText] = useState("");
  const [clinicianConfirmed, setClinicianConfirmed] = useState(false);

  const [unaniNotes, setUnaniNotes] = useState("");
  const [biomedicalNotes, setBiomedicalNotes] = useState("");
  const [integrativeNotes, setIntegrativeNotes] = useState("");

  const [safetyVerdict, setSafetyVerdict] = useState<SafetyVerdictV2>("UNKNOWN");
  const [safetyFinding, setSafetyFinding] = useState("");

  const [session, setSession] = useState<ConsultationV2Session | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [statusMsg, setStatusMsg] = useState<string | null>(null);

  const getToken = () =>
    (typeof window !== "undefined" ? localStorage.getItem("zayvora_token") || "" : "");

  const handleStartConsultation = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    setStatusMsg(null);
    const token = getToken();
    if (!token) {
      setError("Authentication required: please sign in as a clinician first.");
      return;
    }
    setLoading(true);
    try {
      const created = await createConsultationV2(token, {
        patient_id: patientId.trim(),
        original_narrative: narrative,
        narrative_language: language,
      });
      setSession(created);
      setStatusMsg(`Consultation ${created.consultation_id} created with verbatim narrative.`);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to create consultation");
    } finally {
      setLoading(false);
    }
  };

  const handleSaveIntake = async () => {
    if (!session) return;
    setError(null);
    setLoading(true);
    try {
      const updated = await updateIntakeV2(getToken(), session.consultation_id, {
        chief_complaints: complaintsText.split(",").map((s) => s.trim()).filter(Boolean),
        duration: duration || null,
        severity: null,
        associated_symptoms: [],
        missing_information: missingInfoText.split(",").map((s) => s.trim()).filter(Boolean),
        clinician_confirmed: clinicianConfirmed,
      });
      setSession(updated);
      setStatusMsg("Structured intake saved separately from verbatim narrative.");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to save intake");
    } finally {
      setLoading(false);
    }
  };

  const handleSavePerspectives = async () => {
    if (!session) return;
    setError(null);
    setLoading(true);
    try {
      const updated = await updatePerspectivesV2(getToken(), session.consultation_id, {
        unani_perspective: { assessment: unaniNotes },
        biomedical_perspective: { assessment: biomedicalNotes },
        integrative_summary: { summary: integrativeNotes },
      });
      setSession(updated);
      setStatusMsg("Separate Unani, Biomedical, and Integrative perspectives recorded.");
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to save perspectives");
    } finally {
      setLoading(false);
    }
  };

  const handleSafetyReview = async () => {
    if (!session) return;
    setError(null);
    setLoading(true);
    try {
      const updated = await recordSafetyReviewV2(getToken(), session.consultation_id, {
        verdict: safetyVerdict,
        findings: safetyFinding ? [safetyFinding] : [],
      });
      setSession(updated);
      setStatusMsg(`Safety Firewall evaluated: ${updated.safety_review.verdict}`);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Failed to record safety review");
    } finally {
      setLoading(false);
    }
  };

  const handleTransitionRx = async (target: Exclude<PrescriptionLifecycleState, "NONE">) => {
    if (!session) return;
    setError(null);
    setLoading(true);
    try {
      const updated = await transitionPrescriptionLifecycleV2(getToken(), session.consultation_id, {
        target_state: target,
      });
      setSession(updated);
      setStatusMsg(`Prescription lifecycle transitioned to ${updated.prescription_state}`);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Transition blocked");
    } finally {
      setLoading(false);
    }
  };

  return (
    <VIVIDCommandShell title="Consultation Desk V2">
    <main className="min-h-screen bg-[#0A0F1D] text-slate-100 p-6 md:p-8 space-y-6">
      <header className="border-b border-slate-800 pb-4 flex flex-col md:flex-row md:items-center md:justify-between gap-3">
        <div>
          <p className="text-xs uppercase tracking-widest text-[#079E9A] font-semibold">
            ZAYVORA HEALTH OS 2.0 • MATAB
          </p>
          <h1 className="text-2xl font-bold text-white">Consultation Desk V2 & Prescription Studio</h1>
        </div>
        {session && (
          <div className="text-xs bg-slate-900 border border-slate-700 rounded-lg px-3 py-2 tabular-nums">
            <span className="text-slate-400">Session:</span>{" "}
            <span className="font-mono text-[#D4E98A]">{session.consultation_id}</span> •{" "}
            <span className="text-slate-400">Rx:</span>{" "}
            <span className="font-semibold text-[#07865E]">{session.prescription_state}</span>
          </div>
        )}
      </header>

      {error && (
        <div role="alert" className="rounded-lg border border-red-500/40 bg-red-950/50 p-3 text-sm text-red-200">
          {error}
        </div>
      )}
      {statusMsg && (
        <div role="status" className="rounded-lg border border-emerald-500/40 bg-emerald-950/40 p-3 text-sm text-emerald-200">
          {statusMsg}
        </div>
      )}

      {/* Step 1-3: Patient Selection & Verbatim Multilingual Narrative */}
      <section className="rounded-xl border border-slate-800 bg-[#0F172A] p-5 space-y-4">
        <h2 className="text-lg font-semibold text-white">1. Clinical Narrative (Verbatim Preserved)</h2>
        <form onSubmit={handleStartConsultation} className="space-y-4">
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            <label className="block text-sm">
              <span className="text-slate-300">Patient ID / MRN</span>
              <input
                required
                value={patientId}
                onChange={(e) => setPatientId(e.target.value)}
                placeholder="e.g. PAT-UUID-001"
                className="mt-1 w-full rounded-lg border border-slate-700 bg-slate-900 px-3 py-2 text-sm text-white"
              />
            </label>
            <label className="block text-sm">
              <span className="text-slate-300">Narrative Language</span>
              <select
                value={language}
                onChange={(e) => setLanguage(e.target.value as NarrativeLanguage)}
                className="mt-1 w-full rounded-lg border border-slate-700 bg-slate-900 px-3 py-2 text-sm text-white"
              >
                <option value="en">English</option>
                <option value="roman_ur">Roman Urdu</option>
                <option value="ur">Urdu (RTL)</option>
                <option value="hi">Hindi</option>
                <option value="mixed">Mixed</option>
              </select>
            </label>
          </div>

          <label className="block text-sm">
            <span className="text-slate-300">Patient Complaint & History (Verbatim)</span>
            <textarea
              required
              rows={4}
              dir={language === "ur" ? "rtl" : "ltr"}
              value={narrative}
              onChange={(e) => setNarrative(e.target.value)}
              placeholder="Enter patient's exact complaint and clinical narrative..."
              className="mt-1 w-full rounded-lg border border-slate-700 bg-slate-900 px-3 py-2 text-sm text-white"
            />
          </label>

          <button
            type="submit"
            disabled={loading}
            className="rounded-lg bg-[#07865E] hover:bg-[#153C30] px-4 py-2 text-sm font-semibold text-white transition"
          >
            {loading ? "Saving..." : "Start Consultation V2 Session"}
          </button>
        </form>
      </section>

      {session && (
        <>
          {/* Step 4: Structured Intake */}
          <section className="rounded-xl border border-slate-800 bg-[#0F172A] p-5 space-y-4">
            <h2 className="text-lg font-semibold text-white">2. Structured Intake (Clinician Confirmed)</h2>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              <input
                value={complaintsText}
                onChange={(e) => setComplaintsText(e.target.value)}
                placeholder="Chief complaints (comma-separated)"
                className="rounded-lg border border-slate-700 bg-slate-900 px-3 py-2 text-sm text-white"
              />
              <input
                value={duration}
                onChange={(e) => setDuration(e.target.value)}
                placeholder="Duration (e.g. 14 days)"
                className="rounded-lg border border-slate-700 bg-slate-900 px-3 py-2 text-sm text-white"
              />
              <input
                value={missingInfoText}
                onChange={(e) => setMissingInfoText(e.target.value)}
                placeholder="Missing info (e.g. LFT, HbA1c)"
                className="rounded-lg border border-slate-700 bg-slate-900 px-3 py-2 text-sm text-white"
              />
            </div>
            <label className="inline-flex items-center gap-2 text-sm text-slate-300">
              <input
                type="checkbox"
                checked={clinicianConfirmed}
                onChange={(e) => setClinicianConfirmed(e.target.checked)}
              />
              I confirm structured intake accurately reflects the patient narrative
            </label>
            <div>
              <button
                type="button"
                onClick={handleSaveIntake}
                disabled={loading}
                className="rounded-lg bg-slate-800 hover:bg-slate-700 border border-slate-600 px-4 py-2 text-sm font-medium text-white"
              >
                Save Structured Intake
              </button>
            </div>
          </section>

          {/* Step 6: Separate Clinical Perspectives */}
          <section className="rounded-xl border border-slate-800 bg-[#0F172A] p-5 space-y-4">
            <h2 className="text-lg font-semibold text-white">
              3. Separate Clinical Perspectives (Unani • Biomedical • Integrative)
            </h2>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              <textarea
                rows={4}
                value={unaniNotes}
                onChange={(e) => setUnaniNotes(e.target.value)}
                placeholder="Unani Perspective (Mizaj, Afaal, Mufradat/Murakkabat considerations)..."
                className="rounded-lg border border-[#153C30] bg-slate-900 px-3 py-2 text-sm text-white"
              />
              <textarea
                rows={4}
                value={biomedicalNotes}
                onChange={(e) => setBiomedicalNotes(e.target.value)}
                placeholder="Biomedical Perspective (Differential, labs, red flags)..."
                className="rounded-lg border border-blue-900 bg-slate-900 px-3 py-2 text-sm text-white"
              />
              <textarea
                rows={4}
                value={integrativeNotes}
                onChange={(e) => setIntegrativeNotes(e.target.value)}
                placeholder="Integrative Summary (Agreement, differences, uncertainty)..."
                className="rounded-lg border border-[#C7A66A]/40 bg-slate-900 px-3 py-2 text-sm text-white"
              />
            </div>
            <button
              type="button"
              onClick={handleSavePerspectives}
              disabled={loading}
              className="rounded-lg bg-slate-800 hover:bg-slate-700 border border-slate-600 px-4 py-2 text-sm font-medium text-white"
            >
              Record Clinical Perspectives
            </button>
          </section>

          {/* Step 8: Deterministic Safety Firewall */}
          <section className="rounded-xl border border-slate-800 bg-[#0F172A] p-5 space-y-4">
            <h2 className="text-lg font-semibold text-white">4. Deterministic Safety Firewall</h2>
            <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
              <select
                value={safetyVerdict}
                onChange={(e) => setSafetyVerdict(e.target.value as SafetyVerdictV2)}
                className="rounded-lg border border-slate-700 bg-slate-900 px-3 py-2 text-sm text-white"
              >
                <option value="UNKNOWN">UNKNOWN (Blocks Approval)</option>
                <option value="INSUFFICIENT_DATA">INSUFFICIENT_DATA (Blocks Approval)</option>
                <option value="BLOCK">BLOCK (Blocks Approval)</option>
                <option value="WARNING">WARNING (Requires Clinician Ack)</option>
                <option value="PASS">PASS (Cleared)</option>
              </select>
              <input
                value={safetyFinding}
                onChange={(e) => setSafetyFinding(e.target.value)}
                placeholder="Safety finding / lab / interaction note"
                className="rounded-lg border border-slate-700 bg-slate-900 px-3 py-2 text-sm text-white"
              />
            </div>
            <button
              type="button"
              onClick={handleSafetyReview}
              disabled={loading}
              className="rounded-lg bg-[#079E9A] hover:bg-[#067D7A] px-4 py-2 text-sm font-semibold text-white"
            >
              Record Safety Evaluation ({session.safety_review.verdict})
            </button>
          </section>

          {/* Step 9-12: Governed Prescription Studio Lifecycle */}
          <section className="rounded-xl border border-slate-800 bg-[#0F172A] p-5 space-y-4">
            <h2 className="text-lg font-semibold text-white">5. Governed Prescription Studio Lifecycle</h2>
            <div className="flex flex-wrap gap-2">
              {LIFECYCLE_STEPS.map((st) => (
                <button
                  key={st}
                  type="button"
                  disabled={loading}
                  onClick={() => handleTransitionRx(st)}
                  className={`rounded-lg px-3 py-2 text-xs font-semibold border transition ${
                    session.prescription_state === st
                      ? "bg-[#07865E] border-[#D4E98A] text-white"
                      : "bg-slate-900 border-slate-700 text-slate-300 hover:border-slate-500"
                  }`}
                >
                  {st}
                </button>
              ))}
            </div>

            <div className="pt-2 border-t border-slate-800">
              <h3 className="text-xs font-semibold uppercase tracking-wider text-slate-400 mb-2">
                Immutable Audit Events ({session.audit_events.length})
              </h3>
              <ul className="space-y-1 text-xs text-slate-300 font-mono">
                {session.audit_events.map((ev, idx) => (
                  <li key={idx}>
                    [{ev.timestamp_utc}] {ev.action} — {ev.detail} ({ev.actor_user_id})
                  </li>
                ))}
              </ul>
            </div>
          </section>
        </>
      )}
    </main>
    </VIVIDCommandShell>
  );
}
