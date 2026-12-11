# Data sources

## 1. Verified model catalog (public)

Fetched by `scripts/fetch_catalog.py`; source URLs live in `.env`. Saved to
`data/public/catalog/` with neutral names and normalized headers.

| File | Notes |
|---|---|
| `verified_models.tsv` | 765 models, 31 columns: Internal Model ID, DepMap Model ID (675 filled), Published Model Name, Organ System, Lineage, Diagnosis (+subtype), Rare/Common, Pediatric, Verification method, Culture system, Flask Conditions, Culture media, Status in pipeline, Pass Expansion, PDX vs patient tissue, HCMI, ATCC, Accessibility, Sample site, Sex, Age, Race/Ethnicity, Treatment History, WGS/WES & RNA-seq availability, Handed off to DepMap, Quarter added |
| `media_recipes.csv` | Media SOP index (CELL300 WASH, CELL301 AR5, …), versions, Google Doc links |
| `publications.tsv` | Publications using the models |
| `sops/CELL101 …` | Adherent model thaw, propagation, cryopreservation (V1.3) |
| `sops/CELL103 …` | Organoid model thaw, propagation, cryopreservation (V1.4) |
| `sops/SOP_CryoQ.pdf` | CryoQ |

Open item: the recipe bodies are in the linked Google Docs, not in the CSV.

## 2. DepMap portal (public)

The download API is behind a Cloudflare check, so scripted download fails. Download
by hand from https://depmap.org/portal/data_page/?tab=allData (latest "DepMap Public"
release) into `data/public/depmap/`:

- `Model.csv`: annotations; join on `ModelID` = catalog "DepMap Model ID"
- `CRISPRGeneEffect.csv`: Chronos gene effect
- `OmicsExpressionProteinCodingGenesTPMLogp1.csv`: expression
- `OmicsSomaticMutations.csv`: mutations
- PRISM drug sensitivity, if needed

CC BY 4.0; cite the release.

## 3. Historical archive (private, local only)

132 slide decks, posters and spreadsheets from 2013 to 2025 (about 610 MB),
symlinked at `data/private/archive`. `scripts/extract_private_text.py` extracted
text from 129 of them. Skipped: one corrupt pptx, one legacy `.ppt` (needs
LibreOffice), one mp4. Many files are near-duplicates (`(1)`, `Copy of …`).

Topics: program updates, cohort reviews (pediatric, rare, prostate, melanoma,
angiosarcoma, neuroblastoma, lymphoma, lung), media learning system, CryoQ and
hybrid derivation pipeline, liquid nitrogen storage, metabolic media design,
retreat and AACR posters.
