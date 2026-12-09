"use client";

import React from "react";
import { PublicHeader } from "@/components/PublicHeader";
import { PublicFooter } from "@/components/PublicFooter";
import { CookieConsentBanner } from "@/components/CookieConsentBanner";

export function PublicWebsiteShell({ children }: { children: React.ReactNode }) {
  return (
    <div className="min-h-screen flex flex-col bg-[#F6F1E7] text-[#29342F] antialiased selection:bg-[#153C30] selection:text-[#F6F1E7]">
      <PublicHeader />
      <main className="flex-1">
        {children}
      </main>
      <PublicFooter />
      <CookieConsentBanner />
    </div>
  );
}
