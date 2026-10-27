"""Hoofdstukken als vaste sectieplannen (27 okt 2026).

Vroeger schreef één aanroep een volledig hoofdstuk voor alle experimenten samen; gpt-4o schrijft dan ~1000-
1500 woorden, wat ook de instructie zegt, dus kreeg elk experiment ~150 woorden Method. Nu heeft elk hoofdstuk
een vast skelet, krijgt elke sectie enkel haar eigen feiten en woordbudget, en gaat elke sectie door de
controles van writing_checks.py. De lengte volgt zo uit de structuur in plaats van uit een instructie."""
import json

from fact_sheet import EXECUTION_ENVIRONMENT_FACTS, NumberIndex, format_facts, verdict_label
from llm_text import llm_json, llm_text
from writing_checks import (Context, Section, citation_key, deterministic_problems, llm_problems,
                            write_checked_section, write_sections_parallel)

STYLE = """- Write in the past tense about what was done; refer to experiments as "Experiment 1", "Experiment 2", ...
- Hypothesis verdicts are exactly those of the judge: confirmed, rejected or inconclusive. A hypothesis that was
  rejected is never "inconclusive" and a rejection is a valid result, not a failure."""


# ---------------------------------------------------------
# Gedeelde stukjes feitenmateriaal
# ---------------------------------------------------------

def programme_overview(materials: dict, sheets: list[dict], with_results: bool) -> str:
    prog = materials.get("programme") or {}
    lines = [f"Topic: {materials['topic']}"]
    if prog:
        lines.append(f"Overarching research question: {prog.get('overarching_question')}")
        lines.append(f"Programme rationale: {prog.get('programme_rationale')}")
        planned = prog.get("hypotheses") or []
        lines.append(f"The programme planned {len(planned)} sub-hypotheses as an upper bound on the number of "
                     f"experiments:")
        lines += [f"  planned {i}: {h.get('hypothesis')}" for i, h in enumerate(planned, 1)]
    lines.append(f"{len(sheets)} experiment(s) were executed, one after another:")
    for s in sheets:
        p = s["pipeline"]
        line = f"  Experiment {s['index']} ({s['short_title']}; origin: {p['origin']}): {p['hypothesis']}"
        if with_results:
            line += f" -- verdict: {verdict_label(p['judge_verdict'])}"
        lines.append(line)
    for d in prog.get("director_decisions") or []:
        lines.append(f"Research-director decision after Experiment {d['after_experiment']}: {d['decision']} -- "
                     f"{d.get('rationale', '')}")
    return "\n".join(lines)


def results_digest(sheet: dict) -> str:
    p = sheet["pipeline"]
    out = [f"EXPERIMENT {sheet['index']}: {sheet['short_title']}",
           f"Hypothesis: {p['hypothesis']}",
           f"Verdict of the judge: {verdict_label(p['judge_verdict'])} -- {p.get('judge_verdict_explanation')}",
           f"Answer to the experiment's research question: {p.get('answer_to_research_question')}",
           f"Key findings: {p.get('key_findings')}"]
    data = sheet["facts"].get("data") or []
    if data:
        out.append("Data setup: " + " ".join(data[:4]))
    return "\n".join(out)


def _format_evidence(table: list[dict]) -> str:
    rows = []
    for e in table:
        nums = "; ".join(f"{k.get('metric')}: {k.get('value')} ({k.get('condition', '')})"
                         for k in (e.get("key_numbers") or [])[:6])
        rows.append(f"- {e['cite_as']} \"{e['title']}\" (peer reviewed: {str(e['peer_reviewed']).lower()})\n"
                    f"  methodology: {(e.get('methodology') or '')[:600]}\n"
                    f"  results: {(e.get('results') or '')[:700]}"
                    + (f"\n  key numbers: {nums}" if nums else "")
                    + (f"\n  limitations: {(e.get('limitations') or '')[:300]}" if e.get("limitations") else ""))
    return "\n".join(rows)


def reliable_evidence(table: list[dict] | None) -> list[dict]:
    return [e for e in (table or []) if e.get("reliable")]


def allowed_citation_keys(table: list[dict]) -> set:
    return {k for k in (citation_key(e["cite_as"]) for e in table) if k}


# ---------------------------------------------------------
# METHOD
# ---------------------------------------------------------

def method_sections(materials: dict, sheets: list[dict], index: NumberIndex) -> list[Section]:
    n = len(sheets)
    sections = [
        Section("method.design", "## Research design",
                "Explain the overall research design: the overarching question, that the programme planned "
                f"{len((materials.get('programme') or {}).get('hypotheses') or [])} sub-hypotheses as an upper bound, "
                "that the experiments ran sequentially, and why each later experiment was run (use the research-"
                "director decisions and their rationale). Then explain how the executed experiments together address "
                "the overarching question. Do NOT describe datasets, models or statistics (later sections do that) "
                "and do NOT report results beyond what is needed to explain why a follow-up experiment was chosen.",
                programme_overview(materials, sheets, with_results=True), 250, 450, number_index=index),
        Section("method.environment", "## Autonomous execution environment",
                "Describe how the experiments were implemented, executed and checked: the coding agent, the sandbox "
                "and its resources, the pinned software, the preinstalled datasets, the judge, quality rounds and the "
                "research director. This is shared by all experiments; do not describe any single experiment.",
                "\n".join(f"- {f}" for f in EXECUTION_ENVIRONMENT_FACTS), 200, 350, number_index=index),
    ]
    for s in sheets:
        i = s["index"]
        other = ("Other subsections of this experiment cover: hypothesis and motivation; data; model and training; "
                 "experimental conditions; evaluation and statistical analysis; execution and quality control. "
                 "Write only about the topic of THIS subsection.")
        sections += [
            Section(f"method.exp{i}.hypothesis", f"## Experiment {i}: {s['short_title']}\n\n### Hypothesis and motivation",
                    "State the hypothesis precisely and explain why this experiment was conducted (its origin in the "
                    "programme and, for a follow-up, the decision after the previous experiment and its rationale), "
                    "and the experiment's own research question. " + other,
                    format_facts(s, sections=[]) + "\n" + json.dumps(
                        {k: s["pipeline"].get(k) for k in ("research_question", "rationale", "experiment_type")},
                        ensure_ascii=False), 120, 260, number_index=index),
            Section(f"method.exp{i}.data", "### Data",
                    "Describe exactly which data was used (name and source as reported by the code), the size of each "
                    "subset and how it was drawn, the split, and the preprocessing. Mention the dataset justification "
                    "briefly. " + other,
                    format_facts(s, sections=["data"], include_pipeline=False)
                    + f"\nData actually used (reported by the code): {s['pipeline'].get('dataset_used')}"
                    + f"\nDataset justification from the design: {s['pipeline'].get('dataset_justification')}",
                    120, 260, number_index=index),
            Section(f"method.exp{i}.model", "### Model and training procedure",
                    "Describe the network architecture and the full training procedure with all concrete settings. "
                    + other, format_facts(s, sections=["model_training"], include_pipeline=False),
                    150, 300, number_index=index),
            Section(f"method.exp{i}.conditions", "### Experimental conditions",
                    "Describe every experimental condition with its exact parameters, and any hyperparameter search "
                    "(method, budget, search space, objective). " + other,
                    format_facts(s, sections=["conditions"], include_pipeline=False), 150, 320, number_index=index),
            Section(f"method.exp{i}.evaluation", "### Evaluation and statistical analysis",
                    "Describe the metric(s), the number of repetitions/seeds and the pairing, the statistical tests, "
                    "the multiple-comparison correction and significance level, effect sizes, and every sanity check "
                    "with its threshold. Do NOT report the outcomes (that is the Results chapter). " + other,
                    format_facts(s, sections=["evaluation"], include_pipeline=False), 150, 320, number_index=index),
            Section(f"method.exp{i}.execution", "### Execution and quality control",
                    "Report how the experiment was executed: the number of execution attempts, the quality rounds and "
                    "why they were needed (fidelity to the specification), the final fidelity assessment, and every "
                    "deviation from the specification. If an earlier quality round reported a different result, state "
                    "that openly and say which round is reported in this thesis and why. Do not report the final "
                    "results themselves. " + other,
                    format_facts(s, sections=["deviations"], include_pipeline=True), 100, 250, number_index=index),
        ]
    return sections


# ---------------------------------------------------------
# RESULTS
# ---------------------------------------------------------

def results_sections(sheets: list[dict], index: NumberIndex) -> list[Section]:
    sections = []
    for s in sheets:
        i = s["index"]
        facts = format_facts(s, sections=["conditions", "evaluation", "results"], include_pipeline=True)
        sections += [
            Section(f"results.exp{i}.main", f"## Experiment {i}: {s['short_title']}\n\n### Main results",
                    "Report the main outcome per condition in a Markdown table (one row per condition; columns such as "
                    "mean, standard deviation, difference to the reference, p-value, adjusted p-value, effect size -- "
                    "only columns for which the facts give values), followed by a paragraph that walks through the "
                    "table. Report only; no interpretation of why. Do not discuss sanity checks (next subsection).",
                    facts, 150, 380, require_table=True, number_index=index),
            Section(f"results.exp{i}.checks", "### Statistical tests and sanity checks",
                    "Report the test statistics and corrected p-values that are not already obvious from the table, the "
                    "outcome of every sanity check, and further reported observations (e.g. best hyperparameters found, "
                    "training behaviour). Report only; no interpretation.",
                    facts, 100, 300, number_index=index),
            Section(f"results.exp{i}.verdict", "### Outcome for the hypothesis",
                    "State the hypothesis of this experiment and the judge's verdict on it, with the concrete reason "
                    "(which results and which threshold). 2-4 sentences.",
                    format_facts(s, sections=["results"], include_pipeline=True), 50, 150, number_index=index),
        ]
    if len(sheets) > 1:
        sections.append(Section(
            "results.overview", "## Overview across experiments",
            "Give a table with one row per experiment (hypothesis in a few words, data setup, main outcome, verdict) "
            "and a short factual paragraph. Compare numbers between experiments ONLY when their setups (data subset "
            "size, model, training budget) are the same according to the facts; if they differ, say explicitly that "
            "the absolute numbers are not comparable. No interpretation of why.",
            "\n\n".join(results_digest(s) for s in sheets), 120, 300, require_table=True, number_index=index))
    return sections


# ---------------------------------------------------------
# DISCUSSION (met twee voorbereidende stappen)
# ---------------------------------------------------------

EXPLANATIONS_PROMPT = """You are a careful machine-learning researcher. For the experiments below, list the most
plausible EXPLANATIONS for the observed results, grounded in the concrete setup (data size, model capacity,
training budget, augmentation strength, statistical power, ...). Only use explanations that the facts make
plausible; say for each which facts support it and how a follow-up experiment could test it. Include at least
one explanation that concerns the training setup itself (e.g. number of epochs, early stopping, model size) if
the facts give it. Answer ONLY with JSON:
{"explanations": [{"experiments": [1, 2], "explanation": "...", "supporting_facts": ["..."], "how_to_test": "..."}]}"""

LITERATURE_LINKS_PROMPT = """You relate the results of an experimental study to the literature in an EVIDENCE TABLE.
Make a link ONLY when a paper's reported methodology/results/key numbers really bear on one of our findings:
- "consistent": the paper reports a comparable effect (or absence of an effect) under comparable conditions;
- "contrasting": the paper reports a different outcome -- then also give the most likely reason from the
  differences in setup (dataset, model, pretraining, data size, augmentation type);
- "context": the paper explains a mechanism or setting that helps interpret our finding.
Never claim a paper says something that is not in its row of the evidence table. Use the paper's cite_as
exactly. 3-8 links; fewer is better than weak links. Answer ONLY with JSON:
{"links": [{"cite_as": "(Name et al., 2025)", "relation": "consistent|contrasting|context",
  "paper_finding": "...", "our_finding": "Experiment N: ...", "setup_difference": "..."}]}"""


def discussion_preparation(materials: dict, sheets: list[dict], evidence: list[dict], ctx: Context) -> dict:
    facts = "\n\n".join(format_facts(s) for s in sheets)
    print("  Discussion voorbereiden: verklaringen voor de resultaten...")
    explanations = llm_json(ctx.client, ctx.writer_model, EXPLANATIONS_PROMPT, facts, max_tokens=3000).get("explanations") or []
    links, dropped = [], []
    if evidence:
        print("  Discussion voorbereiden: koppelingen met de literatuur...")
        user = ("OUR FINDINGS:\n" + "\n\n".join(results_digest(s) for s in sheets)
                + "\n\nEVIDENCE TABLE:\n" + _format_evidence(evidence))
        raw = llm_json(ctx.client, ctx.writer_model, LITERATURE_LINKS_PROMPT, user, max_tokens=3000).get("links") or []
        allowed = {citation_key(e["cite_as"]): e for e in evidence}
        for link in raw:
            key = citation_key(str(link.get("cite_as", "")))
            (links if key in allowed else dropped).append(link)
    return {"explanations": explanations, "literature_links": links, "dropped_links": dropped}


def discussion_sections(materials: dict, sheets: list[dict], prep: dict, evidence: list[dict],
                        index: NumberIndex) -> list[Section]:
    digest = "\n\n".join(results_digest(s) for s in sheets)
    expl = json.dumps(prep["explanations"], ensure_ascii=False, indent=1)
    link_keys = {citation_key(l["cite_as"]) for l in prep["literature_links"]}
    linked_rows = [e for e in evidence if citation_key(e["cite_as"]) in link_keys]
    limitations = "\n".join(f"Experiment {s['index']} limitations: {s['pipeline'].get('limitations')}\n"
                            f"Experiment {s['index']} caveat: {s['pipeline'].get('confidence_caveat')}" for s in sheets)
    next_steps = "\n".join(f"Experiment {s['index']} suggested next steps: {s['pipeline'].get('suggested_next_steps')}"
                           for s in sheets)
    quality = "\n".join(f"Experiment {s['index']} quality rounds: {s['pipeline']['quality_rounds'] or 'none needed'}"
                        for s in sheets)
    sections = [
        Section("discussion.answer", "## Answer to the research question",
                "Answer the overarching research question by weighing the verdicts of ALL experiments together (state "
                "each verdict explicitly). Treat the experiments as one body of evidence: say where they reinforce or "
                "qualify each other. Do not yet explain why (next section) and do not cite literature.",
                programme_overview(materials, sheets, with_results=True) + "\n\n" + digest, 250, 450,
                number_index=index),
        Section("discussion.interpretation", "## Interpretation of the findings",
                "Discuss the most plausible explanations for the results, using the explanations below and the facts "
                "that support them. Be explicit about which explanations the experiments can and cannot distinguish. "
                "Do not cite literature here.",
                digest + "\n\nCANDIDATE EXPLANATIONS:\n" + expl + "\n\n"
                + "\n\n".join(format_facts(s, sections=["data", "model_training", "conditions"], include_pipeline=False)
                              for s in sheets), 350, 700, number_index=index),
        Section("discussion.literature", "## Relation to the literature",
                "Relate the findings to the literature using ONLY the links below. For a contrasting paper, explain "
                "the difference in setup that most likely accounts for it. Cite in the given (Name et al., Year) form."
                if prep["literature_links"] else
                "No literature links were established. Write two or three sentences stating that the reviewed "
                "literature did not contain studies with a comparable setup, without citing anything.",
                digest + "\n\nLITERATURE LINKS:\n" + json.dumps(prep["literature_links"], ensure_ascii=False, indent=1)
                + "\n\nEVIDENCE ROWS OF THE LINKED PAPERS:\n" + _format_evidence(linked_rows),
                300 if prep["literature_links"] else 30, 600 if prep["literature_links"] else 120,
                allowed_citations=allowed_citation_keys(linked_rows) or None, number_index=index),
        Section("discussion.process", "## Reflection on the autonomous research process",
                "Reflect critically on how the autonomous process shaped this study: why each follow-up experiment was "
                "chosen, what the quality rounds changed (including any result that changed between rounds), and "
                "whether the sequence of follow-up hypotheses risks searching for a positive effect after a "
                "rejection. Be balanced and concrete; do not cite literature.",
                programme_overview(materials, sheets, with_results=True) + "\n\n" + quality, 150, 350,
                number_index=index),
        Section("discussion.limitations", "## Limitations",
                "Discuss the limitations honestly: first those shared by all experiments, then those specific to one "
                "experiment. Use concrete values (dataset, subset sizes, epochs, hardware) where the facts give them.",
                limitations + "\n\n" + "\n\n".join(format_facts(s, sections=["data", "model_training", "deviations"],
                                                                include_pipeline=False) for s in sheets),
                200, 420, number_index=index),
        Section("discussion.future", "## Recommendations for future research",
                "Give concrete recommendations that follow from the whole body of results and from the explanations "
                "that remain open (how each could be tested).",
                next_steps + "\n\nCANDIDATE EXPLANATIONS:\n" + expl, 150, 350, number_index=index),
    ]
    return sections


# ---------------------------------------------------------
# INTRODUCTION + CONCLUSION
# ---------------------------------------------------------

def introduction_section(materials: dict, sheets: list[dict], evidence: list[dict], literature_body: str | None,
                         index: NumberIndex) -> Section:
    allowed = allowed_citation_keys(evidence)
    return Section(
        "introduction", "",
        "Write the Introduction chapter: (1) frame the topic and why it matters, based on the literature review "
        "(you may cite its papers in the given form); (2) one or two sentences stating that the whole study -- from "
        "hypotheses to experiments to interpretation -- was carried out autonomously by an AI research system; "
        "(3) state the overarching research question and briefly how the executed experiments address it together "
        "(including that later experiments were chosen based on earlier results); (4) a short outline of the rest of "
        "the document without chapter numbers. Do not report results.",
        programme_overview(materials, sheets, with_results=False)
        + "\n\nPAPERS THAT MAY BE CITED:\n" + "\n".join(f"- {e['cite_as']} {e['title']}" for e in evidence)
        + "\n\nLITERATURE REVIEW (for framing):\n" + (literature_body or "(none available)"),
        350, 600, allowed_citations=allowed or None, number_index=index)


def conclusion_section(materials: dict, sheets: list[dict], prep: dict, index: NumberIndex) -> Section:
    return Section(
        "conclusion", "",
        "Write the Conclusion chapter: restate the overarching question and give the combined answer over all "
        "experiments (one synthesis, not per experiment); the main insight of the programme as a whole in 1-2 "
        "sentences; the most important limitation(s); concrete recommendations. Introduce no new numbers or "
        "claims beyond the facts. Do not cite literature.",
        programme_overview(materials, sheets, with_results=True) + "\n\n"
        + "\n\n".join(results_digest(s) for s in sheets)
        + "\n\nEXPLANATIONS DISCUSSED:\n" + json.dumps(prep["explanations"], ensure_ascii=False),
        250, 450, number_index=index)


# ---------------------------------------------------------
# Consistentie over hoofdstukken heen (abstract, extended abstract, conclusie tegen de feiten)
# ---------------------------------------------------------

REVISE_PROMPT = """You revise a part of a master's thesis. Fix exactly the listed problems and change nothing else:
keep the structure, headings and style, and do not shorten it (if it is too short, extend it with material from
the FACTS). Output the complete revised Markdown."""


def check_and_revise(name: str, text: str, facts: str, ctx: Context, index: NumberIndex,
                     allowed_citations: set | None = None, min_words: int = 0) -> tuple[str, list[str]]:
    """Voor teksten die buiten het sectieplan geschreven worden (abstracts): controleren tegen de feiten,
    bij problemen één gerichte revisie. Geeft (tekst, overgebleven problemen)."""
    sec = Section(name, "", "A condensed summary of the whole thesis (abstract). It must agree with the facts.",
                  facts, min_words, 10 ** 6, allowed_citations=allowed_citations, number_index=index)
    problems = deterministic_problems(text, sec, ctx) + llm_problems(text, sec, ctx)
    if not problems:
        return text, []
    print(f"  {name}: {len(problems)} probleem/problemen -> revisie")
    try:
        revised = llm_text(ctx.client, ctx.writer_model, REVISE_PROMPT,
                           f"TEXT:\n{text}\n\nFACTS:\n{facts}\n\nPROBLEMS:\n" + "\n".join(f"- {p}" for p in problems),
                           max_tokens=max(4000, int(min_words * 2.2)))
    except RuntimeError as e:  # een mislukte revisie mag het hele document niet kosten
        print(f"    revisie van {name} mislukt ({e}); de oorspronkelijke tekst blijft")
        return text, problems
    remaining = deterministic_problems(revised, sec, ctx) + llm_problems(revised, sec, ctx)
    return (revised, remaining) if len(remaining) <= len(problems) else (text, problems)


__all__ = ["STYLE", "programme_overview", "results_digest", "reliable_evidence", "method_sections",
           "results_sections", "discussion_preparation", "discussion_sections", "introduction_section",
           "conclusion_section", "check_and_revise", "write_checked_section", "write_sections_parallel"]
