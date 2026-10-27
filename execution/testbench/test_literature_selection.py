"""Offline test van de selectie in de literatuurstudie (27 okt 2026): geen figuren/datasets als paper,
kerntermen in de outline, standaardwerken (voorstel -> OpenAlex-verificatie) en hun voorrang in de selectie.
Geen LLM, geen netwerk (OpenAlex en de relevantiescore worden vervangen).
Draaien: python execution/testbench/test_literature_selection.py"""
import os, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
os.chdir(ROOT)
for sub in ("", "pipeline"):
    sys.path.insert(0, os.path.join(ROOT, sub))
import openalex
import run_chapter_pipeline as rcp
from generate_outline import _core_term_problems
from literature_study import PaperCandidate

fails = []
def check(name, cond, extra=""):
    print(("OK   " if cond else "FAIL ") + name + ("" if cond else f"  -> {extra}"))
    if not cond: fails.append(name)

# 1. Geen figuren, tabellen, datasets
fig = "Figure 5. Data augmentation pipeline showing horizontal flip, vertical flip, rotation, and color jitter operations."
check("Zenodo-figuur van 26 okt herkend", openalex.looks_like_non_paper(fig))
check("tabel/bijlage/erratum herkend", all(openalex.looks_like_non_paper(t) for t in
      ("Table 2: Results on CIFAR-10", "Supplementary material for X", "Erratum: Mixup revisited")))
check("dataset-type herkend", openalex.looks_like_non_paper("CIFAR-10 augmented images", "dataset"))
check("echte papers niet geraakt", not any(openalex.looks_like_non_paper(t, ty) for t, ty in (
    ("AutoAugment: Learning Augmentation Strategies From Data", "article"),
    ("mixup: Beyond Empirical Risk Minimization", "preprint"),
    ("A survey on Image Data Augmentation for Deep Learning", "review"),
    ("Improved Regularization of Convolutional Neural Networks with Cutout", None))))
check("OpenAlex-zoekfilter bevat het type", "type:article|preprint" in openalex._PAPER_FILTER)

# 2. Kerntermen in de outline
core = ["data augmentation", "image classification", "limited data"]
ok_subs = [{"title": "Standard methods", "search_queries": [["data augmentation", "CIFAR-10"], ["mixup", "image classification"]]}]
bad_subs = [{"title": "3D pose", "search_queries": [["3D human pose", "synthetic rendering"]]}]
check("zoekopdrachten met kernterm: geen probleem", _core_term_problems(core, ok_subs) == [])
check("afgedwaalde zoekopdracht gemeld", len(_core_term_problems(core, bad_subs)) == 1)

# 3. Standaardwerken: voorstel -> verificatie in OpenAlex
def work(title, author, year, typ="article", abstract="An abstract about augmentation.", wid="W1"):
    return {"id": f"https://openalex.org/{wid}", "title": title, "publication_year": year, "type": typ,
            "authorships": [{"author": {"display_name": author}}],
            "abstract_inverted_index": {w: [i] for i, w in enumerate(abstract.split())}, "locations": []}
DB = {
    "AutoAugment: Learning Augmentation Strategies From Data": [work("AutoAugment: Learning Augmentation Strategies From Data", "Ekin D. Cubuk", 2019, wid="W1")],
    "mixup: Beyond Empirical Risk Minimization": [work("mixup: Beyond Empirical Risk Minimization", "Hongyi Zhang", 2017, wid="W2")],
    "Figure 3. Augmentation examples": [work("Figure 3. Augmentation examples", "A. Person", 2024, typ="dataset", wid="W3")],
}
real_fetch = openalex.fetch_by_title
openalex.fetch_by_title = lambda title, limit=5: DB.get(title, [])
outline = {"seminal_works": [
    {"title": "AutoAugment: Learning Augmentation Strategies From Data", "first_author": "Cubuk", "year": 2018, "order": 1},
    {"title": "mixup: Beyond Empirical Risk Minimization", "first_author": "Smith", "year": 2017, "order": 2},
    {"title": "A Completely Invented Paper on Augmentation", "first_author": "Nobody", "year": 2020, "order": 1},
    {"title": "Figure 3. Augmentation examples", "first_author": "Person", "year": 2024, "order": 1}]}
by_order, log = rcp.verify_seminal_works(outline)
openalex.fetch_by_title = real_fetch
status = {e["title"][:20]: e["status"] for e in log}
check("bestaand standaardwerk geverifieerd (jaar ±1)", [c.title for c in by_order.get(1, [])] == [
    "AutoAugment: Learning Augmentation Strategies From Data"] and by_order[1][0].seminal, by_order)
check("verkeerde eerste auteur -> niet toegevoegd", 2 not in by_order and status["mixup: Beyond Empiri"] == "metadata_mismatch", status)
check("verzonnen titel -> not_found", status["A Completely Invente"] == "not_found", status)
check("figuur als 'standaardwerk' -> unusable", status["Figure 3. Augmentati"] == "unusable", status)
m = rcp.seminal_metrics(log, [{"seminal": True, "extraction": {"x": 1}}])
check("metrieken standaardwerken", m["seminal_proposed"] == 4 and m["seminal_verified"] == 1 and m["seminal_not_found"] == 1
      and m["seminal_in_review"] == 1, m)

# 4. Selectie: bij gelijke score gaat het standaardwerk voor, ook met minder citaties
def cand(title, seminal=False, cites=0, score=5):
    c = PaperCandidate(paper_id=f"id:{title}", title=title, authors=["A"], year=2020, abstract="x", pdf_url=None,
                       source="openalex", seminal=seminal,
                       publication={"is_likely_peer_reviewed": True, "cited_by_count": cites})
    return c, {"score": score, "reason": ""}
picked = rcp.select_papers([cand("popular recent", cites=5000), cand("standard work", seminal=True, cites=100),
                            cand("less relevant seminal", seminal=True, cites=9000, score=3)], 2)
check("standaardwerk voor bij gelijke score; geen voorrang boven relevantie",
      [c.title for c, _ in picked] == ["standard work", "popular recent"], [c.title for c, _ in picked])

# 5. run_subsection: standaardwerken komen in de kandidatenpool, zonder dubbels, en de selectie toont ze
seminal_cand = cand("AutoAugment: Learning Augmentation Strategies From Data", seminal=True)[0]
def fake_gather(queries, category, seen=None, most_cited=False):
    out = []
    for c in (cand("AutoAugment: Learning Augmentation Strategies From Data")[0], cand("Some other paper")[0]):
        key = openalex.normalize(c.title)
        if key not in seen:
            seen[key] = c
            out.append(c)
    return out, []
real_gather, real_score = rcp.gather_candidates, rcp.score_relevance
rcp.gather_candidates = fake_gather
rcp.score_relevance = lambda main, sub, c: {"score": 5, "reason": "test"}
results, stats = rcp.run_subsection({"title": "Standard methods", "order": 1, "search_queries": [["a", "b"]]},
                                    "topic", {}, papers_per_subsection=5, seminal=[seminal_cand], extract=False)
rcp.gather_candidates, rcp.score_relevance = real_gather, real_score
titles = [r["title"] for r in results]
check("geen dubbel standaardwerk in de pool", titles.count("AutoAugment: Learning Augmentation Strategies From Data") == 1, titles)
check("standaardwerk geselecteerd en gemarkeerd", stats["seminal_selected"] == ["AutoAugment: Learning Augmentation Strategies From Data"]
      and stats["n_seminal_candidates"] == 1, stats)

print("\n" + ("ALLES OK" if not fails else f"{len(fails)} MISLUKT: {fails}"))
