#!/usr/bin/env python3
"""
Syncs v3.0 Hybrid Formulations cleanly into:
1. Frontend `herbalsProducts` in js/zayvora-core.js (Patient-safe: highlights hero botanicals + clinical co-factors + modern delivery without exposing internal manufacturing excipient % trade secrets).
2. Backend `MASTER_PRODUCTS` in services/knowledge/app/data/products_master.py (Doctor/Clinical CDSS & Internal Formulary).
"""
import json
import sys
import os

sys.path.insert(0, os.path.abspath('.'))
from services.knowledge.app.data.products_master import MASTER_PRODUCTS

# Axis-level v3.0 Hybrid Co-Factors & Patient-Safe Highlights
axis_cofactors = {
    'CEREBROVASCULAR': {
        'label': 'Arjuna Phytosome + KSM-66® + Liposomal CoQ10 + Mg L-Threonate',
        'form': 'Delayed-Release / Enteric HPMC Veg Capsules (60 Caps)',
        'ingredients': [
            {'ingredient': 'Coenzyme Q10 (Liposomal Ubiquinol)', 'amount_mg': 50, 'standardization': 'Ubiquinol >98% HPLC (Liposomal)'},
            {'ingredient': 'Magnesium L-Threonate / Bisglycinate', 'amount_mg': 100, 'standardization': 'Chelated Elemental Mg (USP)'},
        ]
    },
    'PANCREATIC': {
        'label': 'Gurmar + Berberine Phytosome + R-Alpha Lipoic Acid + Chromium (Zero-Sugar Prebiotic)',
        'form': 'Diabetic-Safe Prebiotic Stick Sachets (30 x 5g, Zero Maltodextrin)',
        'ingredients': [
            {'ingredient': 'Alpha-Lipoic Acid (R-ALA)', 'amount_mg': 100, 'standardization': 'R-Isomer >99% HPLC'},
            {'ingredient': 'Chromium Picolinate', 'amount_mg': 1.6, 'standardization': 'Elemental Cr 200 mcg (USP)'},
        ]
    },
    'CARDIOVASCULAR': {
        'label': 'Arjuna Phytosome + Saffron + Liposomal CoQ10 + L-Taurine + Mg Bisglycinate',
        'form': 'Liposomal Oral Paste / Prebiotic Stick Sachets (30 x 5g)',
        'ingredients': [
            {'ingredient': 'Coenzyme Q10 (Liposomal Ubiquinol)', 'amount_mg': 100, 'standardization': 'Ubiquinol >98% HPLC'},
            {'ingredient': 'L-Taurine + Magnesium Bisglycinate', 'amount_mg': 200, 'standardization': 'Pharmaceutical Grade USP'},
        ]
    },
    'HEPATOBILIARY': {
        'label': 'Silymarin 80% Phytosome + Bhumi Amla + Kutki + NAC + Choline Bitartrate',
        'form': 'Enteric HPMC Veg Capsules (Alu-Alu Blister, 60 Caps)',
        'ingredients': [
            {'ingredient': 'Silybum marianum Phytosome (Milk Thistle)', 'amount_mg': 200, 'standardization': 'Silymarin >80% HPLC (Phospholipid)'},
            {'ingredient': 'N-Acetyl L-Cysteine (NAC) + Choline Bitartrate', 'amount_mg': 150, 'standardization': 'USP Grade >99%'},
        ]
    },
    'METABOLIC': {
        'label': 'Liposomal Guggul + Aged Garlic + Policosanol + Plant Sterols',
        'form': 'Enteric HPMC Veg Capsules (Alu-Alu Blister, 60 Caps)',
        'ingredients': [
            {'ingredient': 'Policosanol + Plant Sterol Esters', 'amount_mg': 100, 'standardization': 'Octacosanol >60% GC'},
        ]
    },
    'PULMONARY': {
        'label': 'Vasaka + Licorice + N-Acetyl Cysteine (NAC) + Quercetin Phytosome',
        'form': 'Taste-Masked Prebiotic Stick Sachets (30 x 5g)',
        'ingredients': [
            {'ingredient': 'N-Acetyl L-Cysteine (NAC)', 'amount_mg': 200, 'standardization': 'USP Grade >99%'},
            {'ingredient': 'Quercetin Phytosome + Liposomal Vitamin C', 'amount_mg': 150, 'standardization': 'Quercetin >40% HPLC'},
        ]
    },
    'MUSCULOSKELETAL': {
        'label': 'ApresFlex® Boswellia + Liposomal Curcumin C3® + UC-II® Collagen + Hyaluronic Acid',
        'form': 'Prebiotic Stick Sachets (30 x 5g, Zero Maltodextrin)',
        'ingredients': [
            {'ingredient': 'Curcuma longa Liposomal Curcumin (C3®)', 'amount_mg': 250, 'standardization': 'Curcuminoids >95% HPLC (Liposomal)'},
            {'ingredient': 'Undenatured Type-II Collagen (UC-II®)', 'amount_mg': 40, 'standardization': 'Bioactive Collagen Epitopes >25%'},
            {'ingredient': 'Hyaluronic Acid (Low-MW)', 'amount_mg': 45, 'standardization': 'Purity >90%'},
        ]
    },
    'NEUROPSYCHIATRIC': {
        'label': 'Brahmi + Affron® Saffron + L-Theanine + Cognizin® Citicoline + Mg Bisglycinate',
        'form': 'Delayed-Release HPMC Veg Capsules (60 Caps)',
        'ingredients': [
            {'ingredient': 'L-Theanine + Cognizin® Citicoline', 'amount_mg': 200, 'standardization': 'L-Theanine >98% + Citicoline USP'},
            {'ingredient': 'Magnesium Bisglycinate + Vitamin B6 (P-5-P)', 'amount_mg': 120, 'standardization': 'Chelated Elemental Mg 100 mg'},
        ]
    },
    'ANDROLOGICAL': {
        'label': 'Mucuna 15% L-DOPA + Tribulus 45% + PrimaVie® Shilajit + CoQ10 + L-Carnitine + Zinc',
        'form': 'Liposomal Paste Pouches / Prebiotic Stick Sachets (30 Units)',
        'ingredients': [
            {'ingredient': 'L-Carnitine L-Tartrate + CoQ10 Ubiquinol', 'amount_mg': 300, 'standardization': 'Pharmaceutical Grade USP'},
            {'ingredient': 'Zinc Bisglycinate + L-Selenomethionine', 'amount_mg': 75, 'standardization': 'Elemental Zn 15 mg + Se 55 mcg'},
        ]
    },
    'GYNECOLOGICAL': {
        'label': 'Ashok + Shatavar + Kalonji + Myo-Inositol & D-Chiro-Inositol (40:1) + Iron Bisglycinate',
        'form': 'Prebiotic Stick Sachets / Bilayer Tablets',
        'ingredients': [
            {'ingredient': 'Myo-Inositol + D-Chiro-Inositol (40:1)', 'amount_mg': 500, 'standardization': 'Pharmaceutical Grade USP'},
            {'ingredient': 'Iron Bisglycinate + L-Methylfolate + Vit B12', 'amount_mg': 30, 'standardization': 'Gentle Non-Constipating Chelate'},
        ]
    },
    'UROLOGICAL': {
        'label': 'Varuna + Liposomal Saw Palmetto + Potassium Mg Citrate + Lycopene + Zinc',
        'form': 'Enteric HPMC Veg Capsules / Prebiotic Stick Sachets',
        'ingredients': [
            {'ingredient': 'Potassium Magnesium Citrate', 'amount_mg': 300, 'standardization': 'USP Grade Urinary Alkalizer'},
            {'ingredient': 'Lycopene (10% Beadlets) + Zinc Bisglycinate', 'amount_mg': 20, 'standardization': 'All-Trans Lycopene HPLC'},
        ]
    },
    'ENDOCRINE': {
        'label': 'Kachnar + Liposomal Guggul + KSM-66® Ashwagandha + L-Tyrosine + Selenium + Zinc',
        'form': 'Delayed-Release HPMC Veg Capsules (60 Caps)',
        'ingredients': [
            {'ingredient': 'L-Tyrosine + L-Selenomethionine', 'amount_mg': 200, 'standardization': 'L-Tyrosine 200 mg + Se 100 mcg'},
            {'ingredient': 'Zinc Bisglycinate', 'amount_mg': 50, 'standardization': 'Elemental Zn 10 mg'},
        ]
    },
    'DERMATOLOGICAL': {
        'label': 'Bhringraj + Amla + Hydrolyzed Collagen Peptides + D-Biotin 5000mcg + L-Cysteine + Zinc',
        'form': 'Prebiotic Stick Sachets (30 x 5g)',
        'ingredients': [
            {'ingredient': 'Hydrolyzed Collagen Peptides (<2000 Da)', 'amount_mg': 300, 'standardization': 'Low-MW Bioavailable Peptides'},
            {'ingredient': 'D-Biotin + L-Cysteine + Zinc Bisglycinate', 'amount_mg': 120, 'standardization': 'Biotin 5,000 mcg + L-Cysteine 100 mg'},
        ]
    },
    'IMMUNOLOGICAL': {
        'label': 'Giloy + Tulsi + Kalonji + Liposomal Vitamin C & D3 + Quercetin Phytosome + Zinc',
        'form': 'Prebiotic Stick Sachets / Enteric HPMC Capsules',
        'ingredients': [
            {'ingredient': 'Liposomal Vitamin C + Vegan Vitamin D3', 'amount_mg': 255, 'standardization': 'Liposomal Ascorbate 250 mg + D3 1000 IU'},
            {'ingredient': 'Zinc Bisglycinate + Quercetin Phytosome', 'amount_mg': 175, 'standardization': 'Elemental Zn 15 mg + Quercetin 100 mg'},
        ]
    },
    'GASTROINTESTINAL': {
        'label': 'Bael Giri + Enteric Mint/Fennel + DigeZyme® Multi-Enzyme + Zinc Carnosine + LactoSpore®',
        'form': 'Enteric HPMC Veg Capsules / Prebiotic Stick Sachets',
        'ingredients': [
            {'ingredient': 'DigeZyme® Multi-Enzyme + Zinc Carnosine', 'amount_mg': 100, 'standardization': '5-Enzyme Complex + Mucosal Zinc'},
            {'ingredient': 'Bacillus coagulans (LactoSpore®) + Inulin', 'amount_mg': 250, 'standardization': '2 Billion CFU Spores + Prebiotic Fiber'},
        ]
    }
}

# 1. Update Backend MASTER_PRODUCTS
updated_backend_count = 0
for sku, p in MASTER_PRODUCTS.items():
    axis = p.get('organ_axis', 'METABOLIC')
    cf = axis_cofactors.get(axis)
    if cf:
        existing_names = {c['ingredient'] for c in p.get('composition', [])}
        for ing in cf['ingredients']:
            if ing['ingredient'] not in existing_names:
                p['composition'].append(ing)
        p['hybrid_version'] = 'v3.0-HYBRID'
        p['proprietary_delivery_tech'] = 'v3.0 Hybrid: Liposomal / Phyto-Phospholipid Phytosome + Clinical Co-Factors + Zero-Maltodextrin Prebiotic Matrix'
        updated_backend_count += 1

# Write updated products_master.py cleanly
pm_path = 'services/knowledge/app/data/products_master.py'
with open(pm_path, 'w', encoding='utf-8') as f:
    f.write('"""\n')
    f.write('ZAYVORA Health OS™ — Products Master Knowledge Catalog (v3.0 HYBRID EDITION)\n')
    f.write('===============================================================================\n')
    f.write('Features Proprietary Phyto-Phospholipid (Phytosome) + Liposomal Bio-Enhancement,\n')
    f.write('Locked HPLC Active Markers, Clinical Co-Factors, and Zero-Maltodextrin Delivery.\n')
    f.write('CONFIDENTIAL: Internal Doctor CDSS & Formulary (Never expose full mg BOM publicly).\n')
    f.write('"""\n\n')
    f.write('MASTER_PRODUCTS = ' + repr(MASTER_PRODUCTS) + '\n')

print(f'Updated {updated_backend_count} SKUs in {pm_path}')

# 2. Update Frontend herbalsProducts in js/zayvora-core.js (Patient-Safe Hybrid Highlights)
with open('js/zayvora-core.js', 'r', encoding='utf-8') as f:
    core = f.read()

start = core.find('const herbalsProducts = [')
end = core.find('let herbalsCart = [];')
prods = json.loads(core[start+len('const herbalsProducts = '):end].strip().rstrip(';'))

cat_to_axis = {
    'Cerebrovascular': 'CEREBROVASCULAR',
    'Pancreatic': 'PANCREATIC',
    'Cardiovascular': 'CARDIOVASCULAR',
    'Hepatobiliary': 'HEPATOBILIARY',
    'Metabolic': 'METABOLIC',
    'Pulmonary': 'PULMONARY',
    'Musculoskeletal': 'MUSCULOSKELETAL',
    'Neuropsychiatric': 'NEUROPSYCHIATRIC',
    'Andrological': 'ANDROLOGICAL',
    'Gynecological': 'GYNECOLOGICAL',
    'Urological': 'UROLOGICAL',
    'Endocrine': 'ENDOCRINE',
    'Dermatological': 'DERMATOLOGICAL',
    'Immunological': 'IMMUNOLOGICAL',
    'Gastrointestinal': 'GASTROINTESTINAL',
}

for p in prods:
    axis = cat_to_axis.get(p['category'], 'METABOLIC')
    cf = axis_cofactors[axis]
    p['hybrid_formula'] = cf['label']
    # Append concise hybrid highlight to desc if not already present
    if 'v3.0 Hybrid:' not in p['desc']:
        p['desc'] = f"{p['desc']} [v3.0 Hybrid: {cf['label']}]"
    if 'Sachet' in p['form'] or 'Granules' in p['form']:
        p['form'] = 'Diabetic-Safe Prebiotic Stick Sachets (30 x 5g, Zero Maltodextrin)'
    elif 'Capsules' in p['form']:
        p['form'] = 'Delayed-Release / Enteric HPMC Veg Capsules (60 Caps)'

new_prods_js = json.dumps(prods, indent=6, ensure_ascii=False)
new_core = core[:start] + 'const herbalsProducts = ' + new_prods_js + ';\n\n    ' + core[end:]

with open('js/zayvora-core.js', 'w', encoding='utf-8') as f:
    f.write(new_core)

print(f'Updated {len(prods)} SKUs in js/zayvora-core.js (Patient-Safe Hybrid Highlights)')
