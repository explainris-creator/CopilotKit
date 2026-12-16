# Customer Segmentation: seven flexible interest profiles

**Version:** 1.0 · **Status:** hand-written. The data lives in `tools/kb/engine.py` (PROFILES, NEED_PROFILE) and `tools/kb/products.py` (`profiles` per product). · **Last updated:** 2026-12-16

## 1. What a profile is, and is not

**A profile is:**
- A **flexible label for what someone is interested in right now**, used only to group products and write friendly results copy.
- **Co-existing:** a person can show up to 3 profiles at once.
- **Temporary:** the profile reflects today's answers. It can change next month.
- **Self-selected in effect:** it is driven only by what the person chose to tell us.

**A profile is not:**
- a personality type
- a diagnosis
- a risk group
- a prediction of behaviour
- a statement of what someone "needs" psychologically

**Status:** the seven profiles are a **Design hypothesis (tier 4)**. They have not been validated by cluster analysis or user research; see §5 for the plan to test them.

**How profiles are calculated:**
1. Each answer adds weight to needs (N01–N14) and sometimes directly to a profile.
2. Needs feed profiles through the NEED_PROFILE matrix.
3. Profiles are shown when they reach ≥ 35% of the top profile's score and are within 50% of it, up to a maximum of 3.

Full rules: `assessment/RECOMMENDATION_ENGINE.md` §4.

**Results copy rule.** Use "You might enjoy tools for…" or "Your answers point towards…". Never write "You are a…".

## 2. The seven profiles

### P1 The Overthinker: "a busy mind"
- **What it reflects:** going over the same thoughts, mental clutter, difficulty switching off or deciding.
- **Main needs:** N01 Mental clutter, N02 Repetitive thinking. Lighter: N07, N13.
- **Signals in the bank:**
  - Q-D01 and Q-D04 (looping without a plan)
  - Q-D05 (uncertainty)
  - Q-D11
  - Q-B05 (feeling mentally full)
  - Q-J01 "A calmer, clearer mind"
- **Products:**
  - Lead: PRD-MC-01 Brain Dump Journal, PRD-MC-02 Overthinking Reflection Workbook, PRD-RS-03 Bedtime Brain Dump
  - Also: PRD-MC-03, PRD-MC-04, PRD-SR-03
- **Free resource:** FREE-02 Notice-and-Name Pocket Card
- **Music:** MUS-01 Loosen the Loop, MUS-02 Quiet Desk
- **Messaging:**
  - Do: "tools to sort, park and let go of busy thoughts".
  - Don't: "stop your anxiety", "calm your racing mind for good".

### P2 The Emotionally Exhausted: "running on empty"
- **What it reflects:** low energy left for oneself, feeling worn out, needs going unmet.
- **Main needs:** N04 Emotional exhaustion. Lighter: N13, N06, N05, N03, N14.
- **Signals:**
  - Q-B08 (very little energy)
  - Q-B01 "Worn out"
  - Q-E06 (rarely looking after own needs)
  - Q-J01 "More energy and less burnout"
- **Products:**
  - Lead: PRD-SC-04 Kindness-to-Self Cards, PRD-EA-04 Emotional Needs Journal, PRD-RS-04 Rest and Recovery Tracker
  - Also: PRD-SC-01
- **Free resource:** FREE-06 Kind Pause Card
- **Music:** MUS-04 Warm Light, MUS-06 Evening Unwind
- **Messaging:**
  - Do: "small, low-effort ways to refill".
  - Don't: "beat burnout" or any clinical burnout language.
- **Care rule:** this profile often appears alongside a soft support signal. The engine automatically:
  - favours products of 5 minutes or less
  - de-prioritises products that adapt therapy techniques

### P3 The Busy Achiever: "too much on the plate"
- **What it reflects:** a heavy load, rushing, high standards, difficulty balancing responsibilities.
- **Main needs:** N14 Balancing responsibilities, N03 Everyday stress. Lighter: N01, N06, N13.
- **Signals:**
  - Q-C01 and Q-C06 (rushing)
  - Q-C04 (balance)
  - Q-E04 (being hard on oneself to stay motivated)
  - Q-E07 (getting things just right)
  - Q-J01 "Better balance between work and life"
- **Products:**
  - Lead: PRD-SR-01 Everyday Stress Reflection, PRD-MC-05 Mental Clutter Reset, PRD-SC-05 Personal Boundaries Reflection
  - Also: PRD-SR-02, PRD-PG-03
- **Free resource:** FREE-01 One-Page Mind Unload, FREE-03 Load and Lift Scale
- **Music:** MUS-02 Quiet Desk, MUS-03 Five-Minute Reset
- **Messaging:**
  - Do: "quick resets that fit into a full day".
  - Don't: "be more productive". That language reinforces overwork.
- **Care rule:** never imply that the person's stress is their own fault (CON-ST-01 limitations).

### P4 The Rest Seeker: "can't switch off"
- **What it reflects:** difficulty relaxing, poor wind-down, wanting rest that actually restores.
- **Main needs:** N07 Difficulty relaxing, N13 Need for intentional rest. Lighter: N02, N03.
- **Signals:**
  - Q-G01 (hard to relax)
  - Q-G02 (waking tired)
  - Q-A09 (hard to switch off in the evening)
  - Q-D11 "Switch off at night"
  - Q-J01 "More rest and better wind-down"
- **Products:**
  - Lead: PRD-SR-05 Daily Unwind Worksheets, PRD-RS-01 Nightly Reflection Journal, PRD-SR-04 Personal Relaxation Planner
  - Also: PRD-RS-02, PRD-RS-05
- **Free resource:** FREE-07 Evening Close-Down Sheet
- **Music:** MUS-06 Evening Unwind, MUS-07 Night Harbour
- **Messaging:**
  - Do: "gentle evening routines".
  - Don't: "cure insomnia" or "sleep better guaranteed". No sleep claims.
- **Care rule:** sleep red flags are signposted to a GP (see PRD-RS-02).

### P5 The Creative Explorer: "express it"
- **What it reflects:** enjoying drawing, colour, collage or free writing; wanting play and self-expression.
- **Main needs:** N11 Need for self-expression. Lighter: N12, N05.
- **Signals:**
  - Q-H03 (creative activities)
  - Q-H02 "Drawing or mapping"
  - Q-K01 "Visual or creative pages"
  - Q-B11 "Space to express them"
  - Q-J01 "Expressing myself creatively"
- **Products:**
  - Lead: PRD-EA-05 Personal Reflection Cards
  - Also: PRD-EA-03 (visual), PRD-EA-02, PRD-PG-01, PRD-PG-05
- **Free resource:** FREE-05 Feeling Words Starter Sheet
- **Music:** MUS-02 Quiet Desk, MUS-09 Bright Steps
- **Messaging:**
  - Do: "creative pages to explore how you feel".
  - Don't: "art therapy". That is a regulated profession in some markets.
- **Gap:** only one product leads with this profile. The catalogue needs 2–3 more visual-first products (see `reports/PROJECT_COMPLETION_REPORT.md`).

### P6 The Self-Discovery Seeker: "understand myself"
- **What it reflects:** curiosity about emotions, values, strengths and direction.
- **Main needs:** N08 Lack of direction, N12 Personal growth, N05 Identifying emotions. Lighter: N06.
- **Signals:**
  - Q-F01 (clarity about what matters)
  - Q-F03 (drawn to learning about oneself)
  - Q-F04
  - Q-B02 (putting feelings into words)
  - Q-J01 "Understanding myself better"
- **Products:**
  - Lead: PRD-PG-01 Values Discovery Workbook, PRD-EA-01 Daily Emotional Check-in, PRD-EA-03 Emotion Identification Worksheets, PRD-SC-02 Personal Strengths Workbook
  - Also: PRD-EA-02, PRD-PG-05
- **Free resource:** FREE-08 Today's Values Step Card
- **Music:** MUS-02 Quiet Desk, or none
- **Messaging:**
  - Do: "explore what matters to you".
  - Don't: "discover your true self" or "personality insights". The brand makes no trait claims.

### P7 The Routine Builder: "steady habits"
- **What it reflects:** wanting structure, starting strong then fading, routines that survive busy weeks.
- **Main needs:** N09 Poor daily routines, N10 Difficulty maintaining habits.
- **Signals:**
  - Q-J03 (start strong then fade)
  - Q-A08 "Remembering"
  - Q-A01 (unpredictable days)
  - Q-F04 "Building better habits"
  - Q-J01 "Building steady habits"
- **Products:**
  - Lead: PRD-PG-04 Habit Reflection Tracker, PRD-PG-02 Personal Goals Planner, PRD-PG-03 Small Wins Journal
  - Also: PRD-RS-02
- **Free resource:** FREE-08 Today's Values Step Card
- **Music:** MUS-09 Bright Steps
- **Messaging:**
  - Do: "small steps you can restart any time".
  - Don't: "never break the chain" or "21 days to a new you". The brand uses no streaks and makes no fixed-days habit claims.

## 3. Common combinations

| Combination | Typical situation | Engine behaviour | Suggested bundle |
|---|---|---|---|
| P1 + P4 | Busy mind at night | Bedtime products rise | PRD-RS-03 + PRD-MC-01 + MUS-07 |
| P2 + P4 | Exhausted and not resting | Low-effort, short products | PRD-SC-04 + PRD-SR-03 + MUS-06 |
| P3 + P1 | Overloaded and looping | Sorting and boundary tools | PRD-MC-05 + PRD-SC-05 |
| P6 + P5 | Curious and creative | Visual reflection | PRD-EA-03 + PRD-PG-01 |
| P7 + P3 | Busy and wants structure | Short planners | PRD-PG-04 + PRD-MC-05 |
| P2 + soft support | Things feel heavy | Support shown with results; therapy-adapting products de-prioritised | PRD-SC-04 + PRD-SR-03 |

## 4. Segmentation rules

1. **No profile is required.** If no profile reaches the display threshold, the results say "Here are a few gentle places to start" and show the top-matching products.
2. **The support level overrides profiles.** With a strong support signal, profiles are still shown softly, but support information comes first and only gentle products are offered.
3. **Preferences override profiles.** Format, time and writing preferences (Q-K01, Q-A02, Q-H01) shape which products are shown more than the profile does.
4. **No demographic targeting.** Age, gender, income and location are not used in profiles. Audience editions (e.g. students) are chosen by the person, not inferred.
5. **No retargeting with profile labels.** Profile names are not used in ads or emails unless the person opts in.

## 5. Validation plan

| Step | Method | Success signal |
|---|---|---|
| 1 | Card-sort study (n ≈ 20): do people recognise themselves in the descriptions and choose 1–3? | ≥ 70% choose a profile that matches the engine result |
| 2 | Beta assessment (n ≈ 200, consented): profile distribution and co-occurrence | No profile is shown to < 3% or > 50% of people; combinations make sense |
| 3 | Post-purchase feedback: "Did the suggestions fit?" | ≥ 60% "mostly" or "very well" |
| 4 | Revisit the NEED_PROFILE weights and log the changes | Changelog entry with before and after values |

Until step 2 is done, profile frequencies and "most customers are…" statements must not appear in marketing.
