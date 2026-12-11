# Roadmap

## Done

- [x] Progress model of 765 verified models ([docs/PROGRESS.md](docs/PROGRESS.md))
- [x] Media composition: 24 media, 186 recipe lines, open tables ([docs/MEDIA.md](docs/MEDIA.md))
- [x] Drug screening model v1: GDSC2, 969 lines x 295 drugs, cancer type + driver mutations
      ([docs/SCREENING.md](docs/SCREENING.md))
- [x] Metastasis model v1: MetMap 500, organ-specific potential for 486 lines ([docs/METASTASIS.md](docs/METASTASIS.md))

## Next: more screening data

- [ ] DepMap 26Q3 files to fetch (names from the release README): `Model.csv`, `OmicsSomaticMutationsMatrixDamaging.csv`,
      `OmicsSomaticMutationsMatrixHotspot.csv`, `OmicsExpressionTPMLogp1HumanProteinCodingGenes.csv`, `CRISPRGeneEffect.csv`,
      `PortalCompounds.csv`. `Model.csv` also records onboarding media, growth pattern and plate coating for every
      DepMap model, which extends the media analysis beyond the catalog.
- [ ] Store raw data in Google Drive and sync with Drive for desktop or rclone; point scripts at it with a `DATA_DIR` setting.

- [ ] **DepMap**: `Model.csv`, `OmicsSomaticMutations.csv`, expression, `CRISPRGeneEffect.csv`.
      Mutations personalize predictions for the 675 catalog models with DepMap IDs;
      expression should lift accuracy beyond cancer type; CRISPR adds gene dependencies
      as targets. (The portal blocks scripted downloads; fetch by hand into `data/public/depmap/`.)
- [ ] **PRISM** (Repurposing + oncology screens): about 1,500 compounds across about 900 lines,
      including many non-oncology drugs that could be repurposed. Add as a second training
      source, harmonize drug names with GDSC, compare predictions across screens.
- [ ] Shared multi-drug model (drug features + cell features) instead of one model per drug.

## Next: development time and media

- [ ] Time-to-model by culture format and tumor type
- [ ] Media recommender: given a tumor type, which media and format to try first

## Local open-source assistant

Goal: a private assistant that runs on a laptop and helps a person research their own cancer.

```
User question / diagnosis / mutation report (stays local)
        |
  Open-weight LLM (via Ollama or llama.cpp)
        |  tool calls
        +-- screening model   -> predicted drug sensitivities with confidence
        +-- model catalog     -> similar patient-derived models, media, availability
        +-- DepMap / PRISM    -> dependencies and drug evidence for the cancer type
        +-- trials + papers   -> ClinicalTrials.gov, PubMed (public APIs)
        |
  Answer with citations + "questions for your oncologist"
```

- [ ] Pick a model: candidates include Llama, Qwen, Gemma and medical fine-tunes
      such as MedGemma; evaluate on oncology Q&A and tool use
- [ ] Wrap the scripts in this repo as tools (MCP or function calling)
- [ ] Input parsers for pathology and genomic reports (local only)
- [ ] Guardrails: cite sources, show confidence, never present a prediction as a prescription
- [ ] Evaluation set of rare-cancer cases from published literature
