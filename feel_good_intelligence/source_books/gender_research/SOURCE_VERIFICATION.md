# Gender research: source verification record

Verified: 2026-12-17. This is a separate extension; the project's main record is `../SOURCE_VERIFICATION.md`, which is unchanged.

**Method.**
- PDFs: `pdfinfo` metadata, then `pdftotext` extraction with page markers, plus a check of each document's own citation and copyright page.
- Web pages: saved HTML converted to text.
- Journal records: Europe PMC REST metadata.
- Paywalls, bot challenges and CAPTCHAs were **not** bypassed. Where a publisher blocked automated access, an institutional or mirror copy was used only if it was a legitimate open copy (author-accepted manuscript on a university repository, or a university-hosted copy of a freely distributed guideline). Otherwise the source is recorded as abstract-only.

> **Copyright.** Downloaded files live in `_sources/` and are git-ignored. Only original analysis (this file, `_notes/` and the output documents) is committed. No source text, tables or figures are reproduced.

## Summary

| Code | Requested source | Version obtained | Full text? | Read |
|---|---|---|---|---|
| APA18 | APA Guidelines for Psychological Practice with Boys and Men (2018) | Official 36-pp PDF (university mirror; apa.org blocks automated access) | **Yes** | pp. 1–25 every page; pp. 26–36 references |
| HEN70 | WHO: Mental health, men and culture (2020) | Official WHO IRIS PDF, 72 pp | **Yes** | pp. 1–4, 9–47, 66–70 every page; front matter skimmed; references not itemised |
| BURNS25 | Gender norm conformity and men's help-seeking: scoping review (2025) | Abstract and metadata only | **No** | Abstract only |
| MS15 | Women and Mental Health in India: An Overview (2015) | Europe PMC full-text XML (PMC4539863) | **Yes** | Every section |
| BHAT19 | Women's experiences and perceptions of depression in India: meta-ethnography | Abstract and metadata only | **No** | Abstract only |
| HOW25 | Women's reproductive mental health: evidence and future directions (2025) | Author accepted manuscript, King's College London repository, 49 pp | **Yes** (accepted manuscript, not publisher typeset) | pp. 1–31 every page; references not itemised |
| WHOSD14 | WHO: Social determinants of mental health | Official WHO IRIS PDF, 54 pp | **Yes** | pp. 2–43 every page; references not itemised |
| WHOGEN | WHO: Gender and health | WHO topic page and Q&A page | **Yes** (web) | Both pages in full |
| NMHS16 | National Mental Health Survey of India 2015–16 (detailed report and summary) | Summary (Pub. 128, 62 pp); Report "Prevalence, patterns and outcomes" (Pub. 129, 198 pp); BMJ Open 2019 depression paper (10 pp) | **Yes** | Summary pp. 13–37 every page, pp. 38–59 skimmed; **Report 2 read selectively** (see below); depression paper results and limitations |

## Per-source detail

### APA18
- **Title:** APA Guidelines for Psychological Practice with Boys and Men.
- **Author:** American Psychological Association, Boys and Men Guidelines Group (final draft compiled by F. Rabinowitz, M. Englar-Carlson, R. McDermott, C. Liang and M. Kridel).
- **Year:** 2018 (approved August 2018; expires around 2028).
- **Publisher:** APA, Washington DC.
- **URL:** apa.org/about/policy/psychological-practice-boys-men-guidelines.pdf (official). Copy obtained from a university mirror because apa.org returned an Incapsula bot challenge.
- **Design:** professional practice guideline (consensus). Not a systematic review; explicitly not a clinical treatment guideline.
- **Population and context:** boys and men in the United States; cis, trans and gender-nonconforming people included.
- **Full text:** yes, 36 pp; the title page matches.
- **Licence:** may be reproduced with acknowledgement; no reprinting, translation or electronic distribution without permission. Conceptual reference only.
- **Limitations:** US-centric; consensus-based, with many recommendations drawn from theory or clinical expertise; debated on release; ageing (2018).

### HEN70
- **Citation:** Gough B, Novikova I. *Mental health, men and culture: how do sociocultural constructions of masculinities relate to men's mental health help-seeking behaviour in the WHO European Region?* Copenhagen: WHO Regional Office for Europe; 2020. Health Evidence Network synthesis report 70.
- **IDs:** ISBN 978 92 890 5513 0; ISSN 2789-9217.
- **Design:** scoping review. English and Russian sources from 2009–2019, peer-reviewed and grey literature; 41 included (23 English, 18 Russian); no quality appraisal.
- **Population and context:** men in the WHO European Region. English studies mostly from the USA, Canada, the UK, Sweden, Ireland and Australia. **No South Asian country data**, apart from one UK diaspora case study.
- **Full text:** yes, 72 pp.
- **Licence:** CC BY-NC-SA 3.0 IGO.
- **Limitations:** scoping, no appraisal; Western and Russian focus; Russian items mostly opinion pieces; associations mostly cross-sectional.

### BURNS25 (⚠ abstract only)
- **Citation:** Burns L, Olive L, Turner A, Rice S, Wrobel A, Montgomery-Farrer B, Norton B, Seidler Z, Hayley A. "The role of gender norm conformity in men's psychological help-seeking and treatment engagement: a scoping review." *J Ment Health*, online 3 June 2025.
- **IDs:** DOI 10.1080/09638237.2025.2512304; OSF protocol 10.17605/OSF.IO/DH9ZX. Licence CC BY 4.0.
- **Design:** scoping review. MEDLINE, EMBASE, PsycINFO and CINAHL; 3,652 records; 82 included; thematic synthesis.
- **Population:** men; the geographic context of the included studies is **unknown to us**.
- **Full text:** **not obtained.**
  - The publisher page (Taylor & Francis) returned 403 / bot protection.
  - The figshare supplement download returned 403.
  - The Europe PMC search API returned 503 on repeated tries.
  - Not bypassed.
- **Limitations:** we hold the abstract only. Effect sizes, study quality, countries and the included-study list are unknown. All uses are labelled *abstract-level*.
- The brief called it a "2025/2026" review; the version of record is dated 2025.

### MS15
- **Citation:** Malhotra S, Shah R. "Women and mental health in India: An overview." *Indian J Psychiatry* 2015;57(Suppl 2):S205–S211.
- **IDs:** DOI 10.4103/0019-5545.161479; PMC4539863.
- **Design:** narrative review by clinicians at PGIMER Chandigarh.
- **Population and context:** women in India (draws on community studies from Goa, Tamil Nadu and rural India).
- **Full text:** yes.
- **Licence:** CC BY-NC-SA 3.0.
- **Limitations:** narrative; some uncited or contested claims (sex differences in "brain wiring"); some figures rest on older WHO fact sheets and a press report; binary framing; predates NMHS 2015–16.

### BHAT19 (⚠ abstract only)
- **Citation:** Bhattacharya A, Camacho D, Kimberly LL, Lukens EP. "Women's Experiences and Perceptions of Depression in India: A Metaethnography." *Qual Health Res* 2019;29(1).
- **IDs:** DOI 10.1177/1049732318811702; PMID 30799765. Page range not verified.
- **Design:** meta-ethnography of 13 qualitative studies (1987–2017), from a feminist standpoint.
- **Population and context:** women in India.
- **Full text:** **not obtained.** Subscription article (Europe PMC open access = N); no repository copy found; not bypassed.
- **Limitations:** abstract only. The included studies, regions and themes are not known in detail. It is qualitative, so it supports transferability, not prevalence.

### HOW25
- **Citation:** Howard LM, Wilson CA, Reilly T, Moss KM, Mishra GD, Coupland-Smith E, Riecher-Rössler A, Seedat S, Smith S, Steinberg JR, van Ditzhuijzen J, Oram S. "Women's reproductive mental health: currently available evidence and future directions for research, clinical practice and health policy." *World Psychiatry* 2025;24(2):196–215. DOI 10.1002/wps.21305.
- **Design:** narrative expert review (Forum paper).
- **Population:** women and people assigned female (the authors use "women" and "females" synonymously and acknowledge the limitation). Evidence is predominantly from high-income countries.
- **Full text:** the **author accepted manuscript** (King's Research Portal), not the publisher version; wording may differ. The Wiley and PMC copies were bot-challenged and not bypassed.
- **Licence:** repository terms allow private study only; no redistribution or commercial use.
- **Scope gap:** **pregnancy and postpartum are excluded** by design.
- **Limitations:** narrative; clinical focus; HIC-centric; limited LGBTQ+ evidence.

### WHOSD14
- **Citation:** World Health Organization and Calouste Gulbenkian Foundation. *Social determinants of mental health.* Geneva: WHO; 2014. ISBN 978 92 4 150680 9. IRIS 10665/112828.
- **Authors:** UCL Institute of Health Equity (Allen, Balfour, Bell, Marmot) with WHO staff.
- **Design:** thematic policy evidence review with case studies.
- **Population:** global, with high-income countries dominating the data. Includes one Indian programme example (CRHP, Maharashtra) and an Indian microfinance study (Kolkata).
- **Full text:** yes, 54 pp.
- **Licence:** WHO copyright (2014 terms).
- **Limitations:** 2014; narrative; binary sex only.

### WHOGEN
- **Sources:** WHO *Gender and health* topic page and *Gender and health* Q&A (who.int), accessed 17 December 2026.
- **Design:** normative and definitional web content.
- **Full text:** yes.
- **Licence:** WHO website terms.
- **Limitations:** summary statements, not evidence syntheses.
- **Not obtained:** WHO SEARO India gender factsheet.

### NMHS16
- **Citation:** Gururaj G, Varghese M, Benegal V, Rao GN, Pathak K, Singh LK et al. *National Mental Health Survey of India, 2015–16: Summary* (NIMHANS Publication No. 128) and *Prevalence, Patterns and Outcomes* (NIMHANS Publication No. 129). Bengaluru: NIMHANS; 2016. indianmhs.nimhans.ac.in.
- **Companion paper:** Arvind BA, Gururaj G, Loganathan S et al. *BMJ Open* 2019;9:e027250 (CC BY-NC).
- **Design:** nationally representative multi-stage stratified cluster survey. 12 states; 34,802 adults; MINI 6.0 diagnostic interviews by trained field staff; plus FGDs and KIIs.
- **Population:** adults aged 18+ in India; adolescents aged 13–17 in 4 states.
- **Full text:** yes.
- **Read status:**
  - **Report 2 was read selectively**: the executive summary, gender-related methods, the qualitative enquiry areas, the disorder-by-gender sections 19.3–19.4 and 19.9, and the treatment-gap barriers. **Most of its 198 pages are unread.**
  - Report 1 (systems), the state reports and the design paper were not obtained.
- **Limitations:**
  - Structured-diagnosis thresholds; alcohol under-reporting.
  - Excludes homeless and institutionalised people and cities of over 10 million.
  - Only 12 of 36 states/UTs.
  - Third-gender results not reported in the parts read.
  - Data from 2015–16; may be superseded by NMHS-2.

## What remains unavailable or incomplete
1. BURNS25 full text and supplement.
2. BHAT19 full text.
3. NMHS Report 2: unread sections; Report 1 and the state reports.
4. HOW25 publisher version (the accepted manuscript was used instead).
5. WHO SEARO India gender factsheet.
6. No source in this set provides Indian evidence on **men's** help-seeking norms, or on **gender-diverse Indians'** mental health. This is a genuine evidence gap, recorded in every output.
