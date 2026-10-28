# Thesis — een AI-systeem dat zelfstandig CS-onderzoek doet

Het doel van dit project: gegeven enkel een onderzoeksonderwerp (bv. *"hallucination
detection in large language models"* of *"graph coloring algorithm optimization"*),
laat een AI-systeem zelfstandig zowel een **literatuurstudie** als een eigen
**onderzoeksprogramma** van één of meerdere experimenten uitvoeren — zonder menselijke
tussenkomst tijdens de uitvoering.

Er zijn vier subsystemen: de literatuurstudie-pipeline, de experiment-pipeline (een
**onderzoeksprogramma** van 1 tot N samenhangende deelexperimenten, elk met een
kwaliteitslus i.p.v. lineair — zie punt 2), de module die dit alles samenbrengt tot
thesishoofdstukken, en tot slot een beoordelingsagent die het resultaat tegen de
officiële UGent-rubric beoordeelt. `run_pipeline.py` (in de rootmap) verbindt alle
vier tot één commando.

## Mappenstructuur

Sinds 28 oktober 2026 bevatten de codemappen enkel code; alles wat de pipeline genereert staat onder
`outputs/`. Alle uitvoerpaden staan op één plek, in `paths.py` (relatief t.o.v. de werkmap, zodat de dry
run en de testbank hun nep-output in een eigen werkmap kwijt kunnen).

```
Thesis/
├── run_pipeline.py             ORCHESTRATOR: topic -> volledige, beoordeelde thesis
├── run_awake.py                start run_pipeline.py en houdt Windows wakker (lange runs), met log
├── llm_providers.py            centrale model-/providerkeuze per pipeline-stap + kostenmeter
├── paths.py                    centrale uitvoerpaden (alles onder outputs/)
│
├── pipeline/                   LITERATUURSTUDIE (outline, zoeken, selectie, hoofdstuk)
├── research_design/            EXPERIMENT: programma, ontwerp + validatie, onderzoeksdirecteur
├── sandbox/                    EXPERIMENT: veilige uitvoeringsomgeving (Docker)
├── execution/                  EXPERIMENT: agent die code schrijft, test, draait en bewaakt
├── interpretation/             EXPERIMENT: rechter + kwaliteitspoort
├── thesis_writing/             gestructureerd schrijven + LaTeX-project
│   └── latex_template/         lokale kopie van het officiële UGent FEA LaTeX-sjabloon (Apache 2.0)
├── grading/                    LAATSTE agent: beoordeling tegen de officiële rubric
│
├── outputs/                    ALLES wat de pipeline genereert
│   ├── literature/             outlines/, papers/<onderwerp>/, chapters/ (+ bewijstabel), pdfs/ (niet in git)
│   ├── research_design/        onderzoeksprogramma's, hypotheses, ontwerpen, validatie
│   ├── execution/              uitvoeringsverslagen (code, pogingen, agent-trace, output)
│   ├── interpretation/         oordelen van de rechter
│   ├── thesis/                 thesis (.md/.json) + LaTeX-zip per run
│   ├── grading/                beoordelingsrapporten
│   ├── final/                  eindpakket per run (thesis + LaTeX + beoordeling)
│   ├── runs/                   runverslagen; checkpoints/ en console_logs/ (niet in git)
│   └── writing_bench/          uitvoer van thesis_writing/writing_bench.py
│
├── tests/                      offline tests (test_*.py) + testbench/ (uitvoering op vaste specs)
├── dry_run/                    volledige pipeline met nep-LLM, zonder API-kost
├── evaluation/                 procesevaluatie en baselines (eigen output per submap)
├── docs/                       architecture/ (blokschema), thesis/ (eigen masterproef: LaTeX + figuren),
│                               meetings/, reviews/ (nagelezen thesisversies)
├── archive/                    oude/overbodige code en een vroeg voorbeeld, bewaard als documentatie
├── .env                        API-keys (nooit committen)
└── venv/                       Python virtual environment
```

## -2. Opzetten op een nieuwe pc (Windows)

Zo opnieuw opgezet op 26 oktober 2026, nadat de vorige pc kapot ging:

1. **Python 3.12** (python.org of `winget install Python.Python.3.12`) en de **Microsoft Visual C++
   Redistributable x64** (`winget install Microsoft.VCRedist.2015+.x64`) — zonder die laatste laadt
   PyMuPDF (`fitz`) niet ("DLL load failed").
2. **Git** + de repo klonen. Zet `git config core.longpaths true`: sommige outputbestanden hebben
   paden van meer dan 260 tekens (de bestandsnaam bevat het volledige onderwerp).
3. `python -m venv venv` en `venv\Scripts\python.exe -m pip install -r requirements.txt`.
4. **Docker Desktop**, daarna de sandbox-image bouwen (zie Stap 2 hieronder).
5. **`.env`** in de rootmap met minstens `OPENAI_API_KEY=...` (het account moet toegang hebben tot
   `gpt-5.3-codex`) en **`OPENALEX_API_KEY=...`** (gratis via openalex.org/signup → Settings → API key:
   zonder key heeft OpenAlex een dagbudget van ~$0,10, op na een paar runs/tests; met key $1 per dag =
   10.000 credits, een zoekaanvraag kost er 10). Optioneel `DEEPSEEK_API_KEY`, `KIMI_API_KEY`,
   `GLM_API_KEY`, `OPENALEX_MAILTO`. Is het OpenAlex-dagbudget toch op (HTTP 429 met een reset van uren),
   dan gaat de literatuurstap verder ZONDER OpenAlex tot middernacht UTC (`openalex.OpenAlexUnavailable`)
   i.p.v. te wachten.
6. Snelle controle zonder API-kosten: de offline tests in `tests/` (`test_prepare_code.py`,
   `test_agent_session.py`, `test_judge.py`, `test_resume.py`, `test_literature.py`, `test_director.py`;
   `test_bootstrap_sandbox.py` gebruikt Docker).

## -1. Meerdere LLM-providers per pipeline-stap (`llm_providers.py`, nieuw)

Promotor-feedback: test andere modellen dan GPT-4o. I.p.v. in elke module een eigen
`OpenAI()`-client + hardcoded `"gpt-4o"`-string, kiest `llm_providers.py` **centraal**
welk (provider, model)-paar elke pipeline-stap gebruikt — `STAGE_MODELS` daarin
aanpassen verandert het model voor die volledige stap, overal waar hij gebruikt wordt.

- Alle ondersteunde providers (DeepSeek, Kimi/Moonshot, GLM/Zhipu) bieden een
  OpenAI-compatibele API aan — zelfde `openai`-Python-package, enkel `base_url` +
  eigen key verschillen per provider (zie `PROVIDERS` in `llm_providers.py`).
- `get_client_and_model(stage)`: geeft `(client, model)` terug voor een stage-naam.
  Ontbreekt de vereiste `..._API_KEY` in `.env` voor de ingestelde provider van een
  stage, dan valt dit terug op OpenAI/gpt-4o (met een duidelijke waarschuwing) —
  **nooit** stilzwijgend een lege/ongeldige key gebruiken.
- Elke module die vroeger zelf `client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))`
  aanmaakte, roept nu `client, MODEL = get_client_and_model("<stage>")` op.
- Om een stage effectief op een andere provider te zetten: voeg de bijhorende key toe
  aan `.env` (bv. `DEEPSEEK_API_KEY=...`) en verander het `("provider", "model")`-paar
  in `STAGE_MODELS` — geen verdere codewijziging nodig.

Staat vandaag nog overal op OpenAI/gpt-4o (geen andere keys aanwezig); de kandidaat-
provider per stap (op basis van complexiteit — zwaar/middelmatig/licht) staat als
commentaar klaar in `STAGE_MODELS`.

## 0. De volledige pipeline in één commando (`run_pipeline.py`)

```bash
python run_pipeline.py "graph coloring algorithm optimization"
```

Voor een volledige run (uren) beter via `run_awake.py`, met exact dezelfde argumenten: dat houdt
Windows wakker zolang de run loopt (zonder instellingen te wijzigen; een dichtgeklapte laptop slaapt
wel) en schrijft alle output ook naar `outputs/runs/console_logs/<timestamp>.log`:
```bash
python run_awake.py "graph coloring algorithm optimization"
python run_awake.py --resume <run_id>
```

Doorloopt, in volgorde: outline → papers zoeken/verifiëren → literatuurhoofdstuk →
**onderzoeksprogramma** (1 tot N samenhangende deelhypotheses) → per deelhypothese:
methodologie + validatie → **kwaliteitslus** (dataset-resolutie + code + sandbox met
herstel → interpretatie, herhaald indien nodig) →
Introduction/Method/Results/Discussion/Conclusion (één samenhangend document over
ALLE deelexperimenten heen) → **beoordeling tegen de officiële rubric**. Elke stage
wordt apart getimed en apart opgevangen bij falen (`_stage()` in `run_pipeline.py`) —
de belangrijkste ontwerpregels:
- De **literatuurstudie is nooit blokkerend**: faalt ze (of levert ze geen bruikbare
  papers op), dan gaat het onderzoeksprogramma gewoon door — `formulate_research_
  programme()` valt dan vanzelf terug op algemene domeinkennis, zoals voorheen.
- Het **onderzoeksprogramma is wel blokkerend**: zonder minstens 1 geformuleerde
  deelhypothese is er niets om uit te voeren, en de pipeline stopt daar bewust met een
  duidelijke eindstatus (`mislukt`).
- **Eén mislukt deelexperiment stopt de andere NIET** — zelfde "geen single point of
  failure"-filosofie doorgetrokken naar het programma-niveau: elk deelexperiment
  wordt apart ontworpen/uitgevoerd/geïnterpreteerd, en enkel als ALLE deelexperimenten
  mislukken stopt de pipeline. Een individueel **mislukt** experiment stopt zelfs dàt
  deelexperiment niet — `interpret_results()` bespreekt een mislukking eerlijk, dus
  `write_thesis_chapters()` kan daar nog steeds volwaardige hoofdstukken over
  schrijven.
- **Kwaliteitslus (sinds 8 september 2026)**: per deelexperiment draaien uitvoering +
  interpretatie niet meer lineair, maar herhalen — met de reden van de vorige
  mislukking als feedback — zolang `fidelity_to_specification != "volledig"` of het
  hypothese-oordeel `"niet_conclusief"` is (`_quality_gate_passed()`,
  `max_quality_rounds`, standaard 2 extra pogingen). **Bewust NOOIT** omdat de
  hypothese verworpen werd — dat is een geldig resultaat, opnieuw proberen tot een
  gewenst antwoord zou p-hacking zijn. Zie de uitgebreide toelichting bovenaan
  `run_pipeline.py`. **Crasht een stage in een latere ronde** (een exceptie, geen mislukt
  experiment), dan wordt de beste eerdere ronde gebruikt i.p.v. het hele deelexperiment te laten
  vallen (`_keep_best_after_crash()`, sinds 26 oktober 2026: een ontbrekende constante
  `MAX_PREVIOUS_CODE_CHARS` liet elke kwaliteitsronde met de agent meteen crashen, en daardoor
  verdween ook een geslaagde eerste ronde van 50 minuten uit de thesis).
- **Adaptief onderzoeksprogramma (sinds 26 oktober 2026, `research_design/research_director.py`)**:
  het programma plant altijd PRECIES `max_experiments` (standaard 3) deelhypotheses, gerangschikt
  op prioriteit (de eerste moet op zichzelf al een rijk experiment opleveren) — een PLAN, geen lijst
  die volledig uitgevoerd moet worden. (Dit vervangt de vroegere "vrijheid in vorm" van 1-3
  hypotheses: die keuze maakt nu de directeur, op basis van echte resultaten.) De deelexperimenten lopen na elkaar; na elk experiment kiest een
  **onderzoeksdirecteur** `stop` (vraag voldoende beantwoord), `next_planned` (volgende geplande
  hypothese), `adapted` (de volgende geplande hypothese VERVANGEN door een vervolghypothese die
  voortbouwt op de resultaten) of `redesign` (dezelfde hypothese met een nieuwe opzet). Harde regels in
  code: nooit meer experimenten dan geplande deelhypotheses; `redesign` enkel na een ONGELDIGE meting
  (nooit omdat een hypothese verworpen werd — dat zou p-hacking zijn) en hoogstens één keer per
  hypothese; een vervolghypothese moet echt nieuw zijn. Elke beslissing staat in het run-verslag
  (`director_decisions`, checkpoint `research_director_after_<i>`) en wordt in Method beschreven.
  `experiments_planned` = effectief gestarte experimenten, `experiments_max` = de bovengrens.
- **Beoordeling (sinds 8 september 2026)**: de laatste stage van de architectuur —
  zie punt 5 hieronder.

Slaat een geconsolideerd verslag op in `outputs/runs/` (per deelexperiment een eigen
voorvoegsel — `experiment_<i>_design`, `experiment_<i>_execution`,
`experiment_<i>_interpretation`, `experiment_<i>_quality_loop` — zodat ze elkaar niet
overschrijven; plus `experiments_succeeded`/`experiments_planned` op het topniveau) —
de gedetailleerde output van elke stage zelf blijft ook gewoon op zijn eigen plek staan
(`data/`, `outputs/research_design/`, enz.). `final_status` is één van: `compleet`,
`compleet_zonder_literatuur`, `compleet_zonder_beoordeling`,
`compleet_zonder_literatuur_en_beoordeling` (elk optioneel met een
`_gedeeltelijke_experimenten`-toevoeging als niet elk gepland deelexperiment slaagde),
`gedeeltelijk_geen_thesishoofdstukken`,
`gedeeltelijk_geen_enkel_experiment_geslaagd`, `mislukt`.

---

## 1. Literatuurstudie-pipeline (`pipeline/` → `outputs/literature/`)

Zoekt papers op arXiv EN OpenAlex rond een breed onderwerp, verdeeld over subonderwerpen,
selecteert er streng de beste uit, maakt per paper een gecontroleerde extractie, en schrijft er
een samenhangend hoofdstuk over — plus een **bewijstabel** waarop het onderzoeksprogramma steunt.

**Selectie (27 oktober 2026).** Versie 2 maakte de inhoud betrouwbaar, maar niet de KEUZE van de papers: in de
run van 26 okt dwaalde de outline af (domeinadaptatie, pose-estimatie, voertuig-herkenning), ontbraken de
standaardwerken (Mixup, CutMix, AutoAugment, RandAugment, het overzicht van Shorten & Khoshgoftaar) en telde een
Zenodo-figuur als paper. Nu:
- **Outline** (`generate_outline.py`): vaste opbouw (standaardmethodes -> families van de kernmethode zelf ->
  empirische inzichten in de setting van het onderwerp), geen aanpalende vakgebieden of andere leerparadigma's,
  en `core_terms`: elke zoekopdracht moet een kernterm bevatten (deterministisch gecontroleerd, anders opnieuw
  met feedback).
- **Standaardwerken**: de outline stelt per gevestigde methode het introducerende paper voor (+ overzichts-
  artikelen); `verify_seminal_works()` aanvaardt er enkel die OpenAlex op titel, eerste auteur en jaar (±1)
  terugvindt. Ze krijgen een gewone relevantiescore, maar gaan bij gelijke score voor. Daarnaast per
  subonderwerp een op citaties gesorteerde OpenAlex-zoekopdracht. Metrieken: `seminal_proposed/verified/
  not_found/metadata_mismatch/in_review` (verzonnen titels zijn zo meetbaar).
- **Geen niet-papers**: OpenAlex-zoekopdrachten enkel op type article/preprint/review/book-chapter, plus een
  titelfilter (`looks_like_non_paper`: Figure/Table/Supplementary/Erratum/...).
- **Relevantie**: een specifiek toepassingsdomein (medisch, emotie, landbouw, ...) bij een algemeen onderwerp is
  hooguit 3; een andere taak (pose-estimatie, detectie, segmentatie, ...) hooguit 2.
- **Goedkope selectietest**: `python pipeline/preview_selection.py "<onderwerp>"` doet outline + verificatie +
  zoeken + scoren + selecteren zonder extractie (~€0,30) en toont de selectie per subonderwerp. Op het
  augmentatie-onderwerp: 5 coherente subonderwerpen, Mixup/CutMix/AutoAugment/RandAugment/Shorten geverifieerd,
  geen medische of off-topic papers meer. Tests: `tests/test_literature_selection.py`.

**Versie 2 (26 oktober 2026).** De eerste volledige run op de nieuwe pc toonde vier zwaktes: dunne
extracties (223-321 woorden per paper), weinig papers (9 in totaal, één subonderwerp met 0), een
milde JA/NEE-relevantiecheck, en een hallucinatiecheck die problemen enkel signaleerde — waarna een
deelhypothese toch op een gemarkeerd, niet-peer-reviewed preprint gebouwd werd. Nu, per stap:
1. **Breed zoeken, streng selecteren:** de outline geeft 2-3 alternatieve zoekopdrachten per
   subonderwerp; per opdracht kandidaten uit arXiv én OpenAlex (dat ook tijdschrift-/conferentie-
   papers en citatieaantallen kent); elke kandidaat krijgt een **relevantiescore 1-5** met reden
   (enkel 4-5 komen in aanmerking); selectie op score, dan peer review, citaties, beschikbare PDF.
   Minder dan 2 papers → extra zoekopdrachten met andere terminologie; nog steeds 0 → het
   subonderwerp vervalt (geen "no papers found"-sectie meer).
2. **Gestructureerde extractie:** JSON-velden (onderzoeksvraag, methode, experimentele opzet,
   resultaten, beperkingen) + een lijst **kerncijfers** (metriek, waarde, conditie) + citaten; te
   korte velden worden apart opnieuw gevraagd.
3. **Controles die ingrijpen:** citaten en kerncijfers worden **deterministisch** tegen de PDF-tekst
   gecontroleerd (wat er niet letterlijk in staat, wordt geschrapt); een gestructureerde
   hallucinatiecheck + **herstellus** (max. 2 rondes, met de gevonden problemen als feedback);
   blijft er iets over, dan is het paper **niet betrouwbaar**.
4. **Bewijstabel** (`outputs/literature/chapters/<hoofdstuk>_evidence.json`): per paper cite-as, peer review,
   citaties, betrouwbaarheid, kerncijfers. Het onderzoeksprogramma mag enkel betrouwbare papers
   citeren — **deterministisch gecontroleerd**, met een nieuwe poging bij een fout.
5. **Metrieken** (paper-index → `metrics`, en in het run-verslag bij `literature_papers`): papers per
   subonderwerp, % volledige tekst, % peer reviewed, % gemarkeerd/hersteld/onbetrouwbaar, lengte
   van de extracties, geschrapte citaten en cijfers.

| Script | Doet wat |
|---|---|
| `literature_study.py` | Kernmodule: zoeken (gedeelde, beleefde arXiv-client), kandidaten uit arXiv/OpenAlex, PDF's ophalen, **geverifieerde extractie** (`extract_with_verification()`). De oude functies (`extract_deep_summary`, `check_hallucination`) blijven voor de modelvergelijking. |
| `openalex.py` | Gedeelde, **deterministische** OpenAlex-functies: zoeken, abstracts, jaren (ook uit het arXiv-ID), venue/peer review, en `match_work()` (titel + eerste auteur + jaar). Ook gebruikt door de baseline-vergelijking. |
| `literature_chapter.py` | Hulpfuncties (referenties opmaken, hoofdstuk opslaan) die door `generate_chapter.py` hergebruikt worden — inclusief de publicatiestatus (peer reviewed of nog preprint) per paper, zowel in de brontekst voor het model als in de referentielijst. |
| `generate_outline.py` | **Stap 1**: breed onderwerp → 4-6 subonderwerpen met elk 2-3 alternatieve zoekopdrachten, in logische leesvolgorde. |
| `check_publication_status.py` | Bepaalt via **OpenAlex** of een arXiv-paper ondertussen peer reviewed gepubliceerd is, en hoe vaak het geciteerd wordt. Sinds 26 oktober 2026 zonder taalmodel: hetzelfde paper = titel + eerste auteur + jaar (±3) (het Asik/Matula-geval blijft correct afgewezen). Claimt bewust GEEN peer review bij onduidelijke data. Faalt nooit hard. |
| `run_chapter_pipeline.py` | **Stap 2**: per subonderwerp zoeken → scoren → selecteren → verwerken, met een gedeelde cache zodat eenzelfde paper in meerdere subsecties niet dubbel verwerkt wordt; schrijft ook de niet-geselecteerde kandidaten (met score en reden) weg, zodat de selectie na te gaan is. |
| `generate_chapter.py` | **Stap 3**: schrijft eerst elke subsectie apart (eigen tokenbudget → meer diepgang), en voegt dan pas titel/inleiding/synthese toe — met een waarschuwing voor het model bij problemen die na de herstellus overbleven. Bouwt ook de bewijstabel. |

**arXiv-rate-limiting (fix 26 oktober 2026):** van 23 tot 27 september faalde de literatuurstudie in
elke run met `HTTP 406`: arXiv blokkeert tijdelijk een IP dat te snel vraagt (eerst 429, dan 406). De
code lokte dat uit (per zoekopdracht een nieuwe `arxiv.Client()`, dus geen 3s-regel over opdrachten
heen, plus twee lagen snelle retries en `page_size=100`). Nu: één gedeelde client met 3s tussen
alle verzoeken (ook de PDF-downloads), kleine pagina's, een lange oplopende wachttijd bij 406/429/5xx
(30/60/120/240s), en één mislukt subonderwerp laat de rest niet meer falen — enkel als ALLE
subonderwerpen mislukken faalt de stage. Mislukte zoekopdrachten staan in `failed_searches` in de
paper-index.

Draaien (vanuit de Thesis-rootmap):
```bash
python pipeline/generate_outline.py
python pipeline/run_chapter_pipeline.py
python pipeline/generate_chapter.py
```

Output landt in `outputs/literature/outlines/`, `outputs/literature/papers/`, `outputs/literature/pdfs/`, `outputs/literature/chapters/`.

---

## 2. Experiment-pipeline (`research_design/` → `sandbox/` → `execution/` → `interpretation/`)

Vijf opeenvolgende stappen die samen een onderzoeksonderwerp omzetten in een
daadwerkelijk uitgevoerd, kwantitatief onderzoeksprogramma mét bespreking — generiek
genoeg voor eender welk CS-subdomein (ML, algoritmes, security, systemen, ...), niet
enkel taken die zich lenen tot "een model op een dataset benchmarken".

### Stap 0 — Onderzoeksprogramma (`research_design/formulate_research_programme.py`)

De EERSTE stap van het wetenschappelijk proces, bewust vóór er over methodologie
wordt nagedacht — een expliciete vraag van de promotoren (meeting 31 augustus 2026).
Sinds 8 september 2026 vervangt dit de vroegere "1 hypothese"-stap: i.p.v. één
losstaande hypothese formuleert het systeem een KLEIN onderzoeksprogramma — één
overkoepelende onderzoeksvraag, uitgewerkt in 1 tot `max_hypotheses` (standaard 3)
deelhypotheses.

- `formulate_research_programme(topic, max_hypotheses=3)`: laadt, indien beschikbaar,
  de bestaande literatuurstudie voor dit onderwerp (`outputs/literature/chapters/`, via dezelfde
  `load_literature_text()` als voorheen) en formuleert in ÉÉN LLM-aanroep de
  overkoepelende vraag + alle deelhypotheses samen — bewust niet N losse aanroepen,
  zodat het model ze doelbewust op elkaar kan afstemmen (zie
  `PROGRAMME_SYSTEM_PROMPT`). Elke deelhypothese krijgt een verplicht
  `relation_to_other_hypotheses`-veld dat later letterlijk hergebruikt wordt in
  Introduction/Discussion om de samenhang te bewaken.
- **Vrijheid in vorm (expliciete studentfeedback, 8 september 2026): "het hoeven niet
  per se aparte experimenten te zijn, het kan ook één groter experiment zijn — anders
  gaat alles dezelfde vorm aannemen".** `max_hypotheses` is een BOVENGRENS, geen
  verplicht aantal: het model kiest zelf 1 tot `max_hypotheses` deelhypotheses,
  naargelang wat het onderwerp echt vraagt. Eén enkele, rijkere hypothese — getoetst
  via één groter experiment met meerdere condities/schaalgroottes/trials (zie de
  "RIJKDOM"-eis in `design_experiment.py`, punt 1 hieronder) — is een even geldige
  uitkomst als meerdere kleinere, samenhangende deelexperimenten. Dit voorkomt dat
  elke gegenereerde thesis er kunstmatig hetzelfde uitziet ongeacht onderwerp/
  hypothese; `write_thesis_chapters.py` (punt 3) schrijft dan ook merkbaar anders af
  naargelang 1 dan wel meerdere deelexperimenten geslaagd zijn (geen geforceerde
  sub-secties bij 1 experiment).
  Zonder literatuurstudie valt dit terug op deelhypotheses gebaseerd op algemene
  domeinkennis — expliciet gemarkeerd via `based_on_literature: false` per
  deelhypothese, niet verstopt. Dit is meteen het punt waar de twee pipelines
  (literatuurstudie + experiment) elkaar rechtstreeks voeden.
- `formulate_hypothesis.py` (de oorspronkelijke, enkelvoudige versie van deze stap)
  bestaat nog en wordt hergebruikt (`load_literature_text()`), en blijft de directe
  ingang voor `design_and_validate_experiment()` — het pad dat `execution/
  execute_experiment.py` los (zonder `run_pipeline.py`) gebruikt, zie "De volledige
  experiment-pipeline draaien" hieronder.

### Stap 1 — Methodologie + validatie (`research_design/design_experiment.py`)

- `design_experiment(topic, hypothesis)`: ontwerpt een concrete, haalbare
  METHODOLOGIE om specifiek de gegeven hypothese te toetsen (JSON-specificatie met
  o.a. `research_question`, `steps`, `required_tools_or_libraries`,
  `requires_external_dataset` + `dataset_justification`, `expected_output`). Of een
  echte externe dataset nodig is, is hier een BEWUSTE, onderbouwde methodologische
  keuze — geen impliciete beslissing die pas tijdens de implementatie (stap 3) valt.
  Harde regels: geen menselijke tussenkomst, haalbaar op een gewone laptop, geen
  verzonnen datasets/tools. **Sinds 31 augustus 2026 ook verplicht "rijk"**: geen
  kale eenmalige A/B-vergelijking meer, maar standaard meerdere condities/
  schaalgroottes/parameterwaarden EN voldoende herhaalde metingen voor een
  spreiding (gemiddelde ± standaardafwijking) — dit was het grootste knelpunt
  voor een volwaardige gegenereerde thesis: te weinig gemeten data om een rijk
  Results/Discussion-hoofdstuk over te schrijven.
- `validate_experiment_design(spec)`: een **aparte**, strenge check op 9 criteria
  (zelfde principe als `check_hallucination()` los van de extractie zelf — apart
  controleren werkt beter dan alles in 1 prompt proppen). De criteria zijn verdeeld
  in **kerncriteria** (geen mens, haalbaarheid, tool-doel-match, **hypothese-
  alignment** — nooit onderhandelbaar) en **kwaliteitscriteria** (dataset-keuze
  onderbouwd + geverifieerd, generatie/detectie-scheiding, concreetheid,
  **rijkdom**, **wetenschappelijke geldigheid** — best effort, blokkeert de goedkeuring
  niet als er maar 1 van de 5 niet perfect is).
- `revise_experiment_design(...)` + `design_and_validate_experiment(topic,
  max_revision_rounds)`: roept eerst `formulate_hypothesis()` aan, dan de
  herzien-en-hervalideren-lus die tot `max_revision_rounds` keer probeert een
  `APPROVED`-verdict te krijgen. Logt het volledige proces (hypothese + elke
  poging + elk validatieresultaat + `duration_seconds` — tijd en aantal
  revisierondes zijn zelf bruikbaar als evaluatiemetriek). Binnen `run_pipeline.py`
  gebruikt elk deelexperiment i.p.v. deze functie `_design_and_validate_from_
  hypothesis(topic, hypothesis, max_revision_rounds)` — exact dezelfde ontwerp-
  en-hervalideer-lus, maar vertrekkend van de AL GEGEVEN deelhypothese uit het
  onderzoeksprogramma (punt 0) in plaats van zelf een nieuwe, mogelijk
  ongerelateerde hypothese te formuleren.

Output: `outputs/research_design/`.

### Stap 2 — Sandbox (`sandbox/`)

Een geïsoleerde Docker-omgeving om AI-gegenereerde code veilig uit te voeren, zonder
risico voor de rest van het systeem.

- `sandbox_runner.py` → `SandboxJob(code, allow_network, workdir)`: start een script in de
  `research-sandbox`-container (memory/cpu/pids-limieten) en geeft de aanroeper de
  controle: `poll()`, `stdout()`, `seconds_since_output()`, `resource_usage()` en `kill()`.
  Er is **geen vaste tijdslimiet** (sinds 4 oktober 2026, op vraag van de student: het
  experiment mag zo lang duren als nodig is); wie het script aanstuurt bewaakt het zelf.
  `run_in_sandbox(code, timeout=None, allow_network=False)` is de blokkerende variant
  (optionele timeout) voor eenvoudige aanroepen en tests. Standaard **geen
  netwerktoegang** (`--network none`); op `allow_network=True` **onbeperkte**
  internettoegang (Docker's bridge-netwerk) — sinds 31 augustus 2026 bewust zonder
  domeinrestrictie (zie `NETWORK_ACCESS_PROPOSAL.md` voor de eerdere allowlist-aanpak).
  Een optionele `workdir` wordt als `/work` gemount (enkel voor verkenningen van de
  agent, zodat die data kan cachen).
- `read_output_file(run_dir)`: leest het resultaatbestand (`output.json`) terug dat
  de uitgevoerde code zelf moet wegschrijven.
- `dockerfile`: bouwt de `research-sandbox`-image (Python 3.11-slim + networkx, numpy,
  pandas, scikit-learn, scipy, matplotlib, pyarrow — nodig om `.parquet`-bestanden
  te lezen, het formaat van veel Hugging Face-datasets — en de CPU-versies van torch +
  torchvision). **Alle versies vastgezet** (sinds 26 oktober 2026; voorheen nam elke rebuild de
  dan nieuwste versies, reproduceerbaarheid).
- **Voorgeïnstalleerde datasets** (`build_datasets.py`, sinds 26 oktober 2026): CIFAR-10, MNIST
  en Fashion-MNIST staan als NumPy-arrays in `/datasets/<naam>.npz` (`x_train`, `y_train`,
  `x_test`, `y_test`, `classes`), opgehaald van Hugging Face op een vaste revisie, met harde
  controles op aantallen en klassen tijdens de build. Reden: torchvision haalt CIFAR-10 van de
  server van de University of Toronto, die vanaf onze verbinding 30-45 minuten per download
  nodig had — en elke (zelfstandige) eindrun van de agent downloadde opnieuw. De agent-, ontwerp-
  en rechter-prompts weten dat deze bestanden er staan; ze gebruiken is geen afwijking van de
  specificatie.
- `NETWORK_ACCESS_PROPOSAL.md`: het ontwerpdocument achter deze aanpak — welke opties
  overwogen zijn, wat uiteindelijk gekozen is (onbeperkt, optie 1), en wat nog een
  bewuste vervolgstap is (o.a. een aparte, strengere beslissing over
  pip-install-tijdens-uitvoering). De eerder gebouwde domein-allowlist (Squid-proxy +
  Docker-netwerken) staat, gearchiveerd, in `archive/sandbox_network_allowlist/`.

Image (her)bouwen indien nodig:
```bash
docker build -t research-sandbox -f sandbox/dockerfile sandbox/
```

`sandbox/runs/<run-id>/` (het script + output + evt. plot per poging) staat sinds
8 september 2026 in `.gitignore` en wordt niet meer bijgehouden — puur scratch, de
code+stdout+stderr+output van elke poging zit al volledig in
`outputs/execution/*.json` (`attempts_log`), en een eventuele plot wordt al
gekopieerd naar het definitieve thesisdocument (`outputs/thesis/`, en van
daaruit naar `outputs/final/`, zie punt 5). Niets in `sandbox/runs/` is dus de
enige kopie van iets waardevols.

### Stap 3 — Uitvoering door een agent (`execution/agent_executor.py`, `execution/execute_experiment.py`)

Verbindt stap 1 en 2: een model voert de goedgekeurde specificatie **interactief** uit in
de sandbox, in plaats van één blind script te genereren dat bij een fout opnieuw wordt
geprobeerd (die aanpak crashte in ~75% van de rondes en leverde bij succes zelden een
trouwe implementatie op). Er is **geen vaste tijdslimiet**: het model schat zelf in wat
haalbaar is en bewaakt of iets blijft hangen.

**Convergentie, kwaliteitspoort en gedeeld protocol (sinds 27 oktober 2026).** Analyse van de run van 26 oktober
(offline, op de bestaande output) toonde dat **alle drie de experimenten ondergetraind** waren: bij 37/50 runs van
experiment 1 (plafond 8, patience 2), 18/20 van experiment 2 (plafond 30, patience 6) en de meeste 5%-runs van
experiment 3 lag de beste validatie-epoch zo dicht bij het plafond dat early stopping nooit kon afgaan. De
conclusie "augmentatie helpt niet" was dus niet te scheiden van "te kort getraind". Daarom:

- `execution/convergence.py`: de agent schrijft per conditie `training_convergence`
  (`{"max_epochs", "patience", "best_epochs": [...]}`, mag genest). Een run is "door het plafond gestopt" als zijn
  beste epoch in de laatste `max(patience, 10 % van het plafond, 2)` epochs valt; bij meer dan 30 % van de runs van
  een conditie is de meting **ongeldig**. De agent krijgt die controle meteen na een geslaagde eindrun te zien (zo
  herstelt hij het vóór de rechter, zonder kwaliteitsronde), en `enforce_consistency()` past ze deterministisch toe.
  De agent-prompt verbiedt tijdwinst via een lager epoch-plafond (eerder minder condities of een kleinere subset).
- Kwaliteitspoort: stapstatus **`niet_nodig`** voor een voorwaardelijke stap waarvan de voorwaarde zich niet
  voordeed (bv. een terugvalpad voor een dataset die gewoon beschikbaar was); telt als uitgevoerd. Ontwerp, validatie
  en revisie vragen voor de voorgeïnstalleerde CIFAR-10/MNIST/Fashion-MNIST geen verificatie- of terugvalstap meer.
  Aanleiding: de kwaliteitsronde van experiment 2 (~65 min) kwam enkel door een niet-uitgewerkte HF-fallback.
  Live gecontroleerd (1 rechter-aanroep op die ronde-0-output): trouw nu "volledig"; de meting wordt wel ongeldig
  verklaard, nu om de juiste reden (niet geconvergeerd).
- **Kleine afwijkingen (29 oktober 2026, `interpret_results.quality_gate`)**: de rechter geeft per afwijking
  (`gap_impacts`) aan of ze de conclusie kan raken. "Gedeeltelijk" trouw haalt de poort als geen stap ontbreekt, de
  meting geldig is, het verdict conclusief is en ELKE afwijking `affects_conclusion: false` heeft (bij twijfel true;
  ontbreekt een oordeel, dan geldt de strikte regel). Die afwijkingen gaan als `minor_deviations_accepted` naar de
  feitenfiche en worden in Method als beperking gemeld. De beslissing staat in `quality_gate` van elk oordeel en als
  `quality_gate_passed` per ronde in het runverslag. Aanleiding: in de validatierun van 28 oktober kostte 16 % i.p.v.
  20 % trainingsdata (voor alle condities gelijk, meting geldig, hypothese duidelijk bevestigd) een volledige
  herhaling van 2 u 20. Tests: `tests/test_judge.py`.
- **Onderwerpcontrole (29 oktober 2026, `run_pipeline.check_topic`)**: een onderwerp met `: < > " | ? *` of een
  backslash, of langer dan 140 tekens, wordt geweigerd vóór de eerste API-aanroep (het onderwerp komt in
  bestandsnamen; Windows weigert die tekens en paden boven 260 tekens).
- **Gedeeld protocol**: het meest recente experiment met een geldige meting is het referentieprotocol voor het
  volgende (`run_pipeline._protocol_reference/_protocol_context`). Het ontwerp krijgt zijn opzet als context
  (hergebruik data, model, training, seeds en statistiek; wijzigingen in `protocol_changes`), de agent krijgt zijn
  code als vertrekpunt, en de spec bewaart `protocol_reference_experiment` (de Method-tekst vermeldt het). Het
  programma-ontwerp vraagt deelhypotheses die elk één factor t.o.v. die basisopzet veranderen.
- Tests: `tests/test_convergence.py` (op de echte output van 26 okt).

- `run_experiment_with_retries(spec, allow_network, fidelity_feedback, previous_code, reference_code)`
  (in `execute_experiment.py`) roept `run_experiment_agentic()` aan. `fidelity_feedback` en
  `previous_code` komen uit de kwaliteitslus van `run_pipeline.py`.
- De agent heeft vier tools: `run_python` (verkennende run, persistente `/work`),
  `submit_final` (de officiële, zelfstandige eindrun die `/app/output.json` moet
  schrijven), `check_job` (status: duur, tijd sinds laatste output, CPU/geheugen, stdout)
  en `kill_job`. Hoogstens één run tegelijk. Na een geslaagde eindrun controleert het model
  elke specstap tegen code en output en dient zo nodig opnieuw in. Gpt-5.x/codex-modellen
  gebruiken de Responses-API, andere modellen chat.completions met tools.
- Overgebleven grenzen zijn aantallen (`MAX_EXPLORE_CALLS`, `MAX_SUBMITS`,
  `MAX_TOTAL_CALLS`): een vangnet tegen lussen en onbeperkte kosten, geen tijdslimiet.
- Deterministische hulp (zonder LLM) in `execute_experiment.py`: `prepare_code()` installeert
  imports automatisch (één pip-bootstrap, torch/torchvision/numpy vastgepind; TensorFlow/
  Keras/JAX niet automatisch), vult vergeten imports aan en controleert de syntaxis;
  `build_error_context()` + `_targeted_hint()` maken van een crash een gerichte
  foutbeschrijving; `collect_result()` leest `output.json`/`plot.png` (een run zonder
  `output.json` telt als mislukking).
- Het uitvoeringsrapport behoudt de vroegere structuur (`attempts_log` met de eindindieningen,
  `final_output`, `success`, ...) en voegt `agent_trace`, `agent_tool_calls` en
  `agent_final_message` toe, zodat interpretatie en kwaliteitspoort ongewijzigd werken.
- `resolve_dataset.py` (sinds 5 okt 2026 standaard UIT voor de agent; aan te zetten met
  `AGENT_DATASET_RESOLVER=1` — de agent zoekt en verifieert zelf een dataset): leest `spec["requires_external_dataset"]` (de beslissing uit
  stap 1) over — geen aparte, mogelijk inconsistente LLM-check meer. Zoekt en
  verifieert dan een ECHT, bestaand databestand op de Hugging Face Hub API vóór er
  ooit code geschreven wordt. Sinds de sandbox onbeperkte internettoegang heeft (zie
  `sandbox/NETWORK_ACCESS_PROPOSAL.md`) is de sandbox zelf niet meer de beperkende
  factor voor andere bronnen (Zenodo, OpenML, ...) — enkel deze module heeft nog
  geen eigen zoek-/verificatiestap voor die bronnen (blijft nodig, ongeacht de
  netwerkpolicy, om verzonnen URL's te vermijden).


**Testbank** (`tests/testbench/`): draait enkel uitvoering → interpretatie → kwaliteitspoort
vanaf een kant-en-klare specificatie (geen literatuur/ontwerp/thesis), met dezelfde functies als
de echte pipeline. `python tests/testbench/run_testbench.py --list | --spec NAAM |
--idea "..." [--repeat N] [--rounds K] [--codegen-model gpt-5.3-codex]`; uitvoer in
`tests/testbench/runs/`. Testcases staan in `specs/`; `test_prepare_code.py` en
`test_agent_session.py` testen de hulpfuncties en de job-logica zonder Docker/LLM,
`test_bootstrap_sandbox.py` de pip-bootstrap in een echte sandbox, `make_v2_specs.py`
herontwerpt een testcase met het huidige ontwerpproces en `analyze_fidelity.py` analyseert
waarom rondes de kwaliteitspoort niet halen.

Output: `outputs/execution/`.

**Hervatten van een run:** elke geslaagde stage van `run_pipeline.py` schrijft een checkpoint naar
`outputs/runs/checkpoints/<run_id>/`. Het run-id staat bij de start van elke run. Na een crash of
onderbreking (bv. na een uur agent-uitvoering): `python run_pipeline.py --resume <run_id>`. Geslaagde stages
(inclusief elke uitvoering en interpretatie) worden dan overgeslagen en hun opgeslagen resultaat hergebruikt;
mislukte stages worden opnieuw geprobeerd. Granulariteit is de stage: crasht de agent midden in een
uitvoering, dan begint enkel dat deelexperiment opnieuw. Testen: `tests/test_resume.py`.

**Model van de agent:** `code_generation` draait via `EVALUATION_STAGE_OVERRIDES` in `llm_providers.py` op
`gpt-5.3-codex` (Responses-API); alle andere stages blijven op gpt-4o zolang
`FORCE_SINGLE_MODEL_FOR_EVALUATION` aan staat.

### Stap 4 — Interpretatie (`interpretation/interpret_results.py`)

Bespreekt en duidt het uitvoeringsverslag achteraf — grondig, niet enkel een
samenvatting.

- `interpret_results(report)`: krijgt zowel de **originele specificatie**
  (`hypothesis`, geplande `steps`, `research_question`, `expected_output`) als de
  **effectief uitgevoerde code + stdout + resultaat** te zien, en:
  1. beantwoordt de onderzoeksvraag met de concrete cijfers uit `output.json`;
  2. velt een **hypothese-oordeel**: bevestigd, verworpen, gedeeltelijk, of niet
     conclusief — strikt op basis van de cijfers, niet van wat "verwacht" was;
  3. beoordeelt de **trouw aan de specificatie** — werd alles geïmplementeerd, of
     moest er iets vereenvoudigd/weggelaten worden (bv. door een ontbrekende
     library)? Dit door de geplande stappen expliciet te vergelijken met wat de
     code écht deed;
  4. lijst beperkingen op (vooraf ingeschat + nieuw ontstaan door de vereenvoudiging);
  5. geeft een eerlijk voorbehoud over hoeveel gewicht de resultaten mogen krijgen;
  6. stelt concrete vervolgstappen voor.
- Bij een **mislukt** experiment (geen `output.json` na alle pogingen): geen
  resultaten verzinnen — bespreekt in plaats daarvan wat er misging.

Output: `outputs/interpretation/`.

**De rechter (sinds 5 oktober 2026, `interpret_results.py`):** de kwaliteitspoort blijft ongewijzigd
(fidelity `volledig` én verdict niet `niet_conclusief`), maar het oordeel is nu onderbouwd en consistent:
- `step_checklist`: per specstap een status (`geimplementeerd`/`gedeeltelijk`/`ontbreekt`) mét bewijs uit
  code of output, plus `undeclared_deviations`. `enforce_consistency()` leidt de fidelity DETERMINISTISCH
  uit die checklist af (`volledig` ⇔ alle stappen geïmplementeerd en geen niet-gemelde afwijkingen); het
  oorspronkelijke LLM-oordeel blijft bewaard als `assessment_llm`.
- `measurement_validity`: kan de meting de hypothese echt toetsen? Concrete drempels: baseline ≥ ~2× kansniveau,
  trainingsloss ≥ ~25 % gedaald (of early stopping/plateau), voldoende seeds, geen mislukte sanity check. Is de
  meting ongeldig, dan wordt het verdict `niet_conclusief` (origineel verdict bewaard) — dit gaat over de
  meting, niet over of de hypothese bevestigd werd, dus geen p-hacking. De kwaliteitslus geeft deze
  tekortkomingen mee als feedback aan de volgende ronde.
- De rechter draait op `gpt-5.3-codex` (Responses-API, via `EVALUATION_STAGE_OVERRIDES`).

**Reproduceerbaarheid:** `requirements.txt` pint de Python-pakketten van het project. Elk uitvoeringsrapport bevat een
blok `reproducibility` (agentmodel, git-commit en of de werkmap vuil was, sandbox-image-id en de exacte
pakketversies in de sandbox, via een `atexit`-dump naar `/app/pip_freeze.txt`); elk pipeline-verslag bevat
`reproducibility.models_per_stage`. LLM-aanroepen blijven niet-deterministisch; de seeds van het experiment zelf
staan in de code en in `output.json`. Offline tests: `tests/test_judge.py`.

### De volledige experiment-pipeline draaien

```bash
python execution/execute_experiment.py       # stap 1 + 2 + 3
python interpretation/interpret_results.py   # stap 4, op het laatste verslag
```
`execute_experiment.py` roept intern `design_and_validate_experiment()` op (stap 1)
en geeft de goedgekeurde specificatie door aan `run_experiment_with_retries()`
(stap 2+3). `interpret_results.py` is bewust een **apart** script — geen automatische
keten — en pakt gewoon het meest recente verslag uit `outputs/execution/`. Pas het
onderwerp aan onderaan `execute_experiment.py` (`if __name__ == "__main__":`).

---

## 3. Thesishoofdstukken schrijven (`thesis_writing/write_thesis_chapters.py`)

Brengt de literatuurstudie-pipeline en de experiment-pipeline samen tot de volledige
gegenereerde thesis: **Introduction, Literature Review, Method, Results, Discussion,
Conclusion**, voor eender welk onderwerp waarvoor beide pipelines al gedraaid zijn. Dit
is het autonome eindproduct van het systeem over een gegeven onderwerp, niet de eigen
masterproef van de student over dit systeem zelf (zie ook `run_pipeline.py`, dat deze
stap als laatste aanroept).

**Gestructureerd schrijven (sinds 27 oktober 2026).** De eerste run met 3 experimenten gaf een Method-hoofdstuk
van ~150 woorden per experiment, een feitelijke fout ("synthetic data" terwijl het CIFAR-10 was) en een
Discussion met verzonnen koppelingen aan de literatuur: één aanroep per hoofdstuk, het model moest zelf de
details uit code en ruwe JSON halen, en niets controleerde het resultaat. Nu, met hetzelfde recept als de
literatuurstudie v2:

1. **Feitenfiche per experiment** (`thesis_writing/fact_sheet.py`, gpt-5.3-codex): concrete feiten over data,
   model en training, condities, evaluatie, resultaten en afwijkingen, gehaald uit spec + uitgevoerde code +
   output. Elk getal in een feit moet in die bronnen voorkomen, anders valt het feit weg. Daarbij de feiten
   die de pipeline zelf kent (oorsprong, beslissing van de onderzoeksdirecteur, pogingen, kwaliteitsrondes
   met wat elke ronde rapporteerde, oordeel en trouw van de rechter, `dataset_used` uit de output).
2. **Vaste sectieplannen** (`thesis_writing/chapter_plans.py`): Method krijgt per experiment zes subsecties
   (hypothese en motivatie, data, model en training, condities, evaluatie en statistiek, uitvoering en
   kwaliteitscontrole), Results drie (hoofdresultaten met tabel, toetsen en sanity checks, oordeel) plus een
   overzicht dat enkel vergelijkt wat vergelijkbaar is, Discussion zes. Elke sectie krijgt enkel haar eigen
   feiten en woordbudget; de secties worden parallel geschreven. De Discussion krijgt eerst twee
   voorbereidende stappen: verklaringen voor de resultaten (gegrond in de opzet) en koppelingen met de
   **bewijstabel** van de literatuurstudie (enkel betrouwbare papers; niet-bestaande citaties vallen weg).
3. **Controles + herstellus** (`thesis_writing/writing_checks.py`): deterministisch (woordaantal, elk getal
   terug te vinden in de feiten, citaties enkel toegelaten papers, verboden meta-zinnen, oordeelwoorden die
   met de rechter kloppen, verplichte tabel) en een inhoudscontrole door gpt-5.3-codex (elke bewering
   gesteund door de feiten, geen onvergelijkbare vergelijkingen, geen vage tekst waar een waarde bestaat).
   Hoogstens 2 herstelrondes per sectie, de beste versie blijft. Abstract en Extended Abstract (min. 1000
   woorden) worden achteraf op dezelfde manier tegen de feiten gecontroleerd.

Het schrijfmodel blijft `thesis_writing` in `llm_providers.py` (nu gpt-4o); feiten en controles draaien op
`thesis_facts`/`thesis_checks`. Mislukt het gestructureerd schrijven, dan valt de stap terug op de oude
aanpak (één aanroep per hoofdstuk). Alle controleresultaten staan in de thesis-JSON (`writing_checks`,
`fact_sheets`, `discussion_preparation`). **Testbank**: `python thesis_writing/writing_bench.py <run-id>
[--writer gpt-5.5] [--grade]` herschrijft de thesis van een afgeronde run vanuit haar checkpoints (enkele
minuten, ~$1-2) en schrijft de cijfers naar `outputs/writing_bench/*_bench.json`. Eerste meting (run
20261026_171502, gpt-4o): Method van ~900 naar 4617 woorden (~1300 per experiment), 166 feiten / 0
onverifieerbaar, 27 van 38 secties hadden vóór herstel een probleem, 10 na herstel.

**Onderzoeksprogramma i.p.v. 1 experiment (sinds 8 september 2026)**: `write_thesis_
chapters(topic, programme=None, experiments=None)` krijgt van `run_pipeline.py` het
volledige onderzoeksprogramma (punt 0/2) + de in-memory lijst van geslaagde
deelexperimenten (elk met `spec`, `exec_report`, `interpretation`) rechtstreeks
doorgegeven — geen bestand-discovery meer nodig zoals voorheen. Zonder deze
argumenten (los draaien, of een oudere/enkelvoudige run) valt de functie terug op
`load_source_materials(topic)`, dat het nieuwste losse uitvoerings-/
interpretatieverslag opzoekt en verpakt als een "programma van 1" — dezelfde
schrijffuncties werken dus ongeacht of er 1 dan wel N deelexperimenten zijn.
**De expliciete ontwerpeis (studentfeedback, 8 september 2026): "zorg dat een
overzicht bewaard blijft... en dat het niet zo loshangende stukken worden"** — de
hoofdstukken mogen bij meerdere deelexperimenten NOOIT lezen als N na elkaar geplakte
mini-rapporten:
- `write_introduction_chapter()`: kadert het onderwerp (op basis van de
  literatuurstudie indien aanwezig), vermeldt kort dat het onderzoek autonoom gebeurde,
  en vermeldt de OVERKOEPELENDE onderzoeksvraag expliciet — bij meerdere
  deelhypotheses worden ze opgesomd MET uitleg hoe ze samen die vraag aanpakken
  (gebaseerd op `programme_rationale`), niet als losse lijst.
- `write_method_chapter()`: één gedeelde inleidende alinea over het algemene
  onderzoeksdesign, gevolgd door — enkel bij MEERDERE experimenten — een eigen
  sub-sectie per deelexperiment (bij 1 experiment: gewoon doorlopend, geen kunstmatige
  sub-sectie). Elke sectie beschrijft hypothese, data, experimentele opzet
  (effectief uitgevoerde code) en aantal benodigde uitvoeringspogingen; sluit af met
  één gedeelde paragraaf over de autonome uitvoering zelf (AI-gegenereerde code,
  sandbox, zelfherstel) — dat is zelf een kernonderdeel van de thesis.
- `write_results_chapter()`: rapporteert enkel de concrete cijfers, zonder
  interpretatie (dat komt in Discussion); bij meerdere experimenten ook een korte,
  puur feitelijke paragraaf met directe numerieke vergelijkingen tussen de
  deelexperimenten waar de metrieken dat toelaten.
- `write_discussion_chapter()` — **het hoofdstuk waar de samenhang effectief bewaakt
  wordt**: ÉÉN doorlopende synthese die de hypothese-oordelen van ALLE deelexperimenten
  SAMEN weegt om de overkoepelende vraag te beantwoorden (nooit experiment per
  experiment apart een conclusie trekken), verbindt de resultaten expliciet met
  specifieke bevindingen/auteurs uit de literatuurstudie én bespreekt waar de
  deelexperimenten elkaar onderling bevestigen/nuanceren/tegenspreken, bespreekt
  beperkingen eerlijk, en formuleert vervolgstappen op basis van het GEHEEL.
- `write_conclusion_chapter()`: BEKNOPTE synthese van de overkoepelende
  onderzoeksvraag/het GECOMBINEERDE hypothese-oordeel, belangrijkste bijdrage,
  beperkingen, en vervolgstappen — introduceert bewust GEEN nieuwe claims, en schrijft
  uitdrukkelijk GEEN los lijstje "Conclusion of Experiment 1/2/3".
- Alle 5 systeemprompts bevatten expliciete streefaantallen woorden die meeschalen met
  het aantal deelexperimenten — zonder die instructie perst het model rijke
  brongegevens vaak samen tot een paar zinnen (hetzelfde patroon dat we eerder al bij
  `generate_chapter.py` tegenkwamen).
- `_build_appendices_and_figures()` (vervangt de oudere `_copy_plot_next_to_output()` +
  `_build_appendices()`): puur Python, GEEN LLM-stap. Kopieert per experiment de door
  de experiment-code gegenereerde visualisatie (`/app/plot.png`, zie
  `execute_experiment.py`) naast het thesisdocument en voegt ze als figuur in na
  Results, en voegt de effectief uitgevoerde code + de ruwe `output.json` per
  experiment toe als Appendix A.*/B.* na Conclusion (bij 1 experiment gewoon Appendix
  A/B, zonder nummering). Dit is bewust GEEN LLM-herschrijving — het is al feitelijk
  en volledig. Ontbreekt een plot (niet elk experiment produceert er één), dan wordt
  die stap voor dat experiment gewoon overgeslagen.

**Volledige officiële FEA-lay-out (sinds 9 september 2026)**: op studentenvraag
("gewoon van een onderwerp naar een volledig finished product") volgt het
samengevoegde document nu de structuur uit de officiële
["Lay-out of the Master's Dissertation"](https://www.ugent.be/ea/en/education/master-dissertation/note-lay-out-masters-dissertations.pdf)
van de Faculteit Ingenieurswetenschappen en Architectuur (letterlijk opgezocht en
gevolgd, zelfde grondingsprincipe als `grading/rubric.py`), aangepast voor een
autonoom gegenereerd demonstratie-document i.p.v. een echte Plato-indiening:

1. **Titelpagina + "About this document"** (`_build_title_page()`, puur Python) —
   vervangt de officiële titelpagina/confidentialiteitsverklaring/voorwoord/
   "toelating tot bruikleen" door één eerlijke uitlegtekst: dit is GEEN echte
   UGent-indiening, en die onderdelen (die een individuele menselijke auteur en een
   echte indiening/verdediging veronderstellen) worden daarom bewust **weggelaten**
   i.p.v. verzonnen zonder enige basis.
2. **Abstract** (`write_abstract()`) en **Extended Abstract**
   (`write_extended_abstract()`) — beide pas geschreven NADAT alle hoofdstukken al
   bestaan, want het zijn CONDENSATIES van al gegenereerde, feitelijke tekst (geen
   nieuwe bron van claims). Abstract: max. 1 pagina, 15-20 regels + 3-5 kernwoorden,
   conform de officiële eis. Extended Abstract: 2-6 pagina's, zelfstandig leesbaar
   verkort artikel (Introduction/Methodology/Results/Discussion and Conclusion).
3. **Contents** (`_build_table_of_contents()`), **List of Figures**
   (`_build_list_of_figures()`) en **List of Abbreviations and Symbols**
   (`_build_list_of_abbreviations()`, optioneel — leeg als niet nodig) — alle drie
   puur Python, mechanisch samengesteld uit wat al gegenereerd is. De afkortingenlijst
   is de enige van de drie die WEL een (kleine, strikt gegronde) LLM-pas gebruikt
   (`extract_abbreviations()`): enkel afkortingen die LETTERLIJK in de hoofdtekst
   voorkomen mogen opgenomen worden, een lege lijst is een geldig antwoord (de
   officiële lay-out noemt dit onderdeel expliciet optioneel).
4. **Chapter 1 t/m 6** (Introduction/Literature Review/Method/Results/Discussion/
   Conclusion) krijgen elk een Arabisch cijfer via `_set_chapter_heading()` (conform
   de officiële nummering-eis), plus **Chapter 7: Societal Reflection**
   (`write_reflection_chapter()`, nieuw) — een verplicht onderdeel van de officiële
   lay-out dat voorheen volledig ontbrak (zie ook punt 4 hieronder, de rubric had dit
   als expliciet gat gevlagd). Reflecteert specifiek en gegrond op DIT onderwerp/DEZE
   bevindingen over duurzaamheid, internationale context, én — het meest specifieke
   punt — de ethische implicaties van onderzoek dat volledig autonoom door AI
   ontworpen, uitgevoerd én geïnterpreteerd werd (betrouwbaarheid, nood aan menselijk
   toezicht vóór resultaten als betrouwbaar gelden).
5. **References** (`_split_literature_and_references()`) — de referentielijst die
   voorheen meteen na de literatuurstudie stond (studentfeedback: "moet uiteraard
   volledig op het einde") staat nu op de LAATSTE plaats vóór de appendices, conform
   de officiële lay-out. De literatuurstudie-hoofdtekst zelf blijft wél op zijn
   oorspronkelijke plek (Chapter 2).
6. **Appendices** — ongewijzigd qua inhoud, enkel onder een expliciete
   "# Appendices"-koptekst gezet zodat de inhoudstafel er een geldig doel voor heeft.

Ook een robuustheidsfix hierbij gevonden: het model verpakte de Abstract soms
onverwacht in een omhullend ` ```markdown ` -codeblok i.p.v. gewoon in Markdown te
schrijven — `_strip_wrapping_code_fence()` haalt zo'n omhullend hek weg zonder een
bewust codeblok MIDDENIN een hoofdstuk (bv. de Method-appendixcode) aan te raken.

Gevalideerd door de nieuwe front-matter/Reflection/Abstract-logica te draaien op de
al bestaande execution-/interpretatieverslagen van de laatste volledige testrun
(goedkoper dan de hele pipeline opnieuw te draaien) en het resultaat te laten
herbeoordelen: "Reflection" ging van een verplicht "Insufficient or Weak, want
ontbrekend hoofdstuk"-oordeel naar een inhoudelijk beoordeeld "Good or Very Good"
("addresses societal perspectives such as sustainability and ethical implications
with thorough analysis, specific to the research conducted") — zie ook
`grading/rubric.py`'s bijgewerkte `note_for_ai_context` voor dit criterium.

Output: `outputs/thesis/` (leesbare `.md` met de volledige lay-out + volledige
`.json` met bronvermelding, en per experiment een gekopieerde `_plot(_expN).png`
indien aanwezig).

### LaTeX-project (`thesis_writing/write_latex_project.py`, nieuw, 9 september 2026)

Op studentenvraag ("ik wil de layout eens zien in latex vorm... makkelijk kan
importeren") wordt naast de `.md` ook een volledig, direct importeerbaar LaTeX-
project opgebouwd, op basis van het **officiële UGent-sjabloon**
([github.ugent.be/aavdiere/ugent-thesis-latex-template](https://github.ugent.be/aavdiere/ugent-thesis-latex-template),
Apache 2.0 — ÉÉN keer opgehaald en lokaal gezet in
`thesis_writing/latex_template/` zodat de pipeline niet telkens van dat interne
UGent GitHub afhangt, zie `latex_template/ATTRIBUTION.md`). Dit is PUUR EEN
ANDERE OPMAAK van dezelfde, al gegenereerde en gegronde inhoud — GEEN nieuwe
LLM-stap, dus geen nieuw risico op verzonnen content.

- `markdown_body_to_latex()`: een MECHANISCHE, deterministische converter (geen
  pandoc/LLM) voor exact de markdown-constructies die de eigen schrijf-prompts
  ook produceren — koppen (`\section`/`\subsection`), vet/cursief/inline-code/
  links, codeblokken (`verbatim`), lijsten, een eenvoudige tabel, en de eigen
  Python-ingevoegde figuurblokken. `_convert_inline()` escapet LaTeX-speciale
  tekens (`% & $ # _ { } ~ ^ \`) enkel in PURE platte tekst, nooit in al
  omgezette LaTeX-commando's of URL's (via placeholders tijdens de conversie).
- `build_references_bib()`: parst de al gegenereerde referentielijst
  (`format_references()`'s eigen, deterministische formaat) terug naar een
  `.bib`-bestand — geen nieuwe informatie, enkel een andere vorm.
- `build_latex_project()`: zet alles samen volgens `ugent-thesis.cls`'
  `\makefront` (titelpagina, abstract, extended abstract, contents, lijst
  figuren/tabellen, hoofdstukken 1-7, bibliografie, appendices). De **extended
  abstract** wordt als een APART, zelfstandig compileerbaar mini-document
  weggeschreven (`extended-abstract/main.tex`), conform hoe het sjabloon dat
  zelf verwacht (`\extendedabstract{}` wijst naar een AL GECOMPILEERDE PDF,
  en slaat die sectie gewoon over als het bestand nog niet bestaat — de
  hoofdthesis compileert dus ook zonder dat de student dit al apart deed).
  Preface/confidentialiteitsverklaring/"toelating tot bruikleen" -- die een
  menselijke auteur veronderstellen -- worden net als in de Markdown-versie
  vervangen door een eerlijke notitie (hergebruikt het `\acknowledgements{}`-
  slot van het sjabloon).
- **Referenties nog als doorlopende tekst** ("(Auteur, Jaar)"), niet via
  `\cite{}` — het automatisch koppelen van elke inline vermelding aan de juiste
  BibTeX-key zou een foutgevoelige stap zijn met weinig winst; `\nocite{*}` in
  `main.tex` zorgt wel dat alle referenties in de bibliografie verschijnen.
- **Eerlijke, belangrijke beperking**: er is in deze omgeving GEEN LaTeX-
  toolchain beschikbaar (geen pdflatex/latexmk) — het project is dus NIET
  lokaal gecompileerd. De structuur volgt de officiële class-file nauwkeurig en
  escaping is met zorg opgebouwd (gevalideerd door de gegenereerde `.tex`-
  bestanden na te lopen op onge-escapete `% & _`), maar compileerfouten zijn
  niet met zekerheid uit te sluiten zonder een echte compilatie — vandaar de
  `README.md` die in elk gegenereerd project meekomt.

Output: `outputs/thesis/<...>_latex/` (de volledige projectmap) +
`<...>_latex.zip` (klaar om in Overleaf te uploaden via "Upload Project"),
gebundeld als `thesis_latex.zip` in het eindpakket (zie punt 5).

---

### Dry run, kostenmeter en compacte rechter-invoer (sinds 27 oktober 2026)

- **Dry run** (`python dry_run/run_dry_run.py [--experiments 3] [--keep]`): de volledige pipeline vanaf het
  onderzoeksprogramma (incl. de echte Docker-sandbox, kwaliteitslus, directeur, gestructureerd schrijven, LaTeX,
  beoordeling, eindpakket en daarna een hervatting vanuit de checkpoints), maar met een **nep-LLM**
  (`dry_run/fake_llm.py`, actief via `PIPELINE_DRY_RUN=1`) die per stage een antwoord in het verwachte formaat
  geeft en, net als de echte API, aanroepen weigert die niet in het contextvenster passen. Kost: €0, ~1-2 minuten.
  Draait in `dry_run/ws/` (niet in git), zodat er geen nep-output in de echte mappen belandt; de literatuur komt
  uit het nieuwste bestaande hoofdstuk. Controleert 22 verwachtingen (o.a. convergentiefeedback aan de agent,
  een kwaliteitsronde, gedeeld protocol, verwijderd verzonnen feit, weggevallen niet-bestaande citatie,
  hervatten zonder nieuwe LLM-aanroepen). Draai dit **vóór elke betaalde run**. De eerste dry run vond meteen
  twee echte fouten: het eindpakket en het LaTeX-project faalden op de Windows-padlimiet van 260 tekens
  (`LongPathsEnabled` staat standaard uit; met dit onderwerp was een pad 343 tekens) -- beide gebruiken nu een
  ingekort onderwerp in hun map- en bestandsnamen.
- **Kostenmeter**: `llm_providers.PRICES_USD_PER_1M` (input, gecachte input, output; controleer tegen de
  OpenAI-prijzen) -> per stage `cost_usd` in het run-verslag én in het checkpoint, zodat het totaal
  (`cost_estimate`, ook in €) na een hervatting nog klopt. Het overzicht na een run toont de kost per stage.
- **Compacte rechter-invoer**: de output gaat zonder `indent=2` naar de rechter en wordt boven 25k tekens
  ingekort (lange per-run-lijsten -> eerste waarden + mean/min/max), behalve `sanity_checks`,
  `training_convergence`, `deviations`, `dataset_used` en `warnings`; stdout boven 8k tekens -> begin + einde.
  Op de run van 26 okt: 133-322k -> 20-29k tekens per aanroep.
- **Directeur**: na een verworpen hypothese niet verder zoeken naar een opzet waarin het effect toch opduikt,
  maar de VERKLARING van het nulresultaat toetsen met één gecontroleerde wijziging (of stoppen).

## 4. Beoordeling — de laatste agent van de architectuur (`grading/grade_thesis.py`)

*Sinds 27 oktober 2026*: de beoordelaar krijgt de hoofdtekst volledig maar de appendices ingekort
(`text_for_grading()`: code tot 6000 tekens, ruwe output tot 5000 tekens met behoud van de samenvattende
velden). Met 3 experimenten was het document anders ~154k tokens, over de context van het model.

Beoordeelt het volledige, samengevoegde thesisdocument tegen de **officiële UGent-
rubric** voor de masterproef ingenieurswetenschappen (`grading/rubric.py`, letterlijk
overgenomen uit het door de promotoren aangeleverde beoordelingsdocument — geen
parafrase, zelfde grondingsprincipe als de literatuurextracties).

- `rubric.py`: 20 criteria, elk met de 4 officiële niveaus (Excellent / Good or Very
  Good / Sufficient / Insufficient or Weak). **16 zijn toepasbaar** op een gegenereerd
  document (onderzoek, methodologie, implementatie, kritische analyse, wetenschappelijke
  integriteit, ...). **4 zijn expliciet gemarkeerd als NIET toepasbaar**: Organisation
  and time management, Attitude, Handling feedback, en Critical view of one's own
  performance — deze beoordelen het gedrag van een MENSELIJKE student over de duur van
  een project (deadlines, motivatie, hoe die op promotor-feedback reageert), wat een
  AI onmogelijk zinvol kan afleiden uit één gegenereerd document zonder mens/tijdlijn
  om te observeren. De agent mag dit NIET overschrijven met een verzonnen score.
- `grade_thesis(topic, thesis_text)`: **twee passen** (zelfde grondprincipe als de
  tweepas-aanpak elders in dit project, bv. `check_hallucination()`,
  `design_experiment.py`'s validatiestap): pas 1 (`_generate_initial_grading()`)
  beoordeelt elk toepasbaar criterium individueel, met een verplichte, concreet
  onderbouwde `justification` per niveau — geen vage algemene uitspraken. Ontbreekt een
  door de rubric verwacht onderdeel volledig (bv. het "Reflection"-criterium over
  duurzaamheid/ethiek/internationale context, dat de huidige pipeline nog niet
  genereert), dan wordt dat expliciet als `notable_gaps` vermeld en eerlijk laag
  beoordeeld — niet verzwegen. Pas 2 (`_critique_and_revise_grading()`,
  `CRITIQUE_SYSTEM_PROMPT`) is een aparte, strenge "tweede lezer"-stap die specifiek
  controleert op (a) **inconsistentie** — hetzelfde onderliggende feit (bv. "viel terug
  op synthetische data") dat bij het ene criterium een zwak punt is maar bij een ander
  herkaderd wordt als een sterk punt — en (b) **ongegronde mildheid**, en verlaagt waar
  nodig (`revision_notes` legt uit wat en waarom). Deze tweepas-aanpak + expliciete
  **kalibratie-instructies** in `GRADING_SYSTEM_PROMPT` ("Excellent" moet zeldzaam
  zijn, meer kwaliteitsrondes is GEEN teken van efficiëntie) zijn een directe fix voor
  een echt gevonden probleem: een eerste versie van deze agent scoorde diezelfde
  fallback-naar-synthetische-data bij het ene criterium laag en bij een ander
  ("dealing with uncertainty") juist hoog — empirisch bevestigd en gecorrigeerd door
  dezelfde thesis voor en na de fix te laten herbeoordelen.
- `_load_process_context(topic)`: leest procesmetadata (ontwerp-/kwaliteitsrondes) uit
  het nieuwste `outputs/runs/`-verslag, als bewijsmateriaal voor "Organizational
  skills" en "Implementation" — met expliciete, in Python vooraf geïnterpreteerde
  annotaties (bv. "LET OP: dit betekent GEEN teken van efficiëntie") i.p.v. de ruwe
  cijfers ambigu aan het beoordelingsmodel over te laten. Leest sinds het
  onderzoeksprogramma (punt 0/2) de per-deelexperiment stages
  (`experiment_<i>_design`/`..._quality_loop`) uit, één blok per deelexperiment, met
  een fallback naar de oudere vlakke structuur voor pipeline-verslagen van vóór die
  verandering.
- **Bewust GEEN numeriek eindcijfer/percentage**: de officiële rubric zelf definieert
  geen formule om de 16 niveaus te combineren tot één cijfer (dat is een
  examinatorbeslissing) — een verzonnen totaalscore zou precisie claimen die het
  brondocument niet geeft. Enkel een kwalitatieve `overall_summary`.
- Getest op de bestaande "hash table collision resolution strategies"-thesis: de
  agent herkende zelfstandig hetzelfde implementatieprobleem (SST niet echt
  geïmplementeerd) dat `interpret_results()` eerder al vond, en beoordeelde
  Methodologie/Implementatie/Kritische analyse daardoor terecht als "Sufficient" i.p.v.
  automatisch hoog te scoren.

Output: `outputs/grading/` (JSON met per-criterium niveau + onderbouwing, de 4
niet-toepasbare criteria met reden, `notable_gaps`, en `overall_summary`).
`render_grading_markdown()` zet dit om in een leesbare `.md` (zie punt 5 hieronder).

---

## 5. Eindpakket per run (`outputs/final/`)

De laatste stap van `run_pipeline.py`: bundelt de **eindresultaten** van een run
(het thesisdocument + het LaTeX-project + het beoordelingsrapport) samen in één map,
zodat je niet doorheen 6 losse output-mappen moet zoeken om te vinden wat je eigenlijk
wil laten zien.

```
outputs/final/<onderwerp>_<timestamp>/
├── thesis.md                          leesbare, volledige gegenereerde thesis
├── thesis_full_data.json              + bronvermelding
├── <...>_plot(_expN).png              de figu(u)r(en) (indien de code er één maakte, per experiment)
├── thesis_latex.zip                   LaTeX-project (officieel UGent-sjabloon), klaar voor Overleaf
├── grading_report.md                  leesbare beoordeling
└── grading_report_full_data.json      + volledige onderbouwing
```

Dit is een **kopie/bundel, geen verplaatsing** — de gedetailleerde output van elke
afzonderlijke stage (`data/`, `outputs/execution/`, `outputs/interpretation/`, enz.)
blijft ook gewoon op zijn eigen plek staan; dat blijft het volledige audit-spoor.

---

## 5b. Procesevaluatie van de pipeline zelf (`evaluation/pipeline_metrics/evaluate_pipeline_runs.py`)

Antwoord op promotor-feedback (18 september 2026): de beoordeling in punt 4 kijkt
uitsluitend naar het **einddocument** van 1 run — de afzonderlijke **stappen** van
de pipeline werden nergens apart gecheckt op hun eigen functioneren. Dit is een
**aparte, aanvullende** evaluatie (GEEN uitbreiding van de officiële UGent-rubric
zelf, die blijft letterlijk ongewijzigd) die het AI-systeem evalueert, niet een
student.

- **Geen LLM-stap**: elke metriek is een pure, mechanische afleiding uit de al
  gelogde `outputs/runs/*.json`-verslagen (en de bijhorende `outputs/grading/*.json`
  waar aanwezig) — bewust, om een objectieve, reproduceerbare systeemevaluatie te
  krijgen, geen tweede laag AI-oordeel boven de eerste.
- `evaluate_all_runs()`: evalueert ELK bestaand pipeline-verslag apart, en telt op
  tot geaggregeerde statistieken: hoeveel deelhypotheses het model gemiddeld zelf
  kiest, hoe vaak het ontwerp in 1 keer goedgekeurd wordt, hoeveel kwaliteitsrondes
  gemiddeld nodig zijn, hoe vaak de kwaliteitspoort écht gehaald wordt vs. hoe vaak
  na de max. rondes toch de beste poging gebruikt moest worden, hoe vaak die
  "beste ronde i.p.v. laatste"-veiligheidsklep (zie punt 0) daadwerkelijk moest
  ingrijpen, de verdeling van hypothese-oordelen (geen 100% "bevestigd" is een
  gezond teken, geen p-hacking), en de verdeling van beoordelingsniveaus over alle
  gegradeerde runs heen.
- **Werkt op elke architectuurversie** (`_detect_era()`): de oudste verslagen
  (31 augustus, vóór de kwaliteitslus), de tussenversie (8 september, kwaliteitslus
  + grading maar nog 1 vast experiment) en de huidige (onderzoeksprogramma van
  1..N deelexperimenten) worden allemaal herkend en zo goed mogelijk meegenomen;
  een run die vroeg in de pipeline strandde (bv. door een API-fout) wordt expliciet
  als "incomplete" gemarkeerd en apart gehouden van de per-stap-metrieken, in plaats
  van stilzwijgend scheve cijfers op te leveren.

Draaien (vanuit de Thesis-rootmap):
```bash
python evaluation/pipeline_metrics/evaluate_pipeline_runs.py [--since 2026-11-01] [--evaluation-topics]
```

Output: `evaluation/pipeline_metrics/output/` (leesbare `.md` + volledige `.json`).

**E5 (28 oktober 2026)**: bovenaan het verslag staat nu de E5-samenvatting uit het evaluatieplan: voltooiing
(compleet = beoordeelde thesis, partieel = thesis zonder beoordeling, mislukt) met de oorzaak per niet-complete
run, kost per run in euro (de kostenmeter, sinds 27 oktober) en per stagetype, en de wandkloktijd als som van
de stageduren (een hervatte run heeft anders een veel te korte `total_duration_seconds`). Een hervatting schrijft
een nieuw verslag met hetzelfde run-id; enkel het laatste telt. Nieuwe architectuurversie `adaptive` (met
onderzoeksdirecteur), plus per run de beslissingen van de directeur en welke experimenten in hun laatste ronde
ondergetraind waren. `--since` en `--evaluation-topics` beperken de telling tot de evaluatieruns.

De andere evaluaties uit het evaluatieplan (E1 grounding audit, E3 overeenstemming van de kwaliteitspoort met
een mens) staan in `evaluation/README.md`.

---

## 5c. Vergelijking met een naïeve baseline (`evaluation/baseline_comparison/compare_baseline.py`)

Evaluatiepunt B: dezelfde onderwerpen aan GPT-4o gevraagd met één simpele prompt, zonder tools of
code-uitvoering. Gemeten, zonder LLM: het aantal kwantitatieve claims in de baseline-tekst (per
constructie verzonnen, er draaide geen code) en de juistheid van elke referentie.

- **Strenge citatiecheck (sinds 26 oktober 2026)**: elke referentie uit de eigen referentielijst
  van de baseline wordt op TITEL opgezocht in OpenAlex en, als die het niet kent, op arXiv.
  `verified` enkel als titel + eerste auteur + jaar (±1) kloppen; `metadata_mismatch` als het werk
  bestaat maar auteur of jaar fout is; `not_found` als geen van beide bronnen het kent;
  `unverifiable` bij een API-fout (telt NOOIT als verzonnen). De vorige versie zocht enkel op
  familienaam en gaf zo voor elke veelvoorkomende naam een "plausibele match" — betekenisloos.
- Al het arXiv-verkeer loopt via de gedeelde, beleefde client van `pipeline/literature_study.py`
  (zie "arXiv-rate-limiting" hierboven); HTTP 406/429 telt als onverifieerbaar, niet als "bestaat niet".
- `reanalyze_saved(pad)` analyseert al bewaarde baseline-teksten opnieuw (0 LLM-aanroepen) en gebruikt
  daarbij enkel uitvoeringsrapporten van vóór de oorspronkelijke vergelijking, zodat het resultaat niet
  afhangt van wanneer de her-analyse draait.
- Resultaat 23 september (herberekend 26 oktober, `output/compare_baseline_20261026_155036.json`):
  42/47 referenties geverifieerd, 1 fout jaar, 4 bestaan niet (ook manueel bevestigd); 27
  kwantitatieve claims, 0 uitgevoerde code. Rapport: `baseline_and_cost_report_en.html` (+ PDF).

---

## 6. `archive/` — overbodig geworden code, bewaard als documentatie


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
- `sandbox_network_allowlist/`: de eerder gebouwde en werkende domein-allowlist
  voor sandbox-netwerktoegang (`network_setup.py` + `proxy/dockerfile` +
  `proxy/squid.conf`, Squid-proxy op een afgesloten Docker-netwerk). Losgelaten
  op 31 augustus 2026 ten voordele van onbeperkte internettoegang (zie
  `sandbox/NETWORK_ACCESS_PROPOSAL.md`) — bewaard als documentatie van de
  eerdere, voorzichtigere aanpak, niet omdat hij nog gebruikt wordt.

Niets hierin wordt nog door de actieve pipeline aangeroepen; het blijft staan als
onderbouwing van de gemaakte ontwerpkeuzes (waarom van aanpak veranderd is).
