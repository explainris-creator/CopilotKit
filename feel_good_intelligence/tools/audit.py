"""Stage 8 audit: structure, counts, cross-references and an originality scan.

Run from the feel_good_intelligence folder:  python3 -I tools/audit.py
The originality scan needs the git-ignored source text in source_books/_plain (skipped if absent).
"""
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from kb.concepts import CONCEPTS  # noqa: E402
from kb.exercises import EXERCISES  # noqa: E402
from kb.questions import QUESTIONS  # noqa: E402
from kb.products import PRODUCTS, MUSIC, FREE  # noqa: E402
from kb.selftest import check  # noqa: E402

REQUIRED = [
    "CLAUDE.md", "README.md", "source_books/SOURCE_VERIFICATION.md",
    "knowledge_base/MASTER_PSYCHOLOGICAL_KNOWLEDGE.md", "knowledge_base/CONCEPT_LIBRARY.md",
    "knowledge_base/EXERCISE_LIBRARY.md", "knowledge_base/SOURCE_TRACEABILITY.md",
    "knowledge_base/PRINTABLE_GENERATION_GUIDELINES.md", "knowledge_base/KNOWLEDGE_CHANGELOG.md",
    "research/LITERATURE_ANALYSIS.md", "research/UNIFIED_PSYCHOLOGICAL_FRAMEWORK.md",
    "research/NEEDS_FRAMEWORK.md", "research/SCIENTIFIC_AND_ETHICAL_REVIEW.md",
    "assessment/ORIGINAL_QUESTION_BANK.xlsx", "assessment/CUSTOMER_SEGMENTATION.md",
    "assessment/RECOMMENDATION_ENGINE.md", "assessment/FINAL_WEBSITE_ASSESSMENT.md",
    "assessment/RECOMMENDATION_SCHEMA.json",
    "product_intelligence/PRODUCT_CATALOGUE.xlsx", "product_intelligence/PRODUCT_QUALITY_SCORECARD.md",
    "reports/EXECUTIVE_SUMMARY.md", "reports/PROJECT_COMPLETION_REPORT.md",
]
HAND = ["CLAUDE.md", "README.md", "knowledge_base/PRINTABLE_GENERATION_GUIDELINES.md", "knowledge_base/KNOWLEDGE_CHANGELOG.md",
        "research/LITERATURE_ANALYSIS.md", "research/UNIFIED_PSYCHOLOGICAL_FRAMEWORK.md", "research/SCIENTIFIC_AND_ETHICAL_REVIEW.md",
        "assessment/CUSTOMER_SEGMENTATION.md", "assessment/RECOMMENDATION_ENGINE.md", "assessment/FINAL_WEBSITE_ASSESSMENT.md",
        "reports/EXECUTIVE_SUMMARY.md", "reports/PROJECT_COMPLETION_REPORT.md"]


def words(t):
    return re.findall(r"[a-z']+", t.lower())


def main():
    problems, notes = [], []
    for f in REQUIRED:
        if not os.path.exists(os.path.join(ROOT, f)):
            problems.append(f"missing file: {f}")
    for j in glob.glob(os.path.join(ROOT, "assessment", "*.json")):
        try:
            json.load(open(j))
        except Exception as e:  # noqa: BLE001
            problems.append(f"bad JSON {j}: {e}")
    try:
        import openpyxl
        wb = openpyxl.load_workbook(os.path.join(ROOT, "assessment/ORIGINAL_QUESTION_BANK.xlsx"), read_only=True)
        rows = wb["Question Bank"].max_row - 1
        notes.append(f"question bank xlsx rows: {rows}")
        if rows != len(QUESTIONS):
            problems.append(f"xlsx rows {rows} != {len(QUESTIONS)} questions")
        wb2 = openpyxl.load_workbook(os.path.join(ROOT, "product_intelligence/PRODUCT_CATALOGUE.xlsx"), read_only=True)
        notes.append(f"catalogue sheets: {wb2.sheetnames}; products rows: {wb2['Catalogue'].max_row - 1}")
    except Exception as e:  # noqa: BLE001
        problems.append(f"xlsx check failed: {e}")
    bps = glob.glob(os.path.join(ROOT, "product_intelligence/PRODUCT_BLUEPRINTS/PRD-*.md"))
    notes.append(f"blueprints: {len(bps)}; templates: {len(glob.glob(os.path.join(ROOT, 'product_intelligence/EXERCISE_TEMPLATES/[A-Z][A-Z]_*.md')))}")
    if len(bps) != 30:
        problems.append(f"expected 30 blueprints, found {len(bps)}")
    notes.append(f"counts: {len(CONCEPTS)} concepts, {len(EXERCISES)} exercises, {len(QUESTIONS)} questions, "
                 f"{len(PRODUCTS)} products, {len(MUSIC)} music, {len(FREE)} free")
    problems += [f"selftest: {e}" for e in check()]
    # cross-references in hand-written docs
    ids = ({c["id"] for c in CONCEPTS} | {e["id"] for e in EXERCISES} | {q["id"] for q in QUESTIONS}
           | {p["id"] for p in PRODUCTS} | {m["id"] for m in MUSIC} | {f["id"] for f in FREE})
    pat = re.compile(r"\b(CON-[A-Z]{2}-\d{2}|EX-[A-Z]{2}-\d{2}|Q-[A-K]\d{2}|PRD-[A-Z]{2}-\d{2}|MUS-\d{2}|FREE-\d{2})\b")
    for f in HAND:
        p = os.path.join(ROOT, f)
        if os.path.exists(p):
            bad = sorted({m for m in pat.findall(open(p).read()) if m not in ids})
            if bad:
                problems.append(f"{f}: unknown IDs {bad}")
    # originality scan: shared 8-word sequences between brand outputs and source text
    src_files = glob.glob(os.path.join(ROOT, "source_books/_plain/*.clean.txt"))
    # Gender extension: downloaded source text (git-ignored) is scanned too.
    src_files += glob.glob(os.path.join(ROOT, "source_books/gender_research/_sources/txt/*.txt"))
    if not src_files:
        notes.append("originality scan skipped (source text not present)")
    else:
        N = 8
        src = set()
        for s in src_files:
            w = words(open(s, errors="ignore").read())
            src.update(" ".join(w[i:i + N]) for i in range(len(w) - N + 1))
        outs = [f for f in glob.glob(os.path.join(ROOT, "**/*.md"), recursive=True)
                if ("source_books" not in f or "gender_research" in f) and "_processing" not in f and "_sources" not in f]
        hits = {}
        for f in outs:
            w = words(open(f).read())
            shared = {" ".join(w[i:i + N]) for i in range(len(w) - N + 1)} & src
            if shared:
                hits[os.path.relpath(f, ROOT)] = sorted(shared)
        total = sum(len(v) for v in hits.values())
        notes.append(f"originality scan: {len(src_files)} source texts, {len(outs)} output docs, {total} shared {N}-word sequences")
        for f, v in hits.items():
            notes.append(f"  {f}: {v[:6]}")
    print("NOTES:\n  " + "\n  ".join(notes))
    print("PROBLEMS:\n  " + ("\n  ".join(problems) if problems else "none"))
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
