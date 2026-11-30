#!/usr/bin/env python3
"""Phase 2: backward citation tracking from seed papers (OpenAlex) and an RIS file of the new records.
Usage: python3 citation_tracking.py <search_dir> <seed_doi> [<seed_doi> ...]
An OpenAlex key (optional) is read from the environment variable OPENALEX_API_KEY (never printed)."""
import csv, datetime, importlib.util, json, os, subprocess, sys, time
from pathlib import Path
here = Path(__file__).parent
spec = importlib.util.spec_from_file_location("pc", here / "pubmed_candidates.py"); pc = importlib.util.module_from_spec(spec); spec.loader.exec_module(pc)

def key():
    return os.environ.get("OPENALEX_API_KEY")

def oa(path, params):
    cmd = ["curl", "-s", "-f", "-m", "90", "-G", "https://api.openalex.org/" + path]
    p = dict(params); k = key()
    if k: p["api_key"] = k
    for kk, v in p.items(): cmd += ["--data-urlencode", f"{kk}={v}"]
    for i in range(4):
        r = subprocess.run(cmd, capture_output=True)
        if r.returncode == 0 and r.stdout: return json.loads(r.stdout)
        time.sleep(2 + 2*i)
    raise RuntimeError("OpenAlex failed " + path)

def main(outdir, seeds):
    out = Path(outdir)
    known_pmid, known_doi = set(), set()
    for f in ("candidates-phase2.csv", "europepmc-new.csv"):
        for row in csv.DictReader(open(out / f, encoding="utf-8")):
            if row.get("pmid"): known_pmid.add(row["pmid"])
            if row.get("doi"): known_doi.add(row["doi"].lower())
    refs = {}
    seedinfo = []
    for s in seeds:
        w = oa("works", {"filter": f"doi:https://doi.org/{s}", "select": "id,doi,title,referenced_works,referenced_works_count,cited_by_count"})["results"]
        if not w: seedinfo.append({"doi": s, "error": "no encontrada"}); continue
        w = w[0]; seedinfo.append({"doi": s, "oa_id": w["id"], "references_in_openalex": w["referenced_works_count"], "cited_by": w["cited_by_count"]})
        for r in w["referenced_works"]: refs.setdefault(r.split("/")[-1], []).append(s)
    ids = list(refs); works = []
    for i in range(0, len(ids), 50):
        d = oa("works", {"filter": "openalex:" + "|".join(ids[i:i+50]), "per-page": 50, "select": "id,doi,title,publication_year,type,ids,primary_location"})
        works += d["results"]; time.sleep(0.3)
    rows, pmids = [], []
    for w in works:
        doi = (w.get("doi") or "").replace("https://doi.org/", "").lower() or None
        pmid = ((w.get("ids") or {}).get("pmid") or "").rstrip("/").split("/")[-1] or None
        status = "already_captured" if (pmid and pmid in known_pmid) or (doi and doi in known_doi) else ("new" if pmid else "new_no_pmid")
        rows.append(dict(oa=w["id"].split("/")[-1], pmid=pmid or "", doi=doi or "", year=w.get("publication_year") or "", type=w.get("type") or "",
                         title=(w.get("title") or "").replace("\n", " "), seeds=";".join(refs[w["id"].split("/")[-1]]), status=status))
        if status == "new": pmids.append(pmid)
    with open(out / "citation-tracking.csv", "w", encoding="utf-8", newline="") as f:
        wr = csv.DictWriter(f, fieldnames=list(rows[0])); wr.writeheader(); wr.writerows(rows)
    recs = []
    for x in pc.efetch(pmids): recs += pc.parse(x)
    for r in recs: r["layers"] = ["T"]
    (out / "citation-tracking-new.ris").write_text("\n".join(pc.ris(r, ["T"]).replace("GU-TIME phase2", "GU-TIME phase2 citation-tracking") for r in recs), encoding="utf-8")
    summ = {"date": datetime.date.today().isoformat(), "seeds": seedinfo, "unique_references_in_openalex": len(ids), "resolved": len(works),
            "already_captured_n": sum(r["status"] == "already_captured" for r in rows), "new_with_pmid": len(pmids),
            "new_without_pmid": sum(r["status"] == "new_no_pmid" for r in rows),
            "preprints": [r["pmid"] for r in recs if r["doi"] and r["doi"].startswith(pc.PREPRINT)],
            "retracted": [r["pmid"] for r in recs if "Retracted Publication" in r["pts"]]}
    json.dump(summ, open(out / "counts-citation-tracking.json", "w"), ensure_ascii=False, indent=1)
    print(json.dumps(summ, ensure_ascii=False))

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])
