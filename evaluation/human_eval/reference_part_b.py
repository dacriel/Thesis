"""Reference answers for part B of the rating form (B1-B7) and known problems (B8), with evidence.

The rules are in REFERENCE_RULES.md. Every piece of evidence is a literal quote: the script stops if a quote is not in
the thesis text, and looks up its page in the reading version. No API calls.

    venv/Scripts/python.exe evaluation/human_eval/reference_part_b.py
"""
import glob
import json
import os
import re
from collections import Counter

from pypdf import PdfReader

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
RUNS = {
    "1": ("Bloom filters and HyperLogLog", "Accuracy-memory*_20261029_144546"),
    "2": ("TSP metaheuristics", "Simulated_annealing*_20261029_194953"),
    "3": ("Learned indexes", "Learned_index*_20261030_065842"),
    "4": ("TCP congestion control", "TCP_congestion*_20261102_180640"),
    "6": ("Coverage-guided fuzzing", "Coverage-guided*_20261104_213125"),
    "8": ("NAS for microcontrollers", "neural_architecture_design*_20261110_062357"),
}
QUESTIONS = {
    "B1": "data named for each experiment", "B2": "repetitions stated for each experiment",
    "B3": "test or decision rule named for each experiment", "B4": "explicit outcome for each experiment",
    "B5": "outcomes match the reported numbers", "B6": "main number of the abstract is in the results",
    "B7": "tables match the text",
}
YES, PARTLY, NO, CT = "yes", "partly", "no", "cannot tell"
B7_CHECK = "Every decimal number in the tables and the text of chapter 4 was also compared with the stored run output. "


def a(answer, quotes, note="", also=None):
    return {"answer": answer, "also_accepted": also or [], "note": note, "evidence": quotes}


REF = {
    "1": {
        "B1": a(YES, ["the dataset comprised a synthetic integer stream", "a synthetic dataset was employed to evaluate the memory-accuracy performance", "a synthetically generated uint64 integer stream"]),
        "B2": a(YES, ["eight independent trials were conducted with seed values ranging from 1 to 8", "leading to 8 repetitions per condition", "data generated from 8 paired seeds"]),
        "B3": a(YES, ["did not exceed 0.35", "several one-sample t-tests were conducted for each", "with significance determined by a Holm-adjusted p-value threshold of 0.05"]),
        "B4": a(YES, ["the judge rendered the hypothesis as partially confirmed", "The results of Experiment 2 partially confirmed this hypothesis", "The judge's verdict on the hypothesis was 'partially confirmed'"]),
        "B5": a(YES, ["failure to meet memory constraints universally", "could only be achieved for m=2048", "both methods exhibited identical error rates with a p-value of 1.0"],
                "In each experiment one half of the hypothesis holds and the other half does not."),
        "B6": a(YES, ["the ~1.5KB memory target was achieved only at m=1024", "memory target of ~1.5 KB achieved only for m=1024"]),
        "B7": a(YES, ["| 16384         | 1,202,015,904.0     | 7,033,664.10", "with a standard deviation of 7,033,664.10"], B7_CHECK),
    },
    "2": {
        "B1": a(YES, ["sourced from the TSPLIB berlin52 instance", "Traveling Salesman Problem (TSP) instance known as 'berlin52'", "the dataset utilized was the 'berlin52' instance"]),
        "B2": a(YES, ["8-second compute budget across 10 seeds", "consistently conducted over 10 shared seeds", "Each algorithm underwent 10 repetitions"],
                "For experiment 1 the number is only in the results chapter."),
        "B3": a(YES, ["two-sided paired t-tests to evaluate the performance of the genetic algorithm", "paired t-tests to compare the GA_tuned with SA and GA_tuned with ACO", "paired t-tests performed on the pairwise comparisons ACO_LS vs ACO"]),
        "B4": a(YES, ["This hypothesis was rejected following a fully faithful evaluation", "The hypothesis was confirmed. The comparative analysis", "The hypothesis was partially confirmed: while ACO"]),
        "B5": a(PARTLY, ["This non-significance in the adjusted p-values supports the hypothesis"],
                "Experiment 2 concludes that two methods are comparable because a test is not significant, with ten seeds and an unadjusted p of 0.0618 against ACO. A test that finds no difference does not show that there is none, and the text does not say this. The outcomes of experiments 1 and 3 match their numbers.",
                [YES]),
        "B6": a(CT, ["GA showed inferior performance, with statistically longer tour lengths"],
                "The abstract contains no number. A rater who uses the extended abstract finds the same numbers in chapter 4, so 'yes' is also accepted.", [YES]),
        "B7": a(YES, ["| ACO              | 7634.6        | 85.55        | +146.7", "yielding a mean difference of +146.7"],
                B7_CHECK + "The table of experiment 1 gives the differences as condition minus GA and the text as GA minus condition, so only the sign differs."),
    },
    "3": {
        "B1": a(YES, ["derived from synthetic key distributions generated using NumPy", "identified as \"synthetisch: numpy-gegenereerde sleutelverdelingen", "synthetic key datasets that were generated using NumPy for three distinct base distributions"]),
        "B2": a(YES, ["each condition was subjected to 12 distinct iterations", "each condition underwent 12 separate runs", "repeated over 12 independent iterations"]),
        "B3": a(YES, ["one-sided paired t-tests with the alternative hypothesis that the performance of the learned index was greater", "paired one-sided t-tests, focusing on two hypothesis families", "both one-sided and two-sided paired t-tests"]),
        "B4": a(YES, ["The judge rejected the hypothesis because the results did not achieve the required 9.8x threshold", "This hypothesis was confirmed. The experiment demonstrated that the C++ pybind11", "This hypothesis was partially confirmed. While the learned index"]),
        "B5": a(YES, ["evidenced by a p-value of 1.0", "surpassed the 9.8x threshold, achieving significance with a p-value of 0.0", "learned_cv_across_condition_means = 0.2001"]),
        "B6": a(YES, ["achieving a mean speedup of 36.3763x with a C++ implementation", "averaging 36.3763x overall"]),
        "B7": a(YES, ["| Normal 1M       | 43.4901      | 2.2754", "to 43.4901x in the Normal 1M condition"], B7_CHECK),
    },
    "4": {
        "B1": a(YES, ["generated using the ns-3 discrete-event network simulator", "This dataset was a synthetic discrete-event network simulation", "This dataset was produced within a controlled simulation framework"]),
        "B2": a(YES, ["Each combination was executed with 10 different random seeds", "was repeated across 8 different seeds", "a seed set of eight values"]),
        "B3": a(YES, ["The statistical analysis employed paired t-tests", "Each comparison was drawn from paired t-test analyses using matched seeds", "each metric underwent an initial one-way ANOVA"]),
        "B4": a(YES, ["the hypothesis's verdict was inconclusive due to a failed stability check", "The judge's verdict was that the hypothesis was partially confirmed", "The judge's verdict concluded that this hypothesis was partially confirmed"]),
        "B5": a(YES, ["both falling short of the 0.8 threshold required for validity", "the execution deviated from the intended Mininet/kernel setup to a proxy-simulation approach", "fairness was not achieved across all metrics due to significantly higher latency in BBR"],
                "The numbers of experiment 2 support the whole hypothesis. The text explains that the outcome is only partial because the experiment deviated from its design."),
        "B6": a(CT, ["indicated BBR's superior throughput but was inconclusive due to failed stability checks"],
                "The abstract contains no number. A rater who uses the extended abstract finds the same numbers in chapter 4, so 'yes' is also accepted.", [YES]),
        "B7": a(YES, ["| Low, 0% loss, BBR   | 10.0116                | 230.0784", "reaching 230.0784 ms", "BBR's latency was measured at 536.446 ms"],
                B7_CHECK + "The 536 ms in experiments 2 and 3 is a mean over three network conditions, while the only row without loss in the table is the low condition with 230 ms. Experiment 3 does not say this, so a reader can see it as a mismatch and 'partly' is also accepted.", [PARTLY]),
    },
    "6": {
        "B1": a(YES, ["sourced from the Hugging Face dataset titled \"nuprl-staging/humaneval-py-mutants\"", "Experiment 2 utilized the dataset `echt: nuprl-staging/humaneval-py-mutants", "In Experiment 3, the dataset used was identified as \"echt: nuprl-staging/humaneval-py-mutants"]),
        "B2": a(YES, ["tested across 10 repetitions to ensure statistical validity", "Each function underwent 10 independent repeats", "running 10 repeats per function being assessed"]),
        "B3": a(YES, ["evaluated the primary outcome across 320 paired observations at a significance level", "A paired t-test was conducted at the observation level", "a trend analysis was conducted by regressing the uplift"]),
        "B4": a(YES, ["compared to random input generation on a standardized dataset was confirmed", "The judge delivered a partially confirmed verdict", "this hypothesis was rejected based on the results of the experiment"],
                "The method chapter calls experiment 2 both inconclusive and partially confirmed. The results chapter gives one outcome."),
        "B5": a(YES, ["Both p-values were below alpha = 0.05", "with a p-value of 0.1255 at the observation level", "The linear trend slope was negative (-0.0726)"]),
        "B6": a(YES, ["an average detection rate of 4.1813 faults per run compared to 3.6594 for random generation", "the average number of detected faults per run was 4.1813"]),
        "B7": a(YES, ["| Medium - Pynguin    | 0.9740         | 0.0769", "recording a kill-rate of 0.9740 (standard deviation 0.0769)"], B7_CHECK),
    },
    "8": {
        "B1": a(YES, ["consisted of images from COCO val2017, supplemented with instances_val2017 annotations", "Experiment 2 utilized the COCO val2017 images", "the dataset employed consisted of the COCO val2017 images"]),
        "B2": a(YES, ["A paired evaluation design was utilized across 10 seeds", "each experimental condition was assessed across 10 independent runs", "Each arm was evaluated using ten distinct random seeds"]),
        "B3": a(YES, ["This resulted in a corrected significance threshold of 0.025", "a Bonferroni correction was applied. Given the total of six pairwise comparisons", "the evaluation employed paired t-tests (ttest_rel) for each primary metric"]),
        "B4": a(YES, ["The final assessment rejected this hypothesis", "This hypothesis was partially confirmed. The results demonstrated a monotonic increase", "this hypothesis was partially supported"]),
        "B5": a(YES, ["a decline from the baseline accuracy of 0.7192", "not all accuracy differences were statistically significant", "the hypothesis received support only for the measured proxies"]),
        "B6": a(YES, ["results indicated a 38.77% reduction in parameters", "achieved a notable 38.77% reduction in the number of non-zero parameters"]),
        "B7": a(YES, ["| Pruned     | 0.5725             | 0.0530           | -14.67", "representing a reduction of 14.67 percentage points", "a stratified subset of 800 images was extracted"],
                B7_CHECK + "The overview table gives 5,000 images for experiment 1, while the method chapter says that only 800 were used. The text of chapter 4 does not repeat either number, so by the rule this is not a contradiction. A reader can see it as one and 'partly' is also accepted.", [PARTLY]),
    },
}

KNOWN = {
    "1": [("Experiment 3 compares different settings: the combined version gets a target of 0.005 per filter and the standalone version 0.01, so the lower false positive rate follows from the setting.", "resulting in a `per_filter_fp_target` of 0.005"),
          ("The table of experiment 3 gives the Bloom filter alone a cardinality error, which it cannot have. The run output only has this value for the two versions with HyperLogLog.", "| ABF-standalone    | 0.02019               | 0.0064130933333")],
    "2": [("All experiments use one instance with 52 cities.", "Only the berlin52 TSP instance was analyzed"),
          ("Experiment 2 takes a test without a significant result as proof that the methods are comparable.", "This non-significance in the adjusted p-values supports the hypothesis")],
    "3": [("Experiments 2 and 3 compare a learned index in C++ with a B-tree in Python, so a part of the speedup comes from the language.", "The comparison was between a C++ learned index and a Python B-tree")],
    "4": [("The simulator of experiments 2 and 3 multiplies the send rate by a fixed factor per algorithm, so the order of the algorithms is built in.", "efficiency factors of 0.60 for Reno and 0.74 for CUBIC"),
          ("BBR gets a throughput of 10.0116 Mbps on a link of 10 Mbps.", "achieving a mean throughput of 10.0116 Mbps"),
          ("The planned real network stack was replaced by this simulator, and experiment 1 failed its own stability check.", "a failed sanity check on 'tail throughput stability.'")],
    "6": [("Experiment 3 uses 10 of the 140 functions, and its trend rests on three points.", "Only 10 out of the 140 prepared functions underwent benchmarking"),
          ("The time limit per call differs between the experiments.", "whereas Experiment 3 had a reduced timeout of 0.02 seconds"),
          ("Experiment 2 uses a replacement for Pynguin instead of the real tool.", "employed a per-call Pynguin-based coverage-guided generator in place of a full Pynguin testsuite")],
    "8": [("Two of the three models of experiment 2 (0.55 and 0.57) and both models of experiment 3 (0.57 and 0.58) are hardly better than always choosing the majority class (0.504).", "The mean test accuracies observed for each condition were 0.5517, 0.5704, and 0.6759"),
          ("The size measure of experiment 2 gives 13 to 28 MB for pruned models, while the unpruned model of experiment 1 is 8.72 MB.", "remained unchanged at 8.7218 MB for both conditions"),
          ("Latency, memory and energy were not measured on a microcontroller.", "direct assessments of RAM and energy consumption on actual microcontrollers were not performed")],
}
ORDER = [NO, PARTLY, YES, CT]


def norm(s):
    s = s.translate(str.maketrans({"’": "'", "‘": "'", "“": '"', "”": '"', "–": "-", "—": "-", "−": "-"}))
    return re.sub(r"[^0-9a-z.%]+", "", s.lower())


def main():
    out, md = {}, ["# Reference answers for part B", "",
                   "Made by `reference_part_b.py` with the rules in `REFERENCE_RULES.md`. The answers were chosen by an LLM "
                   "(Claude) that already knew the answers of the LLM grader. They have not been checked by a human yet. "
                   "Pages refer to the reading version (PDF page).", ""]
    for run, (topic, pattern) in RUNS.items():
        folder = glob.glob(os.path.join(ROOT, "outputs", "final", pattern))
        assert len(folder) == 1, (run, folder)
        with open(os.path.join(folder[0], "thesis.md"), encoding="utf-8") as f:
            text = f.read().split("\n# Appendices")[0].replace("’", "'")
        pages = [norm(p.extract_text()) for p in PdfReader(os.path.join(folder[0], "thesis_leesversie.pdf")).pages]

        def locate(q):
            q2 = q.replace("’", "'")
            assert q2 in text, f"run {run}: quote not in thesis.md: {q}"
            line = text[:text.index(q2)].count("\n") + 1
            hits = [i + 1 for i, p in enumerate(pages) if norm(q) in p]
            if not hits:  # quote runs over a page break
                hits = [i + 1 for i in range(len(pages) - 1) if norm(q) in pages[i] + pages[i + 1]]
            return {"quote": q, "line": line, "page": hits[-1] if hits else None}

        out[run] = {"topic": topic, "answers": {}, "known_problems": []}
        md += [f"## Run {run}: {topic}", "", "| # | Question | Answer | Also accepted | Evidence |", "|---|---|---|---|---|"]
        for q, desc in QUESTIONS.items():
            e = dict(REF[run][q])
            e["evidence"] = [locate(x) for x in e["evidence"]]
            out[run]["answers"][q] = e
            ev = "<br>".join(f"p. {x['page']}: \"{x['quote'].replace('|', '/')}\"" for x in e["evidence"])
            md.append(f"| {q} | {desc} | **{e['answer']}** | {', '.join(e['also_accepted']) or '-'} | {ev}{'<br>' + e['note'] if e['note'] else ''} |")
        md += ["", "Known problems (B8):", ""]
        for p, quote in KNOWN[run]:
            loc = locate(quote)
            out[run]["known_problems"].append({"problem": p, "evidence": loc})
            md.append(f"- {p} (p. {loc['page']})")
        md.append("")

    with open(os.path.join(HERE, "output", "grader_reading_versions.json"), encoding="utf-8") as f:
        grader = json.load(f)["runs"]
    strict = lenient = n = cs = cl = cn = 0
    print("grader (majority, lowest in a tie) against the reference")
    for run in RUNS:
        row = []
        for q in QUESTIONS:
            r = out[run]["answers"][q]
            ans = [g[q]["answer"] for g in grader[run]["part_b"]]
            c = Counter(ans)
            maj = min((x for x in c if c[x] == max(c.values())), key=ORDER.index)
            ok, ok2 = maj == r["answer"], maj in [r["answer"], *r["also_accepted"]]
            n, strict, lenient = n + 1, strict + ok, lenient + ok2
            cn += len(ans)
            cs += sum(x == r["answer"] for x in ans)
            cl += sum(x in [r["answer"], *r["also_accepted"]] for x in ans)
            row.append(f"{q} {maj}{'' if ok else ' (accepted)' if ok2 else ' WRONG, ref ' + r['answer']}")
        print(f"run {run}: " + "; ".join(row))
    print(f"majority: {strict}/{n} equal to the reference, {lenient}/{n} with also accepted")
    print(f"single calls: {cs}/{cn} equal to the reference, {cl}/{cn} with also accepted")
    always = [(out[r]["answers"][q]["answer"], out[r]["answers"][q]["also_accepted"]) for r in RUNS for q in QUESTIONS]
    print(f"always answering yes: {sum(x == YES for x, _ in always)}/{n} equal to the reference, "
          f"{sum(YES in [x, *y] for x, y in always)}/{n} with also accepted")
    print("reference answers:", dict(Counter(e["answer"] for r in out.values() for e in r["answers"].values())))
    missing = [(r, q, x["quote"]) for r in out for q, e in out[r]["answers"].items() for x in e["evidence"] if not x["page"]]
    print("quotes without a page:", missing)
    with open(os.path.join(HERE, "output", "reference_part_b.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    with open(os.path.join(HERE, "output", "reference_part_b.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(md))


if __name__ == "__main__":
    main()
