import os
import sys
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

ARTIFACT_DIR = "/Users/irfanashraf/.gemini/antigravity/brain/aef53974-5787-48a1-b0a4-20feaf895e12"
BASE_DIR = "/Users/irfanashraf/Downloads/zayvora-platform-phase0-4"

PDF_PATH_ARTIFACT = os.path.join(ARTIFACT_DIR, "ZAYVORA_PATIENT_PRESCRIPTION_SLIP_MALE_METABOLIC_SEXUAL.pdf")
PDF_PATH_DOCS = os.path.join(BASE_DIR, "docs", "rx_male.pdf")

doc = SimpleDocTemplate(
    PDF_PATH_DOCS,
    pagesize=A4,
    rightMargin=36,
    leftMargin=36,
    topMargin=36,
    bottomMargin=36
)

styles = getSampleStyleSheet()
primary_emerald = colors.HexColor('#065f46')
accent_teal = colors.HexColor('#0d9488')
dark_slate = colors.HexColor('#0f172a')
muted_slate = colors.HexColor('#64748b')

body_style = ParagraphStyle('B1', parent=styles['Normal'], fontName='Helvetica', fontSize=8, leading=11, textColor=dark_slate)
body_bold = ParagraphStyle('BB', parent=body_style, fontName='Helvetica-Bold')
small_style = ParagraphStyle('S1', parent=styles['Normal'], fontName='Helvetica', fontSize=7.5, leading=10, textColor=muted_slate)

story = []

# 1. Header Banner
hdr_data = [
    [
        Paragraph("<b><font size=13 color='#065f46'>ZAYVORA HEALTH OS &bull; CLINICAL PRESCRIPTION</font></b><br/><font size=8 color='#0d9488'>Center for Male Reproductive &amp; Metabolic Medicine &bull; Reg: ZAY-DL-2026</font>", ParagraphStyle('HdrL', leading=14)),
        Paragraph("<b><font size=10 color='#0f172a'>Hakeem Dr. Irfan Ashraf</font></b><br/><font size=7.5 color='#065f46'><b>B.U.M.S. (Bachelor of Unani Medicine &amp; Surgery)</b></font><br/><font size=7 color='#64748b'>Chief Medical Officer &bull; Specialist: Andrology &amp; Metabolism<br/>Reg No: AYUSH-UNANI-IN-2026</font>", ParagraphStyle('HdrR', alignment=2, leading=10))
    ]
]
hdr_table = Table(hdr_data, colWidths=[330, 193])
hdr_table.setStyle(TableStyle([
    ('LINEBELOW', (0,0), (-1,-1), 1.5, primary_emerald),
    ('BOTTOMPADDING', (0,0), (-1,-1), 8),
]))
story.append(hdr_table)
story.append(Spacer(1, 8))

# 2. Patient Demographics
pat_data = [
    [
        Paragraph("<b>Patient Name:</b> Mr. Tariq A.", body_style),
        Paragraph("<b>Demographics:</b> 36 Y / M &bull; 89 kg (BMI: 30.1)", body_style),
        Paragraph("<b>Rx ID:</b> ZY-2026-M-7492", body_style),
        Paragraph("<b>Date:</b> 29 Nov 2026", body_style)
    ]
]
pat_table = Table(pat_data, colWidths=[130, 140, 143, 110])
pat_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#f8fafc')),
    ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
    ('TOPPADDING', (0,0), (-1,-1), 4),
    ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ('LEFTPADDING', (0,0), (-1,-1), 6),
    ('RIGHTPADDING', (0,0), (-1,-1), 6),
]))
story.append(pat_table)
story.append(Spacer(1, 8))

# 3. Dual-Track Diagnosis
diag_data = [
    [
        Paragraph("<b>🌿 UNANI TIBBI TASHKHEES:</b> Su-e-Mizaj Barid Ratab Shikami<br/><font color='#64748b'>Riqat-e-Mani &bull; Sur'at-e-Inzal &bull; Zof-e-Bah &amp; A'za-e-Ra'eesa &bull; Saman-e-Shikami</font>", body_style),
        Paragraph("<b>🔬 MODERN ICD-11:</b> Premature Ejaculation (HA20) &bull; ED (HA01)<br/><font color='#64748b'>Central Obesity / 89kg (5B81) &bull; Malaise &amp; Chronic Asthenia (MG22)</font>", body_style)
    ]
]
diag_table = Table(diag_data, colWidths=[261, 262])
diag_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#f1f5f9')),
    ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor('#94a3b8')),
    ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
    ('TOPPADDING', (0,0), (-1,-1), 5),
    ('BOTTOMPADDING', (0,0), (-1,-1), 5),
    ('LEFTPADDING', (0,0), (-1,-1), 6),
    ('RIGHTPADDING', (0,0), (-1,-1), 6),
]))
story.append(diag_table)
story.append(Spacer(1, 10))

# 4. Prescription Table
rx_header = [
    Paragraph("<b>#</b>", body_bold),
    Paragraph("<b>Medication &amp; Form</b>", body_bold),
    Paragraph("<b>Dose</b>", body_bold),
    Paragraph("<b>Chrono-Timing</b>", body_bold),
    Paragraph("<b>Badraqa (Vehicle &amp; Instructions)</b>", body_bold),
    Paragraph("<b>Target Clinical Action</b>", body_bold)
]
rx_rows = [
    rx_header,
    [Paragraph("1", body_style), Paragraph("<b>Arq Zeera + Arq Kasni</b><br/>+ Safoof Muhazzil (3g)", body_style), Paragraph("50ml + 50ml<br/>+ 3g", body_style), Paragraph("Morning Nahar-Munh<br/>(Empty Stomach 6:30 AM)", body_style), Paragraph("In 1/2 cup warm water", body_style), Paragraph("Visceral fat burn, aromatase inhibition, restores liver insulin sensitivity", small_style)],
    [Paragraph("2", body_style), Paragraph("<b>Hab-e-Jadwar</b> (1 Goli)<br/>+ Kushta Nuqra (60mg)", body_style), Paragraph("1 Goli<br/>+ 60mg", body_style), Paragraph("Post-Breakfast<br/>(Nashte ke 30m baad)", body_style), Paragraph("With lukewarm water or skimmed milk", body_style), Paragraph("Neuro-cardiac vitality, dopaminergic drive, eradicates chronic fatigue &amp; weakness", small_style)],
    [Paragraph("3", body_style), Paragraph("<b>Jawarish Jalinoos</b><br/>Sugar-Controlled Gastro-Tonic", body_style), Paragraph("3g", body_style), Paragraph("Post-Lunch<br/>(Dopahar khane baad)", body_style), Paragraph("With fresh water", body_style), Paragraph("Relieves gastric bloating, tones pelvic and bladder autonomic nerves", small_style)],
    [Paragraph("4", body_style), Paragraph("<b>Safoof Mughalliz Khas</b><br/>Zero Added Sugar Formula", body_style), Paragraph("5g", body_style), Paragraph("Evening 5:00 PM<br/>(Asr - Empty Stomach)", body_style), Paragraph("With 1/2 glass skimmed milk/water", body_style), Paragraph("Taghleez-e-Mani, desensitizes dorsal penile hypersensitivity, boosts duration", small_style)],
    [Paragraph("5", body_style), Paragraph("<b>Qurs Kushta Qala'i</b> (1 Tab)<br/>+ Hab-e-Mumsik Sur'at (1 Goli)", body_style), Paragraph("1 Tab<br/>+ 1 Goli", body_style), Paragraph("Bedtime<br/>(Khane ke 2 hr baad 9:30 PM)", body_style), Paragraph("With lukewarm water", body_style), Paragraph("Quwwat-e-Mamsika (ejaculatory control reflex), firm rigidity &amp; long lasting", small_style)],
    [Paragraph("6", body_style), Paragraph("<b>Tila Muqawwi Khas</b><br/>Local Vascular Oil Blend", body_style), Paragraph("5-6 Drops", body_style), Paragraph("Bedtime<br/>(Local External Application)", body_style), Paragraph("Gentle massage on penile shaft (exclude glans)", body_style), Paragraph("Stimulates cavernous micro-circulation, nitric oxide release &amp; erection firmness", small_style)],
]

rx_table = Table(rx_rows, colWidths=[18, 128, 42, 102, 118, 115])
rx_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), primary_emerald),
    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#f8fafc')]),
    ('TOPPADDING', (0,0), (-1,-1), 3.5),
    ('BOTTOMPADDING', (0,0), (-1,-1), 3.5),
    ('LEFTPADDING', (0,0), (-1,-1), 4),
    ('RIGHTPADDING', (0,0), (-1,-1), 4),
]))
story.append(rx_table)
story.append(Spacer(1, 8))

# 5. Parhez & Lifestyle
parhez_data = [
    [
        Paragraph("<b>🚫 SAKHT PARHEZ (To Melt Belly Fat &amp; Restore Potency):</b><br/>Cheeni, bakery, cold drinks, sweets, maida aur taley hue pakwaan bilkul band. Raat 8:00 PM ke baad heavy khana na khayein. Khane ke foran baad thanda paani peena ya letna mana. Tobacco, smoking aur raat der tak jagna band karein.", small_style),
        Paragraph("<b>🥗 MUFEED GHIZA &amp; LIFESTYLE (Recommended):</b><br/><b>Kegel Exercise:</b> Rozana 15 min subah/shaam pelvic floor nason ko contract &amp; relax karein. Rozana 35-40 min tez dhoop/evening brisk walk. Khane se pehle bada bowl salad lein. Subah bhigoy hue 5 badaam + 2 akhrot.", small_style)
    ]
]
parhez_table = Table(parhez_data, colWidths=[261, 262])
parhez_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#f8fafc')),
    ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
    ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
    ('TOPPADDING', (0,0), (-1,-1), 5),
    ('BOTTOMPADDING', (0,0), (-1,-1), 5),
    ('LEFTPADDING', (0,0), (-1,-1), 6),
    ('RIGHTPADDING', (0,0), (-1,-1), 6),
]))
story.append(parhez_table)
story.append(Spacer(1, 8))

# 6. Verification & Sign-off
sign_data = [
    [
        Paragraph("<b>ZAYVORA OS CLINICAL VERIFICATION</b><br/><font color='#64748b'>Review: Fasting Lipid Profile &amp; Total Testosterone after 45 days.<br/>Helpline: +91 98110 55301 &bull; info@zayvora.com</font>", small_style),
        Paragraph("<b>Hakeem Dr. Irfan Ashraf (B.U.M.S.)</b><br/><font color='#64748b'>Chief Medical Officer &bull; ZAYVORA Health OS<br/><i>Electronically Verified Prescription</i></font>", ParagraphStyle('SignR', alignment=2, fontName='Helvetica', fontSize=8, leading=11))
    ]
]
sign_table = Table(sign_data, colWidths=[310, 213])
sign_table.setStyle(TableStyle([
    ('TOPPADDING', (0,0), (-1,-1), 2),
    ('BOTTOMPADDING', (0,0), (-1,-1), 2),
    ('LINEABOVE', (0,0), (-1,-1), 0.5, colors.HexColor('#94a3b8')),
]))
story.append(sign_table)

doc.build(story)

# Also copy to artifact
if os.path.exists(PDF_PATH_DOCS):
    import shutil
    shutil.copy2(PDF_PATH_DOCS, PDF_PATH_ARTIFACT)
    print("Male PDF successfully generated at both locations!")
