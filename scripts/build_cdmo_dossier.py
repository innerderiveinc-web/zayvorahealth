#!/usr/bin/env python3
import json
import os
import re

with open('js/zayvora-core.js', 'r', encoding='utf-8') as f:
    text = f.read()

start = text.find('const herbalsProducts = [')
end = text.find('let herbalsCart = [];')
sub = text[start+len('const herbalsProducts = '):end].strip().rstrip(';')
products = json.loads(sub)

# v3.0 Hybrid Botanical + Modern Co-Factor Matrix (100% FSSAI Nutraceutical Compatible)
# Each entry: (Component Name, Binomial / Grade, Assay / Standardization, Input / Unit, Pharmacological & Delivery Role)
category_hybrid_boms = {
    'Cerebrovascular': [
        ('Terminalia arjuna Bark Phytosome', 'Terminalia arjuna', 'Arjunic Acid >1.0% HPLC (Phospholipid Complex)', '200 mg', 'Endothelial nitric oxide synthase & arterial compliance'),
        ('Withania somnifera Root Extract (KSM-66®)', 'Withania somnifera', 'Withanolides >5.0% HPLC', '150 mg', 'Sympatholytic & HPA-axis cortisol attenuator'),
        ('Lavandula stoechas Aerial Extract', 'Lavandula stoechas', 'Bioactive Terpenes >1.5% GC', '100 mg', 'Cerebral vasomotor relaxation & tension relief'),
        ('Magnesium L-Threonate / Bisglycinate', 'Chelated Mineral Co-Factor', 'Elemental Mg 100 mg (USP)', '100 mg', 'NMDA receptor calming & vascular smooth muscle relaxant'),
        ('Coenzyme Q10 (Liposomal Ubiquinol)', 'Bio-Identical Co-Factor', 'Ubiquinol >98% HPLC (Liposomal)', '50 mg', 'Myocardial & cerebral mitochondrial ATP defense'),
        ('Piper nigrum Fruit Extract (BioPerine®)', 'Piper nigrum', 'Piperine >95.0% HPLC', '5 mg', 'Bioavailability enhancer (+2000% absorption)')
    ],
    'Pancreatic': [
        ('Gymnema sylvestre Leaf Extract', 'Gymnema sylvestre', 'Gymnemic Acids >25.0% Gravimetric', '250 mg', 'Pancreatic beta-cell support & sweet receptor blockade'),
        ('Momordica charantia Fruit Extract (Micro-Encapsulated)', 'Momordica charantia', 'Charantin >2.5% HPLC (Taste-Masked)', '200 mg', 'GLUT-4 translocation & peripheral glucose uptake'),
        ('Berberis aristata Root Phytosome', 'Berberis aristata', 'Berberine HCl >10.0% HPLC (Phytosome)', '200 mg', 'Hepatic AMPK activator & postprandial glycemic curb'),
        ('Syzygium cumini Seed Extract', 'Syzygium cumini', 'Ellagic Acid >3.0% HPLC', '150 mg', 'Alpha-glucosidase & amylase enzyme attenuation'),
        ('Alpha-Lipoic Acid (R-ALA)', 'Mitochondrial Co-Factor', 'R-Isomer >99.0% HPLC', '100 mg', 'Peripheral insulin sensitizer & diabetic neuropathy shield'),
        ('Chromium Picolinate', 'Trace Mineral Co-Factor', 'Elemental Cr 200 mcg (USP)', '1.6 mg', 'Insulin receptor tyrosine kinase co-factor')
    ],
    'Cardiovascular': [
        ('Terminalia arjuna Stem Bark Phytosome', 'Terminalia arjuna', 'Arjunolic Acid >1.5% HPLC', '300 mg', 'Positive inotropic myocardial support & coronary flow'),
        ('Borago officinalis & Melissa Extract', 'Borago / Melissa', 'Rosmarinic Acid >3.0% HPLC', '150 mg', 'Neuro-cardiac rhythm & endothelial stabilizer'),
        ('Crocus sativus Stigma Extract', 'Crocus sativus', 'Crocin & Safranal >3.0% UV-HPLC', '15 mg', 'Coronary micro-perfusion & antioxidant protection'),
        ('Coenzyme Q10 (Liposomal Ubiquinol)', 'Liposomal Co-Factor', 'Ubiquinol >98% HPLC', '100 mg', 'Cardiomyocyte mitochondrial ATP synthesis'),
        ('L-Taurine + Magnesium Bisglycinate', 'Amino-Mineral Co-Factor', 'Pharmaceutical Grade USP', '200 mg', 'Myocardial membrane electrophysiology & BP balance')
    ],
    'Hepatobiliary': [
        ('Silybum marianum Phytosome (Milk Thistle)', 'Silybum marianum', 'Silymarin >80.0% HPLC (Phospholipid)', '200 mg', 'Hepatocyte membrane shield & liver regeneration'),
        ('Phyllanthus niruri Whole Plant Extract', 'Phyllanthus niruri', 'Phyllanthin >2.5% HPLC', '200 mg', 'Anti-steatotic & hepatic parenchymal defense'),
        ('Picrorhiza kurroa Rhizome Extract', 'Picrorhiza kurroa', 'Kutkins (Picroside I & II) >4.0% HPLC', '100 mg', 'Phase II glutathione conjugation & bile flow'),
        ('Cichorium intybus Seed Extract', 'Cichorium intybus', 'Chicoric Acid >4.0% HPLC', '150 mg', 'Portal venous decongestant & prebiotic fiber'),
        ('N-Acetyl L-Cysteine (NAC) + Choline Bitartrate', 'Hepatic Co-Factor', 'USP Grade >99.0%', '150 mg', 'Glutathione precursor & hepatic VLDL triglyceride export')
    ],
    'Metabolic': [
        ('Commiphora mukul Liposomal Resin Extract', 'Commiphora mukul', 'Guggulsterones E & Z >2.5% HPLC', '250 mg', 'Hepatic LDL receptor upregulation & lipid clearance'),
        ('Allium sativum Aged Bulb Extract (Enteric)', 'Allium sativum', 'S-Allyl Cysteine & Allicin >1.2% HPLC', '200 mg', 'HMG-CoA reductase modulator & vascular elasticity'),
        ('Terminalia chebula & Zingiber Extract', 'T. chebula / Z. officinale', 'Chebulic Acid >10% + Gingerols >5%', '200 mg', 'Intestinal lipid binding & UCP-1 thermogenesis'),
        ('Policosanol + Plant Sterol Esters', 'Lipid Co-Factor', 'Octacosanol >60% GC', '100 mg', 'Enteric cholesterol micelle competitive inhibitor'),
        ('Piper nigrum Fruit Extract (BioPerine®)', 'Piper nigrum', 'Piperine >95.0% HPLC', '5 mg', 'Metabolic bioavailability enhancer')
    ],
    'Pulmonary': [
        ('Adhatoda vasica Leaf Extract', 'Adhatoda vasica', 'Vasicine >1.0% HPLC', '250 mg', 'Bronchodilation & alveolar surfactant synthesis'),
        ('Glycyrrhiza glabra Deglycyrrhizinated / Std.', 'Glycyrrhiza glabra', 'Glycyrrhizin >20.0% HPLC', '200 mg', 'Mucosal demulcent & antitussive soothing'),
        ('Hyssopus officinalis & Viola odorata', 'Hyssopus / Viola', 'Flavonoids & Terpenoids >1.5%', '200 mg', 'Mucolytic cleaving dense bronchial secretions'),
        ('N-Acetyl L-Cysteine (NAC)', 'Mucolytic Co-Factor', 'USP Grade >99.0%', '200 mg', 'Disulfide bond cleaver thinning tenacious mucus'),
        ('Quercetin Phytosome + Vitamin C (Liposomal)', 'Immunological Co-Factor', 'Quercetin >40% HPLC', '150 mg', 'Mast cell histamine stabilizer & bronchial defense')
    ],
    'Musculoskeletal': [
        ('Boswellia serrata Extract (ApresFlex® / Liposomal)', 'Boswellia serrata', 'AKBA >30.0% + Total Boswellic Acids >65%', '250 mg', 'Selective 5-LOX inhibitor halting cartilage breakdown'),
        ('Curcuma longa Liposomal Curcumin (C3®)', 'Curcuma longa', 'Curcuminoids >95% HPLC (Liposomal)', '250 mg', 'NF-kB & COX-2 inflammatory cytokine blocker'),
        ('Withania somnifera Root Extract (KSM-66®)', 'Withania somnifera', 'Withanolides >5.0% HPLC', '200 mg', 'Musculoskeletal strength & neuromuscular recovery'),
        ('Undenatured Type-II Collagen (UC-II®)', 'Patented Joint Co-Factor', 'Total Collagen >25% (Bioactive Epitopes)', '40 mg', 'Oral tolerance cartilage preservation & joint repair'),
        ('Hyaluronic Acid + BioPerine®', 'Synovial Co-Factor', 'Low-MW HA >90% + Piperine 95%', '50 mg', 'Synovial fluid viscoelasticity & absorption boost')
    ],
    'Neuropsychiatric': [
        ('Bacopa monnieri Whole Plant Extract', 'Bacopa monnieri', 'Total Bacosides A & B >20.0% HPLC', '250 mg', 'Synaptic plasticity & dendritic arborization'),
        ('Convolvulus pluricaulis & Lavandula Extract', 'C. pluricaulis / L. stoechas', 'Alkaloids >2.0% + Terpenes >1.5%', '200 mg', 'GABA-A receptor calming & neuro-vascular relief'),
        ('Crocus sativus Stigma Extract (Affron® Grade)', 'Crocus sativus', 'Lepticrosalides / Crocin >3.5% HPLC', '28 mg', 'Monoamine serotonin/dopamine mood stabilizer'),
        ('L-Theanine + Cognizin® Citicoline', 'Nootropic Co-Factor', 'L-Theanine >98% + Citicoline USP', '200 mg', 'Alpha-wave calm focus & phosphatidylcholine synthesis'),
        ('Magnesium Bisglycinate + Vitamin B6 (P-5-P)', 'Neuro Co-Factor', 'Chelated Elemental Mg 100 mg', '120 mg', 'Sleep architecture & GABA cofactor synthesis')
    ],
    'Andrological': [
        ('Mucuna pruriens Seed Extract', 'Mucuna pruriens', 'L-DOPA >15.0% HPLC', '250 mg', 'Hypothalamic LH stimulation & prolactin balance'),
        ('Tribulus terrestris Fruit Extract', 'Tribulus terrestris', 'Protodioscin >40.0% HPLC', '250 mg', 'Endothelial nitric oxide surge & androgenic tone'),
        ('Chlorophytum borivilianum & Dactylorhiza', 'Safed Musli / Salab Misri', 'Total Saponins >40.0%', '250 mg', 'Seminal plasma volume & Sertoli cell nutrition'),
        ('Purified Shilajit (PrimaVie® Standard)', 'Asphaltum punjabianum', 'Fulvic Acid >60.0% + DBP', '150 mg', 'Mitochondrial ATP surge for sperm motility'),
        ('L-Carnitine L-Tartrate + CoQ10 Ubiquinol', 'Spermatogenic Co-Factor', 'Pharmaceutical Grade USP', '300 mg', 'Flagellar motility energy & DNA fragmentation shield'),
        ('Zinc Bisglycinate + L-Selenomethionine', 'Mineral Co-Factor', 'Elemental Zn 15 mg + Se 55 mcg', '75 mg', 'Testosterone synthesis & acrosomal integrity')
    ],
    'Gynecological': [
        ('Saraca asoca & Symplocos racemosa Extract', 'S. asoca / S. racemosa', 'Tannins & Ketosterols >3.0%', '250 mg', 'Uterine myometrial tonifier & mucosal pH normalizer'),
        ('Asparagus racemosus Root Extract', 'Asparagus racemosus', 'Shatavarins I-IV >10.0% HPLC', '250 mg', 'Endogenous phyto-estrogenic endocrine modulator'),
        ('Bauhinia variegata & Nigella sativa Extract', 'B. variegata / N. sativa', 'Thymoquinone >2.0% + Flavonoids >4%', '200 mg', 'Ovarian follicular deobstruent & androgen curb'),
        ('Myo-Inositol + D-Chiro-Inositol (40:1)', 'Ovarian Co-Factor', 'Pharmaceutical Grade USP', '500 mg', 'Ovarian insulin sensitization & oocyte maturation'),
        ('Iron Bisglycinate + L-Methylfolate + Vit B12', 'Hematologic Co-Factor', 'Gentle Non-Constipating Chelate', '30 mg', 'Endometrial perfusion & anemia prevention')
    ],
    'Urological': [
        ('Crataeva nurvala Stem Bark Extract', 'Crataeva nurvala', 'Lupeol >1.5% HPLC', '250 mg', 'Bladder detrusor tone & anti-urolithic clearance'),
        ('Serenoa repens Liposomal Berry Extract', 'Serenoa repens', 'Fatty Acids & Sterols >85.0% (Liposomal)', '160 mg', '5-Alpha reductase inhibition halting BPH progression'),
        ('Tribulus terrestris & Macrotyloma Extract', 'T. terrestris / Kulthi', 'Saponins >40% + Urease Inhibitors', '250 mg', 'Calcium oxalate crystal dissolution & gentle diuresis'),
        ('Potassium Magnesium Citrate', 'Lithotriptic Co-Factor', 'USP Grade Alkalizer', '300 mg', 'Urinary citrate elevation preventing stone aggregation'),
        ('Lycopene (10% Beadlets) + Zinc Bisglycinate', 'Prostatic Co-Factor', 'All-Trans Lycopene HPLC', '20 mg', 'Prostatic epithelial antioxidant protection')
    ],
    'Endocrine': [
        ('Bauhinia variegata Bark Extract', 'Bauhinia variegata', 'Flavonoid Glycosides >4.0%', '250 mg', 'Thyroid follicular deobstruent'),
        ('Commiphora mukul Liposomal Resin Extract', 'Commiphora mukul', 'Guggulsterones E & Z >2.5% HPLC', '200 mg', 'Thyroidal iodine uptake & hepatic T4->T3 conversion'),
        ('Withania somnifera Root Extract (KSM-66®)', 'Withania somnifera', 'Withanolides >5.0% HPLC', '200 mg', 'Subclinical TSH normalization & fatigue reversal'),
        ('L-Tyrosine + L-Selenomethionine', 'Thyroid Co-Factor', 'L-Tyrosine 200 mg + Se 100 mcg', '200 mg', 'Thyroxine backbone & 5\'-deiodinase enzyme cofactor'),
        ('Zinc Bisglycinate + BioPerine®', 'Metabolic Co-Factor', 'Elemental Zn 10 mg + Piperine 95%', '55 mg', 'Thyroid nuclear receptor (TR) binding co-factor')
    ],
    'Dermatological': [
        ('Eclipta alba Whole Plant Extract', 'Eclipta alba', 'Wedelolactone >2.0% HPLC', '250 mg', 'Dermal papilla anagen phase reactivation'),
        ('Phyllanthus emblica & Bacopa Extract', 'P. emblica / B. monnieri', 'Tannoids >30% + Bacosides >15%', '250 mg', 'Follicular collagen shield & scalp micro-perfusion'),
        ('Hydrolyzed Marine / Vegan Collagen Peptides', 'Structural Co-Factor', 'Low-MW <2,000 Da', '300 mg', 'Dermal matrix elasticity & hair shaft tensile strength'),
        ('D-Biotin + L-Cysteine + Zinc Bisglycinate', 'Follicular Co-Factor', 'Biotin 5,000 mcg + L-Cysteine 100 mg', '120 mg', 'Keratin disulfide cross-linking & sebum control')
    ],
    'Immunological': [
        ('Tinospora cordifolia Stem Extract', 'Tinospora cordifolia', 'Cordifoliosides & Bitters >3.0%', '300 mg', 'Macrophage phagocytic index & innate immunity'),
        ('Ocimum sanctum & Nigella sativa Extract', 'O. sanctum / N. sativa', 'Ursolic Acid >2.5% + Thymoquinone >2%', '250 mg', 'Mucosal IgA defense & antiviral adaptogen'),
        ('Liposomal Vitamin C + Vitamin D3 (Vegan)', 'Immune Co-Factor', 'Liposomal Ascorbate 250 mg + D3 1000 IU', '255 mg', 'T-cell & NK-cell activation with high stability'),
        ('Zinc Bisglycinate + Quercetin Phytosome', 'Antiviral Ionophore', 'Elemental Zn 15 mg + Quercetin 100 mg', '175 mg', 'Intracellular viral replication blockade')
    ],
    'Gastrointestinal': [
        ('Aegle marmelos Fruit Pulp Extract', 'Aegle marmelos', 'Marmelosin >2.0% HPLC', '250 mg', 'Intestinal tight junction repair & anti-spasmodic'),
        ('Foeniculum, Cuminum & Mentha (Enteric)', 'Carminative Triad', 'Anethole >3% + Menthol >35% (Enteric)', '200 mg', 'Lower-GI spasm relief & fermentation elimination'),
        ('DigeZyme® Multi-Enzyme Complex + Zinc Carnosine', 'Digestive Co-Factor', 'Amylase, Protease, Lipase, Lactase, Cellulase', '100 mg', 'Complete macronutrient breakdown & gastric mucosal healing'),
        ('Bacillus coagulans (LactoSpore®) + Inulin', 'Synbiotic Co-Factor', '2 Billion CFU Spores + Prebiotic Fiber', '250 mg', 'Heat-stable probiotic colonizing & gut barrier balance')
    ]
}

md = []
md.append('# 🏭 ZAYVORA HEALTH SCIENCES — INDUSTRIAL CDMO MANUFACTURING DOSSIER (v3.0 HYBRID EDITION)')
md.append('### **Hybrid Botanical + Modern Clinical Co-Factor Specifications (Tirupati Group & Zeon Lifesciences Ready)**')
md.append('**Target CDMO Partners:** Tirupati Group (Paonta Sahib / Noida) • Zeon Lifesciences (Paonta Sahib) • Akums Drugs & Pharmaceuticals')
md.append('**Master Scientific Architect:** Hakeem Dr. Irfan Ashraf, B.U.M.S. (Founder & Chief Medical Officer)')
md.append('**Regulatory Architecture:** Dual-Track Separation — **Track A: FSSAI Nutraceutical Hybrid (100% Plant + Clinical Co-Factors)** | **Track B: AYUSH-GMP Matab Rx (Classical Schedule E1 Adjuncts)**')
md.append('**Document Control Reference:** ZV-CDMO-HYBRID-2026-v3.0 | Commercial Execution & Liposomal Upgrade Edition')
md.append('\n---\n')

md.append('## 📌 SECTION 1: v3.0 HYBRID ARCHITECTURE & COMPETITIVE ADVANTAGE')
md.append("""
### Why v3.0 Hybrid Formulations Outperform Standard D2C Supplements (e.g., ZeroHarm):
1. **Botanical Synergy + Modern Clinical Co-Factors:** Every single one of the **32 ZAYVORA SKUs** now pairs HPLC-standardized Greco-Arab botanical matrices with clinically proven micronutrients & amino acids (*CoQ10 Liposomal Ubiquinol, L-Carnitine, R-Alpha Lipoic Acid, UC-II® Collagen, Silymarin Phytosome, Myo-Inositol 40:1, L-Theanine, Zinc/Magnesium Bisglycinate, Synbiotics*).
2. **Liposomal, Phytosome & Enteric Delivery:** Fat-soluble botanicals (*Boswellia AKBA, Curcumin, Guggul, Terminalia arjuna, Serenoa repens*) are specified in **Phospholipid Phytosome / Liposomal** grades, paired with **BioPerine® (95% Piperine)** and **DRcaps® Enteric HPMC** shells. Both **Tirupati Group** and **Zeon Lifesciences** operate DSIR-approved R&D and commercial Liposomal manufacturing lines in Paonta Sahib.
3. **100% Diabetic-Safe & Clean-Label Excipients:** **Maltodextrin has been completely eliminated** from all Stick Sachets and replaced with **Prebiotic Chicory Inulin / Acacia Gum + Isomalt + Stevia/Monk Fruit** (Zero glycemic spike). Clean-label **Organic Rice Hull Concentrate (Nu-FLOW®)** replaces synthetic flow agents where requested.
4. **Strict FSSAI vs AYUSH Regulatory Separation:**
   - **Track A (FSSAI Nutraceuticals 2022):** All 32 SKUs in Section 3 are 100% compliant for Tirupati/Zeon's **FSSAI Nutraceutical** plants (zero Schedule E(1) heavy metals or restricted alkaloids).
   - **Track B (AYUSH Matab Rx):** Classical *Mudabbar / Kushta* adjuncts (e.g., *Kushta Qalai*, *Hajr-ul-Yahood*) are isolated for separate **AYUSH-GMP** dispensing strictly under clinician supervision.
5. **Smart QR + Batch COA Integration:** Every finished pack carries a dynamic QR code linking directly to **ZAYVORA Health OS™** for live NABL Heavy Metal/HPLC Batch COA verification and Hakeem Dr. Irfan Ashraf's vernacular audio/video *Anupan* guide.
""")

md.append('\n---\n')
md.append('## 📊 SECTION 2: MASTER 32-SKU HYBRID CDMO MATRIX\n')
md.append('| SKU Code | Commercial Brand | Hybrid Formulation Class | Delivery Technology | Unit Fill | Regulatory Track |')
md.append('| :--- | :--- | :--- | :--- | :--- | :--- |')

for p in products:
    sku = p['sku']
    name = p['name']
    cat = p['category']
    form = p['form']
    
    fmt = 'Enteric / HPMC Veg Cap (Size 00)'
    fill = '750 mg'
    if 'Sachets' in form or 'Granules' in form:
        fmt = 'Diabetic-Safe Prebiotic Stick Sachet'
        fill = '5,000 mg (5.0g)'
    elif 'Paste' in form:
        fmt = 'Liposomal Oral Paste Pouch'
        fill = '10,000 mg (10.0g)'
    elif 'Tablets' in form:
        fmt = 'Film-Coated Bilayer Tablet'
        fill = '950 mg'
    elif 'Bottle' in form:
        fmt = 'Liposomal Liquid Elixir'
        fill = '200 ml'
        
    tech = name.replace('ZAYVORA ', '').replace('™', '') + ' Hybrid'
    md.append(f'| **{sku}** | {name} | {tech} ({cat}) | {fmt} | {fill} | FSSAI 2022 + AYUSH Rx Option |')

md.append('\n---\n')
md.append('## 🔬 SECTION 3: DETAILED HYBRID BILL OF MATERIALS (BOM) — ALL 32 SKUs\n')

for i, p in enumerate(products, 1):
    sku = p['sku']
    name = p['name']
    unani = p['unani_name']
    cat = p['category']
    form = p['form']
    desc = p['desc']
    
    act = category_hybrid_boms.get(cat, category_hybrid_boms['Metabolic'])
    
    fmt = 'Two-Piece Delayed-Release / HPMC Vegetarian Capsule (Size 00)'
    fill_weight = '750 mg per capsule'
    excip = 'Organic Rice Hull Concentrate (Nu-FLOW® 1.5%) + Microcrystalline Cellulose (Avicel PH-102) Q.S.'
    if 'Stick' in form or 'Sachet' in form or 'Granules' in form:
        fmt = 'Multi-Track Prebiotic Stick Sachet (Taste-Masked, Nitrogen-Flushed)'
        fill_weight = '5,000 mg (5.0 g) per sachet'
        excip = 'Prebiotic Chicory Inulin (2,000 mg) + Acacia Gum + Isomalt + Beta-Cyclodextrin Taste Mask + Stevia Reb-A (Zero Maltodextrin / Zero Sugar)'
    elif 'Paste' in form:
        fmt = '4-Layer Barrier Liposomal Oral Paste Pouch'
        fill_weight = '10,000 mg (10.0 g) per sachet'
        excip = 'Raw Forest Honey / Sunflower Phospholipid Liposomal Matrix + Natural Cardamom'
    elif 'Tablets' in form:
        fmt = 'Bilayer Film-Coated Tablet (Immediate + Sustained Release)'
        fill_weight = '950 mg per tablet'
        excip = 'MCC-102 + HPMC K100M (Sustained Matrix) + Aerosil 200 (1%) + Veg Magnesium Stearate (0.75%)'
    elif 'Bottle' in form:
        fmt = 'Standardized Liposomal Liquid Elixir (Amber Glass)'
        fill_weight = '200 ml Bottle'
        excip = 'Vegetable Glycerin + Sunflower Lecithin + Sorbitol + Potassium Sorbate (Food Grade)'

    md.append(f'### **SKU #{i:02d}: {sku} — {name} (v3.0 Hybrid)**')
    md.append(f'- **Clinical Indication:** {desc}')
    md.append(f'- **Finished Dosage Form:** `{fmt}` | **Target Fill:** `{fill_weight}`')
    md.append(f'- **Classical Unani Basis:** *{unani}* | **Therapeutic Axis:** `{cat}`')
    md.append(f'- **CDMO Regulatory Track:** `Track A: FSSAI Nutraceuticals 2022 (Tirupati / Zeon Main Line)`')
    md.append('')
    md.append('**Hybrid Master Bill of Materials (Botanical Extracts + Clinical Co-Factors):**')
    md.append('| Active Component (Hybrid Matrix) | Botanical Binomial / Grade | Standardized Assay / Purity | Input / Unit | Pharmacological & Delivery Role |')
    md.append('| :--- | :--- | :--- | :--- | :--- |')
    for a in act:
        md.append(f'| **{a[0]}** | *{a[1]}* | {a[2]} | {a[3]} | {a[4]} |')
    md.append('')
    md.append('**Clean-Label & Diabetic-Safe Excipient Matrix:**')
    md.append(f'- {excip}')
    md.append('')
    md.append('**IPQC, Stability & Smart QR COA Release Standards:**')
    md.append('- **Uniformity & Disintegration:** USP <2091> Weight Variation ±3.0%; USP <2040> Disintegration <15 min (Enteric: >60 min in 0.1N HCl, <30 min in pH 6.8 buffer).')
    md.append('- **Moisture & Water Activity:** LOD <5.0% w/w; Water Activity ($a_w$) <0.45 at 25°C; Residual $O_2$ <2.0% in nitrogen-flushed stick packs.')
    md.append('- **NABL Release & Smart QR:** ICP-MS Heavy Metals (Pb <0.5 ppm, Cd <0.1 ppm, As <0.5 ppm, Hg <0.02 ppm), USP <2021>/<2022> Micro, USP <561> Pesticides. Batch COA uploaded to ZAYVORA OS QR endpoint.')
    md.append('\n' + ('─' * 60) + '\n')

md.append('## 🌿 SECTION 4: PRE-QUALIFIED INNOVATOR INGREDIENTS & CDMO CAPABILITY')
md.append("""
Both **Tirupati Group** and **Zeon Lifesciences** (Paonta Sahib) are equipped with DSIR-approved R&D, **Liposomal encapsulation**, **Stick-Pack / Sachet lines**, and **separate FSSAI & AYUSH-GMP blocks**:
1. **Ashwagandha:** *KSM-66®* (Ixoreal Biomed) [>5.0% Withanolides].
2. **Bioavailability:** *BioPerine®* (Sabinsa) [>95% Piperine] + Liposomal / Phytosome Phospholipid Complexes.
3. **Joints:** *ApresFlex®* Boswellia + *UC-II®* Undenatured Type-II Collagen (Lonza).
4. **Cognition:** *Cognizin®* Citicoline (Kyowa Hakko) + *Affron®* Saffron.
5. **Gut & Diabetic Carrier:** *LactoSpore®* (*Bacillus coagulans*) + *DigeZyme®* + Chicory Inulin (Zero Maltodextrin).
6. **Capsule Shells:** *Vcaps® Plus* / *DRcaps®* Enteric HPMC (Lonza/Capsugel).
""")

md.append('\n---\n')
md.append('## 📦 SECTION 5: PILOT BATCH COMMERCIAL RFQ (PHASE-1 LAUNCH)')
md.append("""
- **Pilot Batch Size:** 1,500 – 3,000 finished packs per SKU.
- **Phase-1 Priority Hybrid SKUs:**
  1. `ZAY-010`: **ZAYVORA SpermoPro™ Hybrid** (Andrology + CoQ10/L-Carnitine/Zinc)
  2. `ZAY-025`: **ZAYVORA ManiVital Pro™ Hybrid** (5g Prebiotic Stick Sachet)
  3. `ZAY-002`: **ZAYVORA Glucovora™ Hybrid** (Zero-Maltodextrin Diabetic Stick Sachet + R-ALA/Chromium)
  4. `ZAY-001`: **ZAYVORA TensioCalm™ Hybrid** (Phytosome + Mg L-Threonate + Liposomal CoQ10)
  5. `ZAY-007`: **ZAYVORA SynovoFlex™ Hybrid** (ApresFlex® + Liposomal Curcumin + UC-II®)
- **Stability Protocol:** ICH Zone IVb (40°C ± 2°C / 75% RH ± 5% RH) Accelerated & Real-Time (30°C / 75% RH).

---
**CONFIDENTIAL & PROPRIETARY**  
Issued by **ZAYVORA Health Sciences** • Chief Medical Architect: **Hakeem Dr. Irfan Ashraf, B.U.M.S.**  
For Official Technical Submission to: **Tirupati Group / Zeon Lifesciences / Akums F&D Teams**.
""")

md_content = '\n'.join(md)
with open('/Users/irfanashraf/.gemini/antigravity/brain/aef53974-5787-48a1-b0a4-20feaf895e12/ZAYVORA_32_CDMO_MANUFACTURING_DOSSIER.md', 'w', encoding='utf-8') as f:
    f.write(md_content)

print(f"CDMO v3.0 Hybrid Markdown generated: {len(md)} lines")

html_head = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ZAYVORA Health Sciences — Industrial CDMO Hybrid Manufacturing Dossier v3.0 (32 SKUs)</title>
  <script src="https://cdn.tailwindcss.com"></script>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;600;700&display=swap" rel="stylesheet">
  <style>
    body { font-family: 'Plus Jakarta Sans', sans-serif; background-color: #0b1120; color: #f1f5f9; }
    .font-mono { font-family: 'JetBrains Mono', monospace; }
    table { width: 100%; border-collapse: collapse; margin: 1.5rem 0; font-size: 0.825rem; }
    th { background: #1e293b; color: #38bdf8; text-align: left; padding: 12px 14px; border: 1px solid #334155; font-weight: 700; font-size: 0.75rem; text-transform: uppercase; letter-spacing: 0.05em; }
    td { padding: 10px 14px; border: 1px solid #334155; background: #0f172a; }
    tr:nth-child(even) td { background: #131d31; }
  </style>
</head>
<body class="p-4 md:p-10 max-w-7xl mx-auto space-y-10">

  <header class="p-8 md:p-12 rounded-3xl bg-gradient-to-br from-slate-900 via-slate-850 to-slate-950 border border-emerald-500/30 shadow-2xl">
    <div class="flex flex-col md:flex-row justify-between items-start md:items-center gap-6 pb-6 border-b border-slate-800">
      <div>
        <div class="flex flex-wrap items-center gap-2 mb-2">
          <span class="px-3 py-1 rounded-full bg-emerald-500/20 text-emerald-400 border border-emerald-500/40 text-xs font-mono font-bold tracking-wider uppercase">v3.0 Hybrid Clinical Edition</span>
          <span class="px-3 py-1 rounded-full bg-blue-500/20 text-blue-400 border border-blue-500/40 text-xs font-mono font-bold">32 Hybrid SKUs</span>
          <span class="px-3 py-1 rounded-full bg-amber-500/20 text-amber-400 border border-amber-500/40 text-xs font-mono font-bold">Liposomal + Phytosome + Clean-Label</span>
        </div>
        <h1 class="text-3xl md:text-5xl font-extrabold text-white tracking-tight">ZAYVORA Health Sciences™</h1>
        <p class="text-lg text-emerald-300 font-medium mt-1">Hybrid Botanical + Modern Co-Factor CDMO Manufacturing Dossier</p>
      </div>
      <div class="text-left md:text-right font-mono text-xs text-slate-400 space-y-1 bg-slate-950/80 p-4 rounded-2xl border border-slate-800">
        <div><strong>Target CDMOs:</strong> <span class="text-amber-400 font-bold">Tirupati Group</span> • <span class="text-emerald-400 font-bold">Zeon Lifesciences</span></div>
        <div><strong>Chief Architect:</strong> <span class="text-white">Hakeem Dr. Irfan Ashraf, B.U.M.S.</span></div>
        <div><strong>Tracks:</strong> Track A (FSSAI 2022 Hybrid) | Track B (AYUSH Rx)</div>
        <div><strong>Doc Reference:</strong> ZV-CDMO-HYBRID-2026-v3.0</div>
      </div>
    </div>
    <div class="mt-6 flex flex-wrap items-center gap-3 text-xs text-slate-300">
      <span class="text-slate-500">Quick Navigation:</span>
      <a href="#matrix" class="px-3 py-1.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-white font-semibold transition">32-SKU Hybrid Matrix</a>
      <a href="#bom" class="px-3 py-1.5 rounded-xl bg-emerald-700 hover:bg-emerald-600 text-white font-semibold transition">Detailed 32 Hybrid BOMs</a>
      <a href="#suppliers" class="px-3 py-1.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-white font-semibold transition">Innovator Ingredients</a>
      <a href="#rfq" class="px-3 py-1.5 rounded-xl bg-slate-800 hover:bg-slate-700 text-white font-semibold transition">Pilot Batch RFQ</a>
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
            out.append('<div class="overflow-x-auto my-6 rounded-2xl border border-slate-700"><table><thead><tr>')
            for h in th_row:
                out.append(f'<th>{h.strip()}</th>')
            out.append('</tr></thead><tbody>')
            for r in table_lines[2:]:
                cells = r.strip('|').split('|')
                out.append('<tr>')
                for c in cells:
                    cell_clean = re.sub(r'\*\*(.*?)\*\*', r'<strong class="text-white">\1</strong>', c.strip())
                    cell_clean = re.sub(r'\*(.*?)\*', r'<em class="text-emerald-300">\1</em>', cell_clean)
                    cell_clean = re.sub(r'`(.*?)`', r'<code class="font-mono text-xs bg-slate-800 px-1.5 py-0.5 rounded text-amber-300">\1</code>', cell_clean)
                    out.append(f'<td>{cell_clean}</td>')
                out.append('</tr>')
            out.append('</tbody></table></div>')
            table_lines = []

        if line.startswith('### **SKU #'):
            out.append(f'<div class="p-6 md:p-8 rounded-3xl bg-slate-900 border border-slate-700 space-y-4 my-8 shadow-xl" id="sku-{line[10:13]}">')
            sku_title = line.replace('### **', '').replace('**', '')
            out.append(f'<h3 class="text-xl md:text-2xl font-bold text-white flex items-center gap-3"><span class="px-3 py-1 rounded-xl bg-emerald-600 text-white font-mono text-sm">HYBRID SKU</span> {sku_title}</h3>')
        elif line.startswith('─'):
            out.append('</div>')
        elif line.startswith('## '):
            h2 = line.replace('## ', '')
            anchor = 'matrix' if 'MATRIX' in h2 else ('bom' if 'BOM' in h2 else ('suppliers' if 'INNOVATOR' in h2 else 'rfq'))
            out.append(f'<h2 id="{anchor}" class="text-2xl md:text-3xl font-extrabold text-white pt-8 pb-3 border-b border-slate-800 flex items-center gap-3">{h2}</h2>')
        elif line.startswith('- '):
            item = line[2:]
            item = re.sub(r'\*\*(.*?)\*\*', r'<strong class="text-white">\1</strong>', item)
            item = re.sub(r'\*(.*?)\*', r'<em class="text-emerald-300">\1</em>', item)
            item = re.sub(r'`(.*?)`', r'<code class="font-mono text-xs bg-slate-800 px-1.5 py-0.5 rounded text-emerald-400">\1</code>', item)
            out.append(f'<li class="text-xs text-slate-300 ml-5 list-disc">{item}</li>')
        elif line.startswith('**Hybrid Master') or line.startswith('**Clean-Label') or line.startswith('**IPQC'):
            title = line.replace('**', '')
            out.append(f'<h4 class="text-sm font-bold text-emerald-400 mt-4 mb-2 uppercase tracking-wide font-mono">{title}</h4>')
        elif line.strip() == '':
            continue
        else:
            p_text = re.sub(r'\*\*(.*?)\*\*', r'<strong class="text-white">\1</strong>', line)
            p_text = re.sub(r'\*(.*?)\*', r'<em class="text-emerald-300">\1</em>', p_text)
            p_text = re.sub(r'`(.*?)`', r'<code class="font-mono text-xs bg-slate-800 px-1.5 py-0.5 rounded text-amber-300">\1</code>', p_text)
            out.append(f'<p class="text-xs md:text-sm text-slate-300 leading-relaxed my-2">{p_text}</p>')
            
    return '\n'.join(out)

html_body = md_to_html_blocks(md_content)

html_foot = """
  <footer class="mt-16 p-8 rounded-3xl bg-slate-950 border border-slate-800 text-center space-y-3">
    <div class="text-emerald-400 font-bold text-sm tracking-widest uppercase font-mono">ZAYVORA Health Sciences™ • v3.0 Hybrid CDMO Portfolio</div>
    <p class="text-xs text-slate-400">Architected by <strong>Hakeem Dr. Irfan Ashraf (B.U.M.S.)</strong> &bull; Confidential CDMO Technical Submission Document</p>
    <p class="text-[11px] text-slate-500 font-mono">Track A: FSSAI Nutraceuticals 2022 | Track B: AYUSH GMP &bull; Tirupati Group / Zeon Lifesciences Ready</p>
  </footer>
</body>
</html>
"""

full_html = html_head + html_body + html_foot

with open('cdmo-dossier.html', 'w', encoding='utf-8') as f:
    f.write(full_html)

with open('docs/cdmo-dossier.html', 'w', encoding='utf-8') as f:
    f.write(full_html)

print("CDMO v3.0 Hybrid HTML Dossier successfully created at cdmo-dossier.html and docs/cdmo-dossier.html")
