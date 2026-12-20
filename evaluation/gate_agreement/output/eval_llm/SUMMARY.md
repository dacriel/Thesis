# E3 – Overeenstemming kwaliteitspoort: samenvatting (LLM-labels)

**Herkomst van de labels.** Alle labels in `labels.csv` komen van een LLM (Claude, Anthropic), niet van de auteur en niet van een andere mens. Elke notitie begint daarom met "LLM labeller (Claude).". De labels moeten in de thesis ook zo gerapporteerd worden: als LLM-labels.

## Werkwijze

- Bladen gemaakt met `make_sheets.py --since 2026-10-29 --label eval_llm`: 55 eenheden (uitvoeringsrondes) uit de evaluatieruns, waarvan de poort er 15 aanvaardt.
- Elk blad is blind beoordeeld: alleen hypothese, specificatiestappen, convergentietabel, output, stdout en code. `_key.json` en de judge-/interpretatiebestanden zijn pas na het labelen geopend.
- Per eenheid: `valid` (yes/no), één hoofdfout (`flaw`) en `severity`. Ernstig = did_not_run, leakage, undertrained, below_chance_or_broken; de andere fouttypes tellen als klein.
- Een eenheid kan `valid = yes` zijn met een kleine fout, als die de conclusie over de hypothese niet ondergraaft.
- Daarna `score_agreement.py` gedraaid, en κ apart berekend zonder de extern verstoorde rondes.

## Verdeling van de LLM-labels (55 eenheden)

| Label | Aantal |
| --- | --- |
| valid = yes | 27 |
| valid = no | 28 |
| geen fout | 15 |
| below_chance_or_broken (ernstig) | 12 |
| did_not_run (ernstig) | 5 |
| other (klein) | 14 |
| wrong_statistics (klein) | 6 |
| too_few_seeds (klein) | 2 |
| not_faithful_to_spec (klein) | 1 |

Terugkerende ernstige fouten: TCP-simulators met vaste efficiëntiefactoren per algoritme (de uitkomst zit in het model), en MobileNet-modellen die nauwelijks boven kans scoren. Terugkerende kleine fouten: vergelijkingen met een confound (C++ tegenover Python bij learned indexes, andere instellingen voor de gecombineerde ABF), en 'gelijkwaardig' of 'bevestigd' concluderen uit een niet-significante toets.

## Overeenstemming poort tegenover LLM-labeller

### Alle 55 eenheden

| | LLM: valid | LLM: niet valid |
| --- | --- | --- |
| Poort aanvaardt | 11 | 4 |
| Poort wijst af | 16 | 24 |

- Cohen's κ = **0,267** (drempel ≥ 0,6: niet gehaald). Ruwe overeenstemming 0,636.

### Zonder extern verstoorde rondes (50 eenheden)

Uitgesloten: run 5 (membership inference) experiment 2 (eenheid 48) en experiment 3 (eenheden 5, 35, 49), wegens netwerkverlies en een gestopte Docker; run 6 (coverage-guided fuzzing) experiment 2, laatste ronde (eenheid 22), afgebroken toen de API-credits op waren. De poort wees alle vijf af en de LLM-labeller ook.

| | LLM: valid | LLM: niet valid |
| --- | --- | --- |
| Poort aanvaardt | 11 | 4 |
| Poort wijst af | 16 | 19 |

- Cohen's κ = **0,225**. Ruwe overeenstemming 0,600.
- κ daalt omdat de uitgesloten rondes allemaal overeenstemmende afwijzingen waren.

## Rondes die de poort aanvaardde en die een fout hebben (volgens de LLM-labeller)

Ernstig (drempel: 0) – **2, drempel niet gehaald**:

- Eenheid 17 (neural architecture design, exp. 2, ronde 2): below_chance_or_broken. Geprunede MobileNetV2 haalt 0,55 en 0,57 tegenover een meerderheidsbaseline van 0,50, en de gebruikte groottemaat is groter dan het dense model.
- Eenheid 55 (neural architecture design, exp. 3, ronde 0): below_chance_or_broken. Baseline 0,57 en T-RECX 0,58 tegenover 0,50; met drempel 0,50 verlaat elk voorbeeld vroeg, en RAM/energie op het toestel zijn niet gemeten.

Klein, als niet valid gelabeld (telt mee in `score_agreement.py`) – **2, drempel (≤ 1) niet gehaald**:

- Eenheid 29 (learned index, exp. 3, ronde 1): other. C++ learned index tegenover Python B-tree; de versnelling meet vooral de taal.
- Eenheid 52 (learned index, exp. 2, ronde 2): other. Zelfde confound.

Klein, maar toch als valid gelabeld (aanvaardbaar, wel een beperking) – 5:

- Eenheid 8 (TSP, exp. 2, ronde 1): wrong_statistics. 'Vergelijkbaar' afgeleid uit een niet-significante t-toets.
- Eenheid 30 (neural architecture design, exp. 1, ronde 1): other. Klein datasetje; het geprunede model eindigt net boven kans.
- Eenheid 38 (TSP, exp. 3, ronde 0): wrong_statistics. 'Bevestigd' terwijl de hoofdvergelijking ACO-LS tegenover ACO niet significant is.
- Eenheid 45 (membership inference, exp. 1, ronde 1): other. Sommige runs met weight decay stoppen al bij epoch 3.
- Eenheid 51 (Bloom/HLL, exp. 2, ronde 1): wrong_statistics. t-toetsen op geheugen zonder variantie.

Telt men elke kleine fout bij aanvaarde rondes mee, dus ook die bij valid-rondes, dan zijn het er 7.

## Waar poort en labeller verschillen

- De meeste onenigheid zit in 16 rondes die de poort afwijst en de LLM-labeller als valid ziet. Bij 9 daarvan vond de labeller geen fout. De judge gaf daar vaak 'gedeeltelijk' als fidelity (10 van 16), of noemde de meting ongeldig (6 van 16).
- Omgekeerd aanvaardde de poort 4 rondes die de labeller als ongeldig ziet. Twee daarvan hebben een ernstige fout.
- De judge-maat `measurement_valid` en het LLM-label `valid` komen in 31 van 55 eenheden overeen.

## Beperkingen

- Eén labeller, en die labeller is een LLM. Er is geen tweede beoordelaar en geen menselijke controle van de labels.
- Bij grote bladen is de code soms gericht doorzocht in plaats van volledig gelezen.
- De grens tussen 'valid met kleine fout' en 'niet valid' is een oordeel. Die keuze beïnvloedt κ.

Bestanden: `labels.csv` (labels met notities), `agreement.md` / `agreement.json` (uitvoer van `score_agreement.py`, alle 55 eenheden).
