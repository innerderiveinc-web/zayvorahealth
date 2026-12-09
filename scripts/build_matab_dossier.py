#!/usr/bin/env python3
import json
import re

with open('js/zayvora-core.js', 'r', encoding='utf-8') as f:
    text = f.read()

start = text.find('const herbalsProducts = [')
end = text.find('let herbalsCart = [];')
sub = text[start+len('const herbalsProducts = '):end].strip().rstrip(';')
products = json.loads(sub)

# Matab 50/50 Pro-Safoof Formulation Matrix per therapeutic category (100g Master Batch)
# Format: (Unani Name, Botanical Name, Form in Matab (50% Extract / 50% Raw Herb), Qty per 100g Batch, Clinical Role & Musleh)
matab_recipes = {
    'Cerebrovascular': [
        ('Post-e-Arjun (Arjuna Bark)', 'Terminalia arjuna', 'Standardized Dry Extract (0.5% Arjunic)', '30 g', 'Endothelial & myocardial tonic'),
        ('Asgand Nagori (Ashwagandha)', 'Withania somnifera', 'Standardized Dry Extract (2.5% Withanolides)', '20 g', 'Sympatholytic & stress-BP stabilizer'),
        ('Ustukhuddus (French Lavender)', 'Lavandula stoechas', 'Fresh #80 Sieve Crude Powder', '25 g', 'Cerebral vasomotor & cephalic decongestant'),
        ('Gul-e-Surkh (Damask Rose)', 'Rosa damascena', 'Fresh #80 Sieve Petal Powder', '15 g', 'Cardio-vascular coolant & Musleh (corrective)'),
        ('Samagh-e-Arabi + Filfil Siyah', 'Acacia arabica / Piper nigrum', 'Fine Powder (9g Acacia + 1g Piper)', '10 g', 'Gastric demulcent Musleh + Bio-enhancer')
    ],
    'Pancreatic': [
        ('Gurmar Booti (Gymnema)', 'Gymnema sylvestre', 'Standardized Dry Extract (25% Gymnemic)', '30 g', 'Beta-cell regeneration & sugar blocker'),
        ('Karela Khushk (Bitter Melon)', 'Momordica charantia', 'Standardized Dry Extract (2.5% Charantin)', '20 g', 'GLUT-4 insulin sensitizer'),
        ('Maghz-e-Jamun (Jamun Seed)', 'Syzygium cumini', 'Fresh #80 Sieve Crude Powder', '25 g', 'Alpha-amylase inhibitor & astringent'),
        ('Tukhm-e-Methi (Fenugreek)', 'Trigonella foenum-graecum', 'Fresh #80 Sieve Roasted Powder', '15 g', 'Postprandial glucose & lipid buffer'),
        ('Darhald (Berberis) + Filfil Siyah', 'Berberis aristata / Piper nigrum', 'Extract (9g) + Piper (1g)', '10 g', 'Hepatic AMPK activator + Bio-enhancer')
    ],
    'Cardiovascular': [
        ('Post-e-Arjun (Arjuna Bark)', 'Terminalia arjuna', 'Standardized Dry Extract (1% Arjunolic)', '35 g', 'Primary cardiac inotrope & coronary tonic'),
        ('Kishneez Khushk (Coriander)', 'Coriandrum sativum', 'Fresh #80 Sieve Crude Powder', '25 g', 'Gastro-cardiac reflex calmer & coolant'),
        ('Gaozaban (Borage Leaves/Flower)', 'Borago officinalis', 'Fresh #80 Sieve Crude Powder', '20 g', 'Mufarrih-e-Qalb & rhythm stabilizer'),
        ('Badranjboya (Lemon Balm)', 'Melissa officinalis', 'Standardized Dry Extract (3% Rosmarinic)', '15 g', 'Neuro-cardiac anxiety reliever'),
        ('Zafran + Tabasheer (Musleh)', 'Crocus sativus / Bambusa', 'Triturated Zafran (1g) + Tabasheer (4g)', '5 g', 'Microvascular penetrator & cardiac coolant')
    ],
    'Hepatobiliary': [
        ('Bhumi Amla (Phyllanthus)', 'Phyllanthus niruri', 'Standardized Dry Extract (2% Phyllanthin)', '30 g', 'Hepatocyte membrane & anti-steatotic'),
        ('Kutki (Picrorhiza)', 'Picrorhiza kurroa', 'Standardized Dry Extract (4% Kutkins)', '15 g', 'Phase II liver detox & bile flow'),
        ('Tukhm-e-Kasni (Chicory Seed)', 'Cichorium intybus', 'Fresh #80 Sieve Crude Powder', '25 g', 'Portal deobstruent & hepatic coolant'),
        ('Mako Khushk (Black Nightshade)', 'Solanum nigrum', 'Fresh #80 Sieve Crude Powder', '20 g', 'Anti-inflammatory parenchymal soothing'),
        ('Rewand Chini + Gul-e-Surkh', 'Rheum emodi / Rosa damascena', '5g Rewand + 5g Rose (Musleh)', '10 g', 'Gentle biliary aperient + mucosal buffer')
    ],
    'Metabolic': [
        ('Guggul Mudabbar (Purified)', 'Commiphora mukul', 'Standardized Gum Extract (2.5% Guggulsterones)', '25 g', 'LDL clearance & thyroid lipid metabolism'),
        ('Lehsun Khushk (Garlic Bulb)', 'Allium sativum', 'Aged Dry Extract (1.2% Allicin)', '20 g', 'Anti-atherosclerotic & triglyceride reducer'),
        ('Halela Zard (Chebula)', 'Terminalia chebula', 'Fresh #80 Sieve Crude Powder', '25 g', 'Intestinal lipid binder & metabolic cleanser'),
        ('Zanjabeel (Dry Ginger)', 'Zingiber officinale', 'Fresh #80 Sieve Crude Powder', '15 g', 'Thermogenic fat oxidation & carminative'),
        ('Zeera Siyah + Filfil Siyah', 'Carum carvi / Piper nigrum', '14g Zeera + 1g Filfil', '15 g', 'Visceral fat mobilizer & bioavailability')
    ],
    'Pulmonary': [
        ('Bansa / Adusa (Vasaka)', 'Adhatoda vasica', 'Standardized Dry Extract (1% Vasicine)', '25 g', 'Bronchodilator & expectorant'),
        ('Asl-us-Soos (Licorice Root)', 'Glycyrrhiza glabra', 'Standardized Extract (20% Glycyrrhizin)', '25 g', 'Demulcent & airway anti-inflammatory'),
        ('Gul-e-Banafsha (Sweet Violet)', 'Viola odorata', 'Fresh #80 Sieve Crude Powder', '20 g', 'Pectoral coolant & cough sedative'),
        ('Zofa Khushk (Hyssop)', 'Hyssopus officinalis', 'Fresh #80 Sieve Crude Powder', '20 g', 'Mucolytic cleaving dense Balgham'),
        ('Khatmi + Samagh-e-Arabi', 'Althaea officinalis / Acacia', '5g Khatmi + 5g Acacia (Musleh)', '10 g', 'Throat mucosal soothing shield')
    ],
    'Musculoskeletal': [
        ('Kundur (Boswellia Serrata)', 'Boswellia serrata', 'Standardized Extract (65% Boswellic)', '30 g', '5-LOX inhibitor & joint anti-inflammatory'),
        ('Asgand Nagori (Ashwagandha)', 'Withania somnifera', 'Standardized Extract (2.5% Withanolides)', '20 g', 'Muscular strength & neuromuscular tonic'),
        ('Suranjan Shireen (Sweet Colchicum)', 'Colchicum autumnale (Sweet)', 'Fresh #80 Sieve Audited Powder', '20 g', 'Classical Waja-ul-Mafasil & uric acid relief'),
        ('Chob Chini (China Root)', 'Smilax china', 'Fresh #80 Sieve Crude Powder', '20 g', 'Synovial detoxifier & cartilage support'),
        ('Zanjabeel + Filfil Siyah', 'Zingiber / Piper nigrum', '8g Ginger + 2g Piper (Musleh)', '10 g', 'Gastric warm corrective + absorption')
    ],
    'Neuropsychiatric': [
        ('Brahmi (Bacopa)', 'Bacopa monnieri', 'Standardized Extract (20% Bacosides)', '25 g', 'Synaptic memory & neuro-regeneration'),
        ('Shankhpushpi', 'Convolvulus pluricaulis', 'Standardized Extract (2% Alkaloids)', '20 g', 'GABA-ergic anxiolytic & calmative'),
        ('Ustukhuddus (Lavender)', 'Lavandula stoechas', 'Fresh #80 Sieve Crude Powder', '25 g', 'Jarub-e-Dimagh (brain cleanser)'),
        ('Tagar / Balchhar (Valerian)', 'Valeriana / Nardostachys', 'Fresh #80 Sieve Crude Powder', '20 g', 'Deep slow-wave sleep & palpitation relief'),
        ('Zafran + Maghz-e-Badam', 'Crocus sativus / Prunus', '1g Zafran + 9g Almond Powder (Musleh)', '10 g', 'Mood upliftment & cerebral demulcent')
    ],
    'Andrological': [
        ('Konch Beej Mudabbar (Mucuna)', 'Mucuna pruriens', 'Standardized Extract (15% L-DOPA)', '25 g', 'Dopamine & hypothalamic LH booster'),
        ('Gokhru Kalan (Tribulus)', 'Tribulus terrestris', 'Standardized Extract (40% Saponins)', '25 g', 'Nitric oxide & androgenic vigor'),
        ('Safed Musli + Salab Misri', 'Chlorophytum / Dactylorhiza', 'Fresh #80 Sieve Root Powder', '30 g', 'Seminal volume, viscosity & Sertoli nutrition'),
        ('Shilajit Shuddha (Purified)', 'Asphaltum punjabianum', 'Purified Dry Extract (60% Fulvic)', '10 g', 'Mitochondrial ATP for sperm motility'),
        ('Mastagi + Tabasheer + Filfil', 'Pistacia lentiscus / Bambusa', '5g Mastagi + 4g Tabasheer + 1g Piper', '10 g', 'Gastric binder & Musleh for heavy tonics')
    ],
    'Gynecological': [
        ('Ashok Chhal (Saraca Asoca)', 'Saraca asoca', 'Standardized Extract (3% Tannins)', '25 g', 'Uterine myometrial tonic & cycle regulator'),
        ('Shatavar (Asparagus)', 'Asparagus racemosus', 'Standardized Extract (10% Shatavarins)', '25 g', 'Endogenous phyto-estrogenic balancer'),
        ('Lodh Pathani (Symplocos)', 'Symplocos racemosa', 'Fresh #80 Sieve Bark Powder', '20 g', 'Mucosal astringent & leukorrhea control'),
        ('Kachnar Chhal + Kalonji', 'Bauhinia / Nigella sativa', 'Fresh #80 Sieve Powder (15g + 5g)', '20 g', 'Ovarian cyst deobstruent & insulin sensitizer'),
        ('Gul-e-Surkh + Samagh-e-Arabi', 'Rosa / Acacia', '5g Rose + 5g Acacia (Musleh)', '10 g', 'Coolant & uterine mucosal protector')
    ],
    'Urological': [
        ('Varuna Chhal (Crataeva)', 'Crataeva nurvala', 'Standardized Extract (1.5% Lupeol)', '25 g', 'Bladder detrusor tone & anti-urolithic'),
        ('Gokhru (Tribulus)', 'Tribulus terrestris', 'Standardized Extract (40% Saponins)', '25 g', 'Prostatic decongestant & soothing diuretic'),
        ('Kulthi Dal (Horse Gram)', 'Macrotyloma uniflorum', 'Fresh #80 Sieve Roasted Powder', '25 g', 'Calcium oxalate stone dissolver'),
        ('Tukhm-e-Kharpaza / Khayaren', 'Cucumis melo / sativus', 'Fresh #80 Sieve Seed Powder', '15 g', 'Urinary tract coolant & soothing diuretic'),
        ('Hajr-ul-Yahood Mudabbar (Rx)', 'Lapis Judaicus Calx', 'Classical Levigated Pishti (Optional Rx)', '10 g', 'Classical lithotriptic (omit for non-mineral)')
    ],
    'Endocrine': [
        ('Kachnar Chhal (Bauhinia)', 'Bauhinia variegata', 'Standardized Extract (4% Flavonoids)', '25 g', 'Thyroid glandular deobstruent'),
        ('Guggul Mudabbar (Commiphora)', 'Commiphora mukul', 'Standardized Extract (2.5% Guggulsterones)', '20 g', 'Thyroid iodine uptake & T4->T3 activator'),
        ('Asgand Nagori (Ashwagandha)', 'Withania somnifera', 'Standardized Extract (2.5% Withanolides)', '25 g', 'TSH normalizer & energy restoration'),
        ('Balchhar (Jatamansi)', 'Nardostachys jatamansi', 'Fresh #80 Sieve Rhizome Powder', '20 g', 'Calms thyroidal palpitations & anxiety'),
        ('Filfil Daraz (Long Pepper)', 'Piper longum', 'Fresh #80 Sieve Powder (10g)', '10 g', 'Metabolic bio-stimulant & absorption')
    ],
    'Dermatological': [
        ('Bhringraj (Eclipta Alba)', 'Eclipta alba', 'Standardized Extract (2% Wedelolactone)', '30 g', 'Hair follicle anagen phase activator'),
        ('Amla Khushk (Emblica)', 'Phyllanthus emblica', 'Standardized Extract (30% Tannins)', '25 g', 'Natural Vitamin C & follicular collagen'),
        ('Brahmi (Bacopa)', 'Bacopa monnieri', 'Fresh #80 Sieve Herb Powder', '20 g', 'Scalp microvascular blood flow'),
        ('Halela + Shikakai', 'Terminalia chebula / Acacia', 'Fresh #80 Sieve Powder (15g + 5g)', '20 g', 'Blood purifier & scalp sebum balance'),
        ('Tabasheer + Gul-e-Surkh', 'Bambusa / Rosa damascena', '3g Tabasheer + 2g Rose (Musleh)', '5 g', 'Pitta/Safra dermal coolant')
    ],
    'Immunological': [
        ('Giloy (Tinospora)', 'Tinospora cordifolia', 'Standardized Extract (3% Bitters)', '30 g', 'Macrophage phagocytic immunomodulator'),
        ('Tulsi (Ocimum Sanctum)', 'Ocimum sanctum', 'Standardized Extract (2.5% Ursolic Acid)', '20 g', 'Respiratory mucosal IgA shield'),
        ('Amla Khushk (Emblica)', 'Phyllanthus emblica', 'Fresh #80 Sieve Fruit Powder', '25 g', 'Cellular antioxidant & Vitamin C matrix'),
        ('Kalonji + Zanjabeel', 'Nigella sativa / Zingiber', 'Fresh #80 Sieve Powder (10g + 10g)', '20 g', 'Thymoquinone humoral & innate defense'),
        ('Filfil Siyah (Black Pepper)', 'Piper nigrum', 'Fresh #80 Sieve Powder', '5 g', 'Bioavailability enhancer')
    ],
    'Gastrointestinal': [
        ('Bael Giri (Aegle Marmelos)', 'Aegle marmelos', 'Standardized Extract (2% Marmelosin)', '30 g', 'Intestinal mucosal healer & anti-diarrheal'),
        ('Badiyan (Fennel Seeds)', 'Foeniculum vulgare', 'Fresh #80 Sieve Seed Powder', '25 g', 'Carminative & smooth muscle relaxant'),
        ('Zeera Safaid + Ajwain', 'Cuminum / Trachyspermum', 'Fresh #80 Sieve Powder (15g + 10g)', '25 g', 'Digestive enzyme stimulator & anti-gas'),
        ('Pudina Khushk (Peppermint)', 'Mentha piperita', 'Fresh #80 Sieve Leaf Powder', '10 g', 'Antispasmodic & esophageal calmer'),
        ('Samagh-e-Arabi + Namak Siyah', 'Acacia / Black Salt', '8g Acacia + 2g Kala Namak (Musleh)', '10 g', 'Mucosal protective & gastric pH balance')
    ]
}

anupan_map = {
    'Cerebrovascular': '150 ml Arq-e-Gaozaban ya Neem-Garam Pani (Lukewarm Water) subah-shaam khane ke 30 min baad',
    'Pancreatic': '150 ml Sada Neem-Garam Pani (Bina Meetha) khane se 20 min pehle (Pre-meal)',
    'Cardiovascular': '150 ml Arq-e-Gulab + Neem-Garam Doodh ya Pani subah khali pet',
    'Hepatobiliary': '100 ml Arq-e-Kasni + Arq-e-Mako (50:50) ya Neem-Garam Pani khane ke 30 min baad',
    'Metabolic': '150 ml Neem-Garam Pani + ½ Lemon (bina cheeni) subah aur raat khane ke baad',
    'Pulmonary': '100 ml Neem-Garam Pani ya Tulsi-Adrak Joshanda ke sath, aahista chaba/pee kar',
    'Musculoskeletal': '150 ml Neem-Garam Doodh (ya Haldi-Doodh) nashte aur raat ke khane ke baad',
    'Neuropsychiatric': '150 ml Neem-Garam Doodh + ½ tsp Badam Roghan raat sone se 45 min pehle',
    'Andrological': '200 ml Neem-Garam Gaaye ka Doodh (ya Almond Milk) subah aur raat khane ke 1 ghante baad',
    'Gynecological': '150 ml Neem-Garam Doodh ya Arq-e-Badiyan subah-shaam khane ke baad',
    'Urological': '200 ml Pani ya Sharbat-e-Bazoori Motadil (20ml) ke sath din mein 2 baar',
    'Endocrine': '150 ml Neem-Garam Pani subah khali pet aur raat sone se pehle',
    'Dermatological': '150 ml Taaza Pani ya Arq-e-Shahtra ke sath khane ke baad',
    'Immunological': '150 ml Neem-Garam Pani + 1 tsp Khalis Shahad (Honey) subah nashte ke baad',
    'Gastrointestinal': '150 ml Neem-Garam Pani ya Arq-e-Badiyan khane ke fauran baad'
}

md = []
md.append('# 🌿 ZAYVORA MATAB — IN-CLINIC COMPOUNDING & SAFOOF DOSSIER (50/50 PRO-GRADE)')
md.append('### **Classical Unani Extemporaneous Dispensing SOP for Hakeem Dr. Irfan Ashraf’s Clinical Matab**')
md.append('**Lead Tabeeb & Compounding Authority:** Hakeem Dr. Irfan Ashraf, B.U.M.S.')
md.append('**Formulation Standard:** **50/50 Matab Pro-Safoof** (50% Standardized Dry Botanical Extracts + 50% Fresh #80 Sieve Crude Herbs + *Musleh*)')
md.append('**Legal Scope:** Registered In-Clinic Extemporaneous Matab Dispensing (Strictly for Consulted Matab Patients with Signed Rx)')
md.append('\n---\n')

md.append('## 📌 SECTION 1: MATAB COMPOUNDING SOP (KHAALI POWDER KO PHARMA-GRADE KAISE BANAYEIN)')
md.append("""
### 1. 50/50 Pro-Safoof Formula Logic:
Agar sirf kachchi jaddi-booti (*Crude Safoof*) pees kar dein to patient ko **5g–6g** lena padta hai aur kadwe-pan ki wajah se compliance toot jati hai. Isliye Matab mein **50% Standardized Dry Extracts** (bulk COA-verified powders) + **50% Fresh Cold-Ground Classical Herbs** milane se:
- **Dose Aadhi Ho Jati Hai:** Sirf **2.0 g se 2.5 g** (½ teaspoon) subah-shaam kafi hai.
- **Potency 3x Tez:** Standardized actives + classical whole-herb synergy + *Musleh* (corrective) ek sath milte hain.

### 2. Matab Grinding, Sieving & Moisture Protection SOP:
1. **Cleaning & Drying:** Kachchi jaddi-booti ko saaf karke dhoop ke bajaye **chhaon (shade) ya 40°C dehydrator** mein sukhayein taaki volatile oils na udein.
2. **Cold Grinding:** Mixer / Micro-pulverizer ko **pulse mode (kam heat)** par chalayein.
3. **Sieve #80 / #100:** Peesne ke baad **Mesh #80** ki stainless steel chhalni se chhanein taaki bilkul mulayam *Safoof* bane.
4. **Moisture-Proof Packaging:**
   - **Option A (Best):** **2.5g ya 3g Single-Dose Silver/Alu-Foil Pouches** (hand impulse heat-sealer se seal karein).
   - **Option B:** **Amber Glass Jar / Food-Grade HDPE Bottle** + **1g Food-Grade Silica Gel Desiccant Pouch** (moisture aur fungal clump rokne ke liye).
5. **Mandatory Matab Label:** Patient Name, Rx ID, Batch Date, Formula Name, Dose (`2.5g BID`), *Anupan*, aur *"For Matab Patient Use Only — Prepared by Hakeem Dr. Irfan Ashraf"*.
""")

md.append('\n---\n')
md.append('## 📊 SECTION 2: 32-SKU MATAB IN-CLINIC DISPENSING MATRIX\n')
md.append('| SKU | Matab Formula Name | Classical Reference | Standard Matab Dose | Packaging |')
md.append('| :--- | :--- | :--- | :--- | :--- |')

for p in products:
    sku = p['sku']
    name = p['name']
    unani = p['unani_name']
    form = p['form']
    dose = '2.5g (½ tsp) BID'
    pkg = '150g Amber Jar / 60 Foil Pouches'
    if 'Paste' in form:
        dose = '5g (1 tsp) BID'
        pkg = '250g Glass Majoon Jar'
    elif 'Bottle' in form:
        dose = '20ml BID in water'
        pkg = '200ml Amber Glass Bottle'
    md.append(f'| **{sku}** | {name} *(Matab Safoof)* | *{unani}* | {dose} | {pkg} |')

md.append('\n---\n')
md.append('## 🥣 SECTION 3: 100g MASTER BATCH COMPOUNDING RECIPES (ALL 32 SKUs)\n')

for i, p in enumerate(products, 1):
    sku = p['sku']
    name = p['name']
    unani = p['unani_name']
    cat = p['category']
    desc = p['desc']
    
    rec = matab_recipes.get(cat, matab_recipes['Metabolic'])
    anupan = anupan_map.get(cat, '150 ml Neem-Garam Pani khane ke baad')

    md.append(f'### **MATAB #{i:02d}: {sku} — {name} (*{unani}*)**')
    md.append(f'- **Clinical Axis:** `{cat}` | **Indications:** {desc}')
    md.append(f'- **Standard Matab Dose:** `2.0g – 2.5g` (½ Chhota Chammach) subah-shaam (100g Batch = ~20–25 din ki poori dose)')
    md.append(f'- **Anupan (Vehicle / Badrqa):** *{anupan}*')
    md.append('')
    md.append('**100g Matab Compounding Recipe (50% Extract + 50% Fresh #80 Safoof):**')
    md.append('| Unani Herb / Ingredient | Botanical Name | Matab Form (Extract / Raw) | Qty (per 100g) | Clinical Action & Musleh Role |')
    md.append('| :--- | :--- | :--- | :--- | :--- |')
    for r in rec:
        md.append(f'| **{r[0]}** | *{r[1]}* | {r[2]} | **{r[3]}** | {r[4]} |')
    md.append('')
    md.append('**Matab Prep Note:** Sabhi extracts aur #80 chhane hue powders ko dry stainless steel bowl mein geometrically mix karein, 1g Food-Grade Silica Gel pouch ke sath Amber Glass Jar ya 2.5g heat-sealed foil pouches mein pack karein.')
    md.append('\n' + ('─' * 60) + '\n')

md_content = '\n'.join(md)
md_path = '/Users/irfanashraf/.gemini/antigravity/brain/aef53974-5787-48a1-b0a4-20feaf895e12/ZAYVORA_32_MATAB_COMPOUNDING_DOSSIER.md'
with open(md_path, 'w', encoding='utf-8') as f:
    f.write(md_content)

print(f"Matab Dossier Markdown generated: {len(md)} lines")

html_head = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ZAYVORA Matab — In-Clinic 50/50 Safoof Compounding Dossier (32 SKUs)</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;600;700&display=swap" rel="stylesheet">
  <style>
    body { font-family: 'Plus Jakarta Sans', sans-serif; background-color: #0c1410; color: #f1f5f9; }
    .font-mono { font-family: 'JetBrains Mono', monospace; }
    table { width: 100%; border-collapse: collapse; margin: 1.5rem 0; font-size: 0.825rem; }
    th { background: #14281d; color: #34d399; text-align: left; padding: 12px 14px; border: 1px solid #1f3d2d; font-weight: 700; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.05em; }
    td { padding: 10px 14px; border: 1px solid #1f3d2d; background: #0f1c15; }
    tr:nth-child(even) td { background: #12221a; }
  </style>
</head>
<body class="p-4 md:p-10 max-w-7xl mx-auto space-y-10">

  <header class="p-8 md:p-12 rounded-3xl bg-gradient-to-br from-[#0f2419] via-[#0c1a13] to-[#08120d] border border-emerald-500/30 shadow-2xl">
    <div class="flex flex-col md:flex-row justify-between items-start md:items-center gap-6 pb-6 border-b border-emerald-900/50">
      <div>
        <div class="flex flex-wrap items-center gap-2 mb-2">
          <span class="px-3 py-1 rounded-full bg-emerald-500/20 text-emerald-400 border border-emerald-500/40 text-xs font-mono font-bold tracking-wider uppercase">In-Clinic Matab Compounding Edition</span>
          <span class="px-3 py-1 rounded-full bg-amber-500/20 text-amber-300 border border-amber-500/40 text-xs font-mono font-bold">50/50 Extract + Fresh #80 Safoof</span>
        </div>
        <h1 class="text-3xl md:text-5xl font-extrabold text-white tracking-tight">ZAYVORA Matab™ Dispensary</h1>
        <p class="text-lg text-emerald-300 font-medium mt-1">32-SKU In-Clinic Safoof & Compounding Dossier (100g Batch Recipes)</p>
      </div>
      <div class="text-left md:text-right font-mono text-xs text-slate-300 space-y-1 bg-black/40 p-4 rounded-2xl border border-emerald-900/60">
        <div><strong>Principal Tabeeb:</strong> <span class="text-white">Hakeem Dr. Irfan Ashraf, B.U.M.S.</span></div>
        <div><strong>Dispensing Model:</strong> Extemporaneous Matab Rx</div>
        <div><strong>Target Dose:</strong> 2.0g – 2.5g BID with Anupan</div>
        <div><strong>Switch View:</strong> <a href="/cdmo-dossier.html" class="text-amber-400 underline">View v3.0 Hybrid CDMO Dossier →</a></div>
      </div>
    </div>
  </header>
"""

def md_to_html_blocks(md_text):
    out = []
    in_table = False
    table_lines = []
    
    for line in md_text.split('\n'):
        if line.startswith('|'):
            in_table = True
            table_lines.append(line)
            continue
        elif in_table:
            in_table = False
            th_row = table_lines[0].strip('|').split('|')
            out.append('<div class="overflow-x-auto my-6 rounded-2xl border border-emerald-900/60"><table><thead><tr>')
            for h in th_row:
                out.append(f'<th>{h.strip()}</th>')
            out.append('</tr></thead><tbody>')
            for r in table_lines[2:]:
                cells = r.strip('|').split('|')
                out.append('<tr>')
                for c in cells:
                    cell_clean = re.sub(r'\*\*(.*?)\*\*', r'<strong class="text-white">\1</strong>', c.strip())
                    cell_clean = re.sub(r'\*(.*?)\*', r'<em class="text-emerald-300">\1</em>', cell_clean)
                    cell_clean = re.sub(r'`(.*?)`', r'<code class="font-mono text-xs bg-emerald-950 px-1.5 py-0.5 rounded text-amber-300">\1</code>', cell_clean)
                    out.append(f'<td>{cell_clean}</td>')
                out.append('</tr>')
            out.append('</tbody></table></div>')
            table_lines = []

        if line.startswith('### **MATAB #'):
            out.append('<div class="p-6 md:p-8 rounded-3xl bg-[#0f1c15] border border-emerald-900/60 space-y-4 my-8 shadow-xl">')
            sku_title = line.replace('### **', '').replace('**', '')
            sku_title = re.sub(r'\*(.*?)\*', r'<em class="text-emerald-300 font-normal">\1</em>', sku_title)
            out.append(f'<h3 class="text-xl md:text-2xl font-bold text-white flex flex-wrap items-center gap-3"><span class="px-3 py-1 rounded-xl bg-emerald-700 text-white font-mono text-sm">MATAB</span> {sku_title}</h3>')
        elif line.startswith('─'):
            out.append('</div>')
        elif line.startswith('## '):
            h2 = line.replace('## ', '')
            out.append(f'<h2 class="text-2xl md:text-3xl font-extrabold text-white pt-8 pb-3 border-b border-emerald-900/50">{h2}</h2>')
        elif line.startswith('### '):
            h3 = line.replace('### ', '')
            out.append(f'<h3 class="text-lg font-bold text-emerald-300 pt-4">{h3}</h3>')
        elif line.startswith('- ') or line.startswith('1. ') or line.startswith('2. ') or line.startswith('3. ') or line.startswith('4. ') or line.startswith('5. '):
            item = re.sub(r'^(- |\d+\. )', '', line)
            item = re.sub(r'\*\*(.*?)\*\*', r'<strong class="text-white">\1</strong>', item)
            item = re.sub(r'\*(.*?)\*', r'<em class="text-emerald-300">\1</em>', item)
            item = re.sub(r'`(.*?)`', r'<code class="font-mono text-xs bg-emerald-950 px-1.5 py-0.5 rounded text-amber-300">\1</code>', item)
            out.append(f'<li class="text-xs md:text-sm text-slate-300 ml-5 list-disc my-1">{item}</li>')
        elif line.startswith('**100g Matab'):
            title = line.replace('**', '')
            out.append(f'<h4 class="text-sm font-bold text-emerald-400 mt-4 mb-2 uppercase tracking-wide font-mono">{title}</h4>')
        elif line.strip() == '':
            continue
        else:
            p_text = re.sub(r'\*\*(.*?)\*\*', r'<strong class="text-white">\1</strong>', line)
            p_text = re.sub(r'\*(.*?)\*', r'<em class="text-emerald-300">\1</em>', p_text)
            p_text = re.sub(r'`(.*?)`', r'<code class="font-mono text-xs bg-emerald-950 px-1.5 py-0.5 rounded text-amber-300">\1</code>', p_text)
            out.append(f'<p class="text-xs md:text-sm text-slate-300 leading-relaxed my-2">{p_text}</p>')
            
    return '\n'.join(out)

html_body = md_to_html_blocks(md_content)

html_foot = """
  <footer class="mt-16 p-8 rounded-3xl bg-black/50 border border-emerald-900/50 text-center space-y-3">
    <div class="text-emerald-400 font-bold text-sm tracking-widest uppercase font-mono">ZAYVORA Matab™ • In-Clinic Extemporaneous Dispensary</div>
    <p class="text-xs text-slate-400">Architected by <strong>Hakeem Dr. Irfan Ashraf (B.U.M.S.)</strong> &bull; Strictly for Consulted Matab Patients</p>
  </footer>
</body>
</html>
"""

full_html = html_head + html_body + html_foot

with open('matab-dossier.html', 'w', encoding='utf-8') as f:
    f.write(full_html)

with open('docs/matab-dossier.html', 'w', encoding='utf-8') as f:
    f.write(full_html)

print("Matab HTML Dossier successfully created at matab-dossier.html and docs/matab-dossier.html")
