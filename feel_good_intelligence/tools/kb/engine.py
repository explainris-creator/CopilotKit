"""Rule-based personalisation engine: reference implementation.

Mirrors assessment/RECOMMENDATION_ENGINE.md and assessment/RECOMMENDATION_SCHEMA.json.
Design rules:
  * Scores are PREFERENCE-MATCH scores for products. They are never clinical scores and
    are never shown to users as numbers about themselves.
  * Profiles are flexible labels that can co-exist (up to 3), not personality types.
  * Support signposting is ALWAYS present; S:strong moves it to the top and limits
    recommendations to gentle, low-demand products.
"""
from collections import defaultdict

NEEDS = {
    "N01": "Mental clutter",
    "N02": "Repetitive thinking",
    "N03": "Everyday stress",
    "N04": "Emotional exhaustion",
    "N05": "Difficulty identifying emotions",
    "N06": "Self-criticism",
    "N07": "Difficulty relaxing",
    "N08": "Lack of personal direction",
    "N09": "Poor daily routines",
    "N10": "Difficulty maintaining habits",
    "N11": "Need for self-expression",
    "N12": "Desire for personal growth",
    "N13": "Need for intentional rest",
    "N14": "Difficulty balancing responsibilities and personal time",
}

PROFILES = {
    "P1": "The Overthinker",
    "P2": "The Emotionally Exhausted",
    "P3": "The Busy Achiever",
    "P4": "The Rest Seeker",
    "P5": "The Creative Explorer",
    "P6": "The Self-Discovery Seeker",
    "P7": "The Routine Builder",
}

# need -> profile weights (0..1)
NEED_PROFILE = {
    "N01": {"P1": 1.0, "P3": 0.4},
    "N02": {"P1": 1.0, "P4": 0.2},
    "N03": {"P3": 0.8, "P4": 0.3, "P2": 0.3},
    "N04": {"P2": 1.0},
    "N05": {"P6": 0.7, "P2": 0.3, "P5": 0.2},
    "N06": {"P2": 0.4, "P3": 0.3, "P6": 0.3},
    "N07": {"P4": 1.0, "P1": 0.3},
    "N08": {"P6": 0.8, "P7": 0.2},
    "N09": {"P7": 1.0},
    "N10": {"P7": 1.0},
    "N11": {"P5": 1.0},
    "N12": {"P6": 0.8, "P5": 0.4},
    "N13": {"P4": 1.0, "P2": 0.5, "P1": 0.3, "P3": 0.3},
    "N14": {"P3": 1.0, "P2": 0.3},
}

WEIGHTS = dict(need=0.45, format=0.20, time=0.15, profile=0.10, constraint=0.10)
PROFILE_SHOW_MIN = 0.35      # minimum normalised profile score to display
PROFILE_SHOW_GAP = 0.50      # show profiles within this gap of the top profile
MAX_PROFILES = 3
MAX_PRODUCTS = 3
NEED_FLOOR = 3.0           # minimum normalisation denominator per need
NEED_GATE = 0.10           # a product needs at least one expressed need at or above this level
MAX_PER_COLLECTION = 2
WRITING_HEAVY_FORMATS = {"journal"}
GENTLE_PRODUCTS = {"PRD-SR-03", "PRD-SC-04", "PRD-EA-01", "PRD-EA-05", "PRD-MC-05", "PRD-SR-05", "PRD-RS-01"}
TIME_OF = {"2": 2, "5": 5, "10": 10, "20": 20}


def parse_tags(label_with_tags):
    label, _, tagstr = label_with_tags.partition("|")
    tags = [t for t in tagstr.split(",") if t]
    return label, tags


def need_maxima(questions):
    """Maximum achievable raw score per need, for normalisation."""
    mx = defaultdict(float)
    for q in questions:
        if q["fmt"] == "text":
            continue
        per_opt = []
        for o in q["options"]:
            _, tags = parse_tags(o)
            w = defaultdict(float)
            for t in tags:
                k, _, v = t.partition(":")
                if k.startswith("N"):
                    w[k] += float(v)
            per_opt.append(w)
        limit = {"multi": 99, "multi2": 2, "multi3": 3}.get(q["fmt"], 1)
        for n in NEEDS:
            vals = sorted((w.get(n, 0) for w in per_opt), reverse=True)
            mx[n] += sum(vals[:limit])
    return mx


FORMAT_LABELS = {
    "journal": "guided journal", "worksheet": "worksheets", "short_sheet": "short sheets", "cards": "cards",
    "planner": "planner", "tracker": "tracker", "calendar": "calendar", "visual": "visual pages",
    "audio_qr": "with an audio link", "bedtime": "for bedtime", "7day": "7 days", "30day": "30 days",
}


def format_text(formats):
    return ", ".join(FORMAT_LABELS.get(f, f) for f in formats)


def time_minutes(product_time):
    import re
    nums = [int(x) for x in re.findall(r"\d+", product_time.split("+")[0])]
    return min(nums) if nums else 5


def recommend(answers, questions, products, music, free):
    """answers: {question_id: [option_label, ...]}. Returns a recommendation dict."""
    qindex = {q["id"]: q for q in questions}
    raw = defaultdict(float)
    direct_prof = defaultdict(float)
    formats, times, musics, cons, support = [], [], [], set(), "none"
    # Style and content-module choices (gender extension, category L). Pass-through only:
    # they never change need scores or product picks; they shape wording, examples and inserts.
    style, modules = defaultdict(list), []
    reasons = defaultdict(list)          # need -> [question text snippets]
    for qid, chosen in answers.items():
        q = qindex[qid]
        if q["fmt"] == "text":
            continue
        opts = {parse_tags(o)[0]: parse_tags(o)[1] for o in q["options"]}
        for label in chosen:
            for t in opts.get(label, []):
                k, _, v = t.partition(":")
                if k.startswith("N"):
                    raw[k] += float(v)
                    # short answers such as "Most days" need the question for context
                    reasons[k].append(f"“{label}” to “{q['text']}”" if len(label) < 15 else f"“{label}”")
                elif k.startswith("P"):
                    direct_prof[k] += float(v)
                elif k == "F":
                    formats.append((qid, v))
                elif k == "T":
                    times.append((qid, int(v)))
                elif k == "M":
                    musics.append(v)
                elif k == "X":
                    cons.add(v)
                elif k == "S":
                    support = "strong" if v == "strong" or support == "strong" else "soft"
                elif k in ("W", "C", "LG"):
                    style[{"W": "wording", "C": "connection", "LG": "language"}[k]].append(v)
                elif k == "L":
                    modules.append(v)
    mx = need_maxima([qindex[q] for q in answers])   # normalise over the questions actually asked
    # Denominator floor: one light signal (weight 1) should not count as a full-strength need
    # just because few asked questions touch that need.
    need = {n: (min(1.0, raw[n] / max(mx[n], NEED_FLOOR)) if mx[n] else 0.0) for n in NEEDS}

    # ---- conflict handling ----
    conflicts = []
    fmt_pref = [f for _, f in formats]
    k01 = [f for qid, f in formats if qid == "Q-K01"]
    if "no_writing" in cons and "journal" in fmt_pref:
        conflicts.append("Writing preference conflict: the explicit format choice (Q-K01) wins; otherwise avoid writing-heavy formats.")
        if not (k01 and k01[0] == "journal"):
            fmt_pref = [f for f in fmt_pref if f != "journal"]
        else:
            cons.discard("no_writing")
    time_budget = min([t for _, t in times], default=10)
    if "low_energy" in cons and time_budget >= 10:
        conflicts.append("Low energy reported alongside a larger time budget: shorter, low-effort options are favoured.")
        time_budget = 5
    if support == "strong":
        conflicts.append("Support signposting shown first; recommendations limited to gentle, low-demand products.")

    # ---- profiles ----
    prof = defaultdict(float)
    for n, s in need.items():
        for p, w in NEED_PROFILE[n].items():
            prof[p] += s * w
    for p, v in direct_prof.items():
        prof[p] += 0.25 * v
    top = max(prof.values()) if prof else 0
    pnorm = {p: (v / top if top else 0) for p, v in prof.items()}
    shown = [p for p, v in sorted(pnorm.items(), key=lambda kv: -kv[1])
             if v >= PROFILE_SHOW_MIN and v >= 1 - PROFILE_SHOW_GAP][:MAX_PROFILES]

    # ---- products ----
    any_need = max(need.values()) >= NEED_GATE
    scored = []
    for pr in products:
        if support == "strong" and pr["id"] not in GENTLE_PRODUCTS:
            continue
        ns = [need[n] for n in pr["needs"]]
        need_s = (0.6 * ns[0] + 0.4 * (sum(ns[1:]) / len(ns[1:]))) if len(ns) > 1 else ns[0]
        if any_need and max(ns) < NEED_GATE:
            continue   # never recommend a product for a need the person did not express
        fmt_s = 1.0 if set(pr["formats"]) & set(fmt_pref) else (0.4 if not fmt_pref else 0.0)
        t = time_minutes(pr["time"])
        time_s = 1.0 if t <= time_budget else max(0.0, 1 - (t - time_budget) / 15)
        prof_s = max([pnorm.get(p, 0) for p in pr["profiles"]] + [0])
        cons_s = 1.0
        if "no_writing" in cons and set(pr["formats"]) <= WRITING_HEAVY_FORMATS | {"7day", "30day", "bedtime"}:
            cons_s = 0.0
        elif "no_writing" in cons and set(pr["formats"]) & WRITING_HEAVY_FORMATS:
            cons_s = min(cons_s, 0.4)   # mixed formats that still involve journalling
        if ("low_energy" in cons or "low_time" in cons) and t > max(time_budget, 5):
            cons_s = min(cons_s, 0.3)
        if support == "soft" and pr.get("review") == "Recommended":
            cons_s = min(cons_s, 0.5)   # technique-heavy products are de-prioritised when things feel heavy
        if "print_limited" in cons and pr["pages"] > 14:
            cons_s = min(cons_s, 0.5)
        score = (WEIGHTS["need"] * need_s + WEIGHTS["format"] * fmt_s + WEIGHTS["time"] * time_s
                 + WEIGHTS["profile"] * prof_s + WEIGHTS["constraint"] * cons_s)
        scored.append((score, pr))
    scored.sort(key=lambda x: -x[0])
    picks, per_col = [], defaultdict(int)
    for score, pr in scored:
        if per_col[pr["collection"]] >= MAX_PER_COLLECTION:
            continue
        if score < 0.25:
            break
        picks.append((score, pr))
        per_col[pr["collection"]] += 1
        if len(picks) == MAX_PRODUCTS:
            break

    # ---- explanation per product ----
    out_products = []
    for score, pr in picks:
        top_need = max(pr["needs"], key=lambda n: need[n])
        why = reasons.get(top_need, [])[:2]
        variant = []
        if "no_imagery" in cons:
            variant.append("use non-imagery alternatives")
        if "no_breathing" in cons:
            variant.append("omit breathing elements")
        if "large_print" in fmt_pref:
            variant.append("large print")
        if "sc_gentle" in cons and pr["collection"] == "SC":
            variant.append("gentle-start version")
        out_products.append(dict(
            product_id=pr["id"], name=pr["name"], match=round(score, 2),
            explanation=((f"You answered {why[0]}, so this focuses on {NEEDS[top_need].lower()}. " if why
                          else f"This focuses on {NEEDS[top_need].lower()}. ")
                         + f"Format: {format_text(pr['formats'])}. Time needed: {pr['time'].lower()}."),
            variants=variant))

    # ---- free resource ----
    free_pick = max(free, key=lambda f: sum(need[n] for n in f["needs"]))
    # ---- music ----
    music_pick = None
    # Under strong support, music is offered only when the person asked for a music style (never an upsell).
    if "silence" not in musics and not (support == "strong" and not musics):
        def mscore(m):
            s = sum(1 for t in musics if t in m["tags"])
            if "no_breathing" in cons and "breath_paced" in m["tags"]:
                s -= 5
            linked = [pr.get("music") for _, pr in picks]
            return s + (0.5 if m["id"] in linked else 0)
        music_pick = max(music, key=mscore)

    return dict(
        support_level=support,
        support_first=(support == "strong"),
        needs={n: round(v, 2) for n, v in sorted(need.items(), key=lambda kv: -kv[1]) if v > 0},
        profiles=[dict(id=p, name=PROFILES[p], strength=round(pnorm[p], 2)) for p in shown],
        products=out_products,
        free_resource=dict(id=free_pick["id"], name=free_pick["name"]),
        music_experience=(dict(id=music_pick["id"], name=music_pick["name"]) if music_pick else None),
        conflicts=conflicts,
        constraints=sorted(cons),
        style_preferences={k: sorted(set(v)) for k, v in style.items()},
        content_modules=sorted(set(modules)),
        disclaimer=("These suggestions are based on the preferences you shared. They are not a "
                    "psychological assessment or diagnosis."),
    )
