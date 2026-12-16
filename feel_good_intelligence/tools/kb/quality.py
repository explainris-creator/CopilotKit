"""Internal pre-launch quality review of the 30 blueprints (spec stage, before visual design).
Criteria (1–5): relevance, clarity, usefulness, ease, originality, accessibility, readability, safety, alignment.
Readability is scored on the design specification only; re-score after layout.
Pass rule: total >= 36/45, no criterion < 3, safety >= 4; clinical-review flags must be cleared before launch."""

CRITERIA = ["Psychological relevance", "Clarity", "Practical usefulness", "Ease of completion", "Originality",
            "Accessibility", "Visual readability (spec)", "Safety", "Alignment with stated needs"]

SCORES = {
    "PRD-MC-01": (4, 5, 5, 5, 4, 4, 4, 5, 5, "Simple and high-utility. Originality: the brain-dump format is generic, but the sort key and prompts are original."),
    "PRD-MC-02": (5, 4, 5, 4, 4, 3, 4, 4, 5, "Strong conceptual base. Writing load is moderate, so add a tick-box route. Clinical review before launch."),
    "PRD-MC-03": (5, 4, 4, 4, 4, 4, 4, 4, 4, "Revised v1.1: quick route (2 sheets), filled example, tick-box habits (ease 3→4, accessibility 3→4). Still technique-heavy. Clinical review."),
    "PRD-MC-04": (4, 4, 5, 4, 4, 4, 4, 5, 4, "Useful structure; keep the page time limits to avoid over-deliberation."),
    "PRD-MC-05": (4, 5, 5, 5, 4, 5, 5, 5, 5, "Very low burden; ideal entry product."),
    "PRD-EA-01": (4, 5, 4, 5, 4, 5, 5, 5, 5, "Light-touch tracking is aligned with WHO engagement evidence; includes a pause-if-worse rule."),
    "PRD-EA-02": (4, 4, 4, 4, 4, 4, 4, 4, 4, "Revised v1.1: quick-entry tick-box strip and filled example added (ease 3→4, accessibility 3→4). Still the most writing-based EA product."),
    "PRD-EA-03": (4, 5, 4, 5, 4, 5, 5, 4, 5, "Visual-first and accessible; body-symptom caution included."),
    "PRD-EA-04": (4, 4, 4, 4, 4, 4, 4, 4, 4, "Good feeling-to-need-to-action logic; safety signpost for needs involving safety."),
    "PRD-EA-05": (3, 5, 3, 5, 4, 5, 5, 5, 4, "Light and enjoyable; lower depth by design."),
    "PRD-SR-01": (5, 4, 5, 4, 4, 4, 4, 5, 5, "Well-grounded; structural-stress caveat present."),
    "PRD-SR-02": (4, 4, 4, 4, 4, 4, 4, 5, 4, "Time-limited log avoids excessive self-monitoring."),
    "PRD-SR-03": (5, 5, 5, 5, 4, 5, 5, 5, 5, "Grounding is a component of WHO-tested programmes; card format is untested but low-risk."),
    "PRD-SR-04": (4, 4, 5, 4, 4, 4, 4, 4, 4, "Taster approach respects individual differences; physical cautions included."),
    "PRD-SR-05": (4, 5, 4, 5, 4, 5, 5, 5, 4, "Simple transition ritual."),
    "PRD-SC-01": (5, 4, 4, 4, 4, 4, 4, 4, 5, "Gentle-start design addresses fears of compassion. Clinical review."),
    "PRD-SC-02": (4, 4, 4, 4, 4, 4, 4, 4, 4, "Specific-evidence approach; normalises awkwardness."),
    "PRD-SC-03": (5, 4, 4, 4, 4, 4, 4, 4, 4, "Revised v1.1: quick route, tick-box options and a filled example (ease 3→4, accessibility 3→4). Adapts therapy techniques; self-harm signpost. Clinical review."),
    "PRD-SC-04": (4, 5, 4, 5, 4, 5, 5, 5, 5, "Very low burden; good for low-energy users."),
    "PRD-SC-05": (4, 4, 5, 4, 4, 4, 4, 4, 4, "Abuse-safety signposting is essential and included. Clinical review recommended."),
    "PRD-PG-01": (5, 4, 5, 4, 4, 4, 4, 5, 5, "Values work is part of DWM; original list and layout."),
    "PRD-PG-02": (4, 4, 5, 4, 4, 4, 4, 5, 4, "Restart plan and gap-tolerant grid reduce all-or-nothing thinking."),
    "PRD-PG-03": (4, 5, 4, 5, 4, 4, 5, 5, 4, "'I got through today' counts, which prevents forced positivity."),
    "PRD-PG-04": (4, 5, 5, 5, 4, 5, 5, 5, 5, "No streak counters; weekly tracking."),
    "PRD-PG-05": (3, 4, 4, 4, 4, 4, 4, 5, 4, "Broad themes; lower specificity by design."),
    "PRD-RS-01": (4, 5, 4, 5, 4, 4, 5, 5, 4, "Use earlier in the evening, not in bed; no sleep claims."),
    "PRD-RS-02": (4, 4, 5, 4, 4, 4, 4, 5, 5, "GP signposting for sleep red flags included."),
    "PRD-RS-03": (3, 5, 4, 5, 4, 4, 5, 5, 5, "Evidence is emerging (single studies). Claim language must stay cautious."),
    "PRD-RS-04": (4, 4, 5, 4, 4, 4, 4, 5, 4, "Includes micro-rest options for carers."),
    "PRD-RS-05": (3, 4, 4, 4, 4, 4, 4, 5, 4, "Mixed evidence for digital detox; balanced, not abstinence-based, framing."),
}
