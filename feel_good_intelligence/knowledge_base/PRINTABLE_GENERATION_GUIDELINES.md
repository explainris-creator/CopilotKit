# Printable Generation Guidelines

**Version:** 1.1 · **Status:** hand-written standard (Part 8) · **Last updated:** 2026-12-17 (gender extension: §6 R12–R14, §7.1)
**Use with:**
- `MASTER_PSYCHOLOGICAL_KNOWLEDGE.md` (domains)
- `CONCEPT_LIBRARY.md` (CON-…)
- `EXERCISE_LIBRARY.md` (EX-…)
- `SOURCE_TRACEABILITY.md`
- `research/SCIENTIFIC_AND_ETHICAL_REVIEW.md` (the overriding rules)
- `product_intelligence/EXERCISE_TEMPLATES/`

Follow this procedure to create any new printable: a journal, workbook, worksheet, planner, card set, tracker or reflection guide. Do not skip steps. The output is a blueprint in the house format (see any file in `product_intelligence/PRODUCT_BLUEPRINTS/`) plus a scorecard row.

---

## 1. Identify the need

1. State the request in one line, e.g. "7-day overthinking workbook for university students".
2. Map it to 1–3 needs from `research/NEEDS_FRAMEWORK.md` (N01–N14). If no need fits, stop and record a proposed new need in `KNOWLEDGE_CHANGELOG.md` as a hypothesis. Do not stretch an existing one.
3. Name the audience and context: life stage, setting, time available, literacy, likely constraints such as energy, privacy or shared living space.
4. Check scope against `SCIENTIFIC_AND_ETHICAL_REVIEW.md` §2 and §5. **Reject the request** if it asks the product to:
   - diagnose
   - screen
   - treat a disorder
   - process trauma
   - expose people to feared situations
   - work on core beliefs
   - target people in crisis

   Offer an in-scope alternative instead, e.g. "everyday stress reflection" in place of "anxiety treatment workbook".
5. Write the **user need statement** in everyday language. It describes an experience, not a symptom.

## 2. Retrieve knowledge

1. Open the domain sections in `MASTER_PSYCHOLOGICAL_KNOWLEDGE.md` for the mapped needs (the needs framework lists each need's concepts).
2. From `CONCEPT_LIBRARY.md`, pick 3–7 concepts. For each one, note:
   - its confidence
   - its limitations
   - its "review" flag
3. Check `SOURCE_TRACEABILITY.md` for each concept, and confirm the product will use **only the idea**, never source expression.
4. Prefer concepts on which several sources agree (see LITERATURE_ANALYSIS §8). Label any EXT-only concept as needing verification.
5. Note the **strongest claim tier** of the chosen concepts. The product can never claim more than that tier, and the product itself stays "untested" (§9).

## 3. Select exercises

1. Choose exercises from `EXERCISE_LIBRARY.md` whose `concepts` field covers the chosen concepts.
2. For each exercise, check:
   - **Time:** does it fit the audience's time? If not, use the shortest route.
   - **Preferences and constraints:** writing, visual, imagery, breathing or movement. Make sure every heavy element has an alternative.
   - **"Not suitable when":** add the matching caution to the product.
3. Order the exercises by the six movements (`research/UNIFIED_PSYCHOLOGICAL_FRAMEWORK.md` §2): Notice → Understand → Steady → Choose → Do a little → Look back kindly. A single-sheet product may use one or two movements only.
4. **At most one new skill per day or per spread.** Repetition beats variety: reuse a skill on later days with a new prompt.
5. If no exercise fits, design a new one (§5), add it to `tools/kb/exercises.py`, and log the change.

## 4. Page structure

Standard skeleton (adapt the page count to the format):

| Part | Content | Rule |
|---|---|---|
| Opening (1 p) | What this is, how to use it, time per page, the "skip freely" message, a one-line scope statement | Under 150 words |
| Optional starter (1 p) | A "snapshot" of where I am now. No scores or ratings of severity. | Tick-box first, writing optional |
| Core pages | One idea per page or spread: a 1–2 line explainer ("why this helps"), the exercise, the prompts and the space | Explainer under 60 words |
| Review page | What helped, what I'll keep, one small next step | Always included |
| Quick-reference card | The skills in one glance (cut-out) | Optional for short products |
| Support page | STD_SAFETY text, "when to seek help" (Review §6.4), localised numbers | **Mandatory** |

### 4.1 Balancing education and reflection
- The rule of thumb is **20% explaining, 80% doing**.
- Explanations answer "why might this help?" in plain words, citing no statistics.
- Put any longer psychoeducation in an optional "Learn more" box that can be skipped.
- Never open a page with a wall of text. The first thing the eye meets is the action.

### 4.2 Avoiding overload
- 3–6 prompts per page. More than 6 means split the page.
- Daily products take no more than 10 minutes a day by default, and offer a 2-minute "quick route" on every daily page.
- No streak counters or "missed day" language. Gaps are expected (CON-MO-03), and products include a restart line.
- No percentage ratings, belief ratings or numeric distress scales. Use words or simple tick-boxes if a check-in is needed (CON-HF-03).
- Keep monitoring light: a tracker asks at most 3 things a day.

### 4.3 Accessible instructions
- Reading level: aim for ages 11–12 (UK Year 7). Sentences under 20 words. Use the active voice and "you" or "I" language.
- Instructions are numbered steps, one action per step.
- Design: body text ≥ 11 pt (large-print variant ≥ 16 pt); contrast ≥ 4.5:1; left-aligned; no text over images; icons always paired with words.
- Offer **non-writing routes**: tick-boxes, circling, drawing, stickers.
- Offer **non-imagery** and **non-breathing** alternatives wherever those methods appear.
- Write language that is inclusive and culturally neutral: examples should vary in setting, family structure and culture, avoid assumptions about money, and show no idealised bodies.
- For digital fillable PDFs: tagged structure, a logical reading order, and form fields with labels.

### 4.4 Takeaways
Each product ends with:
1. a "what I noticed" line
2. a "what helped" choice of the product's skills, as tick-boxes
3. "one small next step"
4. a pointer to a related product or free resource, **never a hard sell**

## 5. Writing original prompts

1. Start from the concept's **principle** (the Concept Library field), never from a source worksheet.
2. Write the prompt in the brand voice: warm, plain, curious, non-judgemental.
3. Prefer open "what" and "how" questions. Avoid repeated "why" questions, which can fuel rumination (CON-WR-10).
4. Each prompt asks one thing.
5. Give an example answer in light grey for harder prompts, using an everyday, non-sensitive scenario.
6. Never prompt recall of trauma, abuse, childhood adversity, self-harm or disordered eating.
7. Never prompt comparison with others' bodies, incomes or achievements.
8. Never tell the reader what they "should" feel.

**Example of transformation (principle → original prompt):**
- *Principle (CON-WR-01):* worry rehearses problems, while problem solving produces a step.
- *Original prompt:* "Is this something I can do something about this week? If yes, what's the first small move?"
- *Not acceptable:* any question lifted or lightly reworded from a source worksheet, any source table layout, any source name for a technique.

## 6. Originality and rejection rules

A page, exercise or prompt is **rejected** and must be rewritten if any of these apply:

| # | Rejection rule |
|---|---|
| R1 | Any sentence, question, instruction, list, example, metaphor or mnemonic matches or closely paraphrases a source (CCI, WHO or other) |
| R2 | It follows a single source worksheet's structure: same columns, same sequence of steps, same headings |
| R3 | It reproduces or imitates a source diagram, illustration or layout (e.g. cycle diagrams, flower or wheel models) |
| R4 | It uses a source's proprietary name for a technique or exercise |
| R5 | It contains a clinical instrument item, a diagnostic criterion or a symptom checklist |
| R6 | It assigns scores, severity, risk or labels to the user |
| R7 | It makes a claim above the allowed tier, or any claim from the banned list (Review §3.1) |
| R8 | It requires exposure, trauma recall, belief-intensifying experiments or core-belief work |
| R9 | It lacks the mandatory safety elements: scope line, stop rule, support page |
| R10 | It has no alternative for a demanding element (heavy writing, imagery, breathing, movement) |
| R11 | It contains a high-risk example (eating, self-harm, substances, abuse) used as illustration |
| R12 | It assumes or infers a person's experience, needs or preferences from their gender, or uses gender stereotypes in copy, examples or imagery (e.g. "real men", "women overthink", "hormone moods") |
| R13 | It frames circumstances (violence, care load, poverty, family pressure) as the user's fault or as fixable by self-improvement alone, or advises confronting or complying with family members |
| R14 | It uses gendered prevalence or help-seeking statistics as marketing or fear copy, or presents Western findings as true of Indian users |

**Originality check procedure.** Before finalising, compare the product's prompts and structure against the relevant source sections listed in `SOURCE_TRACEABILITY.md`. Record "checked against: …" in the changelog entry. If in doubt, rewrite.

## 7. Personalised variants (Part 7E)

Variants change **examples, length, format or context, not the psychological content or safety rules**. Allowed variant types:

| Type | Examples |
|---|---|
| Audience edition | University students, new parents, carers, remote workers, shift workers. Examples and scenarios change. |
| Length | 3-day mini, 7-day, 21-day or 30-day. Repetition changes; skills stay the same. |
| Format | Card deck, single sheet, fillable PDF, large print, low-ink |
| Mode | Writing-light (tick-box), visual and creative, audio-supported (links to MUS-…) |
| Energy | Low-energy route (2-minute pages) |

**Not allowed:**
- variants for diagnoses ("ADHD edition", "anxiety edition")
- variants for crisis groups
- variants that add exercises from outside the source product without re-scoring it
- **"For Men" / "For Women" editions** (gender extension: no outcome evidence supports them; see §7.1)

### 7.1 Gender sensitivity (gender extension, 2026-12-17)

Evidence: `source_books/gender_research/` (`GENDER_MENTAL_HEALTH_KNOWLEDGE.md`, `PRODUCT_ADAPTATION_RECOMMENDATIONS.md`). Concepts CON-GN-01 to CON-GN-10 (domain D19).

1. **Universal content.** The psychological content of a product is never rewritten by gender. The sources found no evidence that the mechanisms of emotional awareness, stress buffering, self-compassion, values, rest, habits or connection differ by gender (finding G1, conclusion K1).
2. **User-chosen styles, never inferred.**
   - Wording style: plain and practical, warm and reflective, or a mix (Q-L01).
   - Connection route: talk, do something together, anonymous, or solo (Q-L02).
   - Language (Q-L05).
   - These change wording and examples only.
3. **Circumstance and life-event inserts**, available to anyone:
   - new parent (any parent)
   - work or money change
   - relationship ending or loss
   - retirement
   - body or health change (including midlife)
   - moving
   - carer
   Perinatal and bereavement inserts require clinical review.
4. **Check-ins** list body and behaviour words ("short-fused", "can't switch off", "heavy body") next to feeling words (CON-GN-04).
5. **Sex-linked content** (menstruation, pregnancy, menopause) is offered to anyone with that experience. It is worded without assuming gender identity, and makes no "hormone mood" claims (F1).
6. **Examples and imagery** are diverse by default (CON-GN-10):
   - people of every gender, including gender-diverse people
   - carers of any gender
   - single, widowed and separated people
   - joint and nuclear families, and Indian contexts
   - no assumption about a partner's sex, family structure or religion
7. **Safety additions on every support page**, for everyone and never targeted:
   - alcohol support
   - domestic-violence and women's helplines (India: Women Helpline 181)
   - emergency 112
   - Tele-MANAS 14416
   All numbers must be verified before publication. Never prompt disclosure of violence. Never suggest "talking it through" with a partner or family member who may be unsafe.
8. **Coping lists** never include drinking or a "reward drink". Activities do not assume money, mobility or private space.
9. **Claims.** Never state or imply that a product works better for one gender. Any gender-targeted *marketing* is a labelled, evaluated engagement experiment that uses the same universal product.
10. **India.** Position products as everyday wellbeing that sits alongside faith, family and professional support. Do not import the Western "men don't seek help" narrative: Indian data show large treatment gaps for everyone.

## 8. Quality scorecard

Score each criterion from 1 to 5 against the blueprint, then again after visual design. Record the scores in `tools/kb/quality.py` and rebuild.

| # | Criterion | 5 = | 3 = | 1 = |
|---|---|---|---|---|
| 1 | Psychological relevance | Concepts clearly match the need; sources agree | Partial match | Off-need |
| 2 | Clarity | Every instruction is understood at first read | Some re-reading needed | Confusing |
| 3 | Practical usefulness | Leads to a concrete next step or skill | Reflective only | No clear use |
| 4 | Ease of completion | Quick route exists; ≤ 10 min | Effortful but doable | Too demanding |
| 5 | Originality | Fully original wording, structure and design | Generic but original | Breaks R1–R4 |
| 6 | Accessibility | Non-writing and non-imagery routes; readable; inclusive | Partly | Excludes many users |
| 7 | Visual readability | Clear hierarchy, whitespace, contrast | Acceptable | Cluttered |
| 8 | Safety | Scope, stop rules, signposting, cautions, no risky prompts | Minor gaps | Unsafe |
| 9 | Alignment with stated needs | Fits the profile's needs, formats and time | Partial | Misaligned |

**Pass rule:** total ≥ 36/45, no criterion below 3, **safety ≥ 4**. Every clinical-review flag must be cleared before launch.
- **REVISE:** the product fails any part of the pass rule. Fix it, re-score it, and log both scores.
- **REJECT:** the product breaks R5, R6, R8 or R11.

Current results are in `product_intelligence/PRODUCT_QUALITY_SCORECARD.md`.

## 9. Claim tiers and product copy

Use the 5 tiers defined in `research/SCIENTIFIC_AND_ETHICAL_REVIEW.md` §3:
1. Established psychological principle
2. Research-supported intervention
3. General wellbeing practice
4. Design hypothesis
5. Untested product assumption

**Rules for product copy**
- The tier label applies to the **underlying technique**. Every product is untested as a product, and the copy says so implicitly by never claiming outcomes.
- Allowed product sentence: "Uses simple reflection techniques inspired by research-supported approaches such as CBT and ACT. It is a self-reflection tool, not therapy."
- Tier 4 and tier 5 statements never appear as customer-facing facts.
- Every product page and listing carries the scope line: "For everyday wellbeing and self-reflection. Not a medical or psychological treatment."

## 10. Evaluating usefulness after launch

The knowledge base treats every product as a hypothesis to test.

| Stage | Method | Ethical guardrails |
|---|---|---|
| Pre-launch | 5–8 participant usability read-through (think-aloud) for each new product family | Informed consent; no sensitive data collected |
| Launch | Optional 3-question feedback card at the end of the product: "Was it easy to use? Did any page help? Anything confusing?" | Anonymous; no wellbeing scores |
| Ongoing | Aggregate completion feedback, returns and support contacts | Never link feedback to assessment answers without consent |
| Research claims | Any outcome claim needs a properly designed study, e.g. an independent university partner with ethics approval and a validated outcome measure used by researchers, **not** by the brand's questionnaire | Until then the tier stays at 4 or 5 |

Record what was learned in `KNOWLEDGE_CHANGELOG.md`. If evidence changes a product's tier, update `tools/kb/products.py` and rebuild.

## 11. Worked example (Mode B)

**Request:** "Create a 7-day overthinking reflection workbook for university students."

**Step 1. Need.**
- N02 Repetitive thinking (primary) and N01 Mental clutter (secondary).
- Audience: students aged 18 and over. Context: exams, deadlines, shared housing, late nights.
- Scope check: everyday overthinking, so it is in scope. Not "exam anxiety treatment".

**Step 2. Knowledge.** Concepts:
- CON-WR-01, CON-WR-02, CON-WR-05, CON-AF-01, CON-WR-07, CON-WR-10, CON-WR-04
- CON-MG-02 for steadying

All are confidence Moderate or High. The strongest tier is 2 (techniques used in MCT, CBT and ACT programmes), so the product copy stays at "inspired by". **Clinical review is recommended**, because the product adapts worry techniques.

**Step 3. Exercises.**

| Day | Exercise | Movement |
|---|---|---|
| 1 | EX-TE-03 Act or Allow? | Notice → Choose |
| 2 | EX-TE-02 Park It for Later and EX-HB-04 Thinking-Time Slot | Choose |
| 3 | EX-GR-02 Notice and Name | Steady |
| 4 | EX-TE-06 What Does Worry Do for Me? | Understand |
| 5 | EX-TE-07 Certainty Check | Choose |
| 6 | EX-TE-08 From Why to What Now | Do a little |
| 7 | Review and EX-PG-04 Keep-Going Plan | Look back kindly |

**Step 4. Structure.**
- This is the existing blueprint **PRD-MC-02**, with its "University-student edition" variant.
- Swap examples to study scenarios: essay deadlines, group projects, results day, housemates.
- Place the thinking-time slot after lectures, not in bed.
- Add student counselling to the support page.

**Step 5. Prompts.** Use original prompts, for example:
- "Which deadline is my mind circling, and what's one 15-minute task I could do on it today?"
- "What would I tell a coursemate who was stuck on the same 'what if'?"

**Step 6. Originality.** Checked against WMW M2, M3, M6, M7 and M9 and GADI 04–06 (see traceability): no shared wording, layout or experiment design.

**Step 7. Safety.**
- STD_SAFETY text.
- The "when to seek help" list, adding student services.
- A caution about exam-period sleep loss: "If sleep is badly affected for weeks, talk to a GP."

**Step 8. Score.**
- Inherit MC-02's 38/45 and re-score after editing the student examples.
- Accessibility needs a check of the tick-box routes.

**Step 9. Recommend.**
- Bundle: PRD-RS-03 Bedtime Brain Dump, PRD-SR-03 Grounding Activity Cards, MUS-01 Loosen the Loop, FREE-02 Notice-and-Name Pocket Card.

**Step 10. Log.** Add a changelog entry: "Variant MC-02-UNI specified; no new knowledge".
