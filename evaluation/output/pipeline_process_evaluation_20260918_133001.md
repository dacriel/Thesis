# Procesevaluatie van de pipeline zelf

*Gegenereerd op 2026-09-18T13:30:01.444149 uit 7 pipeline-run(s) in `pipeline_runs/`. Elke metriek hieronder is een pure, mechanische afleiding uit de al gelogde procesdata -- GEEN LLM-oordeel. Dit beoordeelt het functioneren van de PIPELINE-STAPPEN zelf, los van hoe goed het einddocument van 1 specifieke run gegradeerd werd (zie daarvoor grading/grade_thesis.py).*

## Samenvatting over alle runs heen

- Eindstatus-verdeling: {'compleet': 6, 'mislukt': 1}
- Totale duur per run (s): gemiddeld 1441, mediaan 1462, min 46, max 2391
- Aantal deelexperimenten geëvalueerd: 9
- Gemiddeld aantal deelhypotheses dat het model zelf koos (onderzoeksprogramma-architectuur): 2.5
- Ontwerp in 1 keer goedgekeurd (geen revisieronde nodig): 67% van de deelexperimenten (gemiddeld 0.33 revisierondes)
- Gemiddeld aantal kwaliteitsrondes nodig (uitvoering+interpretatie): 1.44
- Kwaliteitspoort effectief gehaald (i.p.v. na max. rondes toch de beste poging gebruikt): 11% van de deelexperimenten
- Bij de deelexperimenten waar dit detecteerbaar was (recentere architectuurversie): de 'beste ronde i.p.v. laatste'-veiligheidsklep moest 20% van de keer effectief ingrijpen -- bewijs dat die fix niet louter theoretisch is.
- Verdeling hypothese-oordelen: {'niet_conclusief': 3, 'bevestigd': 2, 'verworpen': 3, 'gedeeltelijk_bevestigd': 1} -- geen 100% 'bevestigd' is net een gezond teken (zie ook `interpretation/interpret_results.py`, p-hacking-preventie).
- Verdeling beoordelingsniveaus over alle gegradeerde runs heen: {'Sufficient': 22, 'Good or Very Good': 21, 'Insufficient or Weak': 19, 'Excellent': 2}

## Per run

### architecture design of neural networks (quality_loop, architecture_design_of_neural_networks_20260908_153711.json)
- Eindstatus: compleet · duur: 1461.5s
- Literatuurstudie: outline ok, 6 subonderwerpen, hoofdstuk ok (1201.92s)
  - Experiment 1: ontwerp 1 ronde(s) (goedgekeurd: True), kwaliteitslus 2 ronde(s), poort gehaald: False, eindoordeel: niet_conclusief (n.v.t._mislukt)
- Beoordeling: 16 criteria, niveaus: {'Sufficient': 4, 'Good or Very Good': 3, 'Insufficient or Weak': 9}, controle-pas paste iets aan: False, 2 vermelde gaten

### architecture design of neural networks (quality_loop, architecture_design_of_neural_networks_20260908_184304.json)
- Eindstatus: compleet · duur: 1657.02s
- Literatuurstudie: outline ok, 5 subonderwerpen, hoofdstuk ok (1170.28s)
  - Experiment 1: ontwerp 1 ronde(s) (goedgekeurd: True), kwaliteitslus 2 ronde(s), poort gehaald: False, eindoordeel: bevestigd (sterk_vereenvoudigd)
- Beoordeling: 16 criteria, niveaus: {'Excellent': 1, 'Good or Very Good': 11, 'Insufficient or Weak': 2, 'Sufficient': 2}, controle-pas paste iets aan: False, 1 vermelde gaten

### architecture design of neural networks (incomplete, architecture_design_of_neural_networks_20260909_173405.json)
- Eindstatus: mislukt · duur: 45.85s
  (gestrand vóór enige experiment-stage bereikt werd -- buiten scope van de per-stap-metrieken hierboven)

### architecture design of neural networks (programme, architecture_design_of_neural_networks_20260909_181708.json)
- Eindstatus: compleet · duur: 2186.4s
- Literatuurstudie: outline ok, 5 subonderwerpen, hoofdstuk ok (1085.43s)
- Onderzoeksprogramma: "How can innovations in the architecture design of neural networks enhance computational efficiency and predictive capabilities across various applications?"
  - Experiment 1: ontwerp 0 ronde(s) (goedgekeurd: True), kwaliteitslus 2 ronde(s), poort gehaald: False, eindoordeel: verworpen (gedeeltelijk)
  - Experiment 2: ontwerp 1 ronde(s) (goedgekeurd: True), kwaliteitslus 2 ronde(s), poort gehaald: False, eindoordeel: verworpen (gedeeltelijk) [beste-ronde-fix greep in]
- Beoordeling: 16 criteria, niveaus: {'Sufficient': 11, 'Good or Very Good': 1, 'Insufficient or Weak': 4}, controle-pas paste iets aan: True, 2 vermelde gaten

### binary search tree balancing algorithms (legacy, binary_search_tree_balancing_algorithms_20260831_161842.json)
- Eindstatus: compleet · duur: 985.23s
- Literatuurstudie: outline ok, 6 subonderwerpen, hoofdstuk ok (902.55s)
  - Experiment 1: ontwerp 0 ronde(s) (goedgekeurd: True), kwaliteitslus 0 ronde(s), poort gehaald: False, eindoordeel: gedeeltelijk_bevestigd (None)

### hash table collision resolution strategies (legacy, hash_table_collision_resolution_strategies_20260831_181700.json)
- Eindstatus: compleet · duur: 1360.13s
- Literatuurstudie: outline ok, 5 subonderwerpen, hoofdstuk ok (487.55s)
  - Experiment 1: ontwerp 0 ronde(s) (goedgekeurd: True), kwaliteitslus 0 ronde(s), poort gehaald: False, eindoordeel: verworpen (None)

### hash table collision resolution strategies (programme, hash_table_collision_resolution_strategies_20260908_202703.json)
- Eindstatus: compleet · duur: 2390.7s
- Literatuurstudie: outline ok, 6 subonderwerpen, hoofdstuk ok (839.17s)
- Onderzoeksprogramma: "How do various collision resolution strategies impact the performance of hash tables under different conditions?"
  - Experiment 1: ontwerp 0 ronde(s) (goedgekeurd: True), kwaliteitslus 1 ronde(s), poort gehaald: True, eindoordeel: bevestigd (volledig)
  - Experiment 2: ontwerp 0 ronde(s) (goedgekeurd: True), kwaliteitslus 2 ronde(s), poort gehaald: False, eindoordeel: niet_conclusief (n.v.t._mislukt)
  - Experiment 3: ontwerp 0 ronde(s) (goedgekeurd: True), kwaliteitslus 2 ronde(s), poort gehaald: False, eindoordeel: niet_conclusief (n.v.t._mislukt)
- Beoordeling: 16 criteria, niveaus: {'Sufficient': 5, 'Good or Very Good': 6, 'Excellent': 1, 'Insufficient or Weak': 4}, controle-pas paste iets aan: True, 1 vermelde gaten
