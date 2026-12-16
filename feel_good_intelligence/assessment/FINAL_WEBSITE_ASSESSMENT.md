# Final Website Assessment: "Find your feel-good tools"

**Version:** 1.0 · **Status:** hand-written specification, ready for UX and copy review. **Clinical review of Q-B12 and the support panel is still needed before launch.** · **Last updated:** 2026-12-16
**Canonical question list:** `tools/kb/website.py` (FINAL_SET, FOLLOW_UPS, CASES), checked by `kb.selftest`.
**Engine:** `RECOMMENDATION_ENGINE.md`. **Generated tables and test outputs:** `RECOMMENDATION_MAPPINGS.md` §A and §F.

## 1. Summary

| Item | Specification |
|---|---|
| Purpose | Help visitors find printables and audio that suit their current interests and preferences |
| What it is not | Not a psychological test, screening, diagnosis or risk assessment. No scores are shown. |
| Length | 12 questions (8–12 required by the brief), plus an optional 2-question "tell me more" step |
| Time | About 2–3 minutes |
| Output | Up to **3 products**, **1 free resource**, **1 music experience** (or none if the visitor prefers silence), each with a reason. A support link is always visible. |
| Data | Answers are processed in the session only. Nothing is stored without opt-in (§7). |

## 2. Before the questions

### 2.1 Intro screen (copy)
> **Find your feel-good tools**
> Answer 12 quick questions about your days, your energy and what you enjoy. We'll suggest a few printables and a calm soundtrack that might suit you right now.
> This isn't a psychological test and it won't label you. You can skip any question.
> [Start] · *How we use your answers* · *Need support now?*

### 2.2 Age check
"Are you 18 or over?"
- **Yes:** continue.
- **No:** show "This finder is designed for adults. Here are some places young people can get support…" with localised youth services, then end. No questions are asked.

### 2.3 Privacy note (link and expandable)
> Your answers stay in this browser session and are used only to choose suggestions. We don't store them unless you choose to save your results. We don't use them for advertising.

## 3. The 12 questions

General rules:
- Questions display one at a time with a progress bar.
- Every question has a **Skip** link.
- Single-choice options are large tap targets.
- Multi-choice questions say how many to choose.
- Option labels must match `tools/kb/questions.py` exactly, because the engine matches on labels.

| # | ID | Question (display text) | Options | Why we ask (shown under "Why this question?") |
|---|---|---|---|---|
| 1 | Q-J01 | What would you most like to work on over the next month? | A calmer, clearer mind · More energy and less burnout · Better balance between work and life · More rest and better wind-down · Expressing myself creatively · Understanding myself better · Building steady habits | So we can start with the area that matters most to you |
| 2 | Q-A02 | Roughly how much time could you realistically give to yourself on a typical day? | Under 5 minutes · 5–10 minutes · 10–20 minutes · More than 20 minutes | So suggestions fit your day |
| 3 | Q-B08 | How much energy do you have for yourself at the end of a typical day? | Plenty · Some · Very little · Almost none | Low-energy days need lighter tools |
| 4 | Q-D01 | How often do you find yourself going over the same thoughts again and again? | Rarely · Sometimes · Often · Most days | Some tools help sort or park busy thoughts |
| 5 | Q-C01 | How often do you feel there's more on your plate than you can handle? | Rarely · Sometimes · Often · Most days | Some tools are made for full, busy weeks |
| 6 | Q-B12 | Sometimes life feels like more than everyday stress. Which is closest for you right now? | Mostly everyday ups and downs · Things have felt heavy for a few weeks · I'm finding it hard to cope day to day · I'd rather not say | So we can make sure you see support options if you'd like them |
| 7 | Q-E01 | When something goes wrong, how do you usually talk to yourself? | Kindly, like a friend would · Fairly, but firmly · Quite harshly · Very harshly | Some tools focus on being kinder to yourself |
| 8 | Q-G01 | How easy is it for you to properly relax? | Easy · Usually okay · Hard · Very hard | Some tools focus on unwinding and rest |
| 9 | Q-F01 | How clear do you feel about what matters most to you right now? | Very clear · Somewhat clear · Not very clear · Not clear at all | Some tools help you explore what matters to you |
| 10 | Q-H01 | How do you feel about writing as a way to reflect? | I love writing · Short notes are fine · I prefer ticking or circling · I'd rather not write | So we don't suggest lots of writing if it's not for you |
| 11 | Q-K01 | Which format sounds most appealing to you? | A guided journal · Short worksheets · Pocket cards · A planner or tracker · Visual or creative pages · Audio with a printable | So the format suits you |
| 12 | Q-I02 | What kind of sound helps you relax or focus? (Choose up to 2) | Soft piano · Ambient soundscapes · Nature sounds (rain, birds, waves) · Lo-fi beats · Gentle acoustic · Upbeat music · Silence | To pair a soundtrack, or none if you prefer quiet |

### 3.1 Q-B12 handling
- Position 6 is intentional. It comes after the lighter questions, so it does not open the quiz, and early enough that routing applies.
- The screen shows a small reassurance line: "There are no wrong answers. Whatever you choose, we'll show where to find support."
- Selecting "I'm finding it hard to cope day to day" **immediately** shows a non-blocking card: "Thank you for telling us. If you'd like to talk to someone now, here's where to find support [Support options]. You can carry on whenever you're ready." The quiz then continues.
- This question is never used for marketing, segmentation exports or retargeting.

### 3.2 Why these 12

| Purpose | Questions |
|---|---|
| Main focus (touches 11 of 14 needs, and all profiles) | Q-J01 |
| Specific needs | Q-D01 (N02), Q-C01 (N03), Q-E01 (N06), Q-G01 (N07), Q-F01 (N08), Q-B08 (N04) |
| Practical fit | Q-A02 (time), Q-B08 (energy), Q-H01 (writing), Q-K01 (format) |
| Music | Q-I02 (includes Silence) |
| Safety routing | Q-B12 |

All 14 needs can be reached (see `RECOMMENDATION_MAPPINGS.md` §A). Excluded from the core set:
- emotion-vocabulary detail (Q-B02)
- sleep and evening detail (Q-A09, Q-G02)
- accessibility (Q-K05, which moves to the results page as a "customise" option)

They are available as follow-ups.

### 3.3 Optional "Tell me more" (max 2 extra questions)
After Q-J01, a small link reads "Want more tailored suggestions? (2 more questions)". The follow-ups depend on the Q-J01 answer:

| Q-J01 answer | Follow-ups |
|---|---|
| A calmer, clearer mind | Q-D11, Q-D03 |
| More energy and less burnout | Q-E06, Q-C02 |
| Better balance between work and life | Q-C04, Q-C11 |
| More rest and better wind-down | Q-A09, Q-G02 |
| Expressing myself creatively | Q-H03, Q-H02 |
| Understanding myself better | Q-B02, Q-F03 |
| Building steady habits | Q-J03, Q-A08 |

## 4. Results page

### 4.1 Layout (top to bottom)
1. **Support panel**
   - Placed first **only** when the support level is strong. Otherwise it appears after the products, and it is always present.
   - Content: "Need support now?" with emergency and crisis numbers (localised), plus "Talking to a GP or counsellor can help if things have felt hard for a while."
2. **Header:** "Based on what you shared, you might enjoy…"
3. **Profile line (optional):** "Your answers point towards tools for *a busy mind* and *better rest*." These are friendly names for the shown profiles (map: P1 a busy mind · P2 running on empty · P3 a full plate · P4 better rest · P5 creative expression · P6 understanding yourself · P7 steady habits). No percentages are shown.
4. **Up to 3 product cards.** Each card shows:
   - image and name
   - format and time
   - the engine's reason ("You answered … so this focuses on …")
   - any variant badges ("Gentle-start version", "Large print")
   - [View]
5. **Free resource card:** "Start for free", with a download that needs no email. An email opt-in is offered separately and is optional.
6. **Music card:** shown only if a track was chosen. Title, a 20-second preview and "Pairs with…".
7. **Customise:** links to "Fewer pages", "No writing", "Accessibility options" (Q-K05) and "Retake".
8. **Footer:**
   - The disclaimer: "These suggestions are based on the preferences you shared. They are not a psychological assessment or diagnosis."
   - The scope line: "Our products support everyday wellbeing and self-reflection; they are not therapy or medical treatment."

### 4.2 Copy rules
- Never use "you are", "your score", "your results show you have" or "symptoms".
- Never use urgency or scarcity tactics on the results page ("Only 2 left!", countdowns). These are inappropriate next to support content.
- Under a strong support signal, show no discount banners or upsells.

### 4.3 Example outputs (from the regression cases)

| Case | Support | Products | Free | Music |
|---|---|---|---|---|
| Student overthinker | none | PRD-MC-02 Overthinking Reflection Workbook · PRD-MC-01 Brain Dump Journal · PRD-RS-03 Bedtime Brain Dump | FREE-02 Notice-and-Name Pocket Card | MUS-02 Quiet Desk |
| Tired parent, no writing | soft | PRD-SC-04 Kindness-to-Self Cards · PRD-SR-03 Grounding Activity Cards · PRD-SR-05 Daily Unwind Worksheets | FREE-06 Kind Pause Card | MUS-06 Evening Unwind |
| Finding direction, creative | none | PRD-EA-01 Daily Emotional Check-in · PRD-EA-03 Emotion Identification Worksheets · PRD-PG-01 Values Discovery Workbook | FREE-08 Today's Values Step Card | none (chose Silence) |
| Struggling, little detail | **strong** (support first) | PRD-SR-05 Daily Unwind Worksheets · PRD-SR-03 Grounding Activity Cards · PRD-SC-04 Kindness-to-Self Cards (gentle only) | FREE-07 Evening Close-Down Sheet | none (no music chosen; no upsell) |

The current outputs, with explanations, are generated into `RECOMMENDATION_MAPPINGS.md` §F on every build.

## 5. Accessibility and UX requirements

- WCAG 2.2 AA:
  - full keyboard navigation
  - visible focus
  - labels associated with inputs
  - contrast ≥ 4.5:1
  - no time limits
  - motion reduced when `prefers-reduced-motion` is set
- Plain language at about reading age 11–12. Option labels stay short.
- Back and Skip are available on every question. Progress is saved in the session if the visitor navigates away.
- Mobile first. Tap targets ≥ 44 px.
- Audio previews never autoplay.

## 6. What the assessment never does

- It asks nothing about diagnoses, medication, suicide, self-harm, trauma, eating, substances or relationships, beyond what is shown above.
- It uses no clinical scales, items or criteria (PHQ-9, GAD-7 and so on; see Review §5).
- It never shows a number, chart or label describing the visitor's mental state.
- It never requires an email to see results.
- It never uses answers for ad targeting or sells them.

## 7. Data and analytics

| Data | Handling |
|---|---|
| Answers | Session memory only. If the visitor clicks "Save my results" with explicit consent, stored encrypted and deletable at any time. |
| Q-B12 answer | Never stored, even if results are saved. Only the routing outcome ("support shown first: yes/no") may be logged, in aggregate and anonymously. |
| Analytics | Aggregate and anonymous only: completion rate, drop-off by question, product click-through. No per-person wellbeing data. |
| Testing | A/B tests may vary copy and layout, **never** the support panel's visibility or content |

## 8. Launch checklist

- [ ] Clinical psychologist reviews Q-B12 wording, the immediate support card and the support panel
- [ ] Support numbers verified for each launch market (Review §6.3)
- [ ] Privacy notice and DPIA completed (special-category data consideration)
- [ ] Option labels on the site match `tools/kb/questions.py` exactly. Run `kb.selftest`.
- [ ] Accessibility audit (WCAG 2.2 AA)
- [ ] Usability test with 5–8 people, including at least one person who prefers not to write and one screen-reader user
- [ ] Copy reviewed against `SCIENTIFIC_AND_ETHICAL_REVIEW.md` §3.1 banned claims
