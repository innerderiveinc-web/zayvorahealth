import type { Metadata } from "next";
import "./globals.css";
import { ErrorBoundary } from "@/components/ErrorBoundary";

export const metadata: Metadata = {
  title: "ZAYVORA HEALTH — Tradition. Science. Better Health.",
  description: "A connected healthcare ecosystem built on classical Unani knowledge, modern clinical science, evidence governance, responsible formulations and practitioner-led patient care.",
  manifest: "/manifest.json",
  themeColor: "#153C30",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" className="h-full antialiased">
      <body className="min-h-full flex flex-col">
        <ErrorBoundary>{children}</ErrorBoundary>
      </body>
    </html>
  );
}
