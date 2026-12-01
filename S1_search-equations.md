# Supplementary Table S1. Search strategy, equations and counts

Review: *The Tumor Immune Microenvironment in Prostate, Urothelial and Renal Cancers: How Strong Is the Evidence?* (narrative critical review). All searches were run with public interfaces. Equations are reproduced literally from the scripts used (`scripts/` in this repository). Counts are the numbers returned on the date shown.

## S1.1. Overview of the flow

| Step | Date | Result |
|---|---|---|
| PubMed, five layers (A1, A2, B1f, B2f, C1f) | 2026-11-16 | 434 unique records after the caps |
| Europe PMC, five layers (A1e, A2e, B1e, B2e, C1e) | 2026-11-16 | 376 unique; 158 not already in PubMed |
| Backward citation tracking from the closest review (OpenAlex) | 2026-11-16 | 66 references; 63 new |
| Claim-directed searches (PubMed) | 2026-11-16 | 194 unique; 164 new |
| **Unique candidates** | | **819** (434 + 158 + 63 + 164) |
| Candidates reviewed by title and design; abstracts read | 16 Nov 2026 | 172 abstracts read |
| Studies selected | 16 Nov 2026 | 98 (core 41; extended 46; foundational 4; preclinical 7) |
| Full text obtained | 17-19 Nov 2026 | 93 of 98 (five of the extended set not obtained) |
| Excluded for editorial notices or status | 16 Nov 2026 | 1 retracted, 1 expression of concern, 30 preprints |

## S1.2. PubMed (MEDLINE) equations

Layers A1 and A2 return all records; B1f and B2f were capped at the 100 most relevant (PubMed Best Match); C1f at the 30 most relevant. Searched 2026-11-16.

| ID | Layer | Total records | Retrieved | Equation |
|---|---|---|---|---|
| A1 | A | 123 | 123 | `("tumor microenvironment"[MeSH] OR "immune microenvironment"[tiab] OR "immune evasion"[tiab] OR "immune escape"[tiab] OR immunosuppressi*[tiab]) AND ("prostate cancer"[tiab] OR urothelial[tiab] OR "bladder cancer"[tiab] OR "renal cell carcinoma"[tiab]) AND ("Clinical Trial"[pt] OR "Randomized Controlled Trial"[pt] OR "Meta-Analysis"[pt] OR "Systematic Review"[pt]) AND 2018:2026[dp] NOT (Editorial[pt] OR Comment[pt] OR "Published Erratum"[pt] OR Letter[pt] OR News[pt])` |
| A2 | A | 139 | 139 | `("prostate cancer"[tiab] OR urothelial[tiab] OR "bladder cancer"[tiab] OR "renal cell carcinoma"[tiab]) AND (immunotherap*[tiab] OR "PD-1"[tiab] OR "PD-L1"[tiab]) AND (biomarker*[tiab] OR "tumor microenvironment"[MeSH] OR "immune infiltrat*"[tiab] OR "gene expression"[tiab]) AND ("Clinical Trial"[pt] OR "Randomized Controlled Trial"[pt] OR "Clinical Trial, Phase II"[pt] OR "Clinical Trial, Phase III"[pt]) AND 2018:2026[dp] NOT (Editorial[pt] OR Comment[pt] OR "Published Erratum"[pt] OR Letter[pt] OR News[pt])` |
| B1f | B | 668 | 100 | `("tumor microenvironment"[MeSH] OR "immune microenvironment"[tiab] OR "immune evasion"[tiab] OR "immune escape"[tiab] OR immunosuppressi*[tiab]) AND ("prostate cancer"[tiab] OR urothelial[tiab] OR "bladder cancer"[tiab] OR "renal cell carcinoma"[tiab]) AND (spatial[tiab] OR "single-cell"[tiab] OR "multi-omics"[tiab] OR "artificial intelligence"[tiab] OR "deep learning"[tiab] OR "digital pathology"[tiab]) AND (immunohistochemistry[tiab] OR "flow cytometry"[tiab] OR multiplex[tiab] OR "mass cytometry"[tiab] OR "validation cohort"[tiab] OR "independent cohort"[tiab] OR "tissue microarray"[tiab] OR "patient samples"[tiab] OR "tumor samples"[tiab] OR "tumour samples"[tiab] OR "clinical trial"[tiab] OR "immune checkpoint inhibitor*"[tiab] OR "single-cell RNA"[tiab] OR "spatial transcriptom*"[tiab]) AND 2020:2026[dp] NOT Review[pt] NOT (animals[MeSH] NOT humans[MeSH]) NOT (Editorial[pt] OR Comment[pt] OR "Published Erratum"[pt] OR Letter[pt] OR News[pt])` |
| B2f | B | 201 | 100 | `("tumor microenvironment"[MeSH] OR "immune microenvironment"[tiab] OR "immune evasion"[tiab]) AND ("prostate cancer"[tiab] OR urothelial[tiab] OR "bladder cancer"[tiab] OR "renal cell carcinoma"[tiab]) AND (immunotherap*[tiab] OR "PD-1"[tiab] OR "PD-L1"[tiab]) AND (resistan*[tiab] OR refractory[tiab] OR nonrespon*[tiab]) AND (immunohistochemistry[tiab] OR "flow cytometry"[tiab] OR multiplex[tiab] OR "mass cytometry"[tiab] OR "validation cohort"[tiab] OR "independent cohort"[tiab] OR "tissue microarray"[tiab] OR "patient samples"[tiab] OR "tumor samples"[tiab] OR "tumour samples"[tiab] OR "clinical trial"[tiab] OR "immune checkpoint inhibitor*"[tiab] OR "single-cell RNA"[tiab] OR "spatial transcriptom*"[tiab]) AND 2020:2026[dp] NOT Review[pt] NOT (animals[MeSH] NOT humans[MeSH]) NOT (Editorial[pt] OR Comment[pt] OR "Published Erratum"[pt] OR Letter[pt] OR News[pt])` |
| C1f | C | 736 | 30 | `("tumor microenvironment"[MeSH] OR "immune microenvironment"[tiab] OR "immune evasion"[tiab] OR "immune escape"[tiab] OR immunosuppressi*[tiab]) AND ("prostate cancer"[tiab] OR urothelial[tiab] OR "bladder cancer"[tiab] OR "renal cell carcinoma"[tiab]) AND Review[pt] AND 2023:2026[dp] NOT (Editorial[pt] OR Comment[pt] OR "Published Erratum"[pt] OR Letter[pt] OR News[pt])` |

## S1.3. Europe PMC equations

Same layers and filters, with title/abstract fields (`TITLE_ABS:`) and no MeSH terms. Searched 2026-11-16.

| ID | Layer | Total records | Retrieved | Equation |
|---|---|---|---|---|
| A1e | A | 84 | 84 | `(TITLE_ABS:"tumor immune microenvironment" OR TITLE_ABS:"immune microenvironment" OR TITLE_ABS:"immune evasion" OR TITLE_ABS:"immune escape" OR TITLE_ABS:immunosuppress*) AND (TITLE_ABS:"prostate cancer" OR TITLE_ABS:urothelial OR TITLE_ABS:"bladder cancer" OR TITLE_ABS:"renal cell carcinoma") AND (PUB_TYPE:"Clinical Trial" OR PUB_TYPE:"Randomized Controlled Trial" OR PUB_TYPE:"Meta-Analysis" OR PUB_TYPE:"Systematic Review") AND PUB_YEAR:[2018 TO 2026] NOT (PUB_TYPE:Editorial OR PUB_TYPE:Comment OR PUB_TYPE:"Published Erratum" OR PUB_TYPE:Letter OR PUB_TYPE:News)` |
| A2e | A | 117 | 117 | `(TITLE_ABS:"prostate cancer" OR TITLE_ABS:urothelial OR TITLE_ABS:"bladder cancer" OR TITLE_ABS:"renal cell carcinoma") AND (TITLE_ABS:immunotherap* OR TITLE_ABS:"PD-1" OR TITLE_ABS:"PD-L1") AND (TITLE_ABS:biomarker* OR TITLE_ABS:"tumor microenvironment" OR TITLE_ABS:"immune infiltrat*" OR TITLE_ABS:"gene expression") AND (PUB_TYPE:"Clinical Trial" OR PUB_TYPE:"Randomized Controlled Trial" OR PUB_TYPE:"Clinical Trial, Phase II" OR PUB_TYPE:"Clinical Trial, Phase III") AND PUB_YEAR:[2018 TO 2026] NOT (PUB_TYPE:Editorial OR PUB_TYPE:Comment OR PUB_TYPE:"Published Erratum" OR PUB_TYPE:Letter OR PUB_TYPE:News)` |
| B1e | B | 393 | 100 | `(TITLE_ABS:"tumor immune microenvironment" OR TITLE_ABS:"immune microenvironment" OR TITLE_ABS:"immune evasion" OR TITLE_ABS:"immune escape" OR TITLE_ABS:immunosuppress*) AND (TITLE_ABS:"prostate cancer" OR TITLE_ABS:urothelial OR TITLE_ABS:"bladder cancer" OR TITLE_ABS:"renal cell carcinoma") AND (TITLE_ABS:spatial OR TITLE_ABS:"single-cell" OR TITLE_ABS:"multi-omics" OR TITLE_ABS:"artificial intelligence" OR TITLE_ABS:"deep learning" OR TITLE_ABS:"digital pathology") AND (TITLE_ABS:immunohistochemistry OR TITLE_ABS:"flow cytometry" OR TITLE_ABS:multiplex OR TITLE_ABS:"mass cytometry" OR TITLE_ABS:"validation cohort" OR TITLE_ABS:"independent cohort" OR TITLE_ABS:"tissue microarray" OR TITLE_ABS:"patient samples" OR TITLE_ABS:"tumor samples" OR TITLE_ABS:"tumour samples" OR TITLE_ABS:"clinical trial" OR TITLE_ABS:"immune checkpoint inhibitor*" OR TITLE_ABS:"single-cell RNA" OR TITLE_ABS:"spatial transcriptom*") AND PUB_YEAR:[2020 TO 2026] NOT PUB_TYPE:Review NOT (PUB_TYPE:Editorial OR PUB_TYPE:Comment OR PUB_TYPE:"Published Erratum" OR PUB_TYPE:Letter OR PUB_TYPE:News)` |
| B2e | B | 71 | 71 | `(TITLE_ABS:"tumor immune microenvironment" OR TITLE_ABS:"immune microenvironment" OR TITLE_ABS:"immune evasion") AND (TITLE_ABS:"prostate cancer" OR TITLE_ABS:urothelial OR TITLE_ABS:"bladder cancer" OR TITLE_ABS:"renal cell carcinoma") AND (TITLE_ABS:immunotherap* OR TITLE_ABS:"PD-1" OR TITLE_ABS:"PD-L1") AND (TITLE_ABS:resistan* OR TITLE_ABS:refractory OR TITLE_ABS:nonrespon*) AND (TITLE_ABS:immunohistochemistry OR TITLE_ABS:"flow cytometry" OR TITLE_ABS:multiplex OR TITLE_ABS:"mass cytometry" OR TITLE_ABS:"validation cohort" OR TITLE_ABS:"independent cohort" OR TITLE_ABS:"tissue microarray" OR TITLE_ABS:"patient samples" OR TITLE_ABS:"tumor samples" OR TITLE_ABS:"tumour samples" OR TITLE_ABS:"clinical trial" OR TITLE_ABS:"immune checkpoint inhibitor*" OR TITLE_ABS:"single-cell RNA" OR TITLE_ABS:"spatial transcriptom*") AND PUB_YEAR:[2020 TO 2026] NOT PUB_TYPE:Review NOT (PUB_TYPE:Editorial OR PUB_TYPE:Comment OR PUB_TYPE:"Published Erratum" OR PUB_TYPE:Letter OR PUB_TYPE:News)` |
| C1e | C | 453 | 30 | `(TITLE_ABS:"tumor immune microenvironment" OR TITLE_ABS:"immune microenvironment" OR TITLE_ABS:"immune evasion" OR TITLE_ABS:"immune escape" OR TITLE_ABS:immunosuppress*) AND (TITLE_ABS:"prostate cancer" OR TITLE_ABS:urothelial OR TITLE_ABS:"bladder cancer" OR TITLE_ABS:"renal cell carcinoma") AND PUB_TYPE:Review AND PUB_YEAR:[2023 TO 2026] NOT (PUB_TYPE:Editorial OR PUB_TYPE:Comment OR PUB_TYPE:"Published Erratum" OR PUB_TYPE:Letter OR PUB_TYPE:News)` |

## S1.4. Claim-directed PubMed searches

Searched 2026-11-16; 2015-2026; capped by relevance.

| ID | Claim | Purpose | Total records | Retrieved | Equation |
|---|---|---|---|---|---|
| X01a | X01 | PD-L1 and TMB as predictors: meta-analyses, systematic reviews and trials | 120 | 40 | `("prostate cancer"[tiab] OR "prostatic neoplasms"[MeSH] OR urothelial[tiab] OR "bladder cancer"[tiab] OR "renal cell carcinoma"[tiab] OR "kidney neoplasms"[MeSH]) AND ("PD-L1"[tiab] OR "tumor mutational burden"[tiab] OR "tumour mutational burden"[tiab]) AND (predict*[tiab] OR biomarker*[tiab]) AND (immunotherap*[tiab] OR "immune checkpoint"[tiab] OR "PD-1"[tiab] OR "PD-L1"[tiab] OR pembrolizumab[tiab] OR nivolumab[tiab] OR atezolizumab[tiab]) AND ("Meta-Analysis"[pt] OR "Systematic Review"[pt] OR "Clinical Trial"[pt]) AND 2015:2026[dp] NOT (Editorial[pt] OR Comment[pt] OR "Published Erratum"[pt] OR Letter[pt] OR News[pt])` |
| X02a | X02 | Immunologically cold prostate cancer: microenvironment and response | 236 | 30 | `("prostate cancer"[tiab] OR "prostatic neoplasms"[MeSH]) AND ("immunologically cold"[tiab] OR "cold tumor"[tiab] OR "immune desert"[tiab] OR "immune-excluded"[tiab] OR "myeloid-derived suppressor"[tiab]) AND (immunotherap*[tiab] OR "immune checkpoint"[tiab] OR "PD-1"[tiab] OR "PD-L1"[tiab] OR pembrolizumab[tiab] OR nivolumab[tiab] OR atezolizumab[tiab]) AND 2015:2026[dp] NOT (Editorial[pt] OR Comment[pt] OR "Published Erratum"[pt] OR Letter[pt] OR News[pt])` |
| X02b | X02 | Prostate cancer: responding subgroups (contrast) | 429 | 40 | `("prostate cancer"[tiab] OR "prostatic neoplasms"[MeSH]) AND (immunotherap*[tiab] OR "immune checkpoint"[tiab] OR "PD-1"[tiab] OR "PD-L1"[tiab] OR pembrolizumab[tiab] OR nivolumab[tiab] OR atezolizumab[tiab]) AND ("mismatch repair"[tiab] OR "MSI-H"[tiab] OR "microsatellite instability"[tiab] OR CDK12[tiab] OR hypermutat*[tiab] OR "sipuleucel-T"[tiab]) AND 2015:2026[dp] NOT (Editorial[pt] OR Comment[pt] OR "Published Erratum"[pt] OR Letter[pt] OR News[pt])` |
| X03a | X03 | Clear cell carcinoma: CD8 infiltrate, prognosis and response | 294 | 40 | `("renal cell carcinoma"[tiab] OR "clear cell renal"[tiab]) AND (CD8[tiab]) AND (infiltrat*[tiab]) AND (prognos*[tiab] OR survival[tiab] OR response[tiab]) AND (immunotherap*[tiab] OR "immune checkpoint"[tiab] OR "PD-1"[tiab] OR "PD-L1"[tiab] OR pembrolizumab[tiab] OR nivolumab[tiab] OR atezolizumab[tiab] OR TCF1[tiab] OR exhaust*[tiab]) AND 2015:2026[dp] NOT (Editorial[pt] OR Comment[pt] OR "Published Erratum"[pt] OR Letter[pt] OR News[pt])` |
| X04a | X04 | Urothelial carcinoma: TGF-β, T-cell exclusion and resistance to PD-L1 blockade | 33 | 30 | `(urothelial[tiab] OR "bladder cancer"[tiab] OR "bladder neoplasms"[MeSH]) AND ("TGF-beta"[tiab] OR "TGF-β"[tiab] OR TGFβ[tiab] OR "transforming growth factor"[tiab]) AND (exclusion[tiab] OR excluded[tiab] OR resistan*[tiab] OR nonrespon*[tiab]) AND (immunotherap*[tiab] OR "immune checkpoint"[tiab] OR "PD-1"[tiab] OR "PD-L1"[tiab] OR pembrolizumab[tiab] OR nivolumab[tiab] OR atezolizumab[tiab]) AND 2015:2026[dp] NOT (Editorial[pt] OR Comment[pt] OR "Published Erratum"[pt] OR Letter[pt] OR News[pt])` |
| X04b | X04 | Title search for a known primary source (Mariathasan 2018) | 1 | 1 | `TGFβ attenuates tumour response to PD-L1 blockade by contributing to exclusion of T cells[ti]` |
| X05a | X05 | GU: spatial, multi-omic or AI signatures versus PD-L1/TMB with external validation | 19 | 19 | `("prostate cancer"[tiab] OR "prostatic neoplasms"[MeSH] OR urothelial[tiab] OR "bladder cancer"[tiab] OR "renal cell carcinoma"[tiab] OR "kidney neoplasms"[MeSH]) AND (spatial[tiab] OR "single-cell"[tiab] OR multiomic*[tiab] OR "multi-omics"[tiab] OR "artificial intelligence"[tiab] OR "deep learning"[tiab] OR "machine learning"[tiab]) AND (immunotherap*[tiab] OR "immune checkpoint"[tiab] OR "PD-1"[tiab] OR "PD-L1"[tiab] OR pembrolizumab[tiab] OR nivolumab[tiab] OR atezolizumab[tiab]) AND ("external validation"[tiab] OR "independent cohort"[tiab] OR "validation cohort"[tiab] OR "independent validation"[tiab]) AND ("PD-L1"[tiab] OR "tumor mutational burden"[tiab]) AND 2015:2026[dp] NOT Review[pt] NOT (Editorial[pt] OR Comment[pt] OR "Published Erratum"[pt] OR Letter[pt] OR News[pt])` |

## S1.5. Backward citation tracking

Seed: Paulet et al. 2026, *Crit Rev Oncol Hematol* (doi:10.1016/j.critrevonc.2026.105575). OpenAlex lists 66 references; all were resolved; 3 were already captured; 63 were new. No forward tracking was possible (the seed had no citing records at the time).

## S1.6. ClinicalTrials.gov (public API v2)

Searched 2026-11-17; up to 25 records per search; relevance judged by title.

| ID | Gap | Purpose | Total records | Listed | Condition field | Term field |
|---|---|---|---|---|---|---|
| T01 | L1 | urothelial TMB/PD-L1 interaction | 17 | 17 | `urothelial carcinoma OR bladder cancer` | `(biomarker OR "tumor mutational burden") AND (pembrolizumab OR nivolumab OR atezolizumab OR durvalumab OR avelumab) AND randomized` |
| T02 | L2 | renal functional CD8 / immunofluorescence biomarker | 40 | 25 | `renal cell carcinoma` | `("CD8" OR immunofluorescence OR exhausted OR "biomarker-driven") AND (nivolumab OR pembrolizumab OR immunotherapy)` |
| T03 | L3 | urothelial and TGF-β | 6 | 6 | `urothelial carcinoma OR bladder cancer` | `TGF OR "TGF-beta" OR "transforming growth factor"` |
| T04 | L4 | acquired resistance with biopsy at progression | 1 | 1 | `renal cell carcinoma OR urothelial carcinoma` | `("biopsy at progression" OR "serial biopsies" OR "paired biopsies") AND ("checkpoint" OR immunotherapy)` |
| T05 | L5 | bladder and spatial profiling | 13 | 13 | `bladder cancer OR urothelial carcinoma` | `spatial OR "spatial transcriptomics" OR "multiplex immunofluorescence"` |
| T06 | L6 | prostate dMMR/MSI-H and immunotherapy | 14 | 14 | `prostate cancer` | `("mismatch repair" OR MSI-H OR "microsatellite instability") AND (pembrolizumab OR nivolumab OR immunotherapy OR checkpoint)` |
| T07 | L6 | prostate anti-PD-1 plus androgen deprivation | 27 | 25 | `prostate cancer` | `(androgen deprivation OR ADT) AND (pembrolizumab OR nivolumab OR cemiplimab OR "PD-1")` |

### Registry records cited in the manuscript (status checked 23 Nov 2026)

| NCT | Status | Phase | Enrollment | Last status verification |
|---|---|---|---|---|
| NCT02546661 | Active, not recruiting | 1 | 117 (actual) | 2026-09 |
| NCT06237920 | Active, not recruiting | 2 | 90 (estimated) | 2026-07 |
| NCT04158700 | Withdrawn | 1/2 | 0 | 2020-02 |
| NCT01620970 | Completed | 2 | 14 (actual) | 2021-05 |
| NCT04126070 | Active, not recruiting | 2 | 47 (actual) | 2026-01 |
| NCT07027124 | Recruiting | 2 | 40 (estimated) | 2026-09 |
| NCT04009967 | Active, not recruiting | 2 | 30 (estimated) | 2025-01 |
| NCT04104893 | Active, not recruiting | 2 | 40 (actual) | 2026-02 |
| NCT04501094 | Terminated | 2 | 2 (low accrual and safety concerns) | 2022-02 |
| NCT04064190 | Withdrawn | 2 | 0 | 2024-12 |

## S1.7. Notes

- PubMed was queried through the NCBI E-utilities and Europe PMC through its public REST service; the 100-record caps follow the order returned on the date shown, so the selection of capped layers can change over time. The lists of retrieved records are in `search/records/`.
- The number of records per layer is the total returned by the source on the search date.
- The selection of the 98 studies used title, a fragment of the abstract and the study design; it was made with the assistance of an artificial intelligence tool (see Methods).

## Additional targeted searches (30 November 2026)

PubMed (E-utilities). These records are in addition to the counts above; full texts were obtained.

| Query | Record cited |
|---|---|
| `KEYNOTE-641 pembrolizumab enzalutamide` | doi:10.1016/j.annonc.2025.05.007 |
| `KEYNOTE-921 pembrolizumab docetaxel` | doi:10.1200/JCO-24-01283 |
| `CheckMate 7DX nivolumab docetaxel` | doi:10.1016/S1470-2045(25)00566-2 |
| `FDA Approval Summary[ti] AND pembrolizumab[ti] AND (microsatellite[ti] OR "mutational burden"[ti])` | doi:10.1158/1078-0432.CCR-18-4070; doi:10.1158/1078-0432.CCR-21-0327 |
