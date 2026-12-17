# Feel-Good Psychological Intelligence & Product Development System

A persistent knowledge base that turns four wellbeing and self-help sources into original, non-diagnostic printables, a website question bank, a rule-based recommendation engine and music pairings. Three supplementary CCI collections were also used. Version 1.1.0, 2026-12-17 (adds the gender and mental wellbeing extension in `source_books/gender_research/`).

> Scope: everyday wellbeing, self-reflection and self-care. It is not therapy, diagnosis or treatment. See `research/SCIENTIFIC_AND_ETHICAL_REVIEW.md`.

## Layout

```
feel_good_intelligence/
  CLAUDE.md                     instructions for AI sessions (Mode A research / Mode B products)
  README.md                     this file: how to maintain the knowledge base
  PROGRESS.md                   resume checklist
  source_books/                 source PDFs and extracted text (git-ignored); SOURCE_VERIFICATION.md
    gender_research/            [hand] gender & mental wellbeing extension (v1.1.0): knowledge A–J, matrix [generated xlsx],
                                men's help-seeking, women's wellbeing, Indian evidence, product verdicts, questionnaire gaps;
                                _notes/ tracked; _sources/ git-ignored
  knowledge_base/
    MASTER_PSYCHOLOGICAL_KNOWLEDGE.md   [generated] 19 domains (D19 = gender extension)
    CONCEPT_LIBRARY.md                  [generated] 97 concepts
    EXERCISE_LIBRARY.md                 [generated] 63 original exercises
    SOURCE_TRACEABILITY.md              [generated] concept → source, plus what was NOT used
    PRINTABLE_GENERATION_GUIDELINES.md  [hand] how to make a product; scorecard; claim tiers
    KNOWLEDGE_CHANGELOG.md              [hand] append-only history plus open items
  research/
    LITERATURE_ANALYSIS.md              [hand] items A–K per source and a comparison
    UNIFIED_PSYCHOLOGICAL_FRAMEWORK.md  [hand] the six-movement model
    NEEDS_FRAMEWORK.md                  [generated] 14 needs
    SCIENTIFIC_AND_ETHICAL_REVIEW.md    [hand] rules that override everything else
    _processing/                        reading notes, processing log, the brief
  assessment/
    ORIGINAL_QUESTION_BANK.xlsx         [generated] 125 questions (A–K plus optional L)
    RECOMMENDATION_SCHEMA.json          [generated] JSON Schema (question, product, config, output)
    ENGINE_CONFIG.json                  [generated] weights, thresholds, questions, products
    RECOMMENDATION_MAPPINGS.md          [generated] mapping tables and regression outputs
    EXAMPLE_RECOMMENDATIONS.md          [generated] persona outputs
    CUSTOMER_SEGMENTATION.md            [hand] 7 flexible profiles
    RECOMMENDATION_ENGINE.md            [hand] engine specification and pseudocode
    FINAL_WEBSITE_ASSESSMENT.md         [hand] the 12-question live assessment
  product_intelligence/
    PRODUCT_CATALOGUE.xlsx              [generated] 30 products, 9 music, 9 free resources
    PRODUCT_BLUEPRINTS/                 [generated] 30 blueprints plus index
    EXERCISE_TEMPLATES/                 [generated] 10 category templates
    PRODUCT_QUALITY_SCORECARD.md        [generated] 9-criterion scores
  reports/                              [hand] EXECUTIVE_SUMMARY, PROJECT_COMPLETION_REPORT (+ PDFs)
  tools/
    build.py                            renders every [generated] file
    make_pdfs.py                        renders report PDFs into reports/pdf/
    audit.py                            Stage 8 audit (files, counts, IDs, originality scan)
    kb/*.py                             the data, the engine and the self-test
```

## Everyday maintenance

Requirements: Python 3.10+, `openpyxl`, `reportlab` (for PDFs).

1. **Edit the data**, never the generated files. For example:
   - add a concept in `tools/kb/concepts.py`
   - re-score a product in `tools/kb/quality.py`
2. **Rebuild** from this folder:
   ```
   python3 -I tools/build.py
   ```
   The build refuses to run if the integrity check fails.
3. **Self-test**, from `tools/`:
   ```
   python3 -I -c "import sys; sys.path.insert(0,'.'); import runpy; runpy.run_module('kb.selftest', run_name='__main__')"
   ```
   It must print `integrity errors: none`. It also runs the website regression cases.
4. **Log the change** in `knowledge_base/KNOWLEDGE_CHANGELOG.md` using the entry format at its top. Include the previous values for any revision.
5. **Audit** with `python3 -I tools/audit.py` (it must print `PROBLEMS: none`).
6. **Rebuild the PDFs** if a report changed:
   ```
   python3 -I tools/make_pdfs.py
   ```

## Rules for changing knowledge

- **Add, don't overwrite.** A changed concept keeps its ID. Record its old value in the changelog. To retire an item, mark it `DEPRECATED` rather than deleting it.
- **Evidence and hypotheses are labelled.** Concepts carry `confidence` and `limitations`. Products carry a claim tier (1–5, Review §3). Design guesses are tier 4 or 5 until tested.
- **New source:** follow Mode A in `CLAUDE.md`. Record the licence before using anything.
- **New product:** follow `PRINTABLE_GENERATION_GUIDELINES.md`. It must pass the scorecard rule (≥ 36/45, no criterion < 3, safety ≥ 4).
- **Changing the website question set:** edit `tools/kb/website.py`, update `FINAL_WEBSITE_ASSESSMENT.md`, and keep its option labels identical to `questions.py`.
- **Changing engine weights:** record the before and after outputs of the regression cases in the changelog.

## Question tag grammar

Each option is written as `Label|tags`:

| Tag | Meaning |
|---|---|
| `Nxx:w` | Need weight |
| `Px:w` | Direct profile weight |
| `F:` | Format |
| `T:` | Minutes |
| `M:` | Music |
| `X:` | Constraint |
| `S:soft` / `S:strong` | Support routing |

Details: `assessment/RECOMMENDATION_ENGINE.md` §2.

## Copyright

The `source_books/` contents (CCI PDFs, extracted text) are copyrighted and **git-ignored**. Never commit or publish them. All files outside `source_books/` contain original analysis and wording.
