"""Nep-LLM voor de dry run (27 okt 2026): elke pipeline-stage krijgt een antwoord in het formaat dat ze
verwacht, zonder één betaalde API-aanroep. Doel: crashes, contextoverschrijdingen en formaatfouten vinden
VOOR een betaalde run. De eerste run met 3 experimenten (26 okt) crashte drie keer (rechter-bug, Method-prompt
te groot voor gpt-4o, beoordeling te groot); twee daarvan had deze nep-client gevonden, want hij weigert net
als de echte API een aanroep die niet in het contextvenster past.

Actief via PIPELINE_DRY_RUN=1 (zie llm_providers.get_client_and_model). Gebruik dry_run/run_dry_run.py."""
import itertools
import json
import re
import threading
from types import SimpleNamespace

# Contextvensters (tokens). Tokens worden ruw geschat (tekens / 3.5), aan de voorzichtige kant.
CONTEXT_LIMITS = {"gpt-4o": 128000, "gpt-4o-mini": 128000, "gpt-5.3-codex": 400000, "deepseek-chat": 128000}
DEFAULT_LIMIT = 128000

_lock = threading.Lock()
_counters: dict[str, itertools.count] = {}
CALLS: list[dict] = []          # per aanroep: stage, model, geschatte tokens -- voor het dry-run-verslag


def _next(name: str) -> int:
    with _lock:
        return next(_counters.setdefault(name, itertools.count()))


def _tokens(text: str) -> int:
    return int(len(text) / 3.5) + 1


class ContextLengthExceeded(Exception):
    pass


def _check_context(model: str, prompt_tokens: int, max_out: int, stage: str):
    limit = CONTEXT_LIMITS.get(model, DEFAULT_LIMIT)
    if prompt_tokens + (max_out or 0) > limit:
        raise ContextLengthExceeded(
            f"[dry run] context_length_exceeded voor {model} in stage '{stage}': ~{prompt_tokens} prompt-tokens + "
            f"{max_out} output > {limit}")


# ---------------------------------------------------------
# Tekstbouwstenen
# ---------------------------------------------------------

_SENTENCES = [
    "The experiment was carried out on the preinstalled copy of the benchmark",
    "Each condition was trained with the same architecture and optimiser settings",
    "Early stopping on the validation split determined the length of every run",
    "Results were aggregated over repeated runs with different random seeds",
    "The comparison between conditions used a paired design so that seeds were matched",
    "Sanity checks confirmed that the baseline clearly exceeded chance level",
    "The analysis followed the decision rule that was fixed before execution",
    "This choice keeps the comparison between conditions controlled",
    "The implementation reused the data pipeline of the reference experiment",
    "All settings that were not fixed by the specification were reported in the output",
]


def _prose(words: int, seed: int = 0) -> str:
    out, n, i = [], 0, seed
    while n < words:
        s = _SENTENCES[i % len(_SENTENCES)] + ("." if i % 3 else ", which is relevant for the comparison.")
        out.append(s)
        n += len(s.split())
        i += 1
        if i % 5 == 0:
            out.append("\n\n")
    return " ".join(out).replace(" \n\n ", "\n\n")


def _between(text: str, start: str, end: str) -> str:
    i = text.find(start)
    if i < 0:
        return ""
    i += len(start)
    j = text.find(end, i)
    return text[i:j if j >= 0 else None]


# ---------------------------------------------------------
# Antwoorden per stage
# ---------------------------------------------------------

def _programme(system: str, user: str) -> str:
    n = int((re.search(r"PRECIES (\d+) deelhypotheses", system) or [None, 3])[1])
    hyps = [{"hypothesis": f"DRY RUN planned hypothesis {i}: condition {i} increases test accuracy over the "
                           f"baseline on a small CIFAR-10 subset (paired t-test, alpha 0.05).",
             "rationale_for_hypothesis": "dry run", "based_on_literature": False, "literature_papers_cited": [],
             "relation_to_other_hypotheses": f"varies factor {i} relative to the shared base setup"}
            for i in range(1, n + 1)]
    topic = (re.search(r"ONDERWERP: (.*)", user) or re.search(r"(?:Onderwerp|Topic): (.*)", user) or [None, "dry run"])[1]
    return json.dumps({"topic": topic, "overarching_question": "DRY RUN: does the treatment improve accuracy?",
                       "programme_rationale": "dry run", "hypotheses": hyps})


def _design(system: str, user: str) -> str:
    if '"overall_verdict"' in system:
        crit = {k: {"passes": True, "explanation": "dry run"} for k in (
            "criterion_1_no_human", "criterion_2_feasibility", "criterion_3_external_deps_verified",
            "criterion_4_tool_purpose_match", "criterion_5_generation_detection_separated", "criterion_6_concreteness",
            "criterion_7_hypothesis_alignment", "criterion_8_richness", "criterion_9_scientific_validity")}
        return json.dumps({**crit, "overall_verdict": "APPROVED", "revision_suggestions": "n.v.t."})
    topic = (re.search(r"Onderzoeksonderwerp: (.*)", user) or [None, "dry run"])[1]
    return json.dumps({
        "topic": topic, "experiment_type": "implementation + empirical measurement",
        "research_question": "Does the treatment improve test accuracy over the baseline?",
        "rationale": "dry run", "requires_external_dataset": True,
        "dataset_justification": "CIFAR-10 is preinstalled in the sandbox.",
        "required_tools_or_libraries": ["numpy"],
        "steps": ["1. Load CIFAR-10 from the preinstalled copy (/datasets/cifar10.npz).",
                  "2. Train baseline and treatment with early stopping on a validation split, 10 seeds each.",
                  "3. Report the best validation epoch per run (training_convergence) and sanity checks.",
                  "4. Compare test accuracy with a paired t-test (alpha 0.05)."],
        "expected_output": "mean/std accuracy per condition, t-test, sanity checks, training_convergence",
        "estimated_feasibility": "trivial (dry run)", "potential_risks_or_limitations": "dry run"})


def _director(system: str, user: str) -> str:
    allowed = re.search(r"TOEGELATEN BESLISSINGEN: \[(.*?)\]", user)
    allowed = re.findall(r"'(\w+)'", allowed[1]) if allowed else ["stop"]
    k = _next("director")
    if k == 0 and "adapted" in allowed:
        return json.dumps({"decision": "adapted", "rationale": "dry run: test the explanation of the null result",
                           "new_hypothesis": "DRY RUN adapted hypothesis: doubling the training budget changes the "
                                             "effect of the treatment on test accuracy (paired t-test).",
                           "relation_to_previous": "changes only the training budget of experiment 1"})
    return json.dumps({"decision": "next_planned" if "next_planned" in allowed else "stop", "rationale": "dry run"})


def _judge(system: str, user: str) -> str:
    steps = [l for l in _between(user, "Geplande stappen:\n", "\nVerwachte output").splitlines() if l.strip()]
    k = _next("judge")
    # De tweede beoordeling geeft bewust een onvolledige stap -> test de kwaliteitslus (nieuwe ronde met feedback).
    statuses = ["geimplementeerd"] * len(steps)
    if k == 1 and len(steps) > 1:
        statuses[1] = "gedeeltelijk"
    return json.dumps({
        "experiment_succeeded": True,
        "answer_to_research_question": "DRY RUN: no significant difference between treatment and baseline.",
        "hypothesis_verdict": {"verdict": "verworpen", "explanation": "dry run: p > 0.05"},
        "key_findings": ["dry run finding"],
        "step_checklist": [{"step": str(i + 1), "status": s, "evidence": "dry run"} for i, s in enumerate(statuses)],
        "undeclared_deviations": [],
        "fidelity_to_specification": {"assessment": "volledig", "explanation": "dry run"},
        "measurement_validity": {"valid": True, "checks": [{"check": "baseline above chance", "observed": "ok",
                                                            "ok": True}], "explanation": "dry run"},
        "limitations": ["dry run limitation"], "confidence_caveat": "dry run",
        "suggested_next_steps": ["dry run next step"]})


def _facts(system: str, user: str) -> str:
    output = user[user.find("OUTPUT"):]
    nums = re.findall(r"\d+\.\d{2,}", output)[:3]
    facts = {
        "data": [{"fact": "The experiment used the preinstalled CIFAR-10 copy.", "source": "output"},
                 {"fact": "The network had 987654 trainable parameters.", "source": "code"}],  # verzonnen getal
        "model_training": [{"fact": "Training used early stopping on a validation split.", "source": "code"}],
        "conditions": [{"fact": "Two conditions were compared: baseline and treatment.", "source": "code"}],
        "evaluation": [{"fact": "Conditions were compared with a paired t-test.", "source": "code"}],
        "results": [{"fact": f"A reported value in the output is {n}.", "source": "output"} for n in nums],
        "deviations": []}
    return json.dumps({"facts": facts, "short_title": "Dry run experiment"})


def _checks(system: str, user: str) -> str:
    if _next("checks") % 7 == 3:  # af en toe een probleem -> test de herstellus
        return json.dumps({"issues": [{"quote": "dry run", "problem": "dry run issue", "fix": "rephrase"}]})
    return json.dumps({"issues": []})


def _writing(system: str, user: str) -> str:
    if "You write ONE section" in system:
        m = re.search(r"Length: (\d+)-(\d+) words", user)
        lo, hi = (int(m[1]), int(m[2])) if m else (150, 250)
        words = (lo + hi) // 2
        if "Too short" in user:
            words = hi
        text = _prose(words, seed=_next("section"))
        if "Include a Markdown table" in user:
            text = "| Condition | Verdict |\n|---|---|\n| baseline | reference |\n| treatment | rejected |\n\n" + text
        if "You may cite ONLY the papers" in user:
            cite = re.search(r"\(([A-Z][\w'’-]+(?: et al\.)?, \d{4})\)", _between(user, "FACTS:", "\n\nYOUR PREVIOUS") or user)
            if cite:
                text += f" This is consistent with earlier work ({cite[1]})."
        return text
    if '"explanations"' in system:
        return json.dumps({"explanations": [{"experiments": [1], "explanation": "dry run: training budget",
                                             "supporting_facts": ["dry run"], "how_to_test": "train longer"}]})
    if '"links"' in system:
        cite = re.search(r"- (\([A-Z][^()]*?, \d{4}\))", user)
        links = [{"cite_as": "(Nobody et al., 2099)", "relation": "context", "paper_finding": "x",
                  "our_finding": "Experiment 1: x", "setup_difference": "x"}]  # bestaat niet -> moet wegvallen
        if cite:
            links.append({"cite_as": cite[1], "relation": "context", "paper_finding": "dry run",
                          "our_finding": "Experiment 1: dry run", "setup_difference": "dry run"})
        return json.dumps({"links": links})
    if '"abbreviations"' in system:
        return json.dumps({"abbreviations": [{"abbreviation": "CNN", "expansion": "Convolutional Neural Network"}]})
    if "You revise a part" in system:
        text = _between(user, "TEXT:\n", "\n\nFACTS:")
        return text + ("\n\n" + _prose(1000) if "Too short" in user else "")
    for title in ("Extended Abstract", "Abstract", "Societal Reflection", "Introduction", "Method", "Results",
                  "Discussion", "Conclusion"):
        if f'"# {title}"' in system or f"# {title}" in system:
            if title == "Abstract":
                return "# Abstract\n\n" + _prose(150) + "\n\n**Keywords:** dry run, pipeline, test"
            if title == "Extended Abstract":
                return "# Extended Abstract\n\n" + "\n\n".join(
                    f"## {i}. {t}\n\n{_prose(280, i)}" for i, t in enumerate(
                        ("Introduction", "Methodology", "Results", "Discussion and Conclusion"), 1))
            return f"# {title}\n\n" + _prose(500)
    return _prose(200)


def _grading(system: str, user: str) -> str:
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "grading"))
    from rubric import APPLICABLE_KEYS, NOT_APPLICABLE_KEYS
    if '"revision_notes"' in system:
        first = json.loads(_between(user, "EERSTE BEOORDELING (te controleren):\n", "\n\nORIGINEEL THESISDOCUMENT"))
        return json.dumps({**first, "revision_notes": []})
    return json.dumps({
        "applicable_criteria": {k: {"level": "Sufficient", "justification": "dry run"} for k in APPLICABLE_KEYS},
        "not_applicable_criteria": {k: {"reason": "dry run"} for k in NOT_APPLICABLE_KEYS},
        "notable_gaps": ["dry run"], "overall_summary": "dry run"})


RESPONDERS = {
    "research_programme": _programme, "experiment_design": _design, "experiment_validation": _design,
    "research_director": _director, "interpretation": _judge, "thesis_facts": _facts, "thesis_checks": _checks,
    "thesis_writing": _writing, "grading": _grading,
}


# ---------------------------------------------------------
# De agent (code_generation): run_python -> submit_final (ondergetraind) -> submit_final (in orde) -> KLAAR
# ---------------------------------------------------------

AGENT_SCRIPT = r'''
import json, numpy as np
d = np.load("/datasets/cifar10.npz")
assert d["x_train"].shape == (50000, 32, 32, 3) and d["y_test"].shape == (10000,)
rng = np.random.default_rng(0)
CAP, PATIENCE = 30, 5
best = {"baseline": [int(x) for x in rng.integers(__LOW__, __HIGH__, 10)],
        "treatment": [int(x) for x in rng.integers(__LOW__, __HIGH__, 10)]}
acc = {c: [round(float(a), 4) for a in rng.normal(0.55 if c == "baseline" else 0.56, 0.02, 10)] for c in best}
for seed in range(10):
    print(f"seed {seed}: baseline {acc['baseline'][seed]} treatment {acc['treatment'][seed]}", flush=True)
out = {"dataset_used": "echt: CIFAR-10 (voorgeinstalleerd, /datasets/cifar10.npz) -- DRY RUN",
       "deviations": [], "experiment": {"max_epochs": CAP, "early_stopping_patience": PATIENCE, "seeds": list(range(10))},
       "results": {c: {"mean_accuracy": round(float(np.mean(v)), 4), "std": round(float(np.std(v, ddof=1)), 4),
                       "per_seed": v} for c, v in acc.items()},
       "statistics": {"paired_t_p_value": 0.3127},
       "sanity_checks": {"baseline_above_chance": {"chance": 0.1, "passes": True}},
       "training_convergence": {c: {"max_epochs": CAP, "patience": PATIENCE, "best_epochs": b} for c, b in best.items()}}
json.dump(out, open("/app/output.json", "w"))
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
plt.bar(list(acc), [np.mean(v) for v in acc.values()]); plt.savefig("/app/plot.png")
'''
UNDERTRAINED = AGENT_SCRIPT.replace("__LOW__", "27").replace("__HIGH__", "31")
CONVERGED = AGENT_SCRIPT.replace("__LOW__", "8").replace("__HIGH__", "20")


def _agent_step(state: dict, incoming: str) -> tuple[str, dict]:
    """Geeft ('call', {name, arguments}) of ('text', boodschap)."""
    phase = state.get("phase", "start")
    if phase == "start":
        state["phase"] = "explored"
        return "call", {"name": "run_python", "arguments": {"code": "import numpy as np\nprint(np.load('/datasets/cifar10.npz')['y_train'][:5])", "wait_s": 120}}
    if "check_job" in incoming and "EINDRUN" not in incoming and "[OK" not in incoming and "MISLUKT" not in incoming:
        return "call", {"name": "check_job", "arguments": {"wait_s": 60}}
    if phase == "explored":
        state["phase"] = "submitted_bad"
        return "call", {"name": "submit_final", "arguments": {"code": UNDERTRAINED, "wait_s": 300}}
    if phase == "submitted_bad":
        state["saw_convergence_feedback"] = "CONVERGENTIECONTROLE" in incoming
        state["phase"] = "submitted_good"
        return "call", {"name": "submit_final", "arguments": {"code": CONVERGED, "wait_s": 300}}
    if "MISLUKT" in incoming and state.get("retries", 0) < 1:
        state["retries"] = state.get("retries", 0) + 1
        return "call", {"name": "submit_final", "arguments": {"code": CONVERGED, "wait_s": 300}}
    return "text", "Alle stappen nagelopen. KLAAR"


AGENT_STATS = {"convergence_feedback_seen": 0, "agent_sessions": 0}


# ---------------------------------------------------------
# De nep-client zelf
# ---------------------------------------------------------

class FakeClient:
    def __init__(self, stage: str):
        self.stage = stage
        self.chat = SimpleNamespace(completions=SimpleNamespace(create=self._chat))
        self.responses = SimpleNamespace(create=self._responses)
        self._conversations: dict[str, dict] = {}

    def _answer(self, system: str, user: str) -> str:
        responder = RESPONDERS.get(self.stage)
        if responder is None:
            raise NotImplementedError(f"[dry run] geen nep-antwoord voor stage '{self.stage}'")
        return responder(system or "", user or "")

    def _chat(self, model=None, messages=None, max_tokens=None, max_completion_tokens=None, tools=None, **kw):
        system = "\n".join(m["content"] for m in messages if m.get("role") == "system")
        user = "\n".join(str(m.get("content")) for m in messages if m.get("role") != "system")
        prompt_tokens = _tokens(system + user)
        _check_context(model, prompt_tokens, max_tokens or max_completion_tokens or 0, self.stage)
        if tools:
            raise NotImplementedError("[dry run] de agent draait via de Responses-API, niet via chat-tools")
        content = self._answer(system, user)
        CALLS.append({"stage": self.stage, "model": model, "prompt_tokens": prompt_tokens})
        usage = SimpleNamespace(prompt_tokens=prompt_tokens, completion_tokens=_tokens(content),
                                total_tokens=prompt_tokens + _tokens(content),
                                completion_tokens_details=None, prompt_tokens_details=None)
        message = SimpleNamespace(content=content, tool_calls=None,
                                  model_dump=lambda **_: {"role": "assistant", "content": content})
        return SimpleNamespace(choices=[SimpleNamespace(message=message, finish_reason="stop")], usage=usage)

    def _responses(self, model=None, instructions=None, input=None, tools=None, previous_response_id=None,
                   max_output_tokens=None, **kw):
        incoming = input if isinstance(input, str) else json.dumps(input, ensure_ascii=False)
        prev = self._conversations.get(previous_response_id, {"tokens": _tokens(instructions or ""), "state": {}})
        prompt_tokens = prev["tokens"] + _tokens(incoming)
        _check_context(model, prompt_tokens, max_output_tokens or 0, self.stage)
        rid = f"resp_{self.stage}_{_next('response_ids')}"
        output, text = [], ""
        if tools:
            state = prev["state"] if previous_response_id else {}
            if not previous_response_id:
                AGENT_STATS["agent_sessions"] += 1
            kind, payload = _agent_step(state, incoming)
            if state.pop("saw_convergence_feedback", False):
                AGENT_STATS["convergence_feedback_seen"] += 1
            if kind == "call":
                output = [SimpleNamespace(type="function_call", name=payload["name"], call_id=f"call_{rid}",
                                          arguments=json.dumps(payload["arguments"]))]
            else:
                text = payload
            self._conversations[rid] = {"tokens": prompt_tokens + 200, "state": state}
        else:
            text = self._answer(instructions or "", incoming)
            self._conversations[rid] = {"tokens": prompt_tokens + _tokens(text), "state": {}}
        CALLS.append({"stage": self.stage, "model": model, "prompt_tokens": prompt_tokens})
        usage = SimpleNamespace(input_tokens=prompt_tokens, output_tokens=_tokens(text) + 50,
                                total_tokens=prompt_tokens + _tokens(text) + 50,
                                output_tokens_details=None, input_tokens_details=None)
        return SimpleNamespace(id=rid, status="completed", output=output, output_text=text, usage=usage,
                               incomplete_details=None)
