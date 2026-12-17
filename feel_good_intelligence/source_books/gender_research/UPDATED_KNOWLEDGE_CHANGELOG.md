# Updated knowledge changelog: gender extension

This file lists, in one place, what the gender and mental wellbeing extension added to or changed in the wider knowledge base. The authoritative, append-only record is `knowledge_base/KNOWLEDGE_CHANGELOG.md`, entry **[1.1.0] 2026-12-17**, with open items O10–O17. Add a line here whenever later work touches the gender extension.

## 2026-12-17: v1.1.0 (initial extension)

### New files (this directory)

| File | Type | Purpose |
|---|---|---|
| `SOURCE_VERIFICATION.md` | hand | Citation, design, population, licence, read status and limitations for all 9 sources, plus an "unavailable or incomplete" list |
| `_notes/NOTES_*.md` (9) | hand | Own-words reading notes with page refs. BURNS25 and BHAT19 are marked ABSTRACT ONLY. |
| `GENDER_MENTAL_HEALTH_KNOWLEDGE.md` | hand | Findings A–J and conclusions K |
| `GENDER_COMPARISON_MATRIX.xlsx` | generated (`tools/kb/gender.py`) | 20 domains × 11 columns. Universal domains are marked UNIVERSAL. |
| `MEN_HELP_SEEKING_RESEARCH.md` | hand | Help-seeking synthesis. Western evidence is flagged and no Indian evidence is claimed. |
| `WOMEN_MENTAL_WELLBEING_RESEARCH.md` | hand | Prevalence, circumstances, caregiving, violence and reproductive life course, with sex-linked and gender-linked findings kept apart |
| `INDIAN_GENDER_MENTAL_HEALTH_EVIDENCE.md` | hand | NMHS16 sex profile, treatment gaps, MS15 and BHAT19, and the gaps in the evidence |
| `PRODUCT_ADAPTATION_RECOMMENDATIONS.md` | hand | Verdicts for all 30 products (30 universal, 0 gendered editions), cross-catalogue modules and rejected adaptations |
| `QUESTIONNAIRE_GAP_ANALYSIS.md` | hand | Coverage review, the optional category L module, and rejected questions |
| `UPDATED_KNOWLEDGE_CHANGELOG.md` | hand | This file |
| `_sources/` | **git-ignored** | Downloaded source files and extracted text. Copyright; never commit. |

### Changes elsewhere

| Where | Change | Before → after |
|---|---|---|
| `tools/kb/concepts.py`, `domains.py` | Domain D19 plus CON-GN-01 to CON-GN-10 | 18 → 19 domains; 87 → 97 concepts |
| `knowledge_base/CONCEPT_LIBRARY.md`, `MASTER_PSYCHOLOGICAL_KNOWLEDGE.md` (generated) | D19 section; source-base bullet | — |
| `knowledge_base/SOURCE_TRACEABILITY.md` (generated) | 9 "[Gender ext.]" source sections and a licence note | 11 → 20 source groups |
| `tools/kb/questions.py` | Category L, Q-L01 to Q-L05, all Optional | 120 → 125 questions. Essential stays at 37, and the website set is unchanged. |
| `tools/kb/engine.py` | Pass-through `style_preferences` and `content_modules` | Picks unchanged (self-test enforced) |
| `tools/kb/selftest.py` | `gender_extension_checks` | 5 new invariants |
| `tools/kb/products.py` | PRD-SC-05 safety revision (p11, limits, concepts) | See the main changelog for the previous values |
| `knowledge_base/PRINTABLE_GENERATION_GUIDELINES.md` | R12–R14 and §7.1 | v1.0 → v1.1 |
| `assessment/RECOMMENDATION_ENGINE.md` | Tags, output contract, pseudocode, tests | v1.1 → v1.2 |
| `assessment/RECOMMENDATION_SCHEMA.json` (generated) | Answer ID pattern; two response fields | A–K → A–L |
| `tools/build.py` | Gender source codes, matrix step, version | 1.0.0 → 1.1.0 |
| `tools/audit.py` | Originality scan covers gender sources and documents | 56 → 68 source texts |
| `CLAUDE.md`, `README.md`, `PROGRESS.md` | Gender-extension instructions and counts | — |

### Not done, and why (see the main changelog O10–O17)

- **Full texts not obtained:** BURNS25 and BHAT19. They were not freely accessible, and paywalls were not bypassed.
- **Partial coverage:** NMHS Report 1 and the state reports were not obtained, and Report 2 was read selectively.
- **Missing evidence:** there is no Indian evidence here on men's gender norms or on gender-diverse people.
- **Not yet written:** the life-event inserts and Hindi editions. Clinical review is pending.
