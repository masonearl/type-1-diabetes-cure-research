# Help check a result

Start with one published claim. A useful contribution makes it possible for a second reader to reach the same conclusion or explain a disagreement.

1. Select a human study, including an inconclusive or negative one. Search [PubMed](https://pubmed.ncbi.nlm.nih.gov/) and the [registry](https://clinicaltrials.gov/). Link the publication, registry identifier and any prior reports on the same people. Identify whether evidence is peer-reviewed, regulatory or sponsor-reported.
2. Specify disease stage, population, study design, comparator and who was actually analyzed. Record the endpoint definition, numerator, denominator, time origin, duration, uncertainty, missing visits, immunosuppression and serious events. Use “unknown” for missing information. Do not convert missing information to zero.
3. Compare the paper with the registry version in effect during that analysis. Record any discrepancies and alternative explanations. Do not combine unrelated study endpoints or infer that the same person met two outcomes from separate counts.
4. Add or revise a row in `data/evidence.json` following the existing format. Choose the main question the study answers. Link follow-up to the original row. Keep titles short. The durability series uses year, Kaplan–Meier point estimate, lower and upper 95% bounds in percent.
5. Run `python3 registry.py --candidate > candidate.json` and review the diff against `data/registry.json`. Check changed outcomes in the trial’s version history. Move only verified changes to the snapshot and update its review date. Update study counts and review dates in the guide and README when applicable.
6. Run `python3 build.py` and `python3 -m unittest -v`. Inspect the generated guide on desktop and mobile, including filter buttons and study links. Include the source, extraction notes, uncertainties and outputs in a pull request. Ask an independent reader to check the interpretation and identify any clinical claims that still need expert review.

## First three analyses

- **Endpoint audit.** For each registered study, compare its primary outcome and timing against the published endpoint. Classify as aligned, different time origin, different population, changed protocol or unclear. Start with NCT04786262. Publish the crosswalk, including disagreements.
- **Durability.** Extract reported year 1, 2 and 5 estimates for comparable cohorts, with confidence intervals, censoring and numbers at risk when available. Keep separate cohorts on separate plots. Label missing visits and identify repeat publications.
- **Burden.** Check whether the same cohort reported severe lows, quality of life, adverse events and medication burden alongside insulin use. Count availability of these fields in a prespecified set of studies before comparing outcomes.

Use only public aggregate evidence and original summaries. Keep personal records, individual glucose traces, identifiable case details, copyrighted full text and medical advice out of issues and pull requests.
