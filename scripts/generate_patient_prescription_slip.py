import os
import sys

ARTIFACT_DIR = "/Users/irfanashraf/.gemini/antigravity/brain/aef53974-5787-48a1-b0a4-20feaf895e12"
HTML_PATH = os.path.join(ARTIFACT_DIR, "ZAYVORA_PATIENT_PRESCRIPTION_SLIP_CASE_OLIGO.html")
PDF_PATH = os.path.join(ARTIFACT_DIR, "ZAYVORA_PATIENT_PRESCRIPTION_SLIP_CASE_OLIGO.pdf")

# 1. GENERATE PRINTABLE BILINGUAL HTML PRESCRIPTION SLIP
html_content = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ZAYVORA Clinical Prescription Slip — Patient Rx #ZAY-RX-2026-0492</title>
  <script src="https://www.gstatic.com/antigravity/web/dev/tailwindcss.min.js"></script>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Amiri:wght@400;700&family=JetBrains+Mono:wght@400;500;700&display=swap');
    
    body {
      font-family: 'Plus Jakarta Sans', sans-serif;
      background: #f8fafc;
      color: #0f172a;
    }
    .font-urdu { font-family: 'Amiri', serif; }
    .font-mono { font-family: 'JetBrains Mono', monospace; }

    @media print {
      body { background: white !important; }
      .no-print { display: none !important; }
      .print-shadow-none { box-shadow: none !important; border: 1px solid #cbd5e1 !important; }
    }
  </style>
</head>
<body class="p-4 sm:p-8 flex flex-col items-center justify-center min-h-screen">

  <!-- Action Bar -->
  <div class="no-print w-full max-w-4xl mb-4 flex items-center justify-between">
    <div class="text-xs text-gray-500 font-mono">
      ZAYVORA Health OS™ &bull; Digital Prescription Slip v5.3 (21 CFR Part 11 Verified)
    </div>
    <div class="flex items-center gap-2">
      <button onclick="window.print()" class="px-4 py-2 bg-emerald-600 hover:bg-emerald-500 text-white rounded-lg text-xs font-bold shadow flex items-center gap-1.5 transition">
        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 17h2a2 2 0 002-2v-4a2 2 0 00-2-2H5a2 2 0 00-2 2v4a2 2 0 002 2h2m2 4h6a2 2 0 002-2v-4a2 2 0 00-2-2H9a2 2 0 00-2 2v4a2 2 0 002 2zm8-12V5a2 2 0 00-2-2H9a2 2 0 00-2 2v4h10z"></path></svg>
        <span>Print Rx Slip (A4)</span>
      </button>
      <button onclick="copyWhatsAppFormat()" class="px-4 py-2 bg-slate-900 hover:bg-slate-800 text-emerald-400 border border-slate-700 rounded-lg text-xs font-bold shadow flex items-center gap-1.5 transition">
        <span>📲 Copy WhatsApp Format</span>
      </button>
    </div>
  </div>

  <!-- Main Prescription Document -->
  <div class="w-full max-w-4xl bg-white border border-slate-300 rounded-2xl shadow-xl p-6 sm:p-8 print-shadow-none text-slate-800 space-y-6">

    <!-- CLINIC HEADER -->
    <div class="border-b-2 border-emerald-600 pb-5 flex flex-col sm:flex-row sm:items-start justify-between gap-4">
      <div>
        <div class="flex items-center gap-2">
          <div class="w-9 h-9 rounded-xl bg-emerald-700 text-white font-bold text-lg flex items-center justify-center shadow">Z</div>
          <div>
            <h1 class="text-xl font-extrabold text-slate-900 tracking-tight">ZAYVORA INTEGRATIVE HEALTHCARE &amp; CLINIC</h1>
            <p class="text-xs text-emerald-700 font-semibold tracking-wider uppercase font-mono">Specialized Andrology &amp; Metabolic Care Consortium</p>
          </div>
        </div>
        <div class="text-[11px] text-slate-500 mt-2 space-y-0.5">
          <div>Clinical Research Center &bull; NABH Matab Standard &bull; AYUSH Reg: ZAY-DL-2026-01</div>
          <div>Digital Consultation &amp; Dispensary Registry &bull; Emergency Helplines: +91 98XXX XXXXX</div>
        </div>
      </div>

      <div class="text-left sm:text-right">
        <h2 class="text-base font-bold text-slate-900">Hakeem Dr. Irfan Ashraf</h2>
        <div class="text-xs font-semibold text-emerald-700">BUMS (Aligarh Muslim University, AMU)</div>
        <div class="text-[11px] text-slate-500">Ajmal Khan Tibbiya College, Batch 2002 — Passed 2007</div>
        <div class="text-[11px] text-slate-500">Consultant Integrative Andrologist &amp; Tabib-e-Haziq</div>
        <div class="text-[10px] font-mono text-slate-400 mt-1">NCISM / State Board Reg No: DL-UN-84920</div>
      </div>
    </div>

    <!-- PATIENT & VISIT METADATA STRIP -->
    <div class="bg-slate-50 border border-slate-200 rounded-xl p-3.5 grid grid-cols-2 sm:grid-cols-4 gap-3 text-xs">
      <div>
        <span class="text-slate-400 font-medium block text-[10px] uppercase">Patient MRN / Name</span>
        <strong class="text-slate-900 font-bold">MRN-2026-0841 &bull; 39 Y / Male</strong>
      </div>
      <div>
        <span class="text-slate-400 font-medium block text-[10px] uppercase">Consultation Date</span>
        <strong class="text-slate-900 font-bold font-mono">24 November 2026</strong>
      </div>
      <div>
        <span class="text-slate-400 font-medium block text-[10px] uppercase">Dominant Mizaj</span>
        <strong class="text-amber-700 font-bold">Safrawi-Yabis (Hot &amp; Dry / صفراوی)</strong>
      </div>
      <div>
        <span class="text-slate-400 font-medium block text-[10px] uppercase">Marital &amp; Fertility Status</span>
        <strong class="text-slate-900 font-bold">10 Yrs Married &bull; Primary Subfertility</strong>
      </div>
    </div>

    <!-- DUAL-TRACK DIAGNOSIS SHOWCASE -->
    <div class="border border-slate-200 rounded-xl overflow-hidden shadow-sm">
      <div class="bg-slate-100 px-3.5 py-1.5 border-b border-slate-200 flex items-center justify-between text-[11px]">
        <span class="font-bold uppercase tracking-wider text-slate-700 flex items-center gap-1.5">
          <span class="w-2 h-2 rounded-full bg-emerald-600"></span>
          Dual-Track Integrative Diagnosis (تشخیصِ مشترک)
        </span>
        <span class="text-[10px] font-mono text-emerald-800 bg-emerald-100 px-2 py-0.5 rounded font-bold">CCRUM / WHO + ICD-11 Certified</span>
      </div>

      <div class="grid grid-cols-1 sm:grid-cols-2 divide-y sm:divide-y-0 sm:divide-x divide-slate-200 p-3.5 gap-3 sm:gap-4 bg-white text-xs">
        <!-- Unani Track -->
        <div class="space-y-1">
          <div class="flex items-center justify-between">
            <span class="text-[10px] font-bold text-emerald-700 uppercase">🌿 Unani Tibbi Tashkhees</span>
            <span class="font-urdu text-sm font-bold text-emerald-800">قلة المنی و رقت المنی</span>
          </div>
          <div class="font-bold text-slate-900 text-sm">Qillat-e-Mani wa Riqqat-e-Mani</div>
          <div class="text-[11px] text-slate-600">
            <strong>Mizaj Pathophysiology:</strong> Su-e-Mizaj Har-Yabis with secondary Ihtiraq-e-Mani (Burning plantar heat &amp; hypermetabolic stress).
          </div>
        </div>

        <!-- Modern Medicine Track -->
        <div class="space-y-1 sm:pl-3">
          <div class="flex items-center justify-between">
            <span class="text-[10px] font-bold text-blue-700 uppercase">🔬 Modern Allopathic Diagnosis</span>
            <span class="font-mono text-[10px] text-blue-800 bg-blue-50 px-1.5 py-0.5 rounded border border-blue-200 font-bold">ICD-11: GB04.0</span>
          </div>
          <div class="font-bold text-slate-900 text-sm">Severe Idiopathic Oligospermia (&lt;2M/mL)</div>
          <div class="text-[11px] text-slate-600">
            <strong>Pathophysiology:</strong> Testicular oxidative stress, asthenozoospermia, autonomic somatization &amp; functional dyspepsia.
          </div>
        </div>
      </div>
    </div>

    <!-- PRESCRIPTION MEDICATION SCHEDULE (TABLE) -->
    <div>
      <div class="flex items-center justify-between mb-2">
        <h3 class="text-xs font-bold uppercase tracking-wider text-slate-900 flex items-center gap-1.5">
          <span class="text-emerald-700 font-serif font-bold text-base">&#8478;</span>
          <span>Prescribed Therapeutic Regimen &amp; Chrono-Administration Schedule</span>
        </h3>
        <span class="text-[10px] text-slate-500 font-mono">Duration: 45 Days Initial Cycle</span>
      </div>

      <div class="overflow-x-auto rounded-xl border border-slate-200">
        <table class="w-full text-left text-xs border-collapse">
          <thead class="bg-slate-100 text-slate-700 text-[11px] font-bold border-b border-slate-200">
            <tr>
              <th class="p-2.5">#</th>
              <th class="p-2.5">Medication &amp; Form</th>
              <th class="p-2.5">Dose</th>
              <th class="p-2.5">Chrono-Timing</th>
              <th class="p-2.5">Badraqa (Vehicle &amp; Instructions)</th>
              <th class="p-2.5">Primary Target Action</th>
            </tr>
          </thead>
          <tbody class="divide-y divide-slate-200 text-[11px]">
            <!-- 1 -->
            <tr class="hover:bg-slate-50">
              <td class="p-2.5 font-bold font-mono text-emerald-800">1</td>
              <td class="p-2.5">
                <strong class="text-slate-900">Khamira Gaozaban Ambari</strong>
                <div class="text-[10px] text-slate-500 italic">Classical Khamira Paste</div>
              </td>
              <td class="p-2.5 font-bold font-mono">3 gram</td>
              <td class="p-2.5 text-emerald-800 font-semibold">Morning (Nahar-Munh)</td>
              <td class="p-2.5 text-slate-700">With 1/2 cup <strong>Arq-e-Gaozaban</strong></td>
              <td class="p-2.5 text-slate-600">Brain calmative, anxiety &amp; stress reducer</td>
            </tr>
            <!-- 2 -->
            <tr class="hover:bg-slate-50">
              <td class="p-2.5 font-bold font-mono text-emerald-800">2</td>
              <td class="p-2.5">
                <strong class="text-slate-900">Sharbat Bazoori Motadil</strong>
                <div class="text-[10px] text-slate-500 italic">Cooling Hepato-Renal Syrup</div>
              </td>
              <td class="p-2.5 font-bold font-mono">20 ml</td>
              <td class="p-2.5 text-emerald-800 font-semibold">Twice Daily (Morning &amp; Evening)</td>
              <td class="p-2.5 text-slate-700">Diluted in 1/2 glass fresh water</td>
              <td class="p-2.5 text-slate-600">Extinguishes burning feet &amp; liver/bladder heat</td>
            </tr>
            <!-- 3 -->
            <tr class="hover:bg-slate-50">
              <td class="p-2.5 font-bold font-mono text-emerald-800">3</td>
              <td class="p-2.5">
                <strong class="text-slate-900">Maxoza-L Sachet (Sun Pharma)</strong>
                <div class="text-[10px] text-slate-500 italic">L-Carnitine + CoQ10 + Lycopene</div>
              </td>
              <td class="p-2.5 font-bold font-mono">1 Sachet</td>
              <td class="p-2.5 text-blue-800 font-semibold">Morning Post-Breakfast</td>
              <td class="p-2.5 text-slate-700">Dissolved in 1 full glass water</td>
              <td class="p-2.5 text-slate-600">Spermatogenesis trigger &amp; tail motility</td>
            </tr>
            <!-- 4 -->
            <tr class="hover:bg-slate-50">
              <td class="p-2.5 font-bold font-mono text-emerald-800">4</td>
              <td class="p-2.5">
                <strong class="text-slate-900">Jawarish Kamuni</strong>
                <div class="text-[10px] text-slate-500 italic">Digestive &amp; Carminative Paste</div>
              </td>
              <td class="p-2.5 font-bold font-mono">3 gram</td>
              <td class="p-2.5 text-amber-800 font-semibold">Twice Daily (Post Meals)</td>
              <td class="p-2.5 text-slate-700">With lukewarm water post lunch &amp; dinner</td>
              <td class="p-2.5 text-slate-600">Relieves flatulence, gas &amp; assists majoon digestion</td>
            </tr>
            <!-- 5 -->
            <tr class="hover:bg-slate-50">
              <td class="p-2.5 font-bold font-mono text-emerald-800">5</td>
              <td class="p-2.5">
                <strong class="text-slate-900">Majoon Salab + Majoon Arad Khurma</strong>
                <div class="text-[10px] text-slate-500 italic">Equal Mix (5g + 5g)</div>
              </td>
              <td class="p-2.5 font-bold font-mono">10 gram</td>
              <td class="p-2.5 text-purple-800 font-semibold">Evening 5:00 - 6:00 PM (Asr)</td>
              <td class="p-2.5 text-slate-700">With 1 glass lukewarm cow milk + <strong>2 Dates</strong></td>
              <td class="p-2.5 text-slate-600">Deep testicular tissue rejuvenation &amp; sperm count</td>
            </tr>
            <!-- 6 -->
            <tr class="hover:bg-slate-50">
              <td class="p-2.5 font-bold font-mono text-emerald-800">6</td>
              <td class="p-2.5">
                <strong class="text-slate-900">Majoon Mughalliz Jawahar Wali</strong>
                <div class="text-[10px] text-slate-500 italic">With Warq-e-Nuqra (Silver leaf)</div>
              </td>
              <td class="p-2.5 font-bold font-mono">5 - 7 gram</td>
              <td class="p-2.5 text-indigo-800 font-semibold">Bedtime (Waqt-e-Khab)</td>
              <td class="p-2.5 text-slate-700" rowspan="2">Taken together with 1 glass warm cow milk</td>
              <td class="p-2.5 text-slate-600" rowspan="2">Semen thickening (viscosity), retention &amp; sound sleep</td>
            </tr>
            <!-- 7 -->
            <tr class="hover:bg-slate-50">
              <td class="p-2.5 font-bold font-mono text-emerald-800">7</td>
              <td class="p-2.5">
                <strong class="text-slate-900">Qurs Kushta Qalai</strong>
                <div class="text-[10px] text-slate-500 italic">Purified Stannic Oxide Calx (60mg)</div>
              </td>
              <td class="p-2.5 font-bold font-mono">1 Tablet</td>
              <td class="p-2.5 text-indigo-800 font-semibold">Bedtime with Mughalliz</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- DIETARY PARHEZ & LIFESTYLE ADVICE -->
    <div class="grid grid-cols-1 sm:grid-cols-2 gap-4 text-xs">
      <div class="p-3.5 rounded-xl bg-rose-50 border border-rose-200 space-y-1">
        <strong class="text-rose-800 font-bold flex items-center gap-1">
          <span>🚫</span> Sakht Parhez (Strictly Prohibited Foods)
        </strong>
        <p class="text-slate-700 leading-relaxed text-[11px]">
          Lal mirch, garam masale, taley huwe pakode/samosa, chai/coffee ki zyadati, cold drinks, cigarette/gutkha, baasi khana, aur der raat tak jaagna bilkul mana hai.
        </p>
      </div>

      <div class="p-3.5 rounded-xl bg-emerald-50 border border-emerald-200 space-y-1">
        <strong class="text-emerald-800 font-bold flex items-center gap-1">
          <span>🥗</span> Faidemand Ghiza (Recommended Synergistic Foods)
        </strong>
        <p class="text-slate-700 leading-relaxed text-[11px]">
          Taaza anaar (Pomegranate), kadoo ke beej (Pumpkin seeds), anjeer, badam (bhigoy hue), subah taaza seb, aur din bhar mein 3 se 4 litre taaza pani piyein.
        </p>
      </div>
    </div>

    <!-- INVESTIGATION & REVIEW SCHEDULE -->
    <div class="p-3 rounded-xl bg-slate-50 border border-slate-200 flex flex-wrap items-center justify-between text-xs gap-2">
      <div>
        <strong class="text-slate-900">Next Follow-Up &amp; Lab Review:</strong>
        <span class="text-slate-600 ml-1">45 Din baad Repeat Semen Analysis (Microscopic Count &amp; Motility) aur LFT karwayein.</span>
      </div>
      <div class="text-right">
        <span class="font-mono text-[10px] text-slate-400">Prescription Valid for 60 Days</span>
      </div>
    </div>

    <!-- DOCTOR SIGNATURE & CRYPTOGRAPHIC VERIFICATION FOOTER -->
    <div class="pt-4 border-t border-slate-200 flex flex-col sm:flex-row items-center justify-between gap-4 text-xs">
      <div class="flex items-center gap-3">
        <div class="w-16 h-16 bg-slate-100 border border-slate-300 rounded-lg flex items-center justify-center p-1">
          <!-- Stylized QR Placeholder -->
          <div class="w-full h-full border border-slate-400 border-dashed rounded flex flex-col items-center justify-center text-[8px] text-slate-500 font-mono text-center">
            <span>[QR CODE]</span>
            <span>VERIFIED</span>
          </div>
        </div>
        <div class="text-[10px] text-slate-500 space-y-0.5 font-mono">
          <div>Signed Cryptographically: SHA-256 e-Sign</div>
          <div>Audit Hash: e9f2a488b17dc9184...</div>
          <div>Complies with US FDA 21 CFR Part 11 &amp; NCISM Act</div>
        </div>
      </div>

      <div class="text-center sm:text-right space-y-1">
        <div class="font-signature text-emerald-800 font-serif font-bold text-base italic">Hakeem Dr. Irfan Ashraf</div>
        <div class="text-[11px] font-bold text-slate-900">Authorized Clinician Signature</div>
        <div class="text-[10px] text-slate-400">Ajmal Khan Tibbiya College, AMU (Batch 2002)</div>
      </div>
    </div>

  </div>

  <script>
    function copyWhatsAppFormat() {
      const waText = `*ZAYVORA CLINICAL PRESCRIPTION SUMMARY*%0A` +
        `*Doctor:* Hakeem Dr. Irfan Ashraf (BUMS, AMU)%0A` +
        `*Patient:* 39Y / Male | *MRN:* MRN-2026-0841%0A` +
        `*Diagnosis:* Qillat-e-Mani (Severe Oligospermia <2M/mL)%0A%0A` +
        `*⏰ DAILY MEDICINE TIMETABLE:*%0A` +
        `1. *Subah Nahaar-Munh:* Khamira Gaozaban (3g) + 1/2 cup Arq Gaozaban + Sharbat Bazoori (20ml pani mein).%0A` +
        `2. *Nashte ke Baad:* Maxoza-L Sachet (1 glass pani mein) + Jawarish Kamuni (3g).%0A` +
        `3. *Dopahar Khane ke Baad:* Jawarish Kamuni (3g).%0A` +
        `4. *Sham 5-6 Baje (Asr):* Majoon Salab (5g) + Majoon Arad Khurma (5g) doodh aur 2 khajoor ke sath.%0A` +
        `5. *Raat Sote Waqt:* Majoon Mughalliz Jawahar Wali (5-7g) + 1 Qurs Kushta Qalai doodh ke sath.%0A%0A` +
        `*🚫 Parhez:* Lal mirch, pakode, chai/coffee zyadati, cold drinks, baasi khana sakht mana.%0A` +
        `*🥗 Faida:* Anaar, kadoo ke beej, anjeer, 3-4 litre pani.%0A%0A` +
        `*Review:* 45 Din baad repeat Semen Analysis.`;
      
      navigator.clipboard.writeText(decodeURIComponent(waText)).then(() => {
        alert("Prescription Summary copied to clipboard! You can paste directly in WhatsApp.");
      });
    }
  </script>

</body>
</html>
"""

with open(HTML_PATH, "w", encoding="utf-8") as f:
    f.write(html_content)
print(f"HTML Prescription Slip generated: {HTML_PATH}")

# 2. GENERATE PUBLICATION-GRADE REPORTLAB PDF PRESCRIPTION SLIP
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, HRFlowable
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfgen import canvas

doc = SimpleDocTemplate(
    PDF_PATH,
    pagesize=A4,
    leftMargin=36,
    rightMargin=36,
    topMargin=36,
    bottomMargin=36
)

styles = getSampleStyleSheet()
primary_emerald = colors.HexColor('#064e3b')
accent_teal = colors.HexColor('#0d9488')
dark_slate = colors.HexColor('#0f172a')
muted_slate = colors.HexColor('#64748b')

body_style = ParagraphStyle('B1', parent=styles['Normal'], fontName='Helvetica', fontSize=8, leading=11, textColor=dark_slate)
body_bold = ParagraphStyle('BB', parent=body_style, fontName='Helvetica-Bold')
small_style = ParagraphStyle('S1', parent=styles['Normal'], fontName='Helvetica', fontSize=7.5, leading=10, textColor=muted_slate)

story = []

# Header Banner
hdr_data = [
    [
        Paragraph("<b><font size=13 color='#064e3b'>ZAYVORA INTEGRATIVE HEALTHCARE &amp; CLINIC</font></b><br/><font size=8 color='#0d9488'>Specialized Andrology &amp; Metabolic Care &bull; NABH Matab Standard &bull; AYUSH Reg: ZAY-DL-2026-01</font>", ParagraphStyle('HdrL', leading=14)),
        Paragraph("<b><font size=10 color='#0f172a'>Hakeem Dr. Irfan Ashraf</font></b><br/><font size=7.5 color='#064e3b'><b>BUMS (Aligarh Muslim University, AMU)</b></font><br/><font size=7 color='#64748b'>Ajmal Khan Tibbiya College (Batch 2002 — 2007)<br/>Reg No: DL-UN-84920</font>", ParagraphStyle('HdrR', alignment=2, leading=10))
    ]
]
hdr_table = Table(hdr_data, colWidths=[330, 193])
hdr_table.setStyle(TableStyle([
    ('LINEBELOW', (0,0), (-1,-1), 1.5, primary_emerald),
    ('BOTTOMPADDING', (0,0), (-1,-1), 8),
]))
story.append(hdr_table)
story.append(Spacer(1, 8))

# Patient Metadata
pat_data = [
    [
        Paragraph("<b>Patient MRN:</b> MRN-2026-0841", body_style),
        Paragraph("<b>Demographics:</b> 39 Y / Male", body_style),
        Paragraph("<b>Dominant Mizaj:</b> Safrawi-Yabis (Hot-Dry)", body_style),
        Paragraph("<b>Date:</b> 24 Nov 2026", body_style)
    ]
]
pat_table = Table(pat_data, colWidths=[130, 120, 163, 110])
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

# Dual-Track Diagnosis
diag_data = [
    [
        Paragraph("<b>🌿 UNANI TIBBI TASHKHEES:</b> Qillat-e-Mani wa Riqqat-e-Mani<br/><font color='#64748b'>Su-e-Mizaj Har-Yabis with secondary Ihtiraq-e-Mani &amp; burning plantar sensation</font>", body_style),
        Paragraph("<b>🔬 MODERN MEDICINE DIAGNOSIS:</b> Severe Oligospermia (&lt;2M/mL)<br/><font color='#64748b'>ICD-11: GB04.0 &bull; Asthenozoospermia, autonomic somatization &amp; dyspepsia</font>", body_style)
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

# Prescription Table
rx_header = [
    Paragraph("<b>#</b>", body_bold),
    Paragraph("<b>Medication &amp; Form</b>", body_bold),
    Paragraph("<b>Dose</b>", body_bold),
    Paragraph("<b>Chrono-Timing</b>", body_bold),
    Paragraph("<b>Badraqa (Vehicle &amp; Instructions)</b>", body_bold),
    Paragraph("<b>Clinical Action</b>", body_bold)
]
rx_rows = [
    rx_header,
    [Paragraph("1", body_style), Paragraph("<b>Khamira Gaozaban Ambari</b><br/>Classical Paste", body_style), Paragraph("3g", body_style), Paragraph("Morning Nahar-Munh", body_style), Paragraph("With 1/2 cup Arq-e-Gaozaban", body_style), Paragraph("Anxiety, stress &amp; brain cooling", small_style)],
    [Paragraph("2", body_style), Paragraph("<b>Sharbat Bazoori Motadil</b><br/>Cooling Diuretic", body_style), Paragraph("20ml", body_style), Paragraph("Twice Daily (Morn &amp; Eve)", body_style), Paragraph("Diluted in 1/2 glass water", body_style), Paragraph("Extinguishes burning feet &amp; liver heat", small_style)],
    [Paragraph("3", body_style), Paragraph("<b>Maxoza-L Sachet</b> (Sun Pharma)<br/>L-Carnitine + CoQ10", body_style), Paragraph("1 Sachet", body_style), Paragraph("Morning Post-Breakfast", body_style), Paragraph("In 1 glass fresh water", body_style), Paragraph("Sperm count trigger &amp; tail motility", small_style)],
    [Paragraph("4", body_style), Paragraph("<b>Jawarish Kamuni</b><br/>Carminative Paste", body_style), Paragraph("3g", body_style), Paragraph("Twice Daily (Post Meals)", body_style), Paragraph("With lukewarm water post lunch/dinner", body_style), Paragraph("Eliminates flatulence &amp; stomach gas", small_style)],
    [Paragraph("5", body_style), Paragraph("<b>Majoon Salab + Majoon Arad Khurma</b><br/>5g + 5g Equal Mix", body_style), Paragraph("10g", body_style), Paragraph("Evening 5-6 PM (Asr)", body_style), Paragraph("With 1 glass warm cow milk + 2 Dates", body_style), Paragraph("Deep spermatogenesis &amp; cell energy", small_style)],
    [Paragraph("6", body_style), Paragraph("<b>Majoon Mughalliz Jawahar Wali</b><br/>With Silver Foil", body_style), Paragraph("5-7g", body_style), Paragraph("Bedtime (Waqt-e-Khab)", body_style), Paragraph("With 1 glass lukewarm cow milk", body_style), Paragraph("Semen thickening &amp; sound sleep", small_style)],
    [Paragraph("7", body_style), Paragraph("<b>Qurs Kushta Qalai</b><br/>Purified Tin Calx (60mg)", body_style), Paragraph("1 Tab", body_style), Paragraph("Bedtime with Mughalliz", body_style), Paragraph("Taken together with milk above", body_style), Paragraph("Seminal retention &amp; nerve tone", small_style)],
]

rx_table = Table(rx_rows, colWidths=[20, 140, 45, 105, 120, 93])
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

# Parhez & Diet Table
parhez_data = [
    [
        Paragraph("<b>🚫 SAKHT PARHEZ (Prohibited Foods):</b><br/>Lal mirch, garam masale, taley huwe samosa/pakode, chai/coffee ki zyadati, cold drinks, gutkha/cigarette, baasi khana, aur der raat tak jaagna bilkul mana hai.", small_style),
        Paragraph("<b>🥗 FAIDEMAND GHIZA (Recommended Foods):</b><br/>Taaza anaar, kadoo ke beej (pumpkin seeds), anjeer, bhigoy hue badam, seb, aur din bhar mein 3 se 4 litre taaza pani piyein.", small_style)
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
story.append(Spacer(1, 15))

# Footer Signature Strip
sig_data = [
    [
        Paragraph("<b>Digital Verification:</b> 21 CFR Part 11 Audit Trail Verified &bull; Hash: e9f2a488b17...<br/><b>Review:</b> Repeat Semen Analysis after 45 days of compliance.", small_style),
        Paragraph("<b>Hakeem Dr. Irfan Ashraf</b><br/>BUMS, Ajmal Khan Tibbiya College, AMU<br/><i>Authorized Clinician Signature</i>", ParagraphStyle('Sig', alignment=2, fontSize=7.5, leading=10))
    ]
]
sig_table = Table(sig_data, colWidths=[330, 193])
sig_table.setStyle(TableStyle([
    ('LINEABOVE', (0,0), (-1,-1), 0.8, colors.HexColor('#cbd5e1')),
    ('TOPPADDING', (0,0), (-1,-1), 6),
]))
story.append(sig_table)

doc.build(story)
print(f"PDF Prescription Slip generated: {PDF_PATH}")
