"use client";

import React, { useState } from "react";
import Link from "next/link";

const VIVID_MODULE_GROUPS = [
  {
    group: "ZAYVORA MATAB",
    items: [
      { label: "Consultation Desk V2", href: "/doctor/consultation-v2", tag: "MATAB" },
      { label: "Doctor Dashboard", href: "/doctor", tag: "OPD" },
      { label: "Nuskha Builder", href: "/doctor/nuskha", tag: "RX" },
    ],
  },
  {
    group: "CLINICAL INTELLIGENCE",
    items: [
      { label: "Mizaj & 12 Organ-Axis Hub", href: "/doctor/clinical-intelligence", tag: "ZKI" },
      { label: "Unani Pharmacopoeia", href: "/research/pharmacopoeia", tag: "HERBS" },
      { label: "Hakeem Sahab AI", href: "/doctor/hakeem-sahab", tag: "COPILOT" },
    ],
  },
  {
    group: "PHARMACY & GOVERNANCE",
    items: [
      { label: "Batch QR Traceability", href: "/quality/batch-verify", tag: "QC" },
      { label: "Pharmacy Dispensary", href: "/pharmacy", tag: "FEFO" },
      { label: "Admin Command Centre", href: "/admin", tag: "ADMIN" },
    ],
  },
  {
    group: "PATIENT & PUBLIC",
    items: [
      { label: "Released Prescriptions", href: "/patient/prescriptions-v2", tag: "PORTAL" },
      { label: "Public Website", href: "/", tag: "WEB" },
    ],
  },
];

export function VIVIDCommandShell({
  title,
  children,
}: {
  title: string;
  children: React.ReactNode;
}) {
  const [query, setQuery] = useState("");
  const [collapsed, setCollapsed] = useState(false);

  return (
    <div className="min-h-screen bg-[#0A0F1D] text-slate-100 flex flex-col md:flex-row">
      <aside
        className={`${
          collapsed ? "md:w-20" : "md:w-72"
        } w-full border-b md:border-b-0 md:border-r border-slate-800 bg-[#0F172A] p-4 space-y-4 transition-all`}
      >
        <div className="flex items-center justify-between gap-2">
          {!collapsed && (
            <div>
              <p className="text-xs font-bold tracking-widest text-[#D4E98A]">ZAYVORA VIVID™</p>
              <p className="text-[11px] text-slate-400">{title}</p>
            </div>
          )}
          <button
            type="button"
            onClick={() => setCollapsed((c) => !c)}
            aria-label="Toggle sidebar"
            className="rounded-lg border border-slate-700 px-2 py-1 text-xs text-slate-300 hover:bg-slate-800"
          >
            {collapsed ? "→" : "←"}
          </button>
        </div>

        {!collapsed && (
          <input
            type="search"
            aria-label="Quick module search"
            value={query}
            onChange={(e) => setQuery(e.target.value)}
            placeholder="Search Health OS modules..."
            className="w-full rounded-lg border border-slate-700 bg-slate-900 px-3 py-1.5 text-xs text-white"
          />
        )}

        <nav aria-label="Health OS Modules" className="space-y-4">
          {VIVID_MODULE_GROUPS.map((grp) => {
            const items = grp.items.filter((m) =>
              m.label.toLowerCase().includes(query.trim().toLowerCase())
            );
            if (items.length === 0) return null;
            return (
              <div key={grp.group} className="space-y-1">
                {!collapsed && (
                  <p className="px-2 text-[10px] font-bold tracking-wider text-[#C7A66A] uppercase">
                    {grp.group}
                  </p>
                )}
                {items.map((item) => (
                  <Link
                    key={item.href}
                    href={item.href}
                    className="flex items-center justify-between rounded-lg px-2.5 py-2 text-xs text-slate-200 hover:bg-[#153C30]/70 transition"
                  >
                    <span className={collapsed ? "truncate" : ""}>{item.label}</span>
                    {!collapsed && (
                      <span className="text-[10px] font-mono text-[#079E9A]">{item.tag}</span>
                    )}
                  </Link>
                ))}
              </div>
            );
          })}
        </nav>
      </aside>
      <div className="flex-1 min-w-0">{children}</div>
    </div>
  );
}
