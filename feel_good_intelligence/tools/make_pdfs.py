"""Render the report-grade Markdown documents to PDF (pandoc -> HTML -> headless Chromium via Playwright).

Run from the feel_good_intelligence folder:  python3 -I tools/make_pdfs.py
Requires: pandoc, node with the 'playwright' package and its Chromium.
"""
import os
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = [
    "reports/EXECUTIVE_SUMMARY.md",
    "reports/PROJECT_COMPLETION_REPORT.md",
    "assessment/FINAL_WEBSITE_ASSESSMENT.md",
    "assessment/RECOMMENDATION_ENGINE.md",
    "assessment/CUSTOMER_SEGMENTATION.md",
    "research/SCIENTIFIC_AND_ETHICAL_REVIEW.md",
    "research/UNIFIED_PSYCHOLOGICAL_FRAMEWORK.md",
    "research/LITERATURE_ANALYSIS.md",
    "knowledge_base/PRINTABLE_GENERATION_GUIDELINES.md",
    "knowledge_base/MASTER_PSYCHOLOGICAL_KNOWLEDGE.md",
    "product_intelligence/PRODUCT_QUALITY_SCORECARD.md",
]
CSS = """
body { font-family: 'DejaVu Sans', Arial, sans-serif; font-size: 10pt; line-height: 1.45; color: #1d1d1f; max-width: 100%; }
h1 { font-size: 19pt; color: #2b4c5e; border-bottom: 2px solid #9bb7c4; padding-bottom: 4px; }
h2 { font-size: 14pt; color: #2b4c5e; margin-top: 18px; }
h3 { font-size: 11.5pt; color: #3d6275; }
table { border-collapse: collapse; width: 100%; margin: 8px 0; font-size: 8.5pt; page-break-inside: auto; }
th, td { border: 1px solid #c9d6dc; padding: 3px 5px; vertical-align: top; text-align: left; }
th { background: #eaf1f4; }
tr { page-break-inside: avoid; }
code, pre { font-family: 'DejaVu Sans Mono', monospace; font-size: 8.5pt; background: #f4f6f7; }
pre { padding: 6px; white-space: pre-wrap; }
blockquote { border-left: 3px solid #9bb7c4; margin-left: 0; padding-left: 10px; color: #3d4b52; }
.footer-note { font-size: 8pt; color: #666; }
"""
NODE = r"""
const { chromium } = require('playwright');
(async () => {
  const pairs = JSON.parse(process.argv[1]);
  const browser = await chromium.launch();
  const page = await browser.newPage();
  for (const [html, pdf] of pairs) {
    await page.goto('file://' + html);
    await page.pdf({ path: pdf, format: 'A4', printBackground: true,
      margin: { top: '16mm', bottom: '16mm', left: '14mm', right: '14mm' },
      displayHeaderFooter: true, headerTemplate: '<span></span>',
      footerTemplate: '<div style="font-size:7pt;width:100%;text-align:center;color:#777">Feel-Good Intelligence v1.0 · Everyday wellbeing, not therapy or diagnosis · <span class="pageNumber"></span>/<span class="totalPages"></span></div>' });
  }
  await browser.close();
})().catch(e => { console.error(e); process.exit(1); });
"""


def main():
    import json
    tmp = tempfile.mkdtemp(prefix="fgi_pdf_")
    css = os.path.join(tmp, "style.css")
    open(css, "w").write(CSS)
    pairs = []
    for rel in DOCS:
        src = os.path.join(ROOT, rel)
        if not os.path.exists(src):
            print("missing:", rel)
            continue
        html = os.path.join(tmp, rel.replace("/", "__") + ".html")
        title = os.path.splitext(os.path.basename(rel))[0].replace("_", " ").title()
        subprocess.run(["pandoc", src, "-f", "gfm+hard_line_breaks", "-t", "html5", "-s", "--metadata", f"title={title}",
                        "-V", "title=", "--css", css, "-o", html], check=True)
        pdf_dir = os.path.join(ROOT, "reports", "pdf")
        os.makedirs(pdf_dir, exist_ok=True)
        pairs.append([html, os.path.join(pdf_dir, os.path.splitext(os.path.basename(rel))[0] + ".pdf")])
    subprocess.run(["node", "-e", NODE, json.dumps(pairs)], check=True, cwd=tmp)
    for _, pdf in pairs:
        print("wrote", os.path.relpath(pdf, ROOT), os.path.getsize(pdf) // 1024, "KB")


if __name__ == "__main__":
    sys.exit(main())
