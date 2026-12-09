"""
ZAYVORA Health OS — Advance Clinical AI Model
=============================================
Clinical & Unani Tibb Reasoning Engine modeled on the doctrine of
Hakeem Dr. Irfan Ashraf (B.U.M.S.):
  1. A'za-e-Ra'eesa & 3 Core Axes (Jigar-Khasiya, Jigar-Rahim, Dimagh-Kuli)
  2. 12-Organ Axis Cross-Talk (Mushaarakat-e-A'da)
  3. Mizaj & Khilt Assessment (Su-e-Mizaj Saada vs Maddi)
  4. Usool-e-Ilaj (Nuzj -> Tanqiya -> Taqwiyat-e-Uzw & Tadeel)
  5. Asbab-e-Sittah Zarooriyyah + Parhez + Herb-Drug Safety Firewall
"""

from typing import Any, Dict, List


def evaluate_clinical_case(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Generates a specialist-grade Unani + Modern Functional clinical response."""
    query = str(payload.get("query", "")).strip()
    mizaj = str(payload.get("mizaj", "Balghami-Kabid Sluggish Tendency"))
    overall_score = int(payload.get("overall_score", 70) or 70)
    deficiencies: List[str] = list(payload.get("deficiencies", []) or [])
    medications: List[str] = list(payload.get("medications", []) or [])
    rag_context: List[Dict[str, Any]] = list(payload.get("rag_context", []) or [])

    q = query.lower()
    med_text = " ".join(medications).lower()

    # 1. Red-Flag Emergency Gate
    if any(k in q for k in ("numbness", "sunn", "bladder", "peshab", "chest pain", "cauda")):
        return {
            "ok": True,
            "model": "ZAYVORA-Advance-Clinical-Tibb-v2",
            "red_flag_triggered": True,
            "reply": (
                "URGENT CLINICAL ESCALATION (RED-FLAG):\n"
                "Reported neurological or cardiopulmonary warning signs require immediate in-person "
                "hospital emergency / specialist evaluation (e.g., urgent Spine MRI or ECG).\n\n"
                "Do not attempt massage, vigorous exercise, or self-medication while awaiting evaluation."
            ),
        }

    # 2. Identify Humoral Pattern (Khilt) & Core Master Axis
    if "safra" in mizaj.lower() or any(k in q for k in ("acidity", "reflux", "hernia", "anger", "heat")):
        khilt_note = "Ghalba-e-Safra / Hararat-e-Meda (Bilious / Heat Irritation)"
        usool = "1) Taskeen-e-Hararat & Tabreed (Cooling demulcents: Saunf, Dhaniya, Gul-e-Surkh)\n2) Avoid acidic/citrus/mint triggers if Hiatus Hernia is present\n3) Left-side elevated sleep (Naum-o-Yaqzah)"
    elif "sauda" in mizaj.lower() or any(k in q for k in ("stress", "insomnia", "nerve", "joint", "uric")):
        khilt_note = "Ghalba-e-Sauda / Yaboosat (Melancholic Dryness & Nerve Strain)"
        usool = "1) Tarteeb & Nuzj-e-Sauda (Moistening & calming: Ustukhuddus, Gaozaban, Almond milk/figs)\n2) 4-6 Vagus nerve breathing before sleep\n3) Check Vitamin B12, D3 & Serum Uric Acid"
    else:
        khilt_note = "Ghalba-e-Balgham / Zuf-e-Kabid (Phlegmatic Metabolic Sluggishness)"
        usool = "1) Nuzj-e-Balgham & Tahreek-e-Hararat (Warm digestive activation: Kasni, Jeera-Saunf, 10-min morning daylight)\n2) Tanqiya via fiber-first meal sequencing & 8 PM dinner lock\n3) Taqwiyat-e-Kabid & Ghudad (Liver & Thyroid metabolic support)"

    # 3. Herb-Drug & Condition Safety Firewall
    safety_notes: List[str] = [
        "No-Cure Policy: Supportive clinical wellness & nutritional guidance only; continue prescribed physician therapy."
    ]
    if "thyro" in med_text or "thyroid" in q:
        safety_notes.append(
            "Thyroid Guard: Administer Levothyroxine on an empty stomach with plain water; keep a 60-minute gap from tea, coffee, iron, or calcium."
        )
    if "metformin" in med_text or "sugar" in q or "diabetes" in q:
        safety_notes.append(
            "Glycemic Guard: Monitor blood glucose closely when combining Karela/Methi with oral hypoglycemics."
        )
    if "hernia" in q or "reflux" in q:
        safety_notes.append(
            "Hiatus Hernia Guard: Strictly avoid lemon, ACV, mint, and lying down within 2-3 hours of meals."
        )

    rag_line = ""
    if rag_context:
        top = rag_context[0]
        rag_line = f"\n\n5. Grounded Canon & Literature ({top.get('source', 'ZAYVORA Canon')}):\n{str(top.get('snippet', ''))[:240]}"

    deficiency_line = ", ".join(deficiencies[:3]) if deficiencies else "Evaluate CBC, Ferritin, Vitamin D3 & B12"

    reply = (
        f"1. Mizaj & Khilt Assessment ({mizaj}):\n"
        f"Pattern: {khilt_note} | Overall Body Score: {overall_score}/100.\n\n"
        f"2. Usool-e-Ilaj (Nuzj -> Tanqiya -> Taqwiyat):\n"
        f"{usool}\n\n"
        f"3. Priority Biomarkers & Deficiencies:\n"
        f"{deficiency_line}\n\n"
        f"4. Clinical Safety Firewall:\n"
        + "\n".join(f"- {s}" for s in safety_notes)
        + rag_line
    )

    return {
        "ok": True,
        "model": "ZAYVORA-Advance-Clinical-Tibb-v2",
        "red_flag_triggered": False,
        "khilt_pattern": khilt_note,
        "reply": reply,
    }
