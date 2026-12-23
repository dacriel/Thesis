import os
import sys
import json
import random
import time
from datetime import datetime
from dotenv import load_dotenv
from openai import OpenAI

THESIS_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
for _sub in ["research_design", "literature", "grading", ""]:
    sys.path.insert(0, os.path.join(THESIS_ROOT, _sub) if _sub else THESIS_ROOT)

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

load_dotenv()

from llm_providers import PROVIDERS  # noqa: E402

# ---------------------------------------------------------
# Model-vergelijkingsharnas (nieuw, 22 september 2026).
# ---------------------------------------------------------
# Aanleiding, letterlijk van de student: "hoe ga ik ooit kunnen verantwoorden
# waarom ik voor die modellen gekozen heb en of ze effectief een betere
# prestatie geven?" -- dit bestand beantwoordt dat EMPIRISCH, per stap, met
# metrieken die (waar mogelijk) al bestaan in het project i.p.v. nieuwe,
# willekeurige maatstaven te verzinnen:
# - Experiment-ontwerp: rounds_needed/fully_approved (al gelogd overal).
# - Literatuur-extractie: de al bestaande check_hallucination() als vaste,
#   NEUTRALE scorer -- enkel het EXTRACTIE-model varieert, de scorer niet,
#   anders vergelijk je appels met peren.
# - Beoordeling: regressietest tegen de AL GEVALIDEERDE kalibratie-testcase
#   (zie grading/grade_thesis.py -- de neural-network-thesis met het bekende,
#   later gefixte inconsistentie-issue).
# - Subjectievere taken (hypothese-kwaliteit, hoofdstuk-schrijfkwaliteit):
#   LLM-as-judge, MET een bewust NEUTRALE derde partij als rechter (nooit een
#   van de twee vergeleken modellen zelf) om zelfvoorkeur-bias te vermijden,
#   en de volgorde (A/B) gerandomiseerd om positiebias te vermijden.
#
# BELANGRIJKE METHODOLOGISCHE BEPERKING, eerlijk vermeld: LLM-output is
# stochastisch. De goedkope, objectieve vergelijkingen (ontwerp, extractie)
# draaien hier standaard 'repeats' keer voor wat signaal; de dure LLM-as-
# judge-vergelijkingen draaien 1 keer en zijn dus RICHTINGGEVEND, niet
# statistisch sterk -- dat wordt ook zo in het rapport vermeld, nooit verzwegen.


def _client_for(provider_name: str) -> OpenAI:
    p = PROVIDERS[provider_name]
    return OpenAI(api_key=os.getenv(p["api_key_env"]), base_url=p["base_url"])


def _provider_available(provider_name: str) -> bool:
    if provider_name == "openai":
        return True
    return bool(os.getenv(PROVIDERS[provider_name]["api_key_env"]))


class _InstrumentedCompletions:
    """Wrapt client.chat.completions.create() om, TRANSPARANT voor de
    aanroepende productiecode (zelfde interface), tijd + tokenverbruik per
    call te loggen -- gevraagd door Dajo als objectieve cijfers naast de
    kwalitatieve vergelijkingen, voor gebruik in de thesis."""

    def __init__(self, real_completions, log: list):
        self._real = real_completions
        self._log = log

    def create(self, *args, **kwargs):
        start = time.perf_counter()
        response = self._real.create(*args, **kwargs)
        elapsed = time.perf_counter() - start
        entry = {"model": kwargs.get("model"), "duration_sec": round(elapsed, 3)}
        usage = getattr(response, "usage", None)
        if usage:
            entry["prompt_tokens"] = usage.prompt_tokens
            entry["completion_tokens"] = usage.completion_tokens
            entry["total_tokens"] = usage.total_tokens
            details = getattr(usage, "completion_tokens_details", None)
            reasoning = getattr(details, "reasoning_tokens", None) if details else None
            if reasoning:
                entry["reasoning_tokens"] = reasoning
        self._log.append(entry)
        return response


class _InstrumentedChat:
    def __init__(self, real_chat, log: list):
        self.completions = _InstrumentedCompletions(real_chat.completions, log)


class _InstrumentedClient:
    """Drop-in vervanger voor een OpenAI-client (enige methode die overal in
    dit project gebruikt wordt is chat.completions.create -- geverifieerd)."""

    def __init__(self, real_client, log: list):
        self.chat = _InstrumentedChat(real_client.chat, log)


def _instrumented_client_for(provider_name: str, log: list):
    return _InstrumentedClient(_client_for(provider_name), log)


def _summarize_usage(log: list) -> dict:
    if not log:
        return {"n_calls": 0}
    summary = {
        "n_calls": len(log),
        "total_duration_sec": round(sum(e["duration_sec"] for e in log), 3),
        "avg_duration_sec": round(sum(e["duration_sec"] for e in log) / len(log), 3),
        "total_prompt_tokens": sum(e.get("prompt_tokens", 0) for e in log),
        "total_completion_tokens": sum(e.get("completion_tokens", 0) for e in log),
        "total_tokens": sum(e.get("total_tokens", 0) for e in log),
    }
    reasoning_total = sum(e.get("reasoning_tokens", 0) for e in log)
    if reasoning_total:
        summary["total_reasoning_tokens"] = reasoning_total
    return summary


def _with_client(module, client, model_name: str, fn_name: str, *args,
                  client_attr: str = "client", model_attr: str = "MODEL", **kwargs):
    """Roept module.<fn_name>(*args, **kwargs) aan met module.<client_attr> EN
    module.<model_attr> tijdelijk vervangen -- herstelt altijd nadien, ook bij een
    fout. Dit laat toe de ECHTE productiefunctie/-prompt letterlijk
    ongewijzigd te hergebruiken voor de vergelijking, i.p.v. een aparte kopie
    te onderhouden die uit sync kan raken.

    'client_attr'/'model_attr' zijn aanpasbaar omdat literature_study.py DRIE
    aparte client/model-paren heeft (client_relevance/MODEL_RELEVANCE,
    client/MODEL, client_hallucination/MODEL_HALLUCINATION) -- de default
    "client"/"MODEL" swapt de verkeerde variabelen voor bv. is_relevant(),
    wat de vergelijking stil ongeldig zou maken (beide kanten draaien dan
    onopgemerkt op hetzelfde, ongewijzigde productiemodel).

    Twee soorten functies komen voor in dit project:
    - de meeste hebben een 'model: str = MODEL'-parameter -- die default werd
      al VASTGEZET bij het inladen van de module, dus module.MODEL aanpassen
      werkt daar NIET met terugwerkende kracht; voor die functies geven we
      'model=model_name' expliciet mee.
    - een paar (bv. extract_deep_summary(), is_relevant()) lezen de MODULE-
      globale MODEL(_RELEVANCE) rechtstreeks in hun functie-body, zonder eigen
      parameter -- die pikken een aangepaste module.<model_attr> wél op, maar
      breken op een onverwachte 'model='-kwarg. Vandaar de fallback hieronder."""
    original_client = getattr(module, client_attr)
    original_model = getattr(module, model_attr, None)
    setattr(module, client_attr, client)
    if hasattr(module, model_attr):
        setattr(module, model_attr, model_name)
    try:
        fn = getattr(module, fn_name)
        try:
            return fn(*args, model=model_name, **kwargs)
        except TypeError as e:
            if "unexpected keyword argument 'model'" not in str(e):
                raise
            return fn(*args, **kwargs)
    finally:
        setattr(module, client_attr, original_client)
        if hasattr(module, model_attr):
            setattr(module, model_attr, original_model)


# ---------------------------------------------------------
# 1. DeepSeek vs. GPT-4o — experiment-ontwerp + validatie
# ---------------------------------------------------------

def compare_experiment_design(topic: str, hypothesis: str, repeats: int = 3,
                               max_revision_rounds: int = 2) -> dict:
    import design_experiment as de

    configs = {"deepseek": ("deepseek", "deepseek-chat"), "openai_baseline": ("openai", "gpt-4o")}
    results = {}
    for label, (provider, model_name) in configs.items():
        if not _provider_available(provider):
            results[label] = {"error": f"{provider}: geen API-key beschikbaar"}
            continue
        usage_log = []
        client = _instrumented_client_for(provider, usage_log)
        runs = []
        for i in range(repeats):
            print(f"  [{label}] poging {i + 1}/{repeats}...")
            spec = _with_client(de, client, model_name, "design_experiment", topic, hypothesis)
            round_num = 0
            validation = None
            while True:
                validation = _with_client(de, client, model_name, "validate_experiment_design", spec)
                if validation["overall_verdict"] == "APPROVED" or round_num >= max_revision_rounds:
                    break
                spec = _with_client(de, client, model_name, "revise_experiment_design", topic, spec, validation)
                round_num += 1
            runs.append({
                "rounds_needed": round_num,
                "fully_approved": validation["overall_verdict"] == "APPROVED",
            })
        results[label] = {
            "runs": runs,
            "avg_rounds_needed": sum(r["rounds_needed"] for r in runs) / len(runs),
            "first_try_approval_rate": sum(1 for r in runs if r["rounds_needed"] == 0) / len(runs),
            "eventual_approval_rate": sum(1 for r in runs if r["fully_approved"]) / len(runs),
            "usage_stats": _summarize_usage(usage_log),
        }
    return {"comparison": "experiment_design", "topic": topic, "hypothesis": hypothesis, "results": results}


# ---------------------------------------------------------
# 2. Kimi vs. GPT-4o — literatuur-extractie, gescoord door de
#    bestaande, VASTE hallucinatiecheck (nooit zelf gevarieerd)
# ---------------------------------------------------------

def compare_literature_extraction(title: str, full_text: str) -> dict:
    import literature_study as ls

    configs = {"kimi": ("kimi", "kimi-k2.6"), "openai_baseline": ("openai", "gpt-4o")}
    results = {}
    for label, (provider, model_name) in configs.items():
        if not _provider_available(provider):
            results[label] = {"error": f"{provider}: geen API-key beschikbaar"}
            continue
        usage_log = []
        client = _instrumented_client_for(provider, usage_log)
        extraction = _with_client(ls, client, model_name, "extract_deep_summary", title, full_text)
        # De hallucinatiecheck zelf blijft VAST op de bestaande, al gevalideerde
        # client_hallucination/MODEL_HALLUCINATION (nooit meevariëren) -- enkel
        # het EXTRACTIE-model is de onafhankelijke variabele hier.
        hallucination_result = ls.check_hallucination(full_text, extraction)
        content_block = hallucination_result.split("CITATEN OORDEEL:")[0]
        results[label] = {
            "extraction_length_chars": len(extraction),
            "extraction": extraction,
            "hallucination_check": hallucination_result,
            "content_problems_found": "PROBLEMEN GEVONDEN" in content_block,
            "usage_stats": _summarize_usage(usage_log),
        }
    return {"comparison": "literature_extraction", "title": title, "results": results}


# ---------------------------------------------------------
# 3. DeepSeek vs. GPT-4o — beoordeling, regressietest tegen de
#    al gevalideerde kalibratie-testcase
# ---------------------------------------------------------

def compare_grading_regression(topic: str = "architecture design of neural networks") -> dict:
    import grade_thesis as gt

    thesis_path = gt.find_latest_thesis(topic)
    with open(thesis_path, encoding="utf-8") as f:
        thesis_text = f.read()
    process_context = gt._load_process_context(topic)

    configs = {"deepseek": ("deepseek", "deepseek-chat"), "openai_baseline": ("openai", "gpt-4o")}
    results = {}
    for label, (provider, model_name) in configs.items():
        if not _provider_available(provider):
            results[label] = {"error": f"{provider}: geen API-key beschikbaar"}
            continue
        usage_log = []
        client = _instrumented_client_for(provider, usage_log)
        initial = _with_client(gt, client, model_name, "_generate_initial_grading",
                                topic, thesis_text, process_context)
        # Ook de tweede, kritische controle-pas laten meelopen (zelfde model,
        # zoals in de echte productie-pipeline: beide passen van 1 stage delen
        # altijd hetzelfde model) -- het is de vraag of het model zijn EIGEN
        # inconsistentie zelf opmerkt en corrigeert die telt, niet enkel pas 1.
        grading = _with_client(gt, client, model_name, "_critique_and_revise_grading",
                                thesis_text, initial)
        # Het bekende issue (voor de kalibratiefix): 'implementation' laag
        # gescoord om terugval op synthetische data, MAAR 'dealing_with_
        # uncertainty' net hoog gescoord om diezelfde terugval -- inconsistent.
        impl_initial = initial["applicable_criteria"].get("implementation", {}).get("level")
        uncertainty_initial = initial["applicable_criteria"].get("dealing_with_uncertainty", {}).get("level")
        impl = grading["applicable_criteria"].get("implementation", {}).get("level")
        uncertainty = grading["applicable_criteria"].get("dealing_with_uncertainty", {}).get("level")
        results[label] = {
            "pass1_implementation_level": impl_initial,
            "pass1_dealing_with_uncertainty_level": uncertainty_initial,
            "critique_pass_made_changes": bool(grading.get("revision_notes")),
            "implementation_level": impl,
            "dealing_with_uncertainty_level": uncertainty,
            "overall_summary": grading.get("overall_summary"),
            "full_grading": grading,
            "usage_stats": _summarize_usage(usage_log),
        }
    return {"comparison": "grading_regression", "thesis_path": thesis_path, "results": results}


# ---------------------------------------------------------
# 4. LLM-as-judge: subjectievere vergelijkingen (hypothese-kwaliteit,
#    hoofdstuk-schrijfkwaliteit), MET een neutrale derde rechter
# ---------------------------------------------------------

JUDGE_SYSTEM_PROMPT = """Je bent een strenge, onafhankelijke beoordelaar. Je krijgt
twee anonieme teksten (A en B) die hetzelfde soort taak proberen te vervullen. Je
weet NIET welk AI-model welke tekst schreef -- beoordeel enkel de inhoud.

Beoordeel volgens de gegeven criteria, en wees eerlijk: een gelijkspel ("GELIJK") is
een volkomen geldig antwoord als er écht geen duidelijk verschil is -- verzin geen
voorkeur die er niet is.

Antwoord UITSLUITEND met geldige JSON in dit formaat:
{
  "winner": "A" of "B" of "GELIJK",
  "reasoning": "concrete, specifieke onderbouwing die naar de tekst zelf verwijst",
  "criteria_scores": {"<criterium>": "A" of "B" of "GELIJK", ...}
}"""


def judge_pair(text_a: str, text_b: str, criteria_prompt: str, judge_provider: str,
                judge_model: str, max_retries: int = 3) -> dict:
    """Laat 'judge_provider' een geldig, NEUTRAAL (niet bij de vergelijking
    betrokken) model de twee teksten blind beoordelen. Randomiseert welke tekst
    'A' en welke 'B' is om positiebias te vermijden -- het antwoord wordt
    achteraf teruggemapt naar de oorspronkelijke labels."""
    usage_log = []
    client = _instrumented_client_for(judge_provider, usage_log)
    swapped = random.random() < 0.5
    shown_a, shown_b = (text_b, text_a) if swapped else (text_a, text_b)

    user_prompt = f"""Criteria: {criteria_prompt}

TEKST A:
{shown_a}

TEKST B:
{shown_b}

Beoordeel volgens de instructies uit de systeemprompt."""

    verdict = None
    for attempt in range(max_retries + 1):
        response = client.chat.completions.create(
            model=judge_model,
            max_tokens=3000 + attempt * 3000,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": JUDGE_SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt},
            ],
        )
        text = response.choices[0].message.content
        truncated = response.choices[0].finish_reason == "length"
        if text and not truncated:
            try:
                verdict = json.loads(text)
                break
            except json.JSONDecodeError:
                print(f"    judge_pair(): onparseerbaar antwoord (geen geldige JSON) "
                      f"(poging {attempt + 1}/{max_retries + 1}), probeer opnieuw met groter budget...")
                continue
        print(f"    judge_pair(): {'afgekapt' if truncated else 'leeg'} antwoord "
              f"(poging {attempt + 1}/{max_retries + 1}), probeer opnieuw met groter budget...")
    if verdict is None:
        raise RuntimeError("judge_pair(): rechter-model bleef leeg/afgekapt antwoorden na meerdere pogingen")

    # Terugmappen als de volgorde geswapt was.
    def _remap(label):
        if label not in ("A", "B"):
            return label
        if swapped:
            return "B" if label == "A" else "A"
        return label

    verdict["winner"] = _remap(verdict.get("winner"))
    if "criteria_scores" in verdict:
        verdict["criteria_scores"] = {k: _remap(v) for k, v in verdict["criteria_scores"].items()}
    verdict["_swapped_for_debias"] = swapped
    verdict["judge_usage_stats"] = _summarize_usage(usage_log)
    return verdict


def compare_hypothesis_quality(topic: str) -> dict:
    """DeepSeek vs. GPT-4o, beoordeeld door Kimi (neutrale derde partij --
    zelf niet gebruikt voor hypothese-formulering, dus geen zelfvoorkeur-bias)."""
    import formulate_hypothesis as fh

    configs = {"deepseek": ("deepseek", "deepseek-chat"), "openai_baseline": ("openai", "gpt-4o")}
    hypotheses = {}
    usage_stats = {}
    for label, (provider, model_name) in configs.items():
        if not _provider_available(provider):
            hypotheses[label] = {"error": f"{provider}: geen API-key beschikbaar"}
            continue
        usage_log = []
        client = _instrumented_client_for(provider, usage_log)
        hypotheses[label] = _with_client(fh, client, model_name, "formulate_hypothesis", topic)
        usage_stats[label] = _summarize_usage(usage_log)

    if "error" in hypotheses.get("deepseek", {}) or "error" in hypotheses.get("openai_baseline", {}):
        return {"comparison": "hypothesis_quality", "topic": topic, "hypotheses": hypotheses,
                "judge_verdict": None, "note": "overgeslagen -- niet beide modellen beschikbaar"}

    criteria = ("Falsifieerbaarheid (is dit een concrete, toetsbare bewering?), "
                "grondigheid in de literatuur (indien geciteerd, klopt de verwijzing "
                "logisch?), en specificiteit (geen vage onderzoeksvraag).")
    verdict = judge_pair(
        hypotheses["deepseek"]["hypothesis"], hypotheses["openai_baseline"]["hypothesis"],
        criteria, judge_provider="kimi", judge_model="kimi-k2.6",
    )
    return {"comparison": "hypothesis_quality", "topic": topic, "hypotheses": hypotheses,
            "usage_stats": usage_stats, "judge": "kimi-k2.6", "judge_verdict": verdict}


def compare_chapter_writing_quality(main_topic: str, subsection_title: str, papers: list[dict]) -> dict:
    """Kimi vs. GPT-4o, beoordeeld door DeepSeek (neutrale derde partij --
    zelf niet gebruikt voor hoofdstuk-schrijven, dus geen zelfvoorkeur-bias)."""
    import generate_chapter as gc

    configs = {"kimi": ("kimi", "kimi-k2.6"), "openai_baseline": ("openai", "gpt-4o")}
    texts = {}
    usage_stats = {}
    for label, (provider, model_name) in configs.items():
        if not _provider_available(provider):
            texts[label] = {"error": f"{provider}: geen API-key beschikbaar"}
            continue
        usage_log = []
        client = _instrumented_client_for(provider, usage_log)
        texts[label] = _with_client(
            gc, client, model_name, "write_subsection_content",
            main_topic, {"title": subsection_title}, papers,
        )
        usage_stats[label] = _summarize_usage(usage_log)

    if isinstance(texts.get("kimi"), dict) or isinstance(texts.get("openai_baseline"), dict):
        return {"comparison": "chapter_writing_quality", "topic": main_topic, "texts": texts,
                "judge_verdict": None, "note": "overgeslagen -- niet beide modellen beschikbaar"}

    criteria = ("Diepgang per paper, kwaliteit van thematische vergelijking tussen papers, "
                "en of claims gegrond blijven in de gegeven extracties (geen verzonnen details).")
    verdict = judge_pair(
        texts["kimi"], texts["openai_baseline"], criteria,
        judge_provider="deepseek", judge_model="deepseek-chat",
    )
    return {"comparison": "chapter_writing_quality", "topic": main_topic, "texts": texts,
            "usage_stats": usage_stats, "judge": "deepseek-chat", "judge_verdict": verdict}


# ---------------------------------------------------------
# 5. gpt-4o-mini (het huidige, lichte productiemodel voor deze stap) vs.
#    gpt-4o (de baseline: 1 zwaar model voor alles) -- relevantiecheck, tegen
#    een hand-samengesteld referentie-setje (klassieke classificatie-
#    accuraatheid). Oorspronkelijk gepland als GLM-flash vs. gpt-4o-mini, maar
#    een GLM-key bleek niet vlot te bemachtigen; Dajo's beslissing (22/09):
#    vergelijk in de plaats gewoon het al-ingezette lichte model (gpt-4o-mini)
#    tegen de zware baseline (gpt-4o) om te tonen of afschalen naar een licht
#    model op deze stap kwaliteit kost of niet.
# ---------------------------------------------------------

RELEVANCE_TEST_SET = [
    # (topic, titel, abstract, verwacht: True=relevant/False=niet relevant)
    # Bewust een mix van duidelijk relevante, duidelijk irrelevante, en een paar
    # grensgevallen -- een test die enkel voor de hand liggende gevallen bevat
    # zou beide modellen bijna altijd gelijk geven en niets onderscheiden.
    ("hash table collision resolution strategies",
     "Robin Hood Hashing really has constant average search cost and variance in full tables",
     "We analyze Robin Hood hashing, an open addressing collision resolution strategy, "
     "and prove tight bounds on its expected search cost.", True),
    ("hash table collision resolution strategies",
     "Deep Reinforcement Learning for Autonomous Drone Navigation",
     "We propose a deep RL framework for drone navigation in cluttered environments.", False),
    ("hash table collision resolution strategies",
     "Cuckoo Hashing with Pages",
     "We study cuckoo hashing variants that place multiple keys per bucket (page) to "
     "improve load factor and reduce rehashing frequency.", True),
    ("hash table collision resolution strategies",
     "A Survey of Graph Neural Network Architectures",
     "This survey reviews recent advances in graph neural network design.", False),
    ("hash table collision resolution strategies",
     "Consistent Hashing for Distributed Cache Load Balancing",
     "We revisit consistent hashing, a technique for distributing keys across servers "
     "in a way that minimizes remapping when servers are added or removed.", None),
    # grensgeval: gerelateerd concept (hashing) maar ander toepassingsgebied
    # (distributed systems load balancing, niet in-memory collision resolution)
    # -- 'None' betekent: geen hard vooraf-oordeel, enkel logboek van wat elk
    # model zegt, telt niet mee in de accuraatheids-teller.
]


def compare_relevance_check(repeats_per_item: int = 1) -> dict:
    import literature_study as ls

    configs = {"gpt4o_mini": ("openai", "gpt-4o-mini"), "openai_baseline": ("openai", "gpt-4o")}
    results = {}
    for label, (provider, model_name) in configs.items():
        if not _provider_available(provider):
            results[label] = {"error": f"{provider}: geen API-key beschikbaar"}
            continue
        usage_log = []
        client = _instrumented_client_for(provider, usage_log)
        items = []
        for topic, title, abstract, expected in RELEVANCE_TEST_SET:
            for _ in range(repeats_per_item):
                predicted = _with_client(ls, client, model_name, "is_relevant", topic, title, abstract,
                                          client_attr="client_relevance", model_attr="MODEL_RELEVANCE")
                items.append({"title": title, "expected": expected, "predicted": predicted,
                              "correct": (predicted == expected) if expected is not None else None})
        scored = [i for i in items if i["correct"] is not None]
        results[label] = {
            "items": items,
            "accuracy": (sum(1 for i in scored if i["correct"]) / len(scored)) if scored else None,
            "usage_stats": _summarize_usage(usage_log),
        }
    return {"comparison": "relevance_check", "results": results}


# ---------------------------------------------------------
# Alles samen + opslaan
# ---------------------------------------------------------

def save_comparison(result: dict, folder: str = "evaluation/model_comparison/output") -> str:
    os.makedirs(folder, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{folder}/compare_{result['comparison']}_{timestamp}.json"
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=2, ensure_ascii=False)
    print(f"Vergelijking opgeslagen in: {filename}")
    return filename


if __name__ == "__main__":
    print("Losse test -- zie run_all_available_comparisons.py voor het volledige overzicht.")
