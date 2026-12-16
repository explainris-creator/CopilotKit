# source_books/
Holds the third-party source documents used for research only. **Their contents are git-ignored and must never be committed or published.**
- `<collection>/` — original PDFs, unzipped from the uploads.
- `_extracted/` — `pdftotext -layout` output and `_inventory.txt` (pages, characters, low-text pages, metadata).
- `_plain/` — compact text; `*.clean.txt` has headers and boilerplate removed, with `<<pN>>` page markers.
- `SOURCE_VERIFICATION.md` — Stage 1 verification (safe to commit).

To add a source, see `README.md` at the project root (Mode A).
