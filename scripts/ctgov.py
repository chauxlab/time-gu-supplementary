#!/usr/bin/env python3
"""Phase 2/8: ClinicalTrials.gov searches (public API v2, no key, no personal data) to check whether research gaps L1-L6 have
registered trials. Output: <dir>/ctgov-gaps.csv and counts-ctgov.json. Usage: python3 ctgov.py <search_dir>"""
import csv, datetime, json, subprocess, sys
API = "https://clinicaltrials.gov/api/v2/studies"
FIELDS = "NCTId,BriefTitle,OverallStatus,Phase,EnrollmentCount,StartDate,StudyType,Condition,InterventionName"
Q = [
 ("T01", "L1", "urothelial TMB/PD-L1 interaction", {"query.cond": "urothelial carcinoma OR bladder cancer", "query.term": "(biomarker OR \"tumor mutational burden\") AND (pembrolizumab OR nivolumab OR atezolizumab OR durvalumab OR avelumab) AND randomized"}),
 ("T02", "L2", "renal functional CD8 / immunofluorescence biomarker", {"query.cond": "renal cell carcinoma", "query.term": "(\"CD8\" OR immunofluorescence OR exhausted OR \"biomarker-driven\") AND (nivolumab OR pembrolizumab OR immunotherapy)"}),
 ("T03", "L3", "urothelial and TGF-β", {"query.cond": "urothelial carcinoma OR bladder cancer", "query.term": "TGF OR \"TGF-beta\" OR \"transforming growth factor\""}),
 ("T04", "L4", "acquired resistance with biopsy at progression", {"query.cond": "renal cell carcinoma OR urothelial carcinoma", "query.term": "(\"biopsy at progression\" OR \"serial biopsies\" OR \"paired biopsies\") AND (\"checkpoint\" OR immunotherapy)"}),
 ("T05", "L5", "bladder and spatial profiling", {"query.cond": "bladder cancer OR urothelial carcinoma", "query.term": "spatial OR \"spatial transcriptomics\" OR \"multiplex immunofluorescence\""}),
 ("T06", "L6", "prostate dMMR/MSI-H and immunotherapy", {"query.cond": "prostate cancer", "query.term": "(\"mismatch repair\" OR MSI-H OR \"microsatellite instability\") AND (pembrolizumab OR nivolumab OR immunotherapy OR checkpoint)"}),
 ("T07", "L6", "prostate anti-PD-1 plus androgen deprivation", {"query.cond": "prostate cancer", "query.term": "(androgen deprivation OR ADT) AND (pembrolizumab OR nivolumab OR cemiplimab OR \"PD-1\")"}),
]
def run(params):
    cmd = ["curl", "-s", "-m", "60", "-G", API]
    for k, v in {**params, "pageSize": "25", "countTotal": "true", "fields": FIELDS}.items():
        cmd += ["--data-urlencode", f"{k}={v}"]
    return json.loads(subprocess.run(cmd, capture_output=True).stdout or b"{}")
def main(outdir):
    rows, counts = [], {}
    for qid, gap, desc, p in Q:
        d = run(p); tot = d.get("totalCount", 0); st = d.get("studies", [])
        counts[qid] = {"gap": gap, "description": desc, "n_total": tot, "n_listed": len(st), "parameters": p}
        for s in st:
            ps = s["protocolSection"]; idm, stm, dm = ps["identificationModule"], ps["statusModule"], ps.get("designModule", {})
            rows.append([qid, gap, idm["nctId"], idm.get("briefTitle", "")[:150], stm.get("overallStatus", ""), ",".join(dm.get("phases", []) or []),
                         dm.get("enrollmentInfo", {}).get("count", ""), (stm.get("startDateStruct") or {}).get("date", ""), dm.get("studyType", "")])
    with open(f"{outdir}/ctgov-gaps.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["search", "gap", "nct", "title", "status", "phase", "n", "start", "type"]); w.writerows(rows)
    json.dump({"date": datetime.date.today().isoformat(), "queries": counts}, open(f"{outdir}/counts-ctgov.json", "w"), ensure_ascii=False, indent=1)
    for k, v in counts.items(): print(k, v["gap"], v["n_total"], v["n_listed"], "|", v["description"])
if __name__ == "__main__":
    main(sys.argv[1])
