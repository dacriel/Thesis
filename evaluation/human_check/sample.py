"""Blind human check of the LLM labels, part 1: draw the sample (seeded, nothing is chosen by hand).

Experiments (E2): 20 of the 50 rounds, with the same share of accepted and rejected rounds as in the full set
(6 of 15 accepted, 14 of 35 rejected). The five rounds that were cut off by external causes are left out, as in E2.
Claims (E1): 30 of the 186 labelled claims: all claims the LLM labelled as not supported, plus random others.
score_human_check.py weights the two groups back to the full set.

Writes _key.json (do NOT open before labelling) and data.json (blind content for the labelling page).
"""
import csv
import glob
import json
import os
import random
import re
import sys
import time
import urllib.request
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.dirname(HERE))
from run_data import load_json, successful_code, successful_stdout  # noqa: E402

SEED = 2026
EXTERNAL = {5, 22, 35, 48, 49}          # eval_llm numbering, see eval_llm/SUMMARY.md
N_ACCEPTED, N_REJECTED, N_CLAIMS = 6, 14, 30
# Claims whose citation was not matched to the evidence table, while the sentence itself names the paper.
NAMED_PAPERS = {"TabNet: Attentive Interpretable Tabular Learning": "https://arxiv.org/abs/1908.07442"}
GATE = os.path.join(ROOT, "evaluation", "gate_agreement", "output", "eval_llm")
CLAIMS = os.path.join(ROOT, "evaluation", "grounding_audit", "output")


def draw_units() -> list[dict]:
    units = [u for u in load_json(os.path.join(GATE, "_key.json"))["units"] if u["unit"] not in EXTERNAL]
    units.sort(key=lambda u: u["exec_path"])
    rng = random.Random(SEED)
    picked = (rng.sample([u for u in units if u["gate_accepts"]], N_ACCEPTED)
              + rng.sample([u for u in units if not u["gate_accepts"]], N_REJECTED))
    rng.shuffle(picked)
    with open(os.path.join(GATE, "labels.csv"), encoding="utf-8-sig") as f:
        llm = {int(r["unit"]): r for r in csv.DictReader(f, delimiter=";")}
    return [{**u, "id": f"E{i:02d}", "llm_valid": llm[u["unit"]]["valid"], "llm_flaw": llm[u["unit"]]["flaw"]}
            for i, u in enumerate(picked, 1)]


def draw_claims() -> tuple[list[dict], dict]:
    rows = []
    for path in sorted(glob.glob(os.path.join(CLAIMS, "*_claims_llm.csv"))):
        if os.path.basename(path).startswith("naive"):
            continue
        with open(path, encoding="utf-8-sig") as f:
            rows += [{**r, "file": os.path.basename(path)} for r in csv.DictReader(f, delimiter=";")]
    rows = [r for r in rows if r["label"]]
    bad = [r for r in rows if r["label"] == "not_supported"]
    rest = [r for r in rows if r["label"] != "not_supported"]
    rng = random.Random(SEED + 1)
    picked = bad + rng.sample(rest, N_CLAIMS - len(bad))
    rng.shuffle(picked)
    return ([{**r, "id": f"C{i:02d}", "llm_label": r["label"], "row_id": r["id"]} for i, r in enumerate(picked, 1)],
            {"not_supported": len(bad), "other": len(rest)})


def arxiv_abstracts(links: list[str]) -> dict[str, str]:
    ids = {}
    for link in links:
        m = re.search(r"arxiv\.org/(?:abs|pdf)/([0-9]{4}\.[0-9]{4,5}|[a-z\-]+(?:\.[A-Z]{2})?/[0-9]{7})", link or "")
        if m:
            ids[m.group(1)] = link
    out, todo = {}, list(ids)
    ns = {"a": "http://www.w3.org/2005/Atom"}
    for i in range(0, len(todo), 25):
        url = "https://export.arxiv.org/api/query?max_results=25&id_list=" + ",".join(todo[i:i + 25])
        with urllib.request.urlopen(url, timeout=60) as r:
            root = ET.fromstring(r.read())
        for e in root.findall("a:entry", ns):
            aid = e.findtext("a:id", "", ns).split("/abs/")[-1]
            aid = re.sub(r"v\d+$", "", aid)
            if aid in ids:
                out[ids[aid]] = re.sub(r"\s+", " ", e.findtext("a:summary", "", ns)).strip()
        time.sleep(3)
    return out


def openalex_abstract(link: str) -> str:
    """Abstract from OpenAlex, for papers that are not on arXiv ('' if OpenAlex has none)."""
    work = link.split("openalex.org/")[-1] if "openalex.org/" in link else "doi:" + link.split("doi.org/")[-1]
    try:
        with urllib.request.urlopen("https://api.openalex.org/works/" + work, timeout=60) as r:
            index = json.loads(r.read()).get("abstract_inverted_index") or {}
    except OSError:
        return ""
    return " ".join(w for _, w in sorted((p, w) for w, ps in index.items() for p in ps))


def shorten(v, depth=0):
    """Shorten long lists, so that the page stays readable; say how many items were left out."""
    if isinstance(v, float):
        return float(f"{v:.5g}")
    if isinstance(v, dict):
        items = list(v.items())
        out = {k: shorten(x, depth + 1) for k, x in items[:60]}
        if len(items) > 60:
            out["..."] = f"{len(items) - 60} more entries left out"
        return out
    if isinstance(v, list):
        keep = 12 if depth < 4 else 6
        if len(v) <= keep + 2:
            return [shorten(x, depth + 1) for x in v]
        note = f"... {len(v) - keep} of {len(v)} items left out"
        nums = [x for x in v if isinstance(x, (int, float)) and not isinstance(x, bool)]
        if len(nums) == len(v):
            note += f" (mean {sum(nums) / len(nums):.5g}, min {min(nums):.5g}, max {max(nums):.5g})"
        return [shorten(x, depth + 1) for x in v[:keep]] + [note]
    if isinstance(v, str) and len(v) > 1500:
        return v[:1500] + " ..."
    return v


if __name__ == "__main__":
    units, (claims, strata) = draw_units(), draw_claims()
    for c in claims:
        for title, link in NAMED_PAPERS.items():
            if not c["paper_link"] and title in c["sentence"]:
                c["paper_title"], c["paper_link"] = title, link
    abstracts = arxiv_abstracts([c["paper_link"] for c in claims])
    for c in claims:
        if c["paper_link"] and c["paper_link"] not in abstracts and "arxiv.org" not in c["paper_link"]:
            text = openalex_abstract(c["paper_link"])
            if text:
                abstracts[c["paper_link"]] = text
    data = {"experiments": [], "claims": []}
    for u in units:
        er = load_json(os.path.join(ROOT, u["exec_path"]))
        spec, out = er.get("spec") or {}, er.get("final_output") or {}
        data["experiments"].append({
            "id": u["id"], "topic": u["topic"], "hypothesis": spec.get("hypothesis"),
            "steps": [s if isinstance(s, str) else json.dumps(s, ensure_ascii=False) for s in spec.get("steps") or []],
            "ran": bool(er.get("success")), "error": str(er.get("final_error") or "")[:1200],
            "duration": er.get("duration_seconds"), "output": shorten(out),
            "raw_convergence": out.get("training_convergence"),
            "stdout": (successful_stdout(er) or "")[-4000:], "code": successful_code(er)})
    for c in claims:
        data["claims"].append({"id": c["id"], "sentence": c["sentence"], "citation": c["citation"],
                               "title": c["paper_title"], "link": c["paper_link"],
                               "abstract": abstracts.get(c["paper_link"], ""),
                               "extract_method": c["evidence_methodology"], "extract_results": c["evidence_results"]})
    with open(os.path.join(HERE, "data.json"), "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False)
    with open(os.path.join(HERE, "_key.json"), "w", encoding="utf-8") as f:
        json.dump({"seed": SEED, "experiments": units, "claim_strata": strata,
                   "claims": [{k: c[k] for k in ("id", "file", "row_id", "llm_label")} for c in claims]},
                  f, indent=1, ensure_ascii=False)
    print(len(units), "experiments,", len(claims), "claims,", len(abstracts), "abstracts; strata", strata)
    print("without abstract:", [(c["id"], c["paper_title"][:60], c["paper_link"]) for c in claims
                                if c["paper_link"] not in abstracts])
