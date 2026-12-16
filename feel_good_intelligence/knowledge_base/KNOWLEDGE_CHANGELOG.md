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
