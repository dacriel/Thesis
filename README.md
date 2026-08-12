# Thesis — een AI-systeem dat zelfstandig CS-onderzoek doet

Het doel van dit project: gegeven enkel een onderzoeksonderwerp (bv. *"hallucination
detection in large language models"* of *"graph coloring algorithm optimization"*),
laat een AI-systeem zelfstandig zowel een **literatuurstudie** als een eigen
**experiment** uitvoeren — zonder menselijke tussenkomst tijdens de uitvoering.

Er zijn drie subsystemen: de literatuurstudie-pipeline, de experiment-pipeline (vier
opeenvolgende stappen), en een laatste module die van beide samen thesishoofdstukken
schrijft.

## Mappenstructuur

```
Thesis/
├── pipeline/                   LITERATUURSTUDIE — scripts, draai vanuit de rootmap
├── data/                       output van de literatuurstudie-pipeline
├── research_design/            EXPERIMENT stap 1: ontwerp + validatie
├── sandbox/                    EXPERIMENT stap 2: veilige uitvoeringsomgeving (Docker)
├── execution/                  EXPERIMENT stap 3: code genereren + draaien + herstellen
├── interpretation/             EXPERIMENT stap 4: resultaten bespreken/duiden
├── thesis_writing/             Method/Results/Discussion-hoofdstukken schrijven
├── archive/                    oude/overbodige code, bewaard als documentatie
├── .env                        bevat OPENAI_API_KEY
└── venv/                       Python virtual environment
```

---

## 1. Literatuurstudie-pipeline (`pipeline/` + `data/`)

Zoekt papers op arXiv rond een breed onderwerp, verdeeld over subonderwerpen, en
schrijft er een samenhangend hoofdstuk over — elk paper wordt samengevat mét een
aparte hallucinatiecheck op die samenvatting.

| Script | Doet wat |
|---|---|
| `literature_study.py` | Kernmodule: arXiv doorzoeken, PDF's ophalen, per paper een gestructureerde extractie maken, en die extractie controleren op verzonnen claims (`check_hallucination`). Ook los draaibaar voor één smal onderwerp. |
| `literature_chapter.py` | Hulpfuncties (referenties opmaken, hoofdstuk opslaan) die door `generate_chapter.py` hergebruikt worden. Ook los draaibaar voor één smal onderwerp. |
| `generate_outline.py` | **Stap 1**: breed onderwerp → 4-6 subonderwerpen met arXiv-zoektermen, in logische leesvolgorde. |
| `run_chapter_pipeline.py` | **Stap 2**: doorloopt elk subonderwerp met de kernpipeline uit `literature_study.py`, met een gedeelde cache zodat eenzelfde paper in meerdere subsecties niet dubbel verwerkt wordt. |
| `generate_chapter.py` | **Stap 3**: schrijft eerst elke subsectie apart (eigen tokenbudget → meer diepgang), en voegt dan pas titel/inleiding/synthese toe — met expliciete hints voor het model wanneer de hallucinatiecheck van stap 2 al iets verdachts vond. |

Draaien (vanuit de Thesis-rootmap):
```bash
python pipeline/generate_outline.py
python pipeline/run_chapter_pipeline.py
python pipeline/generate_chapter.py
```

Output landt in `data/outlines/`, `data/papers/`, `data/pdfs/`, `data/chapters/`.

---

## 2. Experiment-pipeline (`research_design/` → `sandbox/` → `execution/` → `interpretation/`)

Vier opeenvolgende stappen die samen een onderzoeksonderwerp omzetten in een
daadwerkelijk uitgevoerd, kwantitatief experiment mét bespreking — generiek genoeg
voor eender welk CS-subdomein (ML, algoritmes, security, systemen, ...), niet enkel
taken die zich lenen tot "een model op een dataset benchmarken".

### Stap 1 — Ontwerp + validatie (`research_design/design_experiment.py`)

- `design_experiment(topic)`: bedenkt een concreet, haalbaar experiment (JSON-
  specificatie met o.a. `research_question`, `steps`, `required_tools_or_libraries`,
  `expected_output`). Harde regels: geen menselijke tussenkomst, haalbaar op een
  gewone laptop (geen grootschalige training/gespecialiseerde hardware), geen
  verzonnen datasets/tools.
- `validate_experiment_design(spec)`: een **aparte**, strenge check op 6 criteria
  (zelfde principe als `check_hallucination()` los van de extractie zelf — apart
  controleren werkt beter dan alles in 1 prompt proppen). De criteria zijn verdeeld
  in **kerncriteria** (geen mens, haalbaarheid, tool-doel-match — nooit onderhandelbaar)
  en **kwaliteitscriteria** (externe-afhankelijkheden-verificatie, generatie/detectie-
  scheiding, concreetheid — best effort, blokkeert de goedkeuring niet als er maar
  1 van de 3 niet perfect is).
- `revise_experiment_design(...)` + `design_and_validate_experiment(topic,
  max_revision_rounds)`: herzien-en-hervalideren-lus die tot `max_revision_rounds`
  keer probeert een `APPROVED`-verdict te krijgen, en het volledige proces
  (elke poging + elk validatieresultaat) logt.

Output: `research_design/output/`.

### Stap 2 — Sandbox (`sandbox/`)

Een geïsoleerde Docker-omgeving om AI-gegenereerde code veilig uit te voeren, zonder
risico voor de rest van het systeem.

- `sandbox_runner.py` → `run_in_sandbox(code, timeout, allow_network=False)`: schrijft
  een string met Python-code weg en voert ze uit in de `research-sandbox`-container:
  memory/cpu/pids-limieten, harde timeout. Standaard **geen netwerktoegang**
  (`allow_network=False`, ongewijzigd bestaand gedrag). Op `allow_network=True` krijgt
  de container toegang tot een harde, op netwerkniveau afgedwongen **domein-allowlist**
  (zie `NETWORK_ACCESS_PROPOSAL.md`) i.p.v. het volledige internet. Geeft `success`,
  `stdout`, `stderr`, `return_code`, `run_dir` terug.
- `read_output_file(run_dir)`: leest het resultaatbestand (`output.json`) terug dat
  de uitgevoerde code zelf moet wegschrijven.
- `dockerfile`: bouwt de `research-sandbox`-image (Python 3.11-slim + networkx, numpy,
  pandas, scikit-learn, scipy, matplotlib).
- `network_setup.py`: zet de netwerk-infrastructuur op voor `allow_network=True` — een
  interne Docker-netwerk zonder eigen internetroute, en een proxy-container
  (`proxy/dockerfile` + `proxy/squid.conf`, Squid) die als enige doorgang naar buiten
  dient en de domein-allowlist afdwingt. Wordt automatisch aangeroepen, hoeft niet
  apart uitgevoerd te worden.
- `NETWORK_ACCESS_PROPOSAL.md`: het ontwerpdocument achter deze aanpak — welke opties
  overwogen zijn, wat al werkt, en wat nog een bewuste vervolgstap is (o.a. koppeling
  aan de automatische pipeline, en welke HTTP-clientlibraries toe te voegen).

Image (her)bouwen indien nodig:
```bash
docker build -t research-sandbox -f sandbox/dockerfile sandbox/
```

### Stap 3 — Uitvoering met zelfherstel (`execution/execute_experiment.py`)

Verbindt stap 1 en 2: zet een goedgekeurde specificatie om in effectief draaiende
code, en herstelt zichzelf bij fouten.

- `generate_experiment_code(spec, previous_code=None, error_message=None)`: laat het
  taalmodel de `steps` van de specificatie omzetten in een zelfstandig Python-script.
  Harde eisen: geen `input()`/interactie, schrijft altijd concrete resultaten naar
  `/app/output.json`, gebruikt uitsluitend standaardlibrary + networkx/numpy/pandas
  (bij een ontbrekende package: waarschuwen en een haalbaar alternatief gebruiken,
  nooit crashen op een import).
- `execute_and_collect(code)`: voert de code uit via `run_in_sandbox()` en leest het
  resultaat; een run zonder crash maar zonder `output.json` telt ook als mislukking.
- `run_experiment_with_retries(spec, max_attempts=4)`: genereert → voert uit → bij
  falen: genereert opnieuw met de vorige code + exacte foutmelding erbij, zodat het
  model gericht *dat specifieke probleem* oplost in plaats van alles te herschrijven.
  Logt elke poging (code, stdout, stderr, resultaat) in het eindverslag.

Output: `execution/output/`.

### Stap 4 — Interpretatie (`interpretation/interpret_results.py`)

Bespreekt en duidt het uitvoeringsverslag achteraf — grondig, niet enkel een
samenvatting.

- `interpret_results(report)`: krijgt zowel de **originele specificatie** (geplande
  `steps`, `research_question`, `expected_output`) als de **effectief uitgevoerde
  code + stdout + resultaat** te zien, en:
  1. beantwoordt de onderzoeksvraag met de concrete cijfers uit `output.json`;
  2. beoordeelt de **trouw aan de specificatie** — werd alles geïmplementeerd, of
     moest er iets vereenvoudigd/weggelaten worden (bv. door een ontbrekende
     library)? Dit door de geplande stappen expliciet te vergelijken met wat de
     code écht deed;
  3. lijst beperkingen op (vooraf ingeschat + nieuw ontstaan door de vereenvoudiging);
  4. geeft een eerlijk voorbehoud over hoeveel gewicht de resultaten mogen krijgen;
  5. stelt concrete vervolgstappen voor.
- Bij een **mislukt** experiment (geen `output.json` na alle pogingen): geen
  resultaten verzinnen — bespreekt in plaats daarvan wat er misging.

Output: `interpretation/output/`.

### De volledige experiment-pipeline draaien

```bash
python execution/execute_experiment.py       # stap 1 + 2 + 3
python interpretation/interpret_results.py   # stap 4, op het laatste verslag
```
`execute_experiment.py` roept intern `design_and_validate_experiment()` op (stap 1)
en geeft de goedgekeurde specificatie door aan `run_experiment_with_retries()`
(stap 2+3). `interpret_results.py` is bewust een **apart** script — geen automatische
keten — en pakt gewoon het meest recente verslag uit `execution/output/`. Pas het
onderwerp aan onderaan `execute_experiment.py` (`if __name__ == "__main__":`).

---

## 3. Thesishoofdstukken schrijven (`thesis_writing/write_thesis_chapters.py`)

Brengt de literatuurstudie-pipeline en de experiment-pipeline samen tot Engelstalige
tekst: een Method-, Results-, en Discussion-hoofdstuk, voor eender welk onderwerp
waarvoor beide pipelines al gedraaid zijn.

- `load_source_materials(topic)`: laadt de 3 benodigde bronnen (elk optioneel — een
  ontbrekende bron wordt expliciet vermeld, niet verzwegen): het laatste
  uitvoeringsverslag (`execution/output/`, nodig voor Method), het laatste
  interpretatieverslag (`interpretation/output/`, nodig voor Results en Discussion),
  en het laatste literatuurstudie-hoofdstuk (`data/chapters/`, nodig voor Discussion).
- `write_method_chapter()`: beschrijft het onderzoeksdesign, de gebruikte data (of
  waarom er geen externe dataset was), de experimentele opzet op basis van de
  effectief uitgevoerde code, én een paragraaf over de autonome uitvoering zelf (AI-
  gegenereerde code, sandbox, aantal herstelpogingen) — dat laatste is zelf een
  kernonderdeel van de thesis en wordt dus expliciet vermeld, niet verstopt.
- `write_results_chapter()`: rapporteert enkel de concrete cijfers, zonder
  interpretatie (dat komt in Discussion).
- `write_discussion_chapter()`: verbindt de resultaten expliciet met specifieke
  bevindingen/auteurs uit de literatuurstudie (niet enkel een vage verwijzing naar
  "de literatuur"), bespreekt beperkingen eerlijk, en formuleert vervolgstappen.
- Alle 3 systeemprompts bevatten expliciete streefaantallen woorden — zonder die
  instructie perst het model rijke brongegevens vaak samen tot een paar zinnen
  (hetzelfde patroon dat we eerder al bij `generate_chapter.py` tegenkwamen).

Output: `thesis_writing/output/` (leesbare `.md` + volledige `.json` met
bronvermelding).

---

## 4. `archive/` — overbodig geworden code, bewaard als documentatie


- `summarize_paper.py`: vroege voorloper van `literature_study.py`.
- `experiment/`: de **eerste, geautomatiseerde poging** tot een experiment-pipeline,
  vóór de pivot naar de generieke `research_design/`→`sandbox/`→`execution/`-aanpak
  hierboven. Bevat:
  - de originele **handmatige** haalbaarheidstest (`run_experiment.py`,
    `explore_dataset.py`, `explore_model.py`): een zelfgekozen dataset (HaluEval) op
    een zelfgekozen Hugging Face-model laten draaien — het allereerste bewijs dat het
    concept haalbaar was, nog voor er iets geautomatiseerd werd.
  - een geautomatiseerde maar **ML-specifieke** aanpak (`discover_dataset.py`,
    `discover_model.py`, `execute_experiment.py`): zoekt zelfstandig een passende
    Hugging Face-dataset én -model. Werkte, maar enkel voor taken die zich lenen tot
    "dataset + model benchmarken" — vandaar de pivot naar de huidige, domein-
    onafhankelijke aanpak.

Niets hierin wordt nog door de actieve pipeline aangeroepen; het blijft staan als
onderbouwing van de gemaakte ontwerpkeuzes (waarom van aanpak veranderd is).
