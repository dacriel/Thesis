# Meeting-voorbereiding: demo van het volledige systeem

**Onderwerp van de demo:** *graph coloring algorithm optimization*
**Datum van de run:** 12 augustus 2026

Dit document is bedoeld als leidraad om tijdens de meeting te vertellen wat het
systeem tot nu toe kan, aan de hand van één concrete, volledige, autonome run
(geen mens tussenbeide) doorheen **beide** pipelines: literatuurstudie **en**
experiment, inclusief de synthese naar thesishoofdstukken.

---

## 1. Waarom deze demo, en waarom dit onderwerp?

- Ik wilde een onderwerp dat **niet triviaal** is (zodat het overtuigend is als
  proof of concept) maar ook **niet zo complex/nieuw** dat het model moeite zou
  hebben om er goede papers en een haalbaar experiment rond te vinden —
  "graph coloring algorithm optimization" is een klassiek, goed gedocumenteerd
  CS-probleem met veel arXiv-literatuur, en leent zich goed tot een concreet,
  meetbaar experiment (implementatie + empirische meting) dat binnen de sandbox
  haalbaar is zonder menselijke tussenkomst.
- Belangrijk om te benadrukken: **dit onderwerp is niet vooraf handmatig
  klaargezet of gefilterd** — ik heb enkel de brede topic-string ingegeven
  ("graph coloring algorithm optimization"); alles daarna (subonderwerpen
  kiezen, papers zoeken, experiment ontwerpen, code schrijven, uitvoeren,
  resultaten interpreteren, hoofdstukken schrijven) gebeurde volledig
  autonoom door het systeem.
- Dit was één ononderbroken run (op een kleine, niet-inhoudelijke technische
  hobbel na — zie punt 6) die in ongeveer 10 minuten volledig doorliep.

---

## 2. De twee pipelines: overzicht

Het systeem bestaat uit **twee onafhankelijke pipelines** die elk apart
draaien, plus een derde stap die ze samenbrengt:

1. **Literatuurstudie-pipeline** (`pipeline/` + `data/`): van een breed
   onderwerp naar een volwaardig literatuurstudie-hoofdstuk met echte,
   geverifieerde arXiv-papers.
2. **Experiment-pipeline** (`research_design/` → `sandbox/` → `execution/` →
   `interpretation/`): van een onderzoeksvraag naar een ontworpen, uitgevoerd
   en geïnterpreteerd experiment.
3. **Synthese-laag** (`thesis_writing/`): combineert de output van beide
   pipelines tot drie thesishoofdstukken (Methode, Resultaten, Discussie) —
   in het Engels, zoals afgesproken.

Dat de twee pipelines onafhankelijk zijn is trouwens zelf een van de open
vragen die ik wil meenemen naar de meeting (ze zijn nog niet gekoppeld tot één
druk-op-de-knop-orchestrator).

---

## 3. Stap 1: Literatuurstudie

**Wat er autonoom gebeurde:**

1. *Outline-generatie* — het model deelde het brede onderwerp op in **6
   subonderwerpen**, elk met eigen zoektermen voor arXiv:
   Greedy Graph Coloring, Parallelization Techniques, Approximation
   Algorithms, Constraint Satisfaction Approaches, Heuristic Methods for
   Optimization, Evolutionary Algorithms.
2. *Paper-zoektocht* — per subonderwerp zocht het systeem op arXiv, met de
   eerder gebouwde fallback-logica (querytermen laten vallen als een AND-query
   nul resultaten geeft). Resultaat: **16 unieke, echte papers** gevonden en
   samengevat, elk met een expliciete relevantie-check (hallucinatiedetectie:
   het model beoordeelt zelf of een gevonden paper wel degelijk relevant is
   voor het subonderwerp, i.p.v. alles klakkeloos te gebruiken).
3. *Hoofdstuk schrijven* — een samenhangend, doorlopend literatuurstudie-
   hoofdstuk van **2479 woorden**, getiteld *"Innovaties in de Optimalisatie
   van Grafkleuralgoritmen"*, met een correcte referentielijst.

**Wat te tonen/vertellen:**
- Het hoofdstuk groepeert de papers thematisch (niet gewoon paper-per-paper),
  vergelijkt methodologieën, en eindigt met een synthese van gezamenlijke
  hiaten in de literatuur — precies zoals in de systeemprompt gevraagd.
- Concrete voorbeelden van geciteerde papers: Asik et al. (2020) over
  closeness-centrality ordering, Antoniadis et al. (2023) over ML-predictions
  gecombineerd met graph coloring, Bogle et al. (2021) over GPU-parallelle
  kleuring, Vercellino et al. (2026) over kwantum-benaderingen.
- **Eerlijkheid:** het hoofdstuk bevat één klein, geïsoleerd stukje verhaspelde
  tekst (een zin die grammaticaal niet klopt) — op ~2500 woorden een kleine
  smet, geen structureel probleem, maar wel iets wat ik kan aanhalen als
  bewijs dat kwaliteitscontrole een aandachtspunt blijft.

---

## 4. Stap 2: Experiment

**Onderzoeksvraag (autonoom geformuleerd door het ontwerp-model):**
*"Hoe kan een specifieke optimalisatie de prestaties van een bestaande graph
coloring algoritme verbeteren in termen van snelheid en kleurnauwkeurigheid?"*

**Wat er autonoom gebeurde:**

1. *Ontwerp + validatie* (`research_design/`) — het model ontwierp een
   experiment van het type "implementatie + empirische meting": vergelijk een
   standaard Greedy Coloring-algoritme met een geoptimaliseerde variant
   ("smallest degree first"-ordening). Een aparte validatie-stap keurde dit
   ontwerp **in één keer goed (0 revisierondes nodig)** — het ontwerp
   voldeed meteen aan alle kerncriteria (geen mens nodig, haalbaar binnen de
   sandbox, middelen/tools kloppen bij het doel).
2. *Uitvoering in sandbox* (`sandbox/` + `execution/`) — het model schreef
   zelf Python-code (NetworkX, NumPy, Matplotlib), die in een geïsoleerde
   Docker-sandbox (resource-limieten, timeout) werd uitgevoerd. De code:
   - implementeert `greedy_coloring()` en `optimized_greedy_coloring()`
     (sortering op graad, kleinste eerst),
   - genereert 10 willekeurige Erdős–Rényi-grafen van 50 knopen,
   - meet voor elk algoritme uitvoeringstijd en aantal gebruikte kleuren.
   - **Slaagde meteen op de eerste van maximaal 4 pogingen** — de zelf-
     herstellende retry-lus (fout + code teruggeven aan het model bij falen)
     was dus dit keer niet eens nodig.
3. *Resultaten:*

   | Algoritme    | Gem. kleuren | Gem. tijd (s) |
   |--------------|--------------|----------------|
   | Niet-geoptimaliseerd (greedy) | 12.9 | 0.0001674 |
   | Geoptimaliseerd (smallest-degree-first) | 13.4 | 0.0001937 |

4. *Interpretatie* (`interpretation/`) — een aparte interpretatie-agent
   (degene die ik vandaag heb gebouwd) las het uitvoeringsverslag en gaf:
   - een direct antwoord op de onderzoeksvraag,
   - kernbevindingen,
   - een **"trouw aan specificatie"-beoordeling: VOLLEDIG** — d.w.z. alle
     geplande stappen (basis- én geoptimaliseerd algoritme, grafen genereren,
     meten, visualiseren) zijn effectief uitgevoerd zoals gepland. Dit is de
     **eerste keer deze sessie** dat dit oordeel "volledig" was in plaats van
     "gedeeltelijk" of "sterk vereenvoudigd" — een sterk voorbeeld om te tonen.
   - expliciete beperkingen ("resultaten specifiek voor deze gegenereerde
     grafen, niet noodzakelijk generaliseerbaar"; "slechts één type
     optimalisatie getest"),
   - een vertrouwens-voorbehoud: geldig als proof-of-concept, maar de
     inhoudelijke conclusie zelf is niet zomaar generaliseerbaar.

**Interessante inhoudelijke bevinding om te vertellen:** de "optimalisatie"
bleek in deze run **niet eenduidig beter** — ze gebruikte gemiddeld meer
kleuren (13.4 vs. 12.9) én was trager (0.0001937s vs. 0.0001674s) dan de
niet-geoptimaliseerde versie. Dat is inhoudelijk een tegenvaller (een
optimalisatie die niet optimaliseert), maar **voor de demo net sterk**: het
toont dat het systeem geen vooraf ingebakken "gewenste" uitkomst produceert —
het rapporteert eerlijk wat er effectief gemeten werd, inclusief een resultaat
dat de eigen hypothese niet steunt.

---

## 5. Stap 3: Synthese naar thesishoofdstukken

De laatste stap (`thesis_writing/`) combineert **literatuurstudie +
ontwerp + uitvoeringsverslag + interpretatie** tot drie hoofdstukken in het
Engels:

- **Method** (~520 woorden): onderzoeksopzet, data (synthetisch, Erdős–Rényi-
  model — expliciet vermeld dat er geen extern dataset gebruikt werd en
  waarom), experimentele opzet, en een aparte paragraaf over de **autonome
  uitvoering zelf** (dat de code door een taalmodel gegenereerd en in een
  sandbox uitgevoerd werd, in 1/4 pogingen geslaagd).
- **Results** (~390 woorden): kleurnauwkeurigheid en uitvoeringstijd apart
  besproken, met een samenvattende tabel, puur beschrijvend — geen
  interpretatie hier (die komt in Discussion).
- **Discussion** (~520 woorden): koppelt de resultaten terug aan de
  onderzoeksvraag, **legt expliciet de link met de literatuurstudie** (bv.
  vergelijkt de eigen bescheiden verbetering met de veel grotere winst die
  Asik et al. (2020) rapporteren met closeness-centrality-ordening, en
  suggereert Antoniadis et al. (2023) se ML-aanpak als mogelijke vervolgstap),
  bespreekt beperkingen, en sluit af met concrete vervolgonderzoek-suggesties.

Dit is meteen het antwoord op wat ik eerder had aangehaald: hoe groter/rijker
het experiment en de literatuurstudie, hoe uitgebreider ook deze hoofdstukken
worden — dat hadden we vandaag expliciet getest en bijgestuurd (woordaantal-
doelen toegevoegd aan de prompts) na een eerste run die veel te kort was.

---

## 6. Wat ik ook eerlijk mag vermelden

- Tijdens het testen liep de pipeline één keer vast op een **Windows-
  specifieke encoding-bug**: een Unicode-teken in AI-gegenereerde tekst deed
  de Windows-console crashen bij het afdrukken — dit gebeurde ná een
  succesvolle berekening maar vóór het opslaan, waardoor die interpretatie
  verloren dreigde te gaan. Ik heb dit structureel opgelost (niet enkel
  gepatcht in het ene bestand waar het optrad, maar in alle 9 relevante
  scripts) zodat toekomstige runs hier niet meer op kunnen crashen.
- Dit is een goed voorbeeld van hoe fouten in dit project zich vaak
  voordoen: niet als inhoudelijke AI-fouten, maar als **infrastructuur-/
  omgevingsproblemen** rond een verder correct werkend AI-systeem.
- De absolute tijdsverschillen in het experiment (~0.00002s) zijn op deze
  schaal zo klein dat ruis een rol kan spelen — dat is ook een reden waarom
  de interpretatie-agent zelf een voorbehoud maakt bij de generaliseerbaarheid
  in plaats van de meting als hard feit te presenteren.

---

## 7. Samenvattende punten om te onthouden voor de meeting

1. **Eén ononderbroken, autonome run** — geen mens tussenbeide — van breed
   onderwerp tot drie thesishoofdstukken, in ~10 minuten.
2. **Literatuurstudie:** 6 subonderwerpen, 16 echte papers, 2479-woorden
   hoofdstuk met synthese en referenties.
3. **Experiment:** ontwerp in 1 keer goedgekeurd (0 revisies), code geslaagd
   op de 1e van 4 pogingen, resultaat: optimalisatie gaf een gemengd (niet
   louter positief) resultaat — en het systeem rapporteerde dat eerlijk.
4. **Interpretatie:** eerste "volledig trouw aan specificatie"-oordeel van
   het hele project, met expliciete beperkingen en vertrouwens-voorbehoud.
5. **Synthese:** literatuurstudie + experiment worden samengebracht tot
   Method/Results/Discussion-hoofdstukken die elkaar inhoudelijk linken.
6. Dit alles bouwt voort op mechanismen die er al langer inzitten en die de
   moeite waard zijn om te vermelden als ze vragen stellen over
   betrouwbaarheid: hallucinatiedetectie bij papers, grounded dataset-
   resolutie (geen verzonnen URL's), sandbox-isolatie met netwerk-allowlist,
   zelf-herstellende retry-lus bij falende code, prioriteits-getrapte
   validatie van experimentontwerpen.
7. Sluit af met de lijst open vragen (al eerder voorbereid) — dit is het
   ideale moment om die te stellen, want de demo toont concreet waar het
   systeem nu staat en waarom bepaalde keuzes (bv. netwerktoegang,
   koppeling van de pipelines) nog beslissingen vragen.
