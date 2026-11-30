#!/usr/bin/env python3
"""Phase 2: claim-directed searches (X01-X05) in PubMed. Looks for the primary source and for evidence
that supports, contradicts or qualifies each claim. Output in <dir>/: targeted-candidates.csv (everything, flagged if already captured),
targeted-new.ris (only what was not captured before) and counts-targeted.json. Usage: python3 targeted_searches.py <search_dir>"""
import csv, datetime, importlib.util, json, sys
from pathlib import Path
here = Path(__file__).parent
spec = importlib.util.spec_from_file_location("pc", here / "pubmed_candidates.py"); pc = importlib.util.module_from_spec(spec); spec.loader.exec_module(pc)
GU = '("prostate cancer"[tiab] OR "prostatic neoplasms"[MeSH] OR urothelial[tiab] OR "bladder cancer"[tiab] OR "renal cell carcinoma"[tiab] OR "kidney neoplasms"[MeSH])'
ICI = '(immunotherap*[tiab] OR "immune checkpoint"[tiab] OR "PD-1"[tiab] OR "PD-L1"[tiab] OR pembrolizumab[tiab] OR nivolumab[tiab] OR atezolizumab[tiab])'
NOISE = pc.NOISE
D = "2015:2026[dp]"
Q = [
 ("X01a", "X01", "PD-L1 and TMB as predictors: meta-analyses, systematic reviews and trials",
  f'{GU} AND ("PD-L1"[tiab] OR "tumor mutational burden"[tiab] OR "tumour mutational burden"[tiab]) AND (predict*[tiab] OR biomarker*[tiab]) AND {ICI} AND ("Meta-Analysis"[pt] OR "Systematic Review"[pt] OR "Clinical Trial"[pt]) AND {D} {NOISE}', 40),
 ("X02a", "X02", "Immunologically cold prostate cancer: microenvironment and response",
  f'("prostate cancer"[tiab] OR "prostatic neoplasms"[MeSH]) AND ("immunologically cold"[tiab] OR "cold tumor"[tiab] OR "immune desert"[tiab] OR "immune-excluded"[tiab] OR "myeloid-derived suppressor"[tiab]) AND {ICI} AND {D} {NOISE}', 30),
 ("X02b", "X02", "Prostate cancer: responding subgroups (contrast)",
  f'("prostate cancer"[tiab] OR "prostatic neoplasms"[MeSH]) AND ({ICI.replace("(","",1)[:-1]}) AND ("mismatch repair"[tiab] OR "MSI-H"[tiab] OR "microsatellite instability"[tiab] OR CDK12[tiab] OR hypermutat*[tiab] OR "sipuleucel-T"[tiab]) AND {D} {NOISE}', 40),
 ("X03a", "X03", "Clear cell carcinoma: CD8 infiltrate, prognosis and response",
  f'("renal cell carcinoma"[tiab] OR "clear cell renal"[tiab]) AND (CD8[tiab]) AND (infiltrat*[tiab]) AND (prognos*[tiab] OR survival[tiab] OR response[tiab]) AND ({ICI.replace("(","",1)[:-1]} OR TCF1[tiab] OR exhaust*[tiab]) AND {D} {NOISE}', 40),
 ("X04a", "X04", "Urothelial carcinoma: TGF-β, T-cell exclusion and resistance to PD-L1 blockade",
  f'(urothelial[tiab] OR "bladder cancer"[tiab] OR "bladder neoplasms"[MeSH]) AND ("TGF-beta"[tiab] OR "TGF-β"[tiab] OR TGFβ[tiab] OR "transforming growth factor"[tiab]) AND (exclusion[tiab] OR excluded[tiab] OR resistan*[tiab] OR nonrespon*[tiab]) AND {ICI} AND {D} {NOISE}', 30),
 ("X04b", "X04", "Title search for a known primary source (Mariathasan 2018)",
  'TGFβ attenuates tumour response to PD-L1 blockade by contributing to exclusion of T cells[ti]', 5),
 ("X05a", "X05", "GU: spatial, multi-omic or AI signatures versus PD-L1/TMB with external validation",
  f'{GU} AND (spatial[tiab] OR "single-cell"[tiab] OR multiomic*[tiab] OR "multi-omics"[tiab] OR "artificial intelligence"[tiab] OR "deep learning"[tiab] OR "machine learning"[tiab]) AND {ICI} AND ("external validation"[tiab] OR "independent cohort"[tiab] OR "validation cohort"[tiab] OR "independent validation"[tiab]) AND ("PD-L1"[tiab] OR "tumor mutational burden"[tiab]) AND {D} NOT Review[pt] {NOISE}', 40),
]
def main(outdir):
    out = Path(outdir)
    known = {}
    for f in ("candidates-phase2.csv", "europepmc-new.csv", "citation-tracking.csv"):
        for r in csv.DictReader(open(out / f, encoding="utf-8")):
            for k in ([r["pmid"]] if r.get("pmid") else []) + ([r["doi"].lower()] if r.get("doi") else []): known[k] = f
    counts, pool = {}, {}
    for qid, claim, desc, term, cap in Q:
        n, ids, _ = pc.esearch(term, cap, "relevance")
        counts[qid] = {"claim": claim, "description": desc, "n_total": n, "n_retrieved": len(ids), "equation": term}
        for p in ids: pool.setdefault(p, []).append(qid)
    recs = []
    for x in pc.efetch(list(pool)): recs += pc.parse(x)
    rows, newrecs = [], []
    for r in recs:
        src = known.get(r["pmid"]) or (known.get(r["doi"]) if r["doi"] else None)
        r["layers"] = ["X:" + ",".join(pool[r["pmid"]])]
        rows.append([r["pmid"], r["doi"] or "", ";".join(pool[r["pmid"]]), r["year"], r["journal"], ";".join(r["pts"]), r["title"], src or "NEW",
                     "yes" if r["doi"] and r["doi"].startswith(pc.PREPRINT) else "", "yes" if "Retracted Publication" in r["pts"] else ""])
        if not src: newrecs.append(r)
    with open(out / "targeted-candidates.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "doi", "queries", "year", "journal", "pubmed_type", "title", "already_captured_in", "preprint", "retracted"]); w.writerows(rows)
    (out / "targeted-new.ris").write_text("\n".join(pc.ris(r, r["layers"]) for r in newrecs), encoding="utf-8")
    json.dump({"date": datetime.date.today().isoformat(), "queries": counts, "unique": len(recs), "new": len(newrecs), "already_captured": len(recs) - len(newrecs)},
              open(out / "counts-targeted.json", "w"), ensure_ascii=False, indent=1)
    print(len(recs), "unique;", len(newrecs), "new")
    for k, v in counts.items(): print(k, v["n_total"], v["n_retrieved"])
if __name__ == "__main__":
    main(sys.argv[1])
