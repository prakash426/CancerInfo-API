# L012 retrieval batch plan

Planning only, 2026-11-15. No fetching, importing, code, data, permission, deployment, or task status change is authorized. Machine readable twin: [batch plan JSON](./L012-RETRIEVAL-BATCH-PLAN.json).
Scope: 62 request records (43 core RET plus 19 breadth SUP) in 9 shared source groups. This is not 62 missing core topics and not a demand for 62 new passages. Satisfied SUP-001, SUP-005, SUP-006, SUP-008, SUP-017 are excluded with their retained candidates intact. The 125 conditional checks stay outside this batch. All 29 confirmed replacements, 8 completed checks, and 5 confirmed switches stay closed.

## Groups and priority

1. G-DX-CORE, core diagnosis, P1a first batch: RET-003, RET-031. Dependency: none.
2. G-TX-CORE, core treatment, P1a first batch: RET-004, RET-032. Dependency: none.
3. G-TX-B, treatment breadth, P1b: SUP-002, SUP-007, SUP-009, SUP-011, SUP-013, SUP-015, SUP-019, SUP-021, SUP-024. Follows P1a triage; shared pages may serve both.
4. G-DX-B, diagnosis breadth, P1b: SUP-010, SUP-012, SUP-014. Follows P1a triage.
5. G-RISK-B, risk breadth, P1b: SUP-004, SUP-023. Follows P1a triage.
6. G-SUP-CORE, core supportive care, P2a: 20 RET records. Follows P1a.
7. G-SUP-B, supportive breadth, P2b: SUP-016, SUP-020, SUP-022. Follows P2a triage.
8. G-FX-CORE, core side effects, P3a: 19 RET records. Follows P2a.
9. G-FX-B, side effects breadth, P3b: SUP-003, SUP-018. Follows P3a triage.

Stop condition everywhere: one bounded pass over the named routes per request. An inadequate pass yields a documented gap plus owner decision, never indefinite searching. Leads below are historical and unverified for current availability, adequacy, and exact use rights; nothing was browsed to validate them.

## Group G-DX-CORE (P1a)

### RET-003, C02-R04, brain and CNS diagnosis, core

Remaining question: What adult primary CNS diagnostic pathway text closes this cell?
Scope: adult general; malignant primary disease, not benign tumours or metastases; keep subtype and age distinctions; retain source jurisdiction.
Retained evidence: sole entry P-5b3ff215df37fc8b206b-8 is childhood glioma surgery. Why insufficient: no adult evidence.
Routes: US01 NCI patient information, US02 NCI PDQ, US04 MedlinePlus own summaries, UK01 NHS unchanged text, NZ01 Te Aho where relevant.
Leads (unverified): [NCI adult brain PDQ](https://www.cancer.gov/types/brain/patient/adult-brain-treatment-pdq), [NCI DIPG page](https://www.cancer.gov/types/brain/patient/diffuse-intrinsic-pontine-glioma), [NCI childhood glioma page](https://www.cancer.gov/types/brain/patient/childhood-glioma-astrocytoma).
Acceptance: passage must walk the adult path (exams, imaging, tissue confirmation as described). Still open if childhood only or second opinion paragraph alone. Labels: adult, primary malignant, source country.
Future evidence fields (all unpopulated): source URL, document, retained text, candidate and hash, retrieval date, publisher date or explicitly unknown, scope, rights decision ref, review outcome.

### RET-031, C19-R04, penile diagnosis, core

Remaining question: What adult penile diagnostic test text closes this cell?
Scope: adult general; epithelial histology preserved, not all genital malignancies as one; retain source jurisdiction.
Retained evidence: sole entry P-459a38d4b44315a78caf-2 is a second opinion paragraph; no alternate exists. Why insufficient: no diagnostic test evidence at all.
Routes: US01, US02, US04, UK01, NZ01 as above.
Leads (unverified): [NCI penile diagnosis page](https://www.cancer.gov/types/penile/diagnosis-prognosis).
Acceptance: passage must walk exams, biopsy, and confirmation. Still open if second opinion paragraph alone. Labels: adult, penile scope, source country.
Future evidence fields: unpopulated, same set as RET-003.

## Group G-TX-CORE (P1a)

### RET-004, C02-R06, brain and CNS treatment, core

Remaining question: What general adult primary malignant brain treatment text exists beyond subtype fragments?
Scope: adult general; malignant primary disease, not benign tumours or metastases; retain source jurisdiction.
Retained evidence: selected metastatic scope rejected (P-cad94c0a19cd75f834f0-54); 11 malignant by type companions recorded, strongest glioblastoma P-cad94c0a19cd75f834f0-43; benign and no standard treatment passages excluded. Why insufficient: subtype fragments exist but no general primary treatment passage.
Routes: US01, US02, US04, UK01, NZ01.
Leads (unverified): [NCI adult brain PDQ](https://www.cancer.gov/types/brain/patient/adult-brain-treatment-pdq), [NCI DIPG page](https://www.cancer.gov/types/brain/patient/diffuse-intrinsic-pontine-glioma), plus the four childhood PDQ leads on file (childhood scope, separate label only).
Acceptance: passage must explain adult primary treatment approaches with subtype boundaries, or a general primary overview. Still open if metastatic scope, benign scope, or boilerplate without types. Labels: adult, primary malignant, subtype per passage.
Future evidence fields: unpopulated, same set.

### RET-032, C19-R06, penile treatment, core

Remaining question: What adult penile treatment text names real modalities?
Scope: adult general; epithelial histology preserved; retain source jurisdiction.
Retained evidence: selected generic planning P-f683ebd3ee16a6c0fd22-1 names no types; only palliative and creams entries exist. Why insufficient: no substantive treatment evidence.
Routes: US01, US02, US04, UK01, NZ01.
Leads (unverified): [NCI penile treatment page](https://www.cancer.gov/types/penile/treatment), [NHS penile treatment page](https://www.nhs.uk/conditions/penile-cancer/treatment/).
Acceptance: passage must name and explain treatment approaches with boundaries. Still open if planning boilerplate without types. Labels: adult, penile scope, source country.
Future evidence fields: unpopulated, same set.

## Group G-TX-B, treatment breadth (P1b)

Accepted narrow passages keep their limits; retrieve missing breadth rather than widening labels.

### SUP-002, C05-R06, colorectal treatment breadth

Remaining question: What colon and broader rectal treatment text exists?
Scope: adult; colon versus rectal versus anal boundaries kept; retain source jurisdiction.
Retained evidence: stage IV rectal P-cfb735fd736c8439924a-28 accepted with limits; colon and rectal overviews verified as boilerplate with no types.
Leads (unverified): [NCI colon PDQ](https://www.cancer.gov/types/colorectal/patient/colon-treatment-pdq), [NCI rectal PDQ](https://www.cancer.gov/types/colorectal/patient/rectal-treatment-pdq), [NCI colorectal prevention PDQ](https://www.cancer.gov/types/colorectal/patient/colorectal-prevention-pdq), [NCI colorectal research](https://www.cancer.gov/types/colorectal/research), [NCI childhood colorectal PDQ](https://www.cancer.gov/types/colorectal/patient/child-colorectal-treatment-pdq) (childhood scope only), [WHO colorectal fact sheet](https://www.who.int/news-room/fact-sheets/detail/colorectal-cancer) (noncommercial tier only).
Acceptance: passage must explain colon settings and broader rectal settings beyond stage IV and recurrence. Labels: adult, colon versus rectal, stage per passage.

### SUP-007, C09-R06, lip oral treatment breadth

Remaining question: What broader adult lip oral treatment text exists?
Scope: adult; lip and oral cavity only, pharynx and salivary excluded; retain source jurisdiction.
Retained evidence: stage I by subsite P-687f3d03396cb96a3991-19 accepted with limits; overview verified as boilerplate.
Leads (unverified): [NCI lip mouth PDQ](https://www.cancer.gov/types/head-and-neck/patient/adult/lip-mouth-treatment-pdq), [NCI childhood oral cavity PDQ](https://www.cancer.gov/types/head-and-neck/patient/child/oral-cavity-treatment-pdq) (childhood scope only), [MedlinePlus oral cancer](https://medlineplus.gov/oralcancer.html).
Acceptance: passage must explain broader adult treatment beyond stage I. Labels: adult, setting per passage.

### SUP-009, C11-R06, lung treatment breadth

Remaining question: What broader lung treatment text exists?
Scope: adult; NSCLC versus SCLC kept; retain source jurisdiction.
Retained evidence: stage IIIA NSCLC P-b7ed15f93d44e0698db5-32 accepted with limits; overview verified as boilerplate.
Leads (unverified): [NCI NSCLC PDQ](https://www.cancer.gov/types/lung/patient/non-small-cell-lung-treatment-pdq), [NCI SCLC PDQ](https://www.cancer.gov/types/lung/patient/small-cell-lung-treatment-pdq), [NCI lung research](https://www.cancer.gov/types/lung/research), [MedlinePlus lung](https://medlineplus.gov/lungcancer.html), plus two childhood lung leads on file (childhood scope only).
Acceptance: passage must explain broader settings beyond stage IIIA NSCLC. Labels: adult, NSCLC versus SCLC, stage per passage.

### SUP-011, C12-R06, melanoma treatment breadth

Remaining question: What broader melanoma treatment text exists?
Scope: adult; cutaneous melanoma, ocular and mucosal excluded; retain source jurisdiction.
Retained evidence: advanced settings P-6a4e243642f51d41324b-31 accepted with limits; overview verified as boilerplate.
Leads (unverified): [NCI melanoma PDQ](https://www.cancer.gov/types/skin/patient/melanoma-treatment-pdq), [NCI skin prevention PDQ](https://www.cancer.gov/types/skin/patient/skin-prevention-pdq), [Te Aho melanoma](https://teaho.govt.nz/index.php/cancer-information/types-cancer/melanoma-cancer), [NHS melanoma treatment](https://www.nhs.uk/conditions/melanoma-skin-cancer/treatment/), plus one childhood lead on file (childhood scope only).
Acceptance: passage must explain broader settings beyond unresectable stage III, stage IV, and recurrence. Labels: adult, stage per passage.

### SUP-013, C14-R06, aggressive NHL treatment

Remaining question: What aggressive NHL treatment text exists?
Scope: adult; aggressive versus indolent kept; retain source jurisdiction.
Retained evidence: indolent P-4c31ab90ac8edff8f1bf-31 accepted with limits; 61 direct candidates exist unreviewed as leads only.
Leads (unverified): [NCI adult NHL PDQ](https://www.cancer.gov/types/lymphoma/patient/adult-nhl-treatment-pdq), [NCI AIDS related lymphoma PDQ](https://www.cancer.gov/types/lymphoma/patient/aids-related-treatment-pdq), [NCI mycosis fungoides PDQ](https://www.cancer.gov/types/lymphoma/patient/mycosis-fungoides-treatment-pdq), [Te Aho lymphoma](https://teaho.govt.nz/index.php/cancer-information/types-cancer/lymphoma), [NHS NHL treatment](https://www.nhs.uk/conditions/non-hodgkin-lymphoma/treatment/), plus one childhood lead on file (childhood scope only).
Acceptance: passage must explain aggressive NHL treatment with subtype distinctions. Labels: adult, aggressive versus indolent.

### SUP-015, C15-R06, SCC treatment

Remaining question: What SCC treatment text exists?
Scope: adult; SCC scope; retain source jurisdiction.
Retained evidence: BCC passage P-b6d090659564a8c3e1b2-36 accepted with limits.
Leads (unverified): [NCI skin treatment PDQ](https://www.cancer.gov/types/skin/patient/skin-treatment-pdq), [NCI skin prevention PDQ](https://www.cancer.gov/types/skin/patient/skin-prevention-pdq), [NHS NMSC treatment](https://www.nhs.uk/conditions/non-melanoma-skin-cancer/treatment/), plus one childhood lead on file (childhood scope only).
Acceptance: passage must explain SCC treatment. Labels: adult, SCC scope.

### SUP-019, C21-R06, salivary treatment breadth

Remaining question: What broader adult major salivary treatment text exists?
Scope: adult; major glands; retain source jurisdiction.
Retained evidence: stage III P-eef3371704c3db0b252d-28 accepted with limits; overview verified as boilerplate.
Leads (unverified): [NCI adult salivary PDQ](https://www.cancer.gov/types/head-and-neck/patient/adult/salivary-gland-treatment-pdq), [NCI childhood salivary PDQ](https://www.cancer.gov/types/head-and-neck/patient/child/salivary-gland-treatment-pdq) (childhood scope only).
Acceptance: passage must explain broader settings beyond stage III low and high grade. Labels: adult, major salivary, setting per passage.

### SUP-021, C23-R06, thyroid treatment breadth

Remaining question: What broader thyroid treatment text exists?
Scope: adult; differentiated, medullary, and anaplastic kept distinct; retain source jurisdiction.
Retained evidence: stage IV papillary and follicular swap P-145394186a7f8cdbacc0-27 confirmed with limits.
Leads (unverified): [NCI thyroid PDQ](https://www.cancer.gov/types/thyroid/patient/thyroid-treatment-pdq), [NCI thyroid research](https://www.cancer.gov/types/thyroid/research), [MedlinePlus thyroid](https://medlineplus.gov/thyroidcancer.html), [Te Aho thyroid](https://teaho.govt.nz/index.php/cancer-information/types-cancer/thyroid-cancer), [NHS thyroid treatment](https://www.nhs.uk/conditions/thyroid-cancer/treatment/), plus one childhood lead on file (childhood scope only).
Acceptance: passage must explain broader settings and subtypes. Labels: adult, subtype and stage per passage.

### SUP-024, C25-R06, vaginal treatment breadth

Remaining question: What broader adult vaginal treatment text exists?
Scope: adult; primary vaginal scope; retain source jurisdiction.
Retained evidence: stage I P-dae34a8a63c551912f77-26 accepted with limits; overview verified as boilerplate.
Leads (unverified): [NCI vaginal PDQ](https://www.cancer.gov/types/vaginal/patient/vaginal-treatment-pdq), [MedlinePlus vaginal](https://medlineplus.gov/vaginalcancer.html), [NHS vaginal treatment](https://www.nhs.uk/conditions/vaginal-cancer/treatment/).
Acceptance: passage must explain broader settings beyond stage I. Labels: adult, stage per passage.

## Group G-DX-B, diagnosis breadth (P1b)

### SUP-010, C12-R04, melanoma biopsy pathway

Remaining question: What melanoma biopsy pathway text exists?
Scope: adult; cutaneous melanoma; retain source jurisdiction.
Retained evidence: exam, dermoscope, photo P-d44abd3a6c8a5dcff49d-5 accepted with limits; sole entry.
Leads (unverified): [NCI melanoma PDQ](https://www.cancer.gov/types/skin/patient/melanoma-treatment-pdq), [Te Aho melanoma](https://teaho.govt.nz/index.php/cancer-information/types-cancer/melanoma-cancer).
Acceptance: passage must walk diagnostic confirmation including biopsy. Labels: adult, cutaneous melanoma.

### SUP-012, C13-R04, mesothelioma modality detail

Remaining question: What mesothelioma diagnostic modality text exists?
Scope: adult; multi site scope kept honest; retain source jurisdiction.
Retained evidence: intro workup swap P-e6ad0500ae3a5978cc90-1 confirmed with limits.
Leads (unverified): [NCI meso diagnosis page](https://www.cancer.gov/types/mesothelioma/diagnosis-prognosis), [NCI childhood meso page](https://www.cancer.gov/types/mesothelioma/childhood) (childhood scope only).
Acceptance: passage must name test modalities beyond the intro workup. Labels: adult, mesothelioma scope.

### SUP-014, C15-R04, NMSC biopsy pathway

Remaining question: What NMSC biopsy pathway text exists?
Scope: adult; NMSC scope; retain source jurisdiction.
Retained evidence: SCC appearance P-b6d090659564a8c3e1b2-20 accepted with narrow limits; all three entries share the staging context pattern.
Leads (unverified): [NCI skin treatment PDQ](https://www.cancer.gov/types/skin/patient/skin-treatment-pdq).
Acceptance: passage must walk diagnostic confirmation including biopsy. Labels: adult, NMSC scope.

## Group G-RISK-B, risk breadth (P1b)

### SUP-004, C08-R03, general leukaemia risk

Remaining question: What general leukaemia risk text exists?
Scope: adult; general or per subtype sections, no blended claims; retain source jurisdiction.
Retained evidence: AML risk P-4cb3c0e928c3197a5e87-4 accepted with limits; general alternate verified as a 210 char pointer.
Leads (unverified): [NCI adult ALL PDQ](https://www.cancer.gov/types/leukemia/patient/adult-all-treatment-pdq), [NCI adult AML PDQ](https://www.cancer.gov/types/leukemia/patient/adult-aml-treatment-pdq), [MedlinePlus leukemia](https://medlineplus.gov/leukemia.html), plus two childhood leads on file (childhood scope only).
Acceptance: passage must list general factors or labeled subtype sections. Labels: adult, general or per subtype.

### SUP-023, C24-R03, general uterine risk

Remaining question: What general uterine risk text exists?
Scope: adult; endometrial scope; retain source jurisdiction.
Retained evidence: estrogen exposure P-e460f4a1c7a107dc4204-3 accepted with limits; no general list in retained set.
Leads (unverified): [NCI endometrial causes page](https://www.cancer.gov/types/uterine/endometrial/causes-risks-prevention), [NCI uterine sarcoma page](https://www.cancer.gov/types/uterine/sarcoma), [MedlinePlus uterine](https://medlineplus.gov/uterinecancer.html), [Te Aho uterine](https://teaho.govt.nz/index.php/cancer-information/types-cancer/uterine-cancer).
Acceptance: passage must explain general risk context beyond estrogen exposure. Labels: adult, endometrial scope.

## Group G-SUP-CORE, core supportive care (P2a)

Standard: practical adult help with symptoms, treatment effects, coping, or functional needs. Signposting, trial pointers, and childhood only material never close these cells. Shared official material may only companion with demonstrated applicability, never as cancer specific evidence.

### RET-001, C01-R07, bladder support

Question: practical adult bladder support beyond the recorded narrow companions? Retained: signposting P-1a19eceb3ae82a3a58c9-1 plus narrow urostomy and self image companions. Leads (unverified): [NCI bladder coping](https://www.cancer.gov/types/bladder/coping), [NHS bladder help](https://www.nhs.uk/conditions/bladder-cancer/help-and-support/). Acceptance: usable symptom or functional support text. Labels: adult, bladder scope, source country.

### RET-006, C03-R07, breast support

Question: practical adult breast support text? Retained: signposting P-fb0df4e60909ed02b039-1; nearest coping alternate thin. Leads (unverified): [NCI breast survivorship](https://www.cancer.gov/types/breast/breast-cancer-survivorship), [NCI breast in pregnancy](https://www.cancer.gov/types/breast/breast-cancer-during-pregnancy), [NHS breast help women](https://www.nhs.uk/conditions/breast-cancer-in-women/help-and-support-for-breast-cancer-in-women/), [NHS breast help men](https://www.nhs.uk/conditions/breast-cancer-in-men/help-and-support-for-breast-cancer-in-men/). Acceptance: usable symptom or coping text. Labels: adult, breast scope, source country.

### RET-007, C04-R07, cervical support

Question: cervical physical symptom management beyond recorded coping companions? Retained: signposting P-995c228b5aa690f5c39a-1 plus four narrow companions (fertility, sexual, stigma, financial). Leads (unverified): [NCI cervical coping](https://www.cancer.gov/types/cervical/coping), [NHS cervical help](https://www.nhs.uk/conditions/cervical-cancer/help-and-support/). Acceptance: physical symptom or treatment effect management text. Labels: adult, cervical scope, source country.

### RET-009, C05-R07, colorectal support

Question: practical adult colorectal support text, anal entity distinct? Retained: trial pointer P-9f6880ab1d564e69de0c-20; only childhood coping besides. Leads (unverified): [NCI coping hub](https://www.cancer.gov/about-cancer/coping). Acceptance: usable symptom, effect, or coping text. Labels: adult, colorectal scope with anal distinct, source country.

### RET-011, C06-R07, Hodgkin support

Question: practical adult Hodgkin support text? Retained: signposting P-7b9c33ea454bfc0f225c-1; only childhood coping besides. Leads (unverified): [NCI coping hub](https://www.cancer.gov/about-cancer/coping), [NHS Hodgkin help](https://www.nhs.uk/conditions/hodgkin-lymphoma/help-and-support/). Acceptance: usable symptom or coping text. Labels: adult, Hodgkin scope, source country.

### RET-012, C07-R07, kidney support

Question: practical adult kidney support text? Retained: childhood framed trial pointer P-aa72bfed82291a8f4d2d-21. Leads (unverified): [NCI Wilms PDQ](https://www.cancer.gov/types/kidney/patient/wilms-treatment-pdq) (childhood scope; adult text still required). Acceptance: usable adult symptom or coping text. Labels: adult, kidney scope, source country.

### RET-014, C08-R07, leukaemia support

Question: practical adult leukaemia support text within subtype boundaries? Retained: ALL signposting P-9ab1f2317b837fc428ca-1; nearest practical is childhood AML. Leads (unverified): [NCI adult AML PDQ](https://www.cancer.gov/types/leukemia/patient/adult-aml-treatment-pdq), [NCI childhood AML PDQ](https://www.cancer.gov/types/leukemia/patient/child-aml-treatment-pdq) (childhood scope only), [NHS ALL help](https://www.nhs.uk/conditions/acute-lymphoblastic-leukaemia/help-and-support/), [NHS CML help](https://www.nhs.uk/conditions/chronic-myeloid-leukaemia/help-and-support/). Acceptance: usable adult support text without blended subtype claims. Labels: adult, subtype per passage, source country.

### RET-015, C09-R07, lip oral support

Question: practical adult lip oral support text? Retained: trial pointer P-687f3d03396cb96a3991-17; only childhood coping besides. Leads (unverified): [NCI coping hub](https://www.cancer.gov/about-cancer/coping). Acceptance: usable symptom or coping text, pharynx and salivary excluded. Labels: adult, lip oral scope, source country.

### RET-017, C10-R07, liver support

Question: practical adult liver support text? Retained: signposting P-e84e926f0102184e7d0e-1; charity blocks only besides. Leads (unverified): [NCI coping hub](https://www.cancer.gov/about-cancer/coping), [NHS liver help](https://www.nhs.uk/conditions/liver-cancer/help-and-support/). Acceptance: usable symptom or coping text with HCC and bile duct context distinct. Labels: adult, liver scope, source country.

### RET-019, C11-R07, lung support

Question: practical adult lung support text? Retained: stage IIIA treatment list P-b7ed15f93d44e0698db5-32; only childhood coping besides. Leads (unverified): [NCI childhood PPB PDQ](https://www.cancer.gov/types/lung/patient/child-pleuropulmonary-blastoma-treatment-pdq) (childhood scope; adult text still required). Acceptance: usable symptom or coping text with NSCLC and SCLC distinct. Labels: adult, NSCLC versus SCLC, source country.

### RET-021, C12-R07, melanoma support

Question: practical adult melanoma support text? Retained: signposting P-51fb2062889a9e2f21ab-1; charity blocks only besides. Leads (unverified): [NCI coping hub](https://www.cancer.gov/about-cancer/coping), [NHS melanoma help](https://www.nhs.uk/conditions/melanoma-skin-cancer/help-and-support/). Acceptance: usable symptom or coping text, cutaneous scope. Labels: adult, cutaneous melanoma, source country.

### RET-023, C13-R07, mesothelioma support

Question: practical adult mesothelioma support text? Retained: signposting P-01976481dc06725dab40-1; charity blocks only besides. Leads (unverified): [NCI coping hub](https://www.cancer.gov/about-cancer/coping), [NHS meso help](https://www.nhs.uk/conditions/mesothelioma/help-and-support-for-mesothelioma/). Acceptance: usable symptom or coping text, multi site scope honest. Labels: adult, mesothelioma scope, source country.

### RET-025, C14-R07, NHL support

Question: practical adult NHL support text? Retained: signposting P-33ab0f8ce17793fd183b-1; charity blocks only besides. Leads (unverified): [NCI coping hub](https://www.cancer.gov/about-cancer/coping), [NHS NHL help](https://www.nhs.uk/conditions/non-hodgkin-lymphoma/help-and-support/). Acceptance: usable symptom or coping text. Labels: adult, NHL scope, source country.

### RET-027, C16-R07, oesophageal support

Question: practical adult oesophageal support text? Retained: signposting P-edb557140814fe192220-1; only childhood coping besides. Leads (unverified): [NCI coping hub](https://www.cancer.gov/about-cancer/coping), [NHS oeso help](https://www.nhs.uk/conditions/oesophageal-cancer/help-and-support/). Acceptance: usable symptom or coping text with SCC and adeno labelled. Labels: adult, SCC versus adeno, source country.

### RET-029, C17-R07, ovarian support

Question: practical adult ovarian support text? Retained: signposting P-fc81a259136f73fdd56b-1; charity blocks plus childhood coping only; nine withheld records are a queue, not evidence. Leads (unverified): [NCI coping hub](https://www.cancer.gov/about-cancer/coping), [NHS ovarian help](https://www.nhs.uk/conditions/ovarian-cancer/help-and-support/). Acceptance: usable symptom or coping text, epithelial scope per boundary. Labels: adult, ovarian scope, source country.

### RET-033, C19-R07, penile support

Question: practical adult penile support text? Retained: signposting P-4d9b05474680bc54cd38-1; charity blocks only besides. Leads (unverified): [NCI coping hub](https://www.cancer.gov/about-cancer/coping), [NHS penile help](https://www.nhs.uk/conditions/penile-cancer/help-and-support/). Acceptance: usable symptom or coping text. Labels: adult, penile scope, source country.

### RET-035, C20-R07, prostate support

Question: practical adult prostate support text? Retained: signposting P-edc9798ca647c653aa47-1; charity blocks only besides. Leads (unverified): [NCI coping hub](https://www.cancer.gov/about-cancer/coping), [NHS prostate help](https://www.nhs.uk/conditions/prostate-cancer/help-and-support/). Acceptance: usable symptom or coping text. Labels: adult, prostate scope, source country.

### RET-036, C21-R07, salivary support

Question: practical adult salivary support text? Retained: childhood trial pointer P-668864d19eeed5a95022-10; only childhood coping besides. Leads (unverified): [NCI coping hub](https://www.cancer.gov/about-cancer/coping). Acceptance: usable symptom or coping text, major gland scope. Labels: adult, major salivary scope, source country.

### RET-040, C24-R07, uterine support

Question: practical adult uterine support text? Retained: trial pointer P-9d3bd2109ae2c704248f-7; no supportive or coping entries exist at all. Leads (unverified): [NCI coping hub](https://www.cancer.gov/about-cancer/coping). Acceptance: usable support text with endometrial and sarcoma distinct. Labels: adult, corpus scope, source country.

### RET-042, C25-R07, vaginal support

Question: practical adult vaginal support text? Retained: signposting P-84757a172ef0c6900b1f-1; charity blocks only besides. Leads (unverified): [NCI coping hub](https://www.cancer.gov/about-cancer/coping), [NHS vaginal help](https://www.nhs.uk/conditions/vaginal-cancer/help-and-support/). Acceptance: usable symptom or coping text. Labels: adult, vaginal scope, source country.

## Group G-SUP-B, supportive breadth (P2b)

### SUP-016, C15-R07, NMSC disease specific support

Question: disease specific NMSC support text? Retained: general palliative P-7240edfc372997bfc357-3 accepted with explicit general only label. Leads (unverified): [NCI coping hub](https://www.cancer.gov/about-cancer/coping). Acceptance: usable disease specific support text. Labels: adult, NMSC specific.

### SUP-020, C22-R07, broader stomach support

Question: general stomach support beyond advanced context? Retained: advanced UK passage plus coping companions accepted with limits. Leads (unverified): [NCI stomach coping](https://www.cancer.gov/types/stomach/coping). Acceptance: usable support text outside the advanced setting. Labels: adult, setting per passage.

### SUP-022, C23-R07, broader thyroid support

Question: general thyroid support beyond advanced context? Retained: advanced UK passage accepted with limits; only childhood coping besides. Leads (unverified): [NCI coping hub](https://www.cancer.gov/about-cancer/coping). Acceptance: usable broader symptom support text. Labels: adult, setting per passage.

## Group G-FX-CORE, core side effects (P3a)

Standard: substantive adult treatment side effects matched to offered therapies, acute versus late distinguished, modality labeled. Childhood only, pointer only, and screening adverse effects never close these cells.

### RET-002, C01-R08, bladder effects

Question: adult bladder treatment side effects text? Retained: sole entry childhood P-be00f50562a76a33f43e-14. Leads (unverified): [NCI side effects hub](https://www.cancer.gov/about-cancer/treatment/side-effects), [NCI childhood bladder page](https://www.cancer.gov/types/bladder/childhood) (childhood scope only). Acceptance: substantive adult effects text with modality labels. Labels: adult, treatment modality, acute versus late.

### RET-005, C02-R08, brain effects

Question: adult brain treatment side effects text? Retained: childhood ependymoma P-84382731b48d04465c3b-17; adult alternate is a pointer. Leads (unverified): [NCI adult brain PDQ](https://www.cancer.gov/types/brain/patient/adult-brain-treatment-pdq), plus three childhood brain leads on file (childhood scope only). Acceptance: substantive adult effects text. Labels: adult, treatment modality, acute versus late.

### RET-008, C04-R08, cervical effects

Question: adult cervical treatment side effects text? Retained: sole entry childhood P-a4dd4aa09a5e4f42fe1f-17. Leads (unverified): [NCI side effects hub](https://www.cancer.gov/about-cancer/treatment/side-effects), [NCI childhood cervical vaginal page](https://www.cancer.gov/types/cervical/childhood-cervical-vaginal-cancer) (childhood scope only). Acceptance: substantive adult effects text. Labels: adult, treatment modality, acute versus late.

### RET-010, C05-R08, colorectal effects

Question: adult colorectal treatment side effects text? Retained: childhood P-bf0265e47b96f6724db5-24; adult colon and rectal alternates are pointers. Leads (unverified): [NCI colon PDQ](https://www.cancer.gov/types/colorectal/patient/colon-treatment-pdq), [NCI rectal PDQ](https://www.cancer.gov/types/colorectal/patient/rectal-treatment-pdq), [NCI childhood colorectal PDQ](https://www.cancer.gov/types/colorectal/patient/child-colorectal-treatment-pdq) (childhood scope only). Acceptance: substantive adult effects text. Labels: adult, treatment modality, acute versus late.

### RET-013, C07-R08, kidney effects

Question: adult kidney treatment side effects text? Retained: Wilms P-aa72bfed82291a8f4d2d-30 substantive childhood; adult RCC alternate is a pointer. Leads (unverified): [NCI renal cell PDQ](https://www.cancer.gov/types/kidney/patient/kidney-treatment-pdq), [NCI Wilms PDQ](https://www.cancer.gov/types/kidney/patient/wilms-treatment-pdq) (childhood scope), [NCI childhood kidney page](https://www.cancer.gov/types/kidney/patient/childhood-kidney-cancer) (childhood scope only). Acceptance: substantive adult effects text. Labels: adult, treatment modality, acute versus late.

### RET-016, C09-R08, lip oral effects

Question: adult lip oral treatment side effects text? Retained: planning mention P-687f3d03396cb96a3991-12; no side effects entries exist. Leads (unverified): [NCI side effects hub](https://www.cancer.gov/about-cancer/treatment/side-effects). Acceptance: substantive adult effects text. Labels: adult, treatment modality, acute versus late.

### RET-018, C10-R08, liver effects

Question: adult liver treatment side effects text? Retained: radiation explainer P-822fa403eb449a5e2fb1-9 pointing elsewhere; no side effects entries exist. Leads (unverified): [NCI side effects hub](https://www.cancer.gov/about-cancer/treatment/side-effects). Acceptance: substantive adult effects text. Labels: adult, treatment modality, acute versus late.

### RET-020, C11-R08, lung effects

Question: adult lung treatment side effects text? Retained: childhood PPB P-b41542eaf3aad19fb5a8-21; adult SCLC and NSCLC alternates are pointers. Leads (unverified): [NCI NSCLC PDQ](https://www.cancer.gov/types/lung/patient/non-small-cell-lung-treatment-pdq), [NCI SCLC PDQ](https://www.cancer.gov/types/lung/patient/small-cell-lung-treatment-pdq), plus two childhood lung leads on file (childhood scope only). Acceptance: substantive adult effects text. Labels: adult, treatment modality, acute versus late.

### RET-022, C12-R08, melanoma effects

Question: adult melanoma treatment side effects text? Retained: selected pointer P-6a4e243642f51d41324b-25; other entry is a childhood pointer. Leads (unverified): [NCI melanoma PDQ](https://www.cancer.gov/types/skin/patient/melanoma-treatment-pdq), [NCI childhood melanoma PDQ](https://www.cancer.gov/types/skin/patient/child-melanoma-treatment-pdq) (childhood scope only). Acceptance: substantive adult effects text. Labels: adult, treatment modality, acute versus late.

### RET-024, C13-R08, mesothelioma effects

Question: adult mesothelioma treatment side effects text? Retained: childhood P-33ec7da3fe2dd9706bec-17; adult alternate is a pointer. Leads (unverified): [NCI meso treatment page](https://www.cancer.gov/types/mesothelioma/treatment), [NCI childhood meso page](https://www.cancer.gov/types/mesothelioma/childhood) (childhood scope only). Acceptance: substantive adult effects text. Labels: adult, treatment modality, acute versus late.

### RET-026, C15-R08, NMSC effects

Question: adult NMSC treatment side effects text? Retained: sole entry is a pointer P-b6d090659564a8c3e1b2-32. Leads (unverified): [NCI skin treatment PDQ](https://www.cancer.gov/types/skin/patient/skin-treatment-pdq). Acceptance: substantive adult effects text. Labels: adult, treatment modality, acute versus late.

### RET-028, C16-R08, oesophageal effects

Question: adult oesophageal treatment side effects text? Retained: childhood P-f8d982e2c689357d4f68-18; adult alternate is a pointer; screening effects entry refused as wrong topic. Leads (unverified): [NCI esophageal screening page](https://www.cancer.gov/types/esophageal/screening) (screening scope; treatment text still required), [NCI esophageal treatment page](https://www.cancer.gov/types/esophageal/treatment), [NCI childhood esophageal page](https://www.cancer.gov/types/esophageal/childhood) (childhood scope only). Acceptance: substantive adult treatment effects text. Labels: adult, treatment modality, acute versus late.

### RET-030, C17-R08, ovarian effects

Question: adult ovarian treatment side effects text? Retained: childhood P-a37b69275befa3529395-31; adult epithelial and germ cell alternates are pointers. Leads (unverified): [NCI ovarian epithelial PDQ](https://www.cancer.gov/types/ovarian/patient/ovarian-epithelial-treatment-pdq), [NCI ovarian germ cell PDQ](https://www.cancer.gov/types/ovarian/patient/ovarian-germ-cell-treatment-pdq), [NCI childhood ovarian PDQ](https://www.cancer.gov/types/ovarian/patient/child-ovarian-treatment-pdq) (childhood scope only). Acceptance: substantive adult effects text. Labels: adult, treatment modality, acute versus late.

### RET-034, C19-R08, penile effects

Question: adult penile treatment side effects text? Retained: sole entry is a pointer P-f683ebd3ee16a6c0fd22-7. Leads (unverified): [NCI penile treatment page](https://www.cancer.gov/types/penile/treatment). Acceptance: substantive adult effects text. Labels: adult, treatment modality, acute versus late.

### RET-037, C21-R08, salivary effects

Question: adult salivary treatment side effects text? Retained: childhood P-668864d19eeed5a95022-12; adult alternate is a pointer. Leads (unverified): [NCI adult salivary PDQ](https://www.cancer.gov/types/head-and-neck/patient/adult/salivary-gland-treatment-pdq), [NCI childhood salivary PDQ](https://www.cancer.gov/types/head-and-neck/patient/child/salivary-gland-treatment-pdq) (childhood scope only). Acceptance: substantive adult effects text. Labels: adult, treatment modality, acute versus late.

### RET-038, C22-R08, stomach effects

Question: adult stomach treatment side effects text? Retained: sole entry childhood P-5b68297e457797534d0f-15. Leads (unverified): [NCI side effects hub](https://www.cancer.gov/about-cancer/treatment/side-effects), [NCI childhood stomach page](https://www.cancer.gov/types/stomach/childhood) (childhood scope only). Acceptance: substantive adult effects text. Labels: adult, treatment modality, acute versus late.

### RET-039, C23-R08, thyroid effects

Question: adult thyroid treatment side effects text? Retained: childhood P-2f0263d25605076d3a08-26; adult alternate is a pointer. Leads (unverified): [NCI thyroid PDQ](https://www.cancer.gov/types/thyroid/patient/thyroid-treatment-pdq), [NCI childhood thyroid PDQ](https://www.cancer.gov/types/thyroid/patient/child-thyroid-treatment-pdq) (childhood scope only). Acceptance: substantive adult effects text with subtype boundaries. Labels: adult, treatment modality, acute versus late.

### RET-041, C24-R08, uterine effects

Question: adult uterine treatment side effects text? Retained: selected and sarcoma alternate are pointers; screening effects entry refused as wrong topic. Leads (unverified): [NCI endometrial screening page](https://www.cancer.gov/types/uterine/endometrial/screening) (screening scope; treatment text still required), [NCI endometrial treatment page](https://www.cancer.gov/types/uterine/endometrial/treatment), [NCI sarcoma treatment page](https://www.cancer.gov/types/uterine/sarcoma/treatment). Acceptance: substantive adult treatment effects text. Labels: adult, treatment modality, acute versus late.

### RET-043, C25-R08, vaginal effects

Question: adult vaginal treatment side effects text? Retained: sole entry is a pointer P-dae34a8a63c551912f77-21. Leads (unverified): [NCI vaginal PDQ](https://www.cancer.gov/types/vaginal/patient/vaginal-treatment-pdq). Acceptance: substantive adult effects text. Labels: adult, treatment modality, acute versus late.

## Group G-FX-B, side effects breadth (P3b)

### SUP-003, C06-R08, Hodgkin acute effects

Question: acute Hodgkin treatment effects text? Retained: adult late effects accepted; acute scope absent. Leads (unverified): [NCI adult Hodgkin PDQ](https://www.cancer.gov/types/lymphoma/patient/adult-hodgkin-treatment-pdq), [NCI childhood Hodgkin PDQ](https://www.cancer.gov/types/lymphoma/patient/child-hodgkin-treatment-pdq) (childhood scope only). Acceptance: acute effects text for offered therapies; late effects acceptance stands. Labels: adult, acute effects, treatment modality.

### SUP-018, C20-R08, non hormone prostate effects

Question: non hormone prostate treatment effects text? Retained: hormone list plus management pair preserved. Leads (unverified): [NCI prostate PDQ](https://www.cancer.gov/types/prostate/patient/prostate-treatment-pdq), [NCI prostate hormones sheet](https://www.cancer.gov/types/prostate/prostate-hormone-therapy-fact-sheet), [NCI prostate screening PDQ](https://www.cancer.gov/types/prostate/patient/prostate-screening-pdq) (screening scope; treatment text still required). Acceptance: effects text for offered non hormone modalities. Labels: adult, modality per passage.

## Preserved workstreams outside this batch

Publication holds: C07-R05 wrong cancer text and C22-R03 source artifact stay held; clean text resolution runs as a separate future publication gate workstream with exact new text and hash review, not as extra requests and not as permission to edit now.
Pairing: C18-R05 concept plus staging system companion ship together; dangling openers never ship as complete lists.
Excluded as satisfied: SUP-001, SUP-005, SUP-006, SUP-008, SUP-017 with retained candidates, labels, and pairing conditions intact.
Conditionals: the later 125 screening, prevention, prognosis, survival, and follow up checks stay outside this batch; no 925 restart.
Gates: API label enforcement, exact use rights, provenance, dates, and technical validation remain separate launch gates. Content counts never imply readiness.

## Verification summary

Counts: 62 request records (43 core RET-001 through RET-043, 19 breadth SUP as specified), 9 groups (G-DX-CORE 2, G-TX-CORE 2, G-TX-B 9, G-DX-B 3, G-RISK-B 2, G-SUP-CORE 20, G-SUP-B 3, G-FX-CORE 19, G-FX-B 2). Each ID appears exactly once as a request record; grouping is represented separately. Proposed first batch: P1a (RET-003, RET-031, RET-004, RET-032). Facts (reviewed evidence, historical leads) are separated from proposals (groups, priorities, acceptance tests) and unknowns (current page availability, adequacy, rights), which stay unpopulated until real retrieval evidence exists.
