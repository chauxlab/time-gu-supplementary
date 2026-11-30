#!/usr/bin/env python3
"""Phase 2: editorial check of all candidates with a PMID. Queries PubMed (efetch) for
retractions, expressions of concern, errata and republications (CommentsCorrections) and the publication type "Retracted Publication".
Output: <dir>/editorial-notices.csv and counts-notices.json. Usage: python3 editorial_notices.py <search_dir>"""
import csv, datetime, importlib.util, json, sys
import xml.etree.ElementTree as ET
from pathlib import Path
here = Path(__file__).parent
spec = importlib.util.spec_from_file_location("pc", here / "pubmed_candidates.py"); pc = importlib.util.module_from_spec(spec); spec.loader.exec_module(pc)
FILES = ["candidates-phase2.csv", "europepmc-new.csv", "citation-tracking.csv", "targeted-candidates.csv"]
REF = {"RetractionIn": "RETRACTED", "PartialRetractionIn": "PARTIAL_RETRACTION", "ExpressionOfConcernIn": "EXPRESSION_OF_CONCERN",
       "ErratumIn": "ERRATUM", "CorrectionIn": "CORRECTION", "RepublishedIn": "REPUBLISHED"}
def main(outdir):
    out = Path(outdir); meta = {}; nopmid = []
    for f in FILES:
        for r in csv.DictReader(open(out / f, encoding="utf-8")):
            if r.get("pmid"): meta.setdefault(r["pmid"], (r.get("doi", ""), r.get("title", "")[:100], f))
            else: nopmid.append((r.get("doi", ""), r.get("title", "")[:100], f))
    pmids = list(meta); rows = []
    for x in pc.efetch(pmids):
        root = ET.fromstring(x)
        for pa in root.findall("PubmedArticle"):
            mc = pa.find("MedlineCitation"); pmid = mc.findtext("PMID")
            flags = []
            for c in mc.findall("CommentsCorrectionsList/CommentsCorrections"):
                if c.get("RefType") in REF: flags.append(f"{REF[c.get('RefType')]}:{(c.findtext('PMID') or c.findtext('RefSource') or '')[:60]}")
            pts = [p.text for p in mc.findall("Article/PublicationTypeList/PublicationType")]
            title = "".join(mc.find("Article/ArticleTitle").itertext())
            if "Retracted Publication" in pts: flags.append("RETRACTED:publication_type")
            if "Retraction of Publication" in pts: flags.append("AVISO_DE_RETRACTACION:is_the_notice")
            if "Published Erratum" in pts: flags.append("ERRATUM:is_the_notice")
            if title.upper().startswith(("RETRACTED", "WITHDRAWN", "EXPRESSION OF CONCERN")): flags.append("TITLE:" + title[:40])
            if flags:
                d = meta.get(pmid, ("", "", ""))
                rows.append([pmid, d[0], d[2], title[:110], " | ".join(sorted(set(flags)))])
    with open(out / "editorial-notices.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f); w.writerow(["pmid", "doi", "origin", "title", "notices"]); w.writerows(rows)
    json.dump({"date": datetime.date.today().isoformat(), "pmids_reviewed": len(pmids), "with_notices": len(rows), "without_pmid_not_reviewed": len(nopmid)},
              open(out / "counts-notices.json", "w"), ensure_ascii=False, indent=1)
    print(len(pmids), "reviewed;", len(rows), "with notices;", len(nopmid), "without PMID")
    for r in rows: print(r[0], "|", r[2][:16], "|", r[3][:70], "|", r[4][:90])
if __name__ == "__main__":
    main(sys.argv[1])
