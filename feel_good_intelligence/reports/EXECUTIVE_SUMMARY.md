# Executive Summary: Feel-Good Psychological Intelligence System v1.0

**Date:** 2026-12-16 · **Audience:** brand leadership, product, marketing, clinical advisers

## What was built

A reusable **knowledge base and product-development system** for an everyday-wellbeing brand. It is grounded in four named sources:
- CCI *What? Me Worry!?!*
- CCI *Building Self-Compassion*
- WHO *Psychological self-help interventions* (2026), which includes Step-by-Step and a summary of *Doing What Matters*
- WHO *Doing What Matters* (2020). This book was **not supplied**, so its content is used only through the 2026 manual's summary.

Three supplementary CCI collections were also analysed: *Improving Self-Esteem* and the anxiety and generalised-anxiety information sheets.

| Asset | Count | Where |
|---|---|---|
| Psychological domains | 18 | `knowledge_base/MASTER_PSYCHOLOGICAL_KNOWLEDGE.md` |
| Concepts (each traced to sources) | 87 | `knowledge_base/CONCEPT_LIBRARY.md` |
| Original exercises | 63 in 10 categories | `knowledge_base/EXERCISE_LIBRARY.md` |
| Everyday needs / interest profiles | 14 / 7 | `research/NEEDS_FRAMEWORK.md`, `assessment/CUSTOMER_SEGMENTATION.md` |
| Original questions | 120 (37 essential) | `assessment/ORIGINAL_QUESTION_BANK.xlsx` |
| Live website assessment | 12 questions (~2–3 min) | `assessment/FINAL_WEBSITE_ASSESSMENT.md` |
| Product blueprints | 30 across 6 collections | `product_intelligence/PRODUCT_BLUEPRINTS/` |
| Music experiences / free resources | 9 / 9 | `product_intelligence/PRODUCT_CATALOGUE.xlsx` |
| Recommendation engine | Rule-based, tested | `assessment/RECOMMENDATION_ENGINE.md`, `tools/kb/engine.py` |

**Collections:** Mental Clarity · Emotional Awareness · Stress and Relaxation · Self-Compassion · Personal Growth · Rest and Sleep.

## How it works

1. A visitor answers 12 friendly questions about:
   - their focus for the month
   - time, energy and stress
   - relaxing and self-talk
   - values
   - writing, format and sound preferences
2. The engine suggests **up to 3 products, 1 free resource and 1 soundtrack**, each with a plain reason ("You answered … so this focuses on …").
3. **Support information is always visible.** If someone says they are finding it hard to cope, support appears first and only gentle products are offered.
4. Every product follows one original model: **Notice → Understand → Steady → Choose → Do a little → Look back kindly**.

## Quality and safety position

- **Non-diagnostic by design:**
  - no clinical scales, diagnostic criteria or scores about people
  - profiles are flexible interest labels, not types
- **Original:** no source text, worksheets, diagrams, names or layouts are reused. Paraphrasing alone was not treated as sufficient.
- **Honest claims:** each product's technique carries a claim tier. Every product is labelled untested as a product. Banned claims include "treats", "clinically proven" and "reduces symptoms".
- **Internal scorecard:**
  - all 30 blueprints pass (range 36–44 out of 45, mean 39.0)
  - 3 products were revised from REVISE to PASS by adding quick routes and tick-box options
- **Five products adapt therapy techniques** and need a **clinical psychologist review before launch**: PRD-MC-02, MC-03, SC-01, SC-03, SC-05.

## Decisions needed

1. **Commission external reviews before launch:**
   - clinical psychologist (5 products, the support question and the support panel)
   - legal and IP review
   - privacy and DPIA
   - verification of support numbers in each market
2. **Licensing:** CCI material is copyright. WHO material is non-commercial (CC BY-NC-SA). Seek WHO permission if any WHO material is to be adapted directly.
3. **Supply the missing sources:** the *Doing What Matters* 2020 book and the SbS Web Annex.
4. **Fund validation:** usability tests and a consented beta to test the profiles and engine weights. Until then, no outcome or "most customers" claims.
5. **Catalogue gap:** add 2–3 visual-first products for creative customers.
6. **Music:** compose the 9 original tracks.

## Recommended launch set

A low-risk first wave of products with no clinical-review flag and high scores:

| Product | Score |
|---|---|
| PRD-MC-05 Mental Clutter Reset | 43 |
| PRD-SR-03 Grounding Activity Cards | 44 |
| PRD-SC-04 Kindness-to-Self Cards | 42 |
| PRD-EA-01 Daily Emotional Check-in | 42 |
| PRD-PG-04 Habit Reflection Tracker | 43 |
| PRD-RS-01 Nightly Reflection Journal | 40 |

Launch them alongside the 9 free resources. Add the clinical-review products once they are signed off.
