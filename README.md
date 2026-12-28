# Supplementary material: The Tumor Immune Microenvironment in Prostate, Urothelial and Renal Cancers: How Strong Is the Evidence?

Supplementary material for a narrative critical review by Alcides Chaux, prepared for submission to *Biomedicines* (MDPI). Table S1 gives the search equations, counts and selection flow; the folders below hold the records behind them.

Archived in Zenodo (DOI resolving to the latest version): https://doi.org/10.5281/zenodo.24692457

| Path | Content |
|---|---|
| `S1_search-equations.md` | Search equations, counts, selection flow and ClinicalTrials.gov records cited |
| `search/records/` | Bibliographic records retrieved in each search step (CSV, RIS); `no-cap/` holds the uncapped run |
| `search/counts/` | Counts per query and date (JSON) |
| `search/registry/` | ClinicalTrials.gov records checked against each research gap |
| `selection/` | Core list of studies read in full (`core-list.*`), studies without an available full text, overlapping cohorts, and `study-id-key.csv` (study identifier, reference, DOI, PMID) |
| `verification/figure-verification.csv` | Question-by-question check of the figures cited against the source. Answer: C = confirmed, K = corrected, N = cannot affirm. Study identifiers (E-xxx) are explained in `selection/study-id-key.csv`; V-xxx codes are internal identifiers of the cited values |
| `references/` | Reference list as cited (Markdown and RIS) |
| `figures/` | Figure 1 (SVG, PNG at 300 dpi), Figure 2 (SVG, PDF, PNG at 300 dpi) and Supplementary Figure S2, flow of records (SVG, PNG), as in the revised manuscript |
| `search/sensitivity/` | Sensitivity search without the per-layer caps: 469 records the caps left out, with a title triage by the model |
| `screening/` | Blinded human screening of the model's selection: agreement and kappa for titles and abstracts |
| `LICENSE.md` | CC BY 4.0 (data and documents), MIT (code) |
| `CITATION.cff` | Citation metadata |
| `scripts/` | Python scripts for the searches (PubMed, Europe PMC, OpenAlex, ClinicalTrials.gov) and the editorial-notice check |

Notes
- Full texts and abstracts of the reviewed studies are not included (publisher rights); records carry DOI and PMID for retrieval.
- Searches ran against public services in November 2026; results depend on the date. The scripts write all outputs to one working directory; the files here are grouped by type.
- `scripts/citation_tracking.py` reads an optional OpenAlex key from the environment variable `OPENALEX_API_KEY`.
- Layers: A1, A2, B1f, B2f, C1f (PubMed); A1e-C1e (Europe PMC); X01-X05 (claim-directed searches); T (citation tracking). Equations are in S1.
- Core-list levels: core = read in full text and used for the figures cited; extended = additional studies read at abstract or partial full-text level; foundational and preclinical as labeled.
