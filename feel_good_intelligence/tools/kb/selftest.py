"""Integrity checks and example personas for the knowledge base data."""
import sys, json, collections
from kb.concepts import CONCEPTS, DOMAINS
from kb.exercises import EXERCISES
from kb.questions import QUESTIONS, CATEGORIES
from kb.products import PRODUCTS, MUSIC, FREE
from kb.engine import recommend, parse_tags, NEEDS, GENTLE_PRODUCTS
from kb import website

def check():
    errs = []
    cids = {c["id"] for c in CONCEPTS}; eids = {e["id"] for e in EXERCISES}
    pids = {p["id"] for p in PRODUCTS}; mids = {m["id"] for m in MUSIC}; fids = {f["id"] for f in FREE}
    for c in CONCEPTS:
        errs += [f"{c['id']}: exercise {x} missing" for x in c["exercises"] if x not in eids]
        if c["domain"] not in DOMAINS: errs.append(f"{c['id']}: bad domain")
    for e in EXERCISES:
        errs += [f"{e['id']}: concept {x} missing" for x in e["concepts"] if x not in cids]
    for p in PRODUCTS:
        errs += [f"{p['id']}: concept {x} missing" for x in p["concepts"] if x not in cids]
        errs += [f"{p['id']}: exercise {x} missing" for x in p["exercises"] if x not in eids]
        errs += [f"{p['id']}: bundle {x} missing" for x in p["bundle"] if x not in pids | mids | fids]
        errs += [f"{p['id']}: need {x} missing" for x in p["needs"] if x not in NEEDS]
        if p["music"] and p["music"] not in mids: errs.append(f"{p['id']}: music missing")
    qids = [q["id"] for q in QUESTIONS]
    if len(qids) != len(set(qids)): errs.append("duplicate question ids")
    for q in QUESTIONS:
        for o in q["options"]:
            for t in parse_tags(o)[1]:
                k, _, v = t.partition(":")
                if k.startswith("N") and k not in NEEDS: errs.append(f"{q['id']}: bad need {k}")
    # website assessment set
    qi = {q["id"]: q for q in QUESTIONS}
    ws = website.FINAL_SET
    if not 8 <= len(ws) <= 12: errs.append("website set must have 8-12 questions")
    errs += [f"website: {x} missing" for x in ws if x not in qi]
    errs += [f"website: {x} not marked Essential" for x in ws if x in qi and qi[x]["essential"] != "Essential"]
    for label, fu in website.FOLLOW_UPS.items():
        if label not in [parse_tags(o)[0] for o in qi["Q-J01"]["options"]]: errs.append(f"website follow-up label {label!r} not in Q-J01")
        errs += [f"website follow-up {x} missing" for x in fu if x not in qi]
    for name, (ans, exp) in website.CASES.items():
        for k, v in ans.items():
            labels = [parse_tags(o)[0] for o in qi[k]["options"]]
            errs += [f"case {name}: {k} bad option {x!r}" for x in v if x not in labels]
        r = recommend(ans, QUESTIONS, PRODUCTS, MUSIC, FREE)
        ids = [x["product_id"] for x in r["products"]]
        if len(ids) > 3: errs.append(f"case {name}: more than 3 products")
        if r["support_level"] != exp["support"]: errs.append(f"case {name}: support {r['support_level']}")
        errs += [f"case {name}: expected {x}" for x in exp.get("must_include", []) if x not in ids]
        errs += [f"case {name}: unexpected {x}" for x in exp.get("must_exclude", []) if x in ids]
        if exp.get("gentle_only") and not set(ids) <= GENTLE_PRODUCTS: errs.append(f"case {name}: non-gentle product")
        if "music" in exp and r["music_experience"] != exp["music"]: errs.append(f"case {name}: music {r['music_experience']}")
    return errs

PERSONAS = {
  "Overthinking student": {"Q-A02": ["5–10 minutes"], "Q-B05": ["Most days"], "Q-D01": ["Most days"],
     "Q-D02": ["What might happen"], "Q-D10": ["Yes, a lot"], "Q-D11": ["Let them go"], "Q-B12": ["Mostly everyday ups and downs"],
     "Q-J01": ["A calmer, clearer mind"], "Q-H01": ["I love writing"], "Q-K01": ["A guided journal"], "Q-I01": ["Yes"],
     "Q-I02": ["Soft piano"], "Q-I03": ["While journaling"]},
  "Exhausted carer, no writing": {"Q-A02": ["Under 5 minutes"], "Q-A04": ["Caring for others"], "Q-B08": ["Almost none"],
     "Q-B01": ["Worn out", "Stretched thin"], "Q-E06": ["Almost never"], "Q-H01": ["I'd rather not write"], "Q-K01": ["Pocket cards"],
     "Q-B12": ["Things have felt heavy for a few weeks"], "Q-J01": ["More energy and less burnout"], "Q-I01": ["Yes"],
     "Q-I02": ["Nature sounds (rain, birds, waves)"], "Q-I03": ["To unwind in the evening"]},
  "Struggling to cope": {"Q-B12": ["I'm finding it hard to cope day to day"], "Q-B08": ["Very little"], "Q-J01": ["More rest and better wind-down"],
     "Q-K01": ["A guided journal"], "Q-A02": ["10–20 minutes"], "Q-I01": ["No, I prefer silence"]},
  "Creative routine builder": {"Q-H03": ["Yes, a lot"], "Q-J01": ["Building steady habits"], "Q-J02": ["Creative expression"],
     "Q-J03": ["I start strong then fade"], "Q-K01": ["Visual or creative pages"], "Q-A02": ["10–20 minutes"],
     "Q-F04": ["Building better habits"], "Q-I02": ["Lo-fi beats"], "Q-B12": ["Mostly everyday ups and downs"]},
}

if __name__ == "__main__":
    e = check()
    print("integrity errors:", e or "none")
    print("counts:", len(CONCEPTS), "concepts;", len(EXERCISES), "exercises;", len(QUESTIONS), "questions;", len(PRODUCTS), "products")
    print("questions per category:", dict(collections.Counter(q["cat"] for q in QUESTIONS)))
    print("essential:", sum(q["essential"] == "Essential" for q in QUESTIONS))
    for name, ans in PERSONAS.items():
        r = recommend(ans, QUESTIONS, PRODUCTS, MUSIC, FREE)
        print("\n##", name)
        print(json.dumps({k: r[k] for k in ["support_level", "profiles", "products", "free_resource", "music_experience", "conflicts"]}, ensure_ascii=False, indent=1)[:1800])
    sys.exit(1 if e else 0)
