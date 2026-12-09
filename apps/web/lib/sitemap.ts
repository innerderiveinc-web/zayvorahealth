/**
 * ZAYVORA HEALTH — Canonical Public Website Sitemap & Navigation
 * Aligned with Master Blueprint Part II Section 4 & Section 5.
 */

export interface SitemapItem {
  label: string;
  href: string;
  description?: string;
}

export interface SitemapSection {
  id: string;
  title: string;
  items: SitemapItem[];
}

export const PRIMARY_NAV_ITEMS: SitemapItem[] = [
  { label: "About", href: "/about" },
  { label: "Our Science", href: "/modern-unani" },
  { label: "Healthcare", href: "/care-programs" },
  { label: "Products", href: "/products" },
  { label: "Research", href: "/research" },
  { label: "Knowledge Centre", href: "/knowledge-centre" },
  { label: "Book Consultation", href: "/book" },
];

export const CANONICAL_PUBLIC_SITEMAP: SitemapSection[] = [
  {
    id: "about",
    title: "About ZAYVORA",
    items: [
      { label: "Our Story & Leadership", href: "/about" },
      { label: "Clinical Governance", href: "/clinical-governance" },
      { label: "Trust & Safety", href: "/trust" },
      { label: "Careers", href: "/careers" },
    ],
  },
  {
    id: "science",
    title: "Our Science",
    items: [
      { label: "Understanding Unani Medicine", href: "/modern-unani" },
      { label: "Research & Evidence", href: "/research" },
      { label: "AI Transparency", href: "/ai-transparency" },
      { label: "Knowledge Centre", href: "/knowledge-centre" },
    ],
  },
  {
    id: "healthcare",
    title: "Healthcare & MATAB",
    items: [
      { label: "Care Programs", href: "/care-programs" },
      { label: "Health Concerns", href: "/conditions" },
      { label: "Find a Practitioner", href: "/doctors" },
      { label: "Find a Clinic", href: "/clinics" },
      { label: "Book Consultation", href: "/book" },
    ],
  },
  {
    id: "products",
    title: "Products & Quality",
    items: [
      { label: "All Regulated Products", href: "/products" },
      { label: "Shipping & Refunds", href: "/shipping-refunds" },
      { label: "FAQs", href: "/faq" },
      { label: "Contact & Grievance", href: "/grievance" },
    ],
  },
  {
    id: "legal",
    title: "Legal & Compliance",
    items: [
      { label: "Privacy Policy", href: "/privacy-policy" },
      { label: "Terms & Conditions", href: "/terms-and-conditions" },
      { label: "Medical Disclaimer", href: "/medical-disclaimer" },
      { label: "Accessibility", href: "/accessibility" },
    ],
  },
];
