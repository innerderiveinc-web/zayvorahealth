# ZAYVORA VIVID™ — Design System Specification

**Version:** 2.0  
**Applies To:** `index.html`, `app.html`, `apps/web/`, `apps/mobile/`

---

## 1. Brand Colour Tokens

| Token | Hex | Usage |
|---|---|---|
| `--color-vivid-forest` | `#153C30` | Primary brand authority, headers, primary CTAs |
| `--color-vivid-emerald` | `#07865E` | Verified clinical success, active health indicators |
| `--color-vivid-teal` | `#079E9A` | Clinical intelligence, telemetry, interactive highlights |
| `--color-vivid-sage` | `#A8C5AC` | Soft botanical accents, calm secondary surfaces |
| `--color-vivid-lime` | `#D4E98A` | High-contrast data visualization accents |
| `--color-vivid-ivory` | `#F6F1E7` | Public website primary canvas (`[data-theme="light"]`) |
| `--color-vivid-gold` | `#C7A66A` | Heritage accents, governance seals, badges |
| `--color-vivid-coral` | `#E58D75` | Warm alerts, attention indicators (non-blocking) |

---

## 2. Typography & Multilingual Support

- **Display / Editorial:** `Playfair Display` (`.font-display`)
- **UI & Clinical Body:** `Inter` (`--font-sans`)
- **Clinical Numerals:** `font-variant-numeric: tabular-nums` (`.tabular-nums`) for vitals, dosages, lab values
- **Urdu / Arabic (RTL):** `Noto Naskh Arabic` (`.font-urdu`, `direction: rtl`)

---

## 3. Clinical OS vs Public Website Split

- **Public Website:** Expressive botanical editorial (`#F6F1E7` Warm Ivory + `#153C30` Deep Forest + `#C7A66A` Soft Gold).
- **Clinical OS:** Structured, calm dark-first workspace (`#0A0F1D` base, `#0F172A` surface, `#1E293B` elevated) with strict semantic status colours (no misleading green "safe" state unless a real Safety Firewall rule evaluated `PASS`).
