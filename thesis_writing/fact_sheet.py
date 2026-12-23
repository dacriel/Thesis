"""Geverifieerde feitenfiche per deelexperiment (27 okt 2026).

Aanleiding: de Method-/Results-hoofdstukken waren dun en bevatten fouten ("a synthetic setup due to dataset
unavailability" terwijl het echte CIFAR-10 was), omdat het schrijfmodel zelf de details uit ~20k tekens code
en ~60-150k tekens ruwe JSON moest opdiepen. Nu gebeurt dat in een aparte stap, met dezelfde aanpak als de
literatuurstudie v2 (literature/literature_study.py, verify_key_numbers): een model extraheert concrete feiten
uit spec + code + output, en elk getal in een feit moet deterministisch in die bronnen terug te vinden zijn,
anders valt het feit weg. De schrijfstappen krijgen daarna enkel deze feiten (plus de feiten die de pipeline
zelf kent: oorsprong van het experiment, beslissing van de onderzoeksdirecteur, uitvoeringspogingen,
kwaliteitsrondes, oordeel van de rechter)."""
import bisect
import json
import re

from llm_text import compact_output, llm_json

FACT_SECTIONS = {
    "data": "dataset name and exact source as used by the code; the size of every training/validation/test "
            "subset that was actually used (and how it was drawn: stratified, fixed seed, per-class counts); "
            "preprocessing and normalisation",
    "model_training": "architecture (layers, channels, parameter count if available); loss; optimizer; learning "
                      "rate and schedule; number of epochs; batch size; early stopping; regularisation; hardware "
                      "(CPU/GPU) and runtime if reported",
    "conditions": "every experimental condition/arm with its exact parameters (e.g. rotation range in degrees, "
                  "flip probability, colour-jitter strengths, Cutout size, Mixup alpha); any hyperparameter "
                  "search (method, number of trials, search space, objective, selected values)",
    "evaluation": "primary metric(s); number of seeds/repetitions and whether the design is paired; statistical "
                  "tests; multiple-comparison correction; significance level; effect sizes; every sanity check "
                  "with its threshold",
    "results": "per condition: mean and standard deviation of the primary metric (with n); differences versus "
               "the reference condition; test statistics, raw and adjusted p-values, effect sizes; outcome of "
               "each sanity check; best hyperparameters found",
    "deviations": "deviations from the specification, warnings written by the code, and anything that was "
                  "planned but not implemented",
}

FACT_EXTRACTION_PROMPT = """You extract a precise, verifiable FACT SHEET about one machine-learning experiment
that was designed and run autonomously. Later, a thesis Method and Results chapter will be written ONLY from
your facts, so be complete and concrete.

You receive the experiment specification, the code that was actually executed, and its output (JSON).

Rules:
- Every fact is ONE short English sentence with concrete values ("The training subset contains 5,000 images
  (500 per class), drawn with a fixed seed." -- not "A subset was used.").
- Facts describe what the CODE ACTUALLY DID and what the OUTPUT ACTUALLY CONTAINS. If the specification
  planned something the code did not do, that belongs in "deviations".
- Copy numbers exactly as they appear in the code or output (you may round to 4 decimals). NEVER compute
  new numbers, NEVER estimate. If a value is unknown, leave the fact out.
- "source" is where the fact can be checked: "code", "output" or "spec".
- Aim for 4-15 facts per section; "results" may have more.

Sections:
{sections}

Answer ONLY with JSON:
{{"facts": {{"data": [{{"fact": "...", "source": "code"}}, ...], "model_training": [...], "conditions": [...],
  "evaluation": [...], "results": [...], "deviations": [...]}},
  "short_title": "a 3-7 word title for this experiment"}}"""


# ---------------------------------------------------------
# Getallen terugvinden in de bronnen (gedeeld met de schrijfchecks, zie writing_checks.py)
# ---------------------------------------------------------

# Bron-kant: ruim (ook getallen die aan letters vastzitten, "cifar10", "lr=1e-3").
_SOURCE_NUM_RE = re.compile(r"\d+(?:\.\d+)?(?:[eE][-+]?\d+)?")
# Tekst-kant: geen getallen die deel zijn van een naam ("CIFAR-10", "ResNet18", "Fig3").
_TEXT_NUM_RE = re.compile(r"(?<![\w.])(?<![A-Za-z]-)\d{1,3}(?:,\d{3})+(?:\.\d+)?(?![\w])|(?<![\w.])(?<![A-Za-z]-)\d+(?:\.\d+)?(?:[eE][-+]?\d+)?(?![\w])")
_SKIP_BEFORE = re.compile(r"(Experiment|Experiments|Figure|Fig\.|Table|Chapter|Section|Appendix|Hypothesis|H|Step|Round|Equation|Eq\.)\s*$", re.I)


class NumberIndex:
    """Alle getallen uit een verzameling bronteksten, doorzoekbaar met afrondingstolerantie. Elk brongetal
    wordt ook ×100 en /100 opgeslagen (0.5737 in de output = "57.37%" of "57.4" in de tekst)."""

    def __init__(self, *texts: str):
        vals = []
        for t in texts:
            for m in _SOURCE_NUM_RE.findall(t or ""):
                try:
                    v = abs(float(m))
                except ValueError:
                    continue
                vals += [v, v * 100, v / 100]
        self._vals = sorted(vals)

    def contains(self, number: str) -> bool:
        text = number.replace(",", "")
        try:
            t = abs(float(text))
        except ValueError:
            return True
        decimals = len(text.split(".")[1]) if "." in text and "e" not in text.lower() else 0
        tol = 10 ** -decimals + 1e-9  # afronden én afkappen toegestaan
        i = bisect.bisect_left(self._vals, t - tol)
        return i < len(self._vals) and self._vals[i] <= t + tol


def numbers_in_text(text: str) -> list[str]:
    """Getallen in lopende tekst die iets beweren: zonder jaartallen, kleine telwoorden (≤ 3), en nummers
    van experimenten/figuren/tabellen/hoofdstukken; koppen en links worden overgeslagen."""
    out = []
    for line in text.splitlines():
        if line.lstrip().startswith("#"):
            continue
        line = re.sub(r"\(https?://[^)]*\)|https?://\S+", " ", line)
        for m in _TEXT_NUM_RE.finditer(line):
            raw = m.group(0)
            plain = raw.replace(",", "")
            try:
                v = float(plain)
            except ValueError:
                continue
            if "." not in plain and (v <= 3 or 1900 <= v <= 2100):
                continue
            if _SKIP_BEFORE.search(line[:m.start()]):
                continue
            out.append(raw)
    return out


def unverified_numbers(text: str, index: NumberIndex) -> list[str]:
    return [n for n in numbers_in_text(text) if not index.contains(n)]


# ---------------------------------------------------------
# Feiten die de pipeline zelf kent (geen LLM)
# ---------------------------------------------------------

def _successful_code(exec_report: dict) -> str:
    a = next((a for a in exec_report.get("attempts_log") or [] if a.get("success")), None)
    return (a or {}).get("code") or ""


def pipeline_facts(exp: dict, programme: dict | None) -> dict:
    spec, rep, interp = exp["spec"], exp["exec_report"], exp["interp"]
    entry = exp.get("hypothesis_entry") or {}
    out = rep.get("final_output") or {}
    decision = next((d for d in (programme or {}).get("director_decisions") or []
                     if d.get("after_experiment") == exp["index"] - 1), None)
    quality = []
    for q in exp.get("quality_log") or []:
        line = (f"quality round {q['round']}: fidelity '{fidelity_label(q['fidelity'])}', "
                f"verdict '{verdict_label(q['hypothesis_verdict'])}'")
        if q.get("answer_excerpt"):
            line += f"; reported answer at that round: {q['answer_excerpt']}"
        quality.append(line)
    return {
        "index": exp["index"],
        "hypothesis": spec.get("hypothesis") or entry.get("hypothesis"),
        "origin": entry.get("origin", "planned"),
        "director_decision_before": ({"decision": decision.get("decision"), "rationale": decision.get("rationale"),
                                      "relation_to_previous": decision.get("relation_to_previous")}
                                     if decision else None),
        "experiment_type": spec.get("experiment_type"),
        "research_question": spec.get("research_question"),
        "rationale": spec.get("rationale"),
        "planned_steps": spec.get("steps"),
        "dataset_justification": spec.get("dataset_justification"),
        # Gedeeld protocol (27 okt 2026, run_pipeline._protocol_context): op welk experiment deze opzet voortbouwt
        # en wat er bewust aan veranderd werd.
        "protocol_reference_experiment": spec.get("protocol_reference_experiment"),
        "protocol_changes": spec.get("protocol_changes"),
        # Gezaghebbend over de gebruikte data: wat de code zelf rapporteert. data_resource is enkel gevuld als
        # er iets gedownload werd; sinds de datasets in de sandbox-image zitten is het meestal leeg.
        "dataset_used": out.get("dataset_used") or (rep.get("data_resource") or {}).get("name"),
        "execution_attempts": f"{rep.get('attempts_made')} of max {rep.get('max_attempts')}",
        "quality_rounds": quality,
        "judge_verdict": interp["hypothesis_verdict"]["verdict"],
        "judge_verdict_explanation": interp["hypothesis_verdict"].get("explanation"),
        "fidelity": fidelity_label(interp["fidelity_to_specification"]["assessment"]),
        "fidelity_explanation": interp["fidelity_to_specification"].get("explanation"),
        # Afwijkingen die de kwaliteitspoort aanvaardde omdat ze de conclusie niet raken (29 okt 2026): die moeten
        # in Method als beperking staan, niet verzwegen worden.
        "minor_deviations_accepted": (interp.get("quality_gate") or {}).get("minor_deviations") or [],
        "answer_to_research_question": interp.get("answer_to_research_question"),
        "key_findings": interp.get("key_findings"),
        "limitations": interp.get("limitations"),
        "confidence_caveat": interp.get("confidence_caveat"),
        "suggested_next_steps": interp.get("suggested_next_steps"),
    }


# Vaste beschrijving van de uitvoeringsomgeving (zie sandbox/dockerfile, execution/agent_executor.py,
# interpretation/interpret_results.py) -- feiten over de pipeline zelf, niet over één experiment.
EXECUTION_ENVIRONMENT_FACTS = [
    "Every experiment was implemented and run by an autonomous coding agent that writes Python code, executes it, "
    "inspects the output and corrects errors on its own, inside an isolated Docker sandbox.",
    "The sandbox has 2 CPU cores and 2 GB of memory and no GPU.",
    "The sandbox image pins its software versions (Python 3.11, PyTorch 2.14.1 CPU build, torchvision 0.29.1, "
    "NumPy 2.4.6, SciPy 1.17.1, scikit-learn 1.9.1, pandas 3.1.0).",
    "The image ships CIFAR-10, MNIST and Fashion-MNIST as preinstalled files under /datasets, built from pinned "
    "Hugging Face revisions, so experiments do not depend on a download at run time.",
    "After execution, a separate judge model compares the executed code and output with the specification step by "
    "step, checks the validity of the measurement (including the experiment's own sanity checks), and gives a "
    "verdict on the hypothesis (confirmed, rejected or inconclusive).",
    "If the implementation is not fully faithful to the specification or the measurement is invalid, the "
    "experiment is executed again with the judge's feedback (a quality round); a rejected hypothesis is never "
    "a reason for another round.",
    "After each experiment, a research-director step decides whether to stop, continue with the next planned "
    "hypothesis, replace it with a follow-up hypothesis motivated by the results, or (only after an invalid "
    "measurement) redesign the same experiment; the number of experiments never exceeds the number of planned "
    "sub-hypotheses.",
]


# ---------------------------------------------------------
# Extractie + verificatie
# ---------------------------------------------------------

def verify_facts(facts: dict, index: NumberIndex) -> tuple[dict, list[dict]]:
    """Een feit blijft enkel als elk getal erin in spec/code/output voorkomt. Geeft (behouden, verwijderd)."""
    kept, removed = {}, []
    for section, items in (facts or {}).items():
        if section not in FACT_SECTIONS:
            continue
        kept[section] = []
        for item in items or []:
            text = item.get("fact", "") if isinstance(item, dict) else str(item)
            if not text.strip():
                continue
            bad = unverified_numbers(text, index)
            if bad:
                removed.append({"section": section, "fact": text, "unverified_numbers": bad})
            else:
                kept[section].append(text.strip())
    return kept, removed


def build_fact_sheet(exp: dict, programme: dict | None, client, model: str) -> dict:
    spec, rep = exp["spec"], exp["exec_report"]
    code = _successful_code(rep)
    output = rep.get("final_output") or {}
    spec_text = json.dumps(spec, ensure_ascii=False)
    output_full = json.dumps(output, ensure_ascii=False)
    index = NumberIndex(spec_text, code, output_full)

    user = (f"SPECIFICATION:\n{spec_text}\n\nEXECUTED CODE:\n{code or '(not available)'}\n\n"
            f"OUTPUT (JSON; long per-run lists shortened):\n{compact_output(output, max_chars=40000)}")
    sections = "\n".join(f'- "{k}": {v}' for k, v in FACT_SECTIONS.items())
    print(f"  Feitenfiche experiment {exp['index']} opstellen...")
    raw = llm_json(client, model, FACT_EXTRACTION_PROMPT.format(sections=sections), user, max_tokens=6000)
    kept, removed = verify_facts(raw.get("facts") or {}, index)
    n_kept = sum(len(v) for v in kept.values())
    print(f"    {n_kept} feiten behouden, {len(removed)} verwijderd (getal niet terug te vinden in de bronnen)")
    return {
        "index": exp["index"],
        "short_title": (raw.get("short_title") or "").strip() or f"Experiment {exp['index']}",
        "facts": kept,
        "removed_facts": removed,
        "pipeline": pipeline_facts(exp, programme),
    }


def format_facts(sheet: dict, sections: list[str] | None = None, include_pipeline: bool = True) -> str:
    lines = [f"EXPERIMENT {sheet['index']}: {sheet['short_title']}"]
    if include_pipeline:
        p = sheet["pipeline"]
        lines.append(f"Hypothesis: {p['hypothesis']}")
        lines.append(f"Origin: {p['origin']}")
        if p.get("director_decision_before"):
            d = p["director_decision_before"]
            lines.append(f"Why this experiment was run (research-director decision '{d['decision']}' after the "
                         f"previous experiment): {d.get('rationale')}")
        if p.get("protocol_reference_experiment"):
            lines.append(f"Shared protocol: this experiment reused the data, model, training procedure and statistics "
                         f"of Experiment {p['protocol_reference_experiment']}, changing only: "
                         f"{p.get('protocol_changes') or 'the factor under study'}")
        lines.append(f"Data actually used (as reported by the experiment code): {p.get('dataset_used')}")
        lines.append(f"Execution attempts: {p['execution_attempts']}")
        if p["quality_rounds"]:
            lines.append("Quality rounds: " + " | ".join(p["quality_rounds"]))
        lines.append(f"Judge verdict on the hypothesis: {verdict_label(p['judge_verdict']).upper()} -- "
                     f"{p.get('judge_verdict_explanation')}")
        lines.append(f"Fidelity to specification: {p['fidelity']} -- {p.get('fidelity_explanation')}")
        if p.get("minor_deviations_accepted"):
            lines.append("Deviations from the specification that the quality gate accepted because they cannot change "
                         "the conclusion (report each one as a limitation): " + " | ".join(p["minor_deviations_accepted"]))
    for section in sections or list(FACT_SECTIONS):
        items = sheet["facts"].get(section) or []
        if items:
            lines.append(f"[{section}]")
            lines += [f"- {f}" for f in items]
    return "\n".join(lines)


def fact_sheet_source_text(sheet: dict) -> str:
    """Alle tekst van een fiche, als bron voor de getalcontrole van de geschreven hoofdstukken."""
    return json.dumps(sheet, ensure_ascii=False)


def verdict_label(verdict: str) -> str:
    return {"bevestigd": "confirmed", "verworpen": "rejected", "niet_conclusief": "inconclusive"}.get(verdict, verdict)


def fidelity_label(assessment: str) -> str:
    """De rechter werkt met Nederlandstalige labels; de thesis is Engelstalig."""
    return {"volledig": "fully faithful", "gedeeltelijk": "partially faithful",
            "sterk_vereenvoudigd": "heavily simplified", "n.v.t._mislukt": "not applicable (failed)"}.get(assessment, assessment)
