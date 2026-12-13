# What did each study actually measure?

First pass on six trial records retrieved December 13, 2026. This convenience sample includes the timeline entries with ClinicalTrials.gov IDs. It excludes studies tracked only in other registries. Each registry link shows a living record. Dates below identify the version reviewed. This is a comparison with the current record, not a historical protocol or reporting-bias audit.

## Early disease

| Record and last update | Registered primary question | Result to compare | Interpretation |
| --- | --- | --- | --- |
| [TN-10](https://clinicaltrials.gov/study/NCT01030861) · 2020-08-05 | How often do new clinical diagnoses occur during follow-up? | [Herold, 2019](https://pubmed.ncbi.nlm.nih.gov/31180194/) reports median time to diagnosis of 48.4 vs 24.4 months among 76 randomized relatives. | Same clinical event, different summary measures. Do not turn the difference of medians into a promised delay. |
| [PROTECT](https://clinicaltrials.gov/study/NCT03875729) · 2024-04-24 | How does stimulated C-peptide change from baseline to week 78? | [Ramos, 2023](https://pubmed.ncbi.nlm.nih.gov/37861217/) reports better preservation in the treated group of a 328-person trial. | Time and marker align. Insulin use and A1C are separate secondary outcomes. The registry describes a transformed measure, so check the statistical scale before comparing numbers. |
| [DIABIL-2](https://clinicaltrials.gov/study/NCT02411253) · 2023-08-14 | How does two-hour C-peptide response after a test meal change by month 12? | [DIABIL-2, 2026](https://pubmed.ncbi.nlm.nih.gov/42822480/) found no significant preservation advantage among 141 randomized participants. | Time and marker align. More regulatory T cells did not translate into the intended beta-cell outcome. |

## Replacement and protection

| Record and last update | Registered primary question | Result to compare | Interpretation |
| --- | --- | --- | --- |
| [Zimislecel / VX-017](https://clinicaltrials.gov/study/NCT04786262) · 2026-09-01 | For parts B/C, who is insulin independent without severe lows a year after first achieving independence? Parts A and D focus on safety. | [Reichman, 2025](https://pubmed.ncbi.nlm.nih.gov/40544428/) reports 10 of 12 full-dose recipients independent on day 365 after infusion, with immunosuppression. | The registry also includes the day-365 measure as secondary. The paper’s interim part C primary measure combined severe lows and A1C. The current record spans additional research. Do not treat its planned enrollment as the published denominator. |
| [VX-264](https://clinicaltrials.gov/study/NCT05791201) · 2026-10-09 | Track adverse events for up to 24 months and the change in peak C-peptide at day 90 for part B. | [Sponsor update, 2025](https://investors.vrtx.com/news-releases/news-release-details/vertex-announces-program-updates-type-1-diabetes-portfolio) says the secretion endpoint fell short. | The day-90 readout aligns with the marker and time. The record lists seven participants overall. The announcement does not establish the part B denominator or 24-month safety. |
| [UP421](https://clinicaltrials.gov/study/NCT06239636) · 2026-12-04 | How many treatment-related adverse events occur by month 12? | The [12-week paper](https://pubmed.ncbi.nlm.nih.gov/40757665/) and [follow-up letter](https://pubmed.ncbi.nlm.nih.gov/42430558/) describe the same recipient. Insulin production persisted without systemic immune suppression. | C-peptide and changes in insulin requirement are secondary measures. The trial also tracks treatment satisfaction. Long planned follow-up is not observed survival. |

## What we can add next

In these six records, only one has a primary outcome explicitly combining insulin independence with absence of severe lows. That endpoint alone does not require freedom from immune-suppressing medication. None of the six reports reviewed here establishes all three together in the same people for a year. This describes the selected records only.

A useful next contribution is a versioned evidence table with one row per cohort, endpoint and follow-up window. Start with the [NCT04786262 history](https://clinicaltrials.gov/study/NCT04786262?tab=history). Compare the registry version before the published analysis with the current version, checking amendment dates, participants and endpoint definitions. Have two readers extract independently, resolve disagreements and keep “not reported” separate from “did not occur.”

To repeat the snapshot check, run `python3 registry.py`. The [snapshot](data/registry.json) stores hashes of outcome objects, not the full registry text. Review a change against the public record before revising these interpretations. Even a spelling correction can change a hash.
