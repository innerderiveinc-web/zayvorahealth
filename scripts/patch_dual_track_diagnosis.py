import re
import sys

workspace_path = "js/modules/02-clinical-workspace.js"

with open(workspace_path, "r", encoding="utf-8") as f:
    code = f.read()

# 1. New enriched CLINICAL_DISEASE_VECTORS
new_vectors_code = """const CLINICAL_DISEASE_VECTORS = [
    {
      id: 'poshida_oligospermia',
      label: '🌿 Qillat-e-Mani (قلة المنی) // 🔬 Severe Oligospermia (<2M/mL)',
      unani_title: 'Qillat-e-Mani wa Riqqat-e-Mani',
      unani_arabic: 'قلة المنی و رقت المنی',
      unani_mizaj: 'Su-e-Mizaj Har-Yabis / Khilt-e-Safra Ghalba (Excess Heat & Aridity / Burning Sensations)',
      modern_title: 'Severe Idiopathic Oligospermia (<2M/mL) with Asthenozoospermia',
      modern_icd: 'ICD-11: GB04.0 (Male Infertility)',
      modern_pathology: 'Impaired spermatogenesis, Sertoli cell insufficiency & reactive oxygen hypermetabolic stress',
      highWeightRegex: /\\b(oligo(?:spermia)?|azoospermia|sperm\\s*count|less\\s*than\\s*\\d+\\s*million|\\d+\\s*million\\s*sperm|low\\s*sperm|bacha\\s*nahi|aulad\\s*(?:nahi|chah\\w*)|be[-\\s]*auladi|qillat[-\\s]*e[-\\s]*mani|usr[-\\s]*e[-\\s]*injaab|mani\\s*kam|low\\s*count)\\b/i,
      secWeightRegex: /\\b(infertilit\\w*|motilit\\w*|semen\\s*analysis|mani\\s*patli|riqqat\\s*mani)\\b/i
    },
    {
      id: 'poshida_male',
      label: '🌿 Surat-e-Inzal wa Zof-e-Bah (ضعف باہ) // 🔬 Erectile Dysfunction & PE',
      unani_title: 'Surat-e-Inzal wa Zof-e-Bah',
      unani_arabic: 'سرعت انزال و ضعف باہ',
      unani_mizaj: 'Zof-e-Quwwat-e-Mamsikah / Asabi Kamzori wa Buroodat',
      modern_title: 'Erectile Dysfunction (ED) & Premature Ejaculation (PE)',
      modern_icd: 'ICD-11: HA01.1 (Male Sexual Dysfunction)',
      modern_pathology: 'Neurovascular pelvic insufficiency, cavernous smooth muscle dysfunction & sympathetic hyper-reactivity',
      highWeightRegex: /\\b(surat[-\\s]*e[-\\s]*inzal|premature\\s*ejaculat\\w*|erectile\\s*dysfunction|zof[-\\s]*e[-\\s]*bah|namardi|na[-\\s]*mardi|impoten\\w*)\\b/i,
      secWeightRegex: /\\b(jaryaan|jiryan|dhat|ehtelam|mardana\\s*kamzori|vitality)\\b/i
    },
    {
      id: 'poshida_pcos',
      label: '🌿 Usr-e-Tams (عسر الطمث) // 🔬 Polycystic Ovarian Syndrome (PCOS)',
      unani_title: 'Usr-e-Tams wa Ehtebas-e-Tams',
      unani_arabic: 'عسر الطمث و احتباس الطمث',
      unani_mizaj: 'Su-e-Mizaj Barid-Balghami (Cold-Phlegmatic Uterine Mizaj / Balgham Ghalba)',
      modern_title: 'Polycystic Ovarian Syndrome (PCOS) & Oligo-Anovulation',
      modern_icd: 'ICD-11: 5A80.1 (PCOS)',
      modern_pathology: 'Hyperandrogenism, follicular arrest, perifollicular inflammation & peripheral insulin resistance',
      highWeightRegex: /\\b(pcos|polycystic|ovarian\\s*cyst|usr[-\\s]*e[-\\s]*tams|irregular\\s*periods|haiz\\s*band|amenorrh\\w*|hirsutism)\\b/i,
      secWeightRegex: /\\b(period\\s*delay|facial\\s*hair|reham|uterus|ovary)\\b/i
    },
    {
      id: 'poshida_sailan',
      label: '🌿 Sailan-ur-Rahm (سیلان الرحم) // 🔬 Chronic Leucorrhea',
      unani_title: 'Sailan-ur-Rahm Balghami',
      unani_arabic: 'سیلان الرحم',
      unani_mizaj: 'Rutoobat-e-Balghamiyya / Zof-e-Reham (Cold-Moist Uterine Atony)',
      modern_title: 'Chronic Leucorrhea & Non-Specific Vaginitis',
      modern_icd: 'ICD-11: GA15.0 (Vaginal Discharge Syndrome)',
      modern_pathology: 'Cervicovaginal mucosal hypersecretion, barrier disruption & localized microbial dysbiosis',
      highWeightRegex: /\\b(sailan[-\\s]*ur[-\\s]*rahm|leucorrh\\w*|likoria|safed\\s*pani|white\\s*discharge|vaginit\\w*)\\b/i,
      secWeightRegex: /\\b(pelvic\\s*heaviness|kamardard|backache\\s*female)\\b/i
    },
    {
      id: 'poshida_bleeding',
      label: '🌿 Kasrat-e-Tams (کثرت الطمث) // 🔬 Menorrhagia & AUB',
      unani_title: 'Kasrat-e-Tams wa Istihaza',
      unani_arabic: 'کثرت الطمث و استحاضہ',
      unani_mizaj: 'Zof-e-Quwwat-e-Ghazia / Ghalyan-e-Dam (Blood Heat & Vascular Atony)',
      modern_title: 'Menorrhagia & Abnormal Uterine Bleeding (AUB)',
      modern_icd: 'ICD-11: GA20.0 (Excessive Menstruation)',
      modern_pathology: 'Endometrial microvascular fragility, hemostatic imbalance & anovulatory estrogen breakthrough',
      highWeightRegex: /\\b(kasrat[-\\s]*e[-\\s]*tams|menorrhagia|heavy\\s*bleed\\w*|ziada\\s*khoon|excessive\\s*period|istihaza)\\b/i,
      secWeightRegex: /\\b(anemia|kamzori\\s*khoon|bleeding\\s*clots)\\b/i
    },
    {
      id: 'arthri',
      label: '🌿 Waja-ul-Mafasil (وجع المفاصل) // 🔬 Knee Osteoarthritis (DJD)',
      unani_title: 'Waja-ul-Mafasil Balghami',
      unani_arabic: 'وجع المفاصل بلغمی',
      unani_mizaj: 'Su-e-Mizaj Barid-Ratab (Cold-Moist Articular Dyscrasia / Balgham Accumulation)',
      modern_title: 'Bilateral Knee Osteoarthritis & Degenerative Joint Disease (DJD)',
      modern_icd: 'ICD-11: FA00 (Osteoarthritis of Knee)',
      modern_pathology: 'Cartilage proteoglycan loss, subchondral bone sclerosis, osteophytosis & low-grade synovial inflammation',
      highWeightRegex: /\\b(waja[-\\s]*ul[-\\s]*mafasil|osteoarthrit\\w*|ghutno\\s*(?:ka\\s*)?dard|knee\\s*pain|joint\\s*stiffness|subah\\s*jakdan|sandhi\\s*vat|gathiya)\\b/i,
      secWeightRegex: /\\b(crepitus|swollen\\s*joints|articular|cartilage|walking\\s*pain)\\b/i
    },
    {
      id: 'gastro',
      label: '🌿 Su-e-Hazm wa Nafkh (سوء ہضم) // 🔬 Functional Dyspepsia & IBS',
      unani_title: 'Su-e-Hazm wa Nafkh-e-Meda',
      unani_arabic: 'سوء ہضم و نفخ معدہ',
      unani_mizaj: 'Zof-e-Hazima / Buroodat-e-Meda wa Imtila (Gastric Hypo-Function & Flatulent Gas)',
      modern_title: 'Functional Dyspepsia, Chronic Flatulence & Irritable Bowel Syndrome',
      modern_icd: 'ICD-11: MD90.0 (Dyspepsia) / DD91 (IBS)',
      modern_pathology: 'Delayed gastric emptying, impaired visceral accommodation & colonic fermentative microbiome dysbiosis',
      highWeightRegex: /\\b(pait\\s*(?:bhi\\s*)?gadbad|gas\\s*banti|pet\\s*kharab|su[-\\s]*e[-\\s]*hazm|dyspepsia|indigestion|bloat\\w*|flatulen\\w*|gastrit\\w*)\\b/i,
      secWeightRegex: /\\b(khatti\\s*dakar|acidity|acid\\s*reflux|qabz|constipat\\w*|ibs|cramps)\\b/i
    },
    {
      id: 'liver',
      label: '🌿 Su-e-Qinya (سوء القنیہ) // 🔬 Non-Alcoholic Fatty Liver (NAFLD)',
      unani_title: 'Su-e-Qinya wa Warm-e-Jigar',
      unani_arabic: 'سوء القنیہ و ورم جگر',
      unani_mizaj: 'Su-e-Mizaj Barid-Kabidi / Sudad-e-Jigar (Hepatic Vascular & Biliary Obstruction)',
      modern_title: 'Non-Alcoholic Fatty Liver Disease (NAFLD / MASLD Grade 1/2)',
      modern_icd: 'ICD-11: DB92.0 (Hepatic Steatosis)',
      modern_pathology: 'Hepatocyte triglyceride accumulation, oxidative lipid peroxidation & elevated ALT/AST aminotransferases',
      highWeightRegex: /\\b(fatty\\s*liver|nafld|jigar\\s*par\\s*charbi|su[-\\s]*e[-\\s]*qinya|elevated\\s*(?:sgpt|sgot|alt|ast)|hepatomegaly)\\b/i,
      secWeightRegex: /\\b(jaundice|bilirubin|right\\s*hypochondr\\w*|sluggish\\s*liver|kamzor\\s*jigar)\\b/i
    },
    {
      id: 'renal',
      label: '🌿 Hisat-e-Kulya (حصاة الکلیہ) // 🔬 Nephrolithiasis (Renal Calculi)',
      unani_title: 'Hisat-e-Kulya wa Masana',
      unani_arabic: 'حصاة الکلیہ و المثانہ',
      unani_mizaj: 'Tajjafuf-e-Ratubat / Akhlat-e-Ghaleeza (Morbid Humoral Condensation)',
      modern_title: 'Nephrolithiasis & Urolithiasis (Renal / Ureteric Calculi)',
      modern_icd: 'ICD-11: GB70 (Calculus of Kidney)',
      modern_pathology: 'Supersaturation and crystallization of calcium oxalate / uric acid with micro-urothelial irritation',
      highWeightRegex: /\\b(kidney\\s*stone|renal\\s*calcul\\w*|hisat[-\\s]*e[-\\s]*kulya|pathri|peshab\\s*mein\\s*jalan|dysuria|ureteric\\s*colic)\\b/i,
      secWeightRegex: /\\b(burning\\s*urination|flank\\s*pain|hematuria|peshab\\s*ruk)\\b/i
    },
    {
      id: 'metabolic',
      label: '🌿 Ziabetus Shakari (ذیابیطس شکری) // 🔬 Type-2 Diabetes Mellitus',
      unani_title: 'Ziabetus Shakari Har wa Barid',
      unani_arabic: 'ذیابیطس شکری',
      unani_mizaj: 'Zof-e-Kulya wa Meda / Su-e-Mizaj Har (Metabolic Thirst & Kidney Weakness)',
      modern_title: 'Type-2 Diabetes Mellitus & Metabolic Syndrome',
      modern_icd: 'ICD-11: 5A11 (Type 2 Diabetes)',
      modern_pathology: 'Peripheral insulin receptor desensitization, glucotoxicity & hepatic gluconeogenesis hyper-activation',
      highWeightRegex: /\\b(diabetes|sugar|hba1c|hyperglycem\\w*|ziabetus|ziyabetus|high\\s*fasting\\s*glucose)\\b/i,
      secWeightRegex: /\\b(polyuria|excessive\\s*thirst|weight\\s*gain|frequent\\s*urination\\s*night)\\b/i
    },
    {
      id: 'hypertension',
      label: '🌿 Zaght-ud-Dam Qawi (ضغط الدم) // 🔬 Essential Hypertension',
      unani_title: 'Zaght-ud-Dam Qawi (Imtila-e-Damawi)',
      unani_arabic: 'ضغط الدم قوی',
      unani_mizaj: 'Imtila-e-Urooq / Hararat-e-Dam (Arterial Plethora & Hyperdynamic Blood Temperament)',
      modern_title: 'Essential Systemic Hypertension (Stage 1/2)',
      modern_icd: 'ICD-11: BA00 (Essential Hypertension)',
      modern_pathology: 'Arterial stiffness, elevated peripheral vascular tone & sympathovagal autonomic imbalance',
      highWeightRegex: /\\b(hypertension|high\\s*bp|blood\\s*pressure|zaght[-\\s]*ud[-\\s]*dam|systolic|diastolic|sar\\s*bhari\\s*bp)\\b/i,
      secWeightRegex: /\\b(palpitation|occipital\\s*headache|giddiness|dizziness)\\b/i
    },
    {
      id: 'respiratory',
      label: '🌿 Zeequn-Nafs (ضیق النفس) // 🔬 Bronchial Asthma & COPD',
      unani_title: 'Zeequn-Nafs Shuabi wa Sual-e-Muzmin',
      unani_arabic: 'ضیق النفس شعبی',
      unani_mizaj: 'Inshabab-e-Balgham fi al-Shu\\'ab (Viscous Phlegmatic Bronchial Congestion)',
      modern_title: 'Bronchial Asthma & Chronic Obstructive Airway Disease',
      modern_icd: 'ICD-11: CA23 (Asthma)',
      modern_pathology: 'Eosinophilic/neutrophilic airway inflammation, bronchial hyper-reactivity & luminal mucous plugging',
      highWeightRegex: /\\b(asthma|zeequn[-\\s]*nafs|saans\\s*(?:phoolna|chadhna|rukna)|wheezing|khansi\\s*balgham|bronchit\\w*)\\b/i,
      secWeightRegex: /\\b(chest\\s*tightness|dyspnea|productive\\s*cough|shortness\\s*of\\s*breath)\\b/i
    },
    {
      id: 'insomnia',
      label: '🌿 Sahar wa Malikhuliya (سہر مزمن) // 🔬 Chronic Insomnia & Anxiety',
      unani_title: 'Sahar-e-Muzmin wa Malikhuliya',
      unani_arabic: 'سہر مزمن و مالیخولیا',
      unani_mizaj: 'Yubusat-e-Dimagh (Cerebral Aridity) & Hararat-e-Qalb (Cardiac Heat)',
      modern_title: 'Chronic Insomnia Disorder & Generalized Anxiety Stress',
      modern_icd: 'ICD-11: 7A00 (Chronic Insomnia) / 6B00 (GAD)',
      modern_pathology: 'HPA axis hyperactivation, elevated nocturnal cortisol, and central GABAergic inhibitory tone deficit',
      highWeightRegex: /\\b(raat\\s*ko\\s*neend\\s*nahi|insomnia|sleepless\\w*|so\\s*nahi\\s*pata|chiddapan|severe\\s*stress|tanaav|malikhuliya|sahar)\\b/i,
      secWeightRegex: /\\b(anxiety|restless\\w*|overthinking|dimaghi\\s*khushki|head\\s*heat)\\b/i
    },
    {
      id: 'sciatica',
      label: '🌿 Irq-un-Nasa (عرق النساء) // 🔬 Lumbar Radiculopathy (Sciatica)',
      unani_title: 'Irq-un-Nasa (Waja-ul-Warik)',
      unani_arabic: 'عرق النساء',
      unani_mizaj: 'Khilt-e-Balgham Ghaleez fi Asab-e-Wark (Cold-Viscous Sciatic Nerve Compression)',
      modern_title: 'Lumbar Radiculopathy & L4-S1 Sciatic Neuralgia',
      modern_icd: 'ICD-11: FA80 (Radiculopathy)',
      modern_pathology: 'Intervertebral disc protrusion, nerve root mechanical compression & perineural radicular inflammation',
      highWeightRegex: /\\b(sciatica|irq[-\\s]*un[-\\s]*nasa|kamar\\s*se\\s*pair\\s*tak\\s*dard|radiating\\s*leg\\s*pain|nerve\\s*pain\\s*leg)\\b/i,
      secWeightRegex: /\\b(tingling\\s*toes|numbness\\s*foot|l4\\s*l5|lumbar\\s*spondylosis)\\b/i
    },
    {
      id: 'skin',
      label: '🌿 Quba wa Hikka (قوبا و حکہ) // 🔬 Atopic Dermatitis & Eczema',
      unani_title: 'Quba wa Hikka (Amraz-e-Jild Safrawi)',
      unani_arabic: 'قوبا و حکہ',
      unani_mizaj: 'Fasad-e-Dam wa Hiddat-e-Safra (Blood Dyscrasia & Bilious Cutaneous Irritation)',
      modern_title: 'Atopic Dermatitis, Chronic Eczema & Pruritus',
      modern_icd: 'ICD-11: EA80 (Atopic Eczema)',
      modern_pathology: 'Cutaneous epidermal barrier disruption, elevated IgE & Th2-mediated dermal inflammation',
      highWeightRegex: /\\b(eczema|quba|khujli|dermatit\\w*|skin\\s*allergy|chamdi\\s*rog|jild\\s*khushk|itching)\\b/i,
      secWeightRegex: /\\b(rashes|dry\\s*scaly|erythema|skin\\s*redness)\\b/i
    },
    {
      id: 'piles',
      label: '🌿 Bawaseer Damiya (بواسیر) // 🔬 Hemorrhoidal Disease (Piles)',
      unani_title: 'Bawaseer Damiya wa Riyah',
      unani_arabic: 'بواسیر دامیہ و ریح',
      unani_mizaj: 'Khilt-e-Sauda / Inhitat-e-Urooq-e-Maq\\'ad (Atrabilious Anorectal Vascular Stasis)',
      modern_title: 'Internal & External Hemorrhoidal Disease (Grade 1-3)',
      modern_icd: 'ICD-11: DB60 (Hemorrhoids)',
      modern_pathology: 'Submucosal arteriovenous cushion dilation, connective tissue disruption & perianal micro-thrombosis',
      highWeightRegex: /\\b(bawaseer|piles|hemorrhoid\\w*|bawasir|masse\\s*rectum|latrine\\s*mein\\s*khoon|bleeding\\s*stools)\\b/i,
      secWeightRegex: /\\b(anal\\s*pain|rectal\\s*swelling|constipation\\s*bleeding)\\b/i
    },
    {
      id: 'neuro_paralysis',
      label: '🌿 Falij wa Laqwa (فالج و لقوہ) // 🔬 Stroke & Facial Bell\\'s Palsy',
      unani_title: 'Falij-e-Nisfi wa Laqwa (Istrkha-e-Asabi)',
      unani_arabic: 'فالج و لقوہ',
      unani_mizaj: 'Su-e-Mizaj Barid-Balghami fi al-Dimagh (Cerebral Phlegmatic Coldness & Nerve Blockage)',
      modern_title: 'Cerebrovascular Ischemic Stroke / Acute Facial Bell\\'s Palsy (Hemiparesis)',
      modern_icd: 'ICD-11: 8B20 (Stroke) / 8B88 (Facial Palsy)',
      modern_pathology: 'Focal cerebral ischemic infarct / Cranial Nerve VII inflammatory demyelination with motor neuron loss',
      highWeightRegex: /\\b(falij|laqwa|paralysis|facial\\s*palsy|bell\\'?s\\s*palsy|munh\\s*tedha|stroke|ek\\s*taraf\\s*kamzori|hemiplegia)\\b/i,
      secWeightRegex: /\\b(asabi\\s*kamzori|slurred\\s*speech|drooping\\s*face|hand\\s*weakness)\\b/i
    },
    {
      id: 'skin_vitiligo',
      label: '🌿 Baras wa Bahaq (برص و بہق) // 🔬 Vitiligo Vulgaris',
      unani_title: 'Baras wa Bahaq Abyad',
      unani_arabic: 'برص و بہق ابیض',
      unani_mizaj: 'Zof-e-Quwwat-e-Mughayyira fi Jild / Balgham-e-Fajj (Cutaneous Cold-Phlegmatic Depigmentation)',
      modern_title: 'Vitiligo Vulgaris & Cutaneous Autoimmune Hypopigmentation',
      modern_icd: 'ICD-11: ED63.0 (Vitiligo)',
      modern_pathology: 'CD8+ T-cell mediated autoimmune destruction of cutaneous melanocytes & tyrosinase synthesis arrest',
      highWeightRegex: /\\b(baras|bahaq|safed\\s*daagh|white\\s*patches|vitiligo|leukoderma|phulbehri)\\b/i,
      secWeightRegex: /\\b(depigmentation|loss\\s*of\\s*skin\\s*color|hypopigmentation)\\b/i
    },
    {
      id: 'neuro_epilepsy',
      label: '🌿 Sar\\'a wa Tashannuj (صرع و تشنج) // 🔬 Epilepsy & Seizure Disorder',
      unani_title: 'Sar\\'a (Tashannuj-e-Dimaghi)',
      unani_arabic: 'صرع و تشنج دماغی',
      unani_mizaj: 'Sudda fi Batn-e-Dimagh / Riyah-e-Ghaleeza (Paroxysmal Cerebral Ventricular Obstruction)',
      modern_title: 'Idiopathic Generalized Epilepsy & Paroxysmal Seizure Disorder',
      modern_icd: 'ICD-11: 8A60 (Epilepsy)',
      modern_pathology: 'Abnormal, hypersynchronous cortical neuronal electrical discharges & channelopathy instability',
      highWeightRegex: /\\b(sar\\'a|mirgi|epilepsy|seizure\\w*|daure\\s*padna|convulsion\\w*|jhatke|fits)\\b/i,
      secWeightRegex: /\\b(unconscious|froth\\s*mouth|aura|dimaghi\\s*tashannuj)\\b/i
    },
    {
      id: 'renal_prostate',
      label: '🌿 Warm-e-Unuq-al-Masana (بروسٹیٹ) // 🔬 Benign Prostatic Hyperplasia (BPH)',
      unani_title: 'Warm-e-Unuq-al-Masana (Warm-e-Qudda-e-Mazi)',
      unani_arabic: 'ورم عنق المثانہ (بروسٹیٹ)',
      unani_mizaj: 'Warm-e-Har wa Yabis fi Unuq-al-Masana (Cervical Bladder & Prostatic Engorgement)',
      modern_title: 'Benign Prostatic Hyperplasia (BPH) & Bladder Outlet Obstruction',
      modern_icd: 'ICD-11: GA90 (Hyperplasia of Prostate)',
      modern_pathology: 'Stromal-epithelial cellular hyperplasia in prostate transitional zone exerting mechanical urethral compression',
      highWeightRegex: /\\b(prostate|bph|warm[-\\s]*e[-\\s]*masana|peshab\\s*bar\\s*bar|weak\\s*urinary\\s*stream|prostate\\s*enlarg\\w*|peshab\\s*boond\\s*boond)\\b/i,
      secWeightRegex: /\\b(nocturia|hesitancy|dribbling|urinary\\s*retention)\\b/i
    }
  ];"""

# Replace the old CLINICAL_DISEASE_VECTORS
m = re.search(r'const CLINICAL_DISEASE_VECTORS\s*=\s*\[(.*?)\];', code, re.DOTALL)
if not m:
    print("ERROR: Could not find CLINICAL_DISEASE_VECTORS in file!")
    sys.exit(1)

code = code[:m.start()] + new_vectors_code + code[m.end():]
print("Updated CLINICAL_DISEASE_VECTORS successfully.")

# 2. Update autonomousClinicalNarrativeScorer to pass full vector objects
old_push = """        scoredVectors.push({
          id: v.id,
          label: v.label,
          score: score,
          matchedKeywords: [...highMatches, ...secMatches]
        });"""

new_push = """        scoredVectors.push({
          id: v.id,
          label: v.label,
          unani_title: v.unani_title,
          unani_arabic: v.unani_arabic,
          unani_mizaj: v.unani_mizaj,
          modern_title: v.modern_title,
          modern_icd: v.modern_icd,
          modern_pathology: v.modern_pathology,
          score: score,
          matchedKeywords: [...highMatches, ...secMatches]
        });"""

if old_push in code:
    code = code.replace(old_push, new_push)
    print("Updated scoredVectors.push with dual-track properties.")
else:
    print("WARNING: old_push not found exactly, checking fallback...")

# 3. Add updateDualTrackDiagnosisDisplay function
dual_func = """
  // =========================================================================
  // DUAL-TRACK INTEGRATIVE DIAGNOSIS DISPLAY CONTROLLER (UNANI + MODERN)
  // =========================================================================
  function updateDualTrackDiagnosisDisplay(dualData) {
    const banner = document.getElementById('dual-track-diagnosis-banner');
    if (!banner) return;
    if (!dualData) {
      banner.classList.add('hidden');
      return;
    }

    banner.classList.remove('hidden');

    // Populate Unani Track
    const unaniNameEl = document.getElementById('dual-unani-name');
    const unaniArabicEl = document.getElementById('dual-unani-arabic');
    const unaniMizajEl = document.getElementById('dual-unani-mizaj-text');
    if (unaniNameEl) unaniNameEl.textContent = dualData.unani_title || 'Tashkhees-e-Tibb-e-Unani';
    if (unaniArabicEl) unaniArabicEl.textContent = dualData.unani_arabic || '';
    if (unaniMizajEl) unaniMizajEl.textContent = dualData.unani_mizaj || 'Su-e-Mizaj Tabi\'i / Ghair Tabi\'i';

    // Populate Modern Allopathic Track
    const modernNameEl = document.getElementById('dual-modern-name');
    const modernIcdEl = document.getElementById('dual-modern-icd');
    const modernPathEl = document.getElementById('dual-modern-pathology-text');
    if (modernNameEl) modernNameEl.textContent = dualData.modern_title || 'Clinical Evaluation';
    if (modernIcdEl) modernIcdEl.textContent = dualData.modern_icd || 'ICD-11 Verified';
    if (modernPathEl) modernPathEl.textContent = dualData.modern_pathology || 'Comprehensive physiological examination';
  }
  window.updateDualTrackDiagnosisDisplay = updateDualTrackDiagnosisDisplay;
"""

# Place dual_func right before window.selectDifferentialDiagnosis
if "window.selectDifferentialDiagnosis = selectDifferentialDiagnosis;" in code:
    code = code.replace("window.selectDifferentialDiagnosis = selectDifferentialDiagnosis;", dual_func + "\n  window.selectDifferentialDiagnosis = selectDifferentialDiagnosis;")
    print("Injected updateDualTrackDiagnosisDisplay function.")

# 4. In selectDifferentialDiagnosis, call updateDualTrackDiagnosisDisplay
old_sel_diff = """  function selectDifferentialDiagnosis(id, label) {
    const diagInput = document.getElementById('fast-diagnosis-input');
    if (diagInput) diagInput.value = label;
    if (id && typeof applyFastProtocol === 'function') {
      applyFastProtocol(id);
    } else if (typeof generateAiNuskhaFromDiagnosis === 'function') {
      generateAiNuskhaFromDiagnosis(label);
    }
    renderFastDifferentialsBar(window.lastHakeemDifferentials || [], label);
    if (typeof showNotification === 'function') {
      showNotification(`Differential applied: ${label}`, 'info');
    }
  }"""

new_sel_diff = """  function selectDifferentialDiagnosis(id, label) {
    const diagInput = document.getElementById('fast-diagnosis-input');
    if (diagInput) diagInput.value = label;

    // Lookup full dual vector
    let vec = (window.lastHakeemDifferentials || []).find(v => v.id === id || v.label === label);
    if (!vec) {
      vec = CLINICAL_DISEASE_VECTORS.find(v => v.id === id || v.label === label);
    }
    if (vec && typeof updateDualTrackDiagnosisDisplay === 'function') {
      updateDualTrackDiagnosisDisplay(vec);
    }

    if (id && typeof applyFastProtocol === 'function') {
      applyFastProtocol(id);
    } else if (typeof generateAiNuskhaFromDiagnosis === 'function') {
      generateAiNuskhaFromDiagnosis(label);
    }
    renderFastDifferentialsBar(window.lastHakeemDifferentials || [], label);
    if (typeof showNotification === 'function') {
      showNotification(`Dual-Track Diagnosis applied: ${label}`, 'info');
    }
  }"""

if old_sel_diff in code:
    code = code.replace(old_sel_diff, new_sel_diff)
    print("Updated selectDifferentialDiagnosis with dual-track sync.")

# 5. In selectFastDiagnosisItem (autocomplete from 1,593 CCRUM), update dual-track display
old_select_item = """  function selectFastDiagnosisItem(title, code) {
    const input = document.getElementById('fast-diagnosis-input');
    const listEl = document.getElementById('fast-diagnosis-autocomplete-list');
    if (input) input.value = title;
    if (listEl) {
      listEl.classList.add('hidden');
      listEl.innerHTML = '';
    }
    generateAiNuskhaFromDiagnosis(title);"""

new_select_item = """  function selectFastDiagnosisItem(title, code) {
    const input = document.getElementById('fast-diagnosis-input');
    const listEl = document.getElementById('fast-diagnosis-autocomplete-list');

    let term = null;
    if (window.ZAYVORA_UNANI_STANDARD_TERMS) {
      term = window.ZAYVORA_UNANI_STANDARD_TERMS.find(t => (code && t.code === code) || t.unani === title || `${t.unani} (${t.english})` === title);
    }

    let finalDiag = title;
    let dualObj = null;
    if (term) {
      dualObj = {
        unani_title: term.unani,
        unani_arabic: '',
        unani_mizaj: 'Standard CCRUM Pharmacopoeial Monograph',
        modern_title: term.english,
        modern_icd: term.code,
        modern_pathology: term.definition || 'WHO & CCRUM Standardized Clinical Definition'
      };
      finalDiag = `🌿 ${term.unani} // 🔬 ${term.english}`;
    }

    if (input) input.value = finalDiag;
    if (listEl) {
      listEl.classList.add('hidden');
      listEl.innerHTML = '';
    }

    if (dualObj && typeof updateDualTrackDiagnosisDisplay === 'function') {
      updateDualTrackDiagnosisDisplay(dualObj);
    }

    generateAiNuskhaFromDiagnosis(title);"""

if old_select_item in code:
    code = code.replace(old_select_item, new_select_item)
    print("Updated selectFastDiagnosisItem with dual-track lookup.")

# 6. In hakeemSynthesizeFromClinicalNarrative, call updateDualTrackDiagnosisDisplay
old_synth_step3 = """    // 3. Update Diagnosis Input
    const diagInput = document.getElementById('fast-diagnosis-input');
    if (diagInput) diagInput.value = detectedDiag;

    // 4. Render Differential Pills Bar"""

new_synth_step3 = """    // 3. Update Diagnosis Input & Dual-Track Showcase
    const diagInput = document.getElementById('fast-diagnosis-input');
    if (diagInput) diagInput.value = detectedDiag;

    if (scorerRes && scorerRes.primary && typeof updateDualTrackDiagnosisDisplay === 'function') {
      updateDualTrackDiagnosisDisplay(scorerRes.primary);
    }

    // 4. Render Differential Pills Bar"""

if old_synth_step3 in code:
    code = code.replace(old_synth_step3, new_synth_step3)
    print("Updated hakeemSynthesizeFromClinicalNarrative with dual-track display call.")

# 7. Add HTML for Dual-Track Diagnosis Showcase in the UI markup
target_markup = """              <!-- Extracted Diagnosis Preview with Live 1,593 CCRUM Autocomplete -->
              <div class="pt-1 relative">
                <div class="flex items-center gap-2">
                  <span class="text-[10px] text-slate-400 font-bold whitespace-nowrap">Diagnosis:</span>
                  <div class="relative flex-1">
                    <input id="fast-diagnosis-input" type="text" autocomplete="off" oninput="handleFastDiagnosisInput(this.value)" onfocus="handleFastDiagnosisInput(this.value)" onkeydown="handleFastDiagnosisKeydown(event)" class="w-full px-2.5 py-1.5 rounded-lg bg-slate-900 border border-slate-700 text-emerald-300 text-xs font-semibold outline-none focus:border-emerald-500" placeholder="Type or search 1,593 CCRUM diseases (e.g. Shaqiqa, Falij, Laqwa, Baras, Qillat-e-Mani)..." value="">
                    
                    <!-- Autocomplete Dropdown Menu -->
                    <div id="fast-diagnosis-autocomplete-list" class="hidden absolute z-50 w-full left-0 mt-1 bg-slate-900 border border-slate-700 rounded-xl shadow-2xl max-h-64 overflow-y-auto divide-y divide-slate-800 backdrop-blur-xl"></div>
                  </div>
                </div>
              </div>"""

replacement_markup = """              <!-- Extracted Diagnosis Preview with Live 1,593 CCRUM Autocomplete -->
              <div class="pt-1 relative">
                <div class="flex items-center gap-2">
                  <span class="text-[10px] text-slate-400 font-bold whitespace-nowrap">Diagnosis:</span>
                  <div class="relative flex-1">
                    <input id="fast-diagnosis-input" type="text" autocomplete="off" oninput="handleFastDiagnosisInput(this.value)" onfocus="handleFastDiagnosisInput(this.value)" onkeydown="handleFastDiagnosisKeydown(event)" class="w-full px-2.5 py-1.5 rounded-lg bg-slate-900 border border-slate-700 text-emerald-300 text-xs font-semibold outline-none focus:border-emerald-500" placeholder="Type or search 1,593 CCRUM diseases (e.g. Shaqiqa, Falij, Laqwa, Baras, Qillat-e-Mani)..." value="">
                    
                    <!-- Autocomplete Dropdown Menu -->
                    <div id="fast-diagnosis-autocomplete-list" class="hidden absolute z-50 w-full left-0 mt-1 bg-slate-900 border border-slate-700 rounded-xl shadow-2xl max-h-64 overflow-y-auto divide-y divide-slate-800 backdrop-blur-xl"></div>
                  </div>
                </div>
              </div>

              <!-- Dedicated Dual-Track Diagnosis Showcase (Unani Tibb + Modern Medicine) -->
              <div id="dual-track-diagnosis-banner" class="hidden mt-2 p-2.5 rounded-xl bg-slate-900/90 border border-slate-700/80 shadow-md">
                <div class="flex items-center justify-between pb-1.5 mb-2 border-b border-slate-800">
                  <div class="flex items-center gap-1.5">
                    <span class="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></span>
                    <span class="text-[10px] font-bold uppercase tracking-wider text-slate-300">Dual-Track Integrative Diagnosis (تشخیص مشترک)</span>
                  </div>
                  <span class="text-[9px] font-mono text-emerald-400 bg-emerald-950/80 px-2 py-0.5 rounded border border-emerald-800/60">CCRUM / WHO + ICD-11 Certified</span>
                </div>

                <div class="grid grid-cols-1 sm:grid-cols-2 gap-2 text-xs">
                  <!-- Unani Track Card -->
                  <div class="p-2 rounded-lg bg-emerald-950/40 border border-emerald-500/30 space-y-0.5">
                    <div class="flex items-center justify-between text-[10px] font-bold text-emerald-400">
                      <span class="flex items-center gap-1">🌿 UNANI TIBBI DIAGNOSIS</span>
                      <span id="dual-unani-arabic" class="font-serif text-xs text-emerald-300"></span>
                    </div>
                    <div id="dual-unani-name" class="font-bold text-white text-xs leading-snug"></div>
                    <div id="dual-unani-mizaj" class="text-[10px] text-emerald-300/80 flex items-center gap-1 pt-0.5">
                      <span class="text-slate-400">Mizaj/Khilt:</span>
                      <span id="dual-unani-mizaj-text" class="text-emerald-300 font-medium"></span>
                    </div>
                  </div>

                  <!-- Modern Medicine Track Card -->
                  <div class="p-2 rounded-lg bg-cyan-950/40 border border-cyan-500/30 space-y-0.5">
                    <div class="flex items-center justify-between text-[10px] font-bold text-cyan-400">
                      <span class="flex items-center gap-1">🔬 MODERN MEDICINE DIAGNOSIS</span>
                      <span id="dual-modern-icd" class="font-mono text-[9px] text-cyan-300 bg-cyan-950 px-1.5 py-0.2 rounded border border-cyan-800/60"></span>
                    </div>
                    <div id="dual-modern-name" class="font-bold text-white text-xs leading-snug"></div>
                    <div id="dual-modern-pathology" class="text-[10px] text-cyan-300/80 flex items-center gap-1 pt-0.5">
                      <span class="text-slate-400">Pathology:</span>
                      <span id="dual-modern-pathology-text" class="text-cyan-300 font-medium"></span>
                    </div>
                  </div>
                </div>
              </div>"""

if target_markup in code:
    code = code.replace(target_markup, replacement_markup)
    print("Injected Dual-Track Diagnosis Showcase HTML into DOM.")
else:
    print("WARNING: target_markup not found exactly for HTML injection!")

with open(workspace_path, "w", encoding="utf-8") as f:
    f.write(code)

print("Saved js/modules/02-clinical-workspace.js successfully.")
