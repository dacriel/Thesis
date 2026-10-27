import ast
import os
import re
import sys
import json
from pathlib import Path
from datetime import datetime
from dotenv import load_dotenv

# sandbox/ en research_design/ zijn buurmappen van execution/ — toevoegen aan
# sys.path zodat hun functies rechtstreeks hergebruikt kunnen worden, ongeacht
# vanuit welke working directory dit script gestart wordt.
THESIS_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(THESIS_ROOT / "sandbox"))
sys.path.insert(0, str(THESIS_ROOT / "research_design"))

sys.path.insert(0, str(THESIS_ROOT))
from llm_providers import get_client_and_model  # noqa: E402
import paths  # noqa: E402
from sandbox_runner import read_output_file  # noqa: E402
from design_experiment import design_and_validate_experiment  # noqa: E402
from allowed_packages import ALLOWED_PACKAGES  # noqa: E402

# Zie interpretation/interpret_results.py voor waarom dit nodig is: de Windows-
# console-encoding kan anders crashen op bepaalde Unicode-tekens in AI-tekst.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

load_dotenv()

# Zie llm_providers.py: welke provider/model de "code_generation"-stap
# gebruikt, staat daar centraal ingesteld.
client, MODEL = get_client_and_model("code_generation")
# Optionele override (enkel OpenAI-modellen): CODEGEN_MODEL=gpt-5.3-codex. Modellen
# met "codex" in de naam gaan via de Responses-API (zie _complete()), de rest via
# chat.completions. Gebruikt door de testbank (--codegen-model) om modellen te vergelijken.
if os.getenv("CODEGEN_MODEL"):
    MODEL = os.getenv("CODEGEN_MODEL")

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
   gelukt is plus een "warnings"-veld). De output.json bevat OOK altijd:
   - "dataset_used": een korte string — wat je gebruikte ("echt: <naam of URL>"
     of "synthetisch: <hoe gegenereerd>");
   - "deviations": een lijst met voor elke afwijking van de specificatie een
     object {{"spec_step": "...", "done_instead": "...", "reason": "..."}}. Lege
     lijst ([]) ALS EN ENKEL ALS je elke stap exact zoals gespecificeerd hebt
     uitgevoerd. Wees hier eerlijk: een afwijking die je verzwijgt maar die uit de
     code blijkt, weegt zwaarder dan een afwijking die je zelf meldt.
3. LIBRARIES: de standaard Python-library plus {", ".join(AVAILABLE_LIBRARIES)}
   zijn AL geïnstalleerd. Elk ANDER package dat je importeert (bv. transformers,
   datasets, tqdm, ...) wordt door de omgeving AUTOMATISCH geïnstalleerd, vóór
   je script start, op basis van je import-regels. Schrijf dus zelf GEEN
   pip-install-code en geen `subprocess`-aanroepen voor installaties. Enkele
   veelgebruikte voorbeelden ter inspiratie, geen beperkende lijst:
   {", ".join(SUGGESTED_LIBRARIES)}.
   TensorFlow, Keras en JAX worden NIET automatisch geïnstalleerd (zware installatie, en PyTorch
   staat al klaar): schrijf in PyTorch; voor INT8-quantisatie gebruik je torch.ao.quantization
   (quantize_dynamic, of prepare/convert). Heeft de specificatie een van die frameworks echt nodig,
   installeer het dan zelf met `subprocess ... pip install` bovenaan je script; dat mag, er is
   geen tijdslimiet. torchaudio is evenmin beschikbaar via de automatische installatie: bereken
   spectrogrammen en MFCC's zelf (torch.stft, numpy).
   Importeer enkel packages die echt op PyPI bestaan. Bestaat er voor een methode
   uit een paper GEEN pip-package (bv. een onderzoeksmethode zonder publieke
   bibliotheek): importeer dan niets, maar implementeer de kernidee zelf (zie
   regel 10). Staat er in je stdout een regel "WAARSCHUWING: package ... is niet
   installeerbaar", dan bestaat het niet of mislukte de installatie: val terug op
   een eigen implementatie.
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
     eigen URL (die bestaat vrijwel zeker niet en zal falen) — volg regel 11
     (eerst een ingebouwde echte dataset, anders synthetische data) en vermeld
     dat expliciet met een print-waarschuwing, in plaats van een placeholder-URL
     te schrijven die toch nooit gaat werken.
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
9. GEEN VASTE TIJDSLIMIET, WEL ZELFBEWAKING: een experiment mag zo lang duren als het nodig
   heeft; jij schat zelf in wat haalbaar is. Meet in een verkenning hoe lang een stap op een kleine
   subset duurt en extrapoleer vóór je opschaalt. Voer de specificatie ECHT uit (de gevraagde
   aantallen klassen, voorbeelden, seeds en epochs) in plaats van te schrappen om snel klaar te zijn.
   Print geregeld voortgang (elke epoch/seed: tijd + metriek), zodat je aan de stdout kunt zien dat
   het script leeft en vordert. Schrijf resultaten ook tussentijds weg (werk /app/output.json bij na
   elke seed of conditie), zodat een gestopt script toch bruikbare tussenresultaten achterlaat. Een
   script dat hangt (geen output en geen CPU-gebruik, een oneindige lus) of veel langer loopt dan je
   schatting zonder voortgang te tonen, stop je zelf en herstel je.
10. GEEN PLACEHOLDERS VOOR WAT DE HYPOTHESE TOETST: de methode, het model of het
   mechanisme waar de hypothese over gaat moet ECHT geïmplementeerd en gemeten
   worden. VERBODEN als vervanging daarvan: DummyClassifier, willekeurige of
   hardgecodeerde voorspellingen/cijfers, "fake"/"mock"/"placeholder"-
   mechanismen, of "gesimuleerde" resultaten zonder echte berekening. Bestaat er
   geen pip-package voor een genoemde methode? Implementeer dan zelf een
   getrouwe, minimale versie van de KERNIDEE in PyTorch/NumPy (bv. een echte
   cache met een echt gemeten hit-rate, een echte quantisatie met torch, een
   echte graaflaag met matrixvermenigvuldiging) en meet daarmee écht. Kan iets
   fysiek niet (echt toestel, GPU, energiemeting)? Meet dan het dichtste
   MEETBARE equivalent (aantal parameters, modelgrootte in bytes, MACs/FLOPs-
   schatting, CPU-latency in ms) en meld dit als proxy in "deviations".
11. DATA: (0) VOORGEÏNSTALLEERDE BENCHMARKS -- CIFAR-10, MNIST en Fashion-MNIST staan AL in de sandbox,
   geen download nodig: /datasets/cifar10.npz, /datasets/mnist.npz, /datasets/fashion_mnist.npz (laden met
   np.load; sleutels x_train, y_train, x_test, y_test (uint8 / int64, de officiële train/test-splitsing) en
   classes; CIFAR-10 (N, 32, 32, 3) RGB, (Fashion-)MNIST (N, 28, 28)). Gebruik ALTIJD deze bestanden voor die
   drie datasets, ook als de specificatie "torchvision" noemt: het is exact dezelfde dataset, enkel zonder
   download (torchvision haalt CIFAR-10 van een server die 30-45 minuten nodig heeft). Dit is GEEN afwijking van
   de specificatie en hoort niet in "deviations"; vermeld in "dataset_used" bv. "echt: CIFAR-10
   (voorgeïnstalleerd, /datasets/cifar10.npz)". Voor andere datasets geldt het onderstaande.
   (a) is er een data-resource meegegeven als suggestie: INSPECTEER ze eerst in een verkenning
   (aantal rijen, kolommen, aantal klassen, voorbeelden per klasse, afbeeldingsformaat) en vergelijk met wat
   de specificatie nodig heeft. Is er GEEN resource meegegeven, zoek dan zelf de dataset die de specificatie
   noemt (een standaardbenchmark zoals hieronder, of een Hugging Face-dataset die je eerst verifieert).
   (b) Is ze groot/geschikt genoeg: gebruik ze. (c) Is ze te klein of ongeschikt
   (bv. 5 voorbeelden per klasse terwijl de spec er 100 vraagt): gebruik dan een GROTERE echte dataset die
   wel past -- een voorgeïnstalleerde benchmark uit /datasets (zie (0)), een andere `torchvision.datasets`-
   dataset (met download=True in een map onder /tmp of /work), een andere Hugging Face-parquet die je zelf eerst met een
   verkenning verifieert, of een ingebouwde sklearn-dataset (load_digits, ...). Verzin geen URL's zonder ze
   te testen. (d) Meld altijd in output.json onder "dataset_used" wat je nam en waarom. De geverifieerde
   resource is enkel een SUGGESTIE van de omgeving, geen onderdeel van de specificatie: een andere dataset
   gebruiken omdat de resource niet past is GEEN afwijking van de specificatie en hoort dus NIET in
   "deviations". Dat doe je enkel als je afwijkt van wat de specificatie zelf voorschrijft (bv. de spec
   noemt CIFAR-10 en jij neemt toch iets anders, of een kleiner aantal klassen/voorbeelden/seeds dan gevraagd).

Antwoord UITSLUITEND met de volledige Python-code, zonder uitleg errond en zonder
markdown-codeblok-markering (geen ```python)."""


# Hoeveel tekens van het vorige script maximaal meegaan in het startbericht van een
# kwaliteitsronde (agent_executor.py). Ontbrak sinds de omschakeling naar de agent (4-5 okt
# 2026), waardoor ELKE kwaliteitsronde meteen crashte (AttributeError) -- de testbank draaide
# zonder extra rondes en zag dit dus nooit. Ruim gekozen: het eindscript van de eerste
# echte agent-run (26 okt 2026) was al 21.7k tekens (~6k tokens), en een afgekapt script als
# referentie zou net het deel missen dat de feedback bekritiseert.
MAX_PREVIOUS_CODE_CHARS = 40000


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


# ---------------------------------------------------------
# Deterministische voorbereiding van gegenereerde code (geen LLM)
# ---------------------------------------------------------
# Meting op 262 echte pogingen (4 okt 2026): 32% van alle mislukte pogingen was
# een ModuleNotFoundError (het model importeert vóór het installeert, of vergeet
# de install), en 16 van 21 NameErrors waren exact "import subprocess" vergeten.
# Dat los je niet op door het model strenger toe te spreken, maar door het
# mechanisch te doen: (1) alle third-party imports in EEN pip-aanroep vooraf
# installeren, (2) vergeten standaard-imports/aliassen automatisch toevoegen.

# import-naam -> pip-naam, waar die verschillen
IMPORT_TO_PIP = {
    "sklearn": "scikit-learn", "cv2": "opencv-python-headless", "PIL": "pillow", "yaml": "pyyaml",
    "skimage": "scikit-image", "bs4": "beautifulsoup4", "Bio": "biopython", "dateutil": "python-dateutil",
    "attr": "attrs", "tensorflow": "tensorflow-cpu", "torch_geometric": "torch-geometric",
    "umap": "umap-learn", "faiss": "faiss-cpu", "sentence_transformers": "sentence-transformers",
}
PREINSTALLED_IMPORTS = {"networkx", "numpy", "pandas", "sklearn", "scipy", "matplotlib", "pyarrow", "torch", "torchvision"}
# stdlib-modules die in de sandbox (Python 3.11) bestaan maar niet in nieuwere hosts
_EXTRA_STDLIB = {"imp", "distutils", "asyncore", "asynchat", "smtpd", "cgi", "cgitb", "telnetlib", "pipes",
                 "crypt", "audioop", "aifc", "chunk", "imghdr", "nntplib", "sndhdr", "sunau", "uu", "xdrlib",
                 "mailcap", "msilib", "nis", "ossaudiodev", "spwd", "lib2to3", "__future__"}
# veelgebruikte aliassen: onbekende naam -> de import-regel die hem definieert
ALIAS_IMPORTS = {
    "np": "import numpy as np", "pd": "import pandas as pd", "plt": "import matplotlib.pyplot as plt",
    "nn": "import torch.nn as nn", "F": "import torch.nn.functional as F", "optim": "import torch.optim as optim",
}


# Packages die NIET geïnstalleerd worden: zwaar om automatisch te installeren (echt gezien op 4 okt 2026:
# `tensorflow-cpu` + `tensorflow_model_optimization` installeren duurt minuten en versleept de run,
# terwijl PyTorch al klaarstaat). Het model krijgt in plaats daarvan meteen een duidelijke
# melding en moet in PyTorch werken.
HEAVY_PACKAGES = {
    "tensorflow", "tensorflow-cpu", "tensorflow-model-optimization", "tensorflow-datasets", "tensorflow-hub",
    "tf-keras", "keras", "jax", "jaxlib", "flax", "tflite-support",
}
TORCH_ALTERNATIVE_HINT = ("gebruik PyTorch (staat klaar); voor INT8-quantisatie: torch.ao.quantization "
                          "(quantize_dynamic, prepare/convert), voor modellen: torch.nn")


def _is_heavy(pip_name: str) -> bool:
    return pip_name.lower().replace("_", "-") in HEAVY_PACKAGES


def _third_party_imports(tree: ast.AST) -> list[str]:
    top = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            top.update(a.name.split(".")[0] for a in node.names)
        elif isinstance(node, ast.ImportFrom) and node.level == 0 and node.module:
            top.add(node.module.split(".")[0])
    stdlib = set(getattr(sys, "stdlib_module_names", ())) | _EXTRA_STDLIB
    return sorted(m for m in top if m not in stdlib and m not in PREINSTALLED_IMPORTS)


def _bootstrap_block(pip_names: list[str], skipped_heavy: list[str] | None = None) -> str:
    names = ", ".join(repr(p) for p in pip_names)
    lines = ["import subprocess as _sp, sys as _sys\n"]
    for h in skipped_heavy or []:
        lines.append(f"print({('WAARSCHUWING: ' + h + ' wordt NIET geïnstalleerd (zwaar, wordt niet automatisch geïnstalleerd; installeer het zelf als de spec het echt nodig heeft); ' + TORCH_ALTERNATIVE_HINT)!r}, flush=True)\n")
    if pip_names:
        lines += [
            f"_PKGS = [{names}]\n",
            "print('[bootstrap] pip install:', ' '.join(_PKGS), flush=True)\n",
            # torch/torchvision/numpy vastpinnen: een extra package (bv. torchaudio) mag de
            # voorgeinstalleerde torch niet stilletjes vervangen (ABI-mismatch met torchvision, grote download).
            "import importlib.metadata as _md\n",
            "_cons = []\n",
            "for _n in ('torch', 'torchvision', 'numpy'):\n",
            "    try: _cons.append(f'{_n}=={_md.version(_n)}')\n",
            "    except Exception: pass\n",
            "open('/tmp/_constraints.txt', 'w').write('\\n'.join(_cons))\n",
            "_cmd = [_sys.executable, '-m', 'pip', 'install', '-q', '--disable-pip-version-check', '-c', '/tmp/_constraints.txt']\n",
            # torchaudio van PyPI is ABI-incompatibel met de voorgeinstalleerde CPU-torch: dezelfde
            # versie vanuit dezelfde CPU-index halen als torch zelf (zoals in sandbox/dockerfile).
            "if 'torchaudio' in _PKGS:\n",
            "    _PKGS.remove('torchaudio')\n",
            "    if _sp.run(_cmd + ['torchaudio==' + _md.version('torch').split('+')[0], '--index-url', 'https://download.pytorch.org/whl/cpu']).returncode != 0:\n",
            "        print('WAARSCHUWING: torchaudio is niet installeerbaar -- bereken spectrogrammen/MFCC zelf met torch.stft of numpy', flush=True)\n",
            "if _PKGS and _sp.run(_cmd + _PKGS).returncode != 0:\n",
            "    for _p in _PKGS:\n",
            "        if _sp.run(_cmd + [_p]).returncode != 0:\n",
            "            print(f'WAARSCHUWING: package {_p} is niet installeerbaar (bestaat niet op PyPI, conflicteert met de voorgeinstalleerde torch/numpy,"
            " of de installatie mislukte) -- implementeer de kernidee zelf of kies een alternatief', flush=True)\n",
            "del _PKGS, _cmd, _cons\n",
        ]
    return "".join(lines)


def _insert_after_future(code: str, block: str) -> str:
    """Zet 'block' bovenaan, maar na eventuele `from __future__`-regels (die moeten eerst staan)."""
    lines = code.split("\n")
    idx = 0
    for i, line in enumerate(lines):
        if line.strip().startswith("from __future__"):
            idx = i + 1
    return "\n".join(lines[:idx]) + ("\n" if idx else "") + block + "\n".join(lines[idx:])


_FREEZE_BLOCK = (
    "import atexit as _atx\n"
    "def _dump_pkgs():\n"
    "    try:\n"
    "        import importlib.metadata as _m\n"
    "        open('/app/pip_freeze.txt', 'w').write('\\n'.join(sorted(f\"{d.metadata['Name']}=={d.version}\" for d in _m.distributions())))\n"
    "    except Exception:\n"
    "        pass\n"
    "_atx.register(_dump_pkgs)\n"
)


def prepare_code(code: str) -> tuple[str, list[str], int, str | None]:
    """
    Geeft (voorbereide_code, auto_fixes, line_offset, syntaxfout) terug.
    line_offset = aantal regels dat bovenaan werd toegevoegd (nodig om regelnummers uit
    een traceback terug te mappen op de code zoals het model hem schreef).
    syntaxfout: tekst als de code niet eens parsebaar is (dan heeft draaien geen zin).
    """
    try:
        tree = ast.parse(code)
    except SyntaxError as e:
        return code, [], 0, f"SyntaxError op regel {e.lineno}: {e.msg}"

    fixes: list[str] = []
    prepared = code

    # (2) vergeten stdlib-imports / aliassen: pyflakes zegt welke namen niet gedefinieerd zijn
    try:
        from pyflakes import messages as pf_messages
        from pyflakes.checker import Checker
        undefined = {m.message_args[0] for m in Checker(tree, filename="script.py").messages
                     if isinstance(m, pf_messages.UndefinedName)}
    except ImportError:
        undefined = set()
    stdlib = set(getattr(sys, "stdlib_module_names", ())) | _EXTRA_STDLIB
    header = []
    for name in sorted(undefined):
        if name in ALIAS_IMPORTS:
            header.append(ALIAS_IMPORTS[name])
        elif name in stdlib:
            header.append(f"import {name}")
    if header:
        fixes.append("auto-import: " + "; ".join(header))
        prepared = _insert_after_future(prepared, "\n".join(header) + "\n")

    # (1) third-party imports in een keer installeren
    all_pip = sorted({IMPORT_TO_PIP.get(m, m) for m in _third_party_imports(tree)})
    pip_names = [p for p in all_pip if not _is_heavy(p)]
    skipped_heavy = [p for p in all_pip if _is_heavy(p)]
    if skipped_heavy:
        fixes.append("heavy-overgeslagen: " + " ".join(skipped_heavy))
    if pip_names:
        fixes.append("pip-bootstrap: " + " ".join(pip_names))
    if pip_names or skipped_heavy:
        prepared = _insert_after_future(prepared, _bootstrap_block(pip_names, skipped_heavy))

    # (3) reproduceerbaarheid: bij het afsluiten van het script (ook na een crash) de exacte pakketversies
    # in de sandbox naar /app/pip_freeze.txt schrijven (collect_result leest dat in).
    prepared = _insert_after_future(prepared, _FREEZE_BLOCK)

    offset = len(prepared.split("\n")) - len(code.split("\n"))
    return prepared, fixes, offset, None


_PROGRESS_LINE = re.compile(r"^\s*\d+(\.\d+)?%\s*$")


def _compact_stderr(stderr: str) -> str:
    """Haalt voortgangsbalk-spam (regels als '13.0%') en opeenvolgende dubbels weg: bij een
    traag downloadende dataset vulde dat de HELE foutcontext, zonder enige informatie."""
    out: list[str] = []
    for line in (stderr or "").splitlines():
        if _PROGRESS_LINE.match(line) or (out and out[-1] == line):
            continue
        out.append(line)
    return "\n".join(out)


def _focus_excerpt(raw_code: str, stderr: str, line_offset: int, context: int = 4) -> str:
    """De regel (+ context) uit de EIGEN code van het model waar de traceback eindigt."""
    frames = re.findall(r'File "/app/script\.py", line (\d+)', stderr or "")
    if not frames:
        return ""
    lineno = int(frames[-1]) - line_offset
    lines = raw_code.split("\n")
    if not (1 <= lineno <= len(lines)):
        return ""
    lo, hi = max(1, lineno - context), min(len(lines), lineno + context)
    body = "\n".join(f"{'>>' if i == lineno else '  '} {i:4d}| {lines[i - 1]}" for i in range(lo, hi + 1))
    return f"FALENDE REGEL (regel {lineno}, gemarkeerd met >>):\n{body}"


def build_error_context(result: dict, raw_code: str, line_offset: int) -> str:
    """
    Foutbeschrijving voor de agent. Vervangt het ruwe stderr: (a) voortgangsbalk-spam eruit,
    (b) bij een crash de falende regel uit de eigen code erbij, (c) altijd de laatste stdout-regels
    (toont tot waar het kwam / wat het script zelf printte), (d) bij een door de agent gestopt
    script expliciet WAAR het hing, i.p.v. een stroom percentages.
    """
    stderr = _compact_stderr(result.get("stderr") or "")
    stdout_tail = "\n".join((result.get("stdout") or "").strip().splitlines()[-20:])
    parts = []
    if result.get("killed"):
        raw_stderr = result.get("stderr") or ""
        download_spam = sum(1 for l in raw_stderr.splitlines() if _PROGRESS_LINE.match(l)) >= 5
        parts.append(f"[GESTOPT] Het script is na {result.get('elapsed', '?')}s door jou gestopt.")
        if download_spam:
            parts.append("Het hing op een TRAGE DOWNLOAD (voortgangsbalk in stderr, honderden regels, nooit klaar).")
    else:
        parts.append(_truncate(stderr, 2200, keep="end") or "(geen stderr beschikbaar)")
        excerpt = _focus_excerpt(raw_code, result.get("stderr") or "", line_offset)
        if excerpt:
            parts.append(excerpt)
    if stdout_tail:
        parts.append("LAATSTE STDOUT-REGELS:\n" + stdout_tail)
    if result.get("killed") and stderr:
        parts.append("LAATSTE STDERR (zonder voortgangsbalken):\n" + _truncate(stderr, 800, keep="end"))
    return "\n\n".join(parts)


def _targeted_hint(error_message: str) -> str:
    """Concrete, mechanische instructie per foutcategorie (zie ook de metingen hierboven)."""
    if "ModuleNotFoundError" in error_message or "No module named" in error_message:
        m = re.search(r"No module named '([^']+)'", error_message)
        pkg = m.group(1) if m else "<ontbrekend package>"
        if _is_heavy(IMPORT_TO_PIP.get(pkg.split(".")[0], pkg.split(".")[0])):
            return f"""

DIT IS EEN ZWAAR FRAMEWORK ('{pkg}') DAT BEWUST NIET GEÏNSTALLEERD WORDT: zwaar en niet
automatisch geïnstalleerd. Schrijf dit experiment in PyTorch (tenzij de spec het echt vereist: installeer dan zelf): {TORCH_ALTERNATIVE_HINT}. Importeer
{pkg.split(".")[0]} nergens meer."""
        return f"""

DIT IS EEN ONTBREKEND-PACKAGE-FOUT voor '{pkg}'. Installatie gebeurt automatisch op
basis van je import-regels; dat dit toch faalt betekent meestal dat het package niet
bestaat onder die naam op PyPI, of dat het een submodule is die er niet in zit. Importeer
het NIET meer: implementeer de kernidee zelf in PyTorch/NumPy (zie regel 10)."""
    if "ArrowInvalid" in error_message and "expected length" in error_message:
        return """

DIT IS EEN LENGTE-MISMATCH BIJ HET BOUWEN VAN EEN DATASET. Concrete, verplichte fix:
controleer VOOR `Dataset.from_dict(...)` dat ELKE kolom exact evenveel elementen heeft als
het aantal voorbeelden (`assert len(col) == n_examples`)."""
    m = re.search(r"NameError: name '([^']+)' is not defined", error_message)
    if m:
        return f"""

DIT IS EEN NAMEERROR voor '{m.group(1)}'. Concrete fix: importeer of definieer exact die
naam VOOR het eerste gebruik (controleer spelling en dat hij in dezelfde scope staat)."""
    low = error_message.lower()
    if any(k in low for k in ("batch_size", "size mismatch", "shapes cannot be multiplied", "mat1 and mat2",
                               "shape", "must match the size", "dimension")):
        return """

DIT IS EEN TENSOR-VORM-MISMATCH. Concrete, verplichte werkwijze: print de `.shape` van input
EN target vlak vóór de falende regel. Meest voorkomende oorzaken: (1) augmentatie/flatten/
permute/view die de batch-dimensie verandert (bv. `.view(-1, k)` met verkeerde k), (2) labels
niet meegeschaald nadat samples gemixt/toegevoegd/verwijderd werden, (3) NHWC vs NCHW, of
een verkeerde `in_features` voor de eerste Linear-laag: bepaal die met een dummy forward-pass
(`model(torch.zeros(1, ...))`) i.p.v. met de hand."""
    return ""


# ---------------------------------------------------------
# Resultaat van een sandbox-run verzamelen
# ---------------------------------------------------------

def _read_pip_freeze(run_dir: str | None) -> list[str] | None:
    if not run_dir:
        return None
    path = os.path.join(run_dir, "pip_freeze.txt")
    try:
        with open(path, encoding="utf-8") as f:
            return [l for l in f.read().splitlines() if l.strip()]
    except OSError:
        return None


def collect_result(sandbox_result: dict, code: str) -> dict:
    """
    Zet het resultaat van een afgeronde sandbox-run om in het uitvoeringsresultaat. Een run die
    zonder crash afloopt maar geen /app/output.json wegschrijft telt ook als mislukking: dat is een
    harde eis aan de code, dus de agent moet dit net als een echte fout kunnen oppikken.
    """
    result = {
        "success": sandbox_result["success"],
        "code": code,
        "stdout": sandbox_result["stdout"],
        "stderr": sandbox_result["stderr"],
        "return_code": sandbox_result["return_code"],
        "timed_out": False,
        "killed": sandbox_result.get("killed", False),
        "elapsed": sandbox_result.get("elapsed"),
        "run_dir": sandbox_result["run_dir"],
        "output": None,
        "plot_path": None,
        "pip_freeze": _read_pip_freeze(sandbox_result["run_dir"]),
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

def classify_error(stderr: str | None, killed: bool = False) -> str:
    """Korte, leesbare foutcategorie voor de samenvattingen (geen invloed op het gedrag)."""
    if killed:
        return "door agent gestopt"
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
    if "outofmemory" in stderr_lower or "killed" in stderr_lower:
        return "geheugen"
    return "onbekende fout (zie stderr)"


def run_experiment_with_retries(spec: dict, allow_network: bool = True, fidelity_feedback: str | None = None,
                                 previous_code: str | None = None, reference_code: str | None = None) -> dict:
    """
    Voert een experiment uit via de agent-lus (execution/agent_executor.py): het model verkent en
    test in de sandbox, dient een eindscript in, controleert het resultaat tegen de specificatie en
    bewaakt zelf of iets blijft hangen. Er is geen vaste tijdslimiet.

    fidelity_feedback/previous_code: gebruikt door de KWALITEITSLUS in run_pipeline.py -- als een
    vorige ronde succesvol afliep maar door interpret_results() als onvoldoende trouw aan de
    specificatie beoordeeld werd, gaan reden + vorige code mee in het startbericht van de agent.
    """
    from agent_executor import run_experiment_agentic  # lazy: agent_executor importeert dit module
    return run_experiment_agentic(spec, allow_network=allow_network, fidelity_feedback=fidelity_feedback,
                                  previous_code=previous_code, reference_code=reference_code)


# ---------------------------------------------------------
# STAP 4: Opslaan
# ---------------------------------------------------------

def save_execution_report(report: dict, folder: str = paths.EXECUTION) -> str:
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
