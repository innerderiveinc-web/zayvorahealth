import os
import sys
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

ARTIFACT_DIR = "/Users/irfanashraf/.gemini/antigravity/brain/aef53974-5787-48a1-b0a4-20feaf895e12"
BASE_DIR = "/Users/irfanashraf/Downloads/zayvora-platform-phase0-4"

PDF_PATH_ARTIFACT = os.path.join(ARTIFACT_DIR, "ZAYVORA_PATIENT_PRESCRIPTION_SLIP_FEMALE_THYROID.pdf")
PDF_PATH_DOCS = os.path.join(BASE_DIR, "docs", "rx_female.pdf")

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
        Paragraph("<b><font size=13 color='#065f46'>ZAYVORA HEALTH OS &bull; CLINICAL PRESCRIPTION</font></b><br/><font size=8 color='#0d9488'>Center for Integrative &amp; Endocrine Medicine &bull; NABH Matab Standard &bull; Reg: ZAY-DL-2026</font>", ParagraphStyle('HdrL', leading=14)),
        Paragraph("<b><font size=10 color='#0f172a'>Hakeem Dr. Irfan Ashraf</font></b><br/><font size=7.5 color='#065f46'><b>B.U.M.S. (Bachelor of Unani Medicine &amp; Surgery)</b></font><br/><font size=7 color='#64748b'>Chief Medical Officer &bull; Integrative Physician<br/>Reg No: AYUSH-UNANI-IN-2026</font>", ParagraphStyle('HdrR', alignment=2, leading=10))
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
        Paragraph("<b>Patient Name:</b> Mrs. Iffat", body_style),
        Paragraph("<b>Demographics:</b> 38 Y / F &bull; 88 kg (BMI: 35.2)", body_style),
        Paragraph("<b>Rx ID:</b> ZY-2026-THY-8841", body_style),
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
        Paragraph("<b>🌿 UNANI TIBBI TASHKHEES:</b> Su-e-Mizaj Barid Balghami<br/><font color='#64748b'>Ma'a Saman-e-Mufrit (Obesity 88kg) &bull; Zof-e-Kabid &bull; Zof-e-A'sab &bull; Qillat-ud-Dam</font>", body_style),
        Paragraph("<b>🔬 MODERN ICD-11:</b> Hypothyroidism (5A00) &bull; Obesity Cl. II (5B81)<br/><font color='#64748b'>NAFLD (DB92) &bull; Hiatus Hernia/GERD (DA22.0) &bull; Lumbar Radiculopathy (FA80)</font>", body_style)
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
    [Paragraph("1", body_style), Paragraph("<b>Arq Kasni + Arq Mako</b><br/>Zero-Sugar Hepatic Decongestant", body_style), Paragraph("50ml<br/>+ 50ml", body_style), Paragraph("Morning Nahar-Munh<br/>(Empty Stomach)", body_style), Paragraph("Equal parts with 1/2 cup warm water", body_style), Paragraph("Zero-sugar fatty liver detox, 88kg visceral fat decongestion, lethargy relief", small_style)],
    [Paragraph("2", body_style), Paragraph("<b>Kushta Khabs-ul-Hadeed</b><br/>+ Jawarish Amla Sada (3g)", body_style), Paragraph("125mg<br/>+ 3g", body_style), Paragraph("Post-Breakfast<br/>(Nashte ke 30m baad)", body_style), Paragraph("Mixed in Jawarish with fresh water", body_style), Paragraph("Non-constipating Bio-Iron, Hemoglobin restore, T4 to T3 thyroid conversion", small_style)],
    [Paragraph("3", body_style), Paragraph("<b>Jawarish Kamuni Kabir</b><br/>Carminative Digestive", body_style), Paragraph("3g", body_style), Paragraph("Post-Lunch<br/>(Dopahar khane baad)", body_style), Paragraph("With fresh water post lunch", body_style), Paragraph("Hiatus hernia gas/reflux prevent, stomach emptying, hazma durust", small_style)],
    [Paragraph("4", body_style), Paragraph("<b>Khamira Gaozaban Ambari</b><br/>(Jadwar Ood Saleeb Wala)", body_style), Paragraph("3g", body_style), Paragraph("Evening 5:00 PM<br/>(Asr - Empty Stomach)", body_style), Paragraph("With 1/2 cup Arq-e-Gaozaban", body_style), Paragraph("Dil-dimagh thandak, anxiety, ghabrahat, chidchidapan &amp; gussa khatam", small_style)],
    [Paragraph("5", body_style), Paragraph("<b>Majoon Suranjan</b> (3g)<br/>+ Roghan Badam Shireen (5ml)", body_style), Paragraph("3g<br/>+ 5ml", body_style), Paragraph("Bedtime<br/>(Khane ke 2 hr baad)", body_style), Paragraph("Oil in lukewarm water/milk + Suranjan", body_style), Paragraph("Kamar &amp; pairon ka nason ka dard (sciatica) + smooth non-straining bowel", small_style)],
]

rx_table = Table(rx_rows, colWidths=[20, 135, 45, 105, 123, 95])
rx_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), primary_emerald),
    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#f8fafc')]),
    ('TOPPADDING', (0,0), (-1,-1), 4),
    ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ('LEFTPADDING', (0,0), (-1,-1), 4),
    ('RIGHTPADDING', (0,0), (-1,-1), 4),
]))
story.append(rx_table)
story.append(Spacer(1, 10))

# 5. Parhez & Lifestyle
parhez_data = [
    [
        Paragraph("<b>🚫 SAKHT PARHEZ (Hernia &amp; 88kg Weight Rules):</b><br/>Meethi cheezein, cheeni, sharbat, maida, taley pakwaan (zero sugar). Ek sath zyada khana (small meals 4-5 times), khane ke baad letna ya jhukna sakht mana. Heavy strain na karein.", small_style),
        Paragraph("<b>🥗 MUFEED GHIZA &amp; LIFESTYLE (Recommended):</b><br/><b>Bed Elevation:</b> Sarhane ko 6 inch uncha karein. Shaam ka khana 7:30 PM tak halka lein. Khane ke 2 ghante baad 20 min normal walk. Papita, ubla chukandar-gaajar, aur warm fluids.", small_style)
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
story.append(Spacer(1, 12))

# 6. Footer Signature Strip
sig_data = [
    [
        Paragraph("<b>Digital Verification:</b> 21 CFR Part 11 Audit Trail &bull; ZAYVORA Health OS Verified<br/><b>Review:</b> Repeat Serum TSH, CBC (Hb), &amp; LFT after 45 days compliance.", small_style),
        Paragraph("<b>Hakeem Dr. Irfan Ashraf</b><br/>B.U.M.S. &bull; Registered Medical Practitioner<br/><i>Authorized Clinician Signature</i>", ParagraphStyle('Sig', alignment=2, fontSize=7.5, leading=10))
    ]
]
sig_table = Table(sig_data, colWidths=[330, 193])
sig_table.setStyle(TableStyle([
    ('LINEABOVE', (0,0), (-1,-1), 0.8, colors.HexColor('#cbd5e1')),
    ('TOPPADDING', (0,0), (-1,-1), 6),
]))
story.append(sig_table)

doc.build(story)

# Also copy to Artifacts
import shutil
shutil.copy(PDF_PATH_DOCS, PDF_PATH_ARTIFACT)
shutil.copy(os.path.join(BASE_DIR, "docs", "rx_female.html"), os.path.join(ARTIFACT_DIR, "ZAYVORA_PATIENT_PRESCRIPTION_SLIP_FEMALE_THYROID.html"))

print("PDF successfully generated at both locations!")
