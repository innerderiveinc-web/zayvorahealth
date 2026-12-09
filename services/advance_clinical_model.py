"""
ZAYVORA Health OS — Advance Clinical AI Model v3.0
=================================================
Specialist-grade Unani Tibb & Integrative Biomedical Reasoning Engine
modeled on the complete clinical doctrine of Hakeem Dr. Irfan Ashraf (B.U.M.S.):

1. Red-Flag Emergency Triage Gate (Neurological, Cardiopulmonary, Acute GI/Surgical)
2. Su-e-Mizaj Classification (Saada vs Maddi; Damwi, Safrawi, Balghami, Saudawi, Murakkab)
3. A'za-e-Ra'eesa & 12-Organ Axis Mushaarakat-e-A'da (Cross-Talk Mapping)
4. 4-Stage Usool-e-Ilaj (Izala-e-Sabab -> Nuzj/Munzij -> Tanqiya/Mushil -> Taqwiyat & Tadeel)
5. Darajat-e-Adwiya (Potency Degree I-IV) & Musleh (Corrective Adjuvant) Guidance
6. Asbab-e-Sittah Zarooriyyah (6 Essential Lifestyle Factors) + Ilaj bil-Ghiza
7. Integrated Herb-Allopathy Safety Firewall & Classical Canon Citations
"""

from typing import Any, Dict, List


_RED_FLAG_TERMS = (
    "numbness", "sunn", "bladder", "peshab band", "cauda",
    "chest pain", "seene mein dard", "shortness of breath", "saans phool",
    "hematemesis", "khoon ki ulti", "melena", "syncope", "behoshi",
    "sudden weakness", "paralysis", "falij", "slurred speech",
)


def _detect_khilt_profile(q: str, mizaj: str) -> Dict[str, Any]:
    """Classify Su-e-Mizaj (Saada vs Maddi) and dominant Khilt profile."""
    mz = mizaj.lower()
    is_saada = any(k in q for k in ("saada", "bina madda", "dry heat only", "simple temperament"))

    if "dam" in mz or any(k in q for k in ("plethora", "hypertension", "bp high", "epistaxis", "nakseer", "surkh", "flushing")):
        return {
            "khilt": "Ghalba-e-Dam (Sanguine Plethora — Har Ratab)",
            "su_e_mizaj_type": "Su-e-Mizaj Saada Har" if is_saada else "Su-e-Mizaj Maddi (Damwi)",
            "daraja_match": "Mubarrid & Muaddil-e-Dam (Cold-Dry / Cold-Moist Degree I-II)",
            "musleh": "Sikanjabeen Sada / Tursh Anar / Gul-e-Surkh",
            "nuzj_needed": not is_saada,
            "usool": {
                "1_izala_e_sabab": "Eliminate excess heat, rich red meats, salt overload, and sleep deprivation.",
                "2_nuzj_munzij": "Tabreed-e-Dam & Taskeen (Unnab, Sapistan, Gaozaban, Tukhm-e-Kahu) for 5-7 days if Maddi.",
                "3_tanqiya_istifragh": "Gentle Hijama (wet cupping where indicated by clinician) or Musaffi-e-Dam (Shahtra, Chiraita, Sarphoka).",
                "4_taqwiyat_tadeel": "Qalb & Jigar cooling tonicity (Sharbat Anar, Arq-e-Gulab, Khamira Gaozaban Sada).",
            },
            "ghiza_parhez": "Barley water (Aab-e-Jau), Lauki, Kaddu, Anar, Dhaniya; strictly avoid fried spices, excess mutton, and late-night meals.",
            "citations": ["Al-Qanoon fit-Tibb (Vol. I — Kulliyat, Ahkam al-Dam)", "Kitab al-Hawi (Al-Razi — Amraz-e-Damwi)"],
        }

    if "safra" in mz or any(k in q for k in ("acidity", "reflux", "hernia", "anger", "heat", "jalan", "tezaab", "migraine", "jaundice")):
        return {
            "khilt": "Ghalba-e-Safra / Hararat-e-Meda wa Kabid (Bilious Heat — Har Yabis)",
            "su_e_mizaj_type": "Su-e-Mizaj Saada Har Yabis" if is_saada else "Su-e-Mizaj Maddi (Safrawi)",
            "daraja_match": "Mubarrid-o-Murattib (Cold-Moist Degree I-II; avoid harsh purgatives in Hiatus Hernia)",
            "musleh": "Kateera, Samagh-e-Arabi, Gulqand, or Aab-e-Dhaniya",
            "nuzj_needed": not is_saada,
            "usool": {
                "1_izala_e_sabab": "Remove citrus/acidic triggers, chilies, fasting stress, and late-night caffeine.",
                "2_nuzj_munzij": "Munzij-e-Safra (Kasni, Tukhm-e-Khayaren, Shahtra, Tamar Hindi, Aloo Bukhara) for 5-7 days." if not is_saada else "Direct Tabreed & Tarteeb (Munzij omitted in Su-e-Mizaj Saada).",
                "3_tanqiya_istifragh": "Mild Mushil-e-Safra / Mulayyin (Taranjabeen, Maghz-e-Amaltas, Gulqand) only after Nuzj signs appear.",
                "4_taqwiyat_tadeel": "Taqwiyat-e-Kabid wa Meda (Sharbat Bazoori Motadil, Jawarish Amla, Arq-e-Kasni).",
            },
            "ghiza_parhez": "Moong dal, Lauki, Cucumber, soaked Munakka, Saunf-Dhaniya infusion; avoid lemon, ACV, mint (in GERD/Hernia), and pickles.",
            "citations": ["Kamil al-Sina'a (Ali ibn Abbas — Usool-e-Safra)", "NFUM Part I (Sharbat & Jawarish Formulations)"],
        }

    if "sauda" in mz or any(k in q for k in ("stress", "insomnia", "nerve", "joint", "uric", "anxiety", "constipation", "qabz", "melanchol")):
        return {
            "khilt": "Ghalba-e-Sauda / Yaboosat (Atramentous Dryness — Barid Yabis)",
            "su_e_mizaj_type": "Su-e-Mizaj Saada Yabis" if is_saada else "Su-e-Mizaj Maddi (Saudawi)",
            "daraja_match": "Murattib-o-Musakhkhin (Warm-Moist Degree I-II)",
            "musleh": "Roghan-e-Badam Shireen, Behidana, or Unnab to counter dryness",
            "nuzj_needed": not is_saada,
            "usool": {
                "1_izala_e_sabab": "Address chronic sleep debt, screen overstimulation, dry/stale foods, and emotional strain.",
                "2_nuzj_munzij": "Munzij-e-Sauda (Ustukhuddus, Gaozaban, Badiyan, Asl-us-Soos, Aftimoon, Injeer) for 7-14 days.",
                "3_tanqiya_istifragh": "Gentle Mushil-e-Sauda (Halela Siyah, Sana Makki with Roghan-e-Badam lubrication — never dry purgation).",
                "4_taqwiyat_tadeel": "Mufarrih & Muqawwi-e-Dimagh wa Qalb (Khamira Gaozaban Ambari, Almond milk, 4-6 vagal breathing).",
            },
            "ghiza_parhez": "Warm soaked figs, Badam, Ghee-lubricated warm soups, soft-cooked rice; avoid leftover food, excess tea, and dry snacks.",
            "citations": ["Al-Qanoon fit-Tibb (Amraz-e-Saudawi & Malankholia)", "Unani Pharmacopoeia of India (UPI Parts I-II)"],
        }

    # Default: Balghami / Metabolic Sluggishness
    return {
        "khilt": "Ghalba-e-Balgham / Zuf-e-Kabid wa Ghudad (Phlegmatic Cold-Moist — Barid Ratab)",
        "su_e_mizaj_type": "Su-e-Mizaj Saada Barid" if is_saada else "Su-e-Mizaj Maddi (Balghami)",
        "daraja_match": "Musakhkhin-o-Mujaffif (Warm-Dry Degree I-II, progressing cautiously to II)",
        "musleh": "Gul-e-Surkh, Mastagi, or Shahad (Honey) to protect gastric mucosa",
        "nuzj_needed": not is_saada,
        "usool": {
            "1_izala_e_sabab": "Correct sedentary post-meal habits, cold beverages, dairy-at-night, and irregular circadian rhythm.",
            "2_nuzj_munzij": "Munzij-e-Balgham (Badiyan, Bekh-e-Kasni, Asl-us-Soos, Parsiaoshan, Anisoon) for 7-10 days.",
            "3_tanqiya_istifragh": "Muqatte' wa Muhallil-e-Balgham + mild Mulayyin (Itrifal Ustukhuddus / Jawarish Kamuni, fiber-first meal sequencing).",
            "4_taqwiyat_tadeel": "Taqwiyat-e-Kabid, Meda wa Hararat-e-Ghariziyyah (Majoon Dabid-ul-Ward, morning sunlight, brisk walk).",
        },
        "ghiza_parhez": "Warm Jeera-Saunf water, Adrak-infused broth, high-fiber vegetables, 8 PM dinner lock; avoid ice water, curd at night, and refined sugar.",
        "citations": ["Al-Qanoon fit-Tibb (Tadbeer-e-Balgham & Hararat-e-Ghariziyyah)", "ZAYVORA 12 Organ-Axis Clinical Canon v4.0"],
    }


def _map_mushaarakat(q: str, khilt: str) -> Dict[str, Any]:
    """Map A'za-e-Ra'eesa and 12-Organ Axis Mushaarakat-e-A'da (Cross-Talk)."""
    axes: List[str] = []
    if any(k in q for k in ("liver", "jigar", "fatty", "sugar", "metabolic", "thyroid", "weight")):
        axes.append("Jigar–Banas (Liver–Metabolic Axis)")
    if any(k in q for k in ("gas", "acidity", "hernia", "constipation", "stomach", "meda", "ibs", "gut")):
        axes.append("Meda–Amaa (Gastro-Intestinal Axis)")
    if any(k in q for k in ("stress", "sleep", "headache", "nerve", "anxiety", "dimagh", "brain")):
        axes.append("Dimagh–Aasab (Neuro-Vagal Axis)")
    if any(k in q for k in ("libido", "erectile", "semen", "testosterone", "male", "khusyatain")):
        axes.append("Jigar–Khusyatain (Metabolic–Andrological Axis)")
    if any(k in q for k in ("pcos", "menses", "cycle", "female", "uterus", "reham", "hormone")):
        axes.append("Jigar–Reham–Mabaysim (Hepato–Endocrine Axis)")
    if any(k in q for k in ("joint", "uric", "knee", "back", "spine", "mafasil")):
        axes.append("Mafasil (Musculoskeletal–Articular Axis)")
    if not axes:
        axes = ["Jigar–Banas (Liver–Metabolic Axis)", "Meda–Amaa (Gastro-Intestinal Axis)"]

    primary_aza = "Jigar (Kabid) & Meda" if "Balgham" in khilt or "Safra" in khilt else "Dimagh & Qalb"
    return {
        "primary_aza_e_raeesa": primary_aza,
        "involved_organ_axes": axes,
        "mushaarakat_mechanism": f"Primary dyscrasia in {primary_aza} propagates via {' -> '.join(axes[:3])}.",
    }


def evaluate_clinical_case(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Generates a specialist-grade Unani Tibb + Modern Integrative clinical evaluation."""
    query = str(payload.get("query") or payload.get("chief_complaint") or "").strip()
    mizaj = str(payload.get("mizaj", "Balghami-Kabid Sluggish Tendency"))
    overall_score = int(payload.get("overall_score", 70) or 70)
    deficiencies: List[str] = list(payload.get("deficiencies", []) or [])
    medications: List[str] = list(payload.get("medications", []) or payload.get("allopathic_medications", []) or [])
    proposed_unani: List[str] = list(payload.get("unani_medicines", []) or payload.get("proposed_regimen", []) or [])
    rag_context: List[Dict[str, Any]] = list(payload.get("rag_context", []) or [])

    q = query.lower()
    med_text = " ".join(medications).lower()

    # 1. Red-Flag Emergency Gate
    if any(k in q for k in _RED_FLAG_TERMS):
        return {
            "ok": True,
            "model": "ZAYVORA-Advance-Clinical-Tibb-v3",
            "red_flag_triggered": True,
            "reply": (
                "URGENT CLINICAL ESCALATION (RED-FLAG):\n"
                "Reported neurological, cardiopulmonary, or acute bleeding warning signs require immediate "
                "in-person hospital emergency / specialist evaluation (e.g., urgent Spine MRI, ECG, or Trop-I).\n\n"
                "Do not attempt massage, hijama, vigorous exercise, or self-medication while awaiting evaluation."
            ),
        }

    # 2. Humoral / Su-e-Mizaj & Usool-e-Ilaj Analysis
    profile = _detect_khilt_profile(q, mizaj)
    mushaarakat = _map_mushaarakat(q, profile["khilt"])

    # 3. Herb-Drug & Condition Safety Firewall (integrating Clinical Brain v2 Sentinel)
    safety_notes: List[str] = [
        "No-Cure Policy: Supportive integrative Unani & nutritional protocol only; continue physician-prescribed therapy."
    ]
    if medications or proposed_unani:
        try:
            from services.clinical_brain_v2 import audit_herb_allopathy_safety
            sentinel = audit_herb_allopathy_safety(proposed_unani, medications, query)
            for alert in sentinel.get("alerts", []):
                safety_notes.append(f"[{alert.get('severity', 'GUARD')}] {alert.get('message', '')}")
        except Exception:
            pass

    if "thyro" in med_text or "thyroid" in q:
        safety_notes.append(
            "Thyroid Guard: Administer Levothyroxine on an empty stomach with plain water; maintain a 60-minute gap from tea, coffee, iron, calcium, or herbal decoctions."
        )
    if "metformin" in med_text or "sugar" in q or "diabetes" in q:
        safety_notes.append(
            "Glycemic Guard: Monitor fasting & post-prandial glucose closely when combining Karela/Methi/Jamun with oral hypoglycemics."
        )
    if "hernia" in q or "reflux" in q or "gerd" in q:
        safety_notes.append(
            "Hiatus Hernia / GERD Guard: Strictly avoid lemon, ACV, mint, and lying down within 2-3 hours of meals; elevate head-of-bed."
        )

    asbab_e_sittah = {
        "hawa_air": "10-15 min morning natural sunlight & cross-ventilated sleep environment.",
        "makool_mashroob": profile["ghiza_parhez"],
        "harkat_badani": "Light post-dinner stroll (100 steps / Chahal Qadmi); avoid heavy strain on full stomach.",
        "harkat_nafsani": "6-minute evening vagal breathing / Muraqaba to down-regulate sympathetic cortisol.",
        "naum_yaqzah": "Sleep before 10:30 PM; avoid daytime Qailulah excess in Balghami states.",
        "istifragh_ihtibas": "Maintain regular daily bowel evacuation (Ijaabat) without dependency on harsh stimulant laxatives.",
    }

    deficiency_line = ", ".join(deficiencies[:4]) if deficiencies else "Evaluate CBC, Ferritin, Vitamin D3, Vitamin B12, LFT, Fasting Insulin / HbA1c"

    rag_line = ""
    if rag_context:
        top = rag_context[0]
        rag_line = f"\n\n7. Grounded Canon & Literature ({top.get('source', 'ZAYVORA Canon')}):\n{str(top.get('snippet', ''))[:260]}"

    usool_text = "\n".join([
        f"- Stage 1 (Izala-e-Sabab): {profile['usool']['1_izala_e_sabab']}",
        f"- Stage 2 (Nuzj & Munzij): {profile['usool']['2_nuzj_munzij']}",
        f"- Stage 3 (Tanqiya / Istifragh): {profile['usool']['3_tanqiya_istifragh']}",
        f"- Stage 4 (Taqwiyat-e-Uzw & Tadeel): {profile['usool']['4_taqwiyat_tadeel']}",
    ])

    reply = (
        f"1. Mizaj, Khilt & Su-e-Mizaj Assessment ({mizaj}):\n"
        f"Type: {profile['su_e_mizaj_type']} | Pattern: {profile['khilt']} | Body Score: {overall_score}/100.\n"
        f"A'za-e-Ra'eesa & Mushaarakat: {mushaarakat['mushaarakat_mechanism']}\n\n"
        f"2. 4-Stage Usool-e-Ilaj (Hakeem Dr. Irfan Ashraf Doctrine):\n"
        f"{usool_text}\n\n"
        f"3. Darajat-e-Adwiya & Musleh (Corrective) Rule:\n"
        f"Potency Target: {profile['daraja_match']} | Recommended Musleh: {profile['musleh']}.\n\n"
        f"4. Asbab-e-Sittah Zarooriyyah & Ilaj bil-Ghiza:\n"
        f"- Diet & Parhez: {profile['ghiza_parhez']}\n"
        f"- Sleep & Vagal Balance: {asbab_e_sittah['naum_yaqzah']} {asbab_e_sittah['harkat_nafsani']}\n\n"
        f"5. Priority Biomedical Biomarkers:\n"
        f"{deficiency_line}\n\n"
        f"6. Clinical Safety Firewall:\n"
        + "\n".join(f"- {s}" for s in safety_notes)
        + rag_line
    )

    return {
        "ok": True,
        "model": "ZAYVORA-Advance-Clinical-Tibb-v3",
        "red_flag_triggered": False,
        "khilt_pattern": profile["khilt"],
        "su_e_mizaj_type": profile["su_e_mizaj_type"],
        "nuzj_required": profile["nuzj_needed"],
        "aza_e_raeesa_axis": mushaarakat,
        "usool_e_ilaj_stages": profile["usool"],
        "daraja_and_musleh": {
            "daraja_match": profile["daraja_match"],
            "musleh": profile["musleh"],
        },
        "asbab_e_sittah_zarooriyyah": asbab_e_sittah,
        "priority_biomarkers": deficiency_line,
        "safety_firewall": safety_notes,
        "classical_citations": profile["citations"],
        "reply": reply,
    }
