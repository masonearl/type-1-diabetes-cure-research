# Type 1 diabetes cure research

[Explore the interactive guide](https://www.masonearl.com/pages/wiki/type-1-diabetes/cure-research.html) · [Six-study comparison](endpoints.md) · [Study data](data/evidence.json) · [How to contribute](CONTRIBUTING.md)

Can people make enough insulin in response to meals **and** keep that ability for years without chronic immune suppression? What risks, costs and follow-up would remain? No broadly available cure meeting those goals has been established.

Open [index.html](index.html) locally in a browser to explore [the autoimmune response](https://www.masonearl.com/pages/wiki/type-1-diabetes/cure-research.html#autoimmunity) and five states of an islet, from a usual meal response to a hypothetical protected graft. All text, diagrams and code work offline. The guide uses a conceptual model and selected human reports reviewed on December 13, 2026. It makes no dosing or treatment recommendations.

## Why do T cells attack beta cells?

Follow tolerance, recognition at the cell surface, injury and the resulting change in insulin secretion. Then vary two assumptions independently. If only a few cells are left, what does quieting the attack actually fix?

[Human donor evidence](https://pubmed.ncbi.nlm.nih.gov/29429978/), [a molecular study](https://pubmed.ncbi.nlm.nih.gov/22245737/) and [a 2026 preprint on pancreatic tissue](https://pubmed.ncbi.nlm.nih.gov/42327043/) illustrate different parts of the same question. The four views illustrate a mechanism. Clinical stages have separate definitions and an individual’s disease course can vary.

## What has actually changed?

| Question | Human evidence | What remains unknown |
| --- | --- | --- |
| Can an immune therapy buy time? | In [TN-10](https://pubmed.ncbi.nlm.nih.gov/31180194/), median time from stage 2 to clinical diagnosis was 48.4 vs 24.4 months. [PROTECT](https://pubmed.ncbi.nlm.nih.gov/37861217/) measured preserved secretion after diagnosis. | Whether early effects translate to lasting clinical benefits for a particular person. See the [2026 US indications and safety warning](https://www.fda.gov/news-events/press-announcements/fda-approves-new-indication-tzield-teplizumab-certain-pediatric-patients-recently-diagnosed-stage-3). |
| Can new cells make enough insulin? | [Lantidra](https://www.fda.gov/news-events/press-announcements/fda-approves-first-cellular-therapy-treat-patients-type-1-diabetes) supported at least a year off insulin in 21 of 30 selected recipients. In [zimislecel](https://pubmed.ncbi.nlm.nih.gov/40544428/), 10 of 12 full-dose recipients were off insulin on day 365. | Both involved systemic immune suppression and serious adverse events. These endpoints and populations differ. |
| Can cells work without suppressing immunity throughout the body? | In one person, UP421 produced a measurable insulin response at [12 weeks](https://pubmed.ncbi.nlm.nih.gov/40757665/) with [follow-up at 14 months](https://pubmed.ncbi.nlm.nih.gov/42430558/). | Sufficient output for insulin independence, long-term safety and replication. |
| What failed? | [VX-264](https://investors.vrtx.com/news-releases/news-release-details/vertex-announces-program-updates-type-1-diabetes-portfolio) missed a secretion endpoint. [DIABIL-2](https://pubmed.ncbi.nlm.nih.gov/42822480/) changed regulatory T cells without significantly preserving secretion. | Why those biological approaches fell short, and whether subsequent approaches improve outcomes. |

![One cohort of 255 donor-islet recipients had estimated insulin independence of 61% at year one and 32% at year five.](durability.svg)

[Source and uncertainty](https://pubmed.ncbi.nlm.nih.gov/35588757/). Estimates from one center, with unequal follow-up. Avoid extrapolating this curve to newer therapies.

## A first project for software contributors

[Compare the registered endpoints with six published results](endpoints.md). One example compares [the registry](https://clinicaltrials.gov/study/NCT04786262) with [the paper](https://pubmed.ncbi.nlm.nih.gov/40544428/). Being off insulin on day 365 after infusion is different from following a person for a year after insulin independence starts. The registry includes both outcomes. Later trial parts, amendments and changing endpoints can explain differences. Check historical versions before making inferences.

Python 3.10+ with the standard library is sufficient.

```sh
python3 build.py
python3 -m unittest -v
python3 registry.py
```

The last command queries six [ClinicalTrials.gov](https://clinicaltrials.gov/data-api/about-api) study records. The [snapshot](data/registry.json) contains selected public metadata and SHA-256 fingerprints of primary and secondary outcome objects as retrieved on December 13, 2026. The date in each row is the registry’s own last update. A difference prompts review and exits with code 1. No files are overwritten. Registry enrollment may be estimated or span multiple arms. A missing registry results posting does not imply a lack of publications.

## Scope

This is a curated educational sample of islet replacement, immune protection and early disease modification. It is neither exhaustive nor a meta-analysis. Sources include peer-reviewed papers, FDA reviews and separately identified sponsor disclosures. We keep animal work outside the human timeline. We do not pool overlapping cohorts, predict a cure date, collect health data or assess individual eligibility.
