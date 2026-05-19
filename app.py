import streamlit as st
import json
import os

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="MedCode Pro — CPC/CCA/CCS Trainer",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
div[data-testid="stSidebarContent"] { padding-top: 1rem; }
.block-container { padding-top: 1.5rem; padding-bottom: 2rem; }
.report-box {
    background: #f7f9fc; border: 1px solid #dde3ec; border-radius: 8px;
    padding: 18px; font-family: 'Courier New', monospace; font-size: 13px;
    line-height: 1.85; white-space: pre-wrap; max-height: 540px; overflow-y: auto;
}
.tag-pill {
    display: inline-block; font-size: 11px; font-weight: 600;
    padding: 2px 9px; border-radius: 12px; margin: 2px;
}
.result-row { padding: 6px 0; border-bottom: 1px solid #eee; font-size: 13px; }
.result-row:last-child { border-bottom: none; }
div[data-testid="metric-container"] { background: #f7f9fc; border-radius: 8px; padding: 10px; }
</style>
""", unsafe_allow_html=True)


# ── Persistence ───────────────────────────────────────────────────────────────
SCORES_FILE   = "medcode_scores.json"
AI_CASES_FILE = "medcode_ai_cases.json"
SETTINGS_FILE = "medcode_settings.json"

def load_json(filename, default):
    if os.path.exists(filename):
        try:
            with open(filename, "r") as f:
                return json.load(f)
        except Exception:
            pass
    return default

def save_json(filename, data):
    with open(filename, "w") as f:
        json.dump(data, f, indent=2)


# ── Case data ─────────────────────────────────────────────────────────────────
BUILTIN_CASES = [
{
"id":1,"name":"Miriam Chen","dob":"05/12/1956","age":68,"sex":"F",
"date":"05/02/2026","encounter":"Office Visit","specialty":"Internal Medicine",
"difficulty":"Intermediate","cert":["CPC","CCA"],"code_types":["ICD-10-CM","CPT"],
"report":"""PATIENT: Miriam Chen, 68F  |  DOB: 05/12/1956
DATE: 05/02/2026  |  PROVIDER: Dr. Sarah Okonkwo, MD — Internal Medicine

CHIEF COMPLAINT: Routine follow-up for diabetes and chronic kidney disease.

HPI: Ms. Chen is a 68-year-old female presenting for a scheduled visit. She has a
12-year history of type 2 diabetes mellitus. Labs from last week show eGFR 42 (down
from 48 three months ago) and urine albumin-to-creatinine ratio elevated at 380.
A1C today is 8.1%. BP consistently above goal. Good compliance with medications.

VITALS: BP 142/88, HR 76, Wt 182 lbs, BMI 29.4

EXAM: Alert, no distress. CV: RRR. Resp: clear. Ext: 1+ bilateral LE edema.

LABS: A1C 8.1%, Cr 1.6, BUN 24, eGFR 42, K 4.8. UA: proteinuria 3+.

ASSESSMENT & PLAN:
1. Type 2 DM with diabetic CKD — A1C elevated; adjust insulin; dietitian referral.
2. CKD stage 3b — eGFR declining; nephrology referral placed.
3. Essential hypertension — add amlodipine 5mg; continue lisinopril.

MDM: Established patient, high complexity. Time: 42 minutes.""",
"hint":"T2DM with diabetic CKD uses a combination code — do NOT code them separately. eGFR 42 = CKD stage 3b. Established patient, high complexity E&M.",
"icd10":["E11.22","N18.32","I10"],"cpt":["99215"],"hcpcs":[],
"explain":{
"E11.22":"Type 2 DM with diabetic chronic kidney disease — combination code replaces coding E11.9 + N18 separately",
"N18.32":"CKD stage 3b — eGFR 30–44",
"I10":"Essential (primary) hypertension",
"99215":"Office visit, established patient, high complexity MDM or 40–54 min total time"}
},

{
"id":2,"name":"Robert Taggart","dob":"03/18/1969","age":57,"sex":"M",
"date":"05/05/2026","encounter":"Office Visit","specialty":"Internal Medicine",
"difficulty":"Beginner","cert":["CPC","CCA","CCS"],"code_types":["ICD-10-CM","CPT"],
"report":"""PATIENT: Robert Taggart, 57M  |  DOB: 03/18/1969
DATE: 05/05/2026  |  PROVIDER: Dr. James Mehta, MD — Family Medicine

CHIEF COMPLAINT: New patient complete checkup.

HPI: Mr. Taggart is a 57-year-old male presenting as a new patient. No significant
past medical history. Non-smoker, social drinker, no regular medications.

VITALS: BP 122/78, HR 68, BMI 24.2, Temp 98.6°F

EXAM: Alert, well-appearing. HEENT: normal. CV: RRR, no murmurs.
Resp: clear bilaterally. Abd: soft, non-tender. Neuro: intact.

PREVENTIVE SERVICES: Colonoscopy recommended (age 45+), PSA discussed, lipid
panel ordered. Influenza vaccine administered today (quadrivalent, 0.5 mL IM).

ASSESSMENT & PLAN:
1. Preventive medicine visit, new patient, age 50–64.
2. Lipid panel ordered — review at follow-up.
3. Flu vaccine administered today.

Note: NEW patient to this practice.""",
"hint":"New patient preventive visit age 50–64 has its own CPT. Don't forget: flu vaccine has two codes — the product (vaccine itself) AND the administration. ICD-10 for a wellness visit is a Z code.",
"icd10":["Z00.00"],"cpt":["99386","90471","90686"],"hcpcs":[],
"explain":{
"Z00.00":"Encounter for general adult medical examination without abnormal findings",
"99386":"Preventive medicine visit, NEW patient, age 40–64 (99395 = established patient)",
"90471":"Immunization administration, first injection",
"90686":"Influenza virus vaccine, quadrivalent (IIV4), 0.5 mL, for intramuscular use"}
},

{
"id":3,"name":"Linda Pratt","dob":"09/25/1984","age":41,"sex":"F",
"date":"05/07/2026","encounter":"Office Visit","specialty":"Internal Medicine",
"difficulty":"Beginner","cert":["CPC","CCA"],"code_types":["ICD-10-CM","CPT"],
"report":"""PATIENT: Linda Pratt, 41F  |  DOB: 09/25/1984
DATE: 05/07/2026  |  PROVIDER: Dr. Marcus Hill, MD — Family Medicine

CHIEF COMPLAINT: Sore throat, fever, right ear pain for 3 days.

HPI: Ms. Pratt presents with 3 days of sore throat, difficulty swallowing, low-grade
fever (101.2°F at home), and right ear pain. No sick contacts. No drug allergies.

VITALS: BP 118/74, HR 88, Temp 101.6°F

EXAM: Pharynx: erythematous with tonsillar exudates bilaterally.
Rapid strep test: POSITIVE.
Right TM: mildly injected. Neck: tender anterior cervical lymphadenopathy.

ASSESSMENT & PLAN:
1. Streptococcal pharyngitis — amoxicillin 500mg TID x 10 days.
2. Acute right otitis media — monitor; ibuprofen for discomfort.

MDM: Low complexity, established patient.""",
"hint":"Strep pharyngitis has its own specific ICD-10 code (not just unspecified pharyngitis J02.9). Otitis media codes require laterality — right ear. Low complexity established patient visit.",
"icd10":["J02.0","H66.91"],"cpt":["99213"],"hcpcs":[],
"explain":{
"J02.0":"Streptococcal pharyngitis — positive rapid strep test confirms streptococcal origin",
"H66.91":"Otitis media, unspecified, right ear — H66.91 = right, H66.92 = left, H66.90 = unspecified ear",
"99213":"Office visit, established patient, low-moderate complexity or 20–29 min"}
},

{
"id":4,"name":"Gerald Watkins","dob":"11/02/1952","age":73,"sex":"M",
"date":"05/10/2026","encounter":"Emergency Department","specialty":"Emergency Medicine",
"difficulty":"Intermediate","cert":["CPC","CCA","CCS"],"code_types":["ICD-10-CM","CPT"],
"report":"""PATIENT: Gerald Watkins, 73M  |  DOB: 11/02/1952
DATE: 05/10/2026  |  PROVIDER: Dr. Ana Castillo, MD — Emergency Medicine

CHIEF COMPLAINT: Acute chest pain and shortness of breath.

HPI: 73-year-old male with hypertension and hyperlipidemia, presenting via EMS
with sudden substernal chest pain 8/10, radiating to left arm, onset 90 min ago.
Associated diaphoresis and dyspnea. Aspirin 325mg given by EMS en route.

VITALS: BP 158/96, HR 104, O2 sat 93% on RA, RR 22

EKG: ST elevation in leads II, III, aVF — inferior STEMI. Immediate cath lab activation.

LABS: Troponin I 2.4 ng/mL (markedly elevated). Cr 1.1.

PROCEDURE: Transferred emergently to cath lab. PCI with drug-eluting stent
placement to right coronary artery (RCA) performed.

ASSESSMENT:
1. STEMI, inferior wall — PCI with DES to RCA performed.
2. Hypertension.  3. Hyperlipidemia.""",
"hint":"Inferior STEMI involves other coronary artery of inferior wall (I21.19). ED visit is high complexity (99285). PCI with stent to a single coronary artery = 92928. Do NOT code symptoms (chest pain) when the definitive diagnosis is documented.",
"icd10":["I21.19","I10","E78.5"],"cpt":["99285","92928"],"hcpcs":[],
"explain":{
"I21.19":"ST elevation MI involving other coronary artery of inferior wall — RCA supplies inferior wall",
"I10":"Essential hypertension",
"E78.5":"Hyperlipidemia, unspecified",
"99285":"Emergency department visit, high complexity MDM",
"92928":"Percutaneous transcatheter placement of intracoronary stent, with angioplasty; single major coronary artery"}
},

{
"id":5,"name":"Tanya Brooks","dob":"07/14/1991","age":34,"sex":"F",
"date":"05/03/2026","encounter":"Emergency Department","specialty":"Emergency Medicine",
"difficulty":"Beginner","cert":["CPC","CCA"],"code_types":["ICD-10-CM","CPT"],
"report":"""PATIENT: Tanya Brooks, 34F  |  DOB: 07/14/1991
DATE: 05/03/2026  |  PROVIDER: Dr. Devon Pierce, MD — Emergency Medicine

CHIEF COMPLAINT: Laceration to right forearm after glass injury.

HPI: Ms. Brooks is a 34-year-old female with a 3.5 cm laceration to the right forearm
sustained when she tripped and fell through a glass door at home, approximately 1 hour
ago. Otherwise healthy, no medications, tetanus up to date.

VITALS: BP 116/72, HR 80, Temp 98.2°F

EXAM: Right forearm: 3.5 cm clean laceration, moderate depth, no tendon or
neurovascular involvement. Wound irrigated and explored.

PROCEDURE: Simple repair, 3.5 cm laceration right forearm, 4-0 nylon sutures.
Local anesthesia administered. Sterile dressing applied.

ASSESSMENT:
1. Laceration right forearm — simple repair performed.
2. Mechanism: tripped and fell through glass door at home.""",
"hint":"Simple repair CPT codes are by anatomic site and TOTAL LENGTH. 3.5 cm forearm = 12002 (2.6–7.5 cm, extremities). ICD-10 needs the wound code AND an external cause code (how it happened). ED E&M is moderate complexity for a single straightforward injury.",
"icd10":["S51.811A","W18.09xA"],"cpt":["99283","12002"],"hcpcs":[],
"explain":{
"S51.811A":"Open wound (laceration) of right forearm, initial encounter — S51.81 = right forearm, A = initial encounter",
"W18.09xA":"Fall on same level due to slipping/tripping, initial encounter — external cause for how injury occurred",
"99283":"ED visit, moderate complexity MDM",
"12002":"Simple repair, scalp/neck/axillae/trunk/extremities, 2.6–7.5 cm — drives code even with a single wound in this range"}
},

{
"id":6,"name":"Harold Nguyen","dob":"02/28/1960","age":66,"sex":"M",
"date":"05/14/2026","encounter":"Inpatient Admission","specialty":"Internal Medicine",
"difficulty":"Intermediate","cert":["CCA","CCS"],"code_types":["ICD-10-CM","CPT"],
"report":"""PATIENT: Harold Nguyen, 66M  |  DOB: 02/28/1960
DATE ADMITTED: 05/14/2026  |  PROVIDER: Dr. Patricia Osei, MD — Hospitalist

CHIEF COMPLAINT: Worsening shortness of breath, lower extremity edema.

HPI: 66-year-old male with known systolic heart failure (EF 35%) admitted for acute
decompensation. Reports 5-day history of worsening dyspnea on exertion, 3-pillow
orthopnea, bilateral leg swelling. Gained 8 lbs in 5 days. Ran out of furosemide 1 week ago.

VITALS: BP 148/92, HR 98, O2 sat 89% on RA (improved to 95% with 2L NC), RR 24

EXAM: JVD elevated. Bibasilar crackles. 3+ bilateral pitting edema to knees.

LABS: BNP 1,840. Cr 1.8 (baseline 1.2). CXR: pulmonary vascular congestion,
pleural effusions. ECHO: EF 30%, severely reduced.

ASSESSMENT & PLAN:
1. Acute-on-chronic systolic CHF — IV furosemide 80mg BID, fluid restriction.
2. Acute kidney injury — monitor Cr, hold ACEi.
3. Type 2 DM — hold metformin given AKI; sliding scale insulin.

Admit for high-complexity inpatient care.""",
"hint":"Acute-on-chronic systolic CHF is NOT I50.9 — it has its own specific code (I50.23). Acute kidney injury gets its own code (N17.9). High complexity initial hospital admission = 99223.",
"icd10":["I50.23","N17.9","E11.9"],"cpt":["99223"],"hcpcs":[],
"explain":{
"I50.23":"Acute-on-chronic systolic (congestive) heart failure — I50.2x series = systolic; .23 = acute-on-chronic",
"N17.9":"Acute kidney injury, unspecified — Cr rose from baseline 1.2 to 1.8",
"E11.9":"Type 2 diabetes mellitus, without complications",
"99223":"Initial hospital inpatient care, high complexity MDM or 75+ min"}
},

{
"id":7,"name":"Angela Fonseca","dob":"04/08/1972","age":54,"sex":"F",
"date":"05/09/2026","encounter":"Inpatient — Subsequent Care","specialty":"Internal Medicine",
"difficulty":"Intermediate","cert":["CCA","CCS"],"code_types":["ICD-10-CM","CPT"],
"report":"""PATIENT: Angela Fonseca, 54F  |  Hospital Day 2
DATE: 05/09/2026  |  PROVIDER: Dr. Kwame Asante, MD — Hospitalist

SUBJECTIVE: Admitted yesterday for community-acquired pneumonia. Reports improved
breathing today, less cough. Tolerating oral intake.

VITALS: BP 128/80, HR 82, Temp 99.4°F (down from 101.8), O2 sat 95% on 2L NC.

EXAM: Improved. Resp: decreased crackles RLL. Some dullness to percussion at right base.

DATA: Blood cultures pending x2. WBC trending down (12.4 from 17.8).
CXR: RLL consolidation, improving.

ASSESSMENT & PLAN:
1. Community-acquired pneumonia, RLL — continue ceftriaxone + azithromycin IV.
   Plan transition to oral antibiotics tomorrow if continues to improve.
2. Type 2 DM, on insulin — blood glucose well controlled, continue sliding scale.
3. Hypertension — BP at goal on home medications.

Subsequent hospital care, moderate complexity.""",
"hint":"SUBSEQUENT hospital care (not an admission) uses a different CPT code range (9923x). CAP without an identified organism = J18.9. This is moderate complexity = 99232.",
"icd10":["J18.9","E11.9","I10"],"cpt":["99232"],"hcpcs":[],
"explain":{
"J18.9":"Pneumonia, unspecified organism — use when specific pathogen not identified (CAP NOS)",
"E11.9":"Type 2 diabetes mellitus, without complications",
"I10":"Essential hypertension",
"99232":"Subsequent hospital care, moderate complexity MDM or 35–44 min"}
},

{
"id":8,"name":"Frederick Yates","dob":"12/10/1948","age":77,"sex":"M",
"date":"05/11/2026","encounter":"Inpatient — Discharge","specialty":"Internal Medicine",
"difficulty":"Beginner","cert":["CCA","CCS"],"code_types":["ICD-10-CM","CPT"],
"report":"""PATIENT: Frederick Yates, 77M  |  Discharge Day
DATE: 05/11/2026  |  PROVIDER: Dr. Sandra Bloom, MD — Hospitalist

Hospital Course: Admitted 3 days ago for pneumonia. Responded well to IV antibiotics.
BPs controlled. Ambulates independently. Family meeting held; discharge plan discussed.

VITALS: Afebrile, BP 128/78, O2 sat 97% on room air.

DISCHARGE CONDITION: Stable / improved.

DISCHARGE INSTRUCTIONS: Oral amoxicillin-clavulanate x 5 days. Follow up with PCP
in 5–7 days. Return to ED for worsening SOB, fever, or confusion.

DISCHARGE DIAGNOSES:
1. Community-acquired pneumonia — resolved / improving.
2. Essential hypertension — well controlled.
3. Type 2 diabetes mellitus — A1C obtained; review at PCP.

DISCHARGE SERVICES: Prescriptions sent. Follow-up arranged. Medication reconciliation
completed. Total time for discharge services: 35 minutes.""",
"hint":"Discharge day management is its own CPT code family. Key distinction: <= 30 min = 99238, > 30 min = 99239. Time is documented as 35 minutes here. Code the same principal diagnoses.",
"icd10":["J18.9","I10","E11.9"],"cpt":["99239"],"hcpcs":[],
"explain":{
"J18.9":"Pneumonia, unspecified organism — principal (first-listed) diagnosis",
"I10":"Essential hypertension",
"E11.9":"Type 2 diabetes mellitus, without complications",
"99239":"Hospital discharge day management, more than 30 minutes — 35 min documented here"}
},

{
"id":9,"name":"Sophie Kazan","dob":"03/22/1985","age":41,"sex":"F",
"date":"05/06/2026","encounter":"Outpatient Surgery","specialty":"Surgery",
"difficulty":"Intermediate","cert":["CPC","CCA"],"code_types":["ICD-10-CM","CPT"],
"report":"""PATIENT: Sophie Kazan, 41F  |  DOB: 03/22/1985
DATE: 05/06/2026  |  SURGEON: Dr. Philip Vance, MD — General Surgery

PRE-OP DX: Acute cholecystitis with cholelithiasis.
POST-OP DX: Same.
PROCEDURE: Laparoscopic cholecystectomy.
ANESTHESIA: General.

INDICATIONS: 41F with 3-month history of RUQ pain/nausea, gallstones confirmed
on ultrasound, now presenting with acute cholecystitis (thickened gallbladder wall,
pericholecystic fluid on imaging).

OPERATIVE REPORT: Standard 4-port laparoscopic technique. Significant pericholecystic
inflammation. Critical view of safety achieved. Cystic duct and artery clipped and
divided. Gallbladder removed without spillage. Specimen sent to pathology.

EBL: Minimal. Complications: None.""",
"hint":"Acute cholecystitis WITH cholelithiasis = combination code K80.00 (not coded separately). Laparoscopic cholecystectomy (47562) is different from open (47600). Specimen to pathology = add 88302.",
"icd10":["K80.00"],"cpt":["47562","88302"],"hcpcs":[],
"explain":{
"K80.00":"Calculus of gallbladder with acute cholecystitis, without obstruction — combination code",
"47562":"Laparoscopic cholecystectomy (open would be 47600/47605)",
"88302":"Surgical pathology, level II — gallbladder for routine pathologic examination"}
},

{
"id":10,"name":"Marcus Webb","dob":"08/19/1967","age":58,"sex":"M",
"date":"05/08/2026","encounter":"Outpatient Surgery","specialty":"Orthopedics",
"difficulty":"Intermediate","cert":["CPC","CCA"],"code_types":["ICD-10-CM","CPT"],
"report":"""PATIENT: Marcus Webb, 58M  |  DOB: 08/19/1967
DATE: 05/08/2026  |  SURGEON: Dr. Renee Holloway, MD — Orthopedic Surgery

PRE-OP DX: Medial meniscus tear, right knee.
POST-OP DX: Bucket-handle tear confirmed.
PROCEDURE: Arthroscopy, right knee, with medial meniscectomy.
ANESTHESIA: Spinal.

INDICATIONS: 3 months of medial knee pain with locking and catching. MRI demonstrated
bucket-handle tear of the medial meniscus. Conservative therapy failed.

OPERATIVE REPORT: Standard anterolateral and anteromedial portals. Diagnostic arthroscopy
confirmed bucket-handle tear of medial meniscus. Unstable fragment excised with shavers/biters.
Meniscal rim intact and smooth. Lateral compartment and patellofemoral joint normal.
ACL intact. Joint irrigated. Portals closed.

EBL: Minimal. Complications: None. Patient discharged same day.""",
"hint":"Medial meniscus tear ICD-10 requires laterality (right knee). Surgical arthroscopy with meniscectomy = 29881 (covers medial OR lateral). This is different from diagnostic arthroscopy (29870) or partial medial meniscectomy.",
"icd10":["M23.211"],"cpt":["29881"],"hcpcs":[],
"explain":{
"M23.211":"Derangement of medial meniscus due to old tear, right knee — M23.2 = derangement, .21 = medial meniscus, 1 = right knee",
"29881":"Arthroscopy, knee, surgical; with meniscectomy including meniscal shaving — same code for medial or lateral"}
},

{
"id":11,"name":"Diane Lowery","dob":"01/30/1975","age":51,"sex":"F",
"date":"05/13/2026","encounter":"Outpatient Surgery","specialty":"Surgery",
"difficulty":"Beginner","cert":["CPC","CCA"],"code_types":["ICD-10-CM","CPT"],
"report":"""PATIENT: Diane Lowery, 51F  |  DOB: 01/30/1975
DATE: 05/13/2026  |  SURGEON: Dr. Chris Park, MD — Colorectal Surgery

PROCEDURE: Colonoscopy with polypectomy.
ANESTHESIA: Moderate sedation.

INDICATION: Routine colorectal cancer screening. Last colonoscopy 10 years ago,
no polyps. Family history positive for colon cancer (father, age 67).

PROCEDURE NOTE: Colonoscope advanced to cecum. Good prep. Two polyps identified:
(1) 8mm sessile polyp, sigmoid colon — removed by hot snare polypectomy.
(2) 5mm polyp, descending colon — removed by cold forceps.
Total withdrawal time: 12 minutes. No complications. Both specimens to pathology.

IMPRESSION: Two polyps removed. Recommend repeat colonoscopy in 3 years.""",
"hint":"Colonoscopy with SNARE polypectomy = 45385 (this code applies even if cold forceps was also used on a second polyp — snare technique drives the code). Screening colonoscopy = Z12.11 as first-listed; polyp found = K63.5 as additional diagnosis.",
"icd10":["Z12.11","K63.5"],"cpt":["45385"],"hcpcs":[],
"explain":{
"Z12.11":"Encounter for screening for malignant neoplasm of colon — first-listed for a screening exam",
"K63.5":"Polyp of colon — code as additional diagnosis since polyps were found and removed",
"45385":"Colonoscopy with removal of tumor/polyp by snare technique — snare polypectomy upgrades from diagnostic (45378) to this code"}
},

{
"id":12,"name":"Owen Tremblay","dob":"06/05/1943","age":82,"sex":"M",
"date":"05/04/2026","encounter":"Outpatient Surgery","specialty":"Surgery",
"difficulty":"Beginner","cert":["CPC","CCA"],"code_types":["ICD-10-CM","CPT"],
"report":"""PATIENT: Owen Tremblay, 82M  |  DOB: 06/05/1943
DATE: 05/04/2026  |  SURGEON: Dr. Alicia Monroe, MD — Ophthalmology

PRE-OP DX: Cataract, right eye — age-related nuclear sclerosis, visually significant.
POST-OP DX: Same.
PROCEDURE: Phacoemulsification with IOL implantation, right eye.
ANESTHESIA: Topical + IV sedation.

INDICATIONS: Progressive difficulty with right eye vision over 6 months. Best corrected
VA: 20/80 right eye. Nuclear sclerotic cataract confirmed by exam.

OPERATIVE REPORT: Temporal clear corneal incision. Capsulorhexis. Phacoemulsification
used to remove nuclear material. Cortex aspirated. Posterior capsule intact.
Foldable posterior chamber monofocal IOL inserted into capsular bag and centered.
Wound sealed without suture. Patch and shield placed.

EBL: None. Complications: None.""",
"hint":"Cataract surgery CPT (66984) covers phacoemulsification AND lens implantation together as one code. For the diagnosis: adult nuclear sclerotic cataract = H26.12 (age-related nuclear), right eye. Note: H26.11 is juvenile/infantile — different code.",
"icd10":["H26.12"],"cpt":["66984"],"hcpcs":[],
"explain":{
"H26.12":"Anterior subcapsular polar age-related cataract — for nuclear sclerosis in an adult; right eye specified",
"66984":"Extracapsular cataract removal with IOL prosthesis (1-stage), manual or mechanical technique (phacoemulsification)"}
},

{
"id":13,"name":"Joyce Hendricks","dob":"10/14/1956","age":69,"sex":"F",
"date":"05/01/2026","encounter":"Outpatient Surgery","specialty":"Surgery",
"difficulty":"Beginner","cert":["CPC","CCA"],"code_types":["ICD-10-CM","CPT"],
"report":"""PATIENT: Joyce Hendricks, 69F  |  DOB: 10/14/1956
DATE: 05/01/2026  |  SURGEON: Dr. Nathaniel Cohen, MD — General Surgery

PRE-OP DX: Right inguinal hernia, reducible, initial.
POST-OP DX: Same.
PROCEDURE: Open repair, right inguinal hernia.
ANESTHESIA: Spinal.

INDICATIONS: Right groin bulge for approximately 2 years, worsening with activity.
Physical exam confirms reducible right inguinal hernia. No signs of incarceration.
No prior hernia repairs. Patient desires surgical repair.

OPERATIVE REPORT: Right groin incision. Fascia opened. External oblique incised.
Hernia sac identified, dissected, and reduced. Mesh repair performed using
Lichtenstein tension-free technique with polypropylene mesh. Layers closed.

EBL: Minimal. Complications: None. Patient discharged same day.""",
"hint":"Inguinal hernia CPT depends on: patient age (>=5 years), initial vs recurrent, and reducible. This is initial, right side, reducible = 49505. ICD-10 for unilateral inguinal hernia, no obstruction, not recurrent = K40.90.",
"icd10":["K40.90"],"cpt":["49505"],"hcpcs":[],
"explain":{
"K40.90":"Unilateral inguinal hernia, without obstruction or gangrene, not specified as recurrent",
"49505":"Repair initial inguinal hernia, age 5 or older, reducible — Lichtenstein mesh repair is the standard open approach"}
},

{
"id":14,"name":"David Kwan","dob":"05/27/1958","age":67,"sex":"M",
"date":"05/12/2026","encounter":"Inpatient Surgery","specialty":"Orthopedics",
"difficulty":"Advanced","cert":["CPC","CCA","CCS"],"code_types":["ICD-10-CM","CPT"],
"report":"""PATIENT: David Kwan, 67M  |  DOB: 05/27/1958
DATE: 05/12/2026  |  SURGEON: Dr. Nina Rosario, MD — Orthopedic Surgery

PRE-OP DX: Severe primary osteoarthritis, right hip.
POST-OP DX: Same.
PROCEDURE: Total right hip arthroplasty.
ANESTHESIA: Spinal + sedation.

INDICATIONS: 4 years of progressive right hip pain, now severe, limiting walking to
less than 1 block. X-rays: severe joint space narrowing, osteophytes, subchondral
sclerosis. Conservative management failed. Good surgical candidate.

OPERATIVE REPORT: Right lateral decubitus. Lateral approach. Capsulotomy.
Femoral head dislocated. Femoral neck cut. Acetabular reaming to 54mm.
Cementless press-fit acetabular component placed. Liner inserted. Femoral canal
prepared. Cementless femoral stem and 32mm head placed. Hip reduced — stable.
Fluoroscopy confirms component positioning. Closure in layers.

EBL: 350 mL. Complications: None. Admitted postoperatively.""",
"hint":"Primary (not revision) total hip arthroplasty = 27130. Primary osteoarthritis right hip = M16.11 (laterality required). This is an inpatient surgery — hospital admission code would apply for inpatient coding.",
"icd10":["M16.11"],"cpt":["27130"],"hcpcs":[],
"explain":{
"M16.11":"Primary osteoarthritis, right hip — M16.1 = primary OA hip, .11 = right side",
"27130":"Arthroplasty, acetabular and proximal femoral prosthetic replacement (total hip arthroplasty), with or without autograft or allograft"}
},

{
"id":15,"name":"Carmen Reyes","dob":"09/16/1990","age":35,"sex":"F",
"date":"05/03/2026","encounter":"Outpatient Radiology","specialty":"Radiology",
"difficulty":"Beginner","cert":["CPC","CCA"],"code_types":["ICD-10-CM","CPT"],
"report":"""PATIENT: Carmen Reyes, 35F  |  DOB: 09/16/1990
DATE: 05/03/2026  |  ORDERING: Dr. T. Russo  |  RADIOLOGIST: Dr. M. Patel

EXAM: Chest X-ray, PA and lateral views.
INDICATION: Cough, fever, rule out pneumonia.

TECHNIQUE: Standard PA and lateral chest radiograph.

FINDINGS:
- Lungs: Right lower lobe opacity consistent with consolidation.
- No pneumothorax. No pleural effusion.
- Heart: Normal size and silhouette.
- Mediastinum: Unremarkable. Bones: Intact.

IMPRESSION: Right lower lobe consolidation, most consistent with pneumonia.

RECOMMENDATION: Clinical correlation. Follow-up imaging if no improvement in 4–6 weeks.""",
"hint":"Chest X-ray CPT depends on number of views: 1 view (AP portable) = 71045; 2 views (PA + lateral) = 71046. RLL consolidation = lobar pneumonia J18.1.",
"icd10":["J18.1"],"cpt":["71046"],"hcpcs":[],
"explain":{
"J18.1":"Lobar pneumonia, unspecified organism — RLL consolidation on X-ray = lobar pneumonia",
"71046":"Radiologic examination, chest; 2 views (PA + lateral) — one view AP portable would be 71045"}
},

{
"id":16,"name":"Peter Huang","dob":"04/07/1979","age":47,"sex":"M",
"date":"05/06/2026","encounter":"Outpatient MRI","specialty":"Radiology",
"difficulty":"Beginner","cert":["CPC","CCA"],"code_types":["ICD-10-CM","CPT"],
"report":"""PATIENT: Peter Huang, 47M  |  DOB: 04/07/1979
DATE: 05/06/2026  |  ORDERING: Dr. K. Ward  |  RADIOLOGIST: Dr. F. Ortiz

EXAM: MRI lumbar spine, without contrast.
INDICATION: Low back pain radiating to left leg; rule out disc herniation or stenosis.

TECHNIQUE: Sagittal and axial MRI, lumbar spine, without IV contrast.

FINDINGS:
- L4-L5: Moderate disc bulge with mild left foraminal narrowing.
  Left L5 nerve root may be impinged.
- L5-S1: Mild disc desiccation. No herniation.
- Spinal canal: No critical stenosis. Alignment: Preserved lordosis.

IMPRESSION:
1. L4-L5 disc bulge with mild left foraminal stenosis.
2. L5-S1 mild degenerative disc disease.""",
"hint":"MRI lumbar spine WITHOUT contrast = 72148. WITH contrast = 72149. WITH AND WITHOUT = 72157. The clinical indication (low back pain with left leg radiation) = M54.42 (lumbago with sciatica, left). Also code DDD finding.",
"icd10":["M54.42","M51.16"],"cpt":["72148"],"hcpcs":[],
"explain":{
"M54.42":"Lumbago with sciatica, left side — covers the radiating left leg pain (radiculopathy)",
"M51.16":"Intervertebral disc degeneration, lumbar region — for the DDD finding",
"72148":"MRI spinal canal, lumbar; without contrast material — W/O contrast is the most common lumbar MRI"}
},

{
"id":17,"name":"Bernice Coleman","dob":"06/12/1952","age":73,"sex":"F",
"date":"05/07/2026","encounter":"Outpatient Imaging","specialty":"Radiology",
"difficulty":"Beginner","cert":["CPC","CCA"],"code_types":["ICD-10-CM","CPT"],
"report":"""PATIENT: Bernice Coleman, 73F  |  DOB: 06/12/1952
DATE: 05/07/2026  |  ORDERING: Dr. J. Evans  |  RADIOLOGIST: Dr. L. Nakamura

EXAM: Bilateral screening mammography.
INDICATION: Annual screening. No symptoms. No personal history of breast cancer.
Family history: mother with breast cancer at age 65.

TECHNIQUE: Standard CC and MLO views bilaterally (4 images). Digital mammography.

FINDINGS: Scattered fibroglandular densities. No suspicious mass, calcifications,
or architectural distortion. Both breasts appear symmetric.

IMPRESSION: NEGATIVE — no evidence of malignancy.
BI-RADS Category 1: Negative. Annual screening recommended.""",
"hint":"Bilateral SCREENING mammography = 77067 (includes CAD). Diagnostic mammography is different (77066 bilateral). ICD-10 for a screening exam = Z12.31. Family history of breast cancer = Z80.3 (code separately).",
"icd10":["Z12.31","Z80.3"],"cpt":["77067"],"hcpcs":[],
"explain":{
"Z12.31":"Encounter for screening mammogram for malignant neoplasm of breast",
"Z80.3":"Family history of malignant neoplasm of breast — code separately to support screening",
"77067":"Screening mammography, bilateral (2-view film study each breast); includes computer-aided detection (CAD) when performed"}
},

{
"id":18,"name":"Derrick Simmons","dob":"02/14/1965","age":61,"sex":"M",
"date":"05/08/2026","encounter":"Outpatient Lab","specialty":"Pathology/Lab",
"difficulty":"Beginner","cert":["CPC","CCA"],"code_types":["ICD-10-CM","CPT"],
"report":"""PATIENT: Derrick Simmons, 61M  |  DOB: 02/14/1965
DATE: 05/08/2026  |  ORDERING: Dr. M. Sharma, MD

LAB ORDERS:
- Comprehensive metabolic panel (CMP)
- Complete blood count with differential
- Lipid panel
- Hemoglobin A1C

INDICATION: Annual labs — known T2DM, hypertension, hyperlipidemia.

RESULTS:
CMP: Glucose 162, BUN 18, Cr 1.0, Na 139, K 4.2, CO2 24, eGFR 74.
     ALT 32, AST 28. Calcium 9.4.
CBC: WBC 7.2, Hgb 14.1, Hct 42, Plt 224. Differential: normal.
Lipid panel: Total chol 204, LDL 128, HDL 44, TG 160.
A1C: 7.9% (elevated).""",
"hint":"Each lab panel has its own CPT code: CMP = 80053, CBC with diff = 85025, Lipid panel = 80061, A1C = 83036. All four tests can be billed on the same day. Code the diagnoses that justify the tests.",
"icd10":["E11.65","I10","E78.5"],"cpt":["80053","85025","80061","83036"],"hcpcs":[],
"explain":{
"E11.65":"T2DM with hyperglycemia — A1C 7.9% indicates uncontrolled blood glucose",
"I10":"Essential hypertension",
"E78.5":"Hyperlipidemia, unspecified",
"80053":"Comprehensive metabolic panel (14 analytes)",
"85025":"Complete blood count with automated differential WBC count",
"80061":"Lipid panel (cholesterol, HDL, triglycerides)",
"83036":"Hemoglobin A1C"}
},

{
"id":19,"name":"Lena Holloway","dob":"11/09/1997","age":28,"sex":"F",
"date":"05/10/2026","encounter":"Office Visit","specialty":"OB/GYN",
"difficulty":"Intermediate","cert":["CPC","CCA"],"code_types":["ICD-10-CM","CPT"],
"report":"""PATIENT: Lena Holloway, 28F  |  DOB: 11/09/1997
DATE: 05/10/2026  |  PROVIDER: Dr. Julia Ferris, MD — OB/GYN

CHIEF COMPLAINT: Annual GYN exam + new OB visit (confirmed pregnancy, 8 weeks).

HPI: Ms. Holloway presents for annual GYN exam. Home pregnancy test positive.
LMP: 03/07/2026. First pregnancy. Otherwise healthy, no chronic conditions.
Prenatal vitamins started last week.

VITALS: BP 110/68, HR 72, BMI 22.1

EXAM: Pelvic: External normal. Cervix: nulliparous, no lesions. Pap smear collected.
Uterus: anteverted, enlarged consistent with approximately 8 weeks.

OB US PERFORMED IN OFFICE: Intrauterine pregnancy confirmed, 8w1d by CRL.
Fetal heart tones positive.

ASSESSMENT:
1. Intrauterine pregnancy, 8 weeks, first trimester — establish prenatal care.
2. Pap smear collected — results in 2 weeks.
3. Labs ordered: OB panel.""",
"hint":"First trimester prenatal visit = Z34.01. Pap smear COLLECTION = 88150. First trimester OB ultrasound (<14 weeks) = 76801. E&M for the prenatal visit itself is also coded separately at the first visit.",
"icd10":["Z34.01"],"cpt":["99213","76801","88150"],"hcpcs":[],
"explain":{
"Z34.01":"Encounter for supervision of normal pregnancy, first trimester",
"99213":"Office visit for the prenatal evaluation — coded at the first prenatal visit",
"76801":"Ultrasound, pregnant uterus, less than 14 weeks; fetal and maternal evaluation — first trimester OB US",
"88150":"Cytopathology, slides, cervical or vaginal; manual screening — Pap smear collection"}
},

{
"id":20,"name":"Patricia Osei","dob":"07/31/1988","age":37,"sex":"F",
"date":"05/12/2026","encounter":"Office Visit","specialty":"Psychiatry",
"difficulty":"Intermediate","cert":["CPC","CCA"],"code_types":["ICD-10-CM","CPT"],
"report":"""PATIENT: Patricia Osei, 37F  |  DOB: 07/31/1988
DATE: 05/12/2026  |  PROVIDER: Dr. Evan Ross, MD — Psychiatry

CHIEF COMPLAINT: Referral from PCP for psychiatric evaluation.

HPI: Ms. Osei presents for initial psychiatric evaluation. 6-month history of persistent
depressed mood, anhedonia, sleep disturbance (hypersomnia), decreased concentration,
low energy, and feelings of worthlessness. Denies SI or plan. She also reports excessive
worry across multiple domains (work, family, finances) that she cannot control for >8 months,
with associated muscle tension and restlessness.

MSE: Cooperative, alert, depressed affect, linear thought process. No psychosis.

ASSESSMENT:
1. Major depressive disorder, single episode, moderate.
2. Generalized anxiety disorder (>6 months, multiple domains, functional impairment).

PLAN: Sertraline 50mg initiated; psychotherapy strongly recommended.
Initial psychiatric diagnostic evaluation with medical services.""",
"hint":"Psychiatric diagnostic evaluation WITH medical services (medication started) = 90792. WITHOUT medical services = 90791. MDD: specify single vs recurrent AND severity (mild/moderate/severe). GAD = F41.1.",
"icd10":["F32.1","F41.1"],"cpt":["90792"],"hcpcs":[],
"explain":{
"F32.1":"Major depressive disorder, single episode, moderate — F32.0=mild, F32.1=moderate, F32.2=severe without psychosis",
"F41.1":"Generalized anxiety disorder",
"90792":"Psychiatric diagnostic evaluation WITH medical services — includes medication initiation; 90791 = without medical services"}
},

{
"id":21,"name":"Timothy Grant","dob":"08/23/1972","age":53,"sex":"M",
"date":"05/14/2026","encounter":"Office Visit","specialty":"Psychiatry",
"difficulty":"Beginner","cert":["CPC","CCA"],"code_types":["ICD-10-CM","CPT"],
"report":"""PATIENT: Timothy Grant, 53M  |  DOB: 08/23/1972
DATE: 05/14/2026  |  PROVIDER: Dr. Susan Lee, PhD — Psychotherapy

SESSION NOTE: Mr. Grant is a 53-year-old male with major depressive disorder
presenting for his weekly therapy appointment. Reports moderate improvement in mood.
Ongoing work/life stressors. Sleep has improved. Compliant with sertraline (managed
by psychiatrist separately).

TREATMENT: Individual psychotherapy using cognitive-behavioral techniques. Addressed
negative thought patterns and behavioral activation strategies.

SESSION LENGTH: 45 minutes of face-to-face individual psychotherapy.

PROGRESS: Good engagement. Coping strategies improving. Continue weekly sessions.

NOTE: No E&M services performed today. Medication managed separately by psychiatrist.""",
"hint":"Standalone psychotherapy codes are time-based: 30 min = 90832, 45 min = 90834, 60 min = 90837. Use standalone codes when NO E&M is performed. If E&M was also performed, use add-on code 90833/90836/90838 with an E&M code.",
"icd10":["F32.1"],"cpt":["90834"],"hcpcs":[],
"explain":{
"F32.1":"Major depressive disorder, single episode, moderate",
"90834":"Psychotherapy, 45 minutes — standalone (no E&M); 90832=30 min, 90834=45 min, 90837=60 min"}
},

{
"id":22,"name":"Noah Carter","dob":"05/10/2021","age":5,"sex":"M",
"date":"05/05/2026","encounter":"Office Visit","specialty":"Pediatrics",
"difficulty":"Beginner","cert":["CPC","CCA"],"code_types":["ICD-10-CM","CPT"],
"report":"""PATIENT: Noah Carter, 5M  |  DOB: 05/10/2021
DATE: 05/05/2026  |  PROVIDER: Dr. Amanda Cruz, MD — Pediatrics

CHIEF COMPLAINT: Well-child checkup, 5-year visit.

HPI: Noah is a 5-year-old male here for annual well-child exam. No complaints.
Growing well. Developmentally on target.

VITALS: BP 96/60, HR 90, Wt 42 lbs (55th %ile), Ht 43" (50th %ile), BMI 15.2

EXAM: Active, happy child. HEENT: TMs clear, vision 20/30 OU. CV: RRR.
Resp: clear. GU: normal. Neuro: appropriate milestones.

VACCINES GIVEN TODAY:
- DTaP (90700) — IM
- IPV (90713) — IM
- MMR (90707) — IM
- Varicella (90716) — IM
First injection admin: 90471. Each additional: 90472 x3.

ANTICIPATORY GUIDANCE: School readiness, sun safety, nutrition, dental, stranger safety.""",
"hint":"Well-child visit CPTs are age-specific. Age 5 = ages 5–11 bracket. Don't forget: vaccine PRODUCT codes for each vaccine PLUS administration codes (90471 for first, 90472 for each additional). ICD-10 for well exam = Z00.129.",
"icd10":["Z00.129"],"cpt":["99393","90700","90713","90707","90716","90471","90472","90472","90472"],"hcpcs":[],
"explain":{
"Z00.129":"Encounter for routine child health examination without abnormal findings — ages 1–11",
"99393":"Preventive medicine, established patient, age 5–11 years",
"90700":"DTaP vaccine","90713":"Poliovirus vaccine (IPV)","90707":"MMR vaccine","90716":"Varicella vaccine",
"90471":"Immunization administration, first injection",
"90472":"Immunization administration, each additional injection (x3 for the remaining 3 vaccines)"}
},

{
"id":23,"name":"Franklin Bass","dob":"04/17/1941","age":85,"sex":"M",
"date":"05/06/2026","encounter":"Office Visit","specialty":"Medicare/HCPCS",
"difficulty":"Intermediate","cert":["CPC","CCA"],"code_types":["ICD-10-CM","HCPCS"],
"report":"""PATIENT: Franklin Bass, 85M  |  DOB: 04/17/1941
DATE: 05/06/2026  |  PROVIDER: Dr. Grace Kim, MD — Internal Medicine

CHIEF COMPLAINT: Initial preventive physical examination (IPPE) / Welcome to Medicare visit.

HPI: Mr. Bass enrolled in Medicare 2 months ago. Presenting for his first-ever Medicare
preventive physical. History of well-controlled hypertension and type 2 diabetes. No acute complaints.

COMPONENTS PROVIDED:
- Review of medical and family history
- Review of functional ability and safety (fall risk)
- Depression screening (PHQ-9: score 3, minimal)
- Cognitive assessment: MMSE 27/30 (mild impairment noted — refer to neurology)
- Blood pressure and BMI measurement
- Vision screening
- Health assessment schedule developed
- Written prevention plan given

ASSESSMENT:
1. Initial preventive physical examination (IPPE / Welcome to Medicare).
2. Essential hypertension — well controlled.
3. Type 2 DM — stable.""",
"hint":"The IPPE (Welcome to Medicare) is a specific HCPCS G-code, NOT a regular CPT E&M or preventive visit code. IPPE = G0402. Initial Annual Wellness Visit (AWV) = G0438. Subsequent AWV = G0439. These are different from each other and from regular E&M.",
"icd10":["Z00.00","I10","E11.9"],"cpt":[],"hcpcs":["G0402"],
"explain":{
"Z00.00":"General adult medical examination without abnormal findings — use for the wellness visit encounter",
"I10":"Essential hypertension",
"E11.9":"Type 2 diabetes mellitus, without complications",
"G0402":"Initial preventive physical examination (IPPE) — also called Welcome to Medicare visit; only covered once per lifetime; G0438 = first Annual Wellness Visit; G0439 = subsequent AWV"}
},

{
"id":24,"name":"Dorothy Miles","dob":"04/17/1949","age":77,"sex":"F",
"date":"05/08/2026","encounter":"Home Health / DME","specialty":"Medicare/HCPCS",
"difficulty":"Intermediate","cert":["CPC","CCA"],"code_types":["ICD-10-CM","HCPCS"],
"report":"""PATIENT: Dorothy Miles, 77F  |  DOB: 04/17/1949
DATE: 05/08/2026  |  PROVIDER: Dr. Harold Stern, MD

CLINICAL NOTES: Mrs. Miles is a 77F with severe COPD (GOLD Stage III) and obstructive
sleep apnea. Pulmonologist has ordered home oxygen therapy — resting O2 sat consistently
below 88% on room air documented. Also uses CPAP for OSA.

EQUIPMENT ORDERS:
1. Home oxygen concentrator — COPD/hypoxemia. Use at 2 L/min at rest and with exertion.
2. CPAP device, complete system — for obstructive sleep apnea.
3. Heated humidifier for CPAP — to reduce mucosal dryness.

DIAGNOSES FOR EQUIPMENT JUSTIFICATION:
- COPD with exacerbation / hypoxemia (O2 sat <=87% documented)
- Obstructive sleep apnea, adult""",
"hint":"HCPCS Level II codes for DME: Home oxygen concentrator = E1390. CPAP device = E0601. Heated humidifier for CPAP = E0562. OSA in adults = G47.33. Hypoxemia (required to justify home O2) = R09.02.",
"icd10":["J44.1","R09.02","G47.33"],"cpt":[],"hcpcs":["E1390","E0601","E0562"],
"explain":{
"J44.1":"COPD with acute exacerbation",
"R09.02":"Hypoxemia — required diagnosis to justify home oxygen coverage",
"G47.33":"Obstructive sleep apnea (adult) — required to justify CPAP coverage",
"E1390":"Oxygen concentrator, dual delivery port, capable of delivering 85%+ oxygen at prescribed flow rate",
"E0601":"Continuous positive airway pressure (CPAP) device",
"E0562":"Humidifier, heated, used with positive airway pressure device"}
},

{
"id":25,"name":"Carlos Rivera","dob":"08/29/1965","age":60,"sex":"M",
"date":"05/09/2026","encounter":"Infusion Center","specialty":"Oncology",
"difficulty":"Advanced","cert":["CPC","CCA","CCS"],"code_types":["ICD-10-CM","CPT","HCPCS"],
"report":"""PATIENT: Carlos Rivera, 60M  |  DOB: 08/29/1965
DATE: 05/09/2026  |  PROVIDER: Dr. Michelle Wan, MD — Medical Oncology

HPI: Mr. Rivera is a 60M with metastatic colon cancer (sigmoid colon; liver metastases
confirmed). Currently on FOLFOX protocol.

PROCEDURE NOTE:
- IV access via port-a-cath.
- Pre-meds: ondansetron and dexamethasone IV push.
- Oxaliplatin 85 mg/m2 IV infused over 2 hours (initial therapeutic drug infusion).
- Leucovorin 400 mg/m2 IV concurrent with oxaliplatin.
- 5-Fluorouracil 400 mg/m2 IV bolus at end of oxaliplatin infusion.
- 5-FU 2400 mg/m2 continuous infusion via CADD pump initiated (take-home).
- Total facility infusion time: 3 hours 15 minutes.

DIAGNOSES:
1. Malignant neoplasm, sigmoid colon — primary.
2. Secondary malignant neoplasm, liver — metastatic.""",
"hint":"Chemotherapy infusion: 96413 = first hour, 96415 = each additional hour. The 5-FU bolus is a sequential push = 96411. Code primary cancer site (C18.7) AND secondary/metastatic site (C78.7) separately. HCPCS J-codes for the specific drugs.",
"icd10":["C18.7","C78.7"],"cpt":["96413","96415","96411"],"hcpcs":["J9263","J9190","J0640"],
"explain":{
"C18.7":"Malignant neoplasm of sigmoid colon — primary site",
"C78.7":"Secondary malignant neoplasm of liver — liver metastases",
"96413":"Chemotherapy infusion, up to 1 hour — initial substance, first hour",
"96415":"Each additional hour of chemotherapy infusion (add-on to 96413)",
"96411":"Injection, each additional sequential infusate push — for the 5-FU IV bolus",
"J9263":"Injection, oxaliplatin, 0.5 mg (Eloxatin) — bill per 0.5mg units administered",
"J9190":"Injection, fluorouracil (5-FU), 500 mg",
"J0640":"Injection, leucovorin calcium, per 50 mg"}
},

{
"id":26,"name":"Sylvia Newton","dob":"12/05/1958","age":67,"sex":"F",
"date":"05/07/2026","encounter":"Office Visit","specialty":"Pulmonology",
"difficulty":"Intermediate","cert":["CPC","CCA"],"code_types":["ICD-10-CM","CPT"],
"report":"""PATIENT: Sylvia Newton, 67F  |  DOB: 12/05/1958
DATE: 05/07/2026  |  PROVIDER: Dr. Thomas Reed, MD — Pulmonology

CHIEF COMPLAINT: Follow-up COPD; increased dyspnea on exertion.

HPI: 67F with COPD (GOLD Stage II) presenting for follow-up. Increased dyspnea
with stairs, no fever, no purulent sputum. Uses albuterol PRN and tiotropium daily.
Former smoker, 40 pack-years, quit 5 years ago.

VITALS: O2 sat 94% on RA

PULMONARY FUNCTION TESTING PERFORMED IN OFFICE:
Pre-bronchodilator spirometry: FEV1 62% predicted, FVC 84%, FEV1/FVC 0.68 (obstructive).
Post-bronchodilator (albuterol 4 puffs):
FEV1 increased to 71% predicted — 9% improvement. Partially reversible obstruction.

ASSESSMENT:
1. COPD, moderate (GOLD Stage II) — FEV1 62%, partially reversible.
2. Former tobacco use — cessation counseling reinforced.

Plan: Add LABA. Established patient, moderate complexity.""",
"hint":"Spirometry before AND after bronchodilator = 94060 (not just 94010 which is pre-bronchodilator only). Former tobacco use = Z87.891. Established patient, moderate complexity = 99214.",
"icd10":["J44.1","Z87.891"],"cpt":["99214","94060"],"hcpcs":[],
"explain":{
"J44.1":"COPD with acute exacerbation — increased symptoms qualify as exacerbation",
"Z87.891":"Personal history of nicotine dependence — former smoker",
"99214":"Office visit, established patient, moderate complexity or 30–39 min",
"94060":"Bronchospasm evaluation: spirometry BEFORE and AFTER bronchodilator — includes both measurements"}
},

{
"id":27,"name":"James Whitfield","dob":"03/11/1969","age":57,"sex":"M",
"date":"05/04/2026","encounter":"Outpatient Procedure","specialty":"Cardiology",
"difficulty":"Advanced","cert":["CPC","CCA","CCS"],"code_types":["ICD-10-CM","CPT"],
"report":"""PATIENT: James Whitfield, 57M  |  DOB: 03/11/1969
DATE: 05/04/2026  |  PHYSICIAN: Dr. Priya Kapoor, MD — Interventional Cardiology

PROCEDURE: Left heart catheterization + selective coronary angiography + PCI, LAD.

INDICATIONS: Exertional chest pain, positive stress test showing anterior wall ischemia.
Known hypertension and hyperlipidemia.

PROCEDURE NOTE:
- Right radial artery access.
- Coronary angiography: LCA and RCA selectively engaged.
  LAD: 85% stenosis in mid-segment. LCX and RCA: minimal disease.
- Left ventriculography: EF 52%, no wall motion abnormality.
- Decision: PCI to LAD.
- PCI: Balloon pre-dilation. 3.0 x 28mm DES deployed to mid-LAD.
  Good angiographic result, TIMI 3 flow. No complications.

DIAGNOSES: Single vessel CAD (LAD). Hypertension. Hyperlipidemia.""",
"hint":"Coronary angiography (93454 or 93460) and PCI (92928) are billed separately. 93454 = coronary angiography with left heart cath. PCI with stent to single major coronary artery = 92928. CAD is coded as obstructive, native vessel (I25.10).",
"icd10":["I25.10","I10","E78.5"],"cpt":["93454","92928"],"hcpcs":[],
"explain":{
"I25.10":"Atherosclerotic heart disease of native coronary artery without angina pectoris",
"I10":"Essential hypertension",
"E78.5":"Hyperlipidemia, unspecified",
"93454":"Catheter placement in coronary artery(ies) for coronary angiography, without left heart catheterization",
"92928":"PCI with intracoronary stent, with angioplasty; single major coronary artery or branch"}
},

{
"id":28,"name":"Rose Yamamoto","dob":"10/28/1943","age":82,"sex":"F",
"date":"05/13/2026","encounter":"Ambulance Transport","specialty":"Medicare/HCPCS",
"difficulty":"Beginner","cert":["CPC","CCA"],"code_types":["ICD-10-CM","HCPCS"],
"report":"""PATIENT: Rose Yamamoto, 82F  |  DOB: 10/28/1943
DATE: 05/13/2026

AMBULANCE TRANSPORT RECORD:
Dispatch: 911 call — patient found unresponsive at home.
Crew: EMT-Basic x2 (BLS unit only dispatched — no ALS available).

PATIENT ON SCENE: Mrs. Yamamoto found by family, unresponsive but breathing.
History of stroke, hypertension. GCS 8. BP 188/104.

TRANSPORT: Emergency BLS ground transport from patient's home to Memorial Hospital ED.
Mileage: 6.2 miles.

ED DISPOSITION: CT head showing right MCA territory acute ischemic stroke (new).

DIAGNOSES FOR TRANSPORT CLAIM:
1. Acute ischemic stroke, right MCA territory.
2. Hypertension.""",
"hint":"Ambulance HCPCS codes: BLS emergency = A0429 (not A0427 which is ALS). Also bill per-mile mileage code A0425 separately. Key distinction: BLS vs ALS, and emergency vs non-emergency.",
"icd10":["I63.311","I10"],"cpt":[],"hcpcs":["A0429","A0425"],
"explain":{
"I63.311":"Cerebral infarction due to thrombosis of right middle cerebral artery — acute ischemic stroke, right MCA",
"I10":"Essential hypertension",
"A0429":"Ambulance service, basic life support (BLS), emergency transport — 911 call, BLS crew",
"A0425":"Ground mileage, per statute mile — billed separately per mile of transport (6.2 miles here)"}
},

{
"id":29,"name":"Henry Carson","dob":"06/20/1955","age":70,"sex":"M",
"date":"05/01/2026","encounter":"Office Visit","specialty":"Internal Medicine",
"difficulty":"Advanced","cert":["CPC","CCA","CCS"],"code_types":["ICD-10-CM","CPT"],
"report":"""PATIENT: Henry Carson, 70M  |  DOB: 06/20/1955
DATE: 05/01/2026  |  PROVIDER: Dr. Fatima Ali, MD — Internal Medicine

CHIEF COMPLAINT: Management of multiple chronic conditions.

HPI: Complex 70M with systolic CHF (EF 30%), persistent atrial fibrillation on apixaban,
type 2 DM on insulin, and stage 3a CKD. Reports worsening dyspnea on exertion, LE edema,
and fatigue. Hospitalized 6 weeks ago for CHF exacerbation. Weight up 4 lbs from last visit.

VITALS: BP 136/84, HR 72 (irregular), O2 sat 92% on RA, Wt +4 lbs.

EXAM: JVD present. Bibasilar crackles. 2+ bilateral LE edema.

LABS: BNP 1,100. Cr 1.4 (eGFR 52). K 4.6. A1C 8.4%.

ASSESSMENT & PLAN:
1. Acute-on-chronic systolic CHF (EF 30%) — increase furosemide.
2. Atrial fibrillation, persistent — continue apixaban; rate controlled.
3. T2DM on insulin, hyperglycemia — adjust basal insulin.
4. CKD stage 3a — renal function stable. eGFR 52.

MDM: High complexity. Multiple chronic conditions, worsening. 55 minutes.""",
"hint":"Each condition needs its own ICD-10: systolic CHF acute-on-chronic (I50.23), persistent AFib (I48.11), T2DM on insulin with hyperglycemia (E11.65 + Z79.4), CKD stage 3a (N18.31). High complexity established patient = 99215.",
"icd10":["I50.23","I48.11","E11.65","N18.31","Z79.4"],"cpt":["99215"],"hcpcs":[],
"explain":{
"I50.23":"Acute-on-chronic systolic (congestive) heart failure",
"I48.11":"Longstanding persistent atrial fibrillation — I48.11 = persistent AF lasting more than 7 days",
"E11.65":"Type 2 DM with hyperglycemia — A1C 8.4% indicates hyperglycemia",
"N18.31":"CKD stage 3a — eGFR 45–59",
"Z79.4":"Long-term (current) use of insulin — required when T2DM patient uses insulin",
"99215":"Office visit, established patient, high complexity MDM or 40–54 min"}
},

{
"id":30,"name":"Isabelle Torres","dob":"07/04/1982","age":43,"sex":"F",
"date":"05/15/2026","encounter":"Office Visit + Procedure","specialty":"Neurology",
"difficulty":"Intermediate","cert":["CPC","CCA"],"code_types":["ICD-10-CM","CPT"],
"report":"""PATIENT: Isabelle Torres, 43F  |  DOB: 07/04/1982
DATE: 05/15/2026  |  PROVIDER: Dr. Nathan Burrows, MD — Neurology

CHIEF COMPLAINT: Episodic migraines with aura — established patient.

HPI: 43F with 10-year history of migraines with aura, averaging 3–4 per month.
Here for follow-up and currently having an acute migraine (moderate severity, right-sided,
with visual aura, photophobia, nausea).

EEG PERFORMED IN OFFICE: Routine EEG, awake and asleep, 20 minutes.
Interpretation: Normal cortical activity. No epileptiform discharges. Seizure disorder excluded.

ACUTE TREATMENT: Sumatriptan 6mg subcutaneous injection administered. Observed 30 minutes
with good response.

ASSESSMENT:
1. Migraine with aura, intractable — sumatriptan effective.
2. EEG normal — seizure disorder excluded.
3. Start topiramate for prevention.

Established patient, moderate complexity.""",
"hint":"Migraine with aura AND intractable = G43.111. EEG (awake and asleep) = 95816. Sumatriptan SC injection = 96372 (therapeutic injection). E&M and the EEG are both billable on the same day.",
"icd10":["G43.111"],"cpt":["99214","95816","96372"],"hcpcs":[],
"explain":{
"G43.111":"Migraine with aura, intractable, without status migrainosus — G43.1=with aura, .11=intractable, last digit 1=without status",
"99214":"Office visit, established patient, moderate complexity",
"95816":"Electroencephalogram (EEG) including recording awake and drowsy",
"96372":"Therapeutic, prophylactic, or diagnostic injection; subcutaneous or intramuscular — for the sumatriptan SC injection"}
},
]


# ── Reference data ────────────────────────────────────────────────────────────
REF_DATA = {
"ICD-10-CM": [
    ("E11.9","Type 2 diabetes mellitus, without complications","Most common DM code"),
    ("E11.22","T2DM with diabetic chronic kidney disease","Combination code — do not code separately"),
    ("E11.65","T2DM with hyperglycemia","Elevated A1C or glucose"),
    ("I10","Essential (primary) hypertension","Primary HTN only"),
    ("I21.19","STEMI, inferior wall, other coronary artery","RCA = inferior wall"),
    ("I50.23","Acute-on-chronic systolic CHF","EF reduced, decompensated"),
    ("I48.11","Longstanding persistent atrial fibrillation","Duration > 1 year"),
    ("I25.10","CAD, native artery, without angina","Atherosclerosis"),
    ("I63.311","Cerebral infarction, right MCA thrombosis","Ischemic stroke"),
    ("J02.0","Streptococcal pharyngitis","Positive strep test"),
    ("J18.9","Pneumonia, unspecified organism","CAP without known pathogen"),
    ("J18.1","Lobar pneumonia, unspecified","Lobar consolidation on imaging"),
    ("J44.1","COPD with acute exacerbation","GOLD criteria"),
    ("K80.00","Acute cholecystitis with cholelithiasis, no obstruction","Combination code"),
    ("K63.5","Polyp of colon","Found on colonoscopy"),
    ("K40.90","Unilateral inguinal hernia, no obstruction, not recurrent","Initial, reducible"),
    ("M16.11","Primary osteoarthritis, right hip","Laterality required"),
    ("M23.211","Medial meniscus derangement, right knee","Laterality required"),
    ("M54.42","Lumbago with sciatica, left side","Low back + left leg radiculopathy"),
    ("M51.16","Intervertebral disc degeneration, lumbar","DDD"),
    ("N17.9","Acute kidney injury, unspecified","AKI"),
    ("N18.31","CKD stage 3a","eGFR 45–59"),
    ("N18.32","CKD stage 3b","eGFR 30–44"),
    ("F32.1","MDD, single episode, moderate","F32.0=mild, F32.2=severe"),
    ("F41.1","Generalized anxiety disorder","GAD"),
    ("G43.111","Migraine with aura, intractable, no status","G43.1=with aura, .11=intractable"),
    ("G47.33","Obstructive sleep apnea, adult","OSA requires PSG"),
    ("H26.12","Age-related nuclear cataract","Adult nuclear sclerosis"),
    ("S51.811A","Open wound (laceration), right forearm, initial encounter","Injury code"),
    ("W18.09xA","Fall on same level, slipping/tripping, initial encounter","External cause"),
    ("C18.7","Malignant neoplasm, sigmoid colon","Primary colon cancer"),
    ("C78.7","Secondary neoplasm, liver","Liver metastases"),
    ("R09.02","Hypoxemia","Required for home O2 justification"),
    ("Z00.00","General adult exam, no abnormal findings","Wellness / preventive visit"),
    ("Z12.11","Screening, colon cancer","Colonoscopy order code"),
    ("Z12.31","Screening mammogram, breast","Annual mammography"),
    ("Z34.01","Normal pregnancy, first trimester","Prenatal care"),
    ("Z80.3","Family history, malignant neoplasm of breast","Use with Z12.31"),
    ("Z79.4","Long-term use of insulin","Required when T2DM on insulin"),
    ("Z87.891","Personal history of nicotine dependence","Former smoker"),
],
"CPT: E&M": [
    ("99202","New patient, office, low complexity","15–29 min"),
    ("99203","New patient, office, low complexity","30–44 min"),
    ("99204","New patient, office, moderate complexity","45–59 min"),
    ("99205","New patient, office, high complexity","60–74 min"),
    ("99212","Est patient, office, low complexity","10–19 min"),
    ("99213","Est patient, office, low/mod complexity","20–29 min"),
    ("99214","Est patient, office, moderate complexity","30–39 min"),
    ("99215","Est patient, office, high complexity","40–54 min"),
    ("99221","Initial hospital care, low complexity","40+ min"),
    ("99222","Initial hospital care, moderate complexity","55+ min"),
    ("99223","Initial hospital care, high complexity","75+ min"),
    ("99231","Subsequent hospital, low complexity","25+ min"),
    ("99232","Subsequent hospital, moderate complexity","35+ min"),
    ("99233","Subsequent hospital, high complexity","50+ min"),
    ("99238","Hospital discharge, <= 30 min",""),
    ("99239","Hospital discharge, > 30 min",""),
    ("99283","ED visit, moderate complexity",""),
    ("99284","ED visit, moderate-high complexity",""),
    ("99285","ED visit, high complexity","Most complex ED visit"),
    ("99385","Preventive, new patient, 18–39 yr",""),
    ("99386","Preventive, new patient, 40–64 yr",""),
    ("99391","Preventive, est patient, infant (<1 yr)",""),
    ("99392","Preventive, est patient, 1–4 yr",""),
    ("99393","Preventive, est patient, 5–11 yr",""),
    ("99394","Preventive, est patient, 12–17 yr",""),
    ("99395","Preventive, est patient, 18–39 yr",""),
    ("99396","Preventive, est patient, 40–64 yr",""),
    ("99397","Preventive, est patient, 65+ yr",""),
],
"CPT: Surgery": [
    ("12001","Simple laceration repair, < 2.5 cm","Scalp/neck/trunk/extremities"),
    ("12002","Simple repair, 2.6–7.5 cm","Extremities/trunk"),
    ("25600","Closed fx distal radius, no manipulation","Cast only"),
    ("25605","Closed fx distal radius, with manipulation","Reduction performed"),
    ("27130","Total hip arthroplasty (THA)","Primary only — not revision"),
    ("29881","Arthroscopy, knee, meniscectomy","Medial or lateral"),
    ("44970","Laparoscopic appendectomy",""),
    ("45378","Colonoscopy, diagnostic, no biopsy",""),
    ("45385","Colonoscopy, snare polypectomy","Upgrades if snare used"),
    ("47562","Laparoscopic cholecystectomy",""),
    ("49505","Inguinal hernia repair, age 5+, reducible","Open, initial"),
    ("64721","Neuroplasty, carpal tunnel","CTS release"),
    ("66984","Cataract removal with IOL implant","Phacoemulsification + lens"),
    ("92928","PCI with coronary stent, 1 vessel","DES or BMS"),
    ("93454","Coronary angiography","Without LHC"),
],
"CPT: Radiology & Lab": [
    ("71045","Chest X-ray, 1 view","AP portable"),
    ("71046","Chest X-ray, 2 views","PA + lateral"),
    ("72148","MRI lumbar spine, without contrast",""),
    ("72149","MRI lumbar spine, with contrast",""),
    ("74177","CT abdomen/pelvis, with contrast",""),
    ("76801","OB ultrasound, < 14 weeks","First trimester"),
    ("76805","OB ultrasound, >= 14 weeks","Standard anatomy scan"),
    ("77066","Diagnostic mammography, bilateral","Diagnostic — not screening"),
    ("77067","Screening mammography, bilateral","Annual — includes CAD"),
    ("80053","Comprehensive metabolic panel","14 analytes"),
    ("80061","Lipid panel","Chol / LDL / HDL / TG"),
    ("83036","Hemoglobin A1C","Diabetes monitoring"),
    ("85025","CBC with auto differential","CBC with diff"),
    ("88141","Pap smear interpretation","Cytology read by physician"),
    ("88150","Pap smear collection/prep","Slide preparation"),
    ("88302","Surgical pathology, level II","Simple specimen — gallbladder"),
    ("88305","Surgical pathology, level IV","Complex specimen — colon"),
],
"CPT: Medicine": [
    ("90471","Immunization admin, first injection",""),
    ("90472","Immunization admin, each additional injection","Add-on"),
    ("90686","Influenza vaccine, quad IIV4, 0.5 mL IM","Flu shot"),
    ("90700","DTaP vaccine","Peds"),
    ("90707","MMR vaccine","Measles/mumps/rubella"),
    ("90713","IPV vaccine","Polio"),
    ("90716","Varicella vaccine","Chickenpox"),
    ("90791","Psychiatric diagnostic eval, no medical services",""),
    ("90792","Psychiatric diagnostic eval, with medical services","Includes Rx"),
    ("90832","Psychotherapy, 30 min","Standalone"),
    ("90834","Psychotherapy, 45 min","Standalone"),
    ("90837","Psychotherapy, 60 min","Standalone"),
    ("93000","EKG, routine, 12-lead",""),
    ("93306","Echocardiogram, complete, with Doppler","2D echo + Doppler"),
    ("94010","Spirometry","Pre-bronchodilator only"),
    ("94060","Spirometry, pre + post bronchodilator","Full reversibility testing"),
    ("95816","EEG, awake and drowsy","Routine EEG"),
    ("96372","Therapeutic SC or IM injection","Drug injection"),
    ("96413","Chemotherapy infusion, first hour","Initial substance"),
    ("96415","Chemo infusion, each additional hour","Add-on to 96413"),
    ("96411","Sequential chemo infusion push","Add-on for additional drug push"),
],
"HCPCS Level II": [
    ("A0425","Ground ambulance mileage, per statute mile","Per-mile billing"),
    ("A0427","Ambulance, ALS1, emergency","ALS emergency transport"),
    ("A0428","Ambulance, BLS, non-emergency","BLS non-emergency"),
    ("A0429","Ambulance, BLS, emergency","BLS 911 / emergency transport"),
    ("E0100","Cane","Standard cane, any material"),
    ("E0601","CPAP device","Continuous positive airway pressure"),
    ("E0562","Heated humidifier, CPAP","CPAP accessory"),
    ("E1390","Oxygen concentrator, dual port, 85%+","Home oxygen concentrator"),
    ("G0402","Initial preventive physical exam (IPPE)","Welcome to Medicare visit"),
    ("G0438","Annual wellness visit (AWV), initial","First AWV — not same as IPPE"),
    ("G0439","Annual wellness visit (AWV), subsequent","Follow-up AWV"),
    ("J0640","Leucovorin calcium, per 50 mg","Chemo rescue / FOLFOX protocol"),
    ("J1815","Insulin per 5 units","Regular insulin"),
    ("J1817","Insulin lispro (Humalog), per 50 units","Rapid-acting insulin"),
    ("J9190","5-Fluorouracil (5-FU), 500 mg","Chemotherapy"),
    ("J9263","Oxaliplatin, 0.5 mg","Eloxatin — FOLFOX protocol"),
    ("J9265","Paclitaxel, per 30 mg","Taxol — breast/ovarian cancer"),
    ("J9355","Trastuzumab (Herceptin), 10 mg","HER2+ cancer"),
    ("K0001","Standard manual wheelchair","Basic wheelchair"),
],
}


# ── Large student-safe reference pack ─────────────────────────────────────────
# Educational starter reference only. This is not a substitute for official code books.
LARGE_STUDY_REF = {'ICD-10-CM': [('A09', 'Infectious gastroenteritis and colitis, unspecified', 'Diarrhea/gastroenteritis when infectious cause suspected'), ('A41.9', 'Sepsis, unspecified organism', 'Use when sepsis documented without organism'), ('A49.9', 'Bacterial infection, unspecified', 'Unspecified bacterial infection'), ('B34.9', 'Viral infection, unspecified', 'Viral syndrome when no site specified'), ('B35.1', 'Tinea unguium', 'Fungal nail infection'), ('B37.9', 'Candidiasis, unspecified', 'Yeast infection unspecified site'), ('B97.89', 'Other viral agents as cause of diseases classified elsewhere', 'Additional code for viral cause'), ('C18.9', 'Malignant neoplasm of colon, unspecified', 'Colon cancer, site not specified'), ('C34.90', 'Malignant neoplasm of unspecified part of unspecified bronchus or lung', 'Lung cancer unspecified'), ('C50.919', 'Malignant neoplasm of unspecified site of unspecified female breast', 'Breast cancer unspecified female breast'), ('C61', 'Malignant neoplasm of prostate', 'Prostate cancer'), ('C64.9', 'Malignant neoplasm of unspecified kidney, except renal pelvis', 'Kidney cancer unspecified'), ('C71.9', 'Malignant neoplasm of brain, unspecified', 'Brain cancer unspecified'), ('D12.6', 'Benign neoplasm of colon, unspecified', 'Adenomatous colon polyp when documented'), ('D50.9', 'Iron deficiency anaemia, unspecified', 'Iron deficiency anaemia'), ('D64.9', 'Anaemia, unspecified', 'Anaemia NOS'), ('D69.6', 'Thrombocytopenia, unspecified', 'Low platelets'), ('E03.9', 'Hypothyroidism, unspecified', 'Underactive thyroid'), ('E05.90', 'Thyrotoxicosis, unspecified without thyrotoxic crisis', 'Hyperthyroidism unspecified'), ('E06.3', 'Autoimmune thyroiditis', 'Hashimoto thyroiditis'), ('E10.9', 'Type 1 diabetes mellitus without complications', 'Type 1 diabetes uncomplicated'), ('E10.65', 'Type 1 diabetes mellitus with hyperglycaemia', 'Type 1 diabetes uncontrolled/hyperglycaemia'), ('E11.40', 'Type 2 diabetes mellitus with diabetic neuropathy, unspecified', 'T2DM with neuropathy'), ('E11.42', 'Type 2 diabetes mellitus with diabetic polyneuropathy', 'T2DM with polyneuropathy'), ('E11.621', 'Type 2 diabetes mellitus with foot ulcer', 'Use additional site/severity ulcer code'), ('E11.69', 'Type 2 diabetes mellitus with other specified complication', 'T2DM with specified complication'), ('E16.2', 'Hypoglycaemia, unspecified', 'Low blood sugar'), ('E66.01', 'Morbid obesity due to excess calories', 'Severe obesity'), ('E66.3', 'Overweight', 'BMI overweight range'), ('E66.9', 'Obesity, unspecified', 'Obesity NOS'), ('E78.0', 'Pure hypercholesterolaemia, unspecified', 'High cholesterol'), ('E78.1', 'Pure hyperglyceridaemia', 'High triglycerides'), ('E78.2', 'Mixed hyperlipidaemia', 'High cholesterol and triglycerides'), ('E78.5', 'Hyperlipidaemia, unspecified', 'High lipids unspecified'), ('E86.0', 'Dehydration', 'Fluid volume depletion'), ('E87.1', 'Hypo-osmolality and hyponatraemia', 'Low sodium'), ('E87.5', 'Hyperkalaemia', 'High potassium'), ('F10.20', 'Alcohol dependence, uncomplicated', 'Alcohol use disorder/dependence'), ('F17.210', 'Nicotine dependence, cigarettes, uncomplicated', 'Current cigarette dependence'), ('F31.9', 'Bipolar disorder, unspecified', 'Bipolar disorder NOS'), ('F32.0', 'Major depressive disorder, single episode, mild', 'MDD mild single episode'), ('F32.A', 'Depression, unspecified', 'Depression NOS'), ('F33.1', 'Major depressive disorder, recurrent, moderate', 'Recurrent MDD moderate'), ('F41.0', 'Panic disorder without agoraphobia', 'Panic disorder'), ('F41.9', 'Anxiety disorder, unspecified', 'Anxiety NOS'), ('F43.10', 'Post-traumatic stress disorder, unspecified', 'PTSD'), ('F90.9', 'Attention-deficit hyperactivity disorder, unspecified type', 'ADHD NOS'), ('G20.A1', 'Parkinson’s disease without dyskinesia, without fluctuations', 'Parkinson disease uncomplicated'), ('G30.9', 'Alzheimer’s disease, unspecified', 'Alzheimer disease NOS'), ('G40.909', 'Epilepsy, unspecified, not intractable, without status epilepticus', 'Seizure disorder NOS'), ('G43.009', 'Migraine without aura, not intractable, without status migrainosus', 'Common migraine'), ('G47.00', 'Insomnia, unspecified', 'Sleep initiation/maintenance disorder'), ('G47.30', 'Sleep apnea, unspecified', 'Sleep apnea NOS'), ('G56.01', 'Carpal tunnel syndrome, right upper limb', 'Right CTS'), ('G56.02', 'Carpal tunnel syndrome, left upper limb', 'Left CTS'), ('G89.29', 'Other chronic pain', 'Use with site-specific pain code when appropriate'), ('H10.9', 'Unspecified conjunctivitis', 'Pink eye unspecified'), ('H25.11', 'Age-related nuclear cataract, right eye', 'Right nuclear cataract'), ('H25.12', 'Age-related nuclear cataract, left eye', 'Left nuclear cataract'), ('H40.9', 'Unspecified glaucoma', 'Glaucoma NOS'), ('H52.4', 'Presbyopia', 'Age-related near vision difficulty'), ('H60.91', 'Unspecified otitis externa, right ear', 'Right swimmer’s ear/outer ear infection'), ('H65.01', 'Acute serous otitis media, right ear', 'Right acute serous OM'), ('H66.92', 'Otitis media, unspecified, left ear', 'Left ear infection'), ('H66.93', 'Otitis media, unspecified, bilateral', 'Bilateral ear infection'), ('H91.90', 'Unspecified hearing loss, unspecified ear', 'Hearing loss NOS'), ('I11.0', 'Hypertensive heart disease with heart failure', 'Use additional heart failure code'), ('I12.9', 'Hypertensive chronic kidney disease with stage 1-4 CKD', 'Use additional CKD stage code'), ('I13.0', 'Hypertensive heart and CKD with heart failure and stage 1-4 CKD', 'Use with HF and CKD stage codes'), ('I20.9', 'Angina pectoris, unspecified', 'Chest pain due to angina'), ('I25.110', 'CAD of native coronary artery with unstable angina', 'CAD with unstable angina'), ('I26.99', 'Other pulmonary embolism without acute cor pulmonale', 'Pulmonary embolism'), ('I34.0', 'Nonrheumatic mitral valve insufficiency', 'Mitral regurgitation'), ('I35.0', 'Nonrheumatic aortic valve stenosis', 'Aortic stenosis'), ('I42.9', 'Cardiomyopathy, unspecified', 'Cardiomyopathy NOS'), ('I47.1', 'Supraventricular tachycardia', 'SVT'), ('I48.0', 'Paroxysmal atrial fibrillation', 'Intermittent Afib'), ('I48.91', 'Unspecified atrial fibrillation', 'Afib NOS'), ('I50.9', 'Heart failure, unspecified', 'CHF NOS'), ('I63.9', 'Cerebral infarction, unspecified', 'Stroke/CVA unspecified'), ('I67.9', 'Cerebrovascular disease, unspecified', 'CVD NOS'), ('I70.209', 'Unspecified atherosclerosis of native arteries of extremities', 'Peripheral arterial disease unspecified'), ('I73.9', 'Peripheral vascular disease, unspecified', 'PVD/PAD NOS'), ('I82.409', 'Acute embolism and thrombosis of unspecified deep veins of lower extremity', 'DVT leg unspecified'), ('I87.2', 'Venous insufficiency, chronic', 'Chronic venous insufficiency'), ('J00', 'Acute nasopharyngitis', 'Common cold'), ('J01.90', 'Acute sinusitis, unspecified', 'Acute sinus infection NOS'), ('J02.9', 'Acute pharyngitis, unspecified', 'Sore throat/pharyngitis NOS'), ('J06.9', 'Acute upper respiratory infection, unspecified', 'URI NOS'), ('J10.1', 'Influenza due to other identified influenza virus with other respiratory manifestations', 'Flu with respiratory symptoms'), ('J20.9', 'Acute bronchitis, unspecified', 'Acute bronchitis NOS'), ('J30.9', 'Allergic rhinitis, unspecified', 'Seasonal/environmental allergies'), ('J32.9', 'Chronic sinusitis, unspecified', 'Chronic sinus infection NOS'), ('J44.9', 'COPD, unspecified', 'COPD without exacerbation details'), ('J45.20', 'Mild intermittent asthma, uncomplicated', 'Intermittent asthma'), ('J45.901', 'Unspecified asthma with acute exacerbation', 'Asthma flare'), ('J96.01', 'Acute respiratory failure with hypoxia', 'Low oxygen respiratory failure'), ('K21.9', 'Gastro-oesophageal reflux disease without oesophagitis', 'GERD'), ('K29.70', 'Gastritis, unspecified, without bleeding', 'Gastritis NOS'), ('K35.80', 'Unspecified acute appendicitis', 'Acute appendicitis NOS'), ('K52.9', 'Noninfective gastroenteritis and colitis, unspecified', 'Gastroenteritis/colitis NOS'), ('K57.30', 'Diverticulosis of large intestine without perforation or abscess without bleeding', 'Diverticulosis no bleeding'), ('K57.32', 'Diverticulitis of large intestine without perforation or abscess without bleeding', 'Diverticulitis no bleeding'), ('K59.00', 'Constipation, unspecified', 'Constipation NOS'), ('K64.9', 'Unspecified haemorrhoids', 'Haemorrhoids NOS'), ('K76.0', 'Fatty liver, not elsewhere classified', 'Hepatic steatosis'), ('K80.20', 'Calculus of gallbladder without cholecystitis without obstruction', 'Gallstones without cholecystitis'), ('K92.2', 'Gastrointestinal haemorrhage, unspecified', 'GI bleeding NOS'), ('L03.115', 'Cellulitis of right lower limb', 'Right leg cellulitis'), ('L03.116', 'Cellulitis of left lower limb', 'Left leg cellulitis'), ('L20.9', 'Atopic dermatitis, unspecified', 'Eczema NOS'), ('L40.9', 'Psoriasis, unspecified', 'Psoriasis NOS'), ('L50.9', 'Urticaria, unspecified', 'Hives'), ('L89.159', 'Pressure ulcer of sacral region, unspecified stage', 'Sacral pressure ulcer NOS'), ('M10.9', 'Gout, unspecified', 'Gout NOS'), ('M17.11', 'Unilateral primary osteoarthritis, right knee', 'Right knee OA'), ('M17.12', 'Unilateral primary osteoarthritis, left knee', 'Left knee OA'), ('M19.90', 'Unspecified osteoarthritis, unspecified site', 'OA NOS'), ('M25.511', 'Pain in right shoulder', 'Right shoulder pain'), ('M25.512', 'Pain in left shoulder', 'Left shoulder pain'), ('M25.561', 'Pain in right knee', 'Right knee pain'), ('M25.562', 'Pain in left knee', 'Left knee pain'), ('M25.551', 'Pain in right hip', 'Right hip pain'), ('M25.552', 'Pain in left hip', 'Left hip pain'), ('M54.2', 'Cervicalgia', 'Neck pain'), ('M54.50', 'Low back pain, unspecified', 'Low back pain NOS'), ('M54.16', 'Radiculopathy, lumbar region', 'Lumbar radiculopathy'), ('M75.101', 'Unspecified rotator cuff tear or rupture of right shoulder', 'Right rotator cuff tear NOS'), ('M75.102', 'Unspecified rotator cuff tear or rupture of left shoulder', 'Left rotator cuff tear NOS'), ('M79.604', 'Pain in right leg', 'Right leg pain'), ('M79.605', 'Pain in left leg', 'Left leg pain'), ('M79.7', 'Fibromyalgia', 'Widespread pain syndrome'), ('N18.30', 'Chronic kidney disease, stage 3 unspecified', 'CKD stage 3 NOS'), ('N18.4', 'Chronic kidney disease, stage 4', 'eGFR 15–29'), ('N18.5', 'Chronic kidney disease, stage 5', 'eGFR <15, not ESRD'), ('N18.6', 'End stage renal disease', 'ESRD'), ('N20.0', 'Calculus of kidney', 'Kidney stone'), ('N30.00', 'Acute cystitis without haematuria', 'UTI bladder, no haematuria'), ('N39.0', 'Urinary tract infection, site not specified', 'UTI NOS'), ('N40.1', 'Benign prostatic hyperplasia with lower urinary tract symptoms', 'BPH with LUTS'), ('N76.0', 'Acute vaginitis', 'Vaginal inflammation/infection'), ('O09.90', 'Supervision of high-risk pregnancy, unspecified trimester', 'High-risk pregnancy NOS'), ('O24.419', 'Gestational diabetes mellitus in pregnancy, unspecified control', 'GDM unspecified control'), ('O26.891', 'Other specified pregnancy-related conditions, first trimester', 'Use with symptoms in pregnancy'), ('O80', 'Encounter for full-term uncomplicated delivery', 'Normal delivery'), ('R00.2', 'Palpitations', 'Awareness of heartbeat'), ('R05.1', 'Acute cough', 'Recent cough'), ('R05.3', 'Chronic cough', 'Persistent cough'), ('R06.00', 'Dyspnoea, unspecified', 'Shortness of breath NOS'), ('R07.9', 'Chest pain, unspecified', 'Chest pain NOS'), ('R10.9', 'Unspecified abdominal pain', 'Abdominal pain NOS'), ('R11.2', 'Nausea with vomiting, unspecified', 'Nausea and vomiting'), ('R19.7', 'Diarrhoea, unspecified', 'Diarrhea NOS'), ('R21', 'Rash and other nonspecific skin eruption', 'Rash NOS'), ('R31.9', 'Haematuria, unspecified', 'Blood in urine NOS'), ('R42', 'Dizziness and giddiness', 'Dizziness/vertigo symptom'), ('R50.9', 'Fever, unspecified', 'Fever NOS'), ('R51.9', 'Headache, unspecified', 'Headache NOS'), ('R53.83', 'Other fatigue', 'Fatigue'), ('R55', 'Syncope and collapse', 'Fainting'), ('R73.03', 'Prediabetes', 'Impaired glucose regulation'), ('R73.9', 'Hyperglycaemia, unspecified', 'High blood glucose NOS'), ('R74.01', 'Elevation of levels of liver transaminase levels', 'Elevated AST/ALT'), ('S00.83XA', 'Contusion of other part of head, initial encounter', 'Head bruise initial'), ('S06.0X0A', 'Concussion without loss of consciousness, initial encounter', 'Concussion no LOC initial'), ('S52.501A', 'Unspecified fracture of lower end of right radius, initial encounter for closed fracture', 'Right distal radius fracture closed initial'), ('S61.411A', 'Laceration without foreign body of right hand, initial encounter', 'Right hand laceration'), ('S61.412A', 'Laceration without foreign body of left hand, initial encounter', 'Left hand laceration'), ('S83.241A', 'Other tear of medial meniscus, current injury, right knee, initial encounter', 'Right medial meniscus tear acute'), ('S93.401A', 'Sprain of unspecified ligament of right ankle, initial encounter', 'Right ankle sprain'), ('T14.90XA', 'Injury, unspecified, initial encounter', 'Unspecified injury initial'), ('Z01.419', 'Encounter for gynaecological examination without abnormal findings', 'Routine GYN exam'), ('Z02.5', 'Encounter for examination for participation in sport', 'Sports physical'), ('Z23', 'Encounter for immunization', 'Vaccine encounter'), ('Z30.09', 'Encounter for other general counselling and advice on contraception', 'Contraception counselling'), ('Z51.11', 'Encounter for antineoplastic chemotherapy', 'Chemotherapy encounter'), ('Z68.30', 'Body mass index 30.0-30.9, adult', 'Adult BMI code'), ('Z68.41', 'Body mass index 40.0-44.9, adult', 'Adult BMI severe obesity range'), ('Z79.01', 'Long term use of anticoagulants', 'Warfarin/DOAC long-term use'), ('Z79.899', 'Other long term drug therapy', 'Long-term medication use'), ('Z85.3', 'Personal history of malignant neoplasm of breast', 'History of breast cancer'), ('Z86.73', 'Personal history of TIA and cerebral infarction without residual deficits', 'History of stroke/TIA')], 'CPT: E&M': [('99211', 'Established patient office visit, minimal service', 'Often nurse/clinical staff visit'), ('99234', 'Observation/inpatient same day admission and discharge, low complexity', 'Same date admit/discharge'), ('99235', 'Observation/inpatient same day admission and discharge, moderate complexity', 'Same date admit/discharge'), ('99236', 'Observation/inpatient same day admission and discharge, high complexity', 'Same date admit/discharge'), ('99242', 'Office/outpatient consultation, low level', 'Consultation code, payer rules vary'), ('99243', 'Office/outpatient consultation, moderate-low level', 'Consultation code, payer rules vary'), ('99244', 'Office/outpatient consultation, moderate-high level', 'Consultation code, payer rules vary'), ('99245', 'Office/outpatient consultation, high level', 'Consultation code, payer rules vary'), ('99441', 'Telephone E/M service, 5-10 minutes', 'Audio-only E/M, payer rules vary'), ('99442', 'Telephone E/M service, 11-20 minutes', 'Audio-only E/M, payer rules vary'), ('99443', 'Telephone E/M service, 21-30 minutes', 'Audio-only E/M, payer rules vary'), ('99495', 'Transitional care management, moderate complexity', 'Post-discharge care management'), ('99496', 'Transitional care management, high complexity', 'Post-discharge care management'), ('99497', 'Advance care planning, first 30 minutes', 'ACP discussion'), ('99498', 'Advance care planning, each additional 30 minutes', 'Add-on ACP time'), ('99406', 'Smoking cessation counselling, 3-10 minutes', 'Tobacco counselling'), ('99407', 'Smoking cessation counselling, >10 minutes', 'Tobacco counselling')], 'CPT: Surgery': [('10060', 'Incision and drainage of abscess, simple/single', 'Skin abscess I&D'), ('10061', 'Incision and drainage of abscess, complicated/multiple', 'Complex skin abscess I&D'), ('10120', 'Incision and removal of foreign body, subcutaneous tissues, simple', 'Foreign body removal'), ('11042', 'Debridement, subcutaneous tissue, first 20 sq cm or less', 'Wound debridement'), ('11102', 'Tangential biopsy of skin, single lesion', 'Skin biopsy first lesion'), ('11103', 'Tangential biopsy of skin, each additional lesion', 'Add-on skin biopsy'), ('11300', 'Shaving epidermal/dermal lesion, trunk/arm/leg, 0.5 cm or less', 'Skin shave removal'), ('11400', 'Excision benign lesion trunk/arm/leg, 0.5 cm or less', 'Benign lesion excision'), ('11600', 'Excision malignant lesion trunk/arm/leg, 0.5 cm or less', 'Malignant lesion excision'), ('11730', 'Avulsion of nail plate, partial or complete, simple', 'Toenail/fingernail avulsion'), ('11750', 'Excision nail and nail matrix, partial or complete', 'Permanent nail procedure'), ('11900', 'Injection, intralesional, up to 7 lesions', 'Intralesional injection'), ('12011', 'Simple repair face/ears/eyelids/nose/lips, 2.5 cm or less', 'Facial laceration repair'), ('12013', 'Simple repair face/ears/eyelids/nose/lips, 2.6-5.0 cm', 'Facial laceration repair'), ('12031', 'Intermediate repair trunk/extremities, 2.5 cm or less', 'Layered closure'), ('12032', 'Intermediate repair trunk/extremities, 2.6-7.5 cm', 'Layered closure'), ('13131', 'Complex repair forehead/cheeks/chin/mouth/neck, 1.1-2.5 cm', 'Complex facial repair'), ('17000', 'Destruction premalignant lesion, first lesion', 'Actinic keratosis destruction'), ('17003', 'Destruction premalignant lesion, 2nd-14th lesions', 'Add-on destruction'), ('17004', 'Destruction premalignant lesions, 15 or more lesions', 'Multiple lesions'), ('19083', 'Biopsy breast with ultrasound guidance, first lesion', 'Breast biopsy'), ('19301', 'Mastectomy, partial', 'Lumpectomy/partial mastectomy'), ('20600', 'Arthrocentesis/injection small joint or bursa', 'Small joint injection'), ('20605', 'Arthrocentesis/injection intermediate joint or bursa', 'Intermediate joint injection'), ('20610', 'Arthrocentesis/injection major joint or bursa, no ultrasound', 'Knee/shoulder/hip injection'), ('20611', 'Arthrocentesis/injection major joint or bursa, with ultrasound', 'Image-guided joint injection'), ('22551', 'Anterior cervical discectomy and fusion, first level', 'ACDF'), ('23410', 'Repair of ruptured musculotendinous cuff, acute', 'Rotator cuff repair acute'), ('23412', 'Repair of ruptured musculotendinous cuff, chronic', 'Rotator cuff repair chronic'), ('23650', 'Closed treatment shoulder dislocation, with manipulation', 'Shoulder reduction'), ('25500', 'Closed treatment radial shaft fracture, no manipulation', 'Forearm fracture'), ('26600', 'Closed treatment metacarpal fracture, single, no manipulation', 'Hand fracture'), ('27236', 'Open treatment femoral fracture, proximal end, neck', 'Hip fracture fixation'), ('27447', 'Total knee arthroplasty', 'Primary total knee replacement'), ('27786', 'Closed treatment distal fibular fracture, no manipulation', 'Ankle fracture'), ('29827', 'Arthroscopy shoulder, rotator cuff repair', 'Shoulder arthroscopy'), ('29880', 'Arthroscopy knee with medial and lateral meniscectomy', 'Both menisci'), ('29888', 'Arthroscopically aided ACL repair/augmentation/reconstruction', 'ACL reconstruction'), ('31231', 'Nasal endoscopy, diagnostic', 'ENT endoscopy'), ('31575', 'Laryngoscopy, flexible diagnostic', 'Flexible scope of larynx'), ('36415', 'Collection of venous blood by venipuncture', 'Blood draw'), ('36556', 'Insertion of non-tunnelled central venous catheter, age 5+', 'Central line'), ('36561', 'Insertion tunneled central venous access device with port, age 5+', 'Port placement'), ('36620', 'Arterial catheterization/cannulation', 'Arterial line'), ('43235', 'Upper GI endoscopy, diagnostic', 'EGD diagnostic'), ('43239', 'Upper GI endoscopy with biopsy', 'EGD biopsy'), ('43249', 'EGD with balloon dilation of oesophagus', 'EGD dilation'), ('43845', 'Gastric restrictive procedure with gastric bypass', 'Bariatric surgery'), ('44950', 'Appendectomy, open', 'Open appendectomy'), ('46221', 'Haemorrhoidectomy by rubber band ligation', 'Haemorrhoid banding'), ('49591', 'Repair initial anterior abdominal hernia, reducible, <3 cm', 'Ventral/umbilical hernia newer family'), ('51702', 'Insertion of temporary indwelling bladder catheter, simple', 'Foley catheter placement'), ('52281', 'Cystourethroscopy with calibration/dilation', 'Cystoscopy with dilation'), ('54150', 'Circumcision, using clamp or other device, newborn', 'Newborn circumcision'), ('58100', 'Endometrial sampling/biopsy, with or without endocervical sampling', 'Endometrial biopsy'), ('58661', 'Laparoscopy with removal of adnexal structures', 'Ovary/tube removal'), ('59400', 'Routine obstetric care including vaginal delivery and postpartum care', 'Global OB vaginal delivery'), ('59510', 'Routine obstetric care including caesarean delivery and postpartum care', 'Global OB C-section'), ('60240', 'Thyroidectomy, total or complete', 'Total thyroidectomy'), ('69433', 'Tympanostomy with local/topical anaesthesia', 'Ear tube insertion'), ('69436', 'Tympanostomy with general anaesthesia', 'Ear tubes under GA')], 'CPT: Radiology & Lab': [('70030', 'Radiologic exam, eye, foreign body detection', 'Pre-MRI orbital X-ray'), ('70150', 'Facial bones X-ray, complete, minimum 3 views', 'Facial trauma imaging'), ('70220', 'Sinuses X-ray, complete, minimum 3 views', 'Sinus imaging'), ('70450', 'CT head/brain without contrast', 'Common head CT'), ('70486', 'CT maxillofacial without contrast', 'Facial bones/sinuses CT'), ('70551', 'MRI brain without contrast', 'Brain MRI noncontrast'), ('70553', 'MRI brain without and with contrast', 'Brain MRI w/wo contrast'), ('71250', 'CT thorax without contrast', 'CT chest noncontrast'), ('71260', 'CT thorax with contrast', 'CT chest contrast'), ('71275', 'CTA chest with contrast', 'Pulmonary embolism/aorta study'), ('72040', 'Cervical spine X-ray, 2 or 3 views', 'Neck spine X-ray'), ('72070', 'Thoracic spine X-ray, 2 views', 'T-spine X-ray'), ('72100', 'Lumbosacral spine X-ray, 2 or 3 views', 'Lumbar X-ray'), ('72110', 'Lumbosacral spine X-ray, minimum 4 views', 'Lumbar X-ray complete'), ('72125', 'CT cervical spine without contrast', 'C-spine trauma CT'), ('72131', 'CT lumbar spine without contrast', 'Lumbar CT'), ('72141', 'MRI cervical spine without contrast', 'C-spine MRI'), ('72146', 'MRI thoracic spine without contrast', 'T-spine MRI'), ('72156', 'MRI cervical spine without and with contrast', 'C-spine MRI w/wo'), ('73030', 'Shoulder X-ray, minimum 2 views', 'Shoulder imaging'), ('73080', 'Elbow X-ray, minimum 3 views', 'Elbow imaging'), ('73110', 'Wrist X-ray, minimum 3 views', 'Wrist imaging'), ('73130', 'Hand X-ray, minimum 3 views', 'Hand imaging'), ('73502', 'Hip X-ray unilateral with pelvis, 2-3 views', 'Hip/pelvis imaging'), ('73560', 'Knee X-ray, 1 or 2 views', 'Knee imaging limited'), ('73562', 'Knee X-ray, 3 views', 'Knee imaging'), ('73564', 'Knee X-ray, 4 or more views', 'Complete knee imaging'), ('73610', 'Ankle X-ray, minimum 3 views', 'Ankle imaging'), ('73630', 'Foot X-ray, minimum 3 views', 'Foot imaging'), ('74018', 'Abdomen X-ray, 1 view', 'KUB'), ('74176', 'CT abdomen and pelvis without contrast', 'Stone protocol/common CT'), ('74178', 'CT abdomen and pelvis without and with contrast', 'CT urogram style'), ('75635', 'CTA abdominal aorta and bilateral iliofemoral runoff', 'Vascular runoff CTA'), ('76536', 'Ultrasound soft tissues head and neck', 'Thyroid/neck US'), ('76641', 'Ultrasound breast, complete', 'Complete breast US'), ('76700', 'Abdominal ultrasound, complete', 'Complete abdomen US'), ('76705', 'Abdominal ultrasound, limited', 'RUQ/limited US'), ('76830', 'Transvaginal ultrasound', 'Pelvic TVUS'), ('76856', 'Pelvic ultrasound, complete', 'Non-obstetric pelvic US'), ('76870', 'Scrotum and contents ultrasound', 'Scrotal US'), ('76942', 'Ultrasonic guidance for needle placement', 'Imaging guidance add-on'), ('77080', 'DXA bone density, axial skeleton', 'Osteoporosis screening'), ('80048', 'Basic metabolic panel', 'BMP'), ('80050', 'General health panel', 'CBC + CMP + TSH panel'), ('80076', 'Hepatic function panel', 'Liver panel'), ('81001', 'Urinalysis, automated with microscopy', 'UA with micro'), ('81002', 'Urinalysis by dipstick/tablet, non-automated, without microscopy', 'Point-of-care UA'), ('81025', 'Urine pregnancy test, visual colour comparison', 'POC pregnancy test'), ('82043', 'Urine microalbumin, quantitative', 'Diabetes kidney screening'), ('82150', 'Amylase', 'Pancreatic enzyme'), ('82306', 'Vitamin D; 25 hydroxy', 'Vitamin D test'), ('82565', 'Creatinine, blood', 'Kidney function'), ('82607', 'Vitamin B-12', 'B12 test'), ('82728', 'Ferritin', 'Iron stores'), ('83690', 'Lipase', 'Pancreatic enzyme'), ('83735', 'Magnesium', 'Magnesium level'), ('84439', 'Free thyroxine', 'Free T4'), ('84443', 'Thyroid stimulating hormone', 'TSH'), ('84484', 'Troponin, quantitative', 'Cardiac injury marker'), ('84702', 'Gonadotropin, chorionic, quantitative', 'Quantitative hCG'), ('85610', 'Prothrombin time', 'PT/INR'), ('85730', 'Thromboplastin time, partial', 'PTT/aPTT'), ('87086', 'Urine culture, bacterial, quantitative', 'Urine culture'), ('87804', 'Influenza assay with direct optical observation', 'Rapid flu test'), ('87880', 'Streptococcus group A assay with direct optical observation', 'Rapid strep test'), ('87635', 'Infectious agent detection by nucleic acid, COVID-19', 'COVID NAAT/PCR style')], 'CPT: Medicine': [('90460', 'Immunization administration through age 18 with counselling, first component', 'Paediatric vaccine counselling'), ('90461', 'Immunization administration through age 18 with counselling, each additional component', 'Add-on vaccine component'), ('90670', 'Pneumococcal conjugate vaccine, 13 valent', 'PCV13'), ('90677', 'Pneumococcal conjugate vaccine, 20 valent', 'PCV20'), ('90651', 'HPV vaccine, 9-valent', 'Gardasil 9'), ('90715', 'Tdap vaccine', 'Tetanus/diphtheria/pertussis booster'), ('90732', 'Pneumococcal polysaccharide vaccine, 23-valent', 'PPSV23'), ('90734', 'Meningococcal conjugate vaccine', 'MCV4'), ('90744', 'Hepatitis B vaccine, paediatric/adolescent dosage', 'Hep B paediatric'), ('90746', 'Hepatitis B vaccine, adult dosage', 'Hep B adult'), ('93005', 'EKG tracing only, no interpretation/report', 'Technical component'), ('93010', 'EKG interpretation and report only', 'Professional component'), ('93224', 'External electrocardiographic recording up to 48 hours with interpretation/report', 'Holter monitor global'), ('93225', 'Holter recording only', 'Technical recording'), ('93226', 'Holter scanning analysis/report', 'Technical analysis'), ('93227', 'Holter review and interpretation', 'Professional interpretation'), ('93303', 'Transthoracic echocardiography for congenital cardiac anomalies, complete', 'Congenital echo'), ('93307', 'Transthoracic echocardiography, complete, without Doppler', 'Echo complete no Doppler'), ('93308', 'Transthoracic echocardiography, limited/follow-up', 'Limited echo'), ('93320', 'Doppler echocardiography, pulsed wave/continuous wave, complete', 'Doppler add-on'), ('93325', 'Doppler colour flow velocity mapping', 'Colour Doppler add-on'), ('94640', 'Pressurized/nonpressurized inhalation treatment for acute airway obstruction', 'Nebulizer treatment'), ('94664', 'Demonstration/evaluation of patient use of aerosol generator/nebulizer/inhaler', 'Inhaler teaching'), ('94726', 'Plethysmography for lung volumes', 'Pulmonary function'), ('94729', 'Diffusing capacity', 'DLCO'), ('95810', 'Polysomnography, age 6 or older, sleep staging with 4+ parameters', 'Sleep study'), ('95811', 'Polysomnography with CPAP initiation', 'Sleep study with titration'), ('95910', 'Nerve conduction studies, 7-8 studies', 'NCS'), ('95911', 'Nerve conduction studies, 9-10 studies', 'NCS'), ('96127', 'Brief emotional/behavioural assessment', 'PHQ-9/GAD-7 style screening'), ('96360', 'Intravenous hydration, initial 31 minutes to 1 hour', 'Hydration infusion'), ('96361', 'IV hydration, each additional hour', 'Add-on hydration'), ('96365', 'Therapeutic/prophylactic/diagnostic IV infusion, initial up to 1 hour', 'Non-chemo infusion'), ('96366', 'Therapeutic/prophylactic/diagnostic IV infusion, each additional hour', 'Add-on non-chemo infusion'), ('96374', 'Therapeutic/prophylactic/diagnostic IV push, initial substance/drug', 'IV push'), ('96375', 'Each additional sequential IV push of new substance/drug', 'Add-on IV push'), ('97110', 'Therapeutic exercises', 'Physical therapy exercise'), ('97112', 'Neuromuscular re-education', 'Physical therapy neuro re-ed'), ('97116', 'Gait training therapy', 'Physical therapy gait'), ('97140', 'Manual therapy techniques', 'Physical therapy manual'), ('97530', 'Therapeutic activities', 'Functional activities'), ('97535', 'Self-care/home management training', 'ADL training'), ('98940', 'Chiropractic manipulative treatment, 1-2 regions', 'Chiropractic CMT'), ('98941', 'Chiropractic manipulative treatment, 3-4 regions', 'Chiropractic CMT'), ('98942', 'Chiropractic manipulative treatment, 5 regions', 'Chiropractic CMT')], 'HCPCS Level II': [('A0426', 'Ambulance service, ALS1, non-emergency transport', 'ALS non-emergency'), ('A0433', 'Advanced life support, level 2', 'ALS2 emergency transport'), ('A0434', 'Specialty care transport', 'Critical care transport'), ('A4550', 'Surgical trays', 'Supplies'), ('A4554', 'Disposable underpads', 'Incontinence supply'), ('A4565', 'Slings', 'Arm sling'), ('A5500', 'Diabetic shoe, custom fitted', 'Diabetic footwear'), ('A5512', 'Multiple density insert, direct formed, diabetic shoe', 'Diabetic shoe insert'), ('A7003', 'Administration set, nebulizer', 'Nebulizer supply'), ('A7013', 'Filter, disposable, nebulizer compressor', 'Nebulizer supply'), ('A7030', 'Full face mask used with positive airway pressure device', 'CPAP mask'), ('A7031', 'Face mask interface replacement for CPAP/BiPAP', 'CPAP mask replacement'), ('A7032', 'Cushion for nasal mask interface', 'CPAP nasal cushion'), ('A7034', 'Nasal interface mask used with positive airway pressure device', 'CPAP nasal mask'), ('A7035', 'Headgear used with positive airway pressure device', 'CPAP headgear'), ('A7037', 'Tubing used with positive airway pressure device', 'CPAP tubing'), ('A7038', 'Filter, disposable, used with positive airway pressure device', 'CPAP filter'), ('A7046', 'Water chamber for humidifier used with positive airway pressure device', 'CPAP humidifier chamber'), ('A4253', 'Blood glucose test strips', 'Diabetes testing supply'), ('A4259', 'Lancets, per box', 'Diabetes testing supply'), ('A9270', 'Non-covered item or service', 'Common denial/noncovered supply marker'), ('B4150', 'Enteral formula, nutritionally complete with intact nutrients', 'Tube feeding formula'), ('E0114', 'Crutches, underarm, other than wood, adjustable or fixed, pair', 'Crutches'), ('E0135', 'Walker, folding, wheeled, adjustable or fixed height', 'Wheeled walker'), ('E0143', 'Walker, folding, wheeled, without seat', 'Common walker'), ('E0156', 'Seat attachment, walker', 'Walker seat'), ('E0163', 'Commode chair, stationary, with fixed arms', 'Commode'), ('E0181', 'Pressure pad, alternating with pump', 'Pressure ulcer prevention'), ('E0185', 'Gel or gel-like pressure mattress pad', 'Pressure relief support'), ('E0190', 'Positioning cushion/pillow/wedge', 'Positioning support'), ('E0240', 'Bath/shower chair, with or without wheels', 'Bathroom safety'), ('E0260', 'Hospital bed, semi-electric, with side rails and mattress', 'Home hospital bed'), ('E0271', 'Mattress, inner spring', 'Hospital bed accessory'), ('E0325', 'Urinal, male, jug-type', 'DME supply'), ('E0431', 'Portable gaseous oxygen system', 'Portable oxygen'), ('E0434', 'Portable liquid oxygen system', 'Portable oxygen'), ('E0443', 'Portable oxygen contents, gaseous, 1 month supply', 'Oxygen contents'), ('E0570', 'Nebulizer with compressor', 'Nebulizer device'), ('E0650', 'Pneumatic compressor, nonsegmental home model', 'Compression device'), ('E0781', 'Ambulatory infusion pump, single or multiple channels', 'Infusion pump'), ('E0951', 'Heel loop/holder for wheelchair footrest', 'Wheelchair accessory'), ('E0961', 'Manual wheelchair accessory, wheel lock brake extension', 'Wheelchair accessory'), ('E0971', 'Anti-tipping device for wheelchair', 'Wheelchair accessory'), ('E0973', 'Adjustable height detachable arms, desk or full length', 'Wheelchair accessory'), ('E0981', 'Wheelchair accessory, seat upholstery', 'Wheelchair accessory'), ('E0990', 'Wheelchair elevating leg rest', 'Wheelchair accessory'), ('E1028', 'Wheelchair accessory, manual swingaway hardware', 'Wheelchair accessory'), ('E1038', 'Transport chair, adult size', 'Transport wheelchair'), ('E1225', 'Wheelchair accessory, manual semi-reclining back', 'Wheelchair accessory'), ('E1392', 'Portable oxygen concentrator', 'Portable oxygen equipment'), ('G0008', 'Administration of influenza virus vaccine', 'Medicare flu vaccine administration'), ('G0009', 'Administration of pneumococcal vaccine', 'Medicare pneumococcal administration'), ('G0010', 'Administration of hepatitis B vaccine', 'Medicare hepatitis B administration'), ('G0101', 'Cervical or vaginal cancer screening; pelvic and clinical breast examination', 'Medicare screening'), ('G0105', 'Colorectal cancer screening; colonoscopy on individual at high risk', 'Medicare screening colonoscopy high risk'), ('G0121', 'Colorectal cancer screening; colonoscopy on individual not meeting high-risk criteria', 'Medicare screening colonoscopy average risk'), ('G0279', 'Diagnostic digital breast tomosynthesis, unilateral or bilateral', 'Breast imaging add-on/service'), ('G0328', 'Fecal occult blood test, immunoassay, screening', 'FIT screening'), ('G0442', 'Annual alcohol misuse screening, 15 minutes', 'Medicare screening'), ('G0444', 'Annual depression screening, 15 minutes', 'Medicare screening'), ('G0446', 'Annual intensive behavioural therapy for cardiovascular disease', 'Medicare counselling'), ('G0447', 'Face-to-face behavioural counselling for obesity, 15 minutes', 'Medicare obesity counselling'), ('G0463', 'Hospital outpatient clinic visit for assessment and management', 'Facility clinic visit'), ('G0506', 'Comprehensive assessment/care planning for chronic care management', 'CCM initiating visit add-on'), ('G2211', 'Visit complexity inherent to evaluation and management', 'Office E/M add-on, payer rules apply'), ('J0129', 'Abatacept injection, 10 mg', 'Biologic drug'), ('J0171', 'Adrenaline/epinephrine injection', 'Emergency drug'), ('J0585', 'OnabotulinumtoxinA, 1 unit', 'Botox'), ('J0696', 'Ceftriaxone sodium, per 250 mg', 'Antibiotic injection'), ('J0702', 'Betamethasone acetate and sodium phosphate, per 3 mg', 'Steroid injection'), ('J1030', 'Methylprednisolone acetate, 40 mg', 'Steroid injection'), ('J1885', 'Ketorolac tromethamine, per 15 mg', 'Pain medication injection'), ('J2405', 'Ondansetron hydrochloride, per 1 mg', 'Antiemetic injection'), ('J3301', 'Triamcinolone acetonide, per 10 mg', 'Steroid injection'), ('J3420', 'Vitamin B-12 cyanocobalamin, up to 1000 mcg', 'B12 injection'), ('J3490', 'Unclassified drugs', 'Use when no specific J-code exists'), ('J7050', 'Normal saline solution, 250 cc', 'IV supply/drug'), ('J7120', 'Ringer’s lactate infusion, up to 1000 cc', 'IV fluid'), ('J7613', 'Albuterol, inhalation solution, per 1 mg', 'Nebulizer medication'), ('J7620', 'Albuterol plus ipratropium inhalation solution', 'DuoNeb-style medication'), ('J8499', 'Prescription drug, oral, non-chemotherapeutic, NOS', 'Oral drug NOS'), ('K0002', 'Standard hemi wheelchair', 'Lower seat height wheelchair'), ('K0003', 'Lightweight wheelchair', 'Lightweight manual wheelchair'), ('K0004', 'High strength lightweight wheelchair', 'Manual wheelchair'), ('K0005', 'Ultralightweight wheelchair', 'Manual wheelchair'), ('K0195', 'Elevating leg rests, pair', 'Wheelchair accessory'), ('K0738', 'Portable gaseous oxygen system, rental', 'Portable oxygen rental'), ('L1810', 'Knee orthosis, elastic with joints', 'Knee brace'), ('L1820', 'Knee orthosis, elastic with condylar pads and joints', 'Knee brace'), ('L1830', 'Knee orthosis, immobilizer, canvas longitudinal', 'Knee immobilizer'), ('L1902', 'Ankle orthosis, ankle gauntlet or similar', 'Ankle brace'), ('L3908', 'Wrist hand orthosis, wrist extension control cock-up, prefabricated', 'Wrist splint'), ('L4361', 'Walking boot, pneumatic/nonpneumatic, prefabricated, off-the-shelf', 'CAM boot'), ('Q0091', 'Screening Papanicolaou smear; obtaining, preparing, conveyance', 'Medicare Pap collection'), ('Q2038', 'Influenza virus vaccine, split virus, preservative-free, 3 years and older', 'Older flu vaccine HCPCS example')]}


def add_large_study_reference():
    """Add a larger beginner-friendly study reference without duplicating existing rows."""
    for tab, rows in LARGE_STUDY_REF.items():
        existing = {row[0] for row in REF_DATA.setdefault(tab, [])}
        for row in rows:
            if row[0] not in existing:
                REF_DATA[tab].append(row)
                existing.add(row[0])

add_large_study_reference()


# ── Expanded reference helpers ────────────────────────────────────────────────
def _reference_category_for_code(code, code_group):
    """Place practice-case answer codes in the most useful reference tab."""
    if code_group == "icd10":
        return "ICD-10-CM"
    if code_group == "hcpcs":
        return "HCPCS Level II"
    if code_group == "cpt":
        if code.startswith(("992", "993")):
            return "CPT: E&M"
        if code.startswith(("7", "8")):
            return "CPT: Radiology & Lab"
        if code.startswith(("1", "2", "3", "4", "5", "6")):
            return "CPT: Surgery"
        return "CPT: Medicine"
    return "All Practice Answer Codes"


def _short_description(text):
    """Make long answer explanations fit neatly in the reference table."""
    if not text:
        return "Practice-case answer code"
    for sep in [" — ", " - "]:
        if sep in text:
            return text.split(sep, 1)[0].strip()
    return text.strip()


def expand_reference_with_practice_answers():
    """Add every built-in practice answer code to the study reference.

    The original Code Reference is a small cheat sheet. This makes it beginner-friendly
    by ensuring codes used in the practice cases, such as H66.91, are searchable.
    """
    existing_by_tab = {tab: {row[0] for row in rows} for tab, rows in REF_DATA.items()}
    all_answer_rows = []

    for case in BUILTIN_CASES:
        for code_group, label in [("icd10", "ICD-10-CM"), ("cpt", "CPT"), ("hcpcs", "HCPCS Level II")]:
            for code in case.get(code_group, []):
                explanation = case.get("explain", {}).get(code, "")
                description = _short_description(explanation)
                notes = f"{label} · Case {case['id']}: {case['name']}"
                row = (code, description, notes)

                target_tab = _reference_category_for_code(code, code_group)
                if code not in existing_by_tab.setdefault(target_tab, set()):
                    REF_DATA.setdefault(target_tab, []).append(row)
                    existing_by_tab[target_tab].add(code)

                all_answer_rows.append(row)

    # Add one complete, searchable tab with every built-in answer code.
    seen = set()
    clean_rows = []
    for row in sorted(all_answer_rows, key=lambda r: (r[0], r[2])):
        key = (row[0], row[2])
        if key not in seen:
            clean_rows.append(row)
            seen.add(key)
    REF_DATA["All Practice Answer Codes"] = clean_rows


expand_reference_with_practice_answers()


# ── Session state init ────────────────────────────────────────────────────────
def init():
    defaults = {
        "scores":    load_json(SCORES_FILE, {}),
        "ai_cases":  load_json(AI_CASES_FILE, []),
        "api_key":   load_json(SETTINGS_FILE, {}).get("api_key", ""),
        "view":      "dashboard",
        "active_id": None,
        "submitted": False,
        "explanation": "",
        "sp_filter":   "All",
        "diff_filter": "All",
        "cert_filter": "All",
        "code_filter": "All",
        "stat_filter": "All",
        "ref_tab":   "ICD-10-CM",
        "gen_msg":   "",
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

init()


# ── Helpers ───────────────────────────────────────────────────────────────────
def all_cases():
    return BUILTIN_CASES + st.session_state.ai_cases

def go(view, case_id=None):
    st.session_state.view = view
    if case_id is not None:
        st.session_state.active_id = case_id
        st.session_state.submitted = False
        st.session_state.explanation = ""
    st.rerun()

def score_color(pct):
    if pct == 100: return "🟢"
    if pct >= 50:  return "🟡"
    return "🔴"


# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 🏥 MedCode Pro")
    st.caption("CPC · CCA · CCS Trainer")
    st.divider()

    if st.button("🏠  Dashboard",       use_container_width=True,
                 type="primary" if st.session_state.view == "dashboard" else "secondary"):
        go("dashboard")
    if st.button("📋  Practice Cases",  use_container_width=True,
                 type="primary" if st.session_state.view == "browse" else "secondary"):
        go("browse")
    if st.button("📚  Code Reference",  use_container_width=True,
                 type="primary" if st.session_state.view == "reference" else "secondary"):
        go("reference")
    if st.button("⚙️  Settings & AI",   use_container_width=True,
                 type="primary" if st.session_state.view == "settings" else "secondary"):
        go("settings")

    st.divider()
    cases  = all_cases()
    done   = len(st.session_state.scores)
    total  = len(cases)
    scored = [v["pct"] for v in st.session_state.scores.values() if "pct" in v]
    avg    = round(sum(scored) / len(scored)) if scored else None

    col1, col2 = st.columns(2)
    col1.metric("Done", f"{done}/{total}")
    col2.metric("Avg", f"{avg}%" if avg else "—")

    if total:
        st.progress(done / total)
    st.caption(f"{st.session_state.ai_cases.__len__()} AI-generated cases")


# ── Dashboard ─────────────────────────────────────────────────────────────────
if st.session_state.view == "dashboard":
    st.title("Welcome to MedCode Pro 🏥")
    st.write("Practice ICD-10-CM, CPT, and HCPCS coding for your CPC, CCA, or CCS certification exam.")

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Cases Completed",    f"{done} / {total}")
    c2.metric("Average Score",      f"{avg}%" if avg else "—")
    c3.metric("Perfect (100%)",     sum(1 for p in scored if p == 100))
    c4.metric("AI Cases Generated", len(st.session_state.ai_cases))

    st.divider()
    st.subheader("Quick Start")
    q1, q2, q3 = st.columns(3)
    with q1:
        st.markdown("**🩺 Beginner Cases**")
        st.caption("Single diagnosis, common E&M and ICD-10 codes. Build your confidence here first.")
        if st.button("Start Beginner", use_container_width=True):
            st.session_state.diff_filter = "Beginner"
            go("browse")
    with q2:
        st.markdown("**🏥 Intermediate Cases**")
        st.caption("Multiple diagnoses, surgical procedures, and combination code scenarios.")
        if st.button("Start Intermediate", use_container_width=True):
            st.session_state.diff_filter = "Intermediate"
            go("browse")
    with q3:
        st.markdown("**📋 Advanced Cases**")
        st.caption("Complex multi-system cases, HCPCS Level II, sequencing challenges.")
        if st.button("Start Advanced", use_container_width=True):
            st.session_state.diff_filter = "Advanced"
            go("browse")

    q4, q5, q6 = st.columns(3)
    with q4:
        st.markdown("**💊 HCPCS Level II**")
        st.caption("DME, drugs, ambulance, Medicare G-codes. Key for CPC and CCA exams.")
        if st.button("HCPCS Cases", use_container_width=True):
            st.session_state.code_filter = "HCPCS"
            go("browse")
    with q5:
        st.markdown("**✂️ Surgical Coding**")
        st.caption("CPT surgical codes, modifiers, bundling rules across specialties.")
        if st.button("Surgery Cases", use_container_width=True):
            st.session_state.sp_filter = "Surgery"
            go("browse")
    with q6:
        st.markdown("**🎯 All Cases**")
        st.caption("Mix of everything — best for comprehensive exam prep.")
        if st.button("Browse All Cases", use_container_width=True):
            st.session_state.diff_filter = "All"
            st.session_state.sp_filter   = "All"
            st.session_state.code_filter = "All"
            go("browse")

    st.divider()
    st.subheader("Certification Guide")
    g1, g2, g3 = st.columns(3)
    with g1:
        st.markdown("**CPC — Certified Professional Coder**")
        st.write("Offered by AAPC. Focuses on outpatient/physician office coding. "
                 "Heavy CPT (E&M, surgery, medicine), ICD-10-CM, and HCPCS Level II. "
                 "Most widely held coding credential in the US.")
    with g2:
        st.markdown("**CCA — Certified Coding Associate**")
        st.write("Offered by AHIMA. Entry-level covering both inpatient and outpatient settings. "
                 "Tests ICD-10-CM, ICD-10-PCS (inpatient), CPT, and HCPCS. "
                 "Good starting credential for new coders.")
    with g3:
        st.markdown("**CCS — Certified Coding Specialist**")
        st.write("Offered by AHIMA. Advanced, focused on hospital inpatient coding. "
                 "Heavy on DRG assignment, sequencing rules, ICD-10-PCS, and MS-DRG optimization.")


# ── Browse cases ──────────────────────────────────────────────────────────────
elif st.session_state.view == "browse":
    st.title("Practice Cases")

    specialties = ["All"] + sorted(set(c["specialty"] for c in all_cases()))
    difficulties = ["All", "Beginner", "Intermediate", "Advanced"]
    certs = ["All", "CPC", "CCA", "CCS"]
    code_types = ["All", "ICD-10-CM", "CPT", "HCPCS"]
    statuses = ["All", "Not Yet Done", "Completed"]

    f1, f2, f3, f4, f5 = st.columns(5)
    st.session_state.sp_filter   = f1.selectbox("Specialty",   specialties,  index=specialties.index(st.session_state.sp_filter)   if st.session_state.sp_filter   in specialties   else 0, key="sp_sel")
    st.session_state.diff_filter = f2.selectbox("Difficulty",  difficulties, index=difficulties.index(st.session_state.diff_filter) if st.session_state.diff_filter in difficulties else 0, key="diff_sel")
    st.session_state.cert_filter = f3.selectbox("Cert Focus",  certs,        index=certs.index(st.session_state.cert_filter)        if st.session_state.cert_filter in certs        else 0, key="cert_sel")
    st.session_state.code_filter = f4.selectbox("Code Type",   code_types,   index=code_types.index(st.session_state.code_filter)   if st.session_state.code_filter in code_types   else 0, key="code_sel")
    st.session_state.stat_filter = f5.selectbox("Status",      statuses,                                                                                                                      key="stat_sel")

    cases = all_cases()
    filtered = []
    for c in cases:
        if st.session_state.sp_filter   != "All" and c["specialty"]   != st.session_state.sp_filter:   continue
        if st.session_state.diff_filter != "All" and c["difficulty"]  != st.session_state.diff_filter: continue
        if st.session_state.cert_filter != "All" and st.session_state.cert_filter not in c["cert"]:    continue
        if st.session_state.code_filter != "All" and st.session_state.code_filter not in c["code_types"]: continue
        done_flag = str(c["id"]) in st.session_state.scores
        if st.session_state.stat_filter == "Not Yet Done" and done_flag:  continue
        if st.session_state.stat_filter == "Completed"    and not done_flag: continue
        filtered.append(c)

    st.caption(f"Showing {len(filtered)} of {len(cases)} cases")

    if not filtered:
        st.info("No cases match your filters. Try adjusting the dropdowns above.")
    else:
        for c in filtered:
            sc = st.session_state.scores.get(str(c["id"]))
            with st.container(border=True):
                col_a, col_b, col_c = st.columns([3, 5, 2])
                with col_a:
                    st.markdown(f"**#{c['id']} — {c['name']}**")
                    st.caption(f"{c['age']}{c['sex']} · {c['encounter']} · {c['date']}")
                with col_b:
                    tags = (
                        f"`{c['specialty']}` "
                        f"`{c['difficulty']}` "
                        + " ".join(f"`{ct}`" for ct in c["cert"])
                        + " "
                        + " ".join(f"`{t}`" for t in c["code_types"])
                    )
                    st.markdown(tags)
                with col_c:
                    if sc:
                        st.markdown(f"{score_color(sc['pct'])} **{sc['pct']}%**")
                    else:
                        st.caption("Not attempted")
                    if st.button("Open →", key=f"open_{c['id']}", use_container_width=True):
                        go("case", c["id"])


# ── Case detail ───────────────────────────────────────────────────────────────
elif st.session_state.view == "case":
    cid  = st.session_state.active_id
    case = next((c for c in all_cases() if c["id"] == cid), None)

    if case is None:
        st.error("Case not found.")
        if st.button("Back to cases"):
            go("browse")
    else:
        # Header
        hc1, hc2 = st.columns([4, 1])
        with hc1:
            st.title(case["name"])
            st.caption(f"{case['age']}{case['sex']} · {case['encounter']} · {case['date']} · {case['specialty']}")
            cert_str = " · ".join(case["cert"])
            type_str = " · ".join(case["code_types"])
            st.markdown(f"`{case['difficulty']}` — Certs: **{cert_str}** — Codes: **{type_str}**")
        with hc2:
            if st.button("← Back to Cases", use_container_width=True):
                go("browse")

        st.divider()
        left, right = st.columns([1.1, 0.9])

        # Report
        with left:
            st.subheader("📄 Clinical Documentation")
            st.markdown(f'<div class="report-box">{case["report"]}</div>', unsafe_allow_html=True)

        # Coding worksheet
        with right:
            st.subheader("✏️ Coding Worksheet")
            with st.expander("💡 Coding Hint", expanded=not st.session_state.submitted):
                st.info(case["hint"])

            sc = st.session_state.scores.get(str(cid))

            if st.session_state.submitted and sc:
                # ─ Results ─
                pct = sc["pct"]
                if pct == 100:
                    st.success(f"✅ Perfect score! All codes correct (100%)")
                elif pct >= 50:
                    st.warning(f"⚠️ Partially correct — {sc['matched']} of {sc['total']} codes right ({pct}%)")
                else:
                    st.error(f"❌ Needs review — {sc['matched']} of {sc['total']} codes right ({pct}%)")

                all_correct = case["icd10"] + case["cpt"] + case["hcpcs"]
                user_all    = sc["user_icd"] + sc["user_cpt"] + sc["user_hcpcs"]

                with st.container(border=True):
                    for code in all_correct:
                        hit  = code in user_all
                        icon = "✅" if hit else "❌"
                        desc = case["explain"].get(code, "—")
                        st.markdown(f"{icon} `{code}` — {desc}")

                    extras = [u for u in user_all if u and u not in all_correct]
                    for u in extras:
                        st.markdown(f"⚠️ `{u}` — not an expected code")

                # AI explanation
                if st.session_state.api_key:
                    if st.button("✦ Explain these codes with AI", use_container_width=True):
                        all_codes_str = ", ".join(all_correct)
                        prompt = (
                            f"You are a certified medical coding instructor (CPC, CCA, CCS). "
                            f"A student completed a coding exercise.\n\n"
                            f"Patient: {case['name']}, {case['age']}{case['sex']}\n"
                            f"Encounter: {case['encounter']} — {case['specialty']}\n"
                            f"Difficulty: {case['difficulty']} | Cert: {', '.join(case['cert'])}\n\n"
                            f"Correct codes: {all_codes_str}\n\n"
                            f"Please explain in clear educational language:\n"
                            f"1. WHY each code was chosen and what documentation supports it\n"
                            f"2. Key coding rules or guidelines (ICD-10-CM guidelines, CPT conventions) that apply\n"
                            f"3. Common mistakes to avoid for these code types\n"
                            f"Keep it practical, under 400 words, and useful for exam prep."
                        )
                        try:
                            import anthropic
                            client = anthropic.Anthropic(api_key=st.session_state.api_key)
                            with st.spinner("Getting AI explanation..."):
                                msg = client.messages.create(
                                    model="claude-sonnet-4-20250514",
                                    max_tokens=700,
                                    messages=[{"role": "user", "content": prompt}]
                                )
                            st.session_state.explanation = msg.content[0].text
                        except Exception as e:
                            st.session_state.explanation = f"Error: {e}"

                if st.session_state.explanation:
                    with st.expander("AI Explanation", expanded=True):
                        st.write(st.session_state.explanation)

                c1, c2 = st.columns(2)
                if c1.button("↩ Try Again", use_container_width=True):
                    del st.session_state.scores[str(cid)]
                    save_json(SCORES_FILE, st.session_state.scores)
                    st.session_state.submitted   = False
                    st.session_state.explanation = ""
                    st.rerun()
                if c2.button("Next Case →", use_container_width=True):
                    cases = all_cases()
                    idx   = next((i for i, c in enumerate(cases) if c["id"] == cid), None)
                    if idx is not None and idx + 1 < len(cases):
                        go("case", cases[idx + 1]["id"])
                    else:
                        st.toast("You reached the last case! Generate more in Settings.")

            else:
                # ─ Entry form ─
                has_icd   = bool(case["icd10"])
                has_cpt   = bool(case["cpt"])
                has_hcpcs = bool(case["hcpcs"])

                icd_txt   = hcpcs_txt = cpt_txt = ""

                if has_icd:
                    st.markdown("**ICD-10-CM — Diagnosis codes**")
                    st.caption("One code per line (e.g.  E11.9)")
                    icd_txt = st.text_area("ICD-10-CM codes", height=100,
                                           placeholder="E11.9\nI10\nN18.32",
                                           label_visibility="collapsed",
                                           key=f"icd_ta_{cid}")
                if has_cpt:
                    st.markdown("**CPT — Procedure / visit codes**")
                    st.caption("One code per line (e.g.  99214)")
                    cpt_txt = st.text_area("CPT codes", height=80,
                                           placeholder="99214\n80053",
                                           label_visibility="collapsed",
                                           key=f"cpt_ta_{cid}")
                if has_hcpcs:
                    st.markdown("**HCPCS Level II — DME / drug / supply codes**")
                    st.caption("One code per line (e.g.  E0601)")
                    hcpcs_txt = st.text_area("HCPCS codes", height=80,
                                             placeholder="E0601\nE0562",
                                             label_visibility="collapsed",
                                             key=f"hcpcs_ta_{cid}")

                if st.button("✅ Check My Codes", use_container_width=True, type="primary"):
                    def parse(txt):
                        return [x.strip().upper() for x in txt.replace(",", "\n").split("\n") if x.strip()]

                    user_icd   = parse(icd_txt)
                    user_cpt   = parse(cpt_txt)
                    user_hcpcs = parse(hcpcs_txt)
                    correct    = case["icd10"] + case["cpt"] + case["hcpcs"]
                    user_all   = user_icd + user_cpt + user_hcpcs
                    matched    = sum(1 for u in user_all if u in correct)
                    total      = len(correct)
                    pct        = round(matched / total * 100) if total else 0

                    st.session_state.scores[str(cid)] = {
                        "pct": pct, "matched": matched, "total": total,
                        "user_icd": user_icd, "user_cpt": user_cpt, "user_hcpcs": user_hcpcs
                    }
                    save_json(SCORES_FILE, st.session_state.scores)
                    st.session_state.submitted = True
                    st.rerun()


# ── Code reference ────────────────────────────────────────────────────────────
elif st.session_state.view == "reference":
    st.title("📚 Code Reference")
    st.write("Quick lookup for common ICD-10-CM, CPT, and HCPCS codes. "
             "Use this as a study guide or cheat sheet while you practice.")

    search = st.text_input("🔍 Search codes or descriptions", placeholder="Search...")

    tab_keys = list(REF_DATA.keys())
    tabs = st.tabs(tab_keys)

    for tab, key in zip(tabs, tab_keys):
        with tab:
            rows = REF_DATA[key]
            if search:
                q = search.lower()
                rows = [r for r in rows if q in r[0].lower() or q in r[1].lower() or q in r[2].lower()]
            if rows:
                import pandas as pd
                df = pd.DataFrame(rows, columns=["Code", "Description", "Notes"])
                st.dataframe(df, use_container_width=True, hide_index=True,
                             column_config={
                                 "Code": st.column_config.TextColumn(width="small"),
                                 "Notes": st.column_config.TextColumn(width="medium"),
                             })
            else:
                st.info("No results match your search.")


# ── Settings & AI generation ──────────────────────────────────────────────────
elif st.session_state.view == "settings":
    st.title("⚙️ Settings & AI Case Generation")

    # API Key
    with st.container(border=True):
        st.subheader("Anthropic API Key")
        st.write("Get a free key at [console.anthropic.com](https://console.anthropic.com). "
                 "Your key is saved only to `medcode_settings.json` on your computer — "
                 "never uploaded anywhere.")
        key_input = st.text_input("API Key", value=st.session_state.api_key,
                                   type="password", placeholder="sk-ant-...")
        if st.button("Save Key"):
            st.session_state.api_key = key_input
            save_json(SETTINGS_FILE, {"api_key": key_input})
            st.success("✅ Key saved to medcode_settings.json")

    st.divider()

    # AI case generation
    with st.container(border=True):
        st.subheader("✦ Generate New Cases with AI")
        st.write("Each batch creates 3 brand-new cases tailored to your chosen specialty and difficulty. "
                 "Generate as many batches as you want — there is no limit. "
                 "Cases are saved to `medcode_ai_cases.json` in the same folder.")

        g1, g2, g3 = st.columns(3)
        specialty = g1.selectbox("Specialty", [
            "Internal Medicine","Emergency Medicine","Surgery","Cardiology",
            "Orthopedics","OB/GYN","Radiology","Pathology/Lab","Psychiatry",
            "Pediatrics","Pulmonology","Neurology","Medicare/HCPCS",
            "Oncology","Urology","Dermatology","ENT","Endocrinology",
        ])
        difficulty = g2.selectbox("Difficulty", ["Beginner","Intermediate","Advanced"])
        code_focus = g3.selectbox("Code Focus", [
            "ICD-10-CM and CPT",
            "ICD-10-CM only",
            "CPT only",
            "HCPCS Level II",
            "All code types including HCPCS",
        ])

        if st.button("✦ Generate 3 Cases", type="primary", use_container_width=True):
            if not st.session_state.api_key:
                st.error("Please save your API key above first.")
            else:
                existing_ids = [c["id"] for c in all_cases()]
                next_id = max(existing_ids, default=30) + 1

                diff_guidance = {
                    "Beginner":     "1–2 diagnoses, very common ICD-10 codes, straightforward E&M",
                    "Intermediate": "2–4 diagnoses, some require specificity (laterality, severity, combination codes)",
                    "Advanced":     "3–6 diagnoses, complex coding rules, sequencing challenges, combination codes, external cause codes",
                }

                prompt = f"""You are an expert medical coding instructor creating realistic practice cases for CPC/CCA/CCS exam students.

Generate exactly 3 medical coding practice cases for:
- Specialty: {specialty}
- Difficulty: {difficulty} ({diff_guidance[difficulty]})
- Code focus: {code_focus}

Return ONLY valid JSON — a single array of 3 objects. No markdown, no explanation, no backticks.

Each object must have EXACTLY these fields:
{{
  "id": <integer starting at {next_id}>,
  "name": "<realistic full name>",
  "dob": "<MM/DD/YYYY>",
  "age": <integer>,
  "sex": "<M or F>",
  "date": "05/15/2026",
  "encounter": "<e.g. Office Visit, Emergency Department, Inpatient Admission, Outpatient Surgery, Infusion Center>",
  "specialty": "{specialty}",
  "difficulty": "{difficulty}",
  "cert": ["CPC","CCA","CCS"],
  "code_types": <array from ["ICD-10-CM","CPT","HCPCS"] matching what is actually used>,
  "report": "<realistic clinical note 150-200 words with PATIENT, DATE, HPI, VITALS, EXAM, ASSESSMENT & PLAN sections>",
  "hint": "<2-3 sentence educational hint about what coding concepts to focus on>",
  "icd10": <array of correct ICD-10-CM codes, empty if none>,
  "cpt": <array of correct CPT codes, empty if none>,
  "hcpcs": <array of correct HCPCS Level II codes, empty if none>,
  "explain": <object mapping each code string to a brief explanation of why it applies>
}}

Rules:
- Use accurate FY2025 ICD-10-CM, 2025 CPT, and current HCPCS codes
- All codes must be fully supported by the clinical documentation
- Include external cause codes (W/X/Y/V) for injuries
- Make patient names culturally diverse
- Return only the JSON array, nothing else"""

                with st.spinner(f"Generating 3 {difficulty} {specialty} cases..."):
                    try:
                        import anthropic
                        client = anthropic.Anthropic(api_key=st.session_state.api_key)
                        msg = client.messages.create(
                            model="claude-sonnet-4-20250514",
                            max_tokens=4000,
                            messages=[{"role": "user", "content": prompt}]
                        )
                        raw = msg.content[0].text.strip()
                        raw = raw.replace("```json","").replace("```","").strip()
                        new_cases = json.loads(raw)
                        for i, c in enumerate(new_cases):
                            c["id"] = next_id + i
                        st.session_state.ai_cases.extend(new_cases)
                        save_json(AI_CASES_FILE, st.session_state.ai_cases)
                        st.success(f"✅ Generated {len(new_cases)} new cases! Total AI cases: {len(st.session_state.ai_cases)}")
                        st.balloons()
                    except json.JSONDecodeError as e:
                        st.error(f"Could not parse AI response as JSON: {e}")
                    except Exception as e:
                        st.error(f"Error: {e}")

    st.divider()

    # Reset
    with st.container(border=True):
        st.subheader("Reset Progress")
        st.write("Clears all your scores and starts fresh. Does NOT delete generated cases.")
        if st.button("🗑️ Reset All Scores", type="secondary"):
            st.session_state.scores = {}
            save_json(SCORES_FILE, {})
            st.success("Scores reset.")

    with st.container(border=True):
        st.subheader("Delete AI Cases")
        st.write(f"You have **{len(st.session_state.ai_cases)}** AI-generated cases. "
                 "This deletes them from the JSON file permanently.")
        if st.button("🗑️ Delete All AI Cases", type="secondary"):
            st.session_state.ai_cases = []
            save_json(AI_CASES_FILE, [])
            st.success("AI cases deleted.")