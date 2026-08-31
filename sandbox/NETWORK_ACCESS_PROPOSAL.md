# Voorstel: netwerktoegang voor de sandbox

Status: **gebouwd, gekoppeld aan de automatische pipeline, en uitgebreid na
akkoord van de promotoren** (meeting 31 augustus 2026 — "give access to
internet to sandbox environment" was één van hun expliciete punten). Optie 2
hieronder (domein-allowlist) is de gekozen en geïmplementeerde aanpak.

**Wat al bewezen werkt** (zie `sandbox/network_setup.py` + de aangepaste
`run_in_sandbox(..., allow_network=True)` in `sandbox_runner.py`):
- `execution/execute_experiment.py` vraagt automatisch netwerktoegang aan zodra
  `research_design/design_experiment.py` besliste dat een hypothese echte,
  externe data nodig heeft (`requires_external_dataset`), en `resolve_dataset.py`
  zoekt/verifieert dan een concreet, bestaand databestand VOOR er code
  geschreven wordt (zie dat bestand voor waarom dit een aparte stap is).
- De huidige allowlist (`sandbox/proxy/squid.conf`): `huggingface.co`/`hf.co`,
  `github.com`/`githubusercontent.com`, en sinds vandaag ook `zenodo.org` en
  `openml.org` — twee veelgebruikte open-datasetplatformen in CS-onderzoek.
- Een niet-toegestaan domein (bv. `example.com`) wordt op netwerkniveau geweigerd
  (`403 Forbidden` van de proxy) — geen crash, gewoon een controleerbare weigering.
- Het standaardgedrag (`allow_network` niet meegegeven) blijft **exact** het oude,
  volledig afgesloten gedrag.

**Bewust nog niet gedaan**: `resolve_dataset.py` zoekt/verifieert momenteel
ENKEL via de Hugging Face Hub API — Zenodo/OpenML zijn al wel netwerktoegankelijk
voor gegenereerde code, maar er is nog geen zoek-/verificatiestap die daar
concrete, bestaande bestanden voor vindt. Zonder zo'n verificatiestap valt de
code-generatie terecht terug op synthetische data (dezelfde bescherming tegen
verzonnen URL's als voorheen) in plaats van te gokken op die domeinen. Een
zoekfunctie voor Zenodo/OpenML toevoegen (zelfde patroon als de HF-versie) is
een logische vervolgstap. Ook **algemene pip-install tijdens de uitvoering**
is bewust nog niet toegevoegd (zie spanningspunt hieronder) — dat is een aparte
beslissing die apart een go/no-go verdient.

## Probleem

De huidige sandbox (`sandbox/sandbox_runner.py`) draait met `--network none`: volledig
geen internettoegang. Dat blokkeert elk experiment dat een echte dataset of een
getraind model moet ophalen (bv. Hugging Face) — concreet aangetoond in de
niet-algoritmische stresstest op "hallucination detection in large language models",
waar de gegenereerde code moest terugvallen op volledig synthetische, willekeurige
data omdat er geen dataset opgehaald kon worden.

## Waarom "gewoon netwerk aanzetten" geen goed idee is

Dit systeem laat een taalmodel **autonoom, zonder menselijke controle per run**, code
genereren én uitvoeren. Onbeperkte netwerktoegang voor die code is een reëel risico:

- De gegenereerde code zou (per ongeluk, of door een subtiele fout in de
  code-generatie) data kunnen versturen naar eender welk adres.
- Als een opgehaalde dataset zelf kwaadaardige inhoud bevat (bv. een prompt-injectie
  in tekstdata), zou een volgende code-generatieronde daarop kunnen reageren op een
  manier die niet bedoeld was.
- Zonder technische grens is er geen garantie, enkel vertrouwen dat het taalmodel zich
  aan instructies houdt — en dat vertrouwen hebben we dit hele project net NIET
  blindelings gegeven aan andere onderdelen (denk aan de hallucinatiecheck, de
  validatiestap, enz.).

## Opties

### Optie 1 — Volledig open netwerk
- ✅ Maximale flexibiliteit: kan in principe elke bron gebruiken die een experiment
  nodig heeft.
- ❌ Geen enkele technische garantie tegen misbruik.
- **Niet aanbevolen** voor een systeem dat autonoom code genereert én uitvoert.

### Optie 2 — Domein-allowlist, hard afgedwongen (aanbevolen)
- Enkel toegang tot een vooraf goedgekeurde, beperkte lijst servers.
- Afgedwongen **op netwerkniveau** (bv. een proxy-container of firewallregel in
  Docker) — niet via prompt-instructies. Zelfs als gegenereerde code iets anders
  probeert, lukt het gewoon technisch niet.
- Dekt de meeste realistische gevallen (dataset/model ophalen) zonder het volledige
  internet open te zetten.

### Optie 3 — Geen live netwerk, wel meer pre-installed packages
- Wat we vandaag al deden: `scikit-learn`, `scipy`, `matplotlib` vooraf in de
  Docker-image gezet.
- Lost het "ontbrekende library"-probleem op, maar NIET het "geen echte dataset"-
  probleem.
- Geen enkel extra risico, maar duidelijk beperkter — kan gecombineerd worden met
  optie 2.

## Spanningspunt: "pip install on the fly"

Dit was één van de gewenste bronnen, maar het is inherent het risicovolste onderdeel:
het opent effectief toegang tot heel PyPI (honderdduizenden packages, elk met
setup-code die kan uitvoeren tijdens installatie), wat het doel van een nauwe
allowlist grotendeels ondermijnt. Als dit toch gewenst is, raad ik aan dit apart en
strenger te behandelen dan de dataset/model-toegang — bv. een vaste, vooraf
goedgekeurde lijst van toegestane package-namen in plaats van vrije toegang tot heel
PyPI.

## Mijn aanbeveling

**Optie 2**, beperkt tot:
- `huggingface.co` (+ bijhorende CDN-domeinen voor datasets/modellen)
- `raw.githubusercontent.com`

Zonder vrije pip-install-toegang tijdens de uitvoering — packages die vaak nodig zijn
blijven we vooraf in de image installeren (optie 3, al deels gedaan).

Dit dekt het gros van realistische ML/NLP-experimenten, met een **technisch
afdwingbare grens** in plaats van vertrouwen dat de gegenereerde code zich aan de
regels houdt.

## Wat nodig is om dit te bouwen

1. Akkoord over de aanpak (allowlist vs. opener netwerk) — vandaar dat dit een
   bewuste vraag voor je promotor is: het raakt aan hoeveel autonomie je een
   code-genererend systeem geeft.
2. Bevestiging van de exacte domeinlijst.
3. Keuze van het handhavingsmechanisme (bv. een `squid`-proxy-container met een
   allowlist-configuratie, gekoppeld via Docker networking aan de sandbox-container).

Zodra dat vastligt, is de implementatie zelf relatief beperkt — het gaat vooral om
een bewuste, onderbouwde keuze vooraf.
