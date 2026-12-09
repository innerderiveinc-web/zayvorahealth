"""
ZAYVORA HEALTH OS™ — Institutional White Paper v2.0 Generator
Produces a boardroom/regulator-ready PDF with vector architecture diagrams,
ZAYVORA VIVID™ brand styling, and full v2.0 technical & clinical updates.
"""

import os
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak,
    Image,
)
from reportlab.graphics.shapes import Drawing, Rect, String, Line, Polygon

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGO_PATH = os.path.join(BASE_DIR, "zayvora-logo.png")
OUT_DOWNLOADS = "/Users/irfanashraf/Downloads/ZAYVORA_HEALTH_OS_INSTITUTIONAL_WHITE_PAPER_v2.0.pdf"

DEEP_FOREST = colors.HexColor("#153C30")
EMERALD = colors.HexColor("#07865E")
TEAL = colors.HexColor("#079E9A")
WARM_IVORY = colors.HexColor("#F6F1E7")
SOFT_GOLD = colors.HexColor("#C7A66A")
CHARCOAL = colors.HexColor("#1F2937")
SLATE = colors.HexColor("#4B5563")
BORDER_GRAY = colors.HexColor("#D1D5DB")
ALERT_RED = colors.HexColor("#991B1B")
ALERT_BG = colors.HexColor("#FEF2F2")
AMBER_BG = colors.HexColor("#FFFBEB")
AMBER_BORDER = colors.HexColor("#D97706")
MINT_BG = colors.HexColor("#ECFDF5")


def _draw_box(d: Drawing, x: float, y: float, w: float, h: float, title: str, subtitle: str = "", fill=DEEP_FOREST, text_color=colors.white, stroke=None):
    d.add(Rect(x, y, w, h, rx=5, ry=5, fillColor=fill, strokeColor=stroke or fill, strokeWidth=1))
    if subtitle:
        d.add(String(x + w / 2, y + h * 0.56, title, textAnchor="middle", fontName="Helvetica-Bold", fontSize=8.5, fillColor=text_color))
        d.add(String(x + w / 2, y + h * 0.24, subtitle, textAnchor="middle", fontName="Helvetica", fontSize=7, fillColor=text_color))
    else:
        d.add(String(x + w / 2, y + h * 0.42, title, textAnchor="middle", fontName="Helvetica-Bold", fontSize=8.5, fillColor=text_color))


def _draw_arrow(d: Drawing, x1: float, y1: float, x2: float, y2: float, color=EMERALD):
    d.add(Line(x1, y1, x2, y2, strokeColor=color, strokeWidth=1.3))
    if abs(x2 - x1) >= abs(y2 - y1):
        # horizontal arrow
        sign = 1 if x2 > x1 else -1
        d.add(Polygon([x2, y2, x2 - 5 * sign, y2 + 3, x2 - 5 * sign, y2 - 3], fillColor=color, strokeColor=color))
    else:
        # vertical arrow
        sign = 1 if y2 > y1 else -1
        d.add(Polygon([x2, y2, x2 - 3, y2 - 5 * sign, x2 + 3, y2 - 5 * sign], fillColor=color, strokeColor=color))


def diagram_institutional_architecture() -> Drawing:
    d = Drawing(470, 175)
    # Top role layer
    _draw_box(d, 10, 138, 450, 28, "ROLE-BASED EXPERIENCES", "Public Website  |  Patient Portal  |  Clinical Desk  |  Pharmacy  |  Research  |  Admin  |  Mobile", fill=DEEP_FOREST)
    _draw_arrow(d, 235, 138, 235, 126)
    # Core Clinical Intelligence Layer
    _draw_box(d, 10, 86, 142, 38, "Identity & RBAC", "Auth, Consent, Tenancy", fill=MINT_BG, text_color=DEEP_FOREST, stroke=EMERALD)
    _draw_box(d, 164, 86, 142, 38, "Unani + Biomedical Core", "12-Axis, Mizaj, Tibb v3.0", fill=MINT_BG, text_color=DEEP_FOREST, stroke=EMERALD)
    _draw_box(d, 318, 86, 142, 38, "Hakeem Sahab AI™", "RAG, Agents, Chrono-Posology", fill=MINT_BG, text_color=DEEP_FOREST, stroke=EMERALD)
    # Operational & Safety Layer
    _draw_box(d, 10, 40, 142, 36, "Safety Firewall", "PASS / CAUTION / BLOCK", fill=WARM_IVORY, text_color=DEEP_FOREST, stroke=SOFT_GOLD)
    _draw_box(d, 164, 40, 142, 36, "Nuskha & Pharmacy", "FEFO, eBMR, Traceability", fill=WARM_IVORY, text_color=DEEP_FOREST, stroke=SOFT_GOLD)
    _draw_box(d, 318, 40, 142, 36, "Research & Sensing", "RWE, Nabz, Lisan, PV", fill=WARM_IVORY, text_color=DEEP_FOREST, stroke=SOFT_GOLD)
    # Bottom Governance & Interop
    _draw_box(d, 10, 4, 450, 26, "GOVERNANCE, AUDIT LEDGER (21 CFR PART 11) & ABDM / FHIR R4 INTEROPERABILITY", "", fill=CHARCOAL)
    return d


def diagram_clinical_thread() -> Drawing:
    d = Drawing(470, 95)
    steps = [
        ("1. Intake", "Patient & Vitals"),
        ("2. Assessment", "Mizaj & 12-Axis"),
        ("3. AI + Evidence", "Hakeem AI & ZKB"),
        ("4. Safety Gate", "Firewall & Rules"),
        ("5. Clinician Sign", "Nuskha & FEFO"),
        ("6. Continuity", "Outcomes & RWE"),
    ]
    w = 68
    gap = 12
    for i, (t, s) in enumerate(steps):
        x = 2 + i * (w + gap)
        fill = DEEP_FOREST if i in (0, 4) else (EMERALD if i in (2, 3) else TEAL)
        _draw_box(d, x, 24, w, 46, t, s, fill=fill)
        if i < len(steps) - 1:
            _draw_arrow(d, x + w, 47, x + w + gap, 47, color=SOFT_GOLD)
    d.add(String(235, 8, "Signature Interaction: Clinical Thread™ — Closed-Loop Traceability from Presentation to Governed Learning", textAnchor="middle", fontName="Helvetica-Oblique", fontSize=7.5, fillColor=SLATE))
    return d


def diagram_agentic_safety_loop() -> Drawing:
    d = Drawing(470, 92)
    nodes = [
        ("GOAL / PLAN", "Orchestrator", DEEP_FOREST),
        ("ZKB + EVIDENCE", "E0-E6 Scoped", TEAL),
        ("SAFETY FIREWALL", "Deterministic Gate", AMBER_BORDER),
        ("CLINICIAN REVIEW", "Accept / Modify", EMERALD),
        ("AUDIT & LOCK", "Signed Record", CHARCOAL),
    ]
    w = 82
    gap = 14
    for i, (t, s, c) in enumerate(nodes):
        x = 2 + i * (w + gap)
        _draw_box(d, x, 24, w, 44, t, s, fill=c)
        if i < len(nodes) - 1:
            _draw_arrow(d, x + w, 46, x + w + gap, 46, color=DEEP_FOREST)
    d.add(String(235, 7, "Non-Delegacy Invariant: AI proposes & Evidence informs; Safety constrains; Clinicians decide.", textAnchor="middle", fontName="Helvetica-Bold", fontSize=7.5, fillColor=DEEP_FOREST))
    return d


def diagram_sensing_pipeline() -> Drawing:
    d = Drawing(470, 100)
    _draw_box(d, 6, 56, 105, 36, "Nabz & Lisan", "Clinical Stations", fill=DEEP_FOREST)
    _draw_box(d, 6, 10, 105, 36, "Wearables & Labs", "HPLC / FHIR Devices", fill=TEAL)
    _draw_arrow(d, 111, 74, 138, 52)
    _draw_arrow(d, 111, 28, 138, 48)
    _draw_box(d, 138, 28, 105, 44, "Device Gateway", "Identity & Calibration", fill=EMERALD)
    _draw_arrow(d, 243, 50, 265, 50)
    _draw_box(d, 265, 28, 95, 44, "Signal QC", "Feature Extraction", fill=WARM_IVORY, text_color=DEEP_FOREST, stroke=EMERALD)
    _draw_arrow(d, 360, 50, 380, 50)
    _draw_box(d, 380, 28, 84, 44, "Clinician OS", "Context + Review", fill=CHARCOAL)
    return d


def diagram_production_topology() -> Drawing:
    d = Drawing(470, 120)
    _draw_box(d, 10, 88, 450, 26, "Next.js Web & Mobile Clients (Port 3000 / CDN)  →  API Gateway / Reverse Proxy", "", fill=DEEP_FOREST)
    _draw_arrow(d, 235, 88, 235, 76)
    _draw_box(d, 10, 42, 106, 32, "Identity & RBAC", "Auth / Consent", fill=EMERALD)
    _draw_box(d, 124, 42, 106, 32, "Clinical Core", "Tibb v3.0 / Encounters", fill=EMERALD)
    _draw_box(d, 238, 42, 106, 32, "Knowledge (ZKB)", "Graph / RAG / E0-E6", fill=EMERALD)
    _draw_box(d, 352, 42, 108, 32, "Therapeutic & AI", "Pharmacy / Hakeem AI", fill=EMERALD)
    _draw_box(d, 10, 6, 450, 26, "PostgreSQL (ACID)  •  Redis Cache  •  Vector/Graph Store  •  ABDM / Payment / Lab Integrations", "", fill=CHARCOAL)
    return d


def _header_footer(canvas, doc):
    canvas.saveState()
    w, h = A4
    if doc.page > 1:
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(SLATE)
        canvas.drawRightString(w - 20 * mm, h - 12 * mm, "ZAYVORA Health OS™  |  Institutional White Paper v2.0")
        canvas.setStrokeColor(BORDER_GRAY)
        canvas.line(20 * mm, h - 14 * mm, w - 20 * mm, h - 14 * mm)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(SLATE)
    canvas.drawCentredString(w / 2, 12 * mm, f"ZAYVORA Technologies  |  Proprietary & Confidential  |  Page {doc.page}")
    canvas.restoreState()


def build_styles():
    base = getSampleStyleSheet()
    return {
        "title": ParagraphStyle("TitleZ", parent=base["Title"], fontName="Helvetica-Bold", fontSize=24, leading=28, textColor=DEEP_FOREST, alignment=TA_CENTER, spaceAfter=6),
        "subtitle": ParagraphStyle("SubZ", parent=base["Normal"], fontName="Helvetica-Bold", fontSize=14, leading=18, textColor=EMERALD, alignment=TA_CENTER, spaceAfter=10),
        "lead": ParagraphStyle("LeadZ", parent=base["Normal"], fontName="Helvetica", fontSize=10.5, leading=15, textColor=SLATE, alignment=TA_CENTER, spaceAfter=14),
        "h1": ParagraphStyle("H1Z", parent=base["Heading1"], fontName="Helvetica-Bold", fontSize=14.5, leading=19, textColor=DEEP_FOREST, spaceBefore=14, spaceAfter=6),
        "h2": ParagraphStyle("H2Z", parent=base["Heading2"], fontName="Helvetica-Bold", fontSize=11.5, leading=15, textColor=EMERALD, spaceBefore=10, spaceAfter=4),
        "body": ParagraphStyle("BodyZ", parent=base["Normal"], fontName="Helvetica", fontSize=9.5, leading=14, textColor=CHARCOAL, alignment=TA_JUSTIFY, spaceAfter=6),
        "bullet": ParagraphStyle("BulletZ", parent=base["Normal"], fontName="Helvetica", fontSize=9.3, leading=13.5, textColor=CHARCOAL, leftIndent=14, bulletIndent=4, spaceAfter=3),
        "callout": ParagraphStyle("CalloutZ", parent=base["Normal"], fontName="Helvetica", fontSize=9.2, leading=13.5, textColor=CHARCOAL),
        "th": ParagraphStyle("THZ", parent=base["Normal"], fontName="Helvetica-Bold", fontSize=8.5, leading=11, textColor=colors.white),
        "td": ParagraphStyle("TDZ", parent=base["Normal"], fontName="Helvetica", fontSize=8.3, leading=11.5, textColor=CHARCOAL),
        "small_center": ParagraphStyle("SmallC", parent=base["Normal"], fontName="Helvetica", fontSize=8.5, leading=12, textColor=SLATE, alignment=TA_CENTER),
        "disclaimer": ParagraphStyle("DiscZ", parent=base["Normal"], fontName="Helvetica-Oblique", fontSize=8.5, leading=12, textColor=ALERT_RED, alignment=TA_CENTER),
    }


def _callout(text: str, title: str, bg=MINT_BG, border=EMERALD, styles=None):
    content = Paragraph(f"<b>{title}</b><br/>{text}", styles["callout"])
    t = Table([[content]], colWidths=[170 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), bg),
        ("BOX", (0, 0), (-1, -1), 1.0, border),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 8),
    ]))
    return t


def _table(headers, rows, col_widths, styles):
    data = [[Paragraph(h, styles["th"]) for h in headers]]
    for r in rows:
        data.append([Paragraph(str(c), styles["td"]) for c in r])
    t = Table(data, colWidths=col_widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), DEEP_FOREST),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, WARM_IVORY]),
        ("GRID", (0, 0), (-1, -1), 0.5, BORDER_GRAY),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 6),
        ("RIGHTPADDING", (0, 0), (-1, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    return t


def generate_pdf(out_path: str):
    styles = build_styles()
    doc = SimpleDocTemplate(
        out_path,
        pagesize=A4,
        leftMargin=20 * mm,
        rightMargin=20 * mm,
        topMargin=20 * mm,
        bottomMargin=20 * mm,
        title="ZAYVORA HEALTH OS™ — Complete Institutional White Paper v2.0",
        author="Hakeem Dr. Irfan Ashraf (B.U.M.S.) — ZAYVORA Technologies",
    )

    story = []

    # ── COVER PAGE ──────────────────────────────────────────────────────────
    story.append(Spacer(1, 12 * mm))
    if os.path.exists(LOGO_PATH):
        img = Image(LOGO_PATH, width=32 * mm, height=32 * mm)
        img.hAlign = "CENTER"
        story.append(img)
        story.append(Spacer(1, 6 * mm))

    story.append(Paragraph("ZAYVORA HEALTH OS™", styles["title"]))
    story.append(Paragraph("Complete Institutional White Paper", styles["subtitle"]))
    story.append(Paragraph(
        "A clinician-governed digital healthcare operating platform for structured Unani care, "
        "evidence-aware clinical decision support, longitudinal care, pharmacy operations, research and governance.",
        styles["lead"],
    ))
    story.append(Spacer(1, 4 * mm))
    story.append(_callout(
        "ZAYVORA connects clinical assessment, Unani knowledge, Advance Clinical Tibb v3.0 reasoning, "
        "validated measurements, deterministic safety, clinician oversight, therapeutic execution, outcomes "
        "and governance into one operating model. The platform supports clinicians and patients; it does not replace professional clinical judgment.",
        "Platform Thesis",
        bg=MINT_BG,
        border=DEEP_FOREST,
        styles=styles,
    ))
    story.append(Spacer(1, 10 * mm))
    story.append(Paragraph("White Paper v2.0  |  09 December 2026", styles["small_center"]))
    story.append(Paragraph("Platform baseline: Repository v5.0 + Advance Clinical Tibb v3.0 + Dual WHO ICD-11 Engine", styles["small_center"]))
    story.append(Spacer(1, 6 * mm))
    story.append(Paragraph(
        "This document is an architectural and product white paper, not a regulatory approval, certification or clinical efficacy claim.",
        styles["disclaimer"],
    ))
    story.append(PageBreak())

    # ── DOCUMENT CONTROL & ABSTRACT ─────────────────────────────────────────
    story.append(Paragraph("Document Control", styles["h1"]))
    story.append(_table(
        ["Item", "Value"],
        [
            ["Document", "ZAYVORA Health OS™ — Complete Institutional White Paper"],
            ["Version & Date", "2.0  |  09 December 2026"],
            ["Platform Baseline", "ZAYVORA Health OS v5.0 + Advance Clinical Tibb v3.0 + Unified Port 8085/3000 Stack"],
            ["Lead Clinician & Author", "Hakeem Dr. Irfan Ashraf (B.U.M.S.)"],
            ["Primary Audience", "Clinical leadership, Unani & modern clinicians, healthcare institutions, engineering & regulatory teams, strategic partners and investors"],
            ["Confidentiality", "Proprietary; external distribution approved by ZAYVORA leadership"],
        ],
        [45 * mm, 125 * mm],
        styles,
    ))
    story.append(Spacer(1, 5 * mm))
    story.append(_callout(
        "Throughout this white paper, “designed”, “documented”, “implemented”, “validated” and “regulatory-ready” are treated as distinct states. "
        "Repository documentation may describe intended or tested behavior; such descriptions must not be interpreted as independent clinical validation or regulatory certification.",
        "Important Status Convention",
        bg=AMBER_BG,
        border=AMBER_BORDER,
        styles=styles,
    ))
    story.append(Spacer(1, 6 * mm))
    story.append(Paragraph("Abstract", styles["h1"]))
    story.append(Paragraph(
        "ZAYVORA Health OS™ is conceived as a digital healthcare operating platform for structured, clinician-governed Unani and integrative care. "
        "It coordinates patient identity, clinical encounters, constitutional Mizaj assessment, 12-Organ Axis cross-talk (Mushaarakat-e-A'da), "
        "Su-e-Mizaj Saada vs Maddi reasoning, 4-stage Usool-e-Ilaj, 6-slot Chrono-Posology Nuskha authoring, deterministic safety controls, "
        "pharmacy FEFO operations, longitudinal outcome monitoring, research and governance.",
        styles["body"],
    ))
    story.append(Paragraph(
        "The platform integrates Hakeem Sahab AI™ (AI-assisted clinical decision support) with deterministic Unani Tibb reasoning and a future-facing "
        "ZAYVORA Sensing Platform™ (Nabz & Lisan stations). AI may organize narratives, retrieve governed knowledge, surface E0–E6 evidence, and draft "
        "structured recommendations; all clinically consequential actions remain bound to clinician authorization and deterministic safety gates.",
        styles["body"],
    ))
    story.append(PageBreak())

    # ── 1. EXECUTIVE SUMMARY & VECTOR ARCHITECTURE ────────────────────────────
    story.append(Paragraph("1. Executive Summary & Institutional Architecture", styles["h1"]))
    story.append(Paragraph(
        "Healthcare becomes safer and more coherent when patient context, Unani reasoning, biomedical evidence, safety constraints, pharmacy execution, "
        "and follow-up outcomes operate as one governed system. ZAYVORA's architecture coordinates 45 specialized engines across clinical, classical "
        "knowledge, safety, therapeutic, pharmacy, governance, interoperability, and sensing domains.",
        styles["body"],
    ))
    story.append(Paragraph("1.1 What ZAYVORA Is Not", styles["h2"]))
    for b in [
        "It is not an autonomous doctor or autonomous prescribing system.",
        "It is not a replacement for licensed clinical judgment or emergency medical care.",
        "It is not automatically a certified medical device merely by containing clinical software; intended use and MDR-2017 classification apply per module.",
        "It is not a claim that every classical Unani proposition carries contemporary randomized clinical trial evidence.",
    ]:
        story.append(Paragraph(f"• {b}", styles["bullet"]))

    story.append(Spacer(1, 4 * mm))
    story.append(Paragraph("1.2 Institutional Architecture (Visual Overview)", styles["h2"]))
    story.append(diagram_institutional_architecture())
    story.append(Spacer(1, 6 * mm))

    # ── 2. DESIGN PRINCIPLES ────────────────────────────────────────────────
    story.append(Paragraph("2. Vision, Purpose & Core Governance Principles", styles["h1"]))
    story.append(_table(
        ["Principle", "Meaning in ZAYVORA Health OS™"],
        [
            ["Clinician Authority", "Clinically consequential actions require an authorized clinician; AI cannot self-approve or sign clinical orders."],
            ["Evidence Transparency", "Classical texts (E0), Pharmacopoeia (E1), Observational (E2), Preclinical (E3–E4), and Clinical Trials (E5–E6) remain strictly separated."],
            ["Safety Before Action", "Red flags, contraindications, herb–drug interactions, and missing data checks execute before finalization."],
            ["Production Truth", "Missing backend/device data produces explicit unavailable states rather than fabricated or simulated clinical metrics."],
            ["Provenance by Default", "Every clinical artifact carries actor, source, version, timestamp, review status, and audit hash."],
        ],
        [45 * mm, 125 * mm],
        styles,
    ))
    story.append(PageBreak())

    # ── 3 & 4. PRODUCT ARCHITECTURE & CLINICAL THREAD ─────────────────────────
    story.append(Paragraph("3. Product Experiences & Clinical Thread™", styles["h1"]))
    story.append(_table(
        ["Experience", "Primary Role", "Core Workflow Scope"],
        [
            ["Public Website", "Trust, education & care entry", "Science, Conditions, Products, Practitioners, Research, Quality, Consultation Booking"],
            ["My ZAYVORA Patient", "Patient continuity & clarity", "Today's Care, Appointments, Prescriptions, Reports, Care Plan, Consent"],
            ["Clinical Desk (MATAB)", "Practitioner consultation", "Patient 360, Narrative Intake, Tibb v3.0 Reasoning, Safety, Nuskha, Sign & Lock"],
            ["Pharmacy Desk", "Dispensing & batch safety", "Prescription Verification, FEFO Batch Allocation, Traceability, Recall"],
            ["Research & Governance", "Evidence & audit oversight", "SourceVault, E0–E6 Grading, Cohorts, Pharmacovigilance, Part 11 Ledger"],
        ],
        [40 * mm, 45 * mm, 85 * mm],
        styles,
    ))
    story.append(Spacer(1, 5 * mm))
    story.append(Paragraph("3.1 Signature Interaction: Clinical Thread™", styles["h2"]))
    story.append(diagram_clinical_thread())
    story.append(Spacer(1, 6 * mm))

    # ── 5. UNANI CLINICAL INTELLIGENCE & TIBB v3.0 ────────────────────────────
    story.append(Paragraph("4. Unani Clinical Intelligence & Advance Clinical Tibb v3.0", styles["h1"]))
    story.append(Paragraph(
        "ZAYVORA preserves authentic Unani epistemology without flattening concepts into generic wellness tags. In v2.0 of the platform baseline, "
        "Advance Clinical Tibb v3.0 (modeled on Hakeem Dr. Irfan Ashraf's doctrine) structures multi-system narratives through five rigorous clinical layers:",
        styles["body"],
    ))
    story.append(_table(
        ["Clinical Layer", "Classical & Integrative Implementation"],
        [
            ["Su-e-Mizaj Saada vs Maddi", "Distinguishes qualitative intemperament (Saada) from humoral matter-laden states (Damwi, Safrawi, Balghami, Saudawi, Murakkab)."],
            ["A'za-e-Ra'eesa & Mushaarakat", "Maps primary organ dyscrasia (Qalb, Dimagh, Jigar, Meda) across 12 canonical Organ Axes (e.g., Jigar–Banas, Jigar–Khusyatain, Meda–Amaa)."],
            ["4-Stage Usool-e-Ilaj", "1) Izala-e-Sabab → 2) Nuzj & Munzij (omitted in Su-e-Mizaj Saada) → 3) Tanqiya / Istifragh → 4) Taqwiyat-e-Uzw & Tadeel."],
            ["Darajat & Musleh Rules", "Matches drug potency degrees (Darja I–IV) to Mizaj and pairs corrective adjuvants (Musleh: Kateera, Sikanjabeen, Roghan-e-Badam, Mastagi)."],
            ["Asbab-e-Sittah & Parhez", "Synthesizes dynamic guidance across Hawa, Makool-o-Mashroob, Harkat-e-Badani, Harkat-e-Nafsani, Naum-o-Yaqzah, and Istifragh."],
        ],
        [52 * mm, 118 * mm],
        styles,
    ))
    story.append(PageBreak())

    # ── 6. KNOWLEDGE INTELLIGENCE (ZKB) & EVIDENCE HIERARCHY ──────────────────
    story.append(Paragraph("5. ZAYVORA Knowledge Intelligence™ & Evidence Hierarchy", styles["h1"]))
    story.append(Paragraph(
        "The ZAYVORA Knowledge Base (ZKB) enforces strict separation across four epistemic worlds: World A (Classical Canonical: Al-Qanoon, Al-Hawi, "
        "Kamil al-Sina'a), World B (Standardized/Regulatory: UPI, NFUM, Schedule E-1), World C (Contemporary Scientific), and World D (Real-World Evidence).",
        styles["body"],
    ))
    story.append(_table(
        ["Level", "Evidence Category", "Permitted Use in Decision Support"],
        [
            ["E0", "Classical canonical literature", "Historical/traditional framework; never equated to modern clinical trial efficacy"],
            ["E1", "Official pharmacopoeial standards (UPI/NFUM)", "Standardized monograph identity, preparation, and regulatory limits"],
            ["E2", "Observational & case-series evidence", "Practice-based association with explicit confounding disclosure"],
            ["E3–E4", "In-vitro / phytochemical / preclinical animal", "Mechanistic and toxicological support; not direct human efficacy proof"],
            ["E5–E6", "Controlled clinical trials & systematic reviews", "Human clinical effectiveness and safety evidence where properly conducted"],
        ],
        [18 * mm, 62 * mm, 90 * mm],
        styles,
    ))
    story.append(Spacer(1, 5 * mm))
    story.append(_callout(
        "A classical claim must never be algorithmically promoted to a higher evidence class merely because it is repeated or scored highly by an AI model.",
        "Evidence Invariant",
        bg=MINT_BG,
        border=EMERALD,
        styles=styles,
    ))

    # ── 7 & 8. HAKEEM SAHAB AI & SAFETY FIREWALL ──────────────────────────────
    story.append(Paragraph("6. Hakeem Sahab AI™ & Deterministic Safety Firewall", styles["h1"]))
    story.append(diagram_agentic_safety_loop())
    story.append(Spacer(1, 4 * mm))
    story.append(_table(
        ["Safety Verdict", "Deterministic System Behavior"],
        [
            ["PASS", "All checked rules clear; proceed to clinician review and signing workflow."],
            ["CAUTION", "Requires explicit clinician acknowledgement (e.g., Thyroid 60-min spacing, Glycemic monitoring, GERD trigger guard)."],
            ["BLOCK", "Hard prevention of unsafe action (e.g., critical red flags, contraindicated Schedule E-1 toxicity, allergy conflict)."],
            ["UNKNOWN", "High-impact action halted until missing clinical data or lab verification is supplied."],
        ],
        [35 * mm, 135 * mm],
        styles,
    ))
    story.append(PageBreak())

    # ── 9. NUSKHA, CHRONO-POSOLOGY & DUAL ICD-11 CODING ───────────────────────
    story.append(Paragraph("7. 6-Slot Chrono-Posology & WHO ICD-11 Dual Coding", styles["h1"]))
    story.append(Paragraph(
        "Multi-morbid outpatient cases are decomposed across active organ axes and mapped to circadian posology slots alongside dual Unani + WHO ICD-11 coding:",
        styles["body"],
    ))
    story.append(_table(
        ["Circadian Slot", "Target Physiological Axis", "Representative Classical Regimen"],
        [
            ["1. Subah Nahar (6:30 AM)", "Metabolic / Renal / Blood Detox", "Arq Zeera + Arq Kasni + Safoof Muhazzil / Sharbat Anjabar"],
            ["2. Nashta Baad (8:30 AM)", "Neuro-Cardiac / Joint / Vascular", "Hab-e-Jadwar + Kushta Nuqra / Habbe Asgand / Habbe Asrol"],
            ["3. Dopahar Baad (1:30 PM)", "Gastrointestinal & Pelvic Tone", "Jawarish Jalinoos / Jawarish Kamuni Kabir (45m post-meal water rule)"],
            ["4. Asr / Sham (5:00 PM)", "Seminal Density & Adaptogen", "Safoof Mughalliz Khas (Zero Sugar) / Khamira Gaozaban Ambari"],
            ["5. Raat Sote Waqt (9:30 PM)", "Ejaculatory Control / Sleep / Joints", "Qurs Kushta Qala'i + Hab-e-Mumsik / Majun Suranjan / Itrifal Kishneezi"],
            ["6. Maqami Dalk (Topical)", "Local Micro-Circulation & Fascia", "Tila Muqawwi Khas / Roghan-e-Suranjan wa Babuna / Marham-e-Kafoori"],
        ],
        [45 * mm, 52 * mm, 73 * mm],
        styles,
    ))
    story.append(Spacer(1, 5 * mm))
    story.append(Paragraph("7.1 Dual Coding Matrix (Unani Tibb + WHO ICD-11)", styles["h2"]))
    story.append(_table(
        ["Organ Axis", "Classical Unani Diagnosis", "Biomedical Correlate", "ICD-11"],
        [
            ["Metabolic / Hepatic", "Sumn-e-Mufrit wa Shahm-e-Batan", "Visceral Adiposity / Metabolic Syndrome", "5B81"],
            ["Andrological", "Sur'at-e-Inzal wa Riqqat-e-Mani", "Premature Ejaculation", "HA20"],
            ["Andrological", "Zof-e-Bah wa Zof-e-Intisab", "Male Erectile Dysfunction", "HA01"],
            ["Neuro-Psychiatric", "Su-e-Mizaj Barid Sawdawi / Zof-e-Asab", "Malaise & Chronic Asthenia", "MG22"],
            ["Gastrointestinal", "Su-e-Hazm wa Nafakh-e-Shikam", "Functional Dyspepsia & Colitis", "DB30"],
            ["Musculoskeletal", "Waja-ul-Mafasil Barid Balghami", "Osteoarthritis / Gouty Diathesis", "FA00.0 / FA20"],
            ["Renal / Urological", "Hisat-e-Kulliya wa Baul-ud-Dam", "Nephrolithiasis & Micro-Hematuria", "GB40.0 / GC08"],
        ],
        [36 * mm, 54 * mm, 54 * mm, 26 * mm],
        styles,
    ))
    story.append(PageBreak())

    # ── 10-13. PATIENT, PHARMACY, SENSING PLATFORM ────────────────────────────
    story.append(Paragraph("8. Pharmacy, Manufacturing & ZAYVORA Sensing Platform™", styles["h1"]))
    story.append(Paragraph(
        "Therapeutic fulfillment enforces clinician-authorized prescription verification, FEFO batch selection, and end-to-end genealogy. "
        "Analytical QC records (HPLC, HPTLC, Raman, heavy metals) remain linked to source laboratory instruments rather than relying solely on hashes.",
        styles["body"],
    ))
    story.append(Paragraph("8.1 ZAYVORA Sensing Platform™ Pipeline", styles["h2"]))
    story.append(diagram_sensing_pipeline())
    story.append(Spacer(1, 4 * mm))
    story.append(_callout(
        "Nabz Clinical Station™ and Lisan Imaging Station™ outputs are strictly represented as observations and measurements. "
        "They must never be presented as standalone automated medical diagnoses without validated intended use and clinician review.",
        "Diagnostic Observation Boundary",
        bg=ALERT_BG,
        border=ALERT_RED,
        styles=styles,
    ))
    story.append(Spacer(1, 6 * mm))

    # ── 14-24. DEPLOYMENT, SECURITY, REGULATORY & ROADMAP ─────────────────────
    story.append(Paragraph("9. Production Deployment, Regulatory Strategy & Roadmap", styles["h1"]))
    story.append(diagram_production_topology())
    story.append(Spacer(1, 4 * mm))
    story.append(_table(
        ["Phase", "Objective", "Key Deliverables"],
        [
            ["0. Foundation", "Truthful & governable core", "Canonical RBAC, tenancy, provenance, audit ledger, zero-mock production wiring"],
            ["1. Clinical Core", "Clinician-led care", "Patient 360, Tibb v3.0 Consultation Desk, Nuskha, Safety Firewall, Digital Sign"],
            ["2. Patient & Ops", "Care continuity", "Public website, Patient Portal, Booking, Messaging, Pharmacy FEFO, Billing"],
            ["3. Intelligence", "Governed AI support", "Hakeem Sahab AI™, ZKB E0–E6 retrieval, Dual ICD-11 coding, Agentic orchestration"],
            ["4. Sensing & RWE", "Validated measurement & learning", "Nabz/Lisan QC pipelines, Wearables, Outcomes, Pharmacovigilance, Multi-AZ PG"],
        ],
        [30 * mm, 45 * mm, 95 * mm],
        styles,
    ))
    story.append(PageBreak())

    # ── 26 & 29. REMAINING GAPS, NON-CLAIMS & CONCLUSION ──────────────────────
    story.append(Paragraph("10. Release Blockers, Explicit Non-Claims & Appendix", styles["h1"]))
    story.append(_table(
        ["Release Blocker", "Category", "Required Before Unrestricted Public Launch"],
        [
            ["Physical pilot-site pharmacy licence", "Critical Regulatory", "Required prior to live commercial pharmacy dispensing"],
            ["Institutional Ethics Committee / IRB", "High Governance", "Required for formal clinical/RWE research cohorts"],
            ["ABDM production milestone sign-off", "High Interoperability", "Required prior to live public ABDM health-data exchange"],
            ["External third-party penetration test", "High Security", "Independent security assurance on deployed cloud environment"],
            ["Managed multi-AZ PostgreSQL & secrets", "Medium Infra", "Production scale beyond single-node local SQLite"],
        ],
        [52 * mm, 38 * mm, 80 * mm],
        styles,
    ))
    story.append(Spacer(1, 5 * mm))
    story.append(Paragraph("10.1 Explicit Non-Claims & Regulatory References", styles["h2"]))
    for b in [
        "No claim that ZAYVORA is the “world's first” clinical operating system or holds blanket FDA/HIPAA/ABDM/CDSCO certification.",
        "No claim of automatic diagnosis from Nabz, Lisan, or Qaroorah data without validated intended use.",
        "References: CDSCO Medical Devices Rules 2017 & July 2026 SaMD Guidance; ISO 14971:2019; IEC 62304; NCISM Statutory Framework.",
    ]:
        story.append(Paragraph(f"• {b}", styles["bullet"]))

    story.append(Spacer(1, 6 * mm))
    story.append(_callout(
        "AI proposes. Evidence informs. Safety constrains. Authorized tools execute. Clinicians decide. The system verifies. Governance learns.",
        "Final Institutional Principle",
        bg=MINT_BG,
        border=DEEP_FOREST,
        styles=styles,
    ))
    story.append(Spacer(1, 6 * mm))
    story.append(Paragraph("Appendix A. Forty-Five Architectural Engines (4 Domains)", styles["h2"]))
    story.append(_table(
        ["Domain", "Coordinated Engines"],
        [
            ["1. Clinical & Classical (1–10)", "Unani Core, Biomedical Engine, Base Knowledge, ZKB Retrieval, Mufradat, Murakkabat, 10-Ajnas Mizaj, 12-Organ Axis, Nuskha Compiler, Hakeem Sahab Copilot"],
            ["2. Personalization & Safety (11–20)", "ZAPE Posology, Evidence Intelligence, Deterministic Safety Firewall, Differential Engine, Ilaj bil-Dawa, Ilaj bil-Ghiza, Ilaj bit-Tadbeer, Patient 360, Timeline, Follow-up"],
            ["3. Pharmacy & Governance (21–30)", "Outcome Intelligence, Pharmacovigilance, Pharmacy Dispensing, FEFO Allocator, Manufacturing eBMR, AI/RAG Semantic, Knowledge Graph, Evidence Graph, Quorum, Consent/Privacy"],
            ["4. Interop & Infra (31–45)", "Notifications, Billing, Subscriptions, Analytics, Search, Audit Ledger, RBAC, FHIR R4, ABDM Gateway, QSURA CPaaS, Telemedicine, PDF Engine, Localization, DR, Observability"],
        ],
        [48 * mm, 122 * mm],
        styles,
    ))

    doc.build(story, onFirstPage=_header_footer, onLaterPages=_header_footer)


if __name__ == "__main__":
    generate_pdf(OUT_DOWNLOADS)
    print("GENERATED:", OUT_DOWNLOADS)
