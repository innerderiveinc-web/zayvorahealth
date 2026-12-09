import os
import sys
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

ARTIFACT_DIR = "/Users/irfanashraf/.gemini/antigravity/brain/aef53974-5787-48a1-b0a4-20feaf895e12"
BASE_DIR = "/Users/irfanashraf/Downloads/zayvora-platform-phase0-4"

PDF_PATH_ARTIFACT = os.path.join(ARTIFACT_DIR, "ZAYVORA_PATIENT_PRESCRIPTION_SLIP_MALE_94KG_HEMATURIA.pdf")
PDF_PATH_DOCS = os.path.join(BASE_DIR, "docs", "rx_hematuria_metabolic.pdf")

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
        Paragraph("<b><font size=13 color='#065f46'>ZAYVORA HEALTH OS &bull; CLINICAL PRESCRIPTION</font></b><br/><font size=8 color='#0d9488'>Center for Renal, Metabolic &amp; Andrological Medicine &bull; Reg: ZAY-DL-2026</font>", ParagraphStyle('HdrL', leading=14)),
        Paragraph("<b><font size=10 color='#0f172a'>Hakeem Dr. Irfan Ashraf</font></b><br/><font size=7.5 color='#065f46'><b>B.U.M.S. (AKTC Aligarh Muslim University, 2007)</b></font><br/><font size=7 color='#64748b'>Chief Medical Officer &bull; Specialist: Renal &amp; Metabolic Disorders<br/>Reg No: BUMS/AMU/2007</font>", ParagraphStyle('HdrR', alignment=2, leading=10))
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
        Paragraph("<b>Patient Name:</b> Mr. Salman R.", body_style),
        Paragraph("<b>Demographics:</b> 43 Y / M &bull; 94 kg (BMI: 32.8)", body_style),
        Paragraph("<b>Rx ID:</b> ZY-2026-M-9402", body_style),
        Paragraph("<b>Date:</b> 30 Nov 2026", body_style)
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
        Paragraph("<b>🌿 UNANI TIBBI TASHKHEES:</b> Bawl-e-Damwi (Hematuria)<br/><font color='#64748b'>Hasat-e-Kulliya/Meda &bull; Nafakh-e-Shikam &bull; Sur'at-e-Inzal &bull; Saman-e-Mufrit (94kg)</font>", body_style),
        Paragraph("<b>🔬 MODERN ICD-11:</b> Hematuria / Nephrolithiasis (GB50)<br/><font color='#64748b'>Severe Meteorism &bull; Obesity Cl. I (5B81) &bull; PE (HA20) &bull; Dorsalgia / Radiculopathy</font>", body_style)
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
    [Paragraph("1", body_style), Paragraph("<b>Sharbat Anjabar</b> (20ml)<br/>+ Kushta Hajr-ul-Yahood (250mg)", body_style), Paragraph("20ml<br/>+ 250mg", body_style), Paragraph("Morning Nahar-Munh<br/>(Empty Stomach 6:30 AM)", body_style), Paragraph("Mixed in 1/2 glass fresh water", body_style), Paragraph("Habis-e-Dam: Stops urinary bleeding, dissolves micro-gravel &amp; repairs capillaries", small_style)],
    [Paragraph("2", body_style), Paragraph("<b>Arq Bazoori + Arq Kasni</b><br/>Zero-Sugar Distillates", body_style), Paragraph("40ml<br/>+ 40ml", body_style), Paragraph("Post-Breakfast<br/>(Nashte ke 30m baad)", body_style), Paragraph("Equal parts in 1/2 cup fresh water", body_style), Paragraph("Clears facial puffiness (fluid retention) &amp; cools hepatic-renal heat", small_style)],
    [Paragraph("3", body_style), Paragraph("<b>Jawarish Kamuni Kabir</b><br/>Carminative Anti-Bloat", body_style), Paragraph("3g", body_style), Paragraph("Post-Lunch<br/>(Dopahar khane baad)", body_style), Paragraph("With warm water post lunch", body_style), Paragraph("Breaks severe tight belly gas; releases referred interscapular back tension", small_style)],
    [Paragraph("4", body_style), Paragraph("<b>Khamira Gaozaban Ambari</b><br/>(Jadwar Ood Saleeb Wala)", body_style), Paragraph("3g", body_style), Paragraph("Evening 5:00 PM<br/>(Asr - Empty Stomach)", body_style), Paragraph("With 1/2 cup Arq Gaozaban", body_style), Paragraph("Relieves severe stress, sympathetic overdrive &amp; nervous exhaustion", small_style)],
    [Paragraph("5", body_style), Paragraph("<b>Safoof Mughalliz Khas</b> (5g)<br/>+ Majoon Suranjan (3g)", body_style), Paragraph("5g<br/>+ 3g", body_style), Paragraph("Bedtime<br/>(Khane ke 2 hr baad 9:30 PM)", body_style), Paragraph("With lukewarm water", body_style), Paragraph("Controls premature ejaculation, stops lumbar radiculopathy &amp; relieves constipation", small_style)],
    [Paragraph("6", body_style), Paragraph("<b>Roghan Babuna + Suranjan</b><br/>Topical Liniment", body_style), Paragraph("5ml", body_style), Paragraph("Bedtime<br/>(Local External Application)", body_style), Paragraph("Gentle friction on mid-back &amp; lumbar spine", body_style), Paragraph("Relieves muscular spasm between both arms (interscapular) &amp; low back", small_style)],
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
        Paragraph("<b>🚫 SAKHT PARHEZ (Hematuria &amp; Gas Protocol):</b><br/>Tamatar, palak, chaulai, kaju (high oxalate) sakht mana hain. Laal mirch, sirka, achaar, cold drinks, fried pakwaan band. Bhaari wazan na uthayein aur pait par zor na lagayein.", small_style),
        Paragraph("<b>🥗 MUFEED GHIZA &amp; LIFESTYLE (Recommended):</b><br/>Rozana 3 litre normal taaza paani ghunt-ghunt piyein. Kharbooza (Melon), tarbooz, kheera khayein. Dhaniya aur gauzaban ka halka qehwa lein. Khane ke foran baad na leetein.", small_style)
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
        Paragraph("<b>MANDATORY LAB SCREENING (Within 48 Hours):</b><br/><font color='#64748b'>1. Urine R/M (RBC, Crystals, Pus) &bull; 2. USG KUB &amp; Prostate &bull; 3. Serum Creatinine.<br/>Helpline: +91 98110 55301 &bull; info@zayvora.com</font>", small_style),
        Paragraph("<b>Hakeem Dr. Irfan Ashraf (B.U.M.S.)</b><br/><font color='#64748b'>Chief Medical Officer &bull; ZAYVORA Health OS<br/><i>Electronically Verified Clinical Prescription</i></font>", ParagraphStyle('SignR', alignment=2, fontName='Helvetica', fontSize=8, leading=11))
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

if os.path.exists(PDF_PATH_DOCS):
    import shutil
    shutil.copy2(PDF_PATH_DOCS, PDF_PATH_ARTIFACT)
    print("Hematuria PDF successfully generated at both locations!")
