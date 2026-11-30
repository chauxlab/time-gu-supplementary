#!/usr/bin/env python3
"""Phase 2, second channel: run the same layers as pubmed_candidates.py in Europe PMC
(TITLE_ABS fields, no MeSH because the Europe PMC MESH field returned irrelevant records; no full-text search), drop what PubMed already captured (by PMID or DOI)
and write europepmc-new.ris/.csv and counts-europepmc.json. Standard library + curl.
Usage: python3 europepmc_candidates.py <search_dir>"""
import csv, datetime, html, json, re, subprocess, sys, time, urllib.parse
from pathlib import Path
EP = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"
T5 = '(TITLE_ABS:"tumor immune microenvironment" OR TITLE_ABS:"immune microenvironment" OR TITLE_ABS:"immune evasion" OR TITLE_ABS:"immune escape" OR TITLE_ABS:immunosuppress*)'
T3 = '(TITLE_ABS:"tumor immune microenvironment" OR TITLE_ABS:"immune microenvironment" OR TITLE_ABS:"immune evasion")'
G4 = '(TITLE_ABS:"prostate cancer" OR TITLE_ABS:urothelial OR TITLE_ABS:"bladder cancer" OR TITLE_ABS:"renal cell carcinoma")'
ICI = '(TITLE_ABS:immunotherap* OR TITLE_ABS:"PD-1" OR TITLE_ABS:"PD-L1")'
RES = '(TITLE_ABS:resistan* OR TITLE_ABS:refractory OR TITLE_ABS:nonrespon*)'
TECH = '(TITLE_ABS:spatial OR TITLE_ABS:"single-cell" OR TITLE_ABS:"multi-omics" OR TITLE_ABS:"artificial intelligence" OR TITLE_ABS:"deep learning" OR TITLE_ABS:"digital pathology")'
Q = ('(TITLE_ABS:immunohistochemistry OR TITLE_ABS:"flow cytometry" OR TITLE_ABS:multiplex OR TITLE_ABS:"mass cytometry" OR '
     'TITLE_ABS:"validation cohort" OR TITLE_ABS:"independent cohort" OR TITLE_ABS:"tissue microarray" OR TITLE_ABS:"patient samples" OR '
     'TITLE_ABS:"tumor samples" OR TITLE_ABS:"tumour samples" OR TITLE_ABS:"clinical trial" OR TITLE_ABS:"immune checkpoint inhibitor*" OR '
     'TITLE_ABS:"single-cell RNA" OR TITLE_ABS:"spatial transcriptom*")')
NOISE = 'NOT (PUB_TYPE:Editorial OR PUB_TYPE:Comment OR PUB_TYPE:"Published Erratum" OR PUB_TYPE:Letter OR PUB_TYPE:News)'
NOREV = 'NOT PUB_TYPE:Review'
TRIAL = '(PUB_TYPE:"Clinical Trial" OR PUB_TYPE:"Randomized Controlled Trial" OR PUB_TYPE:"Meta-Analysis" OR PUB_TYPE:"Systematic Review")'
TRIAL2 = '(PUB_TYPE:"Clinical Trial" OR PUB_TYPE:"Randomized Controlled Trial" OR PUB_TYPE:"Clinical Trial, Phase II" OR PUB_TYPE:"Clinical Trial, Phase III")'
BIOM = '(TITLE_ABS:biomarker* OR TITLE_ABS:"tumor microenvironment" OR TITLE_ABS:"immune infiltrat*" OR TITLE_ABS:"gene expression")'
LAYERS = [
 ("A1e", "A", f'{T5} AND {G4} AND {TRIAL} AND PUB_YEAR:[2018 TO 2026] {NOISE}', None),
 ("A2e", "A", f'{G4} AND {ICI} AND {BIOM} AND {TRIAL2} AND PUB_YEAR:[2018 TO 2026] {NOISE}', None),
 ("B1e", "B", f'{T5} AND {G4} AND {TECH} AND {Q} AND PUB_YEAR:[2020 TO 2026] {NOREV} {NOISE}', 100),
 ("B2e", "B", f'{T3} AND {G4} AND {ICI} AND {RES} AND {Q} AND PUB_YEAR:[2020 TO 2026] {NOREV} {NOISE}', 100),
 ("C1e", "C", f'{T5} AND {G4} AND PUB_TYPE:Review AND PUB_YEAR:[2023 TO 2026] {NOISE}', 30),
]
PREPRINT = ("10.1101/", "10.64898/", "10.21203/", "10.31219/", "10.31234/", "10.26434/", "10.32388/")

def call(params):
    cmd = ["curl", "-s", "-f", "-m", "90", "-G", EP] + sum([["--data-urlencode", f"{k}={v}"] for k, v in params.items()], [])
    for i in range(4):
        r = subprocess.run(cmd, capture_output=True)
        if r.returncode == 0 and r.stdout:
            try: return json.loads(r.stdout)
            except Exception: pass
        time.sleep(2 + 2*i)
    raise RuntimeError("Europe PMC did not respond")

def run_layer(q, cap):
    out, cursor, hit = [], "*", None
    while True:
        d = call({"query": q, "format": "json", "resultType": "core", "pageSize": 100, "cursorMark": cursor})
        hit = d["hitCount"]; res = d.get("resultList", {}).get("result", [])
        out += res
        nxt = d.get("nextCursorMark")
        if cap and len(out) >= cap: out = out[:cap]; break
        if not res or not nxt or nxt == cursor or len(out) >= hit: break
        cursor = nxt; time.sleep(0.4)
    return hit, out

def clean(t):
    return re.sub(r'<[^>]+>', '', html.unescape(html.unescape(t or ''))).strip()

def norm(r):
    doi = (r.get("doi") or "").lower() or None
    au = []
    for a in (r.get("authorList") or {}).get("author", []) or []:
        if a.get("lastName"): au.append(f"{a['lastName']}, {a.get('initials','')}".rstrip(", "))
        elif a.get("collectiveName"): au.append(a["collectiveName"])
    ji = r.get("journalInfo") or {}
    return dict(src=r.get("source"), id=r.get("id"), pmid=r.get("pmid"), doi=doi, title=clean(r.get("title")),
                ab=clean(r.get("abstractText")), authors=au, journal=(ji.get("journal") or {}).get("title") or r.get("bookOrReportDetails", {}).get("publisher", "") or "",
                vol=ji.get("volume"), iss=ji.get("issue"), year=str(r.get("pubYear") or ""), pages=r.get("pageInfo") or "",
                pts=[p for p in (r.get("pubTypeList") or {}).get("pubType", [])])

def ris(r, layers):
    L = ["TY  - JOUR"] + [f"AU  - {a}" for a in r["authors"]] + [f"TI  - {r['title']}"]
    if r["journal"]: L += [f"T2  - {r['journal']}", f"JO  - {r['journal']}"]
    if r["vol"]: L.append(f"VL  - {r['vol']}")
    if r["iss"]: L.append(f"IS  - {r['iss']}")
    if r["pages"]:
        if "-" in r["pages"]: sp, ep = r["pages"].split("-", 1); L += [f"SP  - {sp}", f"EP  - {ep}"]
        else: L.append(f"SP  - {r['pages']}")
    if r["year"]: L.append(f"PY  - {r['year']}")
    if r["doi"]: L += [f"DO  - {r['doi']}", f"UR  - https://doi.org/{r['doi']}"]
    if r["pmid"]: L += [f"AN  - {r['pmid']}", f"UR  - https://pubmed.ncbi.nlm.nih.gov/{r['pmid']}/"]
    else: L += [f"AN  - {r['src']}:{r['id']}"]
    if r["ab"]: L.append(f"AB  - {r['ab']}")
    L.append(f"KW  - GU-TIME layer {','.join(layers)}")
    note = f"GU-TIME phase2 europepmc {datetime.date.today().isoformat()}; layer {','.join(layers)}; source {r['src']}"
    if r["src"] == "PPR" or (r["doi"] and r["doi"].startswith(PREPRINT)): note += "; PREPRINT (look for the published version)"
    L += [f"N1  - {note}", "ER  - "]
    return "\n".join(L) + "\n"

def main(outdir):
    out = Path(outdir)
    known_pmid, known_doi = set(), set()
    for row in csv.DictReader(open(out / "candidates-phase2.csv", encoding="utf-8")):
        known_pmid.add(row["pmid"]);
        if row["doi"]: known_doi.add(row["doi"].lower())
    for row in csv.DictReader(open(out / "no-cap" / "candidates-phase2-no-cap.csv", encoding="utf-8")):
        pass  # records excluded by the PubMed cap do not count as already captured
    counts, pool = {}, {}
    for lid, cap, q, top in LAYERS:
        hit, res = run_layer(q, top)
        counts[lid] = {"layer": cap, "n_total": hit, "n_retrieved": len(res), "equation": q}
        for r in map(norm, res):
            key = r["doi"] or f"{r['src']}:{r['id']}"
            if key in pool: pool[key][1].append(lid)
            else: pool[key] = [r, [lid]]
    new, already = [], 0
    for r, ls in pool.values():
        if (r["pmid"] and r["pmid"] in known_pmid) or (r["doi"] and r["doi"] in known_doi): already += 1; continue
        new.append((r, ls))
    (out / "europepmc-new.ris").write_text("\n".join(ris(r, ls) for r, ls in new), encoding="utf-8")
    with open(out / "europepmc-new.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["source", "id", "pmid", "doi", "layers", "year", "journal", "type", "title", "preprint"])
        for r, ls in new:
            w.writerow([r["src"], r["id"], r["pmid"] or "", r["doi"] or "", ";".join(ls), r["year"], r["journal"], ";".join(r["pts"]), r["title"],
                        "yes" if r["src"] == "PPR" or (r["doi"] and r["doi"].startswith(PREPRINT)) else ""])
    summ = {"date": datetime.date.today().isoformat(), "layers": counts, "unique_in_europepmc": len(pool), "already_in_pubmed_434": already,
            "new_records": len(new), "new_preprints": sum(1 for r, _ in new if r["src"] == "PPR" or (r["doi"] and r["doi"].startswith(PREPRINT))),
            "without_abstract": sum(1 for r, _ in new if not r["ab"])}
    json.dump(summ, open(out / "counts-europepmc.json", "w"), ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in summ.items() if k != "layers"}, ensure_ascii=False))
    for k, v in counts.items(): print(k, v["n_total"], v["n_retrieved"])

if __name__ == "__main__":
    main(sys.argv[1])
