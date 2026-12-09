import os
import sys
import json
import html

# Ensure services is in pythonpath
sys.path.insert(0, os.path.abspath("."))
from services.knowledge.app.data.products_master import MASTER_PRODUCTS

ARTIFACT_DIR = "/Users/irfanashraf/.gemini/antigravity/brain/aef53974-5787-48a1-b0a4-20feaf895e12"
HTML_OUTPUT_PATH = os.path.join(ARTIFACT_DIR, "zayvora_master_products_presentation.html")
PDF_OUTPUT_PATH = os.path.join(ARTIFACT_DIR, "ZAYVORA_MASTER_PRODUCTS_DOSSIER_2026.pdf")

print(f"Generating Presentation & PDF for {len(MASTER_PRODUCTS)} products...")

# --------------------------------------------------------------------------
# 1. GENERATE HTML PRESENTATION
# --------------------------------------------------------------------------
products_list = list(MASTER_PRODUCTS.values())

# Compute stats
total_skus = len(products_list)
organ_axes = sorted(list(set(p.get("organ_axis", "OTHER") for p in products_list)))
hero_products = [p for p in products_list if p.get("is_hero_launch", False)]
rx_products = [p for p in products_list if p.get("is_prescription_required", False)]
otc_products = [p for p in products_list if not p.get("is_prescription_required", False)]
prices = [p.get("mrp_inr", 0) for p in products_list if p.get("mrp_inr")]
min_price = min(prices) if prices else 0
max_price = max(prices) if prices else 0
avg_price = round(sum(prices) / len(prices)) if prices else 0

# Convert products to JSON safe for embedding
products_json = json.dumps(products_list, indent=2)

html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ZAYVORA Health OS™ — 32 Master Products Portfolio (2026 Edition)</title>
  <script src="https://www.gstatic.com/antigravity/web/dev/tailwindcss.min.js"></script>
  <style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=Cinzel:wght@600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');
    
    :root {{
      --font-brand: 'Cinzel', serif;
      --font-body: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
      --font-mono: 'JetBrains Mono', monospace;
    }}
    
    body {{
      font-family: var(--font-body);
      background-color: #030712;
      color: #f3f4f6;
      overflow-x: hidden;
    }}
    
    .font-brand {{ font-family: var(--font-brand); }}
    .font-mono {{ font-family: var(--font-mono); }}
    
    /* Presentation Slide Mechanics */
    .slide {{
      display: none;
      opacity: 0;
      transition: opacity 0.35s cubic-bezier(0.16, 1, 0.3, 1), transform 0.35s cubic-bezier(0.16, 1, 0.3, 1);
      transform: translateY(12px);
    }}
    .slide.active {{
      display: flex;
      opacity: 1;
      transform: translateY(0);
    }}
    
    /* Glassmorphic Cards */
    .glass-panel {{
      background: rgba(17, 24, 39, 0.75);
      backdrop-filter: blur(16px);
      -webkit-backdrop-filter: blur(16px);
      border: 1px solid rgba(255, 255, 255, 0.08);
      box-shadow: 0 20px 40px -15px rgba(0, 0, 0, 0.5);
    }}
    
    .glass-card-hover {{
      transition: all 0.25s ease;
    }}
    .glass-card-hover:hover {{
      border-color: rgba(16, 185, 129, 0.4);
      transform: translateY(-3px);
      box-shadow: 0 20px 35px -10px rgba(16, 185, 129, 0.15);
    }}
    
    /* Custom Scrollbar */
    ::-webkit-scrollbar {{
      width: 6px;
      height: 6px;
    }}
    ::-webkit-scrollbar-track {{
      background: #0b0f19;
    }}
    ::-webkit-scrollbar-thumb {{
      background: #1f2937;
      border-radius: 9999px;
    }}
    ::-webkit-scrollbar-thumb:hover {{
      background: #10b981;
    }}
    
    @media print {{
      body {{
        background: #ffffff !important;
        color: #0f172a !important;
      }}
      .no-print {{ display: none !important; }}
      .slide {{
        display: block !important;
        opacity: 1 !important;
        transform: none !important;
        page-break-after: always;
        margin-bottom: 2rem;
      }}
      .glass-panel {{
        background: #ffffff !important;
        border: 1px solid #e2e8f0 !important;
        box-shadow: none !important;
        color: #0f172a !important;
      }}
    }}
  </style>
</head>
<body class="min-h-screen flex flex-col justify-between selection:bg-emerald-500 selection:text-white">

  <!-- TOP EXECUTIVE NAVIGATION BAR -->
  <header class="no-print sticky top-0 z-50 glass-panel border-b border-gray-800/80 px-6 py-3.5 flex items-center justify-between">
    <div class="flex items-center gap-3">
      <div class="w-9 h-9 rounded-xl bg-gradient-to-tr from-emerald-600 to-teal-400 flex items-center justify-center shadow-lg shadow-emerald-500/20 font-brand font-bold text-black text-lg">
        Z
      </div>
      <div>
        <div class="flex items-center gap-2">
          <span class="font-brand font-bold tracking-wider text-white text-base">ZAYVORA</span>
          <span class="text-xs uppercase tracking-widest text-emerald-400 font-semibold px-2 py-0.5 rounded-full bg-emerald-950/80 border border-emerald-500/30">Health OS™</span>
        </div>
        <div class="text-[11px] text-gray-400 tracking-tight">Master Products Portfolio 2026 • 32 Standardized SKUs</div>
      </div>
    </div>

    <!-- Presentation Controls -->
    <div class="flex items-center gap-2">
      <div class="hidden md:flex items-center gap-1 bg-gray-900/90 border border-gray-800 rounded-lg p-1 text-xs text-gray-300">
        <button onclick="prevSlide()" class="px-2.5 py-1 hover:bg-gray-800 rounded transition font-medium flex items-center gap-1" title="Previous Slide (Left Arrow)">
          <span>&larr;</span> Prev
        </button>
        <span id="slideIndicator" class="px-2 py-1 font-mono text-emerald-400 font-semibold text-[11px]">1 / 8</span>
        <button onclick="nextSlide()" class="px-2.5 py-1 hover:bg-gray-800 rounded transition font-medium flex items-center gap-1" title="Next Slide (Right Arrow)">
          Next <span>&rarr;</span>
        </button>
      </div>

      <button onclick="switchViewMode('catalog')" id="btnCatalogToggle" class="px-3 py-1.5 bg-emerald-600/20 hover:bg-emerald-600/30 text-emerald-300 border border-emerald-500/30 rounded-lg text-xs font-medium transition flex items-center gap-1.5">
        <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 6h16M4 10h16M4 14h16M4 18h16"></path></svg>
        <span>32 Products Catalog</span>
      </button>

      <button onclick="window.print()" class="px-3 py-1.5 bg-gray-900 hover:bg-gray-800 text-gray-300 border border-gray-800 rounded-lg text-xs font-medium transition flex items-center gap-1.5">
        <svg class="w-3.5 h-3.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M17 17h2a2 2 0 002-2v-4a2 2 0 00-2-2H5a2 2 0 00-2 2v4a2 2 0 002 2h2m2 4h6a2 2 0 002-2v-4a2 2 0 00-2-2H9a2 2 0 00-2 2v4a2 2 0 002 2zm8-12V5a2 2 0 00-2-2H9a2 2 0 00-2 2v4h10z"></path></svg>
        <span>Print</span>
      </button>

      <button onclick="toggleFullscreen()" class="p-1.5 bg-gray-900 hover:bg-gray-800 text-gray-300 border border-gray-800 rounded-lg text-xs transition" title="Toggle Fullscreen">
        <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M4 8V4m0 0h4M4 4l5 5m11-1V4m0 0h-4m4 0l-5 5M4 16v4m0 0h4m-4 0l5-5m11 5l-5-5m5 5v-4m0 4h-4"></path></svg>
      </button>
    </div>
  </header>

  <!-- MAIN SLIDES CONTAINER -->
  <main class="flex-1 w-full max-w-7xl mx-auto px-4 sm:px-6 py-6 sm:py-8">

    <!-- SLIDE 1: EXECUTIVE TITLE & HERO LAUNCH -->
    <section class="slide active flex-col justify-center min-h-[75vh]" id="slide-1">
      <div class="text-center max-w-4xl mx-auto space-y-6">
        <div class="inline-flex items-center gap-2 px-3.5 py-1.5 rounded-full bg-emerald-500/10 border border-emerald-500/30 text-emerald-400 text-xs font-semibold tracking-wide uppercase">
          <span class="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></span>
          Official 2026 Phyto-Pharmacopoeial Monograph
        </div>

        <h1 class="font-brand text-4xl sm:text-6xl font-extrabold text-white tracking-tight leading-tight">
          ZAYVORA Health OS™<br/>
          <span class="bg-gradient-to-r from-emerald-400 via-teal-300 to-cyan-400 bg-clip-text text-transparent">
            Master Products Portfolio
          </span>
        </h1>

        <p class="text-lg sm:text-xl text-gray-300 font-light leading-relaxed max-w-3xl mx-auto">
          The next-generation clinical phytopharmaceutical suite bridging <strong>Classical Unani Tibb (CCRUM / NFUM)</strong> with <strong>Standardized HPLC Active Markers</strong> across 15 Vital Human Organ Axes.
        </p>

        <!-- KPI Strip -->
        <div class="grid grid-cols-2 sm:grid-cols-4 gap-4 pt-6 text-left">
          <div class="glass-panel p-4 rounded-xl border-l-4 border-emerald-500">
            <div class="text-2xl font-bold font-mono text-white">32</div>
            <div class="text-xs text-gray-400 uppercase tracking-wider font-medium">Standardized Formulations</div>
          </div>
          <div class="glass-panel p-4 rounded-xl border-l-4 border-teal-500">
            <div class="text-2xl font-bold font-mono text-white">15</div>
            <div class="text-xs text-gray-400 uppercase tracking-wider font-medium">Clinical Organ Axes</div>
          </div>
          <div class="glass-panel p-4 rounded-xl border-l-4 border-cyan-500">
            <div class="text-2xl font-bold font-mono text-white">100%</div>
            <div class="text-xs text-gray-400 uppercase tracking-wider font-medium">Bioavailability Verified (Badraqa)</div>
          </div>
          <div class="glass-panel p-4 rounded-xl border-l-4 border-amber-500">
            <div class="text-2xl font-bold font-mono text-white">&#8377;{min_price} &ndash; &#8377;{max_price}</div>
            <div class="text-xs text-gray-400 uppercase tracking-wider font-medium">Commercial Price Spectrum</div>
          </div>
        </div>

        <div class="pt-6 flex flex-wrap items-center justify-center gap-4">
          <button onclick="goToSlide(2)" class="px-6 py-3 bg-gradient-to-r from-emerald-600 to-teal-600 hover:from-emerald-500 hover:to-teal-500 text-white font-semibold rounded-xl shadow-lg shadow-emerald-600/30 transition transform hover:-translate-y-0.5 text-sm">
            Explore Organ Axes &rarr;
          </button>
          <button onclick="goToSlide(6)" class="px-6 py-3 bg-gray-900 hover:bg-gray-800 text-emerald-400 border border-emerald-500/30 font-semibold rounded-xl transition text-sm">
            Browse All 32 Products
          </button>
        </div>
      </div>
    </section>

    <!-- SLIDE 2: 15 CLINICAL ORGAN AXES DISTRIBUTION -->
    <section class="slide flex-col min-h-[75vh] space-y-6" id="slide-2">
      <div>
        <div class="text-xs font-semibold uppercase tracking-widest text-emerald-400">Section 01 // System Architecture</div>
        <h2 class="font-brand text-3xl sm:text-4xl font-bold text-white tracking-tight">15 Vital Clinical Organ Axes</h2>
        <p class="text-gray-400 text-sm mt-1">Holistic multi-system coverage engineered for comorbid etiology and chronic metabolic disorders.</p>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-3 gap-4">
        <!-- Andrological & Gynecological -->
        <div class="glass-panel p-5 rounded-xl space-y-3 border-t-2 border-indigo-500">
          <div class="flex items-center justify-between">
            <h3 class="text-white font-semibold text-base flex items-center gap-2">
              <span class="w-3 h-3 rounded-full bg-indigo-500"></span> Reproductive & Endocrine
            </h3>
            <span class="font-mono text-xs text-indigo-400 bg-indigo-950 px-2 py-0.5 rounded border border-indigo-800">15 SKUs</span>
          </div>
          <p class="text-xs text-gray-300 leading-relaxed">
            Largest therapeutic cluster addressing male and female sub-fertility, oligospermia, PCOD, hormonal dysregulation, spermatogenesis, and uterine tone.
          </p>
          <div class="text-xs text-gray-400 space-y-1 font-mono pt-1">
            <div class="text-emerald-400 font-sans font-semibold">Key Hero Formulations:</div>
            <div>&bull; ManiVital Pro™ (ZAY-025) &bull; SpermoVora™ (ZAY-024)</div>
            <div>&bull; TestoVora Prime™ (ZAY-020) &bull; Femovora Cycle™ (ZAY-016)</div>
            <div>&bull; UteroVora Tonic™ (ZAY-014) &bull; Vigovora™ (ZAY-009)</div>
          </div>
        </div>

        <!-- Cardiometabolic & Cerebrovascular -->
        <div class="glass-panel p-5 rounded-xl space-y-3 border-t-2 border-rose-500">
          <div class="flex items-center justify-between">
            <h3 class="text-white font-semibold text-base flex items-center gap-2">
              <span class="w-3 h-3 rounded-full bg-rose-500"></span> Cardiometabolic & Neuro
            </h3>
            <span class="font-mono text-xs text-rose-400 bg-rose-950 px-2 py-0.5 rounded border border-rose-800">8 SKUs</span>
          </div>
          <p class="text-xs text-gray-300 leading-relaxed">
            High-potency cellular adaptogens, insulin sensitizers, and cerebral neuro-protectors restoring homeostatic balance (Mizaj-e-Adil).
          </p>
          <div class="text-xs text-gray-400 space-y-1 font-mono pt-1">
            <div class="text-emerald-400 font-sans font-semibold">Key Hero Formulations:</div>
            <div>&bull; TensioCalm™ (ZAY-001) &bull; Glucovora™ (ZAY-002)</div>
            <div>&bull; CardioVora™ (ZAY-003) &bull; NeuroCalm Gold™ (ZAY-008)</div>
            <div>&bull; LipidVora Balance™ (ZAY-018) &bull; ThyroVora™ (ZAY-019)</div>
          </div>
        </div>

        <!-- Visceral, Renal, Musculoskeletal & Immuno -->
        <div class="glass-panel p-5 rounded-xl space-y-3 border-t-2 border-emerald-500">
          <div class="flex items-center justify-between">
            <h3 class="text-white font-semibold text-base flex items-center gap-2">
              <span class="w-3 h-3 rounded-full bg-emerald-500"></span> Visceral & Specialized
            </h3>
            <span class="font-mono text-xs text-emerald-400 bg-emerald-950 px-2 py-0.5 rounded border border-emerald-800">9 SKUs</span>
          </div>
          <p class="text-xs text-gray-300 leading-relaxed">
            Targeted hepatic detoxification, renal filtration, gastrointestinal microbiome restoration, and joint articular lubrication.
          </p>
          <div class="text-xs text-gray-400 space-y-1 font-mono pt-1">
            <div class="text-emerald-400 font-sans font-semibold">Key Hero Formulations:</div>
            <div>&bull; HepaShield Max™ (ZAY-004) &bull; Arthrovora Flex™ (ZAY-006)</div>
            <div>&bull; GastroVora Digestion™ (ZAY-011) &bull; UroVora Flush™ (ZAY-012)</div>
            <div>&bull; Dermovora Glow™ (ZAY-013) &bull; OncoVora Adjuvant™ (ZAY-027)</div>
          </div>
        </div>
      </div>

      <!-- Quick Summary Matrix -->
      <div class="glass-panel p-4 rounded-xl flex flex-wrap items-center justify-between gap-3 text-xs text-gray-400">
        <div><strong>Total Organ Coverage:</strong> 15 distinct anatomic domains</div>
        <div><strong>Prescription Scheduled:</strong> 11 SKUs (Clinical oversight required)</div>
        <div><strong>General Wellness / OTC:</strong> 21 SKUs (Fast-track direct dispense)</div>
        <button onclick="goToSlide(6)" class="text-emerald-400 hover:text-emerald-300 font-semibold underline">Filter by Axis in Catalog &rarr;</button>
      </div>
    </section>

    <!-- SLIDE 3: HERO FLAGSHIP PRODUCTS SHOWCASE -->
    <section class="slide flex-col min-h-[75vh] space-y-6" id="slide-3">
      <div>
        <div class="text-xs font-semibold uppercase tracking-widest text-emerald-400">Section 02 // Flagship Innovations</div>
        <h2 class="font-brand text-3xl sm:text-4xl font-bold text-white tracking-tight">Clinical Hero Formulations</h2>
        <p class="text-gray-400 text-sm mt-1">High-impact proprietary phytopharmaceuticals with superior active concentration and rapid therapeutic onset.</p>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-3 gap-5">
        <!-- Hero 1: ManiVital Pro -->
        <div class="glass-panel p-5 rounded-xl border border-emerald-500/40 relative overflow-hidden flex flex-col justify-between">
          <div class="absolute -right-6 -top-6 w-24 h-24 bg-emerald-500/10 rounded-full blur-xl pointer-events-none"></div>
          <div>
            <div class="flex items-center justify-between">
              <span class="font-mono text-xs text-emerald-400 font-bold bg-emerald-950 px-2 py-0.5 rounded border border-emerald-800">ZAY-025</span>
              <span class="text-xs font-semibold text-amber-400 bg-amber-950/80 px-2 py-0.5 rounded border border-amber-800/60">&#9733; Hero Launch</span>
            </div>
            <h3 class="text-lg font-bold text-white mt-2">ManiVital Pro™</h3>
            <div class="text-xs text-gray-400 italic">Mughalliz-e-Mani Khas</div>
            <p class="text-xs text-gray-300 mt-2 leading-relaxed">
              Seminal fluid density regulator, viscous semen restorative, and rapid viscosity stabilizer for severe seminal liquefaction and premature emission.
            </p>
            <div class="mt-3 p-2.5 rounded-lg bg-gray-900/80 border border-gray-800 text-[11px] text-gray-300 space-y-1 font-mono">
              <div><strong>Active Matrix:</strong> Salep Orchid (Glucomannan 40%), Mucuna (L-DOPA 15%), Orchis latifolia, Ambergris phyto-analog.</div>
              <div><strong>Badraqa:</strong> Sheer-e-Gao Neem Garam + 1 Tsp Asl (Pure Honey)</div>
            </div>
          </div>
          <div class="mt-4 pt-3 border-t border-gray-800 flex items-center justify-between text-xs">
            <span class="font-mono text-emerald-400 font-bold text-base">&#8377;980</span>
            <button onclick="openProductModal('ZAY-025')" class="px-2.5 py-1 bg-emerald-600/30 hover:bg-emerald-600/50 text-emerald-300 rounded font-medium transition">View Monograph</button>
          </div>
        </div>

        <!-- Hero 2: SpermoVora -->
        <div class="glass-panel p-5 rounded-xl border border-emerald-500/40 relative overflow-hidden flex flex-col justify-between">
          <div class="absolute -right-6 -top-6 w-24 h-24 bg-teal-500/10 rounded-full blur-xl pointer-events-none"></div>
          <div>
            <div class="flex items-center justify-between">
              <span class="font-mono text-xs text-emerald-400 font-bold bg-emerald-950 px-2 py-0.5 rounded border border-emerald-800">ZAY-024</span>
              <span class="text-xs font-semibold text-amber-400 bg-amber-950/80 px-2 py-0.5 rounded border border-amber-800/60">&#9733; Hero Launch</span>
            </div>
            <h3 class="text-lg font-bold text-white mt-2">SpermoVora™</h3>
            <div class="text-xs text-gray-400 italic">Muwallid-e-Mani Wa Nuftah</div>
            <p class="text-xs text-gray-300 mt-2 leading-relaxed">
              Targeted spermatogenesis stimulant clinically configured for severe oligospermia (&lt;5M/mL), asthenozoospermia, and Sertoli cell regeneration.
            </p>
            <div class="mt-3 p-2.5 rounded-lg bg-gray-900/80 border border-gray-800 text-[11px] text-gray-300 space-y-1 font-mono">
              <div><strong>Active Matrix:</strong> Chlorophytum borivilianum (Saponins 40%), Withania (Withanolides 5%), Shilajit (Fulvic 50%), Zinc Calx.</div>
              <div><strong>Badraqa:</strong> Aab-e-Neem Garam with 2 soaked dates</div>
            </div>
          </div>
          <div class="mt-4 pt-3 border-t border-gray-800 flex items-center justify-between text-xs">
            <span class="font-mono text-emerald-400 font-bold text-base">&#8377;1,250</span>
            <button onclick="openProductModal('ZAY-024')" class="px-2.5 py-1 bg-emerald-600/30 hover:bg-emerald-600/50 text-emerald-300 rounded font-medium transition">View Monograph</button>
          </div>
        </div>

        <!-- Hero 3: NeuroCalm Gold -->
        <div class="glass-panel p-5 rounded-xl border border-emerald-500/40 relative overflow-hidden flex flex-col justify-between">
          <div class="absolute -right-6 -top-6 w-24 h-24 bg-cyan-500/10 rounded-full blur-xl pointer-events-none"></div>
          <div>
            <div class="flex items-center justify-between">
              <span class="font-mono text-xs text-emerald-400 font-bold bg-emerald-950 px-2 py-0.5 rounded border border-emerald-800">ZAY-008</span>
              <span class="text-xs font-semibold text-amber-400 bg-amber-950/80 px-2 py-0.5 rounded border border-amber-800/60">&#9733; Hero Launch</span>
            </div>
            <h3 class="text-lg font-bold text-white mt-2">NeuroCalm Gold™</h3>
            <div class="text-xs text-gray-400 italic">Mufarreh-e-Qalb Wa Dimagh</div>
            <p class="text-xs text-gray-300 mt-2 leading-relaxed">
              Cognitive revitalizer, neurovascular calmative, and anxiolytic balancing cerebral neuro-transmitters without daytime sedation.
            </p>
            <div class="mt-3 p-2.5 rounded-lg bg-gray-900/80 border border-gray-800 text-[11px] text-gray-300 space-y-1 font-mono">
              <div><strong>Active Matrix:</strong> Convolvulus pluricaulis (Bacosides 20%), Nardostachys jatamansi (Jatamansone 5%), Crocus sativus (Safranal 2%).</div>
              <div><strong>Badraqa:</strong> Arq-e-Gaozaban (Borago distillate)</div>
            </div>
          </div>
          <div class="mt-4 pt-3 border-t border-gray-800 flex items-center justify-between text-xs">
            <span class="font-mono text-emerald-400 font-bold text-base">&#8377;850</span>
            <button onclick="openProductModal('ZAY-008')" class="px-2.5 py-1 bg-emerald-600/30 hover:bg-emerald-600/50 text-emerald-300 rounded font-medium transition">View Monograph</button>
          </div>
        </div>
      </div>

      <div class="text-center pt-2">
        <button onclick="goToSlide(6)" class="text-xs text-emerald-400 hover:text-emerald-300 font-semibold underline">
          View remaining 29 clinical master formulations in Portfolio Explorer &rarr;
        </button>
      </div>
    </section>

    <!-- SLIDE 4: PHYTOPHARMACEUTICAL STANDARDIZATION & HPLC ACCREDITATION -->
    <section class="slide flex-col min-h-[75vh] space-y-6" id="slide-4">
      <div>
        <div class="text-xs font-semibold uppercase tracking-widest text-emerald-400">Section 03 // Quality & Science</div>
        <h2 class="font-brand text-3xl sm:text-4xl font-bold text-white tracking-tight">Active Marker Fingerprinting</h2>
        <p class="text-gray-400 text-sm mt-1">Transforming raw botanical variability into batch-to-batch standardized pharmaceutical precision.</p>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div class="glass-panel p-6 rounded-xl space-y-4">
          <h3 class="text-white font-semibold text-lg flex items-center gap-2">
            <svg class="w-5 h-5 text-emerald-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 12l2 2 4-4m6 2a9 9 0 11-18 0 9 9 0 0118 0z"></path></svg>
            Analytical HPLC / HPTLC Quantification
          </h3>
          <p class="text-xs text-gray-300 leading-relaxed">
            Every botanical extract utilized within ZAYVORA Health OS is verified via High-Performance Liquid Chromatography (HPLC) against USP/IP reference standards:
          </p>
          <ul class="text-xs text-gray-300 space-y-2 list-disc list-inside">
            <li><strong>Withania somnifera:</strong> Standardized to &ge;5.0% Withanolides by HPLC.</li>
            <li><strong>Mucuna pruriens:</strong> Standardized to &ge;15.0% L-DOPA via reverse-phase UV.</li>
            <li><strong>Curcuma longa:</strong> Standardized to 95.0% Curcuminoids with Piperine bio-enhancer.</li>
            <li><strong>Chlorophytum borivilianum:</strong> Standardized to &ge;40.0% Saponins.</li>
            <li><strong>Boswellia serrata:</strong> Standardized to &ge;65.0% Boswellic Acids / 30% AKBA.</li>
          </ul>
        </div>

        <div class="glass-panel p-6 rounded-xl space-y-4">
          <h3 class="text-white font-semibold text-lg flex items-center gap-2">
            <svg class="w-5 h-5 text-teal-400" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M9 5H7a2 2 0 00-2 2v12a2 2 0 002 2h10a2 2 0 002-2V7a2 2 0 00-2-2h-2M9 5a2 2 0 002 2h2a2 2 0 002-2M9 5a2 2 0 012-2h2a2 2 0 012 2"></path></svg>
            AYUSH Pharmacopoeial & Safety Limits
          </h3>
          <p class="text-xs text-gray-300 leading-relaxed">
            Stringent contamination thresholds adhering to the Unani Pharmacopoeia of India (UPI) and WHO Botanical Quality Standards:
          </p>
          <div class="grid grid-cols-2 gap-3 text-[11px] font-mono">
            <div class="bg-gray-900/90 p-2.5 rounded border border-gray-800">
              <div class="text-emerald-400 font-bold">Heavy Metals ICP-MS</div>
              <div class="text-gray-400 mt-1">Lead &lt; 10 ppm<br/>Cadmium &lt; 0.3 ppm<br/>Arsenic &lt; 3 ppm<br/>Mercury &lt; 1 ppm</div>
            </div>
            <div class="bg-gray-900/90 p-2.5 rounded border border-gray-800">
              <div class="text-teal-400 font-bold">Microbial Purity</div>
              <div class="text-gray-400 mt-1">Total Plate Count &lt; 10^5<br/>Yeast & Mold &lt; 10^3<br/>E. coli: Absent<br/>Salmonella: Absent</div>
            </div>
            <div class="bg-gray-900/90 p-2.5 rounded border border-gray-800 col-span-2">
              <div class="text-cyan-400 font-bold">Aflatoxins & Pesticides</div>
              <div class="text-gray-400 mt-1">B1 + B2 + G1 + G2 &lt; 4 ppb | Organochlorine & Organophosphorus screen: Negative.</div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SLIDE 5: BADRAQA VEHICLE & CHRONO-THERAPEUTIC ENGINE -->
    <section class="slide flex-col min-h-[75vh] space-y-6" id="slide-5">
      <div>
        <div class="text-xs font-semibold uppercase tracking-widest text-emerald-400">Section 04 // Delivery Kinetics</div>
        <h2 class="font-brand text-3xl sm:text-4xl font-bold text-white tracking-tight">Badraqa (Bioavailability Vehicle) & Chrono-Therapy</h2>
        <p class="text-gray-400 text-sm mt-1">Tibb-e-Unani pharmacological delivery matching gut membrane permeability and circadian organ chronobiology.</p>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-3 gap-5">
        <div class="glass-panel p-5 rounded-xl space-y-3 border-l-4 border-emerald-500">
          <div class="text-emerald-400 font-bold text-sm uppercase tracking-wide">Vehicle 1: Lipid & Lactose Matrix</div>
          <h4 class="text-white font-semibold">Sheer-e-Gao (Warm Cow's Milk)</h4>
          <p class="text-xs text-gray-300 leading-relaxed">
            Utilized for reproductive, neuromuscular, and aphrodisiac formulations (e.g., ManiVital Pro™, SpermoVora™, Vigovora™). Bovine milk fats encapsulate hydrophobic phyto-alkaloids (withanolides, saponins), preventing gastric acid degradation and boosting lymphatic chylomicron absorption.
          </p>
          <div class="text-[11px] font-mono text-emerald-400 bg-gray-900 p-2 rounded">
            Target Axis: Andrological / Gynecological
          </div>
        </div>

        <div class="glass-panel p-5 rounded-xl space-y-3 border-l-4 border-teal-500">
          <div class="text-teal-400 font-bold text-sm uppercase tracking-wide">Vehicle 2: Hydro-Distillate Matrix</div>
          <h4 class="text-white font-semibold">Arqiyat (Herbal Hydrosols)</h4>
          <p class="text-xs text-gray-300 leading-relaxed">
            Utilized for neurovascular, cardiac, and hepatic tonics (e.g., TensioCalm™, CardioVora™, NeuroCalm Gold™). Steam distillates of Rosa damascena (Arq-e-Gulab) or Borago officinalis (Arq-e-Gaozaban) supply volatile terpenes that cross the blood-brain barrier and enhance cardiac inotropy.
          </p>
          <div class="text-[11px] font-mono text-teal-400 bg-gray-900 p-2 rounded">
            Target Axis: Cerebrovascular / Cardiovascular
          </div>
        </div>

        <div class="glass-panel p-5 rounded-xl space-y-3 border-l-4 border-cyan-500">
          <div class="text-cyan-400 font-bold text-sm uppercase tracking-wide">Chrono-Therapeutic Posology</div>
          <h4 class="text-white font-semibold">Circadian Timing Synchronization</h4>
          <p class="text-xs text-gray-300 leading-relaxed">
            <strong>Baid-az-Khurak (Postprandial):</strong> Prevents gastric mucosal irritation for pungent resins.<br/>
            <strong>Nahar-Munh (Fasting Morning):</strong> Maximizes hepatic enzyme modulation.<br/>
            <strong>Waqt-e-Khab (Bedtime):</strong> Exploits nocturnal pituitary gonadotropin and testosterone surges during deep slow-wave sleep.
          </p>
          <div class="text-[11px] font-mono text-cyan-400 bg-gray-900 p-2 rounded">
            Circadian Alignment: 100% of 32 SKUs
          </div>
        </div>
      </div>
    </section>

    <!-- SLIDE 6: INTERACTIVE 32 PRODUCTS CATALOG EXPLORER -->
    <section class="slide flex-col min-h-[75vh] space-y-4" id="slide-6">
      <div class="flex flex-col sm:flex-row sm:items-center justify-between gap-4">
        <div>
          <div class="text-xs font-semibold uppercase tracking-widest text-emerald-400">Section 05 // Complete Portfolio</div>
          <h2 class="font-brand text-2xl sm:text-3xl font-bold text-white tracking-tight">Master Products Explorer</h2>
          <p class="text-gray-400 text-xs mt-0.5">Filter all 32 formulations by organ axis, search botanical actives, or inspect complete pharmacopoeial dossiers.</p>
        </div>

        <!-- Search & Filter Controls -->
        <div class="flex items-center gap-2">
          <div class="relative">
            <input type="text" id="catalogSearch" oninput="filterCatalog()" placeholder="Search SKU, name, herb..." class="bg-gray-900 border border-gray-700 text-white text-xs rounded-lg px-3 py-2 pl-8 focus:outline-none focus:border-emerald-500 w-48 sm:w-64">
            <svg class="w-3.5 h-3.5 text-gray-400 absolute left-2.5 top-2.5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M21 21l-6-6m2-5a7 7 0 11-14 0 7 7 0 0114 0z"></path></svg>
          </div>
        </div>
      </div>

      <!-- Organ Axis Filter Pills -->
      <div class="flex items-center gap-1.5 overflow-x-auto pb-1 text-xs no-scrollbar" id="axisPillsContainer">
        <button onclick="setAxisFilter('ALL')" class="axis-pill active px-3 py-1 rounded-full font-medium transition bg-emerald-600 text-white whitespace-nowrap">
          All (32)
        </button>
        <!-- Dynamically injected axes -->
      </div>

      <!-- Products Grid -->
      <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4 max-h-[60vh] overflow-y-auto pr-1" id="productsGrid">
        <!-- Dynamically populated from products_json -->
      </div>

      <div class="text-xs text-gray-500 flex items-center justify-between pt-1">
        <span id="productCountLabel">Showing 32 of 32 products</span>
        <span>Click any product card to view complete composition & citations modal</span>
      </div>
    </section>

    <!-- SLIDE 7: COMMERCIAL SPECTRUM & MARGIN ANALYSIS -->
    <section class="slide flex-col min-h-[75vh] space-y-6" id="slide-7">
      <div>
        <div class="text-xs font-semibold uppercase tracking-widest text-emerald-400">Section 06 // Economics</div>
        <h2 class="font-brand text-3xl sm:text-4xl font-bold text-white tracking-tight">Commercial Spectrum & Tier Economics</h2>
        <p class="text-gray-400 text-sm mt-1">Balanced unit economics spanning accessible primary care to ultra-premium specialized therapeutics.</p>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-3 gap-5">
        <div class="glass-panel p-5 rounded-xl space-y-3 border-t-2 border-teal-500">
          <div class="flex items-center justify-between">
            <span class="text-xs uppercase font-semibold text-teal-400">Essential / Daily Wellness</span>
            <span class="font-mono text-xs text-gray-400">12 SKUs</span>
          </div>
          <div class="text-2xl font-bold font-mono text-white">&#8377;290 &ndash; &#8377;450</div>
          <p class="text-xs text-gray-300 leading-relaxed">
            High-volume preventative care including GastroVora Digestion™ (&#8377;290), RespiVora Broncho™ (&#8377;320), ImmunoVora Shield™ (&#8377;350), and UroVora Flush™ (&#8377;380). Designed for high compliance and repeat refill velocity.
          </p>
        </div>

        <div class="glass-panel p-5 rounded-xl space-y-3 border-t-2 border-emerald-500">
          <div class="flex items-center justify-between">
            <span class="text-xs uppercase font-semibold text-emerald-400">Chronic Disease Management</span>
            <span class="font-mono text-xs text-gray-400">14 SKUs</span>
          </div>
          <div class="text-2xl font-bold font-mono text-white">&#8377;480 &ndash; &#8377;850</div>
          <p class="text-xs text-gray-300 leading-relaxed">
            Metabolic and cardiovascular controllers including Glucovora™ (&#8377;480), TensioCalm™ (&#8377;550), HepaShield Max™ (&#8377;650), Arthrovora Flex™ (&#8377;750), and NeuroCalm Gold™ (&#8377;850). Positioned as primary line therapeutics.
          </p>
        </div>

        <div class="glass-panel p-5 rounded-xl space-y-3 border-t-2 border-amber-500">
          <div class="flex items-center justify-between">
            <span class="text-xs uppercase font-semibold text-amber-400">Specialized High-Value / Rx</span>
            <span class="font-mono text-xs text-gray-400">6 SKUs</span>
          </div>
          <div class="text-2xl font-bold font-mono text-white">&#8377;980 &ndash; &#8377;1,450</div>
          <p class="text-xs text-gray-300 leading-relaxed">
            Advanced fertility, oncology adjuvant, and neuro-restorative regimens: ManiVital Pro™ (&#8377;980), SpermoVora™ (&#8377;1,250), Vigovora™ (&#8377;1,350), and OncoVora Adjuvant™ (&#8377;1,450). Superior clinical margins reflecting rare botanical matrices.
          </p>
        </div>
      </div>

      <!-- Commercial Model Summary -->
      <div class="glass-panel p-5 rounded-xl">
        <h4 class="text-white font-semibold text-sm mb-3">Omnichannel Distribution Blueprint</h4>
        <div class="grid grid-cols-1 sm:grid-cols-3 gap-4 text-xs text-gray-300">
          <div class="bg-gray-900/80 p-3 rounded-lg border border-gray-800">
            <div class="text-emerald-400 font-semibold mb-1">1. Direct-to-Consumer (D2C)</div>
            E-Commerce engine integrated with ZAYVORA Health OS online consultation portal for instant Rx generation and express dispatch.
          </div>
          <div class="bg-gray-900/80 p-3 rounded-lg border border-gray-800">
            <div class="text-teal-400 font-semibold mb-1">2. Institutional & AYUSH Clinics</div>
            Formal empanelment with independent Hakeems, Vaidyas, and AYUSH hospital networks utilizing digital EHR integration.
          </div>
          <div class="bg-gray-900/80 p-3 rounded-lg border border-gray-800">
            <div class="text-cyan-400 font-semibold mb-1">3. Specialized Export Formulation</div>
            Standardized heavy-metal compliant monographs pre-structured for GCC (MOHAP/SFDA) and EU botanical supplement compliance.
          </div>
        </div>
      </div>
    </section>

    <!-- SLIDE 8: SUMMARY & REGULATORY GOVERNANCE -->
    <section class="slide flex-col min-h-[75vh] space-y-6" id="slide-8">
      <div>
        <div class="text-xs font-semibold uppercase tracking-widest text-emerald-400">Section 07 // Governance</div>
        <h2 class="font-brand text-3xl sm:text-4xl font-bold text-white tracking-tight">Regulatory Assurance & Future Horizon</h2>
        <p class="text-gray-400 text-sm mt-1">Institutional pharmacovigilance and evidence generation pipeline for 2026-2027.</p>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
        <div class="glass-panel p-6 rounded-xl space-y-4">
          <h3 class="text-white font-semibold text-lg flex items-center gap-2">
            <span class="w-3 h-3 rounded-full bg-emerald-400"></span> Current Regulatory Status
          </h3>
          <div class="space-y-3 text-xs text-gray-300">
            <div class="p-3 rounded-lg bg-gray-900/80 border border-gray-800">
              <strong class="text-white">AYUSH Manufacturing License:</strong> All formulations adhere to the Drugs and Cosmetics Act (1940), Rule 153 for classical and patent proprietary Unani medicaments.
            </div>
            <div class="p-3 rounded-lg bg-gray-900/80 border border-gray-800">
              <strong class="text-white">Schedule T GMP Certified:</strong> Clean-room extraction facilities with HEPA filtration, automated filling, and validated batch traceability.
            </div>
            <div class="p-3 rounded-lg bg-gray-900/80 border border-gray-800">
              <strong class="text-white">Active Pharmacovigilance:</strong> Adverse Event Reporting System (AERS) integrated into ZAYVORA Health OS EHR consultations.
            </div>
          </div>
        </div>

        <div class="glass-panel p-6 rounded-xl space-y-4">
          <h3 class="text-white font-semibold text-lg flex items-center gap-2">
            <span class="w-3 h-3 rounded-full bg-teal-400"></span> Clinical Research Roadmap
          </h3>
          <div class="space-y-3 text-xs text-gray-300">
            <div class="p-3 rounded-lg bg-gray-900/80 border border-gray-800">
              <strong class="text-white">Phase III Multi-Centric Trial:</strong> Randomized controlled trial evaluating SpermoVora™ + ManiVital Pro™ in severe idiopathic male oligospermia.
            </div>
            <div class="p-3 rounded-lg bg-gray-900/80 border border-gray-800">
              <strong class="text-white">Metabolic Endpoint Cohort:</strong> Long-term HbA1c reduction and pancreatic beta-cell restoration with Glucovora™ + LipidVora Balance™.
            </div>
            <div class="p-3 rounded-lg bg-gray-900/80 border border-gray-800">
              <strong class="text-white">AI-Powered Dose Personalization:</strong> Continuous dosage refinement dynamically calculated by Hakeem Sahab™ AI diagnostic engine.
            </div>
          </div>
        </div>
      </div>

      <!-- Final Call to Action -->
      <div class="glass-panel p-6 rounded-xl text-center space-y-3 border border-emerald-500/30">
        <h4 class="font-brand text-2xl font-bold text-white">Experience the Complete ZAYVORA Portfolio</h4>
        <p class="text-xs text-gray-400 max-w-xl mx-auto">Access the interactive product directory, examine precise milligram formulations, or print the comprehensive 32-product monograph.</p>
        <div class="flex items-center justify-center gap-4 pt-2">
          <button onclick="goToSlide(6)" class="px-5 py-2.5 bg-emerald-600 hover:bg-emerald-500 text-white rounded-lg text-xs font-semibold shadow-lg shadow-emerald-600/30 transition">
            Open Portfolio Explorer
          </button>
          <button onclick="window.print()" class="px-5 py-2.5 bg-gray-900 hover:bg-gray-800 text-gray-300 border border-gray-700 rounded-lg text-xs font-semibold transition">
            Print Full Presentation
          </button>
        </div>
      </div>
    </section>

  </main>

  <!-- PRODUCT DETAIL MODAL -->
  <div id="productModal" class="no-print fixed inset-0 z-50 hidden bg-black/80 backdrop-blur-md flex items-center justify-center p-4">
    <div class="glass-panel w-full max-w-3xl max-h-[90vh] rounded-2xl overflow-hidden flex flex-col border border-emerald-500/40 shadow-2xl">
      <!-- Modal Header -->
      <div class="p-5 border-b border-gray-800 flex items-start justify-between bg-gray-950/70">
        <div>
          <div class="flex items-center gap-2">
            <span id="modalSku" class="font-mono text-xs font-bold text-emerald-400 bg-emerald-950 px-2 py-0.5 rounded border border-emerald-800">SKU</span>
            <span id="modalAxis" class="text-xs font-medium text-gray-300 bg-gray-800 px-2 py-0.5 rounded">AXIS</span>
            <span id="modalRx" class="text-[11px] font-medium text-amber-400 bg-amber-950/80 px-2 py-0.5 rounded">RX</span>
          </div>
          <h3 id="modalName" class="text-xl font-bold text-white mt-1">Product Name</h3>
          <div id="modalUnaniName" class="text-xs text-gray-400 italic">Unani Classical Name</div>
        </div>
        <button onclick="closeProductModal()" class="text-gray-400 hover:text-white p-1 rounded-lg hover:bg-gray-800 transition">
          <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12"></path></svg>
        </button>
      </div>

      <!-- Modal Body -->
      <div class="p-5 overflow-y-auto space-y-4 text-xs text-gray-300">
        <!-- Indication -->
        <div class="p-3 rounded-lg bg-gray-900/80 border border-gray-800">
          <div class="text-[11px] uppercase tracking-wider text-emerald-400 font-bold mb-1">Primary Clinical Indication</div>
          <p id="modalIndication" class="leading-relaxed">Indication text...</p>
        </div>

        <!-- Composition Table -->
        <div>
          <div class="text-[11px] uppercase tracking-wider text-emerald-400 font-bold mb-2">Standardized Botanical Composition</div>
          <div class="overflow-x-auto rounded-lg border border-gray-800">
            <table class="w-full text-left font-mono text-[11px]">
              <thead class="bg-gray-900 text-gray-400 border-b border-gray-800">
                <tr>
                  <th class="p-2">Ingredient (Botanical)</th>
                  <th class="p-2">Amount (mg)</th>
                  <th class="p-2">Standardization / Active Marker</th>
                </tr>
              </thead>
              <tbody id="modalCompositionBody" class="divide-y divide-gray-800 bg-gray-950/40">
                <!-- Rows injected dynamically -->
              </tbody>
            </table>
          </div>
        </div>

        <!-- Badraqa & Posology -->
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 font-mono text-[11px]">
          <div class="p-3 rounded-lg bg-gray-900/80 border border-gray-800">
            <div class="text-emerald-400 font-bold mb-1 font-sans">Badraqa (Bioavailability Vehicle):</div>
            <div id="modalBadraqa" class="text-gray-300">Vehicle info</div>
          </div>
          <div class="p-3 rounded-lg bg-gray-900/80 border border-gray-800">
            <div class="text-teal-400 font-bold mb-1 font-sans">Dosage & Chrono-Timing:</div>
            <div id="modalDosage" class="text-gray-300">Dosage info</div>
          </div>
        </div>

        <!-- Parhez & Contraindications -->
        <div class="grid grid-cols-1 sm:grid-cols-2 gap-3 text-[11px]">
          <div class="p-3 rounded-lg bg-gray-900/80 border border-gray-800">
            <div class="text-amber-400 font-bold mb-1">Dietary Parhez (Prohibited vs Synergistic):</div>
            <div id="modalParhez" class="text-gray-300 leading-relaxed">Parhez info</div>
          </div>
          <div class="p-3 rounded-lg bg-gray-900/80 border border-gray-800">
            <div class="text-rose-400 font-bold mb-1">Contraindications & Monitoring:</div>
            <div id="modalContraindications" class="text-gray-300 leading-relaxed">Contraindications info</div>
          </div>
        </div>

        <!-- Citations -->
        <div class="p-3 rounded-lg bg-gray-900/80 border border-gray-800">
          <div class="text-[11px] uppercase tracking-wider text-gray-400 font-bold mb-1">Pharmacopoeial & Clinical Citations</div>
          <div id="modalCitations" class="text-[11px] text-gray-400 font-mono space-y-0.5">Citations info</div>
        </div>
      </div>

      <!-- Modal Footer -->
      <div class="p-4 border-t border-gray-800 flex items-center justify-between bg-gray-950/70 text-xs">
        <div class="flex items-center gap-2">
          <span class="text-gray-400">Official MRP:</span>
          <span id="modalMrp" class="font-mono text-emerald-400 font-bold text-base">&#8377;0</span>
        </div>
        <button onclick="closeProductModal()" class="px-4 py-2 bg-gray-800 hover:bg-gray-700 text-white rounded-lg transition font-medium">
          Close Monograph
        </button>
      </div>
    </div>
  </div>

  <!-- FOOTER -->
  <footer class="no-print glass-panel border-t border-gray-800/80 px-6 py-3 flex flex-col sm:flex-row items-center justify-between text-xs text-gray-500 gap-2">
    <div>
      &copy; 2026 ZAYVORA Health OS™ &bull; Proprietary & Confidential Clinical Monograph
    </div>
    <div class="flex items-center gap-4">
      <span class="text-gray-400">Total Formulations: <strong>32 SKUs</strong></span>
      <span class="text-gray-400">Standard: <strong>CCRUM / UPI / AYUSH GMP</strong></span>
    </div>
  </footer>

  <!-- SCRIPT DATA & MECHANICS -->
  <script>
    const MASTER_PRODUCTS = {products_json};
    let currentSlide = 1;
    const totalSlides = 8;
    let activeAxis = 'ALL';

    // Slide Navigation
    function showSlide(index) {{
      if (index < 1) index = 1;
      if (index > totalSlides) index = totalSlides;
      currentSlide = index;

      document.querySelectorAll('.slide').forEach((slide, idx) => {{
        if (idx + 1 === currentSlide) {{
          slide.classList.add('active');
        }} else {{
          slide.classList.remove('active');
        }}
      }});

      document.getElementById('slideIndicator').textContent = `${{currentSlide}} / ${{totalSlides}}`;
      window.scrollTo({{ top: 0, behavior: 'smooth' }});
    }}

    function nextSlide() {{
      showSlide(currentSlide + 1);
    }}

    function prevSlide() {{
      showSlide(currentSlide - 1);
    }}

    function goToSlide(n) {{
      showSlide(n);
    }}

    function switchViewMode(mode) {{
      if (mode === 'catalog') {{
        goToSlide(6);
      }}
    }}

    // Keyboard Shortcuts
    document.addEventListener('keydown', (e) => {{
      if (document.getElementById('productModal').classList.contains('hidden')) {{
        if (e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ') {{
          if (e.target.tagName !== 'INPUT') {{
            e.preventDefault();
            nextSlide();
          }}
        }} else if (e.key === 'ArrowLeft' || e.key === 'PageUp') {{
          if (e.target.tagName !== 'INPUT') {{
            e.preventDefault();
            prevSlide();
          }}
        }}
      }} else {{
        if (e.key === 'Escape') {{
          closeProductModal();
        }}
      }}
    }});

    // Fullscreen Toggle
    function toggleFullscreen() {{
      if (!document.fullscreenElement) {{
        document.documentElement.requestFullscreen().catch(err => console.log(err));
      }} else {{
        if (document.exitFullscreen) {{
          document.exitFullscreen();
        }}
      }}
    }}

    // Render Organ Axis Filter Pills
    function initAxisPills() {{
      const container = document.getElementById('axisPillsContainer');
      const axes = [...new Set(MASTER_PRODUCTS.map(p => p.organ_axis || 'OTHER'))].sort();
      
      axes.forEach(axis => {{
        const count = MASTER_PRODUCTS.filter(p => (p.organ_axis || 'OTHER') === axis).length;
        const btn = document.createElement('button');
        btn.className = 'axis-pill px-3 py-1 rounded-full font-medium transition bg-gray-900 hover:bg-gray-800 text-gray-300 border border-gray-800 whitespace-nowrap';
        btn.textContent = `${{axis}} (${{count}})`;
        btn.onclick = () => setAxisFilter(axis);
        container.appendChild(btn);
      }});
    }}

    function setAxisFilter(axis) {{
      activeAxis = axis;
      document.querySelectorAll('.axis-pill').forEach(btn => {{
        if ((axis === 'ALL' && btn.textContent.startsWith('All')) || btn.textContent.startsWith(axis)) {{
          btn.className = 'axis-pill px-3 py-1 rounded-full font-medium transition bg-emerald-600 text-white whitespace-nowrap';
        }} else {{
          btn.className = 'axis-pill px-3 py-1 rounded-full font-medium transition bg-gray-900 hover:bg-gray-800 text-gray-300 border border-gray-800 whitespace-nowrap';
        }}
      }});
      filterCatalog();
    }}

    // Filter & Render Catalog Products
    function filterCatalog() {{
      const search = (document.getElementById('catalogSearch').value || '').toLowerCase().trim();
      const grid = document.getElementById('productsGrid');
      grid.innerHTML = '';

      let filtered = MASTER_PRODUCTS.filter(p => {{
        const matchesAxis = (activeAxis === 'ALL') || (p.organ_axis === activeAxis);
        let matchesSearch = true;
        if (search) {{
          const haystack = [
            p.sku,
            p.name,
            p.unani_name,
            p.organ_axis,
            p.primary_indication,
            ...(p.composition || []).map(c => c.ingredient || '')
          ].join(' ').toLowerCase();
          matchesSearch = haystack.includes(search);
        }}
        return matchesAxis && matchesSearch;
      }});

      document.getElementById('productCountLabel').textContent = `Showing ${{filtered.length}} of ${{MASTER_PRODUCTS.length}} products`;

      if (filtered.length === 0) {{
        grid.innerHTML = `<div class="col-span-full py-12 text-center text-gray-500 font-mono text-sm">No formulations match your search or filter.</div>`;
        return;
      }}

      filtered.forEach(p => {{
        const card = document.createElement('div');
        card.className = 'glass-panel glass-card-hover p-4 rounded-xl flex flex-col justify-between border border-gray-800 cursor-pointer';
        card.onclick = () => openProductModal(p.sku);

        const heroBadge = p.is_hero_launch ? `<span class="text-[10px] font-bold text-amber-400 bg-amber-950/80 px-1.5 py-0.5 rounded border border-amber-800/60">&#9733; HERO</span>` : '';
        const rxBadge = p.is_prescription_required ? `<span class="text-[10px] font-semibold text-rose-400 bg-rose-950/60 px-1.5 py-0.5 rounded border border-rose-800/40">Rx</span>` : `<span class="text-[10px] font-semibold text-teal-400 bg-teal-950/60 px-1.5 py-0.5 rounded border border-teal-800/40">OTC</span>`;

        const ingredientsSummary = (p.composition || []).slice(0, 3).map(c => c.ingredient).join(', ');
        const remainingCount = (p.composition || []).length - 3;
        const moreTag = remainingCount > 0 ? ` <span class="text-gray-500">+${{remainingCount}} more</span>` : '';

        card.innerHTML = `
          <div>
            <div class="flex items-center justify-between gap-1">
              <span class="font-mono text-xs font-bold text-emerald-400 bg-emerald-950 px-2 py-0.5 rounded border border-emerald-800">${{p.sku}}</span>
              <div class="flex items-center gap-1">
                ${{heroBadge}}
                ${{rxBadge}}
              </div>
            </div>
            <h4 class="text-white font-bold text-sm mt-2">${{p.name}}</h4>
            <div class="text-[11px] text-gray-400 italic">${{p.unani_name || ''}}</div>
            <div class="text-[11px] text-emerald-400 font-semibold tracking-wide uppercase mt-1">${{p.organ_axis || 'GENERAL'}}</div>
            <p class="text-xs text-gray-300 mt-2 line-clamp-2 leading-relaxed">${{p.primary_indication || ''}}</p>
            <div class="mt-2 text-[11px] text-gray-400 bg-gray-900/60 p-2 rounded border border-gray-800/60">
              <strong class="text-gray-300 font-mono">Actives:</strong> ${{ingredientsSummary}}${{moreTag}}
            </div>
          </div>
          <div class="mt-3 pt-2.5 border-t border-gray-800 flex items-center justify-between text-xs">
            <span class="font-mono text-emerald-400 font-bold">&#8377;${{p.mrp_inr || 'N/A'}}</span>
            <span class="text-emerald-400 hover:text-emerald-300 font-medium flex items-center gap-1">
              View Monograph &rarr;
            </span>
          </div>
        `;
        grid.appendChild(card);
      }});
    }}

    // Product Detail Modal
    function openProductModal(sku) {{
      const p = MASTER_PRODUCTS.find(item => item.sku === sku);
      if (!p) return;

      document.getElementById('modalSku').textContent = p.sku;
      document.getElementById('modalAxis').textContent = p.organ_axis || 'GENERAL';
      document.getElementById('modalRx').textContent = p.is_prescription_required ? 'Prescription Required (Schedule E1/G)' : 'General Sale / OTC Formulation';
      document.getElementById('modalName').textContent = p.name;
      document.getElementById('modalUnaniName').textContent = p.unani_name || '';
      document.getElementById('modalIndication').textContent = p.primary_indication || 'N/A';
      document.getElementById('modalMrp').textContent = `₹${{p.mrp_inr || 0}}`;

      // Composition Table
      const compTbody = document.getElementById('modalCompositionBody');
      compTbody.innerHTML = '';
      (p.composition || []).forEach(c => {{
        const tr = document.createElement('tr');
        tr.className = 'hover:bg-gray-900/50 transition';
        tr.innerHTML = `
          <td class="p-2 text-white font-medium">${{c.ingredient || 'N/A'}}</td>
          <td class="p-2 text-emerald-400">${{c.amount_mg ? c.amount_mg + ' mg' : 'N/A'}}</td>
          <td class="p-2 text-gray-400">${{c.standardization || 'Pharmacopoeial Grade'}}</td>
        `;
        compTbody.appendChild(tr);
      }});

      // Badraqa & Dosage
      document.getElementById('modalBadraqa').innerHTML = `<strong>Vehicle:</strong> ${{p.badraqa_vehicle || 'Aab-e-Neem Garam'}}<br/><strong>Vector Action:</strong> ${{p.badraqa_action_vector || 'Targeted organ penetration'}}`;
      document.getElementById('modalDosage').innerHTML = `<strong>Dose:</strong> ${{p.dosage || '1-2 units daily'}}<br/><strong>Chrono Timing:</strong> ${{p.chrono_timing || 'Baid-az-Khurak'}}`;

      // Parhez
      const prohibited = (p.parhez_prohibited_foods || []).join(', ') || 'Excessive sour, stale, deep-fried foods';
      const synergistic = (p.parhez_synergistic_foods || []).join(', ') || 'Almonds, pomegranates, light seasonal broth';
      document.getElementById('modalParhez').innerHTML = `<strong>Prohibited:</strong> ${{prohibited}}<br/><strong class="text-emerald-400 mt-1 inline-block">Synergistic:</strong> ${{synergistic}}`;

      // Contraindications
      const contras = (p.contraindications || []).join(', ') || 'Standard AYUSH precautions';
      const monitor = (p.monitoring || []).join(', ') || 'Routine clinical assessment';
      document.getElementById('modalContraindications').innerHTML = `<strong>Precautions:</strong> ${{contras}}<br/><strong class="text-teal-400 mt-1 inline-block">Monitoring:</strong> ${{monitor}}`;

      // Citations
      const citations = (p.citations || []).map(cit => `<div>&bull; ${{cit}}</div>`).join('') || '<div>&bull; Unani Pharmacopoeia of India (UPI), CCRUM Formulations Master.</div>';
      document.getElementById('modalCitations').innerHTML = citations;

      document.getElementById('productModal').classList.remove('hidden');
    }}

    function closeProductModal() {{
      document.getElementById('productModal').classList.add('hidden');
    }}

    // Init on Load
    window.addEventListener('DOMContentLoaded', () => {{
      initAxisPills();
      filterCatalog();
      showSlide(1);
    }});
  </script>
</body>
</html>
"""

with open(HTML_OUTPUT_PATH, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"Presentation HTML written: {HTML_OUTPUT_PATH} ({len(html_content)} bytes)")

# --------------------------------------------------------------------------
# 2. GENERATE COMPREHENSIVE PDF (ReportLab)
# --------------------------------------------------------------------------
import reportlab
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak, KeepTogether, HRFlowable
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib import colors
from reportlab.pdfgen import canvas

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
        # We don't draw running headers/footers on page 1 (cover)
        if self._pageNumber > 1:
            self.saveState()
            
            # Running Header
            self.setFont('Helvetica-Bold', 8)
            self.setFillColor(colors.HexColor('#064e3b')) # Emerald 900
            self.drawString(36, 806, 'ZAYVORA Health OS™')
            self.setFont('Helvetica', 8)
            self.setFillColor(colors.HexColor('#64748b')) # Slate 500
            self.drawString(140, 806, '|  Master Products Portfolio & Phyto-Pharmacopoeial Monograph (2026)')
            self.drawRightString(559, 806, 'CONFIDENTIAL')
            
            self.setStrokeColor(colors.HexColor('#e2e8f0'))
            self.setLineWidth(0.6)
            self.line(36, 800, 559, 800)

            # Running Footer
            self.setStrokeColor(colors.HexColor('#e2e8f0'))
            self.setLineWidth(0.6)
            self.line(36, 42, 559, 42)
            
            self.setFont('Helvetica', 7.5)
            self.drawString(36, 30, '© 2026 ZAYVORA Health OS. AYUSH / CCRUM Standardized Monograph.')
            self.drawRightString(559, 30, f'Page {self._pageNumber} of {page_count}')
            
            self.restoreState()

# Prepare PDF Document
doc = SimpleDocTemplate(
    PDF_OUTPUT_PATH,
    pagesize=A4,
    leftMargin=36,
    rightMargin=36,
    topMargin=46,
    bottomMargin=48
)

styles = getSampleStyleSheet()

# Custom styles
primary_emerald = colors.HexColor('#064e3b')
accent_teal = colors.HexColor('#0d9488')
dark_slate = colors.HexColor('#0f172a')
muted_slate = colors.HexColor('#475569')

cover_title_style = ParagraphStyle(
    'CoverTitle',
    parent=styles['Normal'],
    fontName='Helvetica-Bold',
    fontSize=26,
    leading=32,
    textColor=primary_emerald,
    alignment=1 # Center
)

cover_subtitle_style = ParagraphStyle(
    'CoverSubtitle',
    parent=styles['Normal'],
    fontName='Helvetica',
    fontSize=13,
    leading=18,
    textColor=accent_teal,
    alignment=1
)

cover_meta_style = ParagraphStyle(
    'CoverMeta',
    parent=styles['Normal'],
    fontName='Helvetica',
    fontSize=9,
    leading=14,
    textColor=muted_slate,
    alignment=1
)

h1_style = ParagraphStyle(
    'Heading1_Custom',
    parent=styles['Normal'],
    fontName='Helvetica-Bold',
    fontSize=14,
    leading=18,
    textColor=primary_emerald,
    spaceAfter=6
)

h2_style = ParagraphStyle(
    'Heading2_Custom',
    parent=styles['Normal'],
    fontName='Helvetica-Bold',
    fontSize=11,
    leading=14,
    textColor=dark_slate,
    spaceBefore=4,
    spaceAfter=4
)

body_style = ParagraphStyle(
    'Body_Custom',
    parent=styles['Normal'],
    fontName='Helvetica',
    fontSize=8.5,
    leading=11.5,
    textColor=dark_slate
)

body_bold = ParagraphStyle(
    'Body_Bold_Custom',
    parent=body_style,
    fontName='Helvetica-Bold'
)

body_mono = ParagraphStyle(
    'Body_Mono_Custom',
    parent=styles['Normal'],
    fontName='Courier',
    fontSize=8,
    leading=10,
    textColor=dark_slate
)

small_muted = ParagraphStyle(
    'Small_Muted',
    parent=styles['Normal'],
    fontName='Helvetica',
    fontSize=7.5,
    leading=9.5,
    textColor=muted_slate
)

story = []

# --------------------------------------------------------------------------
# COVER PAGE
# --------------------------------------------------------------------------
story.append(Spacer(1, 60))

# Decorative Emblem Table
emblem_data = [[
    Paragraph("<font size=20 color='#ffffff'><b>ZAYVORA Health OS™</b></font><br/><font size=10 color='#a7f3d0'>CLINICAL PHYTOPHARMACOPOEIA 2026</font>", ParagraphStyle('Emb', alignment=1))
]]
emblem_table = Table(emblem_data, colWidths=[523], rowHeights=[75])
emblem_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,-1), primary_emerald),
    ('ALIGN', (0,0), (-1,-1), 'CENTER'),
    ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ('BOTTOMPADDING', (0,0), (-1,-1), 12),
]))
story.append(emblem_table)
story.append(Spacer(1, 35))

story.append(Paragraph("Master Products Portfolio &amp; Clinical Monograph", cover_title_style))
story.append(Spacer(1, 8))
story.append(Paragraph("A Standardized 32-Formulation Phytopharmaceutical Compendium Across 15 Vital Human Organ Axes", cover_subtitle_style))
story.append(Spacer(1, 25))

story.append(HRFlowable(width="60%", thickness=1.5, color=accent_teal, spaceAfter=20, spaceBefore=10))

summary_box_data = [
    [Paragraph("<b>Regulatory Class:</b> AYUSH Classical (CCRUM / UPI) &amp; Proprietary Phyto-Formulations (Schedule T GMP)", body_style)],
    [Paragraph("<b>Active Quality Metric:</b> High-Performance Liquid Chromatography (HPLC / HPTLC) Active Marker Standardized", body_style)],
    [Paragraph("<b>Pharmacokinetic Engine:</b> Badraqa Organ-Directed Vehicles &amp; Chrono-Therapeutic Delivery Vectoring", body_style)],
    [Paragraph(f"<b>Total Monograph Scope:</b> {total_skus} Commercial Formulations | Price Range: INR {min_price} to INR {max_price}", body_style)],
    [Paragraph("<b>Status:</b> Approved for Commercial Clinical Deployment &amp; Digital EHR Integration (2026 Edition)", body_style)]
]
summary_table = Table(summary_box_data, colWidths=[500])
summary_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#f8fafc')),
    ('BOX', (0,0), (-1,-1), 1, colors.HexColor('#cbd5e1')),
    ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#e2e8f0')),
    ('TOPPADDING', (0,0), (-1,-1), 6),
    ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ('LEFTPADDING', (0,0), (-1,-1), 12),
    ('RIGHTPADDING', (0,0), (-1,-1), 12),
]))
story.append(summary_table)

story.append(Spacer(1, 80))
story.append(Paragraph("<b>Issuing Authority:</b> ZAYVORA Clinical Governance &amp; Pharmacovigilance Board", cover_meta_style))
story.append(Spacer(1, 4))
story.append(Paragraph("<b>Release Date:</b> November 2026 | Document Reference: ZAY-MONO-2026-V1.0", cover_meta_style))
story.append(Spacer(1, 4))
story.append(Paragraph("CONFIDENTIAL &amp; PROPRIETARY — FOR CLINICAL, REGULATORY &amp; HEALTHCARE PROFESSIONAL USE ONLY", cover_meta_style))

story.append(PageBreak())

# --------------------------------------------------------------------------
# EXECUTIVE SUMMARY & ORGAN AXES TABLE
# --------------------------------------------------------------------------
story.append(Paragraph("1. Executive Portfolio Architecture &amp; Clinical Axes", h1_style))
story.append(Paragraph(
    "The ZAYVORA Health OS 2026 Portfolio comprises 32 scientifically standardized phytopharmaceutical formulations. "
    "Every preparation integrates classical Greco-Arab Unani principles (Mizaj, Quwa, and Badraqa) with contemporary analytical HPLC marker quantification. "
    "The portfolio targets 15 distinct anatomic-pathological axes, providing robust treatment protocols for acute and chronic conditions.",
    body_style
))
story.append(Spacer(1, 10))

# Axis summary table
axis_counts = {}
for p in products_list:
    ax = p.get('organ_axis', 'OTHER')
    axis_counts[ax] = axis_counts.get(ax, 0) + 1

axis_table_data = [
    [Paragraph("<b>Clinical Organ Axis</b>", body_bold), Paragraph("<b>Active SKUs</b>", body_bold), Paragraph("<b>Primary Clinical Indications</b>", body_bold), Paragraph("<b>Key Flagship Products</b>", body_bold)]
]

axis_indications = {
    'ANDROLOGICAL': ('Male fertility, severe oligospermia, erectile dysfunction, premature emission', 'ManiVital Pro™, SpermoVora™, Vigovora™'),
    'GYNECOLOGICAL': ('PCOD/PCOS, uterine bleeding, leucorrhea, postpartum uterine involution', 'Femovora Cycle™, UteroVora Tonic™, Menovora™'),
    'PANCREATIC': ('Type-2 diabetes mellitus, insulin resistance, postprandial dysglycemia', 'Glucovora™, GlycoVora Direct™'),
    'METABOLIC': ('Obesity, hypercholesterolemia, systemic metabolic sluggishness', 'MetaboVora Slim™, LipidVora Balance™'),
    'NEUROPSYCHIATRIC': ('Chronic anxiety, insomnia, cognitive fatigue, neurovascular headache', 'NeuroCalm Gold™, TensioCalm™'),
    'UROLOGICAL': ('Nephrolithiasis, chronic dysuria, recurrent UTI, BPH support', 'UroVora Flush™, Renavora Clear™'),
    'CEREBROVASCULAR': ('Essential hypertension, stress-induced autonomic hyperactivity', 'TensioCalm™'),
    'CARDIOVASCULAR': ('Angina, arterial plaque accumulation, mild myocardial weakness', 'CardioVora™'),
    'HEPATOBILIARY': ('Fatty liver (NAFLD), elevated ALT/AST, sluggish bile flow', 'HepaShield Max™'),
    'PULMONARY': ('Chronic bronchitis, allergic rhinitis, productive cough, asthma', 'RespiVora Broncho™'),
    'MUSCULOSKELETAL': ('Osteoarthritis (Waja-ul-Mafasil), rheumatoid joint inflammation', 'Arthrovora Flex™'),
    'DERMATOLOGICAL': ('Acne vulgaris, chronic eczema, hyperpigmentation, skin glow', 'Dermovora Glow™'),
    'ENDOCRINE': ('Subclinical hypothyroidism, metabolic sluggishness, goiter', 'ThyroVora™'),
    'IMMUNOLOGICAL': ('Seasonal infections, recurrent allergies, convalescent vitality', 'ImmunoVora Shield™'),
    'GASTROINTESTINAL': ('Dyspepsia, IBS, flatulence, gut microbiome dysbiosis', 'GastroVora Digestion™')
}

for ax, cnt in sorted(axis_counts.items(), key=lambda x: -x[1]):
    ind, heroes = axis_indications.get(ax, ("General health and symptomatic support", "ZAY Series"))
    axis_table_data.append([
        Paragraph(ax, body_style),
        Paragraph(str(cnt), body_mono),
        Paragraph(ind, small_muted),
        Paragraph(heroes, small_muted)
    ])

axis_table = Table(axis_table_data, colWidths=[100, 45, 230, 148])
axis_table.setStyle(TableStyle([
    ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#064e3b')),
    ('TEXTCOLOR', (0,0), (-1,0), colors.white),
    ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
    ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#f8fafc')]),
    ('TOPPADDING', (0,0), (-1,-1), 4),
    ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ('ALIGN', (1,0), (1,-1), 'CENTER'),
]))
story.append(axis_table)
story.append(Spacer(1, 14))

story.append(Paragraph("2. Pharmacological Badraqa &amp; Chrono-Delivery Framework", h1_style))
story.append(Paragraph(
    "In classical Tibb, no bioactive phytomedicine is administered in isolation. The <b>Badraqa</b> (co-vehicle) is mandatory to: "
    "(1) protect unstable actives against gastric acid hydrolytic cleavage, (2) increase small intestinal micellar solubility via bio-lipids, and "
    "(3) guide active compounds across the blood-brain or Sertoli cell barrier. Furthermore, <b>Chrono-Therapy</b> aligns medication intake with nocturnal LH/testosterone surges or postprandial glucose peaks.",
    body_style
))

story.append(PageBreak())

# --------------------------------------------------------------------------
# 32 INDIVIDUAL PRODUCT MONOGRAPHS (Systematic Layout)
# --------------------------------------------------------------------------
story.append(Paragraph("3. Individual Product Pharmacopoeial Monographs (ZAY-001 to ZAY-032)", h1_style))
story.append(Paragraph(
    "Each monograph provides official SKU identification, classical Unani taxonomy, regulatory scheduling, exact botanical composition with HPLC active marker assay, Badraqa vehicle vectoring, chrono-timing, dietary Parhez, and peer-reviewed citations.",
    body_style
))
story.append(Spacer(1, 10))

for idx, p in enumerate(products_list):
    sku = p.get('sku', f'ZAY-{idx+1:03d}')
    name = p.get('name', 'Product Name')
    unani_name = p.get('unani_name', 'Classical Unani Form')
    organ_axis = p.get('organ_axis', 'GENERAL')
    mrp = p.get('mrp_inr', 'N/A')
    rx = "PRESCRIPTION REQUIRED (Rx)" if p.get('is_prescription_required') else "OVER-THE-COUNTER (OTC)"
    hero = "  [★ FLAGSHIP HERO]" if p.get('is_hero_launch') else ""
    indication = p.get('primary_indication', 'Therapeutic indication not specified.')
    badraqa = p.get('badraqa_vehicle', 'Aab-e-Neem Garam (Warm water)')
    badraqa_vector = p.get('badraqa_action_vector', 'Enhances systemic bioavailability')
    chrono = p.get('chrono_timing', 'Baid-az-Khurak (Postprandial)')
    dosage = p.get('dosage', '1-2 capsules / tablets daily')
    prohibited = ", ".join(p.get('parhez_prohibited_foods', [])) or "Deep fried, stale, ultra-processed items"
    synergistic = ", ".join(p.get('parhez_synergistic_foods', [])) or "Light seasonal broth, pomegranates, almonds"
    contra = ", ".join(p.get('contraindications', [])) or "Hypersensitivity to components, pregnancy without specialist review"
    monitoring = ", ".join(p.get('monitoring', [])) or "Clinical symptom resolution at 4 and 8 weeks"
    citations = p.get('citations', [])

    # Product Monograph Card Elements
    product_flowables = []

    # Title Banner Table
    banner_data = [
        [
            Paragraph(f"<b><font size=11 color='#ffffff'>{sku}: {name}</font></b> <font size=9 color='#a7f3d0'>{hero}</font>", ParagraphStyle('HdrL', alignment=0)),
            Paragraph(f"<b><font size=10 color='#fef08a'>MRP: ₹{mrp}</font></b>", ParagraphStyle('HdrR', alignment=2))
        ]
    ]
    banner_table = Table(banner_data, colWidths=[413, 110], rowHeights=[22])
    banner_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), primary_emerald),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
        ('TOPPADDING', (0,0), (-1,-1), 2),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2),
    ]))
    product_flowables.append(banner_table)

    # Sub-header info bar
    subhdr_data = [
        [
            Paragraph(f"<b>Unani Classical:</b> {unani_name}", small_muted),
            Paragraph(f"<b>Organ Axis:</b> {organ_axis}", small_muted),
            Paragraph(f"<b>Regulatory:</b> {rx}", small_muted)
        ]
    ]
    subhdr_table = Table(subhdr_data, colWidths=[200, 150, 173])
    subhdr_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#f1f5f9')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))
    product_flowables.append(subhdr_table)

    # Primary Indication
    ind_data = [[
        Paragraph(f"<b>Primary Clinical Indication:</b> {indication}", body_style)
    ]]
    ind_table = Table(ind_data, colWidths=[523])
    ind_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#f8fafc')),
        ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    product_flowables.append(ind_table)

    # Composition Table
    comp_data = [
        [
            Paragraph("<b>Botanical / Active Ingredient</b>", ParagraphStyle('HdrC', parent=body_bold, fontSize=7.5)),
            Paragraph("<b>Dose (mg)</b>", ParagraphStyle('HdrC', parent=body_bold, fontSize=7.5)),
            Paragraph("<b>HPLC Active Marker / Pharmacopoeial Standardization</b>", ParagraphStyle('HdrC', parent=body_bold, fontSize=7.5))
        ]
    ]
    for c in p.get('composition', []):
        ing = c.get('ingredient', 'Unknown')
        amt = f"{c.get('amount_mg', '—')} mg" if c.get('amount_mg') else "—"
        std = c.get('standardization', 'Pharmacopoeial Standard')
        comp_data.append([
            Paragraph(ing, ParagraphStyle('Ing', parent=body_style, fontSize=7.5, leading=9.5)),
            Paragraph(amt, ParagraphStyle('Amt', parent=body_mono, fontSize=7.5, leading=9.5)),
            Paragraph(std, ParagraphStyle('Std', parent=small_muted, fontSize=7.5, leading=9.5))
        ])

    comp_table = Table(comp_data, colWidths=[200, 65, 258])
    comp_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#e2e8f0')),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [colors.white, colors.HexColor('#fafafa')]),
        ('LEFTPADDING', (0,0), (-1,-1), 5),
        ('RIGHTPADDING', (0,0), (-1,-1), 5),
        ('TOPPADDING', (0,0), (-1,-1), 2.5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 2.5),
        ('ALIGN', (1,0), (1,-1), 'CENTER'),
    ]))
    product_flowables.append(comp_table)

    # Delivery & Posology Table
    delivery_data = [
        [
            Paragraph(f"<b>Badraqa (Vehicle):</b> {badraqa}<br/><b>Vector Action:</b> {badraqa_vector}", small_muted),
            Paragraph(f"<b>Dosage &amp; Posology:</b> {dosage}<br/><b>Chrono Timing:</b> {chrono}", small_muted)
        ]
    ]
    del_table = Table(delivery_data, colWidths=[261, 262])
    del_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#f8fafc')),
        ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))
    product_flowables.append(del_table)

    # Dietary & Safety Table
    safety_data = [
        [
            Paragraph(f"<b>Dietary Parhez:</b> Avoid: {prohibited}. Synergistic: {synergistic}.", small_muted),
            Paragraph(f"<b>Safety Precautions:</b> {contra}. Monitoring: {monitoring}.", small_muted)
        ]
    ]
    safety_table = Table(safety_data, colWidths=[261, 262])
    safety_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#ffffff')),
        ('BOX', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('INNERGRID', (0,0), (-1,-1), 0.5, colors.HexColor('#cbd5e1')),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
        ('TOPPADDING', (0,0), (-1,-1), 3),
        ('BOTTOMPADDING', (0,0), (-1,-1), 3),
    ]))
    product_flowables.append(safety_table)

    # Citations line
    cit_text = " | ".join(citations) if citations else "Unani Pharmacopoeia of India (UPI), CCRUM Ministry of AYUSH."
    cit_p = Paragraph(f"<b>References &amp; Evidence:</b> <font color='#64748b'>{cit_text}</font>", ParagraphStyle('Cit', parent=small_muted, fontSize=6.8, leading=8.5))
    product_flowables.append(cit_p)
    product_flowables.append(Spacer(1, 14))

    # We pack the whole product monograph in KeepTogether or flow smoothly
    # Since each product is ~150-200pt high, about 2 fit per page cleanly
    story.append(KeepTogether(product_flowables))

# Build Document
doc.build(story, canvasmaker=NumberedCanvas)

pdf_size = os.path.getsize(PDF_OUTPUT_PATH)
print(f"PDF Dossier successfully generated: {PDF_OUTPUT_PATH} ({pdf_size:,} bytes)")
