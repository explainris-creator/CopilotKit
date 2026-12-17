# Recommendation Engine

**Version:** 1.2 · **Status:** hand-written specification. The reference implementation is `tools/kb/engine.py`, the configuration export is `assessment/ENGINE_CONFIG.json`, the output contract is `assessment/RECOMMENDATION_SCHEMA.json`, and the generated mapping tables are in `assessment/RECOMMENDATION_MAPPINGS.md`. · **Last updated:** 2026-12-17

The engine turns a person's answers into **at most 3 products, 1 free resource and 1 music experience**, each with a plain-language reason, plus always-visible support information. It is a transparent, rule-based **preference matcher**. It is not a psychological model of the person, and it is not machine learning.

## 1. Design principles

1. **Preference match, not measurement.** Scores rank products. They are never shown as numbers about the person, never stored as a "wellbeing score", and never compared between people.
2. **Only what was said.** Needs are inferred only from answers. Unanswered questions count as neither present nor absent, and normalisation uses only the questions actually asked.
3. **Safety first.** Support signposting is always visible. A strong support signal changes what is offered (§6).
4. **Explainable.** Every product comes with "You answered … so this focuses on …".
5. **Respect stated preferences.** An explicit format choice beats an inferred one, and time and energy limits are honoured.
6. **Variety.** At most 2 products from one collection.
7. **Deterministic and auditable.** The same answers always give the same output. The configuration is versioned and logged in `knowledge_base/KNOWLEDGE_CHANGELOG.md`.

## 2. Inputs and answer tags

Each answer option in `tools/kb/questions.py` has the form `Label|tag,tag,…`.

| Tag | Meaning | Example |
|---|---|---|
| `Nxx:w` | Adds weight `w` to need Nxx | `N02:2` |
| `Px:w` | Adds weight directly to a profile (counts at 0.25×) | `P1:1` |
| `F:x` | Format preference | `F:journal`, `F:cards`, `F:visual` |
| `T:n` | Time budget in minutes (the minimum across answers wins) | `T:2` |
| `M:x` | Music preference, or `M:silence` | `M:piano` |
| `X:x` | Constraint | `X:no_writing`, `X:low_energy`, `X:low_time`, `X:no_breathing`, `X:no_imagery`, `X:print_limited`, `X:sc_gentle` |
| `S:x` | Support signal | `S:soft`, `S:strong` |
| `W:x` | Wording style (pass-through, v1.2) | `W:practical`, `W:reflective`, `W:mix` |
| `C:x` | Connection style (pass-through, v1.2) | `C:talk`, `C:together`, `C:anonymous`, `C:solo` |
| `LG:x` | Language (pass-through, v1.2) | `LG:en`, `LG:hi`, `LG:en_hi`, `LG:other_indian` |
| `L:x` | Life-event content module (pass-through, v1.2) | `L:new_parent`, `L:work_money`, `L:loss`, `L:retirement`, `L:body_health`, `L:moving` |

**Pass-through tags** (`W`, `C`, `LG`, `L`) come from the optional category L, added in the gender extension (`source_books/gender_research/QUESTIONNAIRE_GAP_ANALYSIS.md`).
- They are copied into `style_preferences` and `content_modules`, which shape wording variants, examples and optional inserts.
- `W`, `C` and `LG` never change need scores or product picks, and the self-test enforces this.
- Q-L03 and Q-L04 options can also carry ordinary light `N` weights, or `S:soft`. These describe circumstances, never gender.
- No question asks about gender or sex, and nothing infers style or needs from gender.
- Any tag kind not listed here is an integrity error, because the engine would silently ignore it.

Free-text answers are never scored.

## 3. Mappings

### 3.1 Question → domain → need
- Each question belongs to one of the 18 domains (D01–D18) and touches one or more of the 14 needs (N01–N14) through its tags.
- Full table: `RECOMMENDATION_MAPPINGS.md` §B. For the 12-question website set: §A.
- All 14 needs can be reached from the website set; Q-J01 alone touches 11 of them.

### 3.2 Need → profile
The NEED_PROFILE matrix (weights 0–1) is in `engine.py` and §D of the mappings. Examples:
- N02 Repetitive thinking feeds P1 Overthinker (1.0) and P4 Rest Seeker (0.2).
- N13 Intentional rest feeds P4 (1.0), P2 (0.5), P1 (0.3) and P3 (0.3).

### 3.3 Domain → product and need → product
- Every product lists 1–3 needs; the first is primary.
- Every product lists source concepts, and through them domains.
- Tables: mappings §C (domain → products) and §D (need → products).

## 4. Scoring

### 4.1 Need strength
```
raw[n]   = sum of N-tag weights over chosen options
max[n]   = maximum achievable for n over the questions asked
           (for each question, the top option weight, or the top 2–3 for multi-choice)
need[n]  = min(1, raw[n] / max(max[n], NEED_FLOOR))     NEED_FLOOR = 3
```

**Why the floor:** without it, a single light signal (weight 1) on a need touched by only one asked question would count as a full-strength need. With the floor:
- a weight-1 signal gives 0.33
- a primary option (weight 2) gives 0.67
- a "most days" option (weight 3) gives 1.0

### 4.2 Profiles
```
prof[p]  = Σ_n need[n] × NEED_PROFILE[n][p]  +  0.25 × direct P-tag weight
pnorm[p] = prof[p] / max(prof)
show p if pnorm[p] ≥ 0.35 and pnorm[p] ≥ 1 − 0.50; at most 3, highest first
```

### 4.3 Product match
For each product:
```
need_s    = 0.6 × need[primary] + 0.4 × mean(need[secondary])   (need[primary] alone if there is one need)
format_s  = 1.0 if the product shares a format with the stated formats
            0.4 if no format was stated
            0.0 otherwise
time_s    = 1.0 if product minutes ≤ time budget, else max(0, 1 − (minutes − budget)/15)
profile_s = highest pnorm among the product's profiles
cons_s    = 1.0, lowered by the constraints in §5
score     = 0.45·need_s + 0.20·format_s + 0.15·time_s + 0.10·profile_s + 0.10·cons_s
```

**Gates:**
- A product is skipped when the person expressed some need (any need ≥ 0.10) but none of the product's needs reaches 0.10 (NEED_GATE). The engine never recommends for a need the person did not mention.
- A product is not shown if its score is below 0.25.
- No more than 2 products come from one collection. The engine takes the top 3 after these filters.

### 4.4 Free resource and music
- **Free resource:** the free resource with the largest summed need strength over its needs. One is always returned.
- **Music:** scored by how many of the person's `M:` tags it matches. It gets a −5 penalty for breath-paced tracks if `X:no_breathing` is set, and a +0.5 bonus if one of the chosen products links to it.
  - `M:silence` → no music.
  - Under a strong support signal, music is offered only if the person chose a music style. It is never an upsell.

## 5. Conflict handling and personalisation rules

| Situation | Rule | Reported in `conflicts` |
|---|---|---|
| `X:no_writing` but a journal format was chosen | An explicit Q-K01 "A guided journal" wins and the no-writing constraint is dropped. Otherwise journal formats are removed from the format preferences. | Yes |
| `X:no_writing` | Pure journal products score cons_s = 0. Mixed formats that still involve journalling score 0.4. | – |
| `X:low_energy` with a time budget ≥ 10 | The time budget is lowered to 5 minutes | Yes |
| `X:low_energy` or `X:low_time` | Products longer than max(budget, 5) minutes score cons_s ≤ 0.3 | – |
| `X:print_limited` | Products over 14 pages score cons_s ≤ 0.5 | – |
| Soft support signal | Products marked for clinical review (they adapt therapy techniques) score cons_s ≤ 0.5 | – |
| Strong support signal | Gentle products only; support shown first | Yes |
| `X:no_imagery`, `X:no_breathing`, large print, `X:sc_gentle` | Added to the product's `variants` list: use non-imagery alternatives, omit breathing, large print, gentle-start version | – |
| No need expressed at all | NEED_GATE is not applied, so format and time drive the result. The copy says "a few gentle places to start". | – |

## 6. Support routing (Q-B12 and other S-tags)

| Level | Trigger | Output |
|---|---|---|
| none | No S-tag | Support link visible in the footer, as on every screen |
| soft | Any `S:soft`: Q-B12 "heavy for a few weeks" or "rather not say"; Q-A04 health; Q-B01 "Flat"; Q-B10 "Quite alone"; Q-C10; Q-D07 "a lot"; Q-E03 "undeserved"; Q-F08 "Several at once"; Q-G02 "almost always tired" | A support panel shown with the results; technique-heavy products de-prioritised |
| strong | Q-B12 "I'm finding it hard to cope day to day" | **Support panel first**, gentle products only (GENTLE_PRODUCTS), music only if the person asked for it |

The engine never:
- asks about self-harm or suicide
- infers risk
- contacts anyone
- stores support answers beyond the session without explicit consent

Wording and numbers: `research/SCIENTIFIC_AND_ETHICAL_REVIEW.md` §6.

## 7. Explanations

**Template:**
> *You answered "{answer}"[ to "{question}"], so this focuses on {need}. Format: {formats}. Time needed: {time}.*

- The question is added when the answer is short, such as "Most days", so the reason makes sense on its own.
- Format codes are converted to words, e.g. `audio_qr` → "with an audio link".
- Explanations never:
  - describe the person ("because you are anxious")
  - mention scores
  - promise outcomes

**Results-page copy around the output:**
- Header: "Based on what you shared, you might enjoy…"
- Profile line: "Your answers point towards tools for **a busy mind** and **better rest**."
- Footer: the disclaimer from the engine ("These suggestions are based on the preferences you shared. They are not a psychological assessment or diagnosis.") plus "Need support now?"

## 8. Output contract

The output conforms to `RECOMMENDATION_SCHEMA.json` (`$defs.output`):
```json
{
  "support_level": "none | soft | strong",
  "support_first": false,
  "needs": {"N02": 1.0, "N01": 0.67},
  "profiles": [{"id": "P1", "name": "The Overthinker", "strength": 1.0}],
  "products": [{"product_id": "PRD-MC-02", "name": "...", "match": 0.94, "explanation": "...", "variants": []}],
  "free_resource": {"id": "FREE-02", "name": "..."},
  "music_experience": {"id": "MUS-02", "name": "..."} ,
  "conflicts": ["..."],
  "constraints": ["..."],
  "style_preferences": {"wording": ["practical"], "language": ["hi"]},
  "content_modules": ["retirement"],
  "disclaimer": "..."
}
```
`match`, `needs` and profile `strength` are for internal ranking and debugging only. **Never show them to the customer**, and never store them beyond the session without explicit consent (`SCIENTIFIC_AND_ETHICAL_REVIEW.md` §8). On the results page, show profiles by name only, in order.

## 9. Pseudocode (matches `tools/kb/engine.py`)

```
function recommend(answers, questions, products, music, free):
    raw, direct_prof, formats, times, musics, cons, support, reasons ← empty
    for (qid, chosen) in answers:
        q ← questions[qid]; if q.format == "text": continue
        for label in chosen:
            for tag in tags(q, label):
                N  → raw[n] += w; reasons[n].append(answer text)
                P  → direct_prof[p] += w
                F  → formats.add((qid, f));  T → times.add(n);  M → musics.add(m)
                X  → cons.add(x)
                S  → support ← "strong" if x == "strong" or support == "strong" else "soft"
                W, C, LG → style[wording|connection|language].add(x)   # pass-through only
                L  → modules.add(x)                                     # pass-through only
    mx ← need_maxima(questions actually answered)
    need[n] ← min(1, raw[n] / max(mx[n], NEED_FLOOR))  if mx[n] > 0 else 0

    # conflicts
    if "no_writing" in cons and "journal" in formats:
        if Q-K01 == journal: cons.remove("no_writing") else formats.remove("journal")
    budget ← min(times) or 10
    if "low_energy" in cons and budget ≥ 10: budget ← 5
    # profiles
    prof[p] ← Σ need[n]·NEED_PROFILE[n][p] + 0.25·direct_prof[p]; normalise by max
    profiles ← top ≤3 with pnorm ≥ 0.35 and ≥ 0.50
    # products
    for pr in products:
        if support == strong and pr ∉ GENTLE: skip
        if any(need ≥ 0.10) and max(need[pr.needs]) < 0.10: skip
        compute need_s, format_s, time_s, profile_s, cons_s (§4.3, §5)
        score ← weighted sum
    picks ← top scores ≥ 0.25, ≤ 2 per collection, ≤ 3 total
    free_pick ← argmax Σ need over free.needs
    music_pick ← none if "silence" in musics or (support == strong and musics empty)
                 else argmax music score (§4.4)
    return {support_level, support_first, profiles, picks + explanations + variants,
            free_pick, music_pick, conflicts, constraints, disclaimer}
```

## 10. Testing

Run from `tools/`:
```
python3 -I -c "import sys; sys.path.insert(0,'.'); import runpy; runpy.run_module('kb.selftest', run_name='__main__')"
```

The self-test checks:
- referential integrity
- that the website set is 8–12 Essential questions
- valid follow-up labels
- 4 website regression cases (expected products included or excluded, support level, gentle-only under strong support, music rules)
- 4 full-bank personas (printed for inspection)
- gender-extension invariants:
  - only known tag kinds
  - no gendered wording in any question or option
  - category L is Optional and outside the website set
  - every combination of Q-L01/L02/L05 answers leaves needs, support level and product picks unchanged for every persona and case
  - pass-through output is correct

Results are written to `RECOMMENDATION_MAPPINGS.md` §F and `EXAMPLE_RECOMMENDATIONS.md`.

**Before changing weights:**
1. Run the tests.
2. Record the before and after outputs for the cases in the changelog.

## 11. Known limitations

- The weights and thresholds are design judgements (tier 4), not fitted to data. They need tuning on consented beta data (CUSTOMER_SEGMENTATION §5).
- Format preference (weight 0.20) can rank a product with a weaker need above one that fits the strongest need but not the format. In the "Finding direction" case, two visual emotion products lead and the values workbook is third. Monitor this and consider a "top need must be represented" rule if user feedback supports it.
- The P5 Creative Explorer profile has only one lead product, so creative users often get visual Emotional Awareness products instead.
- The free resource is chosen on need alone. It does not yet consider format or writing preferences.
