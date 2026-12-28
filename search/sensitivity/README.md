# Sensitivity search without the per-layer caps

Layers B1f and B2f of the PubMed search were capped at the 100 most relevant records (PubMed Best Match). To estimate what the caps left out, the uncapped lists generated on 2026-11-16 (`search/records/no-cap/`) were compared with the 819 candidates of the main search by PMID and DOI.

- 469 PubMed records were not among the candidates (B1f 403; B2f 36; both 30). Publication years: 2026 = 135; 2025 = 116; 2024 = 71; 2023 = 72; 2022 = 41; 2021 = 22; 2020 = 12. Four preprints; no retracted record.
- `uncapped-records-triage.csv` lists the 469 records with a triage **by title** done by the language model (not by the author): shortlist 24; discard by title, preclinical or other tumor 111; discard by title, bioinformatic signature 32; no clinical signal in the title 302.
- Not covered: Europe PMC (layer B1e was also capped, 393 to 100) and the claim-directed searches (capped by relevance); searches were run on 2026-11-16 and exclude later publications.
- The 465 of these records that were not preprints or editorial notices entered the blinded human screening (see `screening/`).
