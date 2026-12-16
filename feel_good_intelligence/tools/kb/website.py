"""The live website assessment: 12 essential questions chosen from the bank, in display order.

Canonical source for assessment/FINAL_WEBSITE_ASSESSMENT.md (hand-written) and checked by kb.selftest.
Changing this list requires updating that document and logging the change in KNOWLEDGE_CHANGELOG.md.
"""

FINAL_SET = [
    "Q-J01",  # 1 main focus for the month (strongest need and profile signal)
    "Q-A02",  # 2 realistic daily time
    "Q-B08",  # 3 energy at the end of the day (low-energy constraint)
    "Q-D01",  # 4 repetitive thinking
    "Q-C01",  # 5 everyday load
    "Q-B12",  # 6 support check (routing only; never scored)
    "Q-E01",  # 7 inner voice after a mistake
    "Q-G01",  # 8 ease of relaxing
    "Q-F01",  # 9 clarity about what matters
    "Q-H01",  # 10 writing preference
    "Q-K01",  # 11 preferred format
    "Q-I02",  # 12 sound preference (includes Silence)
]

# Optional follow-up (max 2), offered only if the person taps "Tell me more" after Q-J01.
FOLLOW_UPS = {
    "A calmer, clearer mind": ["Q-D11", "Q-D03"],
    "More energy and less burnout": ["Q-E06", "Q-C02"],
    "Better balance between work and life": ["Q-C04", "Q-C11"],
    "More rest and better wind-down": ["Q-A09", "Q-G02"],
    "Expressing myself creatively": ["Q-H03", "Q-H02"],
    "Understanding myself better": ["Q-B02", "Q-F03"],
    "Building steady habits": ["Q-J03", "Q-A08"],
}

# Regression cases for the 12-question set: expected product IDs must appear in the top 3.
CASES = {
    "Student overthinker": (
        {"Q-J01": ["A calmer, clearer mind"], "Q-A02": ["10–20 minutes"], "Q-B08": ["Some"], "Q-D01": ["Most days"],
         "Q-C01": ["Often"], "Q-B12": ["Mostly everyday ups and downs"], "Q-E01": ["Fairly, but firmly"], "Q-G01": ["Hard"],
         "Q-F01": ["Somewhat clear"], "Q-H01": ["I love writing"], "Q-K01": ["A guided journal"], "Q-I02": ["Soft piano", "Lo-fi beats"]},
        {"support": "none", "must_include": ["PRD-MC-02"]}),
    "Tired parent, no writing": (
        {"Q-J01": ["More energy and less burnout"], "Q-A02": ["Under 5 minutes"], "Q-B08": ["Almost none"], "Q-D01": ["Sometimes"],
         "Q-C01": ["Most days"], "Q-B12": ["Things have felt heavy for a few weeks"], "Q-E01": ["Quite harshly"], "Q-G01": ["Very hard"],
         "Q-F01": ["Somewhat clear"], "Q-H01": ["I'd rather not write"], "Q-K01": ["Pocket cards"], "Q-I02": ["Nature sounds (rain, birds, waves)"]},
        {"support": "soft", "must_include": ["PRD-SC-04"], "must_exclude": ["PRD-SC-03", "PRD-MC-03"]}),
    "Finding direction, creative": (
        {"Q-J01": ["Understanding myself better"], "Q-A02": ["More than 20 minutes"], "Q-B08": ["Plenty"], "Q-D01": ["Rarely"],
         "Q-C01": ["Sometimes"], "Q-B12": ["Mostly everyday ups and downs"], "Q-E01": ["Kindly, like a friend would"], "Q-G01": ["Usually okay"],
         "Q-F01": ["Not clear at all"], "Q-H01": ["Short notes are fine"], "Q-K01": ["Visual or creative pages"], "Q-I02": ["Silence"]},
        {"support": "none", "must_include": ["PRD-PG-01"], "music": None}),
    "Struggling, little detail": (
        {"Q-J01": ["More rest and better wind-down"], "Q-A02": ["5–10 minutes"], "Q-B08": ["Very little"], "Q-D01": ["Often"],
         "Q-C01": ["Most days"], "Q-B12": ["I'm finding it hard to cope day to day"], "Q-E01": ["Very harshly"], "Q-G01": ["Very hard"],
         "Q-F01": ["Not very clear"], "Q-H01": ["I prefer ticking or circling"], "Q-K01": ["Short worksheets"]},
        {"support": "strong", "gentle_only": True, "music": None}),
}
