import type { MetadataRoute } from "next";
import { CANONICAL_PUBLIC_SITEMAP } from "@/lib/sitemap";

export default function sitemap(): MetadataRoute.Sitemap {
  const baseUrl = process.env.NEXT_PUBLIC_SITE_URL || "https://zayvorahealth.com";
  const now = new Date();
  const urls = new Set<string>(["/", "/quality/batch-verify"]);

  for (const section of CANONICAL_PUBLIC_SITEMAP) {
    for (const item of section.items) {
      urls.add(item.href);
    }
  }

  return Array.from(urls).map((path) => ({
    url: `${baseUrl}${path}`,
    lastModified: now,
    changeFrequency: path === "/" ? "weekly" : "monthly",
    priority: path === "/" ? 1.0 : 0.7,
  }));
}
