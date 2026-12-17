# Questionnaire gap analysis and optional context-and-style module

Version 1.0, 2026-12-17.
- **Bank reviewed:** the 120-question bank (`tools/kb/questions.py`, categories A–K) and the 12-question website set (`tools/kb/website.py`).
- **Evidence:** `GENDER_MENTAL_HEALTH_KNOWLEDGE.md`, finding codes in brackets.
- **Result:** 5 optional questions were added as category L, bringing the bank to 125. The website set is **unchanged**.

## 1. Rules applied

1. Do not duplicate existing questions.
2. Do not write diagnostic questions, risk scores or screening items. None is adapted from any instrument.
3. **Never ask for gender in order to personalise, and never infer anything from gender.** The research shows that preferences follow individual norms, not sex (C1), and that group differences are tendencies with large overlap (G2). Styles are therefore *asked*, not inferred.
4. Do not use clinical screening scales as segmentation tools.
5. New questions are Optional, never Essential, and stay out of the website set.

## 2. What the existing bank already covers

| Research-identified need | Existing coverage | Gap? |
|---|---|---|
| Behaviour and body signs of stress, not only feelings words (A3, D4, D5) | Q-C03: tension or aches, trouble sleeping, snapping or irritability, withdrawing | **None.** Already covered. |
| Coping routes incl. action, withdrawal, talking (G2) | Q-B06 | None |
| Care load and money as stressors (E1, H1) | Q-A04: caring for others, money matters; Q-C02: other people's needs | None |
| Unchangeable circumstances (H5, D3) | Q-C10 | None. It also guards against "fix yourself" framing. |
| Social involvement (C3) | Q-A10: just me / friend or partner / group | **Partial.** It asks *who* to involve, not *how* (talk vs activity vs anonymous). |
| Transitions (A5, F7) | Q-F08: size of change, with examples | **Partial.** It records size but not *type*, so life-event inserts cannot be chosen. |
| Low literacy and accessibility (E4) | Q-K05 (print, contrast, font, screen reader); formats in Q-K01 | **Partial.** There is no language preference (D4, I4). |
| Wording and framing preference (C4) | None. Q-K10 covers explanation depth only. | **Gap** |
| Role-expectation load: provider, carer, "strong one" (B2, B5) | Q-C02 "Pressure I put on myself" is self-imposed pressure, not role expectation | **Gap** |
| Support routing | Q-B12 support check | None. Its wording still needs clinical review. |
| Safety (violence) | None | **Deliberately left as a gap.** A screening question is out of scope and unsafe without services. Support pages signpost everyone instead (E3). |
| Gender identity | None | **Deliberately left as a gap for personalisation.** See §4. |

## 3. The optional module (category L, "Context and style (optional)")

All five questions are original wording. Their tags are explained in `assessment/RECOMMENDATION_ENGINE.md` §2.

| ID | Question (summary) | Options | Tags | Evidence | Why it is not a duplicate |
|---|---|---|---|---|---|
| Q-L01 | How the words should sound | Plain and practical / Warm and reflective / A mix / Not sure | `W:` (pass-through) | C4, C1, G2 | No existing tone or wording question |
| Q-L02 | What kind of support from others suits you | Talking things through / Doing something together / Online, anonymously / Keeping it to myself for now | `C:` (pass-through) | C3, G2, A6 | Q-A10 asks *who*; this asks *how* |
| Q-L03 | Life events now (any; skippable) | New parent or new baby at home / Work or money change / Relationship ending or loss / Retiring or slowing down / Change in body or health (e.g. midlife) / Moving or leaving home / None / Prefer not to say | `L:` module, plus light `N` weights; "loss" adds `S:soft` | A5, A7, D3, E1, F2, F4, F7; NMHS16 widowhood | Q-F08 records *size*; this records *type*, to choose inserts |
| Q-L04 | How much you feel you must be the provider, the carer or "the strong one" | Not really / A little / Quite a lot / Prefer not to say | N14:1 / N14:2 | B2, B5, E1 | Q-C02 covers self-imposed pressure, not role expectation |
| Q-L05 | Preferred language for printables and audio | English / Hindi / English with some Hindi words / Another Indian language | `LG:` (pass-through) | D4, I4; NMHS16 stigma and literacy | No language question |

**Design notes**
- Q-L04 is worded so that anyone can answer it. It names three roles rather than a gendered one. It adds only to N14, balancing responsibilities.
- Q-L03's "loss" option sets `S:soft`. This shows support information gently and is not a risk flag. Q-L03's limitation text states that it describes circumstances, not reactions.
- "Prefer not to say" or "None" is available on every L question that touches life circumstances.
- The perinatal ("new parent") module is offered to **any** parent (A7). Its content needs clinical review before launch.

## 4. Considered and rejected

| Proposal | Decision | Reason |
|---|---|---|
| A gender question that changes recommendations | **Rejected** | It would infer experience from gender. C1 shows the norm, not sex, predicts preference, and no outcome evidence supports gendered content (K4). |
| An optional demographic gender question for analytics only | **Not added now.** May be considered later. | If ever added, it must allow self-description and "prefer not to say", carry no engine tag, be stored separately with consent (Review §8), and the self-test must keep showing it has no effect on picks. NMHS16 practice: self-report with a third-gender option (I5). |
| Domestic-violence screening | **Rejected** | Outside the non-clinical scope. Disclosure prompts without services are unsafe. Universal signposting instead (E3). |
| Menstrual-cycle or "hormone mood" question | **Rejected** | No convincing general premenstrual mood syndrome (F1); stereotyping risk |
| Alcohol-use question | **Rejected** | It would be a screening item. Universal alcohol signposting instead (A2, G3). |
| "Do you hide your feelings?" (masculine-norm proxy) | **Rejected** | It resembles a norm-conformity scale item and is close to a clinical construct. Q-L01, Q-L02 and Q-B02 already capture the usable preference. |
| A separate perimenopause question | **Rejected** | Folded into Q-L03 "change in body or health" so it is open to anyone |

## 5. Engine and test changes

- `engine.recommend()` now returns `style_preferences` (`wording`, `connection`, `language`) and `content_modules`. Both are pass-through.
- New self-test invariants in `tools/kb/selftest.py` (`gender_extension_checks`):
  1. Every tag kind is known. Before this change, unknown kinds were silently ignored.
  2. No question or option in the whole bank uses gendered wording (gender, sex, man, woman, male, female, boy, girl, husband, wife and similar).
  3. Category L is Optional and not in the website set.
  4. **Style invariance:** for every persona and every website case, every combination of Q-L01 × Q-L02 × Q-L05 answers (4 × 4 × 4 = 64) leaves needs, support level and product picks unchanged.
  5. Pass-through output is correct for a known input.
- A mutation test confirmed that each check fails when its rule is broken.
- The request schema now accepts category L IDs (`^Q-[A-L][0-9]{2}$`). The response schema documents the two new fields.

## 6. Known limitations

- Q-L03 and Q-F08 can both add N03 for the same event (e.g. a job change). The weights are light (1) and capped by normalisation, but there is mild double counting. Monitor this in beta.
- None of the category L wording has been user-tested. Hindi and other language editions do not yet exist: the answer records demand only.
- Q-L03 answers are sensitive personal data (Review §8). Do not store them without explicit consent.
