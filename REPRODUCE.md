# Mercy Watson: production and recovery guide

## Scope and delivery
This archive contains Books 1–6: 86 chapters, two editions per chapter (color and black-and-white), and five export formats: 860 files. Each chapter has 10 learner pages, two teacher-guide pages and one answer page in the production model. The file manifest, rather than this summary, is the authority for individual files.

The public website and Releases preserve final deliverables. Original supplied books, chapter data, saved generated artwork, templates and build scripts are kept in the separate **private** reproduction repository. They are not included in this public Git repository. Access to that repository requires authorization.

## 1. Restore final deliverables
Install Python 3.11+ and the GitHub CLI, then run:

```powershell
git clone https://github.com/kingspledu/mercy-watson-workbook-archive.git
cd mercy-watson-workbook-archive
gh release download workbooks-v1 --repo kingspledu/mercy-watson-workbook-archive --pattern '*.zip' --dir downloads
```

Extract every ZIP into one empty destination, preserving internal paths. These are independent ZIP archives, not split-volume ZIPs. Include both supplements: `book01-ch01-color-supplement.zip` and `book03-black-and-white-supplement.zip`. Book 3 chapters 12, 13 and 16 black-and-white files and the Book 1 chapter 1 color editable package are now included; the old missing-file notice is obsolete. Allow substantial disk space for both downloads and extracted files.

```powershell
python verify_artifacts.py C:/work/Restored-Mercy-Workbooks
```

The destination must directly contain Publishing-PDF, A4-Print-PDF, Canva-PPTX, Canva-PNG-ZIP and InDesign-Editable-ZIP. The verifier checks every relative path, byte count and SHA-256; it exits nonzero for missing or changed files. Extra files are ignored. Download links in the catalog open the ZIP containing the named file, not an individual PDF.

## 2. Choose an export
- Publishing-PDF: publishing output; inspect selectable text and fonts before editing.
- A4-Print-PDF: flattened print output; artwork and text are rasterized together.
- Canva-PPTX: editable presentation import; confirm fonts and positions after import.
- Canva-PNG-ZIP: page images for visually stable placement; text is not independently editable.
- InDesign-Editable-ZIP: editable package; use its included instructions and inspect links/fonts in InDesign.

File-format availability does not certify a fresh Canva or InDesign import. Flattened files prioritize appearance over text editability.

## 3. Recover production inputs (authorized maintainers)
```powershell
gh release download reproduction-v1 --repo kingspledu/mercy-watson-workbook-reproduction --dir production-inputs
```

Read `reproduction-manifest.json` before restoring paths. The release contains `build-and-template-01.zip`, per-book input archives, the manifest and `source-books-local.zip`. Keep these private. Inspect archive entries before extraction; never extract untrusted absolute or parent-traversal paths. Restore the original relative directory structure under a separate production root; this public repository alone cannot rebuild the workbooks.

The inspected Book 6 chapter 4 script reads `output/book06-ch04/chapter.json`, `templates/chapter-workbook-template-v2/build_ch08_test_pages.py`, generated header/scenes, a word-bank image and source ornaments. It uses ReportLab, PyMuPDF and Pillow; other historical builders also require NumPy, SciPy and python-pptx. Windows fonts, including `C:/Windows/Fonts/malgun.ttf`, are referenced. Inspect font paths and imports in the restored builders before running them. No validated dependency lockfile is supplied by this public archive.

Historical Book 6 commands, run from the restored production root:
```powershell
python build_b06ch04_final.py
python tmp/final_b06_bw.py 4
```
These are examples for chapter 4, not a universal command for every book. Match the appropriate `author_*`, `build_*` and edition scripts to each chapter. Review scripts before executing; several contain fixed paths and depend on saved assets. Preserve existing outputs in a dated backup before rebuilding. Identical AI image regeneration is not guaranteed: reuse the saved approved artwork for pixel-level recovery. Preserve fonts and software versions as well.

## 4. Production workflow and acceptance gates
1. Identify book/chapter boundaries from supplied source material. Keep chapter facts, vocabulary, task prompts and answers in chapter data. Check every answer against the story; sample answers must be identified as examples.
2. Build the approved learner/teacher/answer sequence. Keep readable typography, writing space and chapter-specific illustrations. Keep color and black-and-white content aligned; decorations must not cover instructions or answer areas.
3. Generate publishing PDF and flattened A4 output, then Canva and InDesign packages from the approved layout. Keep generated assets and editable sources with the chapter inputs.
4. Render every page and inspect titles, image proportions, cropping, overlapping text, writing lines, margins and answer visibility. Check A4 dimensions (210 × 297 mm), page order and 100% print scaling. Verify selectable text and embedded fonts in the publishing PDF; flattened PDF is expected to contain rasterized pages.
5. Check all PDF page counts and ZIP integrity. Import a representative PPTX into Canva and a package into InDesign; inspect font substitution, image placement and editability. Record real test results rather than assuming format compatibility.
6. Hash approved files, update the manifest, publish release archives and test website download links. Keep original releases for rollback; publish corrections under a new version or clearly named supplement.

## 5. KTPT and Notion delivery conventions
For Book 1, publish one KTPT listing per chapter, grouping color and black-and-white together. On its Notion download page, label the files **Color Version** and **Black-and-White Version**. Keep the listing, detailed introduction, chapter metadata and watermarked previews in English. Describe the worksheets as companion study resources; do not present them as the original book or an official publisher product.

Use chapter-specific previews and accurate file/page metadata. The established detailed page links to a download area. Avoid embedding Notion's ancestor navigation: use the site's controlled download presentation or direct file links where supported, and verify the published page on mobile and desktop. Notion file URLs may expire; resolve them through the existing delivery mechanism rather than treating temporary signed URLs as permanent links. Store tokens only in environment variables, never in this repository or HTML.

The final archive covers Books 1–6; archive availability alone does not prove that every chapter is published on KTPT or Notion. Verify the live listing and download separately before claiming publication. Website deployment credentials, live database records and Notion permissions are separate operational dependencies and are not recreated by the workbook ZIPs.

## 6. Rebuild this public catalog
`render_site.py` regenerates the English catalog and guide from the existing release-linked manifest and this document. It does not change artifacts or their hashes:
```powershell
python render_site.py
python -m http.server 8000
```
Open http://localhost:8000. GitHub Pages serves the repository root on the main branch. Commit and push reviewed public files, then confirm the Pages build and live links. Never commit production input archives or secrets.

`build_catalog.py` and `package_release.py` are historical production utilities with fixed directory assumptions. They are preserved for context; do not run them against the published manifest without reviewing their paths and release-link behavior. The current catalog renderer avoids overwriting verified archive assignments.

## 7. Verification limits and rollback
On 2026-12-07 the public manifest and release inventory were reconciled: 860 unique paths, 86 chapters with both editions and five formats, and 18 referenced ZIP assets. The private template archive was inspected for the example build dependencies. This documentation update did not rerun all chapter builds, download/hash all multi-gigabyte release archives, perform physical print tests or reimport all files into Canva/InDesign. Run the verifier after restoring files and complete the acceptance gates for any new production release.

Rollback the website with Git history; retain the current workbooks-v1 release and private reproduction-v1 inputs. Source scans and private credentials must remain private. Public final workbooks are included as existing Release assets, not duplicated into the website Git tree.
