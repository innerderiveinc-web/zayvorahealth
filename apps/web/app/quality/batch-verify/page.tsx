"use client";

import React, { useState } from "react";

const API_BASE_URL =
  process.env.NEXT_PUBLIC_GATEWAY_URL ||
  process.env.NEXT_PUBLIC_THERAPEUTIC_API_URL ||
  "http://localhost:8000";

interface BatchVerificationResult {
  batch_number: string;
  product_name?: string;
  regulatory_track?: string;
  manufacturing_date?: string;
  expiry_date?: string;
  qc_release_status?: string;
}

export default function BatchVerifyPage() {
  const [batchNumber, setBatchNumber] = useState("");
  const [result, setResult] = useState<BatchVerificationResult | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  const handleVerify = async (e: React.FormEvent) => {
    e.preventDefault();
    setError(null);
    setResult(null);
    const cleaned = batchNumber.trim();
    if (!cleaned) return;
    setLoading(true);
    try {
      const res = await fetch(
        `${API_BASE_URL}/api/v1/dispensary/batches/verify/${encodeURIComponent(cleaned)}`
      );
      if (!res.ok) {
        const body = await res.json().catch(() => ({}));
        throw new Error(
          body.detail || "Batch record could not be verified. Please contact ZAYVORA Quality Assurance."
        );
      }
      const data = (await res.json()) as BatchVerificationResult;
      setResult(data);
    } catch (err) {
      setError(err instanceof Error ? err.message : "Verification unavailable");
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="min-h-screen bg-[#F6F1E7] text-[#29342F] p-6 md:p-10">
      <div className="max-w-2xl mx-auto space-y-6">
        <header className="border-b border-[#DCD4C0] pb-4">
          <p className="text-xs uppercase tracking-widest text-[#07865E] font-semibold">
            ZAYVORA QUALITY &amp; TRACEABILITY
          </p>
          <h1 className="text-2xl sm:text-3xl font-bold text-[#153C30] mt-1">
            Batch QR &amp; Certificate of Analysis Lookup
          </h1>
          <p className="text-sm text-[#4A5952] mt-1">
            Enter your product batch number to verify manufacturing date, expiry, and quality release status.
          </p>
        </header>

        <form onSubmit={handleVerify} className="flex flex-col sm:flex-row gap-3">
          <input
            required
            value={batchNumber}
            onChange={(e) => setBatchNumber(e.target.value)}
            placeholder="Enter Batch Number (e.g. ZAY-2026-B01)"
            className="flex-1 rounded-lg border border-[#DCD4C0] bg-white px-4 py-2.5 text-sm text-[#29342F]"
          />
          <button
            type="submit"
            disabled={loading}
            className="rounded-lg bg-[#153C30] hover:bg-[#0F2D24] px-5 py-2.5 text-sm font-semibold text-white"
          >
            {loading ? "Verifying..." : "Verify Batch"}
          </button>
        </form>

        {error && (
          <div role="alert" className="rounded-xl border border-amber-500/40 bg-amber-50 p-4 text-sm text-amber-900">
            {error}
          </div>
        )}

        {result && (
          <section className="rounded-2xl border border-[#DCD4C0] bg-white p-5 space-y-2 shadow-sm text-sm">
            <div className="flex items-center justify-between">
              <span className="font-mono font-bold text-[#153C30]">{result.batch_number}</span>
              <span className="rounded-full bg-[#07865E] text-white px-3 py-0.5 text-xs font-semibold">
                {result.qc_release_status || "UNVERIFIED"}
              </span>
            </div>
            {result.product_name && <p><strong>Product:</strong> {result.product_name}</p>}
            {result.regulatory_track && <p><strong>Regulatory Track:</strong> {result.regulatory_track}</p>}
            {result.manufacturing_date && <p><strong>Manufactured:</strong> {result.manufacturing_date}</p>}
            {result.expiry_date && <p><strong>Expiry:</strong> {result.expiry_date}</p>}
          </section>
        )}
      </div>
    </main>
  );
}
