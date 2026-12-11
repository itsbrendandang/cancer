# Vision (draft, open)

Starting point: about 12 years of turning patient tumors into verified models,
with records of which media, culture format and handling worked for each tumor
type. Linked to DepMap dependency and omics data, that history is rare.

## What the progress model shows (see PROGRESS.md)

- 83% of models that reach an expansion attempt succeed, but the rate varies widely:
  GI 96%, urinary 54%, respiratory 52%, endocrine/neuroendocrine 6%.
- Rare cancers expand less often than common ones (74% vs 89%), and pediatric less
  than adult (76% vs 85%).
- Media matter: OPAC/NSA/FM 87–92% vs EGM/M26/BEGM 25–40% (confounded with lineage).
- After expansion the pipeline thins: 54% characterized, 40% into DepMap, 59% distributed.

## Candidate directions (not yet chosen)

1. **Derivation intelligence.** Predict which media and culture system will make a
   given tumor sample grow, from historical successes and failures. Customers: pharma,
   CROs, academic model-generation labs.
2. **Media and kits.** Productize tumor-type-specific media recipes and SOPs.
3. **Hard-to-model cancers as a service.** Focus on the segments with low success
   (neuroendocrine, lung, urinary, rare, pediatric) where a better process is worth paying for.
4. **Model-to-dependency search.** Find a model by clinical or genomic features and
   see its DepMap dependencies, media and SOPs on one page.

## Questions to answer before choosing

- What can legally be used: public data only, or licensed IP and know-how?
- Who pays and for what: target validation, model access, media sales?
- What's the moat if public repositories already distribute the models?

## Next steps

- [ ] Add failure data from the historical archive (samples that never grew) so success
      rates cover all attempts
- [ ] Download DepMap Model.csv; join; profile coverage
- [ ] Pull media recipe documents if public
- [ ] Pick a direction; write a one-page thesis
