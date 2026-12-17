# Knowledge Changelog

Append-only record of every change to the knowledge base, its data (`tools/kb/*.py`), the engine and the generated outputs. **Never delete or rewrite past entries.** To correct an entry, add a new one that references it.

**Entry format**
```
## [version] YYYY-MM-DD: short title
- Type: ADD | REVISE | DEPRECATE | FIX | REVIEW | SOURCE
- Mode: A (research) | B (product creation) | Maintenance
- What changed: … (IDs)
- Why: … (evidence or decision)
- Evidence status: tier 1–5 / hypothesis
- Previous value (for REVISE/DEPRECATE): …
- Checked against (originality): …
- Rebuilt: yes/no · Self-test: pass/fail
```

**Versioning**
- **MAJOR:** a new source family, or the framework changes.
- **MINOR:** new concepts, exercises, products or questions.
- **PATCH:** wording fixes, re-scores, engine tuning.

Data IDs are permanent. A removed item is marked `DEPRECATED` in its data entry and keeps its ID, which is never reused.

---

## [1.0.0] 2026-12-16: Initial knowledge base

### SOURCE: sources verified and read
- Type: SOURCE · Mode: A
- What changed: `source_books/SOURCE_VERIFICATION.md`, `research/_processing/PROCESSING_LOG.md`, `NOTES_*.md`.
- Sources analysed:
  - WMW (10 modules, 93 pp)
  - BSC (7 modules, 75 pp)
  - WHO26 (full pasted text; figures not available)
  - ISE (9 modules, 100 pp; supplementary)
  - ANX 01–20 (25 pp; supplementary)
  - GADI 01–06 and GADW 01–04 (10 pp; supplementary)
- **Not supplied:**
  - DWM 2020 illustrated book. Analysed only through WHO26 Ch.6.
  - SbS Web Annex.
  - The WHO26 PDF file itself (text only).
- Title corrections:
  - The brief's "What? Me Worry?" is *What? Me Worry!?! Mastering Your Worries* (2015).
  - The brief's "Self-Compassion" is *Building Self-Compassion: From Self-Criticism to Self-Kindness* (2017).
  - The BSC M7 PDF metadata shows another module's title (template artefact; the content was verified).

### ADD: knowledge base v1.0
- Type: ADD · Mode: A
- 18 domains (D01–D18), 87 concepts, 63 original exercises in 10 categories, 14 needs, 7 profiles.
- Evidence status: per concept (`confidence`: 32 High, 52 Moderate, 3 Emerging).
- EXT concepts are flagged for verification.
- Checked against (originality): all CCI modules and sheets, and the WHO26 annex scripts (no wording, layouts, diagrams, names or lists reused).

### ADD: question bank, products, engine
- Type: ADD · Mode: B
- 120 original questions (A10 B12 C12 D12 E11 F11 G11 H11 I10 J10 K10; 37 Essential).
- 30 product blueprints (6 collections × 5), 9 music experiences (to be composed), 9 free resources.
- Rule-based engine with schema and configuration export.
- Rebuilt: yes · Self-test: pass.

### FIX: engine tuning during build-out
- Type: FIX · Mode: Maintenance
- Need gate added (NEED_GATE 0.10). Previously, products with no matching need could rank on format alone.
- Profile display gap raised to 0.50, and direct P-tag weight raised to 0.25, so secondary profiles can show.
- Normalisation moved to answered questions only, so short quizzes can pass the gate.
- Explanation text corrected ("about Under 1 min" → "Time needed: under 1 min").
- Q-K01 "Visual or creative pages" gained the P5 tag.

### REVISE: three products moved from REVISE to PASS (v1.1 blueprints)
- Type: REVISE · Mode: B
- **PRD-MC-03 Thought Examination Worksheets:**
  - Added a quick route (2 sheets, about 5 minutes), a filled example and tick-box habit names.
  - Previous score: 35/45 (ease 3, accessibility 3). New: 37/45 (ease 4, accessibility 4).
- **PRD-EA-02 Mood Reflection Journal:**
  - Added a quick-entry tick-box strip on every reflection, a quick-entry explainer page and a filled example spread.
  - Reflections reduced from 12 to 11 to keep 30 pages.
  - Previous score: 34/45. New: 36/45.
- **PRD-SC-03 Self-Critical Thinking Reflection:**
  - Added a quick route (2 pages, about 6 minutes), tick-box options and a filled Two Voices example.
  - Previous score: 35/45. New: 37/45.
- Why: the scorecard pass rule (≥ 36, no criterion < 3, safety ≥ 4). Ease and accessibility were the weak criteria.
- Evidence status: re-scores are internal judgements on the specification; re-score after visual design.
- Clinical review is still required for MC-03 and SC-03.

### ADD: claim tiers normalised
- Type: ADD · Mode: Maintenance
- `claim_tier()` maps each product's claim label to the 5-tier scale (Review §3).
- Every product display reads "Tier N … the product itself is untested".
- ENGINE_CONFIG now carries `claim_tier` (integer) and `claim_label`.
- Distribution: tier 2 ×7, tier 3 ×18, tier 4 ×5.

### REVISE: engine rules (v1.1)
- Type: REVISE · Mode: Maintenance
- **NEED_FLOOR = 3** (normalisation denominator floor).
  - Previously, a single weight-1 answer counted as a full-strength need when it was the only signal for that need.
  - Previous: `need = raw / max`.
- **Low-energy and low-time penalty:** now applies when product minutes > max(budget, 5). Previously it applied only above 10 minutes.
- **Soft support:** clinical-review products are capped at cons_s 0.5.
- **No-writing:** mixed formats that include a journal are capped at cons_s 0.4.
- **Strong support:** music is offered only if the person chose a music style.
- **Explanations:** rewritten to "You answered "…" [to "question"], so this focuses on …", with human-readable formats.
- Why: found while testing the 12-question website set. A low-energy, soft-support person was offered an 8–12-minute, clinically flagged worksheet, and N05 was over-weighted from one light signal.
- Before → after for the "Tired parent" case: PRD-SC-03 → PRD-SR-02 (after the low-energy fix) → PRD-SR-05 (after the no-writing fix).
- Rebuilt: yes · Self-test: pass.

### ADD: website assessment
- Type: ADD · Mode: B
- `tools/kb/website.py`: FINAL_SET (12 questions), FOLLOW_UPS (7 × 2) and 4 regression CASES checked by `kb.selftest`.
- Generated appendix: `assessment/RECOMMENDATION_MAPPINGS.md`.
- Hand-written docs: `assessment/FINAL_WEBSITE_ASSESSMENT.md`, `RECOMMENDATION_ENGINE.md`, `CUSTOMER_SEGMENTATION.md`.

### REVIEW: internal scientific and ethical review v1.0
- Type: REVIEW
- `research/SCIENTIFIC_AND_ETHICAL_REVIEW.md` completed.
- **Pending external sign-offs:**
  - clinical psychologist (5 products, Q-B12, support panel)
  - legal and IP
  - privacy and DPIA
  - support-number verification

## [1.1.0] 2026-12-17: Gender and mental wellbeing research extension

### SOURCE: nine gender sources verified and read
- Type: SOURCE · Mode: A
- **What changed:** a new directory, `source_books/gender_research/`. Existing research was not overwritten.
- **Verification and notes:** `SOURCE_VERIFICATION.md`, with own-words notes in `_notes/NOTES_<CODE>.md`.
- **Separate source codes:** APA18, HEN70, BURNS25, MS15, BHAT19, HOW25, WHOSD14, WHOGEN, NMHS16.
- **Read status:**
  - APA18 pp. 1–25 (pp. 26–36 are references)
  - HEN70 main text and annexes as listed in its notes
  - MS15 full text
  - HOW25 pp. 1–31 (author/repository version; pregnancy and postpartum excluded by the paper's design)
  - WHOSD14 pp. 2–43
  - WHOGEN both pages in full
  - NMHS16 summary pp. 13–37 read and pp. 38–59 skimmed; Report 2 read selectively; Report 1 and the state reports not obtained
  - **BURNS25 and BHAT19: abstract only.** No free full text was found and no paywall was bypassed. Both are used for direction only.
- **Downloads:** the downloaded files and extracted text sit in `source_books/gender_research/_sources/`, which is git-ignored. They are not committed.
- **Evidence status:** per finding, using strength labels S/M/L/A (`GENDER_MENTAL_HEALTH_KNOWLEDGE.md` §0). Mapping to Review §3: S and M findings are tier-2/3 evidence about populations. **Every product implication is a tier 4–5 hypothesis.**

### ADD: gender research outputs (hand-written unless marked generated)
- Type: ADD · Mode: A
- Files in `source_books/gender_research/`:
  - `GENDER_MENTAL_HEALTH_KNOWLEDGE.md`: sections A–J, with source, population, strength, limitations and relevance for every finding; K, conclusions
  - `GENDER_COMPARISON_MATRIX.xlsx`: generated from the new `tools/kb/gender.py`; 20 domains in the 11 specified columns
  - `MEN_HELP_SEEKING_RESEARCH.md`
  - `WOMEN_MENTAL_WELLBEING_RESEARCH.md`
  - `INDIAN_GENDER_MENTAL_HEALTH_EVIDENCE.md`
  - `PRODUCT_ADAPTATION_RECOMMENDATIONS.md`
  - `QUESTIONNAIRE_GAP_ANALYSIS.md`
  - `UPDATED_KNOWLEDGE_CHANGELOG.md`
- **Headline:**
  - The core of the knowledge base is universal: no evidence was found that its mechanisms or effective approaches differ by gender.
  - No source shows that gender-specific self-help improves outcomes.
  - All 30 products are judged **universal**. No separate men's or women's edition is justified.
  - Differences in exposure, expression and engagement are handled by user-chosen styles and optional circumstance modules, never by inference from gender.

### ADD: domain D19 and concepts CON-GN-01 to CON-GN-10
- Type: ADD · Mode: A
- **Data:** `tools/kb/concepts.py` holds the domain "Gender, context and inclusive design" and its concepts. `tools/kb/domains.py` holds the D19 text.
- **Concepts:** sex vs gender; prevalence vs help-seeking vs expression; norms rather than sex; body and behaviour cues; circumstances rather than deficits; proportionate universalism; life transitions; role strain; connection routes; inclusive by default.
- **Confidence:** 3 High, 6 Moderate, 1 Emerging.
- **Attribution:** gender source codes only, kept separate from the core sources.
- **Previous values:** 18 domains, 87 concepts (32 High, 52 Moderate, 3 Emerging). **Now:** 19 domains, 97 concepts (35 High, 58 Moderate, 4 Emerging).

### ADD: question category L, "Context and style (optional)"
- Type: ADD · Mode: B
- **New questions:** Q-L01 wording style, Q-L02 connection style, Q-L03 life events, Q-L04 role expectations, Q-L05 language. All are Optional.
- **Previous value:** 120 questions (A–K). **Now:** 125.
- **Unchanged:** Essential stays at 37, and the website set (`FINAL_SET`) is unchanged.
- **Deliberately not added:** no gender question, no violence screening, no cycle or alcohol question (`QUESTIONNAIRE_GAP_ANALYSIS.md` §4).

### REVISE: engine v1.2 (pass-through style and modules)
- Type: REVISE · Mode: Maintenance
- **Engine:** `engine.recommend()` collects the new tags `W:`, `C:`, `LG:` and `L:` into two new output fields, `style_preferences` and `content_modules`. Need scoring and product scoring are unchanged.
- **Schema:** the request ID pattern changes from `^Q-[A-K][0-9]{2}$` to `^Q-[A-L][0-9]{2}$`, and the response schema documents the new fields.
- **Docs:** `assessment/RECOMMENDATION_ENGINE.md` moves from v1.1 to v1.2 (tags, output contract, pseudocode, testing).
- **Previous outputs:** all website cases and personas give the same products and support levels as before. This is enforced by the self-test.

### ADD: self-test invariants
- Type: ADD · Mode: Maintenance
- `selftest.gender_extension_checks` checks that:
  - only known tag kinds are used (previously, unknown kinds were silently ignored)
  - no question or option anywhere uses gendered wording
  - category L is Optional and outside the website set
  - all 64 Q-L01 × L02 × L05 answer combinations leave needs, support level and picks unchanged, for every persona and case
  - pass-through output is correct
- A mutation test confirmed that each check fails when its rule is broken.

### REVISE: PRD-SC-05 Personal Boundaries Reflection
- Type: REVISE · Mode: B
- **Page 11:**
  - Previous: "p11 Review".
  - Now: "p11 Review, plus 'When a boundary isn't safe or possible right now' (self-care options and signposting only; no disclosure prompts)".
- **Limits:** a sentence on family and joint-family contexts was appended. The workbook never advises confronting or complying with family.
- **Concepts:** CON-GN-05 and CON-GN-08 added.
- **Why:** findings E3, I3 and H5.
- **Unchanged:** page count (12) and scorecard row.

### REVISE: generation guidelines and build
- Type: REVISE · Mode: Maintenance
- **`PRINTABLE_GENERATION_GUIDELINES.md`:** v1.0 → v1.1. New rejection rules R12–R14 (gender stereotyping and inference; blaming circumstances; prevalence fear copy and Western-to-India generalisation), §7.1 Gender sensitivity, and "For Men / For Women" editions added to the not-allowed variants.
- **`tools/build.py`:** version 1.0.0 → 1.1.0. The nine gender codes are added to `source_doc` and `SOURCE_NAMES` (marked "[Gender ext.]") and to the traceability order. Also added: a licence note, a gender-extension bullet in the master knowledge file, and the `build_gender_matrix()` step. The question-bank tag key now lists W/C/LG/L.
- **`tools/audit.py`:** the originality scan now also reads `gender_research/_sources/txt` and scans the hand-written gender documents.
  - Before the fix there were 9 prose 8-word overlaps, in the notes and the synthesis documents. They were rewritten in my own words.
  - The remaining overlaps are bibliographic only: titles, author lists, institution and licence names.
- **`CLAUDE.md`:** new gender-extension section, privacy line clarified, and the R1–R14 reference updated.
- **`.gitignore`:** `source_books/gender_research/` is tracked, except `_sources/`.
- **Checks:** rebuilt yes · self-test pass · audit `PROBLEMS: none`.

### Open items added by this extension
See O10–O17 below.

---

## Open items (carry forward; close each with a new entry)

| # | Item | Owner | Opened |
|---|---|---|---|
| O1 | Obtain the DWM 2020 illustrated book. Re-verify CON-AF-01, CON-VM-01/02, CON-ER-04 and CON-ST-04 against it. | Research | 2026-12-16 |
| O2 | Obtain the SbS Web Annex and the WHO26 PDF (figures) | Research | 2026-12-16 |
| O3 | Verify the EXT references (Neff, Hayes, Pennebaker, Scullin 2018, Lally 2010, Gollwitzer, Sonnentag, best-possible-self studies, WHO 2020 activity guidelines) | Research | 2026-12-16 |
| O4 | Clinical psychologist review: PRD-MC-02, MC-03, SC-01, SC-03, SC-05; Q-B12; support panel | Clinical | 2026-12-16 |
| O5 | Add 2–3 visual-first P5 Creative Explorer products | Product | 2026-12-16 |
| O6 | Compose MUS-01 to MUS-09 (original), then re-check music tags | Audio | 2026-12-16 |
| O7 | Usability tests and beta validation of profiles (CUSTOMER_SEGMENTATION §5) | Research | 2026-12-16 |
| O8 | Re-score readability after visual design, for all 30 products | Design | 2026-12-16 |
| O9 | Request WHO permission if any WHO material is to be adapted commercially | Legal | 2026-12-16 |
| O10 | Obtain full text of BURNS25 and BHAT19 (legitimate access only); re-weight findings C1, D4, B5, I3 | Research | 2026-12-17 |
| O11 | Obtain NMHS Report 1 and the state reports; look for treatment-gap and suicidality sex splits and third-gender figures | Research | 2026-12-17 |
| O12 | Find Indian evidence on men's gender norms and help-seeking, and on gender-diverse Indians' mental health (evidence gap I6) | Research | 2026-12-17 |
| O13 | Obtain the publisher version of HOW25 and a dedicated perinatal source before building any perinatal content | Research | 2026-12-17 |
| O14 | Verify helpline numbers (Tele-MANAS 14416, Women Helpline 181, emergency 112, alcohol and LGBTQIA+-affirming services) before publication | Legal/Safety | 2026-12-17 |
| O15 | Write and clinically review the life-event inserts (new parent, loss/separation, body/health) and the SC-05 revision | Clinical | 2026-12-17 |
| O16 | User-test the category L wording; produce Hindi editions if Q-L05 demand warrants | Research/Product | 2026-12-17 |
| O17 | If any gender-targeted marketing is tried, run it as a labelled, evaluated experiment on the same universal product | Marketing | 2026-12-17 |
