import os
import re
import sys
import json
import time
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv
from openai import OpenAI

# sandbox/ en research_design/ zijn buurmappen van execution/ — toevoegen aan
# sys.path zodat hun functies rechtstreeks hergebruikt kunnen worden, ongeacht
# vanuit welke working directory dit script gestart wordt.
THESIS_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(THESIS_ROOT / "sandbox"))
sys.path.insert(0, str(THESIS_ROOT / "research_design"))

sys.path.insert(0, str(THESIS_ROOT))
from llm_providers import get_client_and_model  # noqa: E402
from sandbox_runner import run_in_sandbox, read_output_file  # noqa: E402
from design_experiment import design_and_validate_experiment  # noqa: E402
from resolve_dataset import needs_external_dataset, find_real_dataset_file  # noqa: E402
from allowed_packages import ALLOWED_PACKAGES  # noqa: E402

# Zie interpretation/interpret_results.py voor waarom dit nodig is: de Windows-
# console-encoding kan anders crashen op bepaalde Unicode-tekens in AI-tekst.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

load_dotenv()

# Zie llm_providers.py: welke provider/model de "code_generation"-stap
# gebruikt, staat daar centraal ingesteld.
client, MODEL = get_client_and_model("code_generation")

AVAILABLE_LIBRARIES = ["networkx", "numpy", "pandas", "scikit-learn", "scipy", "matplotlib", "pyarrow", "torch", "torchvision"]  # zie sandbox/dockerfile
# GEEN allowlist (meer) -- zie sandbox/dockerfile voor de geschiedenis
# (25 sep 2026: eerst een technische allowlist, diezelfde dag losgelaten na
# een echt gat dat een test blootlegde). De code mag `pip install` gebruiken
# voor om het even welk package; SUGGESTED_LIBRARIES hieronder is enkel
# INSPIRATIE (veelgebruikte packages), geen beperking.
SUGGESTED_LIBRARIES = sorted(ALLOWED_PACKAGES)


# ---------------------------------------------------------
# STAP 1: Code-generatie — specificatie -> effectief uitvoerbare Python-code
# ---------------------------------------------------------

CODE_GENERATION_SYSTEM_PROMPT = f"""Je bent een Python-ontwikkelaar die een
experiment-specificatie omzet in effectief uitvoerbare Python-code. Je krijgt een
experiment-specificatie (JSON) met een concreet stappenplan, en genereert de Python-
code die dat stappenplan daadwerkelijk implementeert.

BELANGRIJKE EISEN AAN DE GEGENEREERDE CODE:
1. VOLLEDIG ZELFSTANDIG: geen input() of andere interactieve elementen, geen
   afhankelijkheid van bestanden buiten wat de code zelf aanmaakt tijdens de
   uitvoering. De code moet van begin tot einde zonder tussenkomst kunnen draaien.
2. RESULTATEN WEGSCHRIJVEN: de code moet ALTIJD, aan het einde, de resultaten
   wegschrijven naar EXACT het pad "/app/output.json", met een JSON-structuur die
   de "expected_output" van de specificatie weerspiegelt — concrete cijfers/
   metrieken (bv. {{"average_time_seconds": 0.42, "colors_used": {{...}}}}), geen
   losse tekstuele samenvatting. Dit is VERPLICHT, ook als een stap onderweg
   faalt of moet worden overgeslagen (schrijf dan een output.json met wat wel
   gelukt is plus een "warnings"-veld).
3. LIBRARIES: de standaard Python-library plus {", ".join(AVAILABLE_LIBRARIES)}
   zijn AL geïnstalleerd (geen install-tijd nodig). GEBRUIK JE ENIG ANDER
   PACKAGE (bv. transformers, datasets, tqdm, ...): installeer het dan ALTIJD
   EERST, VOORAF, als allereerste uitvoerbare regels van het script — VOOR
   de bijhorende import, nooit erna, en nooit "indien nodig" achteraf. Dit is
   VERPLICHT voor elk niet-standaard package dat ergens in het script
   geïmporteerd wordt, zonder uitzondering:
   `subprocess.run(["pip", "install", "<pkg1>", "<pkg2>", ...], check=True)`
   (of `python -m pip install ...` — beide werken). Enkele veelgebruikte
   voorbeelden ter inspiratie, geen beperkende lijst:
   {", ".join(SUGGESTED_LIBRARIES)}.
   Heb je MEERDERE, onderling afhankelijke packages nodig (bv. een deep-
   learning-framework plus een uitbreiding erop): installeer ze dan ALTIJD
   SAMEN in ÉÉN pip-aanroep (`pip install torch torchvision`), NOOIT los na
   elkaar in aparte aanroepen — pip lost dan zelf een onderling COMPATIBELE
   versiecombinatie op; apart installeren kan later, incompatibele versies
   opleveren (bv. een torchvision die niet bij de al aanwezige torch-versie
   past) en een experiment laten crashen dat inhoudelijk prima had gewerkt.
   Mislukt een install toch (bv. een package bestaat niet of is niet
   beschikbaar voor dit platform): gebruik dit dan NIET als import, maar
   print in plaats daarvan een duidelijke waarschuwing ("WAARSCHUWING:
   [package] is niet beschikbaar, val terug op [alternatieve aanpak]") en
   implementeer een haalbaar alternatief — crash NOOIT op een ontbrekende
   import of een mislukte install.
4. ONBEPERKTE NETWERKTOEGANG, MAAR GEEN VERZONNEN URL'S: de uitvoeringsomgeving
   heeft volledige internettoegang (geen domeinrestrictie meer) — dat lost dus
   NIET het risico op dat een verzonnen URL gewoon niet bestaat. Voor HTTP-
   verzoeken naar een concrete, geverifieerde URL (zie hieronder) mag je
   `urllib.request`/`http.client` (standaard) OF, als je het installeert,
   `requests` gebruiken.
   - Als hieronder een "GEVERIFIEERDE DATA-RESOURCE" met een concrete URL wordt
     meegegeven: gebruik EXACT die URL om het bestand op te halen. Verzin ZELF
     GEEN URL — die is al bevestigd te bestaan, jij hoeft ze enkel te gebruiken.
   - Als er GEEN geverifieerde resource wordt meegegeven: verzin dan ook GEEN
     eigen URL (die bestaat vrijwel zeker niet en zal falen) — gebruik meteen
     synthetische/gesimuleerde data en vermeld dat expliciet met een print-
     waarschuwing, in plaats van een placeholder-URL te schrijven die toch nooit
     gaat werken.
5. VISUALISATIE: genereer ALTIJD, naast "/app/output.json", ook minstens één
   grafische weergave van de kernresultaten met matplotlib, en sla die op als
   EXACT "/app/plot.png" (bv. een staafdiagram bij een vergelijking tussen
   condities/methodes, een lijngrafiek bij een trend over een variabele als
   grootte/schaal, of een boxplot bij een spreiding over herhaalde metingen —
   kies wat het beste past bij de vorm van de data). Dit wordt gebruikt als
   figuur in de uiteindelijke thesistekst. Als er om een of andere reden echt
   geen zinvolle visualisatie te maken is (zeldzaam), print dan een duidelijke
   waarschuwing waarom, maar probeer dit niet zomaar over te slaan — een
   experiment met minstens 2 vergeleken waarden kan bijna altijd gevisualiseerd
   worden. Een mislukte/ontbrekende plot mag de rest van de uitvoering nooit
   laten crashen (geen harde vereiste zoals output.json, wel de standaard
   verwachting).
6. VOORTGANG ZICHTBAAR MAKEN: voeg voldoende print-statements toe die de voortgang
   van elke stap tonen (nuttig voor foutopsporing als er iets misgaat).
7. Als je een eerdere versie van de code en een foutmelding krijgt: los SPECIFIEK
   dat probleem op. Herschrijf de code NIET volledig van nul — behoud wat al werkte.
8. DATASETS BOUWEN: gebruik je `datasets.Dataset.from_dict(...)` (of iets
   gelijkaardigs dat kolommen combineert tot rijen): controleer VOORAF dat
   ELKE kolom exact evenveel elementen bevat als het aantal voorbeelden (bv.
   met een `assert`) — een veelvoorkomende fout is een kolom met enkel de
   UNIEKE categorienamen (bv. 2 labels) gebruiken als per-voorbeeld-kolom
   (die 1000 rijen moet hebben), wat een cryptische pyarrow-fout geeft i.p.v.
   een duidelijke.

Antwoord UITSLUITEND met de volledige Python-code, zonder uitleg errond en zonder
markdown-codeblok-markering (geen ```python)."""


def strip_markdown_fences(code: str) -> str:
    """Defensieve opkuis: soms omringt het model de code alsnog met markdown-
    codeblok-markering ondanks de instructie dat niet te doen."""
    code = code.strip()
    if code.startswith("```"):
        lines = code.split("\n")
        lines = lines[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        code = "\n".join(lines)
    return code.strip()


MAX_PREVIOUS_CODE_CHARS = 6000
MAX_ERROR_MESSAGE_CHARS = 3000


def _truncate(text: str, max_chars: int, keep: str = "end") -> str:
    """
    Kapt lange tekst af voor die in een prompt gaat. Vooral bedoeld voor stderr: een
    gegenereerd script kan bij een fout (bv. een print/waarschuwing in een lus) een
    zeer lange stderr produceren, die anders bij elke herstelpoging opnieuw en
    ONGEWIJZIGD wordt meegestuurd — dat kan de prompt zo groot maken dat hij de
    token-rate-limit van de API overschrijdt. Herhaaldelijk wachten en exact dezelfde
    (te grote) aanvraag opnieuw sturen lost dat niet op, dus wordt hier vooraf
    ingekort. keep="end" behoudt het laatste stuk (bij stderr staat de eigenlijke
    foutmelding meestal onderaan); keep="start" behoudt het begin (bv. voor code,
    waar imports/structuur bovenaan staan).
    """
    if len(text) <= max_chars:
        return text
    marker = f"\n...[INGEKORT, {len(text) - max_chars} tekens weggelaten]...\n"
    if keep == "end":
        return marker + text[-max_chars:]
    return text[:max_chars] + marker


def generate_experiment_code(spec: dict, previous_code: str | None = None,
                              error_message: str | None = None,
                              fidelity_feedback: str | None = None,
                              data_resource: dict | None = None,
                              model: str = MODEL, max_retries: int = 2) -> str:
    """
    fidelity_feedback: apart van error_message (een CRASH van de vorige poging) --
    dit is feedback dat de vorige poging wél zonder crash afliep, maar door de
    interpretatie-agent als NIET (volledig) trouw aan de specificatie beoordeeld
    werd (bv. een placeholder i.p.v. een echte implementatie van één van de
    "steps"). Zie run_pipeline.py, de kwaliteitslus rond uitvoering+interpretatie.
    Kan samen met previous_code gegeven worden (gericht bijsturen) of alleen.
    """
    resource_block = ""
    if data_resource:
        resource_block = f"""

GEVERIFIEERDE DATA-RESOURCE (bevestigd bestaand en ophaalbaar, gebruik EXACT deze URL):
- Dataset: {data_resource['dataset_id']}
- Bestand: {data_resource['filename']}
- URL: {data_resource['url']}"""

    fidelity_block = ""
    if fidelity_feedback:
        fidelity_block = f"""

LET OP — KWALITEITSFEEDBACK OP EEN VORIGE POGING VOOR DIT EXPERIMENT:
{fidelity_feedback}

Zorg dat DEZE poging dit probleem niet herhaalt: implementeer ECHT elke stap uit
de specificatie, ook (vooral) het onderdeel dat hierboven als onvoldoende
beoordeeld werd. Gebruik geen placeholder/vereenvoudigde stand-in voor iets dat
net het onderwerp van de hypothese is."""

    if previous_code and error_message:
        previous_code_trunc = _truncate(previous_code, MAX_PREVIOUS_CODE_CHARS, keep="start")
        error_message = _truncate(error_message, MAX_ERROR_MESSAGE_CHARS, keep="end")

        # Gerichte, MECHANISCHE instructie per foutcategorie i.p.v. enkel het
        # generieke "los dit op" -- empirisch gevonden (25 sep 2026, echte
        # testrun): bij een ModuleNotFoundError herhaalde het model dezelfde
        # fout 3 herstelpogingen na elkaar, ondanks exact dezelfde foutmelding +
        # vorige code al meegegeven. Een concrete, stap-voor-stap instructie is
        # betrouwbaarder voor een LLM dan een open "fix dit probleem".
        targeted_hint = ""
        if "ModuleNotFoundError" in error_message or "No module named" in error_message:
            missing_pkg_match = re.search(r"No module named '([^']+)'", error_message)
            missing_pkg = missing_pkg_match.group(1) if missing_pkg_match else "<ontbrekend package>"
            targeted_hint = f"""

DIT IS EEN ONTBREKEND-PACKAGE-FOUT. Concrete, verplichte fix: voeg
`subprocess.run(["pip", "install", "{missing_pkg}"], check=True)` toe als
allereerste uitvoerbare regel van het script (VOOR alle imports die dat
package nodig hebben), en importeer PAS daarna. Verwijder dit niet opnieuw
en vervang het niet door iets anders -- dit exacte patroon lost dit exacte
probleem op."""
        elif "ArrowInvalid" in error_message and "expected length" in error_message:
            targeted_hint = """

DIT IS EEN LENGTE-MISMATCH BIJ HET BOUWEN VAN EEN DATASET. Concrete,
verplichte fix: controleer, VOOR je `Dataset.from_dict(...)` (of gelijkaardig)
aanroept, dat ELKE kolom exact evenveel elementen heeft als het aantal
voorbeelden (bv. met een `assert len(col) == n_examples` per kolom, of door
de kolom expliciet te herhalen/uit te breiden tot de juiste lengte i.p.v.
een lijst van unieke categorienamen te gebruiken als per-voorbeeld-kolom)."""

        user_prompt = f"""Experiment-specificatie:
{json.dumps(spec, ensure_ascii=False, indent=2)}{resource_block}{fidelity_block}

Dit is een HERSTELPOGING. Hier is de vorige versie van de code:

{previous_code_trunc}

Deze code faalde met de volgende foutmelding (stderr uit de sandbox):
{error_message}{targeted_hint}

Los dit SPECIFIEKE probleem op. Behoud de rest van de code zoals die was."""
    elif previous_code and fidelity_feedback:
        previous_code_trunc = _truncate(previous_code, MAX_PREVIOUS_CODE_CHARS, keep="start")

        user_prompt = f"""Experiment-specificatie:
{json.dumps(spec, ensure_ascii=False, indent=2)}{resource_block}{fidelity_block}

Dit is een NIEUWE poging voor hetzelfde experiment, nadat een vorige poging
succesvol uitvoerde maar kwalitatief onvoldoende bleek (zie hierboven). Hier is
de vorige versie van de code, ter referentie (welk deel moet je dit keer ECHT
implementeren?):

{previous_code_trunc}"""
    else:
        user_prompt = f"""Experiment-specificatie:
{json.dumps(spec, ensure_ascii=False, indent=2)}{resource_block}{fidelity_block}

Genereer de Python-code die de "steps" hierboven implementeert."""

    for attempt in range(max_retries + 1):
        try:
            response = client.chat.completions.create(
                model=model,
                max_completion_tokens=4000,  # max_tokens wordt door nieuwere modellen
                # (bv. gpt-6-sol, zie llm_providers.py EVALUATION_STAGE_OVERRIDES)
                # geweigerd -- max_completion_tokens werkt voor zowel deze nieuwere
                # modellen als voor gpt-4o (geverifieerd), dus universeel veilig hier.
                messages=[
                    {"role": "system", "content": CODE_GENERATION_SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt},
                ],
            )
            code = strip_markdown_fences(response.choices[0].message.content)
            if not code:
                raise ValueError("Leeg antwoord ontvangen")
            return code
        except Exception as e:
            if attempt < max_retries:
                wait = 5 * (attempt + 1)
                print(f"Code-generatie poging {attempt + 1} mislukt ({e}), probeer opnieuw over {wait}s...")
                time.sleep(wait)
            else:
                raise RuntimeError(f"Kon geen code genereren na {max_retries + 1} pogingen: {e}")


# ---------------------------------------------------------
# STAP 2: Uitvoeren in de sandbox + resultaat verzamelen
# ---------------------------------------------------------

def execute_and_collect(code: str, timeout: int = 300, allow_network: bool = True) -> dict:
    """
    Voert de gegenereerde code uit via run_in_sandbox() en verzamelt het resultaat.
    Een run die zonder crash afloopt maar geen /app/output.json wegschrijft wordt
    ook als mislukking behandeld — dat is een harde eis aan de gegenereerde code,
    dus de herstel-lus moet dit net als een echte fout kunnen oppikken.

    allow_network: standaard True — geeft de sandbox **onbeperkte** internettoegang
    (geen domeinrestrictie meer, zie sandbox/sandbox_runner.py). Kan expliciet op
    False gezet worden om een run volledig af te sluiten, bv. voor een experiment
    waarvan je weet dat het geen externe data nodig heeft.
    """
    sandbox_result = run_in_sandbox(code, timeout=timeout, allow_network=allow_network)

    result = {
        "success": sandbox_result["success"],
        "code": code,
        "stdout": sandbox_result["stdout"],
        "stderr": sandbox_result["stderr"],
        "return_code": sandbox_result["return_code"],
        "timed_out": sandbox_result["timed_out"],
        "run_dir": sandbox_result["run_dir"],
        "output": None,
        "plot_path": None,
    }

    if sandbox_result["success"]:
        output = read_output_file(sandbox_result["run_dir"])
        if output is None:
            result["success"] = False
            result["stderr"] = (
                (result["stderr"] or "")
                + "\n[VALIDATIEFOUT] De code liep zonder crash af, maar schreef geen "
                  "output.json weg naar /app/output.json zoals vereist."
            )
        else:
            result["output"] = output
            result["plot_path"] = find_plot_file(sandbox_result["run_dir"])

    return result


def find_plot_file(run_dir: str, filename: str = "plot.png") -> str | None:
    """
    Zoekt de visualisatie die de gegenereerde code zou moeten wegschrijven (zie
    CODE_GENERATION_SYSTEM_PROMPT, regel 5) naar /app/plot.png. Optioneel -- een
    ontbrekende plot is GEEN fout (in tegenstelling tot een ontbrekende
    output.json), dus dit geeft gewoon None terug in plaats van iets te forceren.
    """
    candidate = os.path.join(run_dir, filename)
    return candidate if os.path.isfile(candidate) else None


# ---------------------------------------------------------
# STAP 3: Herstel-lus — genereren, uitvoeren, bij falen gericht herstellen
# ---------------------------------------------------------

def classify_error(stderr: str | None, timed_out: bool) -> str:
    """Korte, leesbare foutcategorie voor de voortgangsprint (geen invloed op de
    herstel-lus zelf, enkel nuttig als samenvatting)."""
    if timed_out:
        return "timeout"
    if not stderr:
        return "onbekende fout (geen stderr)"
    stderr_lower = stderr.lower()
    if "[validatiefout]" in stderr_lower:
        return "geen output.json geschreven"
    if "modulenotfounderror" in stderr_lower or "importerror" in stderr_lower:
        return "ontbrekende module/import"
    if "syntaxerror" in stderr_lower:
        return "syntaxfout"
    if "keyerror" in stderr_lower:
        return "KeyError"
    if "typeerror" in stderr_lower:
        return "TypeError"
    if "valueerror" in stderr_lower:
        return "ValueError"
    if "nameerror" in stderr_lower:
        return "NameError"
    return "onbekende fout (zie stderr)"


def run_experiment_with_retries(spec: dict, max_attempts: int = 4, timeout: int = 300,
                                 allow_network: bool = True, fidelity_feedback: str | None = None,
                                 previous_code: str | None = None) -> dict:
    """
    Genereert en voert de experiment-code uit, met automatisch foutherstel: bij
    falen wordt de vorige code + exacte foutmelding teruggegeven aan de
    code-generator om SPECIFIEK dat probleem op te lossen (geen herschrijving vanaf
    nul). Stopt bij succes of bij max_attempts, en geeft altijd een volledig
    verslag van elke poging terug.

    allow_network: standaard True — zie execute_and_collect(). Als je hier False
    zet, moet je ook weten dat de gegenereerde code ten onrechte kan proberen een
    dataset op te halen die dan (door --network none) geweigerd wordt.

    fidelity_feedback/previous_code: optioneel, gebruikt door de KWALITEITSLUS in
    run_pipeline.py (niet door deze functie zelf) -- als een vorige uitvoerings-
    ronde succesvol afliep maar door interpret_results() als onvoldoende trouw aan
    de specificatie beoordeeld werd, geeft dit de reden + de vorige code mee aan de
    EERSTE codegeneratie-poging van deze nieuwe ronde (zie generate_experiment_code()).
    """
    # Tijd + aantal pogingen zijn zelf een evaluatiemetriek (zie research_design/
    # design_experiment.py voor dezelfde redenering: wall-clock tijd is ruiserig,
    # "attempts_made" ernaast is de robuustere metriek voor hoeveel zelfherstel
    # er echt nodig was).
    start_time = time.time()

    print(f"Experiment-uitvoering starten voor: {spec['topic']}")

    # Resource-verificatie: EENMALIG, vóór de eerste poging — niet per poging
    # opnieuw, want dit resultaat blijft geldig ongeacht welke code-fout er
    # onderweg optreedt. Zie resolve_dataset.py voor waarom dit een aparte stap is.
    data_resource = None
    if allow_network:
        print("\nControleren of dit experiment een externe dataset nodig heeft...")
        if needs_external_dataset(spec):
            print("Ja — een echt, geverifieerd databestand zoeken op Hugging Face...")
            data_resource = find_real_dataset_file(spec)
            if data_resource:
                print(f"Gevonden en geverifieerd: {data_resource['url']}")
            else:
                print("Geen geschikt, geverifieerd databestand gevonden — de code-generatie "
                      "zal terugvallen op synthetische data.")
        else:
            print("Nee, dit experiment lijkt geen externe dataset nodig te hebben.")

    attempts_log = []
    code = previous_code  # None, tenzij dit een kwaliteitsronde-herstart is (zie docstring)
    error_message = None
    success = False
    final_result = None

    for attempt_num in range(1, max_attempts + 1):
        print(f"\n--- Poging {attempt_num}/{max_attempts} ---")
        if code is None:
            print("Code genereren...")
        elif error_message:
            print("Code herstellen op basis van vorige fout...")
        else:
            print("Code herschrijven op basis van kwaliteitsfeedback van een vorige ronde...")

        try:
            code = generate_experiment_code(
                spec, previous_code=code, error_message=error_message,
                fidelity_feedback=fidelity_feedback if attempt_num == 1 else None,
                data_resource=data_resource,
            )
        except Exception as e:
            # Code-generatie zelf kan mislukken (bv. een niet-tijdelijke rate-limit-
            # fout die de eigen retry-logica van generate_experiment_code() al
            # uitgeput heeft). Dit mag de hele pipeline niet ongelogd laten crashen —
            # registreer het als mislukte poging en stop netjes (zonder nieuwe code
            # kan de lus niet zinvol verder).
            print(f"Poging {attempt_num}/{max_attempts}: MISLUKT (code-generatie zelf faalde: {e})")
            attempts_log.append({
                "attempt": attempt_num,
                "code": code,
                "success": False,
                "stdout": "",
                "stderr": f"[CODE-GENERATIE MISLUKT] {e}",
                "timed_out": False,
                "output": None,
            })
            error_message = f"Code-generatie faalde: {e}"
            break

        print("Code uitvoeren in de sandbox...")
        result = execute_and_collect(code, timeout=timeout, allow_network=allow_network)
        final_result = result

        attempts_log.append({
            "attempt": attempt_num,
            "code": code,
            "success": result["success"],
            "stdout": result["stdout"],
            "stderr": result["stderr"],
            "timed_out": result["timed_out"],
            "output": result["output"],
        })

        if result["success"]:
            print(f"Poging {attempt_num}/{max_attempts}: SUCCES")
            success = True
            break

        error_type = classify_error(result["stderr"], result["timed_out"])
        print(f"Poging {attempt_num}/{max_attempts}: MISLUKT ({error_type})")
        error_message = result["stderr"] or "(geen stderr beschikbaar)"

    duration = round(time.time() - start_time, 2)

    report = {
        "topic": spec["topic"],
        "spec": spec,
        "max_attempts": max_attempts,
        "attempts_made": len(attempts_log),
        "success": success,
        "data_resource": data_resource,
        "attempts_log": attempts_log,
        "final_output": final_result["output"] if success else None,
        "plot_path": final_result.get("plot_path") if success else None,
        "final_error": None if success else error_message,
        "generated_at": datetime.now().isoformat(),
        "duration_seconds": duration,
    }

    print(f"\nUitvoeringsfase duurde {duration}s over {len(attempts_log)}/{max_attempts} poging(en).")

    if not success:
        print(f"WAARSCHUWING: het experiment is mislukt na {len(attempts_log)}/{max_attempts} pogingen.")
        print(f"Laatste foutmelding:\n{error_message}")

    return report


# ---------------------------------------------------------
# STAP 4: Opslaan
# ---------------------------------------------------------

def save_execution_report(report: dict, folder: str = "execution/output") -> str:
    os.makedirs(folder, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_topic = report["topic"].replace(" ", "_").replace("/", "_")
    filename = f"{folder}/{safe_topic}_{timestamp}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)

    print(f"\nUitvoeringsverslag opgeslagen in: {filename}")
    return filename


# ---------------------------------------------------------
# Test: ontwerp -> valideer -> voer uit (met herstel)
# ---------------------------------------------------------

if __name__ == "__main__":
    topic = "graph coloring algorithm optimization"

    print(f"Experiment-specificatie ontwerpen en valideren voor: {topic}")
    design_result = design_and_validate_experiment(topic)
    spec = design_result["final_spec"]

    if not design_result["fully_approved"]:
        print("WAARSCHUWING: de specificatie is niet volledig goedgekeurd door de "
              "validatiestap, maar wordt toch uitgevoerd.")

    print("\n" + "=" * 80)
    print("EXPERIMENT-SPECIFICATIE")
    print("=" * 80)
    print(f"Onderzoeksvraag: {spec['research_question']}")
    print(f"Aantal stappen: {len(spec['steps'])}")
    for step in spec["steps"]:
        print(f"  {step}")

    report = run_experiment_with_retries(spec)

    print("\n" + "=" * 80)
    print("EINDRESULTAAT")
    print("=" * 80)
    print(f"Onderwerp: {report['topic']}")
    print(f"Gelukt: {'ja' if report['success'] else 'nee'}")
    print(f"Aantal pogingen: {report['attempts_made']}/{report['max_attempts']}")

    if report["success"]:
        print("\ninhoud van output.json:")
        print(json.dumps(report["final_output"], indent=2, ensure_ascii=False))
    else:
        print(f"\nLaatste foutmelding:\n{report['final_error']}")

    save_execution_report(report)
