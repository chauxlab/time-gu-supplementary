#!/usr/bin/env python3
"""Phase 2: run the layered search equations in PubMed (E-utilities) and write
candidates-phase2.csv, candidates-phase2.ris and counts-phase2.json.
Standard library only. Usage: python3 -I pubmed_candidates.py <output_dir>
No personal data are sent to NCBI (only the equations)."""
import json, sys, time, subprocess, csv, re, datetime
import xml.etree.ElementTree as ET

BASE = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/"
TOOL = "tool=narrative-review-search"

T5 = '("tumor microenvironment"[MeSH] OR "immune microenvironment"[tiab] OR "immune evasion"[tiab] OR "immune escape"[tiab] OR immunosuppressi*[tiab])'
T3 = '("tumor microenvironment"[MeSH] OR "immune microenvironment"[tiab] OR "immune evasion"[tiab])'
G4 = '("prostate cancer"[tiab] OR urothelial[tiab] OR "bladder cancer"[tiab] OR "renal cell carcinoma"[tiab])'
ICI = '(immunotherap*[tiab] OR "PD-1"[tiab] OR "PD-L1"[tiab])'
RES = '(resistan*[tiab] OR refractory[tiab] OR nonrespon*[tiab])'
TECH = '(spatial[tiab] OR "single-cell"[tiab] OR "multi-omics"[tiab] OR "artificial intelligence"[tiab] OR "deep learning"[tiab] OR "digital pathology"[tiab])'
Q = ('(immunohistochemistry[tiab] OR "flow cytometry"[tiab] OR multiplex[tiab] OR "mass cytometry"[tiab] OR '
     '"validation cohort"[tiab] OR "independent cohort"[tiab] OR "tissue microarray"[tiab] OR "patient samples"[tiab] OR '
     '"tumor samples"[tiab] OR "tumour samples"[tiab] OR "clinical trial"[tiab] OR "immune checkpoint inhibitor*"[tiab] OR '
     '"single-cell RNA"[tiab] OR "spatial transcriptom*"[tiab])')
HUM = 'NOT (animals[MeSH] NOT humans[MeSH])'
NOISE = 'NOT (Editorial[pt] OR Comment[pt] OR "Published Erratum"[pt] OR Letter[pt] OR News[pt])'

LAYERS = [
 ("A1", "A", f'{T5} AND {G4} AND ("Clinical Trial"[pt] OR "Randomized Controlled Trial"[pt] OR "Meta-Analysis"[pt] OR "Systematic Review"[pt]) AND 2018:2026[dp] {NOISE}', None, "relevance"),
 ("A2", "A", f'{G4} AND {ICI} AND (biomarker*[tiab] OR "tumor microenvironment"[MeSH] OR "immune infiltrat*"[tiab] OR "gene expression"[tiab]) AND ("Clinical Trial"[pt] OR "Randomized Controlled Trial"[pt] OR "Clinical Trial, Phase II"[pt] OR "Clinical Trial, Phase III"[pt]) AND 2018:2026[dp] {NOISE}', None, "relevance"),
 ("B1f", "B", f'{T5} AND {G4} AND {TECH} AND {Q} AND 2020:2026[dp] NOT Review[pt] {HUM} {NOISE}', 100, "relevance"),
 ("B2f", "B", f'{T3} AND {G4} AND {ICI} AND {RES} AND {Q} AND 2020:2026[dp] NOT Review[pt] {HUM} {NOISE}', 100, "relevance"),
 ("C1f", "C", f'{T5} AND {G4} AND Review[pt] AND 2023:2026[dp] {NOISE}', 30, "relevance"),
]

def post(endpoint, params, retries=4):
    """POST with curl (uses the system certificate store; TLS verification is not disabled)."""
    cmd = ["curl", "-s", "-f", "-m", "90", BASE + endpoint, "--data-urlencode", TOOL]
    for k, v in params.items(): cmd += ["--data-urlencode", f"{k}={v}"]
    for i in range(retries):
        r = subprocess.run(cmd, capture_output=True)
        if r.returncode == 0 and r.stdout: return r.stdout
        time.sleep(2 + 2*i)
    raise RuntimeError("failed " + endpoint)

def esearch(term, retmax, sort):
    d = json.loads(post("esearch.fcgi", {"db": "pubmed", "term": term, "retmax": 10000 if retmax is None else retmax,
                                         "retmode": "json", "sort": sort}))["esearchresult"]
    time.sleep(0.5)
    return int(d["count"]), d["idlist"], d.get("querytranslation", "")

def efetch(pmids):
    out = []
    for i in range(0, len(pmids), 100):
        chunk = pmids[i:i+100]
        out.append(post("efetch.fcgi", {"db": "pubmed", "id": ",".join(chunk), "retmode": "xml"})); time.sleep(0.5)
    return out

PREPRINT = ("10.1101/", "10.64898/", "10.21203/", "10.31219/", "10.31234/", "10.26434/", "10.32388/")

def parse(xml_bytes):
    root = ET.fromstring(xml_bytes)
    recs = []
    for pa in root.findall("PubmedArticle"):
        mc = pa.find("MedlineCitation"); art = mc.find("Article")
        pmid = mc.findtext("PMID")
        title = "".join(art.find("ArticleTitle").itertext()).strip()
        ab = " ".join("".join(t.itertext()).strip() for t in art.findall("Abstract/AbstractText"))
        authors = []
        for a in art.findall("AuthorList/Author"):
            ln = a.findtext("LastName"); ini = a.findtext("Initials")
            if ln: authors.append(f"{ln}, {ini}" if ini else ln)
            elif a.findtext("CollectiveName"): authors.append(a.findtext("CollectiveName"))
        j = art.find("Journal")
        jt = j.findtext("Title") or ""
        ji = j.find("JournalIssue")
        vol = ji.findtext("Volume"); iss = ji.findtext("Issue")
        year = ji.findtext("PubDate/Year") or (ji.findtext("PubDate/MedlineDate") or "")[:4]
        pages = art.findtext("Pagination/MedlinePgn") or art.findtext("ELocationID") or ""
        doi = None
        for e in art.findall("ELocationID"):
            if e.get("EIdType") == "doi": doi = e.text
        for e in pa.findall("PubmedData/ArticleIdList/ArticleId"):
            if e.get("IdType") == "doi" and not doi: doi = e.text
        pts = [p.text for p in art.findall("PublicationTypeList/PublicationType")]
        recs.append(dict(pmid=pmid, title=title, ab=ab, authors=authors, journal=jt, vol=vol, iss=iss, year=year,
                         pages=pages if "." not in pages[:1] else "", doi=(doi or "").lower() or None, pts=pts))
    return recs

def ris(r, layers):
    L = ["TY  - JOUR"]
    L += [f"AU  - {a}" for a in r["authors"]]
    L.append(f"TI  - {r['title']}")
    if r["journal"]: L += [f"T2  - {r['journal']}", f"JO  - {r['journal']}"]
    if r["vol"]: L.append(f"VL  - {r['vol']}")
    if r["iss"]: L.append(f"IS  - {r['iss']}")
    if r["pages"]:
        pg = r["pages"]
        if "-" in pg:
            sp, ep = pg.split("-", 1); L += [f"SP  - {sp}", f"EP  - {ep}"]
        else: L.append(f"SP  - {pg}")
    if r["year"]: L.append(f"PY  - {r['year']}")
    if r["doi"]: L += [f"DO  - {r['doi']}", f"UR  - https://doi.org/{r['doi']}"]
    L += [f"AN  - {r['pmid']}", f"UR  - https://pubmed.ncbi.nlm.nih.gov/{r['pmid']}/"]
    if r["ab"]: L.append(f"AB  - {r['ab']}")
    L.append(f"KW  - GU-TIME layer {','.join(layers)}")
    note = f"GU-TIME phase2 {datetime.date.today().isoformat()}; layer {','.join(layers)}"
    if r["doi"] and r["doi"].startswith(PREPRINT): note += "; PREPRINT (look for the published version)"
    if "Retracted Publication" in r["pts"]: note += "; RETRACTED"
    L.append(f"N1  - {note}")
    L.append("ER  - ")
    return "\n".join(L) + "\n"

def main(outdir):
    counts, by_pmid = {}, {}
    for lid, cap, term, retmax, sort in LAYERS:
        n, ids, trans = esearch(term, retmax, sort)
        counts[lid] = {"layer": cap, "n_total": n, "n_retrieved": len(ids), "equation": term}
        for p in ids: by_pmid.setdefault(p, []).append(lid)
    pmids = list(by_pmid)
    recs = []
    for x in efetch(pmids): recs += parse(x)
    got = {r["pmid"] for r in recs}
    missing = [p for p in pmids if p not in got]
    # deduplicate by DOI (same work, different PMID)
    seen, uniq, dup = {}, [], []
    for r in recs:
        r["layers"] = by_pmid[r["pmid"]]
        d = r["doi"]
        if d and d in seen:
            seen[d]["layers"] = sorted(set(seen[d]["layers"] + r["layers"])); dup.append(r["pmid"]); continue
        if d: seen[d] = r
        uniq.append(r)
    with open(f"{outdir}/candidates-phase2.ris", "w", encoding="utf-8") as f:
        f.write("\n".join(ris(r, r["layers"]) for r in uniq))
    with open(f"{outdir}/candidates-phase2.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "doi", "layers", "year", "journal", "pubmed_type", "title", "preprint", "retracted"])
        for r in uniq:
            w.writerow([r["pmid"], r["doi"] or "", ";".join(r["layers"]), r["year"], r["journal"], ";".join(r["pts"]), r["title"],
                        "yes" if r["doi"] and r["doi"].startswith(PREPRINT) else "", "yes" if "Retracted Publication" in r["pts"] else ""])
    summ = {"date": datetime.date.today().isoformat(), "layers": counts, "unique_pmids_with_overlap": len(pmids),
            "unique_records_after_doi_dedup": len(uniq), "duplicates_by_doi": dup, "without_metadata": missing,
            "without_doi": sum(1 for r in uniq if not r["doi"]), "without_abstract": sum(1 for r in uniq if not r["ab"]),
            "preprints": [r["pmid"] for r in uniq if r["doi"] and r["doi"].startswith(PREPRINT)],
            "retracted": [r["pmid"] for r in uniq if "Retracted Publication" in r["pts"]]}
    json.dump(summ, open(f"{outdir}/counts-phase2.json", "w"), ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in summ.items() if k != "layers"}, ensure_ascii=False))
    for k, v in counts.items(): print(k, v["n_total"], v["n_retrieved"])

if __name__ == "__main__":
    main(sys.argv[1])
