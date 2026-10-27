import os
import time
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

# ---------------------------------------------------------
# Tijd-/tokenverbruik-instrumentatie per stage (22 september 2026, voor het
# evaluatiedeel -- puntje A: "tijd/kost per stage"). Elke client die deze
# module teruggeeft wordt transparant gewrapt: dezelfde interface
# (client.chat.completions.create), maar elke call wordt gelogd. Zo hoeft
# geen enkele pipeline-module te weten dat dit gebeurt, en blijft de
# instrumentatie automatisch up-to-date als er stages bijkomen.
_USAGE_LOG: list[dict] = []


class _InstrumentedCompletions:
    def __init__(self, real_completions, stage: str):
        self._real = real_completions
        self._stage = stage

    def create(self, *args, **kwargs):
        start = time.perf_counter()
        response = self._real.create(*args, **kwargs)
        elapsed = time.perf_counter() - start
        entry = {"stage": self._stage, "model": kwargs.get("model"), "duration_sec": round(elapsed, 3)}
        usage = getattr(response, "usage", None)
        if usage:
            entry["prompt_tokens"] = usage.prompt_tokens
            entry["completion_tokens"] = usage.completion_tokens
            entry["total_tokens"] = usage.total_tokens
            details = getattr(usage, "completion_tokens_details", None)
            reasoning = getattr(details, "reasoning_tokens", None) if details else None
            if reasoning:
                entry["reasoning_tokens"] = reasoning
            cached = getattr(getattr(usage, "prompt_tokens_details", None), "cached_tokens", None)
            if cached:
                entry["cached_tokens"] = cached
        _USAGE_LOG.append(entry)
        return response


class _InstrumentedChat:
    def __init__(self, real_chat, stage: str):
        self.completions = _InstrumentedCompletions(real_chat.completions, stage)


class _InstrumentedResponses:
    """Zelfde logging voor de Responses-API (nodig voor codex-modellen, die niet via
    chat.completions bereikbaar zijn -- zie execution/execute_experiment.py::_complete).
    De usage-velden worden op de chat-namen gemapt zodat summarize_usage_by_stage()
    ze zonder aanpassing meetelt."""

    def __init__(self, real_responses, stage: str):
        self._real = real_responses
        self._stage = stage

    def create(self, *args, **kwargs):
        start = time.perf_counter()
        response = self._real.create(*args, **kwargs)
        elapsed = time.perf_counter() - start
        entry = {"stage": self._stage, "model": kwargs.get("model"), "duration_sec": round(elapsed, 3)}
        usage = getattr(response, "usage", None)
        if usage:
            entry["prompt_tokens"] = usage.input_tokens
            entry["completion_tokens"] = usage.output_tokens
            entry["total_tokens"] = usage.total_tokens
            details = getattr(usage, "output_tokens_details", None)
            reasoning = getattr(details, "reasoning_tokens", None) if details else None
            if reasoning:
                entry["reasoning_tokens"] = reasoning
            cached = getattr(getattr(usage, "input_tokens_details", None), "cached_tokens", None)
            if cached:
                entry["cached_tokens"] = cached
        _USAGE_LOG.append(entry)
        return response


class _InstrumentedClient:
    """Drop-in vervanger voor een OpenAI-client: chat.completions.create (bijna overal)
    en responses.create (enkel voor codex-modellen)."""

    def __init__(self, real_client, stage: str):
        self.chat = _InstrumentedChat(real_client.chat, stage)
        if hasattr(real_client, "responses"):
            self.responses = _InstrumentedResponses(real_client.responses, stage)


def get_usage_log() -> list[dict]:
    """Kopie van alle gelogde calls sinds het begin van dit proces (of de
    laatste reset_usage_log())."""
    return list(_USAGE_LOG)


def reset_usage_log() -> None:
    _USAGE_LOG.clear()


def summarize_usage_by_stage(log: list[dict] | None = None) -> dict:
    """Aggregeert de log tot 1 samenvatting per stage -- exact wat puntje A
    ('tijd/kost per stage') nodig heeft."""
    entries = log if log is not None else _USAGE_LOG
    by_stage: dict[str, list[dict]] = {}
    for entry in entries:
        by_stage.setdefault(entry["stage"], []).append(entry)

    summary = {}
    for stage, calls in by_stage.items():
        summary[stage] = {
            "n_calls": len(calls),
            "total_duration_sec": round(sum(c["duration_sec"] for c in calls), 3),
            "total_prompt_tokens": sum(c.get("prompt_tokens", 0) for c in calls),
            "total_completion_tokens": sum(c.get("completion_tokens", 0) for c in calls),
            "total_tokens": sum(c.get("total_tokens", 0) for c in calls),
        }
        reasoning_total = sum(c.get("reasoning_tokens", 0) for c in calls)
        if reasoning_total:
            summary[stage]["total_reasoning_tokens"] = reasoning_total
        cached_total = sum(c.get("cached_tokens", 0) for c in calls)
        if cached_total:
            summary[stage]["total_cached_tokens"] = cached_total
        cost = estimate_cost_usd(calls)
        summary[stage]["cost_usd"] = cost["usd"]
        if cost["unpriced_models"]:
            summary[stage]["unpriced_models"] = cost["unpriced_models"]
    return summary


# ---------------------------------------------------------
# Kostenmeter (27 oktober 2026). Op één dag gingen er meer dan 12 euro aan credits door zonder dat het
# run-verslag meer dan tokenaantallen gaf. Prijzen in USD per 1M tokens: (input, gecachte input, output);
# redeneertokens worden als output aangerekend en zitten al in completion_tokens. CONTROLEER deze tabel tegen
# https://platform.openai.com/docs/pricing en het billing-dashboard: het blijft een SCHATTING (o.a. prijs-
# wijzigingen, DeepSeek/Kimi-tarieven). Een model dat hier ontbreekt, wordt gemeld i.p.v. stil op 0 te staan.
# ---------------------------------------------------------
PRICES_USD_PER_1M = {
    "gpt-4o": (2.50, 1.25, 10.00),
    "gpt-4o-mini": (0.15, 0.075, 0.60),
    "gpt-5.3-codex": (1.75, 0.175, 14.00),
    "deepseek-chat": (0.27, 0.07, 1.10),
}
EUR_PER_USD = float(os.getenv("EUR_PER_USD", "0.86"))


def estimate_cost_usd(calls: list[dict]) -> dict:
    usd, unpriced = 0.0, set()
    for c in calls:
        price = PRICES_USD_PER_1M.get(c.get("model") or "")
        if price is None:
            unpriced.add(c.get("model"))
            continue
        p_in, p_cached, p_out = price
        cached = c.get("cached_tokens", 0)
        usd += ((c.get("prompt_tokens", 0) - cached) * p_in + cached * p_cached
                + c.get("completion_tokens", 0) * p_out) / 1e6
    return {"usd": round(usd, 4), "unpriced_models": sorted(m for m in unpriced if m)}


def cost_report(stage_costs: dict[str, float]) -> dict:
    """Totaal over pipeline-stages (elk met 'cost_usd'), in USD en EUR."""
    total = round(sum(v or 0 for v in stage_costs.values()), 4)
    return {"total_usd": total, "total_eur": round(total * EUR_PER_USD, 2), "eur_per_usd": EUR_PER_USD,
            "per_stage_usd": {k: round(v, 4) for k, v in stage_costs.items() if v},
            "note": "schatting op basis van PRICES_USD_PER_1M in llm_providers.py"}

# ---------------------------------------------------------
# Centrale model-/providerkeuze per pipeline-stap (nieuw, 18 september 2026).
# ---------------------------------------------------------
# Aanleiding: promotor-feedback ("test other models than GPT-4o: GLM, DeepSeek,
# Kimi") -- i.p.v. in elke module een eigen OpenAI()-client + hardcoded
# "gpt-4o"-string te laten staan, kiest DIT bestand centraal welk (provider,
# model)-paar elke pipeline-stap gebruikt. Eén regel in STAGE_MODELS aanpassen
# verandert het model voor die volledige stap, overal waar hij gebruikt wordt.
#
# Alle providers hieronder bieden een OpenAI-compatibele API aan (zelfde
# 'openai' Python-package, enkel base_url + eigen key verschillen) -- geen
# apart SDK per provider nodig. Basis-URL's zijn de gepubliceerde OpenAI-
# compatibele endpoints van elke provider; controleer ze zelf tegen de eigen
# documentatie van de provider voor je een key aankoopt, providers wijzigen
# dit soort details wel eens.
#
# BELANGRIJK, bewuste ontwerpkeuze: dit bestand faalt NOOIT stil met een lege
# key. Ontbreekt de API-key voor de ingestelde provider van een stage, dan
# valt get_client_and_model() terug op OpenAI/gpt-4o (dat we al zeker hebben)
# MET een duidelijke waarschuwing -- nooit een OpenAI()-client met api_key=None
# laten crashen op een onduidelijke manier, en nooit een verzonnen/ongeldige
# key gebruiken.

PROVIDERS = {
    "openai": {
        "api_key_env": "OPENAI_API_KEY",
        "base_url": None,  # standaard OpenAI-endpoint
    },
    "deepseek": {
        "api_key_env": "DEEPSEEK_API_KEY",
        "base_url": "https://api.deepseek.com",
    },
    "kimi": {
        "api_key_env": "KIMI_API_KEY",
        "base_url": "https://api.moonshot.ai/v1",
    },
    "glm": {
        "api_key_env": "GLM_API_KEY",
        "base_url": "https://open.bigmodel.cn/api/paas/v4",
    },
}

# Welk (provider, model)-paar elke pipeline-stap gebruikt.
#
# Status 22 september 2026: DeepSeek en Kimi hebben nu echte, werkende keys +
# credits (GLM en Anthropic nog niet -- Anthropic heeft wel een key maar nog
# geen credits, dus die stagest NIET geactiveerd, zie hieronder). Overgezet:
# - DeepSeek ("deepseek-chat") -> alle "zware" oordeels-/ontwerpstappen.
# - Kimi ("kimi-k2.6") -> ENKEL de 2 literatuur-schrijfstappen waar de
#   max_tokens-budgetten al opgehoogd zijn (zie literature_study.py,
#   generate_chapter.py). BELANGRIJK, empirisch vastgesteld (22 sep, eigen
#   testaanroepen): Kimi K2.6 is een REASONING-model dat eerst onzichtbare
#   'reasoning_tokens' verbruikt binnen hetzelfde max_tokens-budget voor het
#   zichtbare antwoord komt -- bij een simpele 3-zinnen-samenvatting al 383
#   reasoning-tokens tegenover 83 zichtbare tokens. Te laag max_tokens geeft
#   dus een LEEG antwoord terug, geen fout. "thesis_writing" (write_thesis_
#   chapters.py) heeft hier nog NIET voor getuned (te veel losse call-sites
#   om dat vandaag veilig te doen) en blijft daarom bewust op OpenAI staan.
# - "licht" (classificatie, eenvoudige checks): kandidaat GLM flash-tier
#   (nog geen key) of het al bestaande gpt-4o-mini.
# Tijdelijke schakelaar (22 september 2026, op vraag van de student): voor het
# evaluatiedeel (pipeline-architectuur beoordelen: succesratio, zelfcorrectie,
# tijd/kost per stage) moet ELKE stage terug op hetzelfde model (GPT-4o) draaien
# -- de multi-model-vergelijking hierboven is nog niet afgerond en zou anders
# een storende variabele zijn in de architectuur-evaluatie (je wil de PIPELINE
# beoordelen, niet toevallig ook de modelkeuze). STAGE_MODELS hierboven blijft
# ONGEWIJZIGD staan zodat het werk niet verloren gaat -- zet deze schakelaar
# terug op False om de multi-model-configuratie te hervatten.
FORCE_SINGLE_MODEL_FOR_EVALUATION = True
_FORCED_MODEL = ("openai", "gpt-4o")

# Geïsoleerde uitzondering op FORCE_SINGLE_MODEL_FOR_EVALUATION, getest en
# weer opgeheven (25 sep 2026): gpt-6-sol voor `code_generation` gaf op 9/9
# pogingen een leeg antwoord (redeneermodel dat zijn max_completion_tokens-
# budget volledig aan onzichtbare redeneertokens besteedt, niks overlaat voor
# de zichtbare code) -- teruggezet naar {} zodat code_generation terug op
# gpt-4o draait, methodologisch schoon (1 variabele tegelijk).
#
# Huidige uitzondering (5 okt 2026): de uitvoering is een AGENT-lus (execution/agent_executor.py) en
# draait op gpt-5.3-codex via de Responses-API. Alle metingen en succesvolle runs gebeurden daarmee;
# gpt-4o is NIET als agent getest en zou het chat-pad zonder die ervaring nemen. Alle ANDERE stages
# blijven op gpt-4o (FORCE_SINGLE_MODEL_FOR_EVALUATION). Valt gpt-5.3-codex weg: zet hier een ander
# agent-geschikt model (bv. Anthropic; dan moet _loop_chat in agent_executor.py getest worden).
# Zelfde reden voor "interpretation": de rechter (kwaliteitspoort) beoordeelt het werk van de agent en
# mag niet zwakker zijn dan de agent zelf (interpret_results._call_judge gebruikt dan ook de Responses-API).
#
# Gestructureerd schrijven (27 okt 2026, zie thesis_writing/fact_sheet.py en writing_checks.py): de feitenfiche
# wordt uit de uitgevoerde CODE en output gehaald en de geschreven tekst wordt aan die feiten getoetst -- dat is
# hetzelfde soort werk als dat van de rechter, dus hetzelfde model.
EVALUATION_STAGE_OVERRIDES = {
    "code_generation": ("openai", "gpt-5.3-codex"),
    "interpretation": ("openai", "gpt-5.3-codex"),
    "thesis_facts": ("openai", "gpt-5.3-codex"),
    "thesis_checks": ("openai", "gpt-5.3-codex"),
}

STAGE_MODELS = {
    # -- Literatuurstudie --
    "literature_outline": ("openai", "gpt-4o"),
    "literature_relevance_check": ("openai", "gpt-4o-mini"),   # licht -- kandidaat: glm (flash)
    "literature_extraction": ("kimi", "kimi-k2.6"),            # middelmatig -- max_tokens al opgehoogd
    "literature_hallucination_check": ("openai", "gpt-4o"),    # middelmatig -- kandidaat: glm
    "literature_publication_status": ("openai", "gpt-4o"),     # licht -- kandidaat: glm (flash)
    "literature_chapter_writing": ("kimi", "kimi-k2.6"),        # middelmatig -- max_tokens al opgehoogd
    # -- Onderzoeksprogramma + ontwerp --
    "hypothesis_formulation": ("deepseek", "deepseek-chat"),    # zwaar
    "research_programme": ("deepseek", "deepseek-chat"),        # zwaar
    "experiment_design": ("deepseek", "deepseek-chat"),         # zwaar
    "experiment_validation": ("deepseek", "deepseek-chat"),     # zwaar
    "research_director": ("deepseek", "deepseek-chat"),         # zwaar -- beslist na elk deelexperiment (26 okt 2026)
    # -- Uitvoering --
    "dataset_resolution": ("openai", "gpt-4o"),                  # licht -- kandidaat: glm (flash)
    # De agent-lus (execution/agent_executor.py) draait op een Codex-model via de Responses-API.
    # Viel dit weg: zet hier een ander model (Anthropic o.i.d.); gpt-4o werd NIET als agent getest.
    "code_generation": ("openai", "gpt-5.3-codex"),              # zwaar -- agent-lus
    "interpretation": ("openai", "gpt-4o"),                      # middelmatig -- kandidaat: glm (nog geen key)
    # -- Synthese + beoordeling --
    "thesis_writing": ("openai", "gpt-4o"),                      # NOG op OpenAI -- zie toelichting hierboven
    "thesis_facts": ("openai", "gpt-5.3-codex"),                 # feitenfiche uit code + output (27 okt 2026)
    "thesis_checks": ("openai", "gpt-5.3-codex"),                # tekst toetsen aan de feiten (27 okt 2026)
    "grading": ("deepseek", "deepseek-chat"),                    # zwaar
}


def resolved_stage_models() -> dict:
    """Welk (provider, model) elke stage EFFECTIEF gebruikt, na FORCE_SINGLE_MODEL_FOR_EVALUATION en
    EVALUATION_STAGE_OVERRIDES (reproduceerbaarheid: wordt in elk pipeline-verslag gelogd)."""
    out = {}
    for stage in STAGE_MODELS:
        if stage in EVALUATION_STAGE_OVERRIDES:
            out[stage] = list(EVALUATION_STAGE_OVERRIDES[stage])
        elif FORCE_SINGLE_MODEL_FOR_EVALUATION:
            out[stage] = list(_FORCED_MODEL)
        else:
            out[stage] = list(STAGE_MODELS[stage])
    return out


def get_client_and_model(stage: str) -> tuple[OpenAI, str]:
    """
    Geeft (client, model_name) terug voor de gegeven pipeline-stap-naam, op
    basis van STAGE_MODELS/PROVIDERS hierboven. Elke module gebruikt dit i.p.v.
    zelf een eigen 'client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))' aan
    te maken -- zo verandert één regel in STAGE_MODELS welke provider/model een
    volledige pipeline-stap gebruikt, overal waar die stage aangeroepen wordt.

    Onbekende stage-naam, of de vereiste API-key staat niet in de omgeving:
    valt terug op OpenAI/gpt-4o (met een duidelijke waarschuwing op stdout) --
    NOOIT stilzwijgend een lege/ongeldige key gebruiken.
    """
    if stage in EVALUATION_STAGE_OVERRIDES:
        provider_name, model = EVALUATION_STAGE_OVERRIDES[stage]
    elif FORCE_SINGLE_MODEL_FOR_EVALUATION:
        provider_name, model = _FORCED_MODEL
    else:
        provider_name, model = STAGE_MODELS.get(stage, ("openai", "gpt-4o"))
    if os.getenv("PIPELINE_DRY_RUN") == "1":
        # Dry run (27 okt 2026, dry_run/run_dry_run.py): nep-antwoorden in het verwachte formaat, geen API-kost.
        from dry_run.fake_llm import FakeClient
        return _InstrumentedClient(FakeClient(stage), stage), model
    provider = PROVIDERS.get(provider_name, PROVIDERS["openai"])
    api_key = os.getenv(provider["api_key_env"])

    if not api_key and provider_name != "openai":
        print(f"WAARSCHUWING (llm_providers.py): stage '{stage}' staat ingesteld op "
              f"provider '{provider_name}', maar {provider['api_key_env']} ontbreekt in "
              f".env -- val terug op OpenAI/gpt-4o voor deze aanroep.")
        provider_name, model = "openai", STAGE_MODELS.get(stage, ("openai", "gpt-4o"))[1]
        if provider_name == "openai" and model not in ("gpt-4o", "gpt-4o-mini", "gpt-5.3-codex"):
            model = "gpt-4o"  # veiligheidsnet: nooit een niet-OpenAI modelnaam op de OpenAI-API afvuren
        provider = PROVIDERS["openai"]
        api_key = os.getenv(provider["api_key_env"])

    client = OpenAI(api_key=api_key, base_url=provider["base_url"])
    return _InstrumentedClient(client, stage), model


if __name__ == "__main__":
    if FORCE_SINGLE_MODEL_FOR_EVALUATION:
        print(f"FORCE_SINGLE_MODEL_FOR_EVALUATION=True -- elke stage draait op {_FORCED_MODEL}")
    if EVALUATION_STAGE_OVERRIDES:
        print(f"EVALUATION_STAGE_OVERRIDES actief: {EVALUATION_STAGE_OVERRIDES}\n")
    for stage in STAGE_MODELS:
        client, model = get_client_and_model(stage)
        if stage in EVALUATION_STAGE_OVERRIDES:
            provider_name = EVALUATION_STAGE_OVERRIDES[stage][0]
        elif FORCE_SINGLE_MODEL_FOR_EVALUATION:
            provider_name = _FORCED_MODEL[0]
        else:
            provider_name = STAGE_MODELS[stage][0]
        print(f"{stage:35s} -> provider={provider_name:10s} model={model}")
