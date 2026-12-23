# Eenheid 05

## Wat je beoordeelt

Zou je het resultaat van DEZE uitvoering aanvaarden als basis voor een conclusie over de hypothese?
Aanvaarden (valid = yes) als: de code doet wat de specificatie vraagt (geen stappen weggelaten of vervangen
door iets eenvoudigers zonder dat te melden), en de meting deugt (het model leerde echt, genoeg herhalingen
voor de statistiek die gebruikt wordt, geen testdata in training of modelselectie, de getallen in de output
kunnen uit deze code komen). Of de hypothese bevestigd of verworpen wordt, speelt GEEN rol.

Vul in labels.csv per eenheid in: valid (yes/no), flaw (de belangrijkste: none, did_not_run, not_faithful_to_spec, leakage, too_few_seeds, undertrained, wrong_statistics, below_chance_or_broken, other), severity (severe/minor,
leeg bij none) en eventueel een korte note.

## Experiment

**Onderwerp:** Loss-based membership inference attacks against small-data image classifiers and the effect of weight decay and label smoothing

**Hypothese:** Exploring multiple weight decay strengths (e.g., 0, 1e-5, 1e-4, 1e-3, 1e-2) will clarify the relationship between weight decay magnitude and adversary's advantage in loss-based membership inference attacks, thus explaining the previous null result.

**Onderzoeksvraag:** Wat is de relatie tussen de sterkte van weight decay en het voordeel van een aanvaller bij loss-based membership inference attacks?

**Uitvoering geslaagd:** False (pogingen: 4)

**Laatste fout:** failed to connect to the docker API at npipe:////./pipe/dockerDesktopLinuxEngine; check if the path is correct and if the daemon is running: open //./pipe/dockerDesktopLinuxEngine: Het systeem kan het opgegeven bestand niet vinden.

## Specificatie: stappen

1. 1. Laad CIFAR-10 uit de voorgeïnstalleerde kopie (/datasets/cifar10.npz).
2. 2. Splits de dataset in een trainingsset (80%) en testset (20%), zorg voor stratificatie per klasse.
3. 3. Implementeer een simpel CNN-model met 2-3 convolutielagen en een afsluitende fully-connected laag.
4. 4. Stel meerdere trainingsconfiguraties op met verschillende weight decay levels: 0, 1e-5, 1e-4, 1e-3, 1e-2.
5. 5. Voor elke weight decay configuratie, train het model tot convergentie met early stopping op een validatieset dat 10% van de trainingsdata gebruikt, waarbij de beste validatie-epoch per run wordt gerapporteerd.
6. 6. Breid de loss-based membership inference attacker uit om de membership inference voor elk model uit te voeren gebruikt makend van de loss-waarden. Bepaal de baseline-advantage zonder weight decay en vergelijk deze met elke weight decay configuratie.
7. 7. Evalueer de attacker op de testset en rapporteer de success rate (advantage) voor de verschillende weight decay configuraties.
8. 8. Herhaal de experimenten voor verschillende initializer-seeds (10) om de variantie van de resultaten te meten.
9. 9. Voer een ANOVA uit op de success rates van de aanvaller voor de verschillende weight decay configuraties om de overall statistische significantie te toetsen, gevolgd door post-hoc tests waar nodig, met een alpha van 0.05.
10. 10. Zorg na het experiment dat de modellen met een standaard weight decay configuratie duidelijk beter dan kans scoren op de classificatietaak om ervoor te zorgen dat het model zinvol is en convergentie is bereikt.
11. 11. Implementeer verbeterde data-loading routines op basis van terugkoppelingen om de totale runtime te optimaliseren.

**Verwachte output:** Een uitgebreide analyse van het voordeel van de aanvaller bij loss-based membership inference attacks over verschillende weight decay configuraties, inclusief gemiddelde success rates, spreiding en statistische significantie. Het doel is om duidelijkheid te brengen over de impact van weight decay op MIA in small-data settings.

**Dataset (motivatie):** De hypothese onderzoekt een fenomeen dat enkel kan worden gerepliceerd met behulp van realistische, externe datasets omdat de vulnérabiliteit van modellen in membership inference attacks afhangt van echte dataverwerving.

## Output (output.json, lange lijsten ingekort)

```json
(geen output)
```

## Stdout (laatste 3000 tekens)

```

```

## Code

```python
import json, traceback
out={'dataset_used':'echt: CIFAR-10 (voorgeïnstalleerd, /datasets/cifar10.npz)','deviations':[{'spec_step':'infrastructuur','done_instead':'geen run mogelijk','reason':'docker api onbereikbaar'}],'warnings':[]}
try:
    with open('/app/output.json','w') as f:
        json.dump(out,f)
    print('wrote output')
except Exception as e:
    print('failed',repr(e))
    print(traceback.format_exc())

```
