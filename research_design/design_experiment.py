import os
import sys
import json
import time
from datetime import datetime
from dotenv import load_dotenv

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from llm_providers import get_client_and_model  # noqa: E402
import paths  # noqa: E402

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "sandbox"))
from allowed_packages import ALLOWED_PACKAGES  # noqa: E402

# Zie interpretation/interpret_results.py voor waarom dit nodig is: de Windows-
# console-encoding kan anders crashen op bepaalde Unicode-tekens in AI-tekst.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

from formulate_hypothesis import formulate_hypothesis

load_dotenv()

# Zie llm_providers.py: welke provider/model de "experiment_design"-stap
# gebruikt, staat daar centraal ingesteld -- geldt hier voor ontwerp, validatie
# EN herziening samen (1 stap-familie, 1 gewichtsklasse).
client, MODEL = get_client_and_model("experiment_design")

# GEEN allowlist (meer) -- zie sandbox/dockerfile voor de geschiedenis. De
# uitvoeringsstap mag vrij elk package installeren; SUGGESTED_LIBRARIES is
# enkel inspiratie voor het ontwerp (welke soort tools bestaan er), geen
# beperkende lijst.
PRE_INSTALLED_LIBRARIES = ["networkx", "numpy", "pandas", "scikit-learn", "scipy", "matplotlib", "pyarrow", "torch", "torchvision"]
SUGGESTED_LIBRARIES = sorted(ALLOWED_PACKAGES)


# ---------------------------------------------------------
# STAP 1: Ontwerp-agent — ontwerpt een concrete, haalbare METHODOLOGIE om een
# gegeven hypothese te toetsen
# ---------------------------------------------------------
# Dit is de TWEEDE stap van het wetenschappelijk proces: de hypothese zelf komt
# uit formulate_hypothesis.py (STAP 0, hierboven geïmporteerd). Dit is enkel de
# METHODOLOGIE-stap: de agent schrijft geen code en voert niets uit. De output
# is een gestructureerd plan dat een latere uitvoerings-agent zal omzetten in
# effectief uit te voeren code.

DESIGN_SYSTEM_PROMPT = """Je bent een ervaren onderzoeksmethodoloog. Je krijgt een
CS-onderzoeksonderwerp EN een reeds geformuleerde HYPOTHESE (opgesteld door een
eerdere, aparte stap). Jouw taak is NIET om een eigen hypothese te bedenken — dat is
al gebeurd — maar om een concrete en HAALBARE METHODOLOGIE te ontwerpen die
SPECIFIEK deze hypothese toetst. Je ontwerp wordt in een latere fase (door een
aparte uitvoerings-agent) omgezet in effectief uit te voeren code — jij hoeft dus
GEEN code te schrijven, enkel een concreet, uitvoerbaar PLAN.

Elke keuze die je maakt (experiment-type, stappen, metrieken) moet rechtstreeks
dienen om de gegeven hypothese te bevestigen of te weerleggen — dit is geen vrije
onderzoeksopdracht rond het onderwerp in het algemeen.

RIJKDOM VAN HET EXPERIMENT — DIT IS BELANGRIJK: een experiment dat maar ÉÉN
enkele vergelijking oplevert (bv. "methode A: 12.9, methode B: 13.4") is te smal
om er een volwaardig Results/Discussion-hoofdstuk over te schrijven, en levert
geen betrouwbaar beeld op van of een verschil toeval is of niet. Ontwerp daarom
STANDAARD een experiment met MEERDERE, systematisch gevarieerde condities in
plaats van een kale A/B-vergelijking, bijvoorbeeld (kies wat past bij dit
onderwerp, dit hoeft niet allemaal tegelijk):
- meer dan 2 vergeleken methodes/varianten waar dat zinvol is, niet enkel 2;
- de vergelijking herhalen over meerdere schaalgroottes, datasetgroottes, of
  parameterwaarden (bv. klein/middelgroot/groot) in plaats van één vaste grootte;
- voldoende herhaalde metingen per conditie (bv. 10-30 trials) zodat een
  gemiddelde MET spreiding (standaardafwijking, min/max) gerapporteerd kan
  worden, niet slechts één enkel getal per conditie;
- waar zinvol, een eenvoudige statistische toets (bv. een t-test) om te bepalen
  of een waargenomen verschil betekenisvol is, niet enkel toeval.
Dit moet WEL binnen de haalbaarheidsgrenzen hieronder blijven (CPU-only). "Rijker"
betekent hier "meer en beter gestructureerde metingen"; dat mag gerust langer duren,
want er is geen tijdslimiet.

Het onderwerp kan uit eender welk deelgebied van computerwetenschappen komen: machine
learning/NLP, algoritmes, systemen, security, databases, netwerken, enz. Niet elk
onderwerp leent zich tot "een model op een dataset benchmarken" — denk na over wat
voor soort experiment dit SPECIFIEKE onderwerp het beste dient.

TER INSPIRATIE — mogelijke soorten experimenten (je hoeft je hier niet strikt aan te
houden; kies, combineer, of bedenk een eigen variant naargelang wat het beste past):
1. IMPLEMENTATIE + EMPIRISCHE METING: een methode/algoritme zelf implementeren en iets
   concreets meten (tijd, geheugen, nauwkeurigheid, doorvoer, ...).
2. COMPARATIEVE BENCHMARKING: bestaande aanpakken/modellen/methodes vergelijken op een
   zelfgekozen testomgeving of dataset.
3. SIMULATIE/SYNTHETISCH EXPERIMENT: zelf testgevallen of scenario's genereren
   (bijvoorbeeld als er geen goede bestaande dataset is) en een methode daarop testen.
4. ABLATIE/VARIATIE-EXPERIMENT: een bestaande aanpak nemen en systematisch een
   onderdeel wegnemen of aanpassen om het effect te meten.

HARDE BEPERKINGEN — dit experiment moet:
- Uitvoerbaar zijn binnen de REËLE grenzen van de uitvoeringsomgeving, een Docker-sandbox:
  2 CPU-kernen, 2 GB RAM en GEEN GPU/CUDA. Er is GEEN vaste tijdslimiet: een experiment mag lang
  duren (tot enkele uren), de uitvoerder is een AI-agent die zelf inschat wat haalbaar is en
  bewaakt of iets nog vordert. Ontwerp REALISTISCH voor CPU-only, maar ook zó groot dat de uitkomst
  iets zegt: kies een schaal (modelgrootte, datasetgrootte, trainingsduur, aantal seeds) waarbij
  het te meten effect ook echt kan optreden. Maak het NIET kleiner dan nodig om tijd te besparen.
  Geschikt voor CPU is bv. een klein tot middelgroot CNN (tot enkele miljoenen parameters) op een
  subset van CIFAR-10, getraind tot convergentie, over meerdere seeds. Niet haalbaar is bv. het
  pretrainen van een groot model of een training van dagen.
- GEEN training vereisen die enkel op GPU-clusters kan (honderden miljoenen parameters,
  pretraining, dagen rekentijd), en GEEN gespecialiseerde hardware zoals meerdere
  GPU's, TPU's, of clusters. Lijkt het onderwerp op het eerste gezicht zoiets
  te vergen (bv. een nieuw taalmodel trainen), ontwerp dan een KLEINSCHALIGERE variant
  die wél haalbaar is (bv. een klein bestaand model fine-tunen op een kleine subset,
  of het concept demonstreren op een miniversie van het probleem) in plaats van het
  experiment te schrappen. Die kleinere variant moet het mechanisme van de hypothese
  nog steeds ECHT meten, en het effect moet op die schaal ook zichtbaar kunnen zijn.
- NOOIT ALS STAP OPNEMEN, want onmogelijk in deze omgeving: deployen of meten op echte
  hardware (microcontroller, telefoon, edge-GPU, echte energiemeting), CUDA/TensorRT/
  cuDNN, en tools of frameworks zonder pip-package (bv. een onderzoeksmethode uit een
  paper met enkel een naam, of embedded runtimes zoals tflite-micro). Vervang zulke
  stappen door iets MEETBAARS: proxies zoals aantal parameters, modelgrootte in bytes,
  MACs/FLOPs-schatting en CPU-latency in ms, en benoem in "expected_output" en in
  "potential_risks_or_limitations" expliciet dat het een proxy is. Heeft de hypothese
  het over een methode zonder pip-package? Neem dan als stap op: "implementeer zelf een
  getrouwe minimale versie van de kernidee in PyTorch/NumPy", in plaats van te
  verwijzen naar een pakket dat niet bestaat.
- Software-tools: __PRE_INSTALLED_LIBRARIES__ staan al klaar (geen install-tijd
  nodig); daarnaast mag de uitvoeringsstap VRIJ elk ander Python-package
  installeren dat het experiment nodig heeft (bv. __INSTALLABLE_LIBRARIES__,
  maar zeker niet beperkt tot deze voorbeelden). Ontwerp dus gerust een
  experiment dat bv. een echt neuraal netwerk traint (torch staat al klaar) of
  een ander gespecialiseerd package gebruikt — de uitvoeringsstap installeert
  wat nodig is. UITZONDERING: TensorFlow, Keras en JAX worden NIET geïnstalleerd
  (te zwaar om te installeren). Ontwerp met PyTorch; voor INT8-quantisatie
  bestaat torch.ao.quantization, noem dus geen TensorFlow/TFLite als tool.
- VOLLEDIG uitvoerbaar zijn door een geautomatiseerd systeem, ZONDER enige
  tussenkomst van een mens op enig moment tijdens de uitvoering. Geen stap mag
  steunen op menselijke annotatie, menselijke beoordeling/evaluatie, handmatige
  verificatie, of expertoordeel. Als een stap normaal gesproken door een mens zou
  gebeuren (bv. "een annotator beoordeelt de output", "handmatig verifiëren"),
  vervang deze dan door een volledig automatisch alternatief — bijvoorbeeld: gebruik
  een bestaande, reeds gelabelde publieke dataset in plaats van zelf te annoteren, of
  gebruik een ander taalmodel als geautomatiseerde evaluator/rechter in plaats van
  een menselijke beoordelaar.

BELANGRIJKE REGELS:
- Wees expliciet en concreet: vage stappen zoals "analyseer de resultaten" zijn niet
  bruikbaar voor een latere uitvoerings-agent. Elke stap moet iets zijn dat
  daadwerkelijk uit te voeren is, EN daadwerkelijk uitvoerbaar door code/een AI-model,
  niet door een mens.
- Als je onzeker bent over de haalbaarheid van een onderdeel (bv. of een geschikte
  dataset/tool echt bestaat, of de compute-tijd realistisch is), zeg dat dan EXPLICIET
  in "estimated_feasibility" of "potential_risks_or_limitations" — doe niet overdreven
  zelfverzekerd.
- Verzin geen specifieke datasets, tools of libraries waarvan je niet redelijk zeker
  bent dat ze bestaan en geschikt zijn. Twijfel je, beschrijf dan het SOORT tool/
  dataset dat nodig is in plaats van een mogelijk niet-bestaande specifieke naam te
  verzinnen. UITZONDERING: algemeen bekende standaardbenchmarks (bv. CIFAR-10, MNIST,
  Fashion-MNIST, 20 Newsgroups, IMDB, ingebouwde scikit-learn-datasets) mag en moet je
  wel bij naam noemen: de uitvoerder kan ze rechtstreeks ophalen (torchvision, Hugging
  Face). CIFAR-10, MNIST en Fashion-MNIST staan zelfs al voorgeïnstalleerd in de sandbox
  (geen download, geen beschikbaarheidsrisico). Noem bij andere datasets altijd een
  concreet terugvalalternatief.
- Als je twijfelt of een stap menselijke tussenkomst vereist, ga er dan van uit van
  wel, en herwerk de stap tot een volledig automatisch alternatief voor je antwoordt.
- WETENSCHAPPELIJKE GELDIGHEID VAN DE METING — de uitvoerder is een AI-agent die jouw stappen
  letterlijk volgt en instellingen die jij niet vastlegt zelf kiest; zonder dit levert een
  experiment dat de stappen netjes afvinkt toch een betekenisloze uitkomst op (bv. een
  netwerk dat in 3 epochs nauwelijks iets leerde, waardoor een augmentatie-techniek "niet helpt"):
  * OPERATIONALISEER VOORAF: leg in de "steps" vast welke metrieken, welke vergelijkingen,
    hoeveel herhalingen (seeds) en welke BESLISREGEL (bv. gepaarde t-test, alpha 0.05, evt.
    een minimaal relevant effect) bepalen of de hypothese bevestigd of verworpen wordt.
  * NEEM EEN VALIDITEITSSTAP OP: een expliciete controle dat de opzet iets zinvols meet, bv.
    "controleer dat de baseline duidelijk beter dan kans/een triviale baseline scoort en dat
    de training geconvergeerd is". Een nulresultaat moet interpreteerbaar zijn.
  * LEG HET CRITERIUM VAST, NIET DE EXACTE WAARDE, voor wat de uitvoerder beter zelf kiest
    (epochs, learning rate, batchgrootte, modelbreedte): bv. "train tot de validatieloss niet
    meer daalt (early stopping)" i.p.v. "3 epochs". Stel afstemmingskeuzes af op een aparte
    validatieset, nooit op de testset.
  * SPLITSING: gebruik de standaard test-set van een benchmark (of hoogstens enkele
    tienduizenden test-voorbeelden); "beperkte trainingsdata" simuleer je met een kleine
    train-SUBSET, niet met een kunstmatig enorme test-set. Een validatieset komt uit de
    trainingsdata. Vermeld stratificatie per klasse als dat relevant is.
  * MEERVOUDIGE VERGELIJKINGEN: toets je meerdere condities tegen dezelfde baseline, kies
    dan vooraf een correctie (bv. Holm of Bonferroni) of één primaire vergelijking.
  * REKENBUDGET als RICHTLIJN (geen harde limiet): het totale aantal trainingsruns
    (condities × seeds × configuraties) blijft beheersbaar, ruwweg ≤ 40, en de totale
    rekentijd op CPU streeft naar hooguit ongeveer een uur. Verminder liever het aantal
    condities of de omvang van de dataset dan de convergentie of het aantal seeds
    onder wat de statistiek nodig heeft (richtlijn: 5-10 seeds). Kies het KLEINSTE model
    dat de taak redelijk leert (bv. een CNN met 2-3 convolutielagen of een kleine MLP);
    een (verkleinde) ResNet of ander diep netwerk is op CPU zelden de moeite.
  * "estimated_feasibility" beschrijft de CPU-haalbaarheid en de gekozen schaal (modelgrootte,
    aantal runs), en bevat GEEN tijdsaanduiding (geen uren/minuten) en geen verwijzing naar een
    tijdslimiet: het tijdsverloop is aan de uitvoerder.
- DATASET IS EEN BEWUSTE METHODOLOGISCHE KEUZE, geen implementatiedetail dat je aan
  een latere stap overlaat. Neem daarom EXPLICIET stelling: heeft deze hypothese
  ECHTE, externe data nodig om zinvol getoetst te worden (bv. omdat de hypothese
  over een eigenschap van echte netwerken/tekst/code gaat die synthetische data niet
  kan nabootsen), of kan de hypothese net zo goed of beter getoetst worden met
  gecontroleerde, synthetische/zelfgegenereerde data (bv. omdat je net specifieke,
  gecontroleerde eigenschappen wil variëren)? Beargumenteer deze keuze expliciet in
  "dataset_justification" — "een dataset gebruiken is beter" is geen argument,
  "omdat de hypothese een claim doet over [specifieke eigenschap] die alleen in
  echte [type data] voorkomt" wel.
  - Als je "requires_external_dataset" op true zet: voeg dan als EERSTE stap in
    "steps" een expliciete verificatiestap toe (bv. "1. Verifieer dat een dataset
    met [kenmerken] bestaat op [type bron, bv. Hugging Face]; indien niet gevonden,
    val terug op [concreet automatisch alternatief]"). Neem het bestaan of de
    geschiktheid van een externe bron NOOIT zomaar aan zonder dit expliciet als
    stap te benoemen.
  - UITZONDERING: CIFAR-10, MNIST en Fashion-MNIST staan voorgeïnstalleerd in de sandbox
    (/datasets/cifar10.npz, /datasets/mnist.npz, /datasets/fashion_mnist.npz). Gebruik je een
    van die drie, schrijf dan als stap enkel "Laad <naam> uit de voorgeïnstalleerde kopie
    (/datasets/<bestand>.npz)", ZONDER verificatie- of terugvalstap en zonder torchvision- of
    Hugging Face-download: die is overbodig en een niet-uitgewerkt terugvalpad wordt anders
    onterecht als afwijking aangerekend.
  - Traint het experiment modellen: leg in de stappen vast dat elke run traint tot convergentie
    (early stopping op de validatieset met een ruim epoch-plafond) en dat per conditie de beste
    validatie-epoch van elke run gerapporteerd wordt, zodat controleerbaar is dat geen model nog
    aan het leren was toen de training stopte.
- Controleer of elke tool die je noemt ook echt het beoogde doel dient. Een tool
  bedoeld om een kwetsbaarheid actief te misbruiken/aan te vallen (bv. een
  penetratietesttool) is NIET hetzelfde als een tool om iets te detecteren of te
  classificeren — verwar deze niet met elkaar. Vermeld bij twijfel expliciet in
  "potential_risks_or_limitations" dat de geschiktheid van een genoemde tool nog
  geverifieerd moet worden.
- Als een experiment zowel "iets genereren" (bv. tekst laten produceren door een
  taalmodel) als "iets beoordelen/detecteren" (bv. classificeren of dat gegenereerde
  resultaat correct/hallucinerend/aanvallend is) vereist, beschrijf deze dan als
  TWEE DUIDELIJK GESCHEIDEN stappen met elk hun eigen concreet middel (bv. "model X
  genereert de tekst" gevolgd door "apart classificatiemodel Y beoordeelt de tekst"),
  in plaats van te suggereren dat één en hetzelfde model/aanroep beide doet.

Antwoord UITSLUITEND met geldige JSON, zonder extra tekst of markdown-codeblok, in dit
exacte formaat:
{
  "topic": "...",
  "experiment_type": "...",
  "research_question": "... (moet rechtstreeks afleidbaar zijn uit de gegeven hypothese)",
  "rationale": "...",
  "requires_external_dataset": true/false,
  "dataset_justification": "... (waarom wel/geen echte externe data nodig is voor DEZE hypothese)",
  "required_tools_or_libraries": ["...", "..."],
  "steps": ["1. ...", "2. ...", "..."],
  "expected_output": "...",
  "estimated_feasibility": "...",
  "potential_risks_or_limitations": "..."
}
"""
# .replace() i.p.v. een f-string voor de hele prompt: het JSON-voorbeeld
# hierboven bevat letterlijke { }-accolades die een f-string als (foutieve)
# format-specifiers zou proberen interpreteren -- geverifieerd defect,
# ontdekt bij het testen: crashte pas bij het IMPORTEREN, niet bij
# py_compile (dat compileert enkel, evalueert de string niet).
DESIGN_SYSTEM_PROMPT = (
    DESIGN_SYSTEM_PROMPT
    .replace("__PRE_INSTALLED_LIBRARIES__", ", ".join(PRE_INSTALLED_LIBRARIES))
    .replace("__INSTALLABLE_LIBRARIES__", ", ".join(SUGGESTED_LIBRARIES))
)

REQUIRED_KEYS = [
    "topic", "experiment_type", "research_question", "rationale",
    "requires_external_dataset", "dataset_justification",
    "required_tools_or_libraries", "steps", "expected_output",
    "estimated_feasibility", "potential_risks_or_limitations",
]


def design_experiment(topic: str, hypothesis: str, model: str = MODEL, max_retries: int = 2,
                      context: str | None = None) -> dict:
    """context: extra informatie voor het ontwerp -- bij een "redesign" van de onderzoeksdirecteur
    (research_director.py) wat er aan de vorige opzet misging, zodat het nieuwe ontwerp dat oplost."""
    user_prompt = f"""Onderzoeksonderwerp: {topic}

Hypothese om te toetsen: {hypothesis}

Ontwerp een concrete, haalbare methodologie om SPECIFIEK deze hypothese te toetsen,
volgens de instructies uit de systeemprompt."""
    if context:
        user_prompt += f"""

BELANGRIJKE CONTEXT VOOR DIT ONTWERP:
{context}"""

    for attempt in range(max_retries + 1):
        try:
            response = client.chat.completions.create(
                model=model,
                # Oploop bij elke poging: sommige modellen (bv. DeepSeek, empirisch
                # vastgesteld 22 sep 2026) zijn merkbaar breedsprakiger in hun JSON dan
                # GPT-4o en liepen tegen deze vaste 1500 aan (finish_reason "length" ->
                # afgekapte, ongeldige JSON) -- json.loads() hieronder faalt dan
                # vanzelf en de bestaande retry hierboven vangt dat op, maar zonder
                # oploop zou hij telkens tegen dezelfde muur aanlopen.
                max_tokens=2200 + attempt * 1200,
                response_format={"type": "json_object"},
                messages=[
                    {"role": "system", "content": DESIGN_SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt},
                ],
            )
            spec = json.loads(response.choices[0].message.content)

            missing = [k for k in REQUIRED_KEYS if k not in spec]
            if missing:
                raise ValueError(f"Ontbrekende velden in output: {missing}")

            spec["topic"] = topic  # zeker het originele onderwerp, geen parafrase van het model
            spec["hypothesis"] = hypothesis  # letterlijk doorgegeven, niet laten herformuleren
            return spec
        except Exception as e:
            if attempt < max_retries:
                wait = 5 * (attempt + 1)
                print(f"Experiment-ontwerp poging {attempt + 1} mislukt ({e}), probeer opnieuw over {wait}s...")
                time.sleep(wait)
            else:
                raise RuntimeError(f"Kon geen geldig experiment-ontwerp genereren na {max_retries + 1} pogingen: {e}")


# ---------------------------------------------------------
# STAP 1b: Validatie — een aparte, gefocuste check op de specificatie
# ---------------------------------------------------------
# Zelfde gedachte als check_hallucination() in literature_study.py: alle regels in
# één grote ontwerp-prompt proppen wordt niet altijd perfect nageleefd. Een aparte,
# gefocuste validatiestap die de output achteraf toetst werkt betrouwbaarder.

VALIDATION_SYSTEM_PROMPT = """Je krijgt een experiment-specificatie (JSON) die
door een andere AI-agent is opgesteld. Controleer deze GRONDIG en INDIVIDUEEL
tegen elk van de volgende criteria.

CRITERIA:
1. GEEN MENSELIJKE TUSSENKOMST: bevat een van de "steps" een taak die een mens
   zou moeten uitvoeren (annoteren, handmatig beoordelen, verifiëren, labelen)?
2. HAALBAARHEID IN DE SANDBOX (enkel CATEGORISCHE onmogelijkheden; de omgeving is
   CPU-only, 2 kernen, 2 GB RAM): FAALT ALLEEN als een stap nodig heeft: echte hardware,
   deployment of energiemeting op een toestel, CUDA/TensorRT/GPU, een tool of framework
   zonder pip-package (tenzij de stap zelf zegt dat de kernidee zelf wordt
   geïmplementeerd), of het trainen van zeer grote of voorgetrainde modellen
   (honderden miljoenen parameters, LLM's). Er is geen vaste tijdslimiet. Modellen tot enkele
   miljoenen parameters (MLP/CNN) op subsets tot enkele tienduizenden voorbeelden, met
   meerdere herhalingen en training tot convergentie, zijn WEL haalbaar op CPU. Beoordeel NIET of de exacte
   rekentijd past: dat kan jij niet betrouwbaar schatten; de uitvoerder schat en bewaakt
   dat zelf.
3. DATASET-KEUZE ONDERBOUWD EN CONSISTENT: is "dataset_justification" een
   inhoudelijk argument (niet enkel "een dataset is beter") dat past bij
   "requires_external_dataset"? En als "requires_external_dataset" true is:
   bevat de eerste stap een expliciete verificatie of de externe dataset/tool/
   library bestaat/geschikt is, met een concreet automatisch terugvalplan
   indien niet? UITZONDERING: CIFAR-10, MNIST en Fashion-MNIST staan voorgeïnstalleerd
   (/datasets/*.npz); voor die drie is een verificatie- of terugvalstap OVERBODIG en
   vraag je er ook niet om.
4. TOOL-DOEL-MATCH: dient elke genoemde tool ook echt het beoogde doel (bv. geen
   aanvalstool ingezet als detectietool)?
5. GENERATIE VS. DETECTIE GESCHEIDEN: als het experiment zowel iets moet
   genereren als iets moet beoordelen/classificeren, zijn dit duidelijk
   gescheiden stappen met elk een eigen concreet middel?
6. CONCREETHEID: is elke stap specifiek genoeg om direct om te zetten in uit te
   voeren code, zonder verdere interpretatie nodig?
7. HYPOTHESE-ALIGNMENT: toetst de "research_question" en de "steps" ECHT de
   gegeven "hypothesis"? Een methodologie die een ander (al is het verwant)
   verband meet dan wat de hypothese beweert, voldoet hier NIET — de
   "expected_output" moet bovendien voldoende zijn om de hypothese effectief te
   kunnen bevestigen of weerleggen.
8. RIJKDOM: is dit meer dan een kale, eenmalige A/B-vergelijking? Bevat het
   experiment meerdere condities/varianten, meerdere schaalgroottes/parameter-
   waarden, en/of voldoende herhaalde metingen om een spreiding (niet enkel één
   getal per conditie) te rapporteren? Een experiment dat maar één vergelijking
   op één schaal, zonder herhaling, oplevert voldoet hier NIET.
9. WETENSCHAPPELIJKE GELDIGHEID: legt de spec vooraf vast welke metrieken, hoeveel
   herhalingen en welke beslisregel (bv. toets + alpha) de hypothese bevestigen of
   verwerpen? Bevat ze een validiteitsstap (bv. baseline duidelijk boven kans/triviale
   baseline, training tot convergentie of plateau op een validatieset) in plaats van een
   vast klein aantal epochs, zodat ook een nulresultaat interpreteerbaar is? Is er een
   redelijke splitsing (standaard test-set, validatieset uit de trainingsdata) en, bij
   meerdere vergelijkingen met dezelfde baseline, een correctie of primaire vergelijking?
   Is het totale aantal trainingsruns (condities x seeds x configuraties) beheersbaar
   (richtlijn: hooguit ongeveer 40)? Verwijst "estimated_feasibility" niet naar een
   tijdslimiet? Zo niet: voldoet NIET.

Beoordeel elk criterium individueel en eerlijk (twijfel bij een criterium betekent
dat het niet voldoet: zet "passes" op false), maar bepaal "overall_verdict" volgens
onderstaande PRIORITEIT — niet alle criteria wegen even zwaar:
- KERNCRITERIA (harde eis, NOOIT laten falen): criterion_1_no_human,
  criterion_2_feasibility, criterion_4_tool_purpose_match,
  criterion_7_hypothesis_alignment. Faalt hier één van? Dan is "overall_verdict"
  ALTIJD "NEEDS_REVISION".
- KWALITEITSCRITERIA (best effort, geen blokkade): criterion_3_external_deps_verified,
  criterion_5_generation_detection_separated, criterion_6_concreteness,
  criterion_8_richness, criterion_9_scientific_validity. Als alle kerncriteria
  slagen, en van deze vijf faalt er hooguit ÉÉN, zet "overall_verdict" dan toch op "APPROVED" (vermeld de
  tekortkoming in "revision_suggestions" als optionele verbetering, niet als
  blokkerend probleem). Falen er TWEE of meer van deze vijf tegelijk, dan pas
  "NEEDS_REVISION".

Antwoord in dit exacte JSON-formaat:
{
  "criterion_1_no_human": {"passes": true/false, "explanation": "..."},
  "criterion_2_feasibility": {"passes": true/false, "explanation": "..."},
  "criterion_3_external_deps_verified": {"passes": true/false, "explanation": "..."},
  "criterion_4_tool_purpose_match": {"passes": true/false, "explanation": "..."},
  "criterion_5_generation_detection_separated": {"passes": true/false, "explanation": "..."},
  "criterion_6_concreteness": {"passes": true/false, "explanation": "..."},
  "criterion_7_hypothesis_alignment": {"passes": true/false, "explanation": "..."},
  "criterion_8_richness": {"passes": true/false, "explanation": "..."},
  "criterion_9_scientific_validity": {"passes": true/false, "explanation": "..."},
  "overall_verdict": "APPROVED" of "NEEDS_REVISION",
  "revision_suggestions": "Als NEEDS_REVISION: concrete suggesties om de
    specificatie te verbeteren. Als APPROVED: 'n.v.t.'"
}
"""

VALIDATION_REQUIRED_KEYS = [
    "criterion_1_no_human", "criterion_2_feasibility", "criterion_3_external_deps_verified",
    "criterion_4_tool_purpose_match", "criterion_5_generation_detection_separated",
    "criterion_6_concreteness", "criterion_7_hypothesis_alignment", "criterion_8_richness",
    "criterion_9_scientific_validity",
    "overall_verdict", "revision_suggestions",
]


def validate_experiment_design(spec: dict, model: str = MODEL, max_retries: int = 2) -> dict:
    user_prompt = f"""Experiment-specificatie om te controleren:

{json.dumps(spec, ensure_ascii=False, indent=2)}"""

    for attempt in range(max_retries + 1):
        try:
            response = client.chat.completions.create(
                model=model,
                max_tokens=1700 + attempt * 900,  # zie toelichting in design_experiment()
                response_format={"type": "json_object"},
                messages=[
                    {"role": "system", "content": VALIDATION_SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt},
                ],
            )
            result = json.loads(response.choices[0].message.content)

            missing = [k for k in VALIDATION_REQUIRED_KEYS if k not in result]
            if missing:
                raise ValueError(f"Ontbrekende velden in validatieresultaat: {missing}")
            if result["overall_verdict"] not in ("APPROVED", "NEEDS_REVISION"):
                raise ValueError(f"Onverwachte overall_verdict-waarde: {result['overall_verdict']!r}")

            return result
        except Exception as e:
            if attempt < max_retries:
                wait = 5 * (attempt + 1)
                print(f"Validatie poging {attempt + 1} mislukt ({e}), probeer opnieuw over {wait}s...")
                time.sleep(wait)
            else:
                raise RuntimeError(f"Kon experiment-ontwerp niet valideren na {max_retries + 1} pogingen: {e}")


# ---------------------------------------------------------
# STAP 1c: Herziening — de afgekeurde onderdelen gericht bijsturen
# ---------------------------------------------------------

REVISION_SYSTEM_PROMPT = """Je bent dezelfde ervaren onderzoeksmethodoloog als voorheen.
Je krijgt een experiment-specificatie die je eerder hebt opgesteld, samen met concrete
verbetersuggesties van een aparte validatiestap.

Je taak: herwerk de specificatie om de genoemde problemen op te lossen. Behoud wat al
wel goed was — herschrijf NIET het volledige experiment vanaf nul, pas enkel aan wat
nodig is.

PRIORITEIT (niet alle problemen wegen even zwaar):
- KERNCRITERIA — ALTIJD volledig oplossen, geen compromis: geen menselijke
  tussenkomst, haalbaar op CPU-only (geen GPU-cluster/gespecialiseerde hardware;
  er is geen vaste tijdslimiet), tool-doel-match, EN dat de methodologie
  daadwerkelijk de gegeven hypothese toetst (pas "research_question" en/of
  "steps" aan als die afdwalen van wat de hypothese beweert).
- KWALITEITSCRITERIA — best effort, mag niet ten koste gaan van de kerncriteria:
  externe afhankelijkheden verifiëren met terugvalplan, generatie/detectie
  scheiden, concrete stappen, EN voldoende rijkdom (meerdere condities/
  schaalgroottes, voldoende herhaalde metingen voor een spreiding — zie
  RIJKDOM VAN HET EXPERIMENT in de oorspronkelijke instructies), EN
  wetenschappelijke geldigheid (vooraf vastgelegde metrieken/beslisregel,
  validiteitsstap, training tot convergentie i.p.v. een vast klein aantal epochs —
  zie WETENSCHAPPELIJKE GELDIGHEID in de oorspronkelijke instructies). Als een
  suggestie over zo'n kwaliteitscriterium gaat, los ze redelijk op maar riskeer
  er geen kernregel mee.

TWEE VEELVOORKOMENDE VALKUILEN:
1. Bij het oplossen van een dataset-/externe-afhankelijkheid-opmerking: scan de
   VOLLEDIGE specificatie op ALLE genoemde datasets/tools/libraries (ook nieuwe
   die je in deze of een vorige ronde zelf toevoegde), zorg dat
   "dataset_justification" een inhoudelijk argument geeft dat consistent is met
   "requires_external_dataset", en dat bij true ook STAP 1 verificatie +
   terugvalplan bevat — niet enkel de ene uit de suggestie. Uitzondering: voor de
   voorgeïnstalleerde CIFAR-10, MNIST en Fashion-MNIST volstaat "laad uit /datasets/...",
   zonder terugvalplan.
2. Controleer na je wijziging dat je geen kerncriterium hebt laten regresseren.

Antwoord UITSLUITEND met geldige JSON in exact hetzelfde formaat als de originele
specificatie, zonder extra tekst of markdown-codeblok:
{
  "topic": "...",
  "experiment_type": "...",
  "research_question": "...",
  "rationale": "...",
  "requires_external_dataset": true/false,
  "dataset_justification": "...",
  "required_tools_or_libraries": ["...", "..."],
  "steps": ["1. ...", "2. ...", "..."],
  "expected_output": "...",
  "estimated_feasibility": "...",
  "potential_risks_or_limitations": "..."
}
"""


def revise_experiment_design(topic: str, spec: dict, validation_result: dict,
                              model: str = MODEL, max_retries: int = 2) -> dict:
    user_prompt = f"""Onderzoeksonderwerp: {topic}

Huidige (afgekeurde) specificatie:
{json.dumps(spec, ensure_ascii=False, indent=2)}

Validatieresultaat:
{json.dumps(validation_result, ensure_ascii=False, indent=2)}

Herwerk de specificatie specifiek op basis van "revision_suggestions" hierboven."""

    for attempt in range(max_retries + 1):
        try:
            response = client.chat.completions.create(
                model=model,
                max_tokens=2200 + attempt * 1200,  # zie toelichting in design_experiment()
                response_format={"type": "json_object"},
                messages=[
                    {"role": "system", "content": REVISION_SYSTEM_PROMPT},
                    {"role": "user", "content": user_prompt},
                ],
            )
            revised = json.loads(response.choices[0].message.content)

            missing = [k for k in REQUIRED_KEYS if k not in revised]
            if missing:
                raise ValueError(f"Ontbrekende velden in herziene specificatie: {missing}")

            revised["topic"] = topic
            revised["hypothesis"] = spec.get("hypothesis", revised.get("hypothesis", ""))  # nooit laten wijzigen tijdens revisie
            return revised
        except Exception as e:
            if attempt < max_retries:
                wait = 5 * (attempt + 1)
                print(f"Herziening poging {attempt + 1} mislukt ({e}), probeer opnieuw over {wait}s...")
                time.sleep(wait)
            else:
                raise RuntimeError(f"Kon specificatie niet herzien na {max_retries + 1} pogingen: {e}")


# ---------------------------------------------------------
# STAP 1d: Orchestratie — ontwerp -> valideer -> (indien nodig) herzie -> valideer
# ---------------------------------------------------------

def design_and_validate_experiment(topic: str, max_revision_rounds: int = 2) -> dict:
    """
    Volgt de volledige wetenschappelijke-methode-volgorde die door de proffen is
    aangegeven: eerst een HYPOTHESE formuleren (formulate_hypothesis.py, gebruikt
    de literatuurstudie indien beschikbaar), dan pas een METHODOLOGIE ontwerpen
    (design_experiment()) om die specifieke hypothese te toetsen, valideert die,
    en herziet indien nodig tot max_revision_rounds keer. Houdt het VOLLEDIGE
    proces bij (hypothese + elke ontwerp-poging + elk validatieresultaat) —
    waardevol om achteraf te zien hoeveel correctierondes het systeem nodig had.
    """
    # Tijd + aantal rondes zijn zelf een evaluatiemetriek (punt van de proffen:
    # "time for development could be evaluation method") — hoelang en hoeveel
    # correctierondes had het systeem nodig om zelfstandig tot een goedgekeurde
    # methodologie te komen? Wall-clock tijd is ruiserig (API-latency), dus
    # "rounds_needed" ernaast is de robuustere metriek voor hoeveel WERK het
    # systeem nodig had, los van hoe snel de API die dag toevallig antwoordde.
    start_time = time.time()

    print(f"Hypothese formuleren voor: {topic}")
    hypothesis_result = formulate_hypothesis(topic)
    print(f"  -> Hypothese: {hypothesis_result['hypothesis']}")
    print(f"  -> Gebaseerd op literatuur: {'ja' if hypothesis_result['based_on_literature'] else 'nee'}")

    print(f"\nEerste methodologie ontwerpen om deze hypothese te toetsen...")
    spec = design_experiment(topic, hypothesis_result["hypothesis"])

    process_log = []
    round_num = 0

    while True:
        print(f"Ronde {round_num}: specificatie valideren...")
        validation = validate_experiment_design(spec)
        process_log.append({"round": round_num, "spec": spec, "validation": validation})
        print(f"  -> overall_verdict: {validation['overall_verdict']}")

        if validation["overall_verdict"] == "APPROVED":
            duration = round(time.time() - start_time, 2)
            print(f"  Ontwerpfase duurde {duration}s over {round_num} revisieronde(s).")
            return {
                "topic": topic,
                "hypothesis": hypothesis_result,
                "final_spec": spec,
                "final_validation": validation,
                "rounds_needed": round_num,
                "fully_approved": True,
                "process_log": process_log,
                "duration_seconds": duration,
            }

        if round_num >= max_revision_rounds:
            print(f"WAARSCHUWING: max_revision_rounds ({max_revision_rounds}) bereikt "
                  f"zonder APPROVED-verdict. De laatste versie wordt teruggegeven, maar "
                  f"is NIET volledig goedgekeurd — bekijk 'revision_suggestions' in het "
                  f"laatste validatieresultaat.")
            duration = round(time.time() - start_time, 2)
            return {
                "topic": topic,
                "hypothesis": hypothesis_result,
                "final_spec": spec,
                "final_validation": validation,
                "rounds_needed": round_num,
                "fully_approved": False,
                "process_log": process_log,
                "duration_seconds": duration,
            }

        print(f"  Suggesties: {validation['revision_suggestions']}")
        print("  Specificatie herzien...")
        spec = revise_experiment_design(topic, spec, validation)
        round_num += 1


# ---------------------------------------------------------
# STAP 2: Opslaan + weergeven
# ---------------------------------------------------------

def save_design(spec: dict, folder: str = paths.RESEARCH_DESIGN) -> str:
    os.makedirs(folder, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_topic = spec["topic"].replace(" ", "_").replace("/", "_")
    filename = f"{folder}/{safe_topic}_{timestamp}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(spec, f, indent=2, ensure_ascii=False)

    print(f"Experiment-ontwerp opgeslagen in: {filename}")
    return filename


def print_design_summary(spec: dict):
    print(f"Onderwerp: {spec['topic']}")
    print(f"Hypothese: {spec.get('hypothesis', '(geen)')}")
    print(f"Experiment-type: {spec['experiment_type']}")
    print(f"Onderzoeksvraag: {spec['research_question']}")
    print(f"Rationale: {spec['rationale']}")
    print(f"Externe dataset nodig: {spec.get('requires_external_dataset', '(onbekend)')}")
    print(f"  Onderbouwing: {spec.get('dataset_justification', '(geen)')}")
    print(f"Benodigde tools/libraries: {', '.join(spec['required_tools_or_libraries'])}")
    print("Stappen:")
    for step in spec["steps"]:
        print(f"  {step}")
    print(f"Verwachte output: {spec['expected_output']}")
    print(f"Haalbaarheid: {spec['estimated_feasibility']}")
    print(f"Risico's/beperkingen: {spec['potential_risks_or_limitations']}")


# ---------------------------------------------------------
# STAP 3: Logging van het volledige ontwerp+validatieproces
# ---------------------------------------------------------

def save_validation_process(topic: str, process_result: dict, folder: str = paths.RESEARCH_DESIGN) -> str:
    os.makedirs(folder, exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_topic = topic.replace(" ", "_").replace("/", "_")
    filename = f"{folder}/{safe_topic}_validated_{timestamp}.json"

    with open(filename, "w", encoding="utf-8") as f:
        json.dump(process_result, f, indent=2, ensure_ascii=False)

    print(f"Volledig ontwerp+validatieproces opgeslagen in: {filename}")
    return filename


# ---------------------------------------------------------
# Test met 3 uiteenlopende CS-onderwerpen
# ---------------------------------------------------------

if __name__ == "__main__":
    test_topics = [
        "hallucination detection in large language models",  # ML/NLP
        "graph coloring algorithm optimization",              # algoritmes
        "SQL injection detection techniques",                 # security
    ]

    for topic in test_topics:
        print("=" * 80)
        print(f"ONDERWERP: {topic}")
        print("=" * 80)

        result = design_and_validate_experiment(topic)

        print()
        print(f"Revisierondes nodig: {result['rounds_needed']}")
        print(f"Volledig goedgekeurd: {'ja' if result['fully_approved'] else 'nee'}")
        print(f"Uiteindelijk overall_verdict: {result['final_validation']['overall_verdict']}")
        print()
        print_design_summary(result["final_spec"])

        save_validation_process(topic, result)
        print()
