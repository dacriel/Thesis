# Voorstel: netwerktoegang voor de sandbox

Status: **onbeperkte internettoegang, geen allowlist meer.** De aanpak is
geëvolueerd in drie stappen:

1. Eerst domein-allowlist afgedwongen via een proxy-container (optie 2
   hieronder) — gebouwd en gekoppeld aan de pipeline na de meeting van
   31 augustus 2026.
2. Diezelfde dag nog uitgebreid met `zenodo.org`/`openml.org` na akkoord van de
   promotoren.
3. **31 augustus 2026 — bewuste keuze om de allowlist volledig los te laten**:
   `run_in_sandbox(..., allow_network=True)` gebruikt nu gewoon Docker's
   standaard bridge-netwerk (volledige internettoegang), zonder domeinfilter.
   De proxy-/allowlist-infrastructuur (`network_setup.py`, `proxy/`) is
   gearchiveerd in `archive/sandbox_network_allowlist/` — niet verwijderd, ter
   documentatie van de eerdere, voorzichtigere aanpak (optie 1 vs. 2 hieronder
   blijft relevant als afweging voor de thesistekst, ook al is optie 1
   uiteindelijk gekozen).

**Gevolg voor de risico-afweging verderop in dit document**: de technische
grens die optie 2 bood (een gegenereerde run kan onmogelijk buiten de
allowlist geraken, ongeacht wat het model probeert) bestaat niet meer. Wat wél
overeind blijft, ongeacht de netwerkpolicy: de regel dat de code-generator
**nooit een niet-geverifieerde URL mag verzinnen** (zie
`execution/execute_experiment.py` en `execution/resolve_dataset.py`) — dat
beschermt tegen een ander probleem (hallucinatie) dan de allowlist deed
(scope-beperking), en blijft dus hoe dan ook nodig.

**Wat al bewezen werkt** (zie `sandbox/sandbox_runner.py`):
- `execution/execute_experiment.py` vraagt automatisch netwerktoegang aan zodra
  `research_design/design_experiment.py` besliste dat een hypothese echte,
  externe data nodig heeft (`requires_external_dataset`), en `resolve_dataset.py`
  zoekt/verifieert dan een concreet, bestaand databestand VOOR er code
  geschreven wordt (zie dat bestand voor waarom dit een aparte stap is).
- Het standaardgedrag (`allow_network` niet meegegeven) blijft **exact** het oude,
  volledig afgesloten gedrag (`--network none`).

**Bewust nog niet gedaan**: `resolve_dataset.py` zoekt/verifieert momenteel
ENKEL via de Hugging Face Hub API. Zenodo/OpenML (en nu, in principe, elke
andere bron) zijn netwerktoegankelijk voor gegenereerde code, maar er is nog
geen zoek-/verificatiestap die daar concrete, bestaande bestanden voor vindt.
Zonder zo'n verificatiestap valt de code-generatie terecht terug op
synthetische data in plaats van te gokken op een domein. Ook **algemene
pip-install tijdens de uitvoering** is bewust nog niet toegevoegd (zie
spanningspunt hieronder) — dat is een aparte beslissing die apart een go/no-go
verdient.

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

### Optie 1 — Volledig open netwerk (uiteindelijk gekozen, 31 augustus 2026)
- ✅ Maximale flexibiliteit: kan in principe elke bron gebruiken die een experiment
  nodig heeft.
- ❌ Geen enkele technische garantie tegen misbruik.
- Oorspronkelijk **niet aanbevolen** voor een systeem dat autonoom code genereert
  én uitvoert (zie de risico's hierboven) — toch gekozen na een bewuste,
  latere beslissing die verkoos de eenvoud/flexibiliteit van geen allowlist
  boven de technische garantie van optie 2. De risico's hierboven blijven
  geldig en zijn dus een bewust aanvaard restrisico, geen weerlegd risico.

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

## Mijn oorspronkelijke aanbeveling (achterhaald sinds 31 augustus 2026)

Dit was mijn advies toen dit voorstel geschreven werd: **optie 2**, beperkt tot
`huggingface.co` (+ CDN), `raw.githubusercontent.com`, later uitgebreid met
`zenodo.org`/`openml.org`. De redenering (technisch afdwingbare grens i.p.v.
vertrouwen op promptregels) staat nog steeds — de student koos er nadien
bewust voor die grens los te laten voor eenvoud/flexibiliteit (optie 1, zie
hierboven). Ik laat deze sectie ongewijzigd staan als documentatie van het
oorspronkelijke advies, niet omdat ze nog het huidige beleid beschrijft.

Nog steeds geldig, ongeacht de netwerkkeuze: zonder vrije pip-install-toegang
tijdens de uitvoering — packages die vaak nodig zijn blijven we vooraf in de
image installeren (optie 3, al deels gedaan).

## Bouwgeschiedenis

1. Akkoord over de aanpak (allowlist vs. opener netwerk) met de promotor —
   geregeld op de meeting van 31 augustus 2026 (allowlist), en diezelfde dag
   nog bijgesteld naar volledig open netwerk (zie boven).
2. De allowlist-implementatie (`squid`-proxy + Docker-netwerken) staat, werkt,
   en is gearchiveerd in `archive/sandbox_network_allowlist/` in plaats van
   verwijderd — herbruikbaar als de keuze ooit terugdraait.
3. De huidige implementatie (`sandbox/sandbox_runner.py`) is minimaal: gewoon
   Docker's standaard bridge-netwerk op `allow_network=True`, `--network none`
   op `False`.
