"use client";

import React, { useState } from "react";
import { ConsultationV2Session, getConsultationV2 } from "@/lib/consultationsV2Api";

const PATIENT_VISIBLE_STATES = new Set(["PRESCRIPTION_RELEASED", "PRESCRIPTION_DELIVERED"]);

export default function PatientPrescriptionsV2Page() {
  const [consultationId, setConsultationId] = useState("");
  const [session, setSession] = useState<ConsultationV2Session | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  const handleLoadReleasedPrescription = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    setSession(null);
    const token = typeof window !== "undefined" ? localStorage.getItem("zayvora_token") || "" : "";
    if (!token) {
      setError("Please sign in to view your released prescriptions.");
      return;
    }
    setLoading(true);
    try {
      const data = await getConsultationV2(token, consultationId.trim());
      if (!PATIENT_VISIBLE_STATES.has(data.prescription_state)) {
        setError(
          `Prescription is currently in '${data.prescription_state}' state. Only clinician-released prescriptions are visible to patients.`
        );
        return;
      }
      setSession(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Unable to load prescription");
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="min-h-screen bg-[#F6F1E7] text-[#29342F] p-6 md:p-8 space-y-6">
      <header className="border-b border-[#DCD4C0] pb-4">
        <p className="text-xs uppercase tracking-widest text-[#07865E] font-semibold">
          ZAYVORA PATIENT PORTAL
        </p>
        <h1 className="text-2xl font-bold text-[#153C30]">Released Prescriptions & Care Summary</h1>
        <p className="text-xs text-[#4A5952] mt-1">
          Only clinician-approved, digitally signed, and released prescriptions are displayed here.
        </p>
      </header>

      <form onSubmit={handleLoadReleasedPrescription} className="flex flex-col sm:flex-row gap-3">
        <input
          required
          value={consultationId}
          onChange={(e) => setConsultationId(e.target.value)}
          placeholder="Enter Consultation ID (e.g. CONS-V2-...)"
          className="flex-1 rounded-lg border border-[#DCD4C0] bg-white px-3 py-2 text-sm text-[#29342F]"
        />
        <button
          type="submit"
          disabled={loading}
          className="rounded-lg bg-[#153C30] hover:bg-[#0F2D24] px-4 py-2 text-sm font-semibold text-white"
        >
          {loading ? "Loading..." : "View Released Prescription"}
        </button>
      </form>

      {error && (
        <div role="alert" className="rounded-lg border border-amber-500/40 bg-amber-50 p-3 text-sm text-amber-900">
          {error}
        </div>
      )}

      {session && (
        <section className="rounded-xl border border-[#DCD4C0] bg-white p-5 space-y-3 shadow-sm">
          <div className="flex items-center justify-between">
            <span className="text-xs font-mono text-[#07865E] font-semibold">{session.consultation_id}</span>
            <span className="rounded-full bg-[#153C30] text-white px-3 py-1 text-xs font-semibold">
              {session.prescription_state}
            </span>
          </div>
          <p className="text-xs text-[#4A5952]">
            Created: {session.created_at_utc} • Safety Status: {session.safety_review.verdict}
          </p>
        </section>
      )}
    </main>
  );
}
