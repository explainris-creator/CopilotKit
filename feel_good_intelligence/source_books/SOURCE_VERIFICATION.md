# Source verification record (Stage 1)
Verified: 2026-12-16. Method: `pdfinfo` metadata, `pdftotext -layout` extraction, per-page character counts (pages under 300 characters were flagged and checked by eye), reading of each document's own citation and copyright page.

> **Copyright notice.** Only this file and `README.md` in this folder may be committed. The PDFs and the `_extracted/` and `_plain/` text are third-party copyright and are excluded by `.gitignore`. Never publish them.

## Requested vs supplied

| # | Requested source (brief) | What was actually supplied | Discrepancy |
|---|---|---|---|
| 1 | WHO, *Doing What Matters in Times of Stress* | **Not supplied as a standalone book.** DWM is described only in Chapter 6 (pp. 72–93) of source 4. | The 2020 illustrated guide was not read. DWM knowledge in this project comes only from WHO's 2026 summary of it. |
| 2 | CCI, *What? Me Worry?* workbook | CCI, *What? Me Worry!?! Mastering Your Worries*. Saulsman L, Nathan P, Lim L, Correia H, Anderson R, Campbell B. Perth: Centre for Clinical Interventions, 2015. ISBN 0-9751985-9-9. 10 modules, 93 pp. | The title punctuation differs ("!?!"). The PDF metadata dates are 2018 (re-issue); the citation inside says 2015. |
| 3 | CCI, *Self-Compassion* workbook | CCI, *Building Self-Compassion: From Self-Criticism to Self-Kindness*. Saulsman L, Campbell B, Sng A. CCI, 2017. ISBN 9780987547903. 7 modules, 75 pp. | The full title differs. Module 7's PDF title metadata reads "Facing Your Feelings – Module 1" (a template artefact); the content was checked and is "Self-Compassionate Living". |
| 4 | WHO, *Psychological Self-Help Interventions (2026)* | WHO, *Psychological self-help interventions: delivering self-help for individuals, featuring Step-by-Step and Doing What Matters in Times of Stress*. Generic field-trial version 1.0, 2026. Series on Low-Intensity Psychological Interventions – 7. ISBN 978-92-4-012078-5 (electronic). CC BY-NC-SA 3.0 IGO. Front matter + 140 pp. | Supplied as **pasted extracted text**, not a PDF file, so figures and layout could not be checked. It is a field-trial version. The SbS **Web Annex** it refers to was not supplied. |

## Additional sources supplied (not requested; treated as supplementary)

| Source | Identity | Pages | Notes |
|---|---|---|---|
| S1 | CCI, *Improving Self-Esteem*. Lim L, Saulsman L, Nathan P. CCI, 2005. ISBN 0-9757995-0-9 | 9 modules, 100 pp | Fennell-style CBT. Clinical depth; much of it is out of consumer scope. |
| S2 | CCI, Anxiety Information Sheets 01–20 | 25 pp | Created 2003–2025 (metadata). Sheet 15's title metadata reads "Vicious Cycle of Depression"; the content is "CBT for Anxiety". Sheet 16 has an empty title field. |
| S3 | CCI, Generalised Anxiety Information Sheets 01–06 | 6 pp | 2007 |
| S4 | CCI, Generalised Anxiety Worksheets 01–04 | 4 pp | 2007 |

## Readability and completeness
- All 56 PDFs have an embedded text layer. **No OCR was needed.**
- Only one page had little text: *What? Me Worry!?!* M6 p4 (196 characters). It is an evidence-grid worksheet with blank columns, and no content is missing.
- Total PDF pages read: **303** (93 + 75 + 100 + 25 + 6 + 4), plus the WHO text (about 307 KB).
- Every module and sheet was read in full. Notes for each module are in `research/_processing/NOTES_*.md`.

## Licences
- **CCI materials:** © Centre for Clinical Interventions, Government of Western Australia. Each document carries an "information purposes only" disclaimer and a copyright statement. Commercial reuse or adaptation **is not permitted without written permission**. In this project they are a **conceptual reference only**: no text, worksheets, layouts, diagrams, lists, mnemonics or examples are reused.
- **WHO 2026:** CC BY-NC-SA 3.0 IGO. Non-commercial use only, with attribution and share-alike. **Commercial adaptation requires WHO permission.** Facts, findings and general principles may be cited with attribution; scripts and text may not be copied into paid products.
- Paraphrase is **not** treated as making commercial reuse permissible. Brand products are built from general, widely published psychological principles, expressed in original wording and original exercise designs (see `knowledge_base/SOURCE_TRACEABILITY.md`).
