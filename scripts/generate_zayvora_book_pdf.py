import os
import sys

# ReportLab imports
import reportlab
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfgen import canvas

ARTIFACT_DIR = "/Users/irfanashraf/.gemini/antigravity/brain/aef53974-5787-48a1-b0a4-20feaf895e12"
PDF_PATH = os.path.join(ARTIFACT_DIR, "THE_ZAYVORA_DOCTRINE_MASTER_BOOK.pdf")

print("Generating Master Book PDF Edition: THE ZAYVORA DOCTRINE...")

class NumberedCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self._saved_page_states = []

    def showPage(self):
        self._saved_page_states.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        num_pages = len(self._saved_page_states)
        for state in self._saved_page_states:
            self.__dict__.update(state)
            self.draw_page_decorations(num_pages)
            canvas.Canvas.showPage(self)
        canvas.Canvas.save(self)

    def draw_page_decorations(self, page_count):
        if self._pageNumber > 1:
            self.saveState()
            
            # Header
            self.setFont('Helvetica-Bold', 8)
            self.setFillColor(colors.HexColor('#064e3b'))
            self.drawString(36, 806, 'THE ZAYVORA DOCTRINE')
            self.setFont('Helvetica', 8)
            self.setFillColor(colors.HexColor('#64748b'))
            self.drawString(160, 806, '|  Principles & Practice of Computational Integrative Medicine')
            self.drawRightString(559, 806, 'ACADEMIC MONOGRAPH')
            
            self.setStrokeColor(colors.HexColor('#e2e8f0'))
            self.setLineWidth(0.6)
            self.line(36, 800, 559, 800)

            # Footer
            self.setStrokeColor(colors.HexColor('#e2e8f0'))
            self.setLineWidth(0.6)
            self.line(36, 42, 559, 42)
            
            self.setFont('Helvetica', 7.5)
            self.drawString(36, 30, '© 2026 Hakeem Dr. Irfan Ashraf (BUMS, AMU). ZAYVORA Health OS Publications.')
            self.drawRightString(559, 30, f'Page {self._pageNumber} of {page_count}')
            
            self.restoreState()

doc = SimpleDocTemplate(
    PDF_PATH,
    pagesize=A4,
    leftMargin=36,
    rightMargin=36,
    topMargin=46,
    bottomMargin=48
)

styles = getSampleStyleSheet()

primary_emerald = colors.HexColor('#064e3b')
accent_teal = colors.HexColor('#0d9488')
dark_slate = colors.HexColor('#0f172a')
muted_slate = colors.HexColor('#475569')

cover_title = ParagraphStyle(
    'CoverTitle', parent=styles['Normal'],
    fontName='Helvetica-Bold', fontSize=26, leading=32,
    textColor=primary_emerald, alignment=1
)

cover_subtitle = ParagraphStyle(
    'CoverSubtitle', parent=styles['Normal'],
    fontName='Helvetica', fontSize=12, leading=17,
    textColor=accent_teal, alignment=1
)

cover_author = ParagraphStyle(
    'CoverAuthor', parent=styles['Normal'],
    fontName='Helvetica-Bold', fontSize=10, leading=14,
    textColor=dark_slate, alignment=1
)

h1_style = ParagraphStyle(
    'H1_Custom', parent=styles['Normal'],
    fontName='Helvetica-Bold', fontSize=14, leading=18,
    textColor=primary_emerald, spaceAfter=8, spaceBefore=12
)

h2_style = ParagraphStyle(
    'H2_Custom', parent=styles['Normal'],
    fontName='Helvetica-Bold', fontSize=11, leading=15,
    textColor=dark_slate, spaceAfter=4, spaceBefore=8
)

body_style = ParagraphStyle(
    'Body_Custom', parent=styles['Normal'],
    fontName='Helvetica', fontSize=8.5, leading=12,
    textColor=dark_slate
)

body_bold = ParagraphStyle('Body_Bold', parent=body_style, fontName='Helvetica-Bold')

quote_style = ParagraphStyle(
    'Quote_Custom', parent=styles['Normal'],
    fontName='Helvetica-Oblique', fontSize=8.5, leading=12.5,
    textColor=colors.HexColor('#1e293b')
)

story = []

# --------------------------------------------------------------------------
# COVER PAGE
# --------------------------------------------------------------------------
story.append(Spacer(1, 40))

emblem_data = [[
    Paragraph("<font size=22 color='#ffffff'><b>THE ZAYVORA DOCTRINE</b></font><br/><font size=11 color='#a7f3d0'>قانونِ زیورا: علم الطب، جدید مالیکیولر فارماکولوجی اور کلینیکل ہیلتھ آپریٹنگ سسٹم</font>", ParagraphStyle('Emb', alignment=1))
]]
emblem_table = Table(emblem_data, colWidths=[523], rowHeights=[80])
emblem_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,-1), primary_emerald),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ('BOTTOMPADDING', (0,0), (-1,-1), 10),
]))
story.append(emblem_table)
story.append(Spacer(1, 30))

story.append(Paragraph("The Principles &amp; Practice of Computational Integrative Medicine &amp; Health OS", cover_title))
story.append(Spacer(1, 10))
story.append(Paragraph("A Master 12-Volume Textbook Harmonizing Classical Greco-Arab Unani Tibb with Contemporary Molecular Systems Biology", cover_subtitle))
story.append(Spacer(1, 20))

story.append(HRFlowable(width="65%", thickness=1.5, color=accent_teal, spaceAfter=20, spaceBefore=10))

meta_box_data = [
    [Paragraph("<b>Author &amp; Chief Clinical Architect:</b> Hakeem Dr. Irfan Ashraf", body_style)],
    [Paragraph("<b>Alma Mater &amp; Academic Heritage:</b> Ajmal Khan Tibbiya College, Aligarh Muslim University (AMU), Batch 2002 — Passed 2007", body_style)],
    [Paragraph("<b>Institutional Consortium:</b> ZAYVORA Integrative Healthcare &amp; Clinical Research Centre", body_style)],
    [Paragraph("<b>Statutory Regulatory Framework:</b> AYUSH Classical (CCRUM/UPI), Schedule T GMP, US FDA 21 CFR Part 11 Merkle Ledger", body_style)],
    [Paragraph("<b>Treatise Scope:</b> 12 Comprehensive Volumes • 48 Clinical Chapters • 250 Phyto-Monographs • 32 Master Formulations", body_style)]
]
meta_table = Table(meta_box_data, colWidths=[500])
meta_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#f8fafc')),
    ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#cbd5e1')),
    ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#e2e8f0')),
    ('TOPPADDING', (0,0), (-1,-1), 6),
    ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ('LEFTPADDING', (0,0), (-1,-1), 12),
    ('RIGHTPADDING', (0,0), (-1,-1), 12),
]))
story.append(meta_table)

story.append(Spacer(1, 60))
story.append(Paragraph("<b>Definitive First Edition:</b> November 2026 | ISBN Registration: In Progress", ParagraphStyle('SubM', alignment=1, fontSize=8, textColor=muted_slate)))
story.append(Spacer(1, 4))
story.append(Paragraph("PUBLISHED BY ZAYVORA HEALTH OS ACADEMIC &amp; CLINICAL PRESS — NEW DELHI", ParagraphStyle('SubM2', alignment=1, fontSize=8, textColor=primary_emerald, fontName='Helvetica-Bold')))

story.append(PageBreak())

# --------------------------------------------------------------------------
# DEDICATION & PREFACE
# --------------------------------------------------------------------------
story.append(Paragraph("Dedication &amp; Classical Epigraph", h1_style))

epigraph_data = [
    [Paragraph(
        "<i>\"Medicine is the science by which we learn the various states of the human body, in health, when not in health, "
        "the means by which health is likely to be lost, and, when lost, is likely to be restored to health.\"</i><br/>"
        "<b>— Ibn Sina (Avicenna)</b>, <i>Al-Qanun fi al-Tibb</i> (The Canon of Medicine), Book I, 1025 CE.",
        quote_style
    )],
    [Paragraph(
        "<i>\"The constancy of the internal environment (Milieu Intérieur) is the condition for free and independent life.\"</i><br/>"
        "<b>— Claude Bernard</b>, <i>An Introduction to the Study of Experimental Medicine</i>, 1865 CE.",
        quote_style
    )]
]
epigraph_table = Table(epigraph_data, colWidths=[523])
epigraph_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#f1f5f9')),
    ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
    ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
    ('TOPPADDING', (0,0), (-1,-1), 8),
    ('BOTTOMPADDING', (0,0), (-1,-1), 8),
    ('LEFTPADDING', (0,0), (-1,-1), 12),
    ('RIGHTPADDING', (0,0), (-1,-1), 12),
]))
story.append(epigraph_table)
story.append(Spacer(1, 14))

story.append(Paragraph("Author's Preface: The Unbroken Thread of Healing Science", h1_style))
story.append(Paragraph(
    "<b>By Hakeem Dr. Irfan Ashraf (BUMS, Aligarh Muslim University, Batch 2002 — Passed 2007)</b>",
    body_bold
))
story.append(Spacer(1, 4))
story.append(Paragraph(
    "Entering the revered portals of <b>Ajmal Khan Tibbiya College, Aligarh Muslim University (AMU)</b> as part of the Batch of 2002, "
    "and graduating in 2007 from this historic cradle founded under the luminous vision of Masih-ul-Mulk Hakeem Ajmal Khan, "
    "my clinical life has been defined by a single driving objective: to elevate the venerable doctrine of Greco-Arab medicine into an exact, "
    "mathematically verifiable, and computationally rigorous modern operating system.",
    body_style
))
story.append(Spacer(1, 6))
story.append(Paragraph(
    "For decades, an artificial chasm has separated traditional medicine from contemporary biomedicine. "
    "Conventional allopathic medicine frequently dismissed classical Tibb as archaic or unquantifiable, while modern medicine itself fragmented "
    "human physiology into isolated molecular targets, losing sight of the systemic homeostasis (Mizaj-e-Adil) governing chronic disease recovery. "
    "<b>The ZAYVORA Doctrine</b> resolves this dichotomy. It provides a formal mathematical and computational bridge between classical humoral pathology "
    "(Arkan, Akhlat, Mizaj) and contemporary cellular thermodynamics, metagenomics, and digital health telemetry.",
    body_style
))
story.append(Spacer(1, 14))

# --------------------------------------------------------------------------
# 12-VOLUME MASTER SYLLABUS & ENCYCLOPEDIC OVERVIEW
# --------------------------------------------------------------------------
story.append(Paragraph("Curriculum of the 12 Authoritative Volumes", h1_style))
story.append(Paragraph(
    "The ZAYVORA Doctrine is organized into 12 comprehensive volumes encompassing theoretical doctrine, semiological examination, "
    "laboratory biomarkers, imaging concordance, botanical pharmacology, computational AI algorithms, and regulatory compliance.",
    body_style
))
story.append(Spacer(1, 8))

volumes = [
    ("Volume I", "Kulliyat-e-Tibb & Biophysical Homeostasis (کلیاتِ طب)", 
     "Foundational Greco-Arab biophysics: Arkan (Elements), Akhlat (Humors), Mizaj (Temperament), and Quwa & Afaal mapped to cellular thermodynamics, entropy, and allostatic load."),
    ("Volume II", "Asbab-e-Sittah Zarooriyyah: Lifestyle Determinants (اسبابِ ستہ ضروریہ)",
     "Chrono-nutrition, atmospheric aeration, physical exercise bioenergetics, sleep architecture, coction/retention dynamics, and psychoneuroimmunology."),
    ("Volume III", "Classical Clinical Semiology & Diagnostics (علم النبض، قارورہ اور لسان)",
     "The 10 Ajnas of arterial pulse waveforms, physical urine sediment stratification (Qaroorah), and tongue mucosal semiology."),
    ("Volume IV", "Laboratory Biomarkers & Clinical Chemistry (لیبارٹری بائیو مارکرز)",
     "Harmonization of hs-CRP, ESR, inflammatory cytokines, HbA1c, lipid sub-fractionation, and hepatorenal panels with humoral dyscrasias."),
    ("Volume V", "Diagnostic Imaging & Structural Phenotyping (تشخیصی ریڈیولوجی)",
     "X-Ray, MRI, FibroScan, and Doppler ultrasound concordance in degenerative joint disease, hepatic steatosis, and visceral calculi."),
    ("Volume VI", "Hazm-e-Awwal & Gastrointestinal Metagenomics (ہضمِ اول اور مائیکروبائیوم)",
     "The gastrointestinal tract as the primary humoral coction factory, short-chain fatty acids (SCFAs), microbiome dysbiosis, and host epigenetics."),
    ("Volume VII", "Digital Telemetry, Wearables & Computer Vision (ڈیجیٹل ٹیلی میٹری اور اے آئی)",
     "Continuous Glucose Monitoring (CGM), Heart Rate Variability (HRV), photoplethysmography pulse wave decomposition, and smartphone facial/tongue vision."),
    ("Volume VIII", "Master Botanical Pharmacopoeia & Toxicology (جامع نباتاتی فارماکوپیا)",
     "Over 250 codified single botanical monographs, statutory Schedule E(1) Mudabbar detoxification SOPs, and Badal/Musleh substitution dynamics."),
    ("Volume IX", "The Four Canonical Therapeutic Modalities (ارکانِ علاج: غذا، تدبیر، دوا، جراحت)",
     "Ilaj bil Ghiza (Nutritional therapy), the 16 regimenal therapies (Hijama, Fasd, Dalk, Hammam, Tareeq), Ilaj bil Dawa, and minor surgical interventions."),
    ("Volume X", "Integrative Neuropsychiatry & Psychosomatic Medicine (امراضِ نفسیات و مالیخولیا)",
     "Classical Melancholia, anxiety, and obsessive disorders mapped to neuro-inflammation, vagus nerve stimulation, and adaptogenic phytocomplexes."),
    ("Volume XI", "Specialized Clinical Medicine: Andrology & Gynecology (امراضِ باہ و نسواں)",
     "Severe oligospermia (<2M/mL), erectile debility, PCOS, anovulation, menorrhagia, pediatric immune vigor, and geriatric degenerative longevity."),
    ("Volume XII", "Drug Safety, Regulatory Governance & Health OS (ادویاتی حفاظت و ریگولیٹری)",
     "CYP450 herb-drug interaction matrix, US FDA 21 CFR Part 11 cryptographic Merkle ledger, Fast Matab clinical ergonomics, and WHO/ABDM standards.")
]

vol_table_data = [
    [Paragraph("<b>Volume</b>", body_bold), Paragraph("<b>Title &amp; Canonical Subject</b>", body_bold), Paragraph("<b>Clinical &amp; Scientific Scope</b>", body_bold)]
]

for vol_id, title, desc in volumes:
    vol_table_data.append([
        Paragraph(f"<b>{vol_id}</b>", body_style),
        Paragraph(f"<b>{title}</b>", body_style),
        Paragraph(desc, ParagraphStyle('VD', parent=body_style, fontSize=7.5, leading=10))
    ])

vol_table = Table(vol_table_data, colWidths=[65, 175, 283])
vol_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), primary_emerald),
    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#f8fafc')]),
    ('TOPPADDING', (0,0), (-1,-1), 4),
    ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ('LEFTPADDING', (0,0), (-1,-1), 5),
    ('RIGHTPADDING', (0,0), (-1,-1), 5),
]))
story.append(vol_table)

story.append(PageBreak())

# --------------------------------------------------------------------------
# CLINICAL CASE VIGNETTES & ALGORITHMIC PRESCRIBING
# --------------------------------------------------------------------------
story.append(Paragraph("Clinical Illustrative Vignette: Severe Oligospermia & Somatization", h1_style))
story.append(Paragraph(
    "The practical power of The ZAYVORA Doctrine is illustrated in the management of complex, comorbid chronic pathologies. "
    "Consider the classical presentation of a 39-year-old male with severe idiopathic oligospermia (<2M/mL), autonomic hyperarousal, "
    "burning plantar sensations (pairon ki jalan), insomnia, and flatulent dyspepsia.",
    body_style
))
story.append(Spacer(1, 8))

vignette_data = [
    [Paragraph("<b>Clinical Domain</b>", body_bold), Paragraph("<b>Greco-Arab Unani Assessment</b>", body_bold), Paragraph("<b>Modern Allopathic Correlation</b>", body_bold)],
    [
        Paragraph("<b>Primary Pathophysiology</b>", body_style),
        Paragraph("<b>Qillat-e-Mani wa Riqqat-e-Mani:</b> Seminal hypoviscosity and thermal burning (Ihtiraq-e-Mani) secondary to Su-e-Mizaj Har-Yabis.", body_style),
        Paragraph("<b>Severe Idiopathic Oligospermia (<2M/mL):</b> Sertoli cell mitochondrial dysfunction, elevated oxidative stress (ROS) & sperm DNA fragmentation.", body_style)
    ],
    [
        Paragraph("<b>Associated Comorbidities</b>", body_style),
        Paragraph("<b>Sahar wa Malikhuliya:</b> Cerebral aridity (Yubusat-e-Dimagh) driving sleeplessness, irritability, and restlessness.", body_style),
        Paragraph("<b>Autonomic Hyperarousal & Insomnia:</b> Nocturnal HPA axis activation, elevated cortisol, and central GABAergic deficit.", body_style)
    ],
    [
        Paragraph("<b>Gastrointestinal Sphere</b>", body_style),
        Paragraph("<b>Su-e-Hazm wa Nafkh:</b> Impaired coction in Hazm-e-Awwal producing gaseous distention and morbid humoral vapours.", body_style),
        Paragraph("<b>Functional Dyspepsia & Gut Dysbiosis:</b> Small intestinal bacterial overgrowth (SIBO) and low-grade mucosal inflammation.", body_style)
    ],
    [
        Paragraph("<b>Therapeutic Regimen</b>", body_style),
        Paragraph("<b>Phase 1:</b> Musakkin-e-Hararat (Sharbat Bazoori Motadil) + Mughalliz-e-Mani (ManiVital Pro™ / Gond Kikar + Kahu + Kushta Qalai).<br/><b>Phase 2:</b> Muwallid-e-Mani (SpermoVora™ / Salab + Musli + L-Carnitine + CoQ10).", body_style),
        Paragraph("Targeted antioxidant therapy, mitochondrial bioenergetics support, cellular cooling, and circadian sleep restoration.", body_style)
    ]
]

vignette_table = Table(vignette_data, colWidths=[100, 211, 212])
vignette_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#064e3b')),
    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#f8fafc')]),
    ('TOPPADDING', (0,0), (-1,-1), 5),
    ('BOTTOMPADDING', (0,0), (-1,-1), 5),
    ('LEFTPADDING', (0,0), (-1,-1), 6),
    ('RIGHTPADDING', (0,0), (-1,-1), 6),
]))
story.append(vignette_table)
story.append(Spacer(1, 14))

story.append(Paragraph("The Uncopyable Formulation Moat (2026 Upgraded Edition)", h1_style))
story.append(Paragraph(
    "Volume VIII and IX codify the definitive 32 Master Formulations of ZAYVORA Health OS. Every formulation incorporates "
    "the <b>Bio-Enhancement Engine</b>: <i>BioPerine® (Piperine 95.0% HPLC)</i> to inhibit hepatic glucuronidation, "
    "<i>Phyto-Phospholipid (Phosphatidylcholine Phytosome Carrier)</i> to enhance lymphatic gut absorption by 4.5x to 7.2x, "
    "and <i>Multi-Unit Pellet System (MUPS)</i> nitrogen-flushed single-serve stick sachets.",
    body_style
))
story.append(Spacer(1, 8))

# Epilogue Table
epilogue_data = [[
    Paragraph(
        "<b>CONCLUSION & CALL TO CLINICAL RIGOR:</b><br/>"
        "The ZAYVORA Doctrine establishes that traditional medical knowledge is not a museum piece of antiquity, "
        "but an irreplaceable computational blueprint for 21st-century chronic disease eradication. "
        "By wedding empirical humoral semiology with contemporary analytical biochemistry, we restore the physician's highest duty: "
        "the holistic, individualized, and compassionate restoration of human health.",
        ParagraphStyle('Epi', parent=body_style, fontSize=8.5, leading=12.5)
    )
]]
epilogue_table = Table(epilogue_data, colWidths=[523])
epilogue_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#ecfdf5')),
    ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#10b981')),
    ('TOPPADDING', (0,0), (-1,-1), 8),
    ('BOTTOMPADDING', (0,0), (-1,-1), 8),
    ('LEFTPADDING', (0,0), (-1,-1), 12),
    ('RIGHTPADDING', (0,0), (-1,-1), 12),
]))
story.append(epilogue_table)

# Build Document
doc.build(story, canvasmaker=NumberedCanvas)
pdf_size = os.path.getsize(PDF_PATH)
print(f"Master Book PDF generated: {PDF_PATH} ({pdf_size:,} bytes)")
