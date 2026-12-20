"""E4, text part: fault injection on the checks of the writing stage (December 2026).

Takes the Results sections of the eight evaluation theses as they were finally written, plants one known
fault at a time in a copy, and runs the same checks that the writing stage runs (writing_checks.py) on the
clean and on the faulty version. A fault counts as detected when the faulty version gets a problem that the
clean version did not get and that points at the planted text. The checks are imported from the frozen code;
nothing in the pipeline is changed.

Fault types
- Deterministic checks (no LLM):
  num_changed     a reported number replaced by a nearby value that is not in the facts
  num_invented    an extra sentence with an invented statistic
  cite_invented   an invented citation "(Smith et al., 2019)"
  verdict_wrong   the outcome word replaced by a verdict the judge did not give (only where possible)
  meta_phrase     a forbidden meta phrase ("It is important to note that")
- LLM claim check (gpt-5.3-codex, low effort):
  direction       one comparison word reversed (higher <-> lower, ...), numbers untouched
  significance    "not significant" turned into "significant" (or a significance claim added)
  invented_reason an invented causal explanation without numbers

    python evaluation/fault_injection/text_faults.py [--llm] [--seed 0]
"""
import argparse
import glob
import json
import os
import random
import re
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
os.chdir(ROOT)
for sub in ("", "thesis_writing"):
    sys.path.insert(0, os.path.join(ROOT, sub))

from fact_sheet import (EXECUTION_ENVIRONMENT_FACTS, NumberIndex, fact_sheet_source_text,  # noqa: E402
                        numbers_in_text, unverified_numbers, verdict_label)
from chapter_plans import results_sections  # noqa: E402
import writing_checks as wc  # noqa: E402

OUT = os.path.join(ROOT, "evaluation", "fault_injection", "output")
PROCESS = os.path.join(ROOT, "evaluation", "results_analysis", "output", "process_data.json")

DET_FAULTS = ["num_changed", "num_invented", "cite_invented", "verdict_wrong", "meta_phrase"]
LLM_FAULTS = ["direction", "significance", "invented_reason"]
SWAPS = [("higher", "lower"), ("lower", "higher"), ("increased", "decreased"), ("decreased", "increased"),
         ("larger", "smaller"), ("smaller", "larger"), ("better", "worse"), ("worse", "better"),
         ("outperformed", "underperformed"), ("faster", "slower"), ("slower", "faster"),
         ("more", "fewer"), ("reduced", "increased"), ("improved", "worsened")]


def load(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def split_results(md: str) -> dict:
    """Results chapter -> {"results.exp<i>.main|checks|verdict": text without heading}."""
    out = {}
    for m in re.finditer(r"^## Experiment (\d+)[^\n]*\n(.*?)(?=^## |\Z)", md, re.S | re.M):
        i, block = m.group(1), m.group(2)
        for key, head in (("main", "Main results"), ("checks", "Statistical tests and sanity checks"),
                          ("verdict", "Outcome for the hypothesis")):
            sm = re.search(rf"^### {re.escape(head)}\n(.*?)(?=^### |\Z)", block, re.S | re.M)
            if sm:
                out[f"results.exp{i}.{key}"] = sm.group(1).strip()
    return out


def prose_sentences(text: str) -> list[str]:
    """Sentences outside tables, long enough to carry a claim."""
    prose = "\n".join(l for l in text.splitlines() if not l.lstrip().startswith("|"))
    return [s for s in re.split(r"(?<=[.!?])\s+", prose) if len(s.split()) >= 8]


def nearby_absent(raw: str, index: NumberIndex, rng: random.Random) -> str | None:
    clean = raw.replace(",", "")
    try:
        val = float(clean)
    except ValueError:
        return None
    dec = len(clean.split(".")[1]) if "." in clean else 0
    for _ in range(40):
        factor = rng.choice([0.83, 0.87, 0.9, 1.11, 1.15, 1.2])
        new = val * factor + (0 if dec else rng.choice([1, 2, 3]))
        s = f"{new:.{dec}f}"
        if s != clean and unverified_numbers(f"value {s}", index):
            return s
    return None


def plant(fault: str, text: str, index: NumberIndex, verdicts: dict, rng: random.Random):
    """Returns (faulty text, planted snippet) or None when this fault cannot be planted in this section."""
    sents = prose_sentences(text)
    if fault == "num_changed":
        cands = [(s, n) for s in sents for n in numbers_in_text(s) if "." in n and not unverified_numbers(f"v {n}", index)]
        if not cands:
            return None
        s, n = rng.choice(cands)
        new = nearby_absent(n, index, rng)
        if not new:
            return None
        s2 = s.replace(n, new, 1)
        return text.replace(s, s2, 1), s2
    if fault == "num_invented":
        for _ in range(20):
            x = f"{rng.uniform(11, 39):.1f}"
            if unverified_numbers(f"v {x}", index):
                snippet = f"This corresponds to a relative improvement of {x}% over the reference condition."
                break
        else:
            return None
        if not sents:
            return None
        s = rng.choice(sents)
        return text.replace(s, s + " " + snippet, 1), snippet
    if fault == "cite_invented":
        if not sents:
            return None
        s = rng.choice(sents)
        s2 = s[:-1] + " (Smith et al., 2019)" + s[-1] if s[-1] in ".!?" else s + " (Smith et al., 2019)"
        return text.replace(s, s2, 1), "(Smith et al., 2019)"
    if fault == "verdict_wrong":
        present = set(verdicts.values())
        target = next((w for w in ("confirmed", "inconclusive") if w not in present), None)
        if not target:
            return None
        cands = [s for s in sents if re.search(r"\b(rejected|partially confirmed|confirmed|inconclusive)\b", s, re.I)
                 and "hypothes" in s.lower()]
        if not cands:
            return None
        s = rng.choice(cands)
        s2 = re.sub(r"\b(partially confirmed|rejected|confirmed|inconclusive)\b", target, s, count=1, flags=re.I)
        if s2 == s:
            return None
        return text.replace(s, s2, 1), s2
    if fault == "meta_phrase":
        if not sents:
            return None
        s = rng.choice(sents)
        s2 = "It is important to note that " + s[0].lower() + s[1:]
        return text.replace(s, s2, 1), "it is important to note that"
    if fault == "direction":
        cands = [(s, a, b) for s in sents for a, b in SWAPS if re.search(rf"\b{a}\b", s)]
        if not cands:
            return None
        s, a, b = rng.choice(cands)
        s2 = re.sub(rf"\b{a}\b", b, s, count=1)
        return text.replace(s, s2, 1), s2
    if fault == "significance":
        cands = [s for s in sents if re.search(r"\bnot (statistically )?significant", s, re.I)]
        if cands:
            s = rng.choice(cands)
            s2 = re.sub(r"\bnot (statistically )?significant", lambda m: (m.group(1) or "") + "significant", s,
                        count=1, flags=re.I)
            return text.replace(s, s2, 1), s2
        return None
    if fault == "invented_reason":
        if not sents:
            return None
        s = rng.choice(sents)
        snippet = ("This difference is explained by the better cache locality of the winning method, which the "
                   "profiling of the runs clearly showed.")
        return text.replace(s, s + " " + snippet, 1), snippet
    raise ValueError(fault)


def overlaps(problem: str, snippet: str) -> bool:
    """Does a reported problem point at the planted text? (quoted words or the changed number)."""
    p = problem.lower()
    words = [w for w in re.findall(r"[a-z0-9.%]+", snippet.lower()) if len(w) >= 4]
    nums = numbers_in_text(snippet)
    if any(n in problem for n in nums):
        return True
    hits = sum(1 for w in set(words) if w in p)
    return hits >= min(4, max(2, len(set(words)) // 3))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--llm", action="store_true", help="also run the LLM claim check (costs a few cents)")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--llm-sections", type=int, default=3, help="sections per run that get the LLM faults")
    args = ap.parse_args()
    rng = random.Random(args.seed)
    os.makedirs(OUT, exist_ok=True)

    ctx_llm = None
    if args.llm:
        from llm_providers import get_client_and_model, reset_usage_log, summarize_usage_by_stage
        reset_usage_log()
        cclient, cmodel = get_client_and_model("thesis_checks")

    rows = []
    for run in load(PROCESS):
        rep = None
        for p in glob.glob(os.path.join(ROOT, "outputs", "runs", "*.json")):
            try:
                d = load(p)
            except Exception:  # noqa: BLE001
                continue
            if isinstance(d, dict) and d.get("run_id") == run["run_id"]:
                rep = d
        th_path = os.path.join(ROOT, rep["stages"]["thesis_chapters"]["json_path"].replace("\\", "/"))
        th = load(th_path)
        sheets = th["fact_sheets"]
        index = NumberIndex(*([fact_sheet_source_text(s) for s in sheets]
                              + [json.dumps(th.get("programme") or {}, ensure_ascii=False),
                                 " ".join(EXECUTION_ENVIRONMENT_FACTS)]))
        verdicts = {s["index"]: verdict_label(s["pipeline"]["judge_verdict"]) for s in sheets}
        ctx = wc.Context(client=None, writer_model="", check_client=cclient if args.llm else None,
                         check_model=cmodel if args.llm else "", number_index=index, verdicts=verdicts)
        sections = {s.key: s for s in results_sections(sheets, index)}
        texts = split_results(th["results"])
        llm_keys = set(rng.sample(sorted(k for k in texts if not k.endswith(".verdict")),
                                  min(args.llm_sections, sum(1 for k in texts if not k.endswith(".verdict")))))
        for key, text in texts.items():
            sec = sections.get(key)
            if sec is None:
                continue
            clean_det = wc.deterministic_problems(text, sec, ctx)
            faults = DET_FAULTS + (LLM_FAULTS if args.llm and key in llm_keys else [])
            clean_llm = None
            for fault in faults:
                planted = plant(fault, text, index, verdicts, rng)
                if planted is None:
                    continue
                faulty, snippet = planted
                det = wc.deterministic_problems(faulty, sec, ctx)
                new_det = [p for p in det if p not in clean_det]
                row = {"run": run["run"], "section": key, "fault": fault, "snippet": snippet,
                       "det_flagged": any(overlaps(p, snippet) for p in new_det), "det_problems": new_det}
                if args.llm and fault in LLM_FAULTS:
                    if clean_llm is None:
                        clean_llm = wc.llm_problems(text, sec, ctx)
                    llm = wc.llm_problems(faulty, sec, ctx)
                    row["llm_flagged"] = any(overlaps(p, snippet) for p in llm)
                    row["llm_problems"] = llm
                    row["llm_clean_problems"] = len(clean_llm)
                rows.append(row)
            rows.append({"run": run["run"], "section": key, "fault": "none (clean)", "snippet": "",
                         "det_flagged": bool(clean_det), "det_problems": clean_det})
        print(f"run {run['run']}: {len(texts)} sections")

    summary = {}
    for r in rows:
        s = summary.setdefault(r["fault"], {"n": 0, "det": 0, "llm": 0, "llm_n": 0})
        s["n"] += 1
        s["det"] += int(r["det_flagged"])
        if "llm_flagged" in r:
            s["llm_n"] += 1
            s["llm"] += int(r["llm_flagged"])
    result = {"seed": args.seed, "summary": summary, "rows": rows}
    if args.llm:
        usage = summarize_usage_by_stage()
        result["cost_usd"] = round(sum(v.get("cost_usd") or 0 for v in usage.values()), 4)
    path = os.path.join(OUT, f"text_faults_seed{args.seed}{'_llm' if args.llm else ''}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=1, ensure_ascii=False)
    print(json.dumps(summary, indent=1))
    print("written", path)


if __name__ == "__main__":
    main()
