import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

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
    # -- Uitvoering --
    "dataset_resolution": ("openai", "gpt-4o"),                  # licht -- kandidaat: glm (flash)
    "code_generation": ("openai", "gpt-4o"),                     # middelmatig -- kandidaat: glm (nog geen key)
    "interpretation": ("openai", "gpt-4o"),                      # middelmatig -- kandidaat: glm (nog geen key)
    # -- Synthese + beoordeling --
    "thesis_writing": ("openai", "gpt-4o"),                      # NOG op OpenAI -- zie toelichting hierboven
    "grading": ("deepseek", "deepseek-chat"),                    # zwaar
}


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
    provider_name, model = STAGE_MODELS.get(stage, ("openai", "gpt-4o"))
    provider = PROVIDERS.get(provider_name, PROVIDERS["openai"])
    api_key = os.getenv(provider["api_key_env"])

    if not api_key and provider_name != "openai":
        print(f"WAARSCHUWING (llm_providers.py): stage '{stage}' staat ingesteld op "
              f"provider '{provider_name}', maar {provider['api_key_env']} ontbreekt in "
              f".env -- val terug op OpenAI/gpt-4o voor deze aanroep.")
        provider_name, model = "openai", STAGE_MODELS.get(stage, ("openai", "gpt-4o"))[1]
        if provider_name == "openai" and model not in ("gpt-4o", "gpt-4o-mini"):
            model = "gpt-4o"  # veiligheidsnet: nooit een niet-OpenAI modelnaam op de OpenAI-API afvuren
        provider = PROVIDERS["openai"]
        api_key = os.getenv(provider["api_key_env"])

    client = OpenAI(api_key=api_key, base_url=provider["base_url"])
    return client, model


if __name__ == "__main__":
    for stage in STAGE_MODELS:
        client, model = get_client_and_model(stage)
        provider_name = STAGE_MODELS[stage][0]
        print(f"{stage:35s} -> provider={provider_name:10s} model={model}")
