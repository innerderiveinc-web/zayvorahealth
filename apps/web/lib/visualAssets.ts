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
  {
    id: "organ-axis-12-diagram",
    category: "organ_axis",
    title: "ZAYVORA 12 Organ-Axis Integrative Balance Diagram",
    alt: "Geometric 12 Organ-Axis balance diagram in ZAYVORA VIVID palette",
    src: "/assets/vivid/organ_axis_diagram.svg",
    license: "ZAYVORA_PROPRIETARY",
    version: "2.0",
    isIllustrativeOnly: true,
  },
  {
    id: "mizaj-4-equilibrium",
    category: "mizaj",
    title: "Four Classical Mizaj Temperaments Equilibrium",
    alt: "Diagram showing Damwi, Safrawi, Balghami, and Saudawi Mizaj equilibrium",
    src: "/assets/vivid/mizaj_equilibrium.svg",
    license: "ZAYVORA_PROPRIETARY",
    version: "2.0",
    isIllustrativeOnly: true,
  },
  {
    id: "afaal-4-cascade",
    category: "afaal",
    title: "Afaal Four-Stage Therapeutic Cascade",
    alt: "Four-stage Unani Afaal cascade: Tanqiya, Tahleel, Taqwiyaat, and Hifz",
    src: "/assets/vivid/afaal_cascade.svg",
    license: "ZAYVORA_PROPRIETARY",
    version: "2.0",
    isIllustrativeOnly: true,
  },
  {
    id: "mizaj-4-botanical-artwork",
    category: "mizaj",
    title: "Mizaj Botanical Equilibrium Editorial Artwork",
    alt: "Editorial botanical illustration of Hot, Moist, Cold, and Dry Mizaj equilibrium in ZAYVORA VIVID palette",
    src: "/assets/vivid/mizaj_equilibrium.jpg",
    license: "ZAYVORA_PROPRIETARY",
    version: "2.0",
    isIllustrativeOnly: true,
  },
  {
    id: "organ-axis-12-artwork",
    category: "organ_axis",
    title: "12 Organ-Axis Botanical-Anatomical Editorial Artwork",
    alt: "Minimalist medical editorial illustration of 12 radial organ-axis nodes in ZAYVORA VIVID palette",
    src: "/assets/vivid/organ_axis_artwork.jpg",
    license: "ZAYVORA_PROPRIETARY",
    version: "2.0",
    isIllustrativeOnly: true,
  },
  {
    id: "botanical-hero-still-life",
    category: "botanical",
    title: "ZAYVORA Classical Unani Botanical Editorial Still-Life",
    alt: "Editorial still life of Unani medicinal herbs, saffron, rose petals, and mortar on warm ivory",
    src: "/assets/vivid/botanical_hero.jpg",
    license: "ZAYVORA_PROPRIETARY",
    version: "2.0",
    isIllustrativeOnly: true,
  },
];
