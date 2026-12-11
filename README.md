# Cancer Models

Working repo for a company built on patient-derived cancer models: about 12 years
of model-derivation history, a public catalog of 765 verified models with their
media and SOPs, and the DepMap portal's functional genomics.

Status: data organized, progress model built, product direction open.
See [docs/PROGRESS.md](docs/PROGRESS.md) and [docs/VISION.md](docs/VISION.md).

## Layout

```
data/
  private/          git-ignored. Historical slides/posters (2013–2025) + extracted text
  public/catalog/   git-ignored. Verified model catalog, media recipes, SOP PDFs
  public/depmap/    git-ignored. DepMap release files (manual download)
  derived/          git-ignored. Per-model tables (e.g. model_progress.csv)
docs/
  PROGRESS.md       progress model report (generated)
  progress/         charts (generated)
  DATA_SOURCES.md   what each source holds and how to get it
  VISION.md         candidate directions and open questions
scripts/
  fetch_catalog.py        download catalog, media index, SOPs (needs .env)
  extract_private_text.py slides/posters -> markdown + manifest
  fetch_depmap.py         DepMap downloads (prints manual steps if blocked)
  progress_model.py       builds the progress model + report
notebooks/  app/
```

## Setup

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
brew install poppler                      # pdftotext, for PDF extraction
cp .env.example .env                      # fill in catalog source URLs

ln -s "/path/to/slides archive" data/private/archive

python scripts/fetch_catalog.py
python scripts/extract_private_text.py
python scripts/fetch_depmap.py
python scripts/progress_model.py          # -> docs/PROGRESS.md
```

## Progress model

Every model sits on one pipeline:

```
Verified -> Nursery -> Expanded -> Characterized -> In DepMap -> Distributed
```

with an outcome of Active, On Hold or Terminated. Current snapshot: 765 verified,
520 expanded (83% expansion success), 209 in DepMap, 304 distributed. The report
breaks this down by year, culture system, media, organ system, rare/common,
pediatric, tissue source and sample source.

## Data handling

Only code, docs and aggregate results are committed. Raw downloads, the historical
archive and per-model tables stay local. Check any use of the historical archive
against your confidentiality and IP agreements before sharing it. DepMap data is
CC BY 4.0.
