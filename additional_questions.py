# -*- coding: utf-8 -*-
"""
Professional Dilemmas (4 Questions: 2 Ranking, 2 Selection)
Concise, high-yield GMC Good Medical Practice and MSRA SJT scenarios.
"""

ADDITIONAL_QUESTIONS = [
    # ==========================================
    # PROFESSIONAL DILEMMAS - RANKING (2 Questions)
    # ==========================================
    {
        "exam": "MSRA",
        "type": "ranking",
        "category": "Professional Dilemmas",
        "scenario": "You are a GP. A 34-year-old woman breaks down during a consultation for facial bruising and discloses that her partner hits her at home, where their children aged 3 and 5 also live. She begs you not to tell anyone or call the police.\n\nRank the appropriateness of the following actions (1 = Most appropriate; 5 = Least appropriate).",
        "options": [
            "Listen empathetically, assess her immediate physical safety, and offer specialist domestic abuse support contacts.",
            "Explain sensitively that because young children live in the home, you have a statutory safeguarding duty to share concerns with Children's Social Care.",
            "Document her disclosures and examination findings objectively on a body map, and consult your practice safeguarding lead.",
            "Promise complete confidentiality and avoid any safeguarding referral to keep her trust.",
            "Phone her partner directly after clinic to confront him about the assault."
        ],
        "correct_answer": [
            "Listen empathetically, assess her immediate physical safety, and offer specialist domestic abuse support contacts.",
            "Explain sensitively that because young children live in the home, you have a statutory safeguarding duty to share concerns with Children's Social Care.",
            "Document her disclosures and examination findings objectively on a body map, and consult your practice safeguarding lead.",
            "Promise complete confidentiality and avoid any safeguarding referral to keep her trust.",
            "Phone her partner directly after clinic to confront him about the assault."
        ],
        "explanation": "Under GMC safeguarding guidance: (1) Prioritise compassionate safety assessment and domestic abuse signposting. (2) Be transparent that safeguarding children at risk overrides adult confidentiality—you must refer to Children's Social Care. (3) Keep objective body-mapped records and seek safeguarding lead input. (4) Promising secrecy puts the children at harm. (5) Confronting the perpetrator directly can severely endanger the woman and her children."
    },
    {
        "exam": "MSRA",
        "type": "ranking",
        "category": "Professional Dilemmas",
        "scenario": "You are an FY2 doctor. On Sunday evening, your sister-in-law texts asking you to write a private prescription for amoxicillin for her 4-year-old son, who has had an earache since Friday, so she can avoid taking him to out-of-hours care.\n\nRank the appropriateness of the following actions (1 = Most appropriate; 5 = Least appropriate).",
        "options": [
            "Politely decline to prescribe for a family member, explaining GMC guidance, and advise her to contact NHS 111 or the out-of-hours GP.",
            "Advise her on safe weight-based analgesia (paracetamol/ibuprofen) and clear red-flag symptoms requiring urgent review.",
            "Remind her to mention any antibiotic allergies or medical history to the assessing clinician.",
            "Write a private prescription after asking her to send a video of the child's throat.",
            "Ask a hospital colleague to sign a blank prescription in your name so your sister-in-law can collect amoxicillin."
        ],
        "correct_answer": [
            "Politely decline to prescribe for a family member, explaining GMC guidance, and advise her to contact NHS 111 or the out-of-hours GP.",
            "Advise her on safe weight-based analgesia (paracetamol/ibuprofen) and clear red-flag symptoms requiring urgent review.",
            "Remind her to mention any antibiotic allergies or medical history to the assessing clinician.",
            "Write a private prescription after asking her to send a video of the child's throat.",
            "Ask a hospital colleague to sign a blank prescription in your name so your sister-in-law can collect amoxicillin."
        ],
        "explanation": "GMC *Good practice in prescribing* states you must not prescribe for yourself or anyone with whom you have a close personal relationship except in emergencies—objectivity is compromised and ear infections require proper otoscopy and medical records. Offer general analgesia/red-flag safety advice while declining the prescription."
    },

    # ==========================================
    # PROFESSIONAL DILEMMAS - SELECTION (2 Questions)
    # ==========================================
    {
        "exam": "MSRA",
        "type": "selection",
        "category": "Professional Dilemmas",
        "scenario": "While preparing a joint sepsis audit poster with a fellow FY2 doctor for a regional conference, you notice he added 15 fabricated patient entries claiming 100% timely antibiotic delivery so your results look more impressive.\n\nSelect the THREE most appropriate actions.",
        "options": [
            "Speak to your colleague privately right away, point out the discrepancy, and insist the fabricated data be removed.",
            "Escalate the concern to your audit supervisor or supervising consultant if he refuses or fails to correct the dataset immediately.",
            "Refuse to submit the abstract or put your name on any poster containing inaccurate or fabricated data.",
            "Submit the poster as it is so neither of your portfolios loses points for the conference.",
            "Delete the 15 rows silently without telling your colleague or your supervisor.",
            "Fabricate 15 matching paper drug charts on the ward to support the spreadsheet.",
            "Ignore it because local audit data is rarely checked by conference judges.",
            "Name and shame the colleague in the hospital doctors' group chat."
        ],
        "correct_answer": [
            "Speak to your colleague privately right away, point out the discrepancy, and insist the fabricated data be removed.",
            "Escalate the concern to your audit supervisor or supervising consultant if he refuses or fails to correct the dataset immediately.",
            "Refuse to submit the abstract or put your name on any poster containing inaccurate or fabricated data."
        ],
        "explanation": "GMC *Good Medical Practice* demands complete honesty and probity in research, audits, and publications—falsifying data masks real sepsis delays and risks fitness-to-practise proceedings. Confront the colleague privately first, refuse to attach your name to falsified work, and escalate to your clinical/audit supervisor."
    },
    {
        "exam": "MSRA",
        "type": "selection",
        "category": "Professional Dilemmas",
        "scenario": "You are a GP trainee seeing a 62-year-old woman who speaks limited English for 6 weeks of postmenopausal bleeding. Her 11-year-old grandson has come with her and offers to translate everything during the consultation and examination.\n\nSelect the THREE most appropriate actions.",
        "options": [
            "Politely decline using the 11-year-old child to translate for an intimate and potentially serious consultation.",
            "Arrange an accredited professional telephone or face-to-face medical interpreter before taking the full history.",
            "Explain the need for an urgent 2-week wait gynaecology referral clearly via the professional interpreter and document this.",
            "Proceed using the 11-year-old grandson to translate the gynaecological history and transvaginal scan explanation to save time.",
            "Ask the grandson to translate while you perform the bimanual and speculum examination.",
            "Reschedule the patient without an interpreter and tell her to bring an adult neighbour instead.",
            "Send her home with reassurance because post-menopausal spotting is normal.",
            "Hand her an English-only leaflet on endometrial cancer without using an interpreter."
        ],
        "correct_answer": [
            "Politely decline using the 11-year-old child to translate for an intimate and potentially serious consultation.",
            "Arrange an accredited professional telephone or face-to-face medical interpreter before taking the full history.",
            "Explain the need for an urgent 2-week wait gynaecology referral clearly via the professional interpreter and document this."
        ],
        "explanation": "Children should never be used as medical interpreters—especially for intimate symptoms or possible malignancy (here postmenopausal bleeding requires an urgent 2-week wait referral)—as it breaches safeguarding, causes distress, and risks inaccurate translation. Always use a trained professional interpreter and document clearly."
    }
]
