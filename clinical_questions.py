# -*- coding: utf-8 -*-
"""
High-Yield Clinical Problem Solving Questions (MSRA / UKMLA / AKT Format)
48 concise, challenging clinical vignettes (4 per domain across 12 clinical domains)
featuring classic diagnostic signs and clinical reasoning pearls.
"""

CLINICAL_QUESTIONS = [
    # =========================================================================
    # 1. CARDIOVASCULAR (4 Questions)
    # =========================================================================
    {
        "type": "sba",
        "category": "Cardiovascular",
        "scenario": "A 19-year-old athlete collapses during a football match. Examination reveals a harsh ejection systolic murmur at the left lower sternal edge that becomes louder on standing or performing a Valsalva manoeuvre and quieter on squatting. What is the diagnosis?",
        "options": [
            "Hypertrophic cardiomyopathy",
            "Valvular aortic stenosis",
            "Atrial septal defect",
            "Mitral regurgitation",
            "Pulmonary stenosis"
        ],
        "correct_answer": "Hypertrophic cardiomyopathy",
        "explanation": "Unlike fixed valvular aortic stenosis—which softens when preload drops—the dynamic left ventricular outflow tract murmur of hypertrophic cardiomyopathy gets louder on standing or Valsalva (reduced venous return narrows the outflow tract) and quieter on squatting (increased venous return and afterload widen it)."
    },
    {
        "type": "sba",
        "category": "Cardiovascular",
        "scenario": "A 32-year-old man collapses at home during a febrile viral illness. His ECG shows sinus rhythm with coved ST-segment elevation (>=2 mm) followed by inverted T waves in leads V1 and V2. Structural echo is normal. What is the definitive treatment to prevent sudden death?",
        "options": [
            "Implantable cardioverter-defibrillator (ICD)",
            "Long-term oral amiodarone",
            "Regular high-dose bisoprolol alone",
            "Dual-chamber permanent pacemaker",
            "Coronary artery bypass grafting"
        ],
        "correct_answer": "Implantable cardioverter-defibrillator (ICD)",
        "explanation": "Syncope during fever paired with a type 1 coved ST-elevation pattern in V1–V2 is the hallmark ECG signature of Brugada syndrome (typically an SCN5A sodium channelopathy). Fever unmasks ventricular arrhythmias, and in symptomatic patients an ICD is the only proven intervention to prevent sudden cardiac death."
    },
    {
        "type": "sba",
        "category": "Cardiovascular",
        "scenario": "A 52-year-old woman with childhood rheumatic fever has malar flush, an opening snap, and a mid-diastolic rumbling murmur loudest at the apex. She has just developed persistent atrial fibrillation (CHA2DS2-VASc 2). Which oral anticoagulant must be used?",
        "options": [
            "Warfarin",
            "Apixaban",
            "Rivaroxaban",
            "Edoxaban",
            "Dabigatran"
        ],
        "correct_answer": "Warfarin",
        "explanation": "Malar flush, an opening snap, and an apical mid-diastolic murmur indicate moderate-to-severe mitral stenosis. Although DOACs are first-line for non-valvular AF, they are contraindicated in mechanical heart valves and moderate-to-severe rheumatic mitral stenosis—warfarin (vitamin K antagonist) is mandatory."
    },
    {
        "type": "sba",
        "category": "Cardiovascular",
        "scenario": "A 77-year-old man presents after two brief dizzy spells. His resting ECG shows a constant PR interval of 180 ms across conducted beats, with intermittent dropped QRS complexes in a 3:2 pattern and no preceding PR prolongation. What is the definitive management?",
        "options": [
            "Permanent pacemaker insertion",
            "Oral atropine three times daily",
            "Reassurance and annual ECG surveillance",
            "Start low-dose bisoprolol for rate stability",
            "Electrical DC cardioversion"
        ],
        "correct_answer": "Permanent pacemaker insertion",
        "explanation": "Fixed PR intervals followed by sudden dropped QRS complexes define Mobitz type II second-degree AV block. Because the block lies infranodally in the His-Purkinje system, it carries a high risk of unpredictable progression to complete heart block and ventricular standstill—warranting permanent pacemaker insertion even if asymptomatic."
    },

    # =========================================================================
    # 2. DERMATOLOGY / OPHTHALMOLOGY / ENT (4 Questions)
    # =========================================================================
    {
        "type": "sba",
        "category": "Dermatology / Ophthalmology / ENT",
        "scenario": "A 48-year-old man presents with painful oral mucosal erosions and flaccid, fragile blisters over his chest that rupture easily to leave raw crusted areas. Gentle lateral rubbing shears off the top layer of intact skin (positive Nikolsky's sign). What is the diagnosis?",
        "options": [
            "Pemphigus vulgaris",
            "Bullous pemphigoid",
            "Dermatitis herpetiformis",
            "Erythema multiforme",
            "Staphylococcal impetigo"
        ],
        "correct_answer": "Pemphigus vulgaris",
        "explanation": "Intraepidermal IgG autoantibodies against desmoglein-3 (and -1) break down desmosomes, causing flaccid blisters, prominent oral erosions, and a positive Nikolsky's sign. By contrast, bullous pemphigoid targets the deeper dermo-epidermal junction, forming tense blisters with spared mucosae and a negative Nikolsky's sign."
    },
    {
        "type": "sba",
        "category": "Dermatology / Ophthalmology / ENT",
        "scenario": "A 61-year-old woman experiences intense 20-second episodes of spinning vertigo whenever she rolls over in bed or looks up, with no hearing loss or tinnitus. A Dix-Hallpike manoeuvre triggers delayed torsional up-beating nystagmus. What is the first-line treatment?",
        "options": [
            "Epley manoeuvre (canalith repositioning)",
            "Long-term oral betahistine",
            "High-dose oral prednisolone",
            "Intravenous aciclovir",
            "Intratympanic gentamicin"
        ],
        "correct_answer": "Epley manoeuvre (canalith repositioning)",
        "explanation": "Brief positional vertigo (<1 minute) without auditory symptoms and fatigable torsional nystagmus on Dix-Hallpike testing confirms benign paroxysmal positional vertigo (BPPV) from displaced semicircular canal otoliths. The Epley canalith repositioning manoeuvre is curative in most patients; vestibular sedatives only mask symptoms."
    },
    {
        "type": "sba",
        "category": "Dermatology / Ophthalmology / ENT",
        "scenario": "A 43-year-old woman presents with intensely itchy, flat-topped, purple polygonal papules across the flexor surfaces of both wrists. Fine lacy white lines (Wickham's striae) cover the papules, alongside painless white streaks inside her cheeks. What is the diagnosis?",
        "options": [
            "Lichen planus",
            "Guttate psoriasis",
            "Scabies",
            "Pityriasis versicolor",
            "Discoid eczema"
        ],
        "correct_answer": "Lichen planus",
        "explanation": "Remember the '4 Ps' of lichen planus: Purple, Pruritic, Polygonal, Planar (flat-topped) papules—typically on the flexor wrists and ankles—adorned with fine white Wickham's striae and lacy oral mucosal streaks. Potent topical corticosteroids relieve itching while lesions settle."
    },
    {
        "type": "sba",
        "category": "Dermatology / Ophthalmology / ENT",
        "scenario": "A 33-year-old man with chronic inflammatory lower back pain develops an acutely painful, red right eye with photophobia and blurred vision. Examination reveals circumcorneal ciliary flush and a small, irregular pupil that reacts sluggishly. What is the standard topical treatment?",
        "options": [
            "Topical corticosteroids and a cycloplegic (e.g. cyclopentolate)",
            "Topical chloramphenicol 0.5% drops alone",
            "Topical pilocarpine eye drops",
            "Topical antihistamine drops",
            "Over-the-counter artificial tears only"
        ],
        "correct_answer": "Topical corticosteroids and a cycloplegic (e.g. cyclopentolate)",
        "explanation": "Painful red eye, photophobia, ciliary flush, and a constricted irregular pupil (due to posterior synechiae) in a patient with suspected axial spondyloarthritis point straight to HLA-B27-associated acute anterior uveitis. Urgent ophthalmology treatment uses topical steroids to quell inflammation and a mydriatic/cycloplegic to dilate the pupil, relieve ciliary spasm, and break synechiae."
    },

    # =========================================================================
    # 3. ENDOCRINOLOGY / METABOLIC (4 Questions)
    # =========================================================================
    {
        "type": "sba",
        "category": "Endocrinology / Metabolic",
        "scenario": "A 59-year-old man with type 2 diabetes presents after 2 days of gastroenteritis with tachypnoea and vomiting. His capillary glucose is only 9.4 mmol/L, yet venous blood gas shows pH 7.18, bicarbonate 11 mmol/L, and blood ketones 5.2 mmol/L. Which medication most likely triggered this?",
        "options": [
            "Empagliflozin",
            "Metformin",
            "Gliclazide",
            "Sitagliptin",
            "Pioglitazone"
        ],
        "correct_answer": "Empagliflozin",
        "explanation": "Severe metabolic acidosis and ketonaemia with a normal or near-normal glucose (<11 mmol/L) is euglycaemic diabetic ketoacidosis—a critical trap in patients taking SGLT2 inhibitors (e.g. empagliflozin, dapagliflozin). Ongoing urinary glucose loss keeps blood sugar deceptively modest while dehydration triggers ketogenesis; always check blood ketones in unwell SGLT2 users."
    },
    {
        "type": "sba",
        "category": "Endocrinology / Metabolic",
        "scenario": "Two weeks after a viral upper respiratory infection, a 38-year-old woman develops palpitations, tremor, low-grade fever, and an exquisitely tender, firm thyroid gland. Bloods show TSH <0.05 mU/L, high free T4, and ESR 72 mm/hr; thyroid scintigraphy shows globally reduced uptake. What is the appropriate treatment?",
        "options": [
            "NSAIDs and a beta-blocker (e.g. propranolol)",
            "Oral carbimazole 40 mg daily",
            "Radioactive iodine ablation",
            "Urgent total thyroidectomy",
            "Oral levothyroxine immediately"
        ],
        "correct_answer": "NSAIDs and a beta-blocker (e.g. propranolol)",
        "explanation": "A painful tender thyroid following a viral illness, markedly elevated ESR, thyrotoxicosis, and low radioiodine uptake confirm subacute (de Quervain's) thyroiditis. Hyperthyroidism here reflects passive leakage of preformed hormone from damaged follicles rather than over-synthesis, so antithyroid drugs (carbimazole) do not work—manage pain with NSAIDs (or prednisolone) and adrenergic symptoms with propranolol."
    },
    {
        "type": "sba",
        "category": "Endocrinology / Metabolic",
        "scenario": "A 64-year-old housebound woman presents with generalised bone pain and a waddling gait from proximal muscle weakness. Bloods show low calcium, low phosphate, markedly raised alkaline phosphatase (ALP), elevated PTH, and severely low 25-hydroxyvitamin D. Pelvic X-ray shows linear Looser's zones. What is the diagnosis?",
        "options": [
            "Osteomalacia",
            "Osteoporosis",
            "Paget's disease of bone",
            "Primary hyperparathyroidism",
            "Multiple myeloma"
        ],
        "correct_answer": "Osteomalacia",
        "explanation": "Defective mineralisation of osteoid due to severe vitamin D deficiency produces bone pain, proximal myopathy, hypocalcaemia, hypophosphataemia, raised ALP, and secondary hyperparathyroidism. Pseudofractures (Looser's zones) on X-ray clinch osteomalacia; in contrast, osteoporosis shows entirely normal serum biochemistry."
    },
    {
        "type": "sba",
        "category": "Endocrinology / Metabolic",
        "scenario": "A 28-year-old woman presents with 8 months of secondary amenorrhoea and bilateral milky nipple discharge. Urine pregnancy test is negative, serum prolactin is 4,800 mU/L (normal <500), and pituitary MRI shows a 7 mm microadenoma. What is the first-line treatment?",
        "options": [
            "Oral cabergoline (dopamine agonist)",
            "Transsphenoidal pituitary surgery",
            "Combined oral contraceptive pill alone",
            "Oral octreotide",
            "Pituitary stereotactic radiotherapy"
        ],
        "correct_answer": "Oral cabergoline (dopamine agonist)",
        "explanation": "Amenorrhoea, galactorrhoea, markedly elevated prolactin, and a pituitary microadenoma confirm a prolactinoma. Because hypothalamic dopamine tonically inhibits prolactin secretion, oral dopamine agonists (cabergoline or bromocriptine) are first-line—normalising prolactin levels, restoring fertility, and shrinking the tumour without surgery."
    },

    # =========================================================================
    # 4. GASTROENTEROLOGY / CLINICAL NUTRITION (4 Questions)
    # =========================================================================
    {
        "type": "sba",
        "category": "Gastroenterology / Clinical Nutrition",
        "scenario": "A 54-year-old woman presents with fatigue, intense generalised itching, and yellow xanthelasma around her eyelids. Liver bloods show ALP 420 U/L with normal ALT, and immunology reveals strongly positive anti-mitochondrial antibodies (AMA). What is the first-line disease-modifying treatment?",
        "options": [
            "Ursodeoxycholic acid (UDCA)",
            "Oral prednisolone",
            "Oral methotrexate",
            "Oral penicillamine",
            "Urgent ERCP sphincterotomy"
        ],
        "correct_answer": "Ursodeoxycholic acid (UDCA)",
        "explanation": "Pruritus, fatigue, xanthelasma, a cholestatic liver profile, and AMA positivity in a middle-aged woman confirm primary biliary cholangitis (PBC)—an autoimmune destruction of intrahepatic bile ducts. Lifelong ursodeoxycholic acid (UDCA) slows histological progression and improves transplant-free survival (while colestyramine eases pruritus)."
    },
    {
        "type": "sba",
        "category": "Gastroenterology / Clinical Nutrition",
        "scenario": "An 81-year-old woman with recurrent biliary colic develops bilious vomiting and abdominal distension. Abdominal CT demonstrates dilated small-bowel loops, gas within the intrahepatic biliary tree (pneumobilia), and an obstructing calcified mass impacted at the ileocaecal valve. What is the diagnosis?",
        "options": [
            "Gallstone ileus",
            "Sigmoid volvulus",
            "Adhesive small-bowel obstruction",
            "Acute ascending cholangitis",
            "Intussusception"
        ],
        "correct_answer": "Gallstone ileus",
        "explanation": "Small-bowel obstruction, pneumobilia (air entering the biliary tree via a cholecystoduodenal fistula), and an ectopic gallstone make up Rigler's triad—diagnostic of gallstone ileus. Despite its name, it is a true mechanical obstruction, typically lodging at the narrowest part of the small bowel: the terminal ileum/ileocaecal valve."
    },
    {
        "type": "sba",
        "category": "Gastroenterology / Clinical Nutrition",
        "scenario": "A 36-year-old man with ulcerative colitis develops progressive pruritus and jaundice. Bloods show elevated ALP and positive p-ANCA, and MRCP demonstrates alternating strictures and dilatations creating a 'beaded' appearance of the bile ducts. This carries a high lifetime risk of which malignancy?",
        "options": [
            "Cholangiocarcinoma",
            "Gastric adenocarcinoma",
            "Pancreatic neuroendocrine tumour",
            "Oesophageal squamous cell carcinoma",
            "Renal cell carcinoma"
        ],
        "correct_answer": "Cholangiocarcinoma",
        "explanation": "Ulcerative colitis, cholestatic LFTs, p-ANCA positivity, and 'beaded' strictures on MRCP identify primary sclerosing cholangitis (PSC). PSC carries a 10–15% lifetime risk of cholangiocarcinoma (as well as markedly increasing colorectal cancer risk in UC, mandating annual colonoscopic surveillance)."
    },
    {
        "type": "sba",
        "category": "Gastroenterology / Clinical Nutrition",
        "scenario": "A 57-year-old man develops sudden excruciating retrosternal chest pain and breathlessness immediately after violent vomiting following a heavy meal. Examination reveals crackling subcutaneous emphysema over his neck, and chest X-ray shows pneumomediastinum and a left pleural effusion. What is the diagnosis?",
        "options": [
            "Boerhaave's syndrome (oesophageal perforation)",
            "Mallory-Weiss mucosal tear",
            "Acute myocardial infarction",
            "Spontaneous pneumothorax",
            "Acute pancreatitis"
        ],
        "correct_answer": "Boerhaave's syndrome (oesophageal perforation)",
        "explanation": "Violent retching followed by severe chest pain, neck subcutaneous emphysema, and pneumomediastinum (Mackler's triad) points to Boerhaave's syndrome—a full-thickness transmural oesophageal rupture, unlike a superficial Mallory-Weiss tear which causes painless haematemesis. Urgent surgical/endoscopic repair and broad-spectrum IV antibiotics are critical."
    },

    # =========================================================================
    # 5. INFECTIOUS DISEASES / HAEMATOLOGY / IMMUNOLOGY / ALLERGIES / GENETICS (4 Questions)
    # =========================================================================
    {
        "type": "sba",
        "category": "Infectious Diseases / Haematology / Immunology / Allergies / Genetics",
        "scenario": "A 26-year-old man has recurrent episodes of dramatic, non-itchy lip and laryngeal swelling alongside severe abdominal pain, with no urticarial wheals. Attacks fail to respond to adrenaline, antihistamines, or corticosteroids. Between attacks, serum C4 complement is consistently low. What is the underlying deficiency?",
        "options": [
            "C1-esterase inhibitor deficiency",
            "IgE mast cell hypersensitivity",
            "Selective IgA deficiency",
            "Factor XII deficiency",
            "Myeloperoxidase deficiency"
        ],
        "correct_answer": "C1-esterase inhibitor deficiency",
        "explanation": "Non-pruritic angioedema without urticaria that ignores adrenaline, antihistamines, and steroids—paired with a low C4 level—is classic for hereditary angioedema (C1-esterase inhibitor deficiency). Swelling is driven by excess bradykinin rather than histamine, so acute airway episodes require C1-inhibitor concentrate or icatibant."
    },
    {
        "type": "sba",
        "category": "Infectious Diseases / Haematology / Immunology / Allergies / Genetics",
        "scenario": "A 35-year-old woman presents with fever, fluctuating confusion, Hb 82 g/L, platelets 16 × 10⁹/L, and acute kidney injury, yet her PT and APTT are completely normal. Her blood film shows abundant fragmented red cells (schistocytes). What is the urgent first-line treatment?",
        "options": [
            "Urgent plasma exchange",
            "Immediate pooled platelet transfusion",
            "Intravenous heparin infusion",
            "Oral aspirin monotherapy",
            "Urgent splenectomy"
        ],
        "correct_answer": "Urgent plasma exchange",
        "explanation": "Microangiopathic haemolytic anaemia (schistocytes), severe thrombocytopenia, fever, neurological signs, and AKI with normal clotting define thrombotic thrombocytopenic purpura (TTP), caused by ADAMTS13 deficiency. Immediate plasma exchange removes inhibitory autoantibodies and restores ADAMTS13—never transfuse platelets unless life-threatening haemorrhage occurs, as this fuels microvascular thrombosis."
    },
    {
        "type": "sba",
        "category": "Infectious Diseases / Haematology / Immunology / Allergies / Genetics",
        "scenario": "A 34-year-old man returns from Nigeria 10 days ago with high swinging fevers, rigors, headache, thrombocytopenia, and mild jaundice. A single malaria rapid diagnostic test and first blood film are negative. What is the gold-standard diagnostic strategy?",
        "options": [
            "Three thick and thin blood films over 48 hours",
            "Exclude malaria based on the single negative film",
            "Single venous blood culture incubated for 5 days",
            "Empirical doxycycline without further testing",
            "Urine microscopy for malarial trophozoites"
        ],
        "correct_answer": "Three thick and thin blood films over 48 hours",
        "explanation": "Never rule out malaria after one negative blood film—parasitaemia fluctuates cyclically as synchronised schizonts rupture red cells, and early sequestration can hide parasites from peripheral blood. UK guidelines require three serial thick (sensitive) and thin (species-identifying) blood films 12–24 hours apart over 48 hours."
    },
    {
        "type": "sba",
        "category": "Infectious Diseases / Haematology / Immunology / Allergies / Genetics",
        "scenario": "A 66-year-old man receiving prophylactic low-molecular-weight heparin for 8 days after hip surgery develops a swollen calf from a new DVT while his platelets drop from 260 to 95 × 10⁹/L. What is the immunological mechanism behind this paradoxical thrombosis?",
        "options": [
            "IgG antibodies against platelet factor 4 (PF4)–heparin complexes",
            "Direct complement lysis of circulating megakaryocytes",
            "IgM cold agglutinins binding endothelial nitric oxide synthase",
            "Anti-cardiolipin antibodies inhibiting factor XIII",
            "Drug-induced immune suppression of hepatic thrombopoietin"
        ],
        "correct_answer": "IgG antibodies against platelet factor 4 (PF4)–heparin complexes",
        "explanation": "A >50% platelet drop starting 5–10 days after heparin exposure—paradoxically accompanied by new venous or arterial thrombosis—is heparin-induced thrombocytopenia (HIT). IgG antibodies cross-link PF4–heparin complexes on platelets, causing intense platelet activation and consumption. Stop all heparin immediately and switch to a non-heparin anticoagulant (e.g. argatroban or fondaparinux)."
    },

    # =========================================================================
    # 6. MUSCULOSKELETAL (4 Questions)
    # =========================================================================
    {
        "type": "sba",
        "category": "Musculoskeletal",
        "scenario": "A 72-year-old man notices his hats no longer fit, worsening bilateral hearing loss, and bowing of his right shin with deep aching pain. Bloods show an isolated raised alkaline phosphatase (ALP 680 U/L) with normal calcium, phosphate, and GGT. What is the first-line treatment for his bone pain?",
        "options": [
            "Bisphosphonate therapy (e.g. IV zoledronic acid)",
            "High-dose oral prednisolone",
            "Oral methotrexate",
            "Allopurinol",
            "Calcitonin nasal spray long-term"
        ],
        "correct_answer": "Bisphosphonate therapy (e.g. IV zoledronic acid)",
        "explanation": "Enlarging skull size, cranial nerve compression deafness, sabre-like tibial bowing, and an isolated high bone-derived ALP with normal calcium/phosphate point to Paget's disease of bone. Disordered osteoclastic resorption followed by chaotic woven bone formation responds well to potent bisphosphonates (zoledronic acid or risedronate)."
    },
    {
        "type": "sba",
        "category": "Musculoskeletal",
        "scenario": "A 22-year-old man falls onto an outstretched hand and has focal tenderness in the anatomical snuffbox and pain on axial thumb compression. Initial dedicated scaphoid X-rays show no fracture. What is the safest management?",
        "options": [
            "Immobilise the wrist and arrange MRI (or repeat X-ray in 10–14 days)",
            "Reassure him it is a wrist sprain and discharge without a splint",
            "Start physiotherapy mobilisation exercises immediately",
            "Perform open reduction and internal fixation today",
            "Apply a tight crepe bandage and review in 6 weeks"
        ],
        "correct_answer": "Immobilise the wrist and arrange MRI (or repeat X-ray in 10–14 days)",
        "explanation": "Anatomical snuffbox tenderness after a FOOSH must be treated as a scaphoid fracture even when initial X-rays look normal, as hairline fractures are frequently radiographically occult at presentation. Immobilise in a splint and arrange MRI (or repeat X-ray at 10–14 days)—missing one risks avascular necrosis of the proximal pole due to its retrograde blood supply."
    },
    {
        "type": "sba",
        "category": "Musculoskeletal",
        "scenario": "Three weeks after successful treatment for Chlamydia trachomatis urethritis, a 25-year-old man develops a painful swollen left knee (sterile joint aspirate), bilateral non-purulent conjunctivitis, and painless shallow red ulcers on his glans penis. What is the diagnosis?",
        "options": [
            "Reactive arthritis",
            "Disseminated gonococcal arthritis",
            "Septic arthritis",
            "Secondary syphilis",
            "Rheumatoid arthritis"
        ],
        "correct_answer": "Reactive arthritis",
        "explanation": "Sterile oligoarthritis, conjunctivitis, and urethritis ('can't see, can't pee, can't climb a tree') following a sexually transmitted (Chlamydia) or gastrointestinal (Campylobacter, Salmonella, Shigella) trigger confirm reactive arthritis. Circinate balanitis (painless glans erosions) and keratoderma blennorrhagica on the soles are classic extra-articular clues."
    },
    {
        "type": "sba",
        "category": "Musculoskeletal",
        "scenario": "A 51-year-old woman presents with severe Raynaud's phenomenon, tight shiny skin confined to her fingers (sclerodactyly), tiny dilated blood vessels over her cheeks, and troublesome acid reflux. Which autoantibody is classically associated with this limited cutaneous pattern?",
        "options": [
            "Anti-centromere antibodies",
            "Anti-Scl-70 (topoisomerase I) antibodies",
            "Anti-double-stranded DNA antibodies",
            "Anti-CCP antibodies",
            "Anti-Jo-1 antibodies"
        ],
        "correct_answer": "Anti-centromere antibodies",
        "explanation": "Calcinosis, Raynaud's, Esophageal dysmotility, Sclerodactyly, and Telangiectasia (CREST) represent limited cutaneous systemic sclerosis, strongly linked to anti-centromere antibodies (and late pulmonary arterial hypertension). Diffuse cutaneous systemic sclerosis, by contrast, is associated with anti-Scl-70 antibodies and pulmonary fibrosis."
    },

    # =========================================================================
    # 7. PAEDIATRICS (4 Questions)
    # =========================================================================
    {
        "type": "sba",
        "category": "Paediatrics",
        "scenario": "A 3-year-old boy has had a high fever for 6 days despite paracetamol, alongside bilateral non-purulent conjunctivitis, cracked red lips, a 'strawberry tongue', swollen hands and feet, and unilateral cervical lymphadenopathy. Alongside aspirin, which urgent treatment prevents coronary artery aneurysms?",
        "options": [
            "Intravenous immunoglobulin (IVIG)",
            "Intravenous benzylpenicillin",
            "Oral prednisolone monotherapy",
            "Oral aciclovir",
            "Intramuscular adrenaline"
        ],
        "correct_answer": "Intravenous immunoglobulin (IVIG)",
        "explanation": "Fever >=5 days plus at least 4 of the 5 'CRASH & Burn' criteria (Conjunctivitis, Rash, Adenopathy, Strawberry tongue/lips, Hand/foot oedema) confirms Kawasaki disease. Prompt IVIG (ideally within 10 days of fever onset) alongside aspirin slashes the risk of coronary artery aneurysms from ~25% to <5%."
    },
    {
        "type": "sba",
        "category": "Paediatrics",
        "scenario": "An unvaccinated 4-month-old infant has 2 weeks of paroxysmal coughing fits ending in a high-pitched inspiratory 'whoop' and post-cough vomiting. Full blood count shows a striking lymphocytosis (38 × 10⁹/L). Provided onset was within 21 days, what is the antibiotic of choice?",
        "options": [
            "Oral azithromycin or clarithromycin",
            "Oral amoxicillin",
            "Oral co-trimoxazole alone",
            "Oral ciprofloxacin",
            "No antibiotics; supportive care only"
        ],
        "correct_answer": "Oral azithromycin or clarithromycin",
        "explanation": "Paroxysmal coughing bouts, an inspiratory 'whoop', post-tussive vomiting, and marked lymphocytosis in an unvaccinated infant indicate pertussis (Bordetella pertussis). A macrolide (azithromycin or clarithromycin) given within 21 days cuts infectivity—requiring 48 hours of antibiotics (or 21 days from onset) off nursery."
    },
    {
        "type": "sba",
        "category": "Paediatrics",
        "scenario": "A thriving 3-week-old breastfed neonate remains persistently jaundiced, and his parents report his stools look pale and chalky while his urine leaves dark yellow stains on his nappy. Split bilirubin confirms a raised conjugated fraction. What critical diagnosis must be excluded immediately?",
        "options": [
            "Biliary atresia",
            "Physiological breast milk jaundice",
            "ABO haemolytic disease",
            "Gilbert's syndrome",
            "Congenital hypothyroidism"
        ],
        "correct_answer": "Biliary atresia",
        "explanation": "Prolonged neonatal jaundice (>14 days in term babies) with pale acholic stools, dark urine, and conjugated hyperbilirubinaemia (>25 µmol/L or >20% of total) signals biliary atresia until proven otherwise. Unlike harmless breast milk jaundice (unconjugated), biliary atresia needs Kasai portoenterostomy ideally before 6–8 weeks of age to prevent cirrhosis."
    },
    {
        "type": "sba",
        "category": "Paediatrics",
        "scenario": "An obese 13-year-old boy presents with a 3-week limp and intermittent right knee pain. Knee examination and knee X-rays are completely normal, but his right leg lies externally rotated and passive internal rotation of the right hip causes sharp groin pain. What is the diagnosis?",
        "options": [
            "Slipped capital femoral epiphysis (SCFE)",
            "Perthes disease",
            "Transient synovitis",
            "Osgood-Schlatter disease",
            "Juvenile idiopathic arthritis"
        ],
        "correct_answer": "Slipped capital femoral epiphysis (SCFE)",
        "explanation": "Obese adolescent boy + knee pain (referred via the obturator nerve) + obligate external rotation and lost internal rotation of the hip is a classic exam trap for slipped capital femoral epiphysis (SCFE). Never stop at a normal knee X-ray—always examine the hip and get frog-leg lateral pelvic X-rays before pinning."
    },

    # =========================================================================
    # 8. PHARMACOLOGY (4 Questions)
    # =========================================================================
    {
        "type": "sba",
        "category": "Pharmacology",
        "scenario": "A 72-year-old man is stabilised on oral amiodarone 200 mg daily for recurrent ventricular tachycardia. Which routine blood tests are mandatory every 6 months to detect the commonest organ toxicities?",
        "options": [
            "Thyroid function tests (TFTs) and liver function tests (LFTs)",
            "Serum amylase and fasting lipid profile",
            "Coagulation screen and serum ferritin",
            "Serum cortisol and serum magnesium",
            "Creatine kinase and serum urate"
        ],
        "correct_answer": "Thyroid function tests (TFTs) and liver function tests (LFTs)",
        "explanation": "Amiodarone is iodine-rich and heavily lipophilic with a huge half-life (~50 days), frequently causing both hypothyroidism and hyperthyroidism as well as hepatotoxicity (plus pulmonary fibrosis and corneal microdeposits). BNF mandates checking TFTs and LFTs before starting and every 6 months thereafter."
    },
    {
        "type": "sba",
        "category": "Pharmacology",
        "scenario": "A 65-year-old man taking clopidogrel 75 mg daily after an NSTEMI requires a proton pump inhibitor for dyspepsia. Why do MHRA and BNF advise avoiding omeprazole or esomeprazole with clopidogrel?",
        "options": [
            "They inhibit CYP2C19, blocking activation of the clopidogrel prodrug",
            "They induce CYP3A4, accelerating clopidogrel toxicity",
            "They chelate clopidogrel in the stomach, preventing absorption",
            "They cause fatal bone marrow suppression with antiplatelets",
            "They directly antagonise P2Y12 receptors on platelets"
        ],
        "correct_answer": "They inhibit CYP2C19, blocking activation of the clopidogrel prodrug",
        "explanation": "Clopidogrel is a prodrug that relies on hepatic CYP2C19 conversion to its active antiplatelet metabolite. Omeprazole and esomeprazole strongly inhibit CYP2C19, blunting clopidogrel's antiplatelet protection and increasing cardiovascular risk—choose lansoprazole or pantoprazole instead."
    },
    {
        "type": "sba",
        "category": "Pharmacology",
        "scenario": "Six weeks after starting lisinopril for hypertension, a 58-year-old non-smoking woman develops a persistent dry, tickly cough worse at night. Her chest examination and chest X-ray are clear. What causes this side effect and how should it be managed?",
        "options": [
            "Bradykinin accumulation; switch to an angiotensin receptor blocker (e.g. losartan)",
            "Histamine release; add an oral H1 antihistamine",
            "Cholinergic bronchospasm; add an inhaled corticosteroid",
            "Pulmonary fibrosis; stop lisinopril and refer for chest CT",
            "Renal prostaglandin surge; halve the lisinopril dose"
        ],
        "correct_answer": "Bradykinin accumulation; switch to an angiotensin receptor blocker (e.g. losartan)",
        "explanation": "ACE (kininase II) normally breaks down bradykinin in the pulmonary circulation; ACE inhibition causes bradykinin and substance P to accumulate, irritating bronchial C-fibres and triggering a dry cough in ~10–15% of patients. ARBs block angiotensin II receptors without affecting bradykinin, resolving the cough."
    },
    {
        "type": "sba",
        "category": "Pharmacology",
        "scenario": "Two hours after receiving intravenous metoclopramide for gastroenteritis vomiting, a 19-year-old woman develops painful involuntary neck twisting (torticollis) and fixed upward deviation of her eyes (oculogyric crisis). What is the immediate antidote?",
        "options": [
            "Intravenous or intramuscular procyclidine",
            "Intravenous naloxone",
            "Intravenous flumazenil",
            "Oral haloperidol",
            "Intravenous calcium gluconate"
        ],
        "correct_answer": "Intravenous or intramuscular procyclidine",
        "explanation": "Painful torticollis and an oculogyric crisis after a dopamine D2-receptor antagonist (like metoclopramide, especially in young women) represent an acute dystonic reaction caused by striatal cholinergic excess. An antimuscarinic agent such as IV or IM procyclidine reverses the spasm within minutes."
    },

    # =========================================================================
    # 9. PSYCHIATRY / NEUROLOGY (4 Questions)
    # =========================================================================
    {
        "type": "sba",
        "category": "Psychiatry / Neurology",
        "scenario": "A 34-year-old male smoker wakes from sleep at 2 am daily for the past week with agonising boring pain behind his left eye lasting 45 minutes. During attacks he paces restlessly and develops left eye tearing, nasal congestion, and ptosis. What is the first-line acute abortive treatment?",
        "options": [
            "High-flow 100% oxygen and subcutaneous sumatriptan",
            "Oral ibuprofen and sleeping in a dark room",
            "High-dose oral prednisolone alone for 6 months",
            "Oral carbamazepine",
            "Oral amitriptyline at bedtime"
        ],
        "correct_answer": "High-flow 100% oxygen and subcutaneous sumatriptan",
        "explanation": "Excruciating unilateral periorbital pain waking the patient at the same time nightly, accompanied by ipsilateral autonomic signs (tearing, rhinorrhoea, Horner's) and severe restlessness, confirms cluster headache. Oral triptans act too slowly—acute attacks are aborted using high-flow 100% oxygen (via non-rebreather mask) and subcutaneous (or nasal) sumatriptan, with verapamil for prophylaxis."
    },
    {
        "type": "sba",
        "category": "Psychiatry / Neurology",
        "scenario": "A 36-year-old man with treatment-resistant schizophrenia, stable on clozapine 400 mg/day for 3 years, quits smoking 20 cigarettes daily using nicotine patches. Two weeks later he develops severe sedation, hypersalivation, tachycardia, and a seizure. What caused this clozapine toxicity?",
        "options": [
            "Stopping tobacco hydrocarbons removes CYP1A2 induction, spiking clozapine levels",
            "Nicotine patches directly inhibit renal clearance of clozapine",
            "Smoking cessation causes acute serotonin excess",
            "Nicotine patches displace clozapine from plasma albumin",
            "Cigarette withdrawal doubles gut absorption of clozapine"
        ],
        "correct_answer": "Stopping tobacco hydrocarbons removes CYP1A2 induction, spiking clozapine levels",
        "explanation": "Polycyclic aromatic hydrocarbons in tobacco smoke (NOT nicotine itself) potently induce hepatic CYP1A2, which metabolises clozapine. Quitting smoking—even while wearing nicotine patches—rapidly eliminates this induction, causing plasma clozapine concentrations to surge by 50–100% within days; always monitor levels and cut the dose accordingly."
    },
    {
        "type": "sba",
        "category": "Psychiatry / Neurology",
        "scenario": "A 47-year-old woman taking lithium carbonate for 10 years presents with intense thirst and passing 5 litres of dilute urine daily. Serum glucose and calcium are normal, serum Na+ is 147 mmol/L, and urine osmolality remains low (<200 mOsm/kg) after exogenous desmopressin. What is the diagnosis?",
        "options": [
            "Nephrogenic diabetes insipidus",
            "Cranial diabetes insipidus",
            "Primary psychogenic polydipsia",
            "Syndrome of inappropriate ADH (SIADH)",
            "Osmotic diuresis from diabetes mellitus"
        ],
        "correct_answer": "Nephrogenic diabetes insipidus",
        "explanation": "Long-term lithium accumulates in renal collecting duct principal cells via ENaC channels and downregulates aquaporin-2 water channels, rendering the kidneys unresponsive to ADH. Persistent dilute polyuria despite desmopressin administration confirms nephrogenic (rather than cranial) diabetes insipidus."
    },
    {
        "type": "sba",
        "category": "Psychiatry / Neurology",
        "scenario": "A 62-year-old woman has recurrent 5-second paroxysms of excruciating electric-shock pain shooting across her right cheek, triggered by brushing her teeth or a cold breeze. Neurological examination and cranial nerves are entirely normal. What is the first-line medication?",
        "options": [
            "Oral carbamazepine",
            "Oral sumatriptan",
            "Oral prednisolone 60 mg daily",
            "Oral ibuprofen",
            "Oral propranolol"
        ],
        "correct_answer": "Oral carbamazepine",
        "explanation": "Brief (<2 minutes), lancinating electric-shock pains along the maxillary or mandibular trigeminal branches provoked by light touch, wind, or brushing teeth—with a normal neurological exam—confirm trigeminal neuralgia. NICE recommends oral carbamazepine first-line (and prompt neuroimaging if red flags like sensory loss or young onset are present)."
    },

    # =========================================================================
    # 10. RENAL / UROLOGY (4 Questions)
    # =========================================================================
    {
        "type": "sba",
        "category": "Renal / Urology",
        "scenario": "Ten days into oral flucloxacillin for cellulitis, a 63-year-old man develops a fever, maculopapular rash, joint aches, and acute kidney injury (creatinine 245 µmol/L). Bloods show peripheral eosinophilia, and urine microscopy reveals sterile pyuria with white cell casts. What is the diagnosis?",
        "options": [
            "Acute interstitial nephritis (AIN)",
            "Acute tubular necrosis (ATN)",
            "IgA nephropathy",
            "Post-streptococcal glomerulonephritis",
            "Haemolytic uraemic syndrome"
        ],
        "correct_answer": "Acute interstitial nephritis (AIN)",
        "explanation": "The hypersensitivity triad of fever, rash, and eosinophilia paired with AKI, sterile pyuria, and white cell casts shortly after starting a culprit drug (penicillins, NSAIDs, or PPIs) points to acute interstitial nephritis. Stop the offending antibiotic immediately; corticosteroids are considered if renal function fails to recover."
    },
    {
        "type": "sba",
        "category": "Renal / Urology",
        "scenario": "A 78-year-old man is found on his bathroom floor after a 14-hour long lie. He has AKI (creatinine 310 µmol/L), K+ 5.9 mmol/L, hypocalcaemia, and dark red-brown urine that tests 3+ for blood on dipstick—yet urine microscopy shows zero red blood cells. Which blood test confirms the underlying cause?",
        "options": [
            "Serum creatine kinase (CK)",
            "Serum complement C3 and C4",
            "Anti-GBM antibodies",
            "Serum prostate-specific antigen (PSA)",
            "D-dimer"
        ],
        "correct_answer": "Serum creatine kinase (CK)",
        "explanation": "Dipstick 'blood' reacts with haem groups in both haemoglobin and myoglobin; strongly positive dipstick haem with zero red cells on microscopy after prolonged immobility is a classic clue for myoglobinuria from rhabdomyolysis. A markedly elevated serum CK confirms skeletal muscle breakdown; aggressive IV fluid resuscitation protects against tubular obstruction."
    },
    {
        "type": "sba",
        "category": "Renal / Urology",
        "scenario": "A 64-year-old male smoker presents with painless haematuria, a palpable left flank mass, an elevated haemoglobin (188 g/L), and a newly developed left-sided varicocele that fails to empty when he lies flat. What anatomical mechanism explains this varicocele?",
        "options": [
            "Tumour thrombus obstructing the left renal vein",
            "Retroperitoneal fibrosis compressing the femoral vein",
            "Ectopic parathyroid-hormone-related peptide secretion",
            "Idiopathic incompetence of the right testicular vein valve",
            "Obstruction of the inferior mesenteric artery"
        ],
        "correct_answer": "Tumour thrombus obstructing the left renal vein",
        "explanation": "Painless haematuria, flank mass, and paraneoplastic polycythaemia (ectopic EPO) indicate renal cell carcinoma (RCC). Because the left gonadal vein drains perpendicularly into the left renal vein (unlike the right, which drains straight into the IVC), RCC tumour thrombus invading the left renal vein produces an acute left varicocele that stays engorged when supine."
    },
    {
        "type": "sba",
        "category": "Renal / Urology",
        "scenario": "A 69-year-old woman with stage 4 CKD (eGFR 22 mL/min/1.73m²) has normocytic anaemia (Hb 94 g/L), serum ferritin 38 µg/L, and transferrin saturation 14%. Before initiating an erythropoiesis-stimulating agent (ESA) such as darbepoetin, what must be addressed first?",
        "options": [
            "Correct iron deficiency first with iron replacement",
            "Transfuse two units of packed red cells",
            "Start oral vitamin B12 injections without iron",
            "Refer immediately for haemodialysis",
            "Start an ESA immediately and recheck iron in 6 months"
        ],
        "correct_answer": "Correct iron deficiency first with iron replacement",
        "explanation": "Renal anaemia in CKD involves both reduced erythropoietin and iron deficiency; in CKD, ferritin <100 µg/L or transferrin saturation <20% indicates absolute or functional iron deficiency. NICE NG203 mandates replenishing iron stores (usually IV iron in stage 4–5 CKD) before starting an ESA, because ESAs fail without adequate iron and increase thromboembolic/stroke risk."
    },

    # =========================================================================
    # 11. REPRODUCTIVE / OBSTETRICS & GYNAECOLOGY (4 Questions)
    # =========================================================================
    {
        "type": "sba",
        "category": "Reproductive / Obstetrics & Gynaecology",
        "scenario": "A 31-year-old woman with chronic hypertension at 34 weeks gestation presents with sudden severe, constant abdominal pain and dark vaginal bleeding. Examination shows a hard, tender 'woody' uterus and fetal bradycardia on CTG (90 bpm). What is the diagnosis?",
        "options": [
            "Placental abruption",
            "Placenta praevia",
            "Vasa praevia",
            "Round ligament stretching",
            "Normal early labour"
        ],
        "correct_answer": "Placental abruption",
        "explanation": "Painful third-trimester vaginal bleeding with a tense, tender 'woody' uterus and acute fetal distress (especially on a background of hypertension or smoking) indicates placental abruption. By contrast, placenta praevia typically presents with painless bright red bleeding and a soft, non-tender uterus."
    },
    {
        "type": "sba",
        "category": "Reproductive / Obstetrics & Gynaecology",
        "scenario": "A 29-year-old woman with polycystic ovary syndrome (PCOS, BMI 33 kg/m²) has only two menstrual bleeds per year and currently does not wish to conceive. Why do NICE guidelines recommend inducing a withdrawal bleed every 3–4 months (or using a COCP or LNG-IUD)?",
        "options": [
            "To prevent unopposed oestrogen-driven endometrial hyperplasia and cancer",
            "To shrink ovarian cysts and prevent ovarian torsion",
            "To cure peripheral insulin resistance",
            "To preserve ovarian follicle reserve for future IVF",
            "To prevent uterine leiomyosarcoma"
        ],
        "correct_answer": "To prevent unopposed oestrogen-driven endometrial hyperplasia and cancer",
        "explanation": "Chronic anovulation in PCOS deprives the endometrium of regular post-ovulatory progesterone while oestrogen continues unopposed—greatly raising the risk of endometrial hyperplasia and adenocarcinoma. Progestogen withdrawal bleeds every 3–4 months, a combined pill, or a levonorgestrel-IUD protect the endometrium."
    },
    {
        "type": "sba",
        "category": "Reproductive / Obstetrics & Gynaecology",
        "scenario": "Moments after delivering a 4.3 kg infant and an intact placenta, a 27-year-old woman suffers 900 mL of fresh vaginal bleeding. On abdominal palpation, her uterine fundus feels soft, boggy, and high above the umbilicus. What is the commonest cause and immediate bedside manoeuvre?",
        "options": [
            "Uterine atony; immediate uterine massage ('rubbing up the fundus') and IV oxytocin",
            "Cervical laceration; pack the vagina and observe",
            "Coagulopathy; await clotting screen before acting",
            "Uterine inversion; immediate hysterectomy",
            "Retained placental cotyledon; wait 2 hours before intervening"
        ],
        "correct_answer": "Uterine atony; immediate uterine massage ('rubbing up the fundus') and IV oxytocin",
        "explanation": "A soft, boggy, high fundus with heavy primary postpartum haemorrhage (PPH) accounts for ~70–80% of PPH cases: uterine atony (failure of myometrial fibres to contract and clamp spiral arteries—predisposed by fetal macrosomia). Immediate management is rubbing up a uterine contraction, emptying the bladder, and giving IV oxytocin/ergometrine."
    },
    {
        "type": "sba",
        "category": "Reproductive / Obstetrics & Gynaecology",
        "scenario": "A Rhesus-negative woman at 26 weeks gestation suffers blunt abdominal trauma in a minor car collision, with normal fetal movements and CTG. Alongside a maternal Kleihauer-Betke blood test to quantify fetomaternal haemorrhage, what must be administered within 72 hours?",
        "options": [
            "Intramuscular anti-D immunoglobulin",
            "Oral prednisolone",
            "Intravenous magnesium sulfate",
            "Intramuscular betamethasone alone",
            "Maternal Rho(D) vaccination"
        ],
        "correct_answer": "Intramuscular anti-D immunoglobulin",
        "explanation": "Abdominal trauma after 12–20 weeks is a potentially sensitising event for fetomaternal haemorrhage. Any non-sensitised Rhesus-D negative woman must receive intramuscular anti-D immunoglobulin within 72 hours to prevent alloimmunisation and future haemolytic disease of the newborn—with the Kleihauer test guiding whether extra anti-D is needed."
    },

    # =========================================================================
    # 12. RESPIRATORY (4 Questions)
    # =========================================================================
    {
        "type": "sba",
        "category": "Respiratory",
        "scenario": "A 39-year-old man with difficult-to-control asthma coughs up thick golden-brown mucus plugs. Investigations reveal marked peripheral eosinophilia, serum total IgE >1,000 kU/L, positive Aspergillus fumigatus IgE, and central (proximal) bronchiectasis on HRCT. What is the diagnosis?",
        "options": [
            "Allergic bronchopulmonary aspergillosis (ABPA)",
            "Invasive pulmonary aspergillosis",
            "Churg-Strauss syndrome (EGPA)",
            "Cystic fibrosis",
            "Pulmonary tuberculosis"
        ],
        "correct_answer": "Allergic bronchopulmonary aspergillosis (ABPA)",
        "explanation": "Refractory asthma with brown mucus plugs, marked eosinophilia, total IgE >1,000 kU/L, Aspergillus hypersensitivity, and proximal/central bronchiectasis on HRCT confirms ABPA—a hypersensitivity reaction to colonising Aspergillus airways treated with oral prednisolone (often alongside itraconazole to reduce fungal burden)."
    },
    {
        "type": "sba",
        "category": "Respiratory",
        "scenario": "A 31-year-old woman presents with fever, painful red nodules over both shins (erythema nodosum), and bilateral ankle swelling. Chest X-ray reveals symmetrical bilateral hilar lymphadenopathy, and serum calcium and ACE are elevated. What is this syndrome?",
        "options": [
            "Acute sarcoidosis (Löfgren's syndrome)",
            "Disseminated tuberculosis",
            "Hodgkin lymphoma",
            "Granulomatosis with polyangiitis",
            "Pulmonary histoplasmosis"
        ],
        "correct_answer": "Acute sarcoidosis (Löfgren's syndrome)",
        "explanation": "The triad of erythema nodosum, bilateral ankle arthralgia/arthritis, and bilateral hilar lymphadenopathy with fever defines Löfgren's syndrome—an acute presentation of sarcoidosis. Elevated serum calcium occurs because activated macrophages in non-caseating granulomas express 1-alpha-hydroxylase, converting vitamin D to active calcitriol; prognosis is typically excellent."
    },
    {
        "type": "sba",
        "category": "Respiratory",
        "scenario": "A 71-year-old man presents with 18 months of progressive exertional dyspnoea and dry cough. He has pronounced finger clubbing and fine bibasal end-inspiratory 'Velcro-like' crackles. High-resolution CT thorax shows subpleural reticular shadowing with basal 'honeycombing'. What is the diagnosis?",
        "options": [
            "Idiopathic pulmonary fibrosis",
            "Hypersensitivity pneumonitis",
            "Chronic obstructive pulmonary disease",
            "Bronchiectasis",
            "Pneumocystis jirovecii pneumonia"
        ],
        "correct_answer": "Idiopathic pulmonary fibrosis",
        "explanation": "Progressive breathlessness, dry cough, clubbing, fine Velcro-like basal crackles, and a usual interstitial pneumonia (UIP) pattern of basal subpleural honeycombing and traction bronchiectasis on HRCT identify idiopathic pulmonary fibrosis (IPF). Antifibrotics (pirfenidone or nintedanib) slow lung function decline."
    },
    {
        "type": "sba",
        "category": "Respiratory",
        "scenario": "A 73-year-old retired shipyard plumber presents with dull right chest pain, progressive breathlessness, weight loss, and a blood-stained right pleural effusion. CT thorax shows calcified pleural plaques and nodular circumferential pleural thickening encasing the right lung. What is the diagnosis?",
        "options": [
            "Malignant mesothelioma",
            "Benign asbestos pleural effusion",
            "Small cell lung carcinoma",
            "Empyema",
            "Asbestosis alone"
        ],
        "correct_answer": "Malignant mesothelioma",
        "explanation": "Occupational asbestos exposure (often 20–40 years earlier), dull chest pain, weight loss, bloody effusion, and circumferential nodular pleural thickening encasing the lung point to malignant mesothelioma (calcified plaques indicate prior asbestos exposure, not malignancy themselves). Unfortunately prognosis remains poor."
    }
]
