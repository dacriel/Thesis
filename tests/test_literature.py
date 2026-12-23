"""Offline tests van de nieuwe literatuurstap: geen LLM-aanroepen (die worden vervangen), geen netwerk."""
import os, sys, json, tempfile
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
os.chdir(ROOT)
for sub in ["", "literature", "research_design"]:
    sys.path.insert(0, os.path.join(ROOT, sub))
os.environ.setdefault("OPENAI_API_KEY", "sk-dummy-offline-test")
import literature_study as ls
import run_chapter_pipeline as rcp
import generate_chapter as gc
import formulate_research_programme as frp

fails = []
def check(name, cond, extra=""):
    print(("OK   " if cond else "FAIL ") + name + ("" if cond else f"  -> {extra}"))
    if not cond: fails.append(name)

SRC = ("We propose CutMix for image classi-\nfication. Our method improves top-1 accuracy by 2.3% on ImageNet, "
       "reaching 78.6% with ResNet-50. \u201cCutMix consistently outperforms Mixup and Cutout on all benchmarks\u201d "
       "we observed. Training used 300 epochs.")

# 1. citaten: letterlijk (ook met afbreekstreepje/typografische quotes) vs. geparafraseerd
kept, removed = ls.verify_quotes(["CutMix consistently outperforms Mixup and Cutout on all benchmarks",
                                  "for image classification",
                                  "CutMix ... outperforms Mixup and Cutout",
                                  "CutMix always beats every other method"], SRC)
check("letterlijke citaten behouden (incl. afbreking en ...)", len(kept) == 3, kept)
check("geparafraseerd citaat geschrapt", removed == ["CutMix always beats every other method"], removed)

# 2. kerncijfers: getal moet in de tekst staan
kn = [{"metric": "top-1", "value": "78.6%", "condition": "ResNet-50"},
      {"metric": "gain", "value": "2.3%"}, {"metric": "epochs", "value": "300"},
      {"metric": "top-1", "value": "79.1%"}, {"metric": "x", "value": "n/a"}]
kept, removed = ls.verify_key_numbers(kn, SRC)
check("bestaande cijfers behouden", [k["value"] for k in kept] == ["78.6%", "2.3%", "300"], kept)
check("verzonnen cijfer + waarde zonder getal geschrapt", [k["value"] for k in removed] == ["79.1%", "n/a"], removed)
check("geen valse match op deelgetal (78.6 vs 8.6)", not ls.verify_key_numbers([{"value": "8.6"}], SRC)[0])

# 3. herstellus: ronde 0 heeft een probleem, ronde 1 niet -> betrouwbaar na 1 herstelronde
calls = {"extract": [], "check": 0}
def fake_extract(title, text, feedback=None):
    calls["extract"].append(feedback)
    return {"research_question": "q " * 50, "methodology": "m " * 50, "experimental_setup": "s " * 50,
            "results": "r " * 50, "limitations": ls.NOT_MENTIONED,
            "key_numbers": [{"metric": "top-1", "value": "78.6%"}, {"metric": "bad", "value": "99.9%"}],
            "quotes": ["CutMix consistently outperforms Mixup and Cutout on all benchmarks", "verzonnen citaat hier"]}
def fake_check(src, extraction):
    calls["check"] += 1
    return [{"field": "results", "claim": "x", "problem": "niet in tekst"}] if calls["check"] == 1 else []
ls.extract_structured, ls.check_extraction = fake_extract, fake_check
ls.complete_short_fields = lambda t, s, e: []
out = ls.extract_with_verification("T", SRC)
r = out["reliability"]
check("na herstel betrouwbaar, 1 herstelronde", r["reliable"] and r["repair_rounds"] == 1 and r["initial_issues"] == 1, r)
check("feedback van ronde 0 meegegeven aan ronde 1", calls["extract"][1] and "niet in tekst" in calls["extract"][1], calls)
check("verzonnen citaat en cijfer geschrapt", out["extraction"]["quotes"] == [
    "CutMix consistently outperforms Mixup and Cutout on all benchmarks"] and
      [k["value"] for k in out["extraction"]["key_numbers"]] == ["78.6%"], out["extraction"])

# 4. blijvend probleem -> niet betrouwbaar, max 2 herstelrondes, beste ronde gekozen
calls = {"extract": [], "check": 0}
ls.check_extraction = lambda s, e: [{"field": "results", "claim": "y", "problem": "blijft fout"}]
out = ls.extract_with_verification("T", SRC)
check("blijvend probleem -> NIET betrouwbaar na 3 pogingen", not out["reliability"]["reliable"]
      and len(calls["extract"]) == 3 and out["reliability"]["issues_remaining"], out["reliability"])

# 5. selectie: score >= 4, dan peer review/citaties
def cand(i, pr, cites):
    return ls.PaperCandidate(paper_id=f"id{i}", title=f"t{i}", authors=["A B"], year=2020, abstract="a", pdf_url="u",
                             source="arxiv", publication={"is_likely_peer_reviewed": pr, "cited_by_count": cites})
scored = [(cand(1, False, 5), {"score": 5}), (cand(2, True, 100), {"score": 4}), (cand(3, True, 10), {"score": 4}),
          (cand(4, True, 9999), {"score": 3}), (cand(5, False, 0), {"score": 4})]
sel = [c.paper_id for c, _ in rcp.select_papers(scored, 3)]
check("selectie: score 5 eerst, dan peer reviewed+citaties, score 3 nooit", sel == ["id1", "id2", "id3"], sel)

# 6. hoofdstuk: subonderwerp zonder papers vervalt; waarschuwing enkel voor onopgeloste problemen
with tempfile.TemporaryDirectory() as tmp:
    folder = os.path.join(tmp, "T")
    os.makedirs(folder)
    good = rcp.build_paper_result(cand(1, True, 5), True, {"score": 5}, True, out["extraction"],
                                  {"reliable": True, "issues_remaining": []})
    json.dump([good], open(os.path.join(folder, "Sub_A_20260101_000000.json"), "w"))
    json.dump([], open(os.path.join(folder, "Sub_B_20260101_000000.json"), "w"))
    outline = {"main_topic": "T", "subsections": [{"title": "Sub A", "order": 1}, {"title": "Sub B", "order": 2}]}
    data = gc.load_chapter_data(outline, base_output_folder=tmp)
    check("subonderwerp zonder papers vervalt", [d["title"] for d in data] == ["Sub A"], data)
check("geen waarschuwing voor betrouwbaar paper", gc.remaining_issues_warning({"reliable": True}) is None)
check("waarschuwing voor onopgelost probleem",
      "blijft fout" in (gc.remaining_issues_warning({"reliable": False, "issues_remaining": [
          {"claim": "y", "problem": "blijft fout"}]}) or ""))

# 7. bewijstabel + citatiecontrole van het onderzoeksprogramma
unreliable = dict(good, title="U", authors=["Zed Q"], published_year=2021,
                  reliability={"reliable": False, "issues_remaining": [{"claim": "c"}]})
table = gc.build_evidence_table({"id1": {"paper": good, "sections": ["Sub A"]},
                                 "id2": {"paper": unreliable, "sections": ["Sub A"]}})
check("bewijstabel: cite_as en reliable", [(e["cite_as"], e["reliable"]) for e in table] ==
      [("(B, 2020)", True), ("(Q, 2021)", False)], table)
prog = {"hypotheses": [{"based_on_literature": True, "literature_papers_cited": ["(B, 2020)"]},
                       {"based_on_literature": True, "literature_papers_cited": ["(Q, 2021)"]},
                       {"based_on_literature": True, "literature_papers_cited": ["(Nobody et al., 2019)"]}]}
problems = frp.check_citations_against_evidence(prog, table)
check("citatiecontrole: onbetrouwbaar + onbekend gemeld, betrouwbaar niet",
      len(problems) == 2 and "reliable=false" in problems[0] and "niet (exact)" in problems[1], problems)
frp._drop_invalid_citations(prog, table)
check("na schrappen: enkel betrouwbare citaties, anders based_on_literature=false",
      [h["based_on_literature"] for h in prog["hypotheses"]] == [True, False, False], prog)

# 8. referentieregel blijft parseerbaar voor de LaTeX-.bib (één link zonder spaties)
sys.path.insert(0, os.path.join(ROOT, "thesis_writing"))
import literature_chapter as lc
import write_latex_project as wlp
oa = dict(good, paper_id="https://doi.org/10.1109/cvpr.2016.90", source="openalex")
refs = lc.format_references([good, oa])
parsed = wlp._parse_references(refs.replace("## References", ""))
check("referenties (arXiv + OpenAlex) parseerbaar voor BibTeX", len(parsed) == 2 and
      parsed[1]["arxiv"] == "https://doi.org/10.1109/cvpr.2016.90", (refs, parsed))

# subonderwerptitel met ":" (evaluatierun 3, 30 okt 2026): opslaan en terugvinden moet werken
with tempfile.TemporaryDirectory() as d:
    title = "Performance Comparison: Learned Indexes vs. B-Trees"
    ls.save_results(title, [{"title": "p", "relevant": True}], folder=d)
    try:
        found = gc.find_subsection_file(d, title)
    except FileNotFoundError:
        found = None
    check("subonderwerp met ':' opgeslagen en teruggevonden", found is not None and ":" not in os.path.basename(found), found)

print("\nALLES OK" if not fails else f"\n{len(fails)} MISLUKT: {fails}")
sys.exit(1 if fails else 0)
