import type { MetadataRoute } from "next";

export default function robots(): MetadataRoute.Robots {
  const baseUrl = process.env.NEXT_PUBLIC_SITE_URL || "https://zayvorahealth.com";
  return {
    rules: [
      {
        userAgent: "*",
        allow: ["/", "/about", "/modern-unani", "/care-programs", "/conditions", "/products", "/research", "/quality", "/knowledge-centre", "/doctors", "/clinics", "/book", "/contact"],
        disallow: ["/doctor/", "/admin/", "/pharmacy/", "/patient/", "/reception/", "/receptionist/", "/manufacturing/", "/api/"],
      },
    ],
    sitemap: `${baseUrl}/sitemap.xml`,
  };
}
