"use client";

import React, { useState } from "react";
import Link from "next/link";

const VIVID_MODULES = [
  { label: "Consultation Desk V2", href: "/doctor/consultation-v2", tag: "MATAB" },
  { label: "Clinical Intelligence Hub", href: "/doctor/clinical-intelligence", tag: "ZKI" },
  { label: "Released Prescriptions", href: "/patient/prescriptions-v2", tag: "PORTAL" },
  { label: "Doctor Dashboard", href: "/doctor", tag: "OS" },
  { label: "Public Homepage", href: "/", tag: "WEB" },
];

export function VIVIDCommandShell({
  title,
  children,
}: {
  title: string;
  children: React.ReactNode;
}) {
  const [query, setQuery] = useState("");
  const filtered = VIVID_MODULES.filter((m) =>
    m.label.toLowerCase().includes(query.trim().toLowerCase())
  );

  return (
    <div className="min-h-screen bg-[#0A0F1D] text-slate-100 flex flex-col md:flex-row">
      <aside className="w-full md:w-64 border-b md:border-b-0 md:border-r border-slate-800 bg-[#0F172A] p-4 space-y-4">
        <div>
          <p className="text-xs font-bold tracking-widest text-[#D4E98A]">ZAYVORA VIVID™</p>
          <p className="text-xs text-slate-400">{title}</p>
        </div>
        <input
          type="search"
          aria-label="Quick module search"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          placeholder="Jump to module..."
          className="w-full rounded-lg border border-slate-700 bg-slate-900 px-3 py-1.5 text-xs text-white"
        />
        <nav aria-label="Health OS Modules" className="space-y-1">
          {filtered.map((item) => (
            <Link
              key={item.href}
              href={item.href}
              className="flex items-center justify-between rounded-lg px-3 py-2 text-xs text-slate-200 hover:bg-[#153C30]/60 transition"
            >
              <span>{item.label}</span>
              <span className="text-[10px] font-mono text-[#079E9A]">{item.tag}</span>
            </Link>
          ))}
        </nav>
      </aside>
      <div className="flex-1">{children}</div>
    </div>
  );
}
