"use client";

import React, { useEffect, useState } from "react";
import { VIVIDCommandShell } from "@/components/VIVIDCommandShell";
import {
  MizajTemperamentItem,
  OrganAxisVersionsResponse,
  fetchMizajTemperaments,
  fetchOrganAxisVersions,
} from "@/lib/intelligenceV2Api";

const CLINICAL_BRAIN_SUBSYSTEMS = [
  {
    id: "vision-ai",
    title: "1. Vision AI: Al-Mu'ayanah Bil-Basar",
    detail: "Fahs-ul-Lisan (Saburra coating, color, moisture) & Fahs-ul-Qarura morphological analysis.",
    href: "/doctor/consultation-v2",
  },
  {
    id: "interaction-sentinel",
    title: "2. Herb-Allopathy Interaction Sentinel",
    detail: "Deterministic safety & Schedule E(1) toxicity screening before prescription authorization.",
    href: "/doctor/consultation-v2",
  },
  {
    id: "badal-adwiya",
    title: "3. Badal-e-Adwiya Engine",
    detail: "Stock-aware classical bio-equivalent botanical substitution with Mizaj parity.",
    href: "/doctor/nuskha",
  },
  {
    id: "classical-citations",
    title: "4. Classical Evidence Citation Engine",
    detail: "Traceable citations across Al-Qanoon, Al-Hawi, Kamil al-Sina'a, UPI & NFUM.",
    href: "/research/pharmacopoeia",
  },
  {
    id: "digital-twin",
    title: "5. Prognostic Digital Twin",
    detail: "15-to-30 day recovery trajectory modeling across 12 Organ-Axis & Mizaj baselines.",
    href: "/doctor/axes-12-cockpit",
  },
  {
    id: "voice-scribe",
    title: "6. Ambient Voice Scribe (Do-Zabani)",
    detail: "Verbatim English, Hindi, Urdu & Roman Urdu narrative capture separated from structured intake.",
    href: "/doctor/consultation-v2",
  },
];

const AFAAL_STAGES = [
  {
    stage: "1. Tanqiya (Elimination / Clearance)",
    role: "Evacuation of morbid matter (Akhlat-e-Fasida) after Nuzj maturation.",
    safety: "Schedule E(1) & Mushil contraindicated without Nuzj verification and organ-clearance labs.",
  },
  {
    stage: "2. Tahleel (Resolution)",
    role: "Dispersion of localized congestion and inflammatory stasis.",
    safety: "Monitor vital signs, hydration, and local/systemic tolerance.",
  },
  {
    stage: "3. Taqwiyaat (Organ Tonification)",
    role: "Restoration of organ-specific Quwwat and Mizaj equilibrium.",
    safety: "Verify hepatic/renal markers before sustained botanical tonification.",
  },
  {
    stage: "4. Hifz (Preservation / Asbab-e-Sitta)",
    role: "Longitudinal maintenance via diet (Ghiza), sleep, movement, and lifestyle.",
    safety: "Track patient-reported outcomes separately from clinician-verified clinical findings.",
  },
];

export default function ClinicalIntelligenceHubPage() {
  const [axisModels, setAxisModels] = useState<OrganAxisVersionsResponse | null>(null);
  const [selectedVersion, setSelectedVersion] = useState<string>("v4.0-12axis");
  const [temperaments, setTemperaments] = useState<MizajTemperamentItem[]>([]);
  const [observedMizajParams, setObservedMizajParams] = useState<number>(0);
  const [activeAfaalIndex, setActiveAfaalIndex] = useState<number>(0);
  const [loading, setLoading] = useState<boolean>(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    let mounted = true;
    async function load() {
      try {
        const [axesRes, mizajRes] = await Promise.all([
          fetchOrganAxisVersions(),
          fetchMizajTemperaments(),
        ]);
        if (!mounted) return;
        setAxisModels(axesRes);
        setSelectedVersion(axesRes.canonical_version || "v4.0-12axis");
        setTemperaments(mizajRes);
      } catch (err) {
        if (mounted) {
          setError(err instanceof Error ? err.message : "Failed to load taxonomy from ZKI service");
        }
      } finally {
        if (mounted) setLoading(false);
      }
    }
    load();
    return () => {
      mounted = false;
    };
  }, []);

  const currentModel = axisModels?.models?.[selectedVersion];
  const mizajCompletenessPct = Math.round((observedMizajParams / 48) * 100);

  return (
    <VIVIDCommandShell title="Clinical Intelligence Hub">
    <main className="min-h-screen bg-[#0A0F1D] text-slate-100 p-6 md:p-8 space-y-6">
      <header className="border-b border-slate-800 pb-4">
        <p className="text-xs uppercase tracking-widest text-[#079E9A] font-semibold">
          ZAYVORA HEALTH OS 2.0 • CLINICAL INTELLIGENCE
        </p>
        <h1 className="text-2xl font-bold text-white">
          Mizaj (48-Param) • 12 Organ-Axis • Afaal Framework
        </h1>
        <p className="text-xs text-slate-400 mt-1">
          Preserves classical Unani epistemology separately from biomedical diagnosis. Missing parameters are never inferred.
        </p>
      </header>

      {error && (
        <div role="alert" className="rounded-lg border border-amber-500/40 bg-amber-950/40 p-3 text-sm text-amber-200">
          ZKI Backend Notice: {error}
        </div>
      )}

      {/* 1. Versioned Organ-Axis Governance */}
      <section className="rounded-xl border border-slate-800 bg-[#0F172A] p-5 space-y-4">
        <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-3">
          <div>
            <h2 className="text-lg font-semibold text-white">12 Organ-Axis Intelligence</h2>
            <p className="text-xs text-slate-400">
              Canonical vs Legacy versions are explicitly separated so scores are never mixed.
            </p>
          </div>
          {axisModels && (
            <select
              aria-label="Organ-Axis Methodology Version"
              value={selectedVersion}
              onChange={(e) => setSelectedVersion(e.target.value)}
              className="rounded-lg border border-slate-700 bg-slate-900 px-3 py-2 text-xs text-white"
            >
              {Object.entries(axisModels.models).map(([ver, info]) => (
                <option key={ver} value={ver}>
                  {ver} ({info.axis_count} axes • {info.status})
                </option>
              ))}
            </select>
          )}
        </div>

        {loading ? (
          <p className="text-sm text-slate-400">Loading versioned Organ-Axis models from ZKI...</p>
        ) : currentModel ? (
          <>
            <div className="text-xs text-slate-300 bg-slate-900/80 border border-slate-800 rounded-lg px-3 py-2">
              <span className="font-semibold text-[#07865E]">{currentModel.status}</span> — {currentModel.source}
            </div>
            <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-3">
              {currentModel.axes.map((axis, idx) => (
                <div
                  key={axis.code}
                  className="rounded-lg border border-slate-800 bg-slate-900/70 p-3 space-y-1"
                >
                  <div className="flex items-center justify-between text-xs">
                    <span className="font-mono text-[#079E9A] tabular-nums">#{idx + 1}</span>
                    <span className="text-slate-500 font-mono">{axis.code}</span>
                  </div>
                  <div className="text-sm font-semibold text-white">{axis.name}</div>
                  <div className="text-xs text-slate-400">{axis.translation}</div>
                </div>
              ))}
            </div>
          </>
        ) : null}
      </section>

      {/* 2. 48-Parameter Mizaj Completeness */}
      <section className="rounded-xl border border-slate-800 bg-[#0F172A] p-5 space-y-4">
        <h2 className="text-lg font-semibold text-white">Mizaj Intelligence (48-Parameter Framework)</h2>
        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-3">
          {temperaments.map((t) => (
            <div key={t.temperament} className="rounded-lg border border-slate-800 bg-slate-900 p-3">
              <div className="text-sm font-semibold text-[#C7A66A]">{t.temperament}</div>
              <div className="text-xs text-white">{t.translation}</div>
              <div className="text-xs text-slate-400 mt-1">{t.quality}</div>
            </div>
          ))}
        </div>

        <div className="pt-2 space-y-2">
          <div className="flex items-center justify-between text-xs text-slate-300 tabular-nums">
            <span>Observed Mizaj Parameters (out of 48)</span>
            <span className="font-semibold text-[#D4E98A]">
              {observedMizajParams} / 48 ({mizajCompletenessPct}% complete)
            </span>
          </div>
          <input
            type="range"
            min={0}
            max={48}
            value={observedMizajParams}
            onChange={(e) => setObservedMizajParams(Number(e.target.value))}
            className="w-full accent-[#07865E]"
          />
          {observedMizajParams < 48 && (
            <p className="text-xs text-amber-300">
              Uncertainty Indicator: {48 - observedMizajParams} parameters unrecorded — system will not infer missing values.
            </p>
          )}
        </div>
      </section>

      {/* 3. Afaal Therapeutic Workflow */}
      <section className="rounded-xl border border-slate-800 bg-[#0F172A] p-5 space-y-4">
        <h2 className="text-lg font-semibold text-white">Afaal Therapeutic Cascade</h2>
        <div className="grid grid-cols-1 md:grid-cols-4 gap-3">
          {AFAAL_STAGES.map((item, idx) => (
            <button
              key={item.stage}
              type="button"
              onClick={() => setActiveAfaalIndex(idx)}
              className={`text-left rounded-lg border p-3 transition ${
                activeAfaalIndex === idx
                  ? "border-[#07865E] bg-[#153C30]/40"
                  : "border-slate-800 bg-slate-900/60 hover:border-slate-700"
              }`}
            >
              <div className="text-xs font-semibold text-[#D4E98A]">{item.stage}</div>
              <p className="text-xs text-slate-300 mt-1">{item.role}</p>
            </button>
          ))}
        </div>
        <div className="rounded-lg border border-slate-800 bg-slate-900 p-3 text-xs text-slate-200">
          <span className="font-semibold text-[#E58D75]">Safety & Monitoring Requirement:</span>{" "}
          {AFAAL_STAGES[activeAfaalIndex].safety}
        </div>
      </section>

      {/* 4. Original ZAYVORA VIVID™ Clinical Diagrams (Illustrative Only) */}
      <section className="rounded-xl border border-slate-800 bg-[#0F172A] p-5 space-y-4">
        <h2 className="text-lg font-semibold text-white">Original Visual Intelligence Reference</h2>
        <p className="text-xs text-slate-400">
          Illustrative architectural diagrams only — never substituted for patient-specific diagnostic evidence.
        </p>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
          <figure className="rounded-lg border border-slate-800 bg-[#F6F1E7] p-2">
            <img
              src="/assets/vivid/organ_axis_diagram.svg"
              alt="ZAYVORA 12 Organ-Axis Integrative Balance Diagram"
              className="w-full h-44 object-contain"
            />
            <figcaption className="text-[11px] text-[#29342F] text-center pt-1 font-medium">
              12 Organ-Axis Balance (v4.0)
            </figcaption>
          </figure>
          <figure className="rounded-lg border border-slate-800 bg-[#F6F1E7] p-2">
            <img
              src="/assets/vivid/mizaj_equilibrium.jpg"
              alt="Editorial botanical illustration of Hot, Moist, Cold, and Dry Mizaj equilibrium"
              className="w-full h-44 object-cover rounded"
            />
            <figcaption className="text-[11px] text-[#29342F] text-center pt-1 font-medium">
              Mizaj Botanical Equilibrium
            </figcaption>
          </figure>
          <figure className="rounded-lg border border-slate-800 bg-[#153C30] p-2">
            <img
              src="/assets/vivid/afaal_cascade.svg"
              alt="Four-stage Unani Afaal cascade: Tanqiya, Tahleel, Taqwiyaat, and Hifz"
              className="w-full h-44 object-contain"
            />
            <figcaption className="text-[11px] text-[#F6F1E7] text-center pt-1 font-medium">
              Afaal Therapeutic Cascade
            </figcaption>
          </figure>
        </div>
      </section>

      {/* 5. Hakeem Dr. Irfan Ashraf Clinical Brain v2.0 (6 Subsystems) */}
      <section className="rounded-xl border border-[#C7A66A]/40 bg-[#0F172A] p-5 space-y-4">
        <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between gap-2">
          <div>
            <p className="text-[11px] font-bold uppercase tracking-widest text-[#C7A66A]">
              AUTHORED BY HAKEEM DR. IRFAN ASHRAF (B.U.M.S.)
            </p>
            <h2 className="text-lg font-semibold text-white">
              ZAYVORA Clinical Brain v2.0 — 6 Core Subsystems
            </h2>
          </div>
          <span className="rounded-full bg-[#153C30] border border-[#07865E] text-[#D4E98A] px-3 py-1 text-xs font-semibold">
            UPI • NFUM • WHO TM • Clinician-Governed
          </span>
        </div>
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-3">
          {CLINICAL_BRAIN_SUBSYSTEMS.map((sub) => (
            <a
              key={sub.id}
              href={sub.href}
              className="rounded-lg border border-slate-800 bg-slate-900/80 hover:border-[#07865E] p-3.5 space-y-1.5 transition block"
            >
              <div className="text-sm font-semibold text-[#D4E98A]">{sub.title}</div>
              <p className="text-xs text-slate-300 leading-relaxed">{sub.detail}</p>
            </a>
          ))}
        </div>
      </section>
    </main>
    </VIVIDCommandShell>
  );
}
