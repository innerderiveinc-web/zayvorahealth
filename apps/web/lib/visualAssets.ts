/**
 * ZAYVORA VIVID™ — Original Visual Asset Metadata Registry (Section 6)
 * Preserves asset source, license, version, and accessible alt text so imagery
 * can be updated without rebuilding UI components.
 */

export interface ZayvoraVisualAsset {
  id: string;
  category:
    | "botanical"
    | "pharmacopoeia"
    | "organ_axis"
    | "mizaj"
    | "afaal"
    | "clinical_env"
    | "product_packaging";
  title: string;
  alt: string;
  src: string;
  license: "ZAYVORA_PROPRIETARY" | "VERIFIED_PHOTO";
  version: string;
  isIllustrativeOnly: boolean;
}

export const ZAYVORA_VISUAL_ASSETS: ZayvoraVisualAsset[] = [
  {
    id: "brand-logo-primary",
    category: "clinical_env",
    title: "ZAYVORA Health Official Emblem",
    alt: "ZAYVORA Health emblem combining botanical leaf geometry and clinical shield",
    src: "/zayvora-logo.png",
    license: "ZAYVORA_PROPRIETARY",
    version: "2.0",
    isIllustrativeOnly: false,
  },
  {
    id: "founder-portrait-official",
    category: "clinical_env",
    title: "Hakeem Dr. Irfan Ashraf Official Clinical Portrait",
    alt: "Hakeem Dr. Irfan Ashraf (B.U.M.S., AKTC AMU), Founder & Principal Healthcare Architect",
    src: "/hakeem_dr_irfan_ashraf.jpg",
    license: "VERIFIED_PHOTO",
    version: "1.0",
    isIllustrativeOnly: false,
  },
];
