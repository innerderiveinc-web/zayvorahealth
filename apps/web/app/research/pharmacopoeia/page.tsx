"use client";

import React, { useEffect, useState } from "react";

const API_BASE_URL =
  process.env.NEXT_PUBLIC_GATEWAY_URL ||
  process.env.NEXT_PUBLIC_KNOWLEDGE_API_URL ||
  "http://localhost:8000";

interface HerbMonograph {
  id?: string;
  common_name?: string;
  botanical_name?: string;
  unani_name?: string;
  mizaj?: string;
  afaal?: string;
  classical_reference?: string;
  modern_evidence?: string;
  safety_warnings?: string;
}

export default function PharmacopoeiaPage() {
  const [query, setQuery] = useState("");
  const [herbs, setHerbs] = useState<HerbMonograph[]>([]);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    let active = true;
    async function load() {
      try {
        const res = await fetch(`${API_BASE_URL}/api/v1/mufradat`);
        if (!res.ok) throw new Error(`Pharmacopoeia service returned ${res.status}`);
        const data = await res.json();
        if (active && Array.isArray(data)) setHerbs(data);
      } catch (err) {
        if (active) {
          setError(err instanceof Error ? err.message : "Unable to load Pharmacopoeia records");
        }
      } finally {
        if (active) setLoading(false);
      }
    }
    load();
    return () => {
      active = false;
    };
  }, []);

  const filtered = herbs.filter((h) =>
    `${h.common_name || ""} ${h.botanical_name || ""} ${h.unani_name || ""}`
      .toLowerCase()
      .includes(query.trim().toLowerCase())
  );

  return (
    <main className="min-h-screen bg-[#F6F1E7] text-[#29342F] p-6 md:p-10">
      <div className="max-w-5xl mx-auto space-y-6">
        <header className="border-b border-[#DCD4C0] pb-4">
          <p className="text-xs uppercase tracking-widest text-[#07865E] font-semibold">
            ZAYVORA RESEARCH &amp; EVIDENCE
          </p>
          <h1 className="text-2xl sm:text-3xl font-bold text-[#153C30] mt-1">
            Unani Pharmacopoeia &amp; Medicinal Herb Monographs
          </h1>
          <p className="text-sm text-[#4A5952] mt-1">
            Traditional Unani textual references and modern clinical evidence are classified separately with full source provenance.
          </p>
        </header>

        <input
          type="search"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Search by Common Name, Botanical Name, or Unani Name..."
          className="w-full rounded-lg border border-[#DCD4C0] bg-white px-4 py-2.5 text-sm text-[#29342F]"
        />

        {error && (
          <div role="alert" className="rounded-xl border border-amber-500/40 bg-amber-50 p-4 text-sm text-amber-900">
            {error}
          </div>
        )}

        {loading ? (
          <p className="text-sm text-[#4A5952]">Loading structured herb monographs...</p>
        ) : filtered.length === 0 ? (
          <p className="text-sm text-[#4A5952]">No matching herb monographs found.</p>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {filtered.map((h, i) => (
              <article
                key={h.id || i}
                className="rounded-2xl border border-[#DCD4C0] bg-white p-5 space-y-2 shadow-sm text-xs"
              >
                <h2 className="text-base font-bold text-[#153C30]">
                  {h.unani_name || h.common_name || "Unani Monograph"}
                </h2>
                <p><strong>Common Name:</strong> {h.common_name || "—"}</p>
                <p><strong>Botanical Name:</strong> <em>{h.botanical_name || "—"}</em></p>
                <p><strong>Mizaj:</strong> {h.mizaj || "—"}</p>
                <p><strong>Afaal (Traditional Actions):</strong> {h.afaal || "—"}</p>
                <p><strong>Classical Reference:</strong> {h.classical_reference || "—"}</p>
                <p><strong>Modern Evidence:</strong> {h.modern_evidence || "Pending evidence review"}</p>
                <p className="text-amber-900"><strong>Safety &amp; Contraindications:</strong> {h.safety_warnings || "Verify practitioner guidance"}</p>
              </article>
            ))}
          </div>
        )}
      </div>
    </main>
  );
}
