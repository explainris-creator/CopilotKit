# Feel-Good Intelligence: instructions for future sessions

This folder is a reusable psychological knowledge base for an everyday-wellbeing brand. It holds printables, a question bank, a recommendation engine and music pairings. Everything in it is non-diagnostic and non-clinical.

## Start of every session

1. Read `knowledge_base/MASTER_PSYCHOLOGICAL_KNOWLEDGE.md` first.
2. Then read `PROGRESS.md` and the "Open items" table at the end of `knowledge_base/KNOWLEDGE_CHANGELOG.md`.
3. Consult these when the task touches them:
   - `knowledge_base/CONCEPT_LIBRARY.md`: concepts (CON-…)
   - `knowledge_base/EXERCISE_LIBRARY.md`: exercises (EX-…)
   - `knowledge_base/SOURCE_TRACEABILITY.md`: which source supports which idea, and what was deliberately not used
4. `research/SCIENTIFIC_AND_ETHICAL_REVIEW.md` overrides every other document. Read it before writing customer-facing words.

## Source of truth: data, then build

- Most knowledge files are **generated**. Edit the data in `tools/kb/*.py`, then rebuild from this folder:
  ```
  python3 -I tools/build.py
  ```
  A file whose first line is a `GENERATED` comment is never edited by hand.
- Self-test, run from `tools/`. It must report `integrity errors: none` before you call work done:
  ```
  python3 -I -c "import sys; sys.path.insert(0,'.'); import runpy; runpy.run_module('kb.selftest', run_name='__main__')"
  ```
- Hand-written documents are listed in `README.md`.

| File | Contents |
|---|---|
| `concepts.py` | Domains and concepts |
| `exercises.py` | Exercises |
| `questions.py` | Question bank (`Label\|tags` grammar) |
| `products.py` | Products, music, free resources, claim tiers |
| `engine.py` | The recommendation engine |
| `website.py` | The 12-question live set and its regression cases |
| `domains.py` | Domain and need text |
| `quality.py` | Scorecard |

## Mode A: research (new or updated source material)

1. **Verify the source.** Check its title, edition, page count, licence and missing parts, and record them in `source_books/SOURCE_VERIFICATION.md`. Report anything unavailable or incomplete as such.
2. **Read every page.** Keep notes in your own words in `research/_processing/NOTES_<CODE>.md`, with module and page refs. The work is done only when every page is marked read or reported as missing.
3. **Extract items A–K into `research/LITERATURE_ANALYSIS.md`:**
   - A: concepts
   - B: cognitive processes
   - C: emotional processes
   - D: behaviours
   - E: coping
   - F: skills
   - G: reflection
   - H: behaviour change
   - I: exercises and rationale
   - J: outcomes
   - K: limitations and safety
4. **Compare with existing knowledge** (LITERATURE_ANALYSIS §8). Record agreements and conflicts.
5. **Update the data.** Add new IDs, or extend `sources` on existing concepts. Mark superseded items `DEPRECATED` and keep the old value. IDs are permanent and never reused.
6. **Label claims.** Mark each new claim as evidence (with a tier from Review §3) or as a hypothesis.
7. **Rebuild, self-test, and append a changelog entry** with before and after values. Completed and validated knowledge stays in place unless the new entry explains why it changed.

## Mode B: product creation (e.g. "Create a 7-day overthinking reflection workbook for university students")

Follow `knowledge_base/PRINTABLE_GENERATION_GUIDELINES.md` §1–§11. Its worked example is exactly this request. The steps:
1. Identify the need.
2. Retrieve knowledge.
3. Select exercises.
4. Structure the pages.
5. Write original prompts.
6. Run the originality check (§6 rules R1–R11).
7. Add safety content.
8. Score with the 9-criterion scorecard (§8).
9. Recommend a bundle.
10. Log the change.

Done means: the blueprint and scorecard row are in `tools/kb/products.py` and `quality.py`, the build and self-test pass, and a changelog entry exists.

## Hard guardrails

- **Originality.** Write every prompt, instruction, layout and example in original brand wording, starting from the concept's principle. Never reproduce source passages, worksheet questions, distinctive exercise wording, layouts, diagrams, illustrations, mnemonics or lists. Paraphrasing a worksheet does not make it reusable.
- **Licences.** CCI material is copyright and usable as conceptual reference only. WHO material is CC BY-NC-SA, so commercial adaptation needs WHO permission.
- **Non-diagnostic.** Questions and outputs describe preferences and interests. Never use clinical instruments (PHQ-9, GAD-7 and similar), diagnostic criteria, risk scores or disorder labels.
- **Claims.** Claims stay within the tier allowed by Review §3: "inspired by research-supported approaches", "for everyday wellbeing". No product treats, cures or is clinically proven to help any condition.
- **Safety.** Every product keeps its scope line, stop rules and support page. Support signposting is always visible on the website. Products that adapt therapy techniques are flagged for clinical psychologist review.
- **Privacy and publishing.** `source_books/` contents, `_extracted/` and `_plain/` are git-ignored. They hold copyrighted text and stay out of any commit. Treat assessment answers as sensitive data (Review §8).

## When context runs short

Save progress in `PROGRESS.md`: completed stages and the next step. Resume from the last completed stage. A stage is complete only when its files exist and pass the self-test.
