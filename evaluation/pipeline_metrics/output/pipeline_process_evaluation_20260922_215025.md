# Procesevaluatie van de pipeline zelf

*Gegenereerd op 2026-09-22T21:50:25.682683 uit 13 pipeline-run(s) in `pipeline_runs/`. Elke metriek hieronder is een pure, mechanische afleiding uit de al gelogde procesdata -- GEEN LLM-oordeel. Dit beoordeelt het functioneren van de PIPELINE-STAPPEN zelf, los van hoe goed het einddocument van 1 specifieke run gegradeerd werd (zie daarvoor grading/grade_thesis.py).*

## Samenvatting over alle runs heen

- Eindstatus-verdeling: {'mislukt': 1, 'compleet': 12}
- Totale duur per run (s): gemiddeld 1274, mediaan 1290, min 46, max 2391
- Aantal deelexperimenten geëvalueerd: 19
- Gemiddeld aantal deelhypotheses dat het model zelf koos (onderzoeksprogramma-architectuur): 1.9
- Ontwerp in 1 keer goedgekeurd (geen revisieronde nodig): 74% van de deelexperimenten (gemiddeld 0.37 revisierondes)
- Gemiddeld aantal kwaliteitsrondes nodig (uitvoering+interpretatie): 1.74
- Kwaliteitspoort effectief gehaald (i.p.v. na max. rondes toch de beste poging gebruikt): 5% van de deelexperimenten
- Bij de deelexperimenten waar dit detecteerbaar was (recentere architectuurversie): de 'beste ronde i.p.v. laatste'-veiligheidsklep moest 60% van de keer effectief ingrijpen -- bewijs dat die fix niet louter theoretisch is.
- Verdeling hypothese-oordelen: {'bevestigd': 7, 'niet_conclusief': 8, 'gedeeltelijk_bevestigd': 1, 'verworpen': 3} -- geen 100% 'bevestigd' is net een gezond teken (zie ook `interpretation/interpret_results.py`, p-hacking-preventie).
- Verdeling beoordelingsniveaus over alle gegradeerde runs heen: {'Sufficient': 61, 'Insufficient or Weak': 37, 'Good or Very Good': 57, 'Excellent': 5}

## Doet de zelfcorrectie-lus (revisie/retry) echt iets?

Eerste-poging-slaagkans vs. uiteindelijke slaagkans, per lus -- een groot verschil toont dat de lus effectief experimenten redt die anders zouden falen; een klein verschil toont dat de lus vooral tijd kost zonder veel op te leveren.

- **Ontwerp-lus**: 74% eerste-poging-goedkeuring -> 95% uiteindelijke goedkeuring (+21 procentpunt door revisie).
- **Kwaliteitslus** (uitvoering+interpretatie): 0% eerste-poging-goedkeuring -> 5% uiteindelijke poort-slaagkans (+5 procentpunt door retries).

## Tijd-/tokenverbruik per pipeline-stap (bottleneck-analyse)

| Stap | Aanroepen | Totale tijd (s) | Gem. tijd/run (s) | Totale tokens |
|---|---:|---:|---:|---:|
| literature_hallucination_check | 61 | 1352 | 225 | 827430 |
| literature_extraction | 61 | 1171 | 195 | 830015 |
| code_generation | 53 | 527 | 88 | 207315 |
| thesis_writing | 54 | 456 | 76 | 264941 |
| grading | 13 | 263 | 44 | 190762 |
| literature_chapter_writing | 31 | 233 | 39 | 82826 |
| experiment_design | 28 | 182 | 30 | 72020 |
| interpretation | 30 | 182 | 30 | 101955 |
| dataset_resolution | 117 | 119 | 20 | 22317 |
| literature_relevance_check | 94 | 110 | 18 | 31436 |
| literature_publication_status | 74 | 77 | 13 | 21314 |
| research_programme | 6 | 34 | 6 | 28277 |
| literature_outline | 6 | 30 | 5 | 4600 |

*(Enkel runs sinds de llm_providers.py-instrumentatie van 22 september bevatten dit; oudere runs ontbreken hier maar tellen wel mee in de andere metrieken hierboven.)*

## Per CS-subveld

Generaliseert de architectuur even goed over verschillende vakgebieden?

| Subveld | # runs | Eindstatus | Gem. duur (s) | Ontwerp 1e-poging | Kwaliteitspoort gehaald |
|---|---:|---|---:|---:|---:|
| audio_mcu | 1 | {'compleet': 1} | 1184 | 100% | 0% |
| neural_arch_generic_unspecified | 4 | {'mislukt': 1, 'compleet': 3} | 1338 | 17% | 0% |
| nlp_edge | 1 | {'compleet': 1} | 1060 | 0% | 0% |
| out_of_scope_voor_puntje_A | 3 | {'compleet': 3} | 1579 | 100% | 11% |
| sensor_iot | 1 | {'compleet': 1} | 1588 | 100% | 0% |
| vision_edge_gpu | 1 | {'compleet': 1} | 555 | 0% | 0% |
| vision_mcu | 1 | {'compleet': 1} | 1290 | 100% | 0% |
| vision_mobile | 1 | {'compleet': 1} | 795 | 100% | 0% |

## Kost de vrijheid om zelf het aantal deelhypotheses te kiezen kwaliteit?

(1 deelhypothese vs. 2+ -- zie `research_design/formulate_research_programme.py`)

- **1_hypothese** (2 runs): ontwerp 1e-poging 0%, kwaliteitspoort gehaald 0%
- **2plus_hypotheses** (6 runs): ontwerp 1e-poging 92%, kwaliteitspoort gehaald 6%

## Per run

### architecture design of neural networks (quality_loop, architecture_design_of_neural_networks_20260908_153711.json)
- Eindstatus: compleet · duur: 1461.5s
- Literatuurstudie: outline ok, 6 subonderwerpen, hoofdstuk ok (1201.92s)
  - Experiment 1: ontwerp 1 ronde(s) (goedgekeurd: True), kwaliteitslus 2 ronde(s), poort gehaald: False, eindoordeel: niet_conclusief (n.v.t._mislukt)
- Beoordeling: 16 criteria, niveaus: {'Sufficient': 4, 'Insufficient or Weak': 9, 'Good or Very Good': 3}, controle-pas paste iets aan: False, 2 vermelde gaten

### architecture design of neural networks (quality_loop, architecture_design_of_neural_networks_20260908_184304.json)
- Eindstatus: compleet · duur: 1657.02s
- Literatuurstudie: outline ok, 5 subonderwerpen, hoofdstuk ok (1170.28s)
  - Experiment 1: ontwerp 1 ronde(s) (goedgekeurd: True), kwaliteitslus 2 ronde(s), poort gehaald: False, eindoordeel: bevestigd (sterk_vereenvoudigd)
- Beoordeling: 16 criteria, niveaus: {'Sufficient': 2, 'Insufficient or Weak': 2, 'Excellent': 1, 'Good or Very Good': 11}, controle-pas paste iets aan: False, 1 vermelde gaten

### architecture design of neural networks (incomplete, architecture_design_of_neural_networks_20260909_173405.json)
- Eindstatus: mislukt · duur: 45.85s
  (gestrand vóór enige experiment-stage bereikt werd -- buiten scope van de per-stap-metrieken hierboven)

### architecture design of neural networks (programme, architecture_design_of_neural_networks_20260909_181708.json)
- Eindstatus: compleet · duur: 2186.4s
- Literatuurstudie: outline ok, 5 subonderwerpen, hoofdstuk ok (1085.43s)
- Onderzoeksprogramma: "How can innovations in the architecture design of neural networks enhance computational efficiency and predictive capabilities across various applications?"
  - Experiment 1: ontwerp 0 ronde(s) (goedgekeurd: True), kwaliteitslus 2 ronde(s), poort gehaald: False, eindoordeel: verworpen (gedeeltelijk)
  - Experiment 2: ontwerp 1 ronde(s) (goedgekeurd: True), kwaliteitslus 2 ronde(s), poort gehaald: False, eindoordeel: verworpen (gedeeltelijk) [beste-ronde-fix greep in]
- Beoordeling: 16 criteria, niveaus: {'Sufficient': 11, 'Insufficient or Weak': 4, 'Good or Very Good': 1}, controle-pas paste iets aan: True, 2 vermelde gaten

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
- Beoordeling: 16 criteria, niveaus: {'Sufficient': 5, 'Insufficient or Weak': 4, 'Excellent': 1, 'Good or Very Good': 6}, controle-pas paste iets aan: True, 1 vermelde gaten

### neural architecture design for image classification on resource-constrained microcontrollers (programme, neural_architecture_design_for_image_classification_on_resource-constrained_microcontrollers_20260922_202307.json)
- Eindstatus: compleet · duur: 1289.99s
- Literatuurstudie: outline ok, 5 subonderwerpen, hoofdstuk ok (568.69s)
- Onderzoeksprogramma: "How can neural architectures be optimally designed to improve image classification on resource-constrained microcontrollers without compromising accuracy and efficiency?"
  - Experiment 1: ontwerp 0 ronde(s) (goedgekeurd: True), kwaliteitslus 2 ronde(s), poort gehaald: False, eindoordeel: niet_conclusief (sterk_vereenvoudigd)
  - Experiment 2: ontwerp 0 ronde(s) (goedgekeurd: True), kwaliteitslus 2 ronde(s), poort gehaald: False, eindoordeel: bevestigd (gedeeltelijk) [beste-ronde-fix greep in]
- Beoordeling: 16 criteria, niveaus: {'Sufficient': 7, 'Insufficient or Weak': 2, 'Good or Very Good': 7}, controle-pas paste iets aan: True, 1 vermelde gaten

### neural architecture design for keyword spotting on battery-powered microcontrollers (programme, neural_architecture_design_for_keyword_spotting_on_battery-powered_microcontrollers_20260922_205218.json)
- Eindstatus: compleet · duur: 1183.76s
- Literatuurstudie: outline ok, 6 subonderwerpen, hoofdstuk ok (328.62s)
- Onderzoeksprogramma: "How can neural architectures be optimized for efficient keyword spotting on battery-powered microcontrollers while balancing performance and resource constraints?"
  - Experiment 1: ontwerp 0 ronde(s) (goedgekeurd: True), kwaliteitslus 2 ronde(s), poort gehaald: False, eindoordeel: bevestigd (gedeeltelijk) [beste-ronde-fix greep in]
  - Experiment 2: ontwerp 0 ronde(s) (goedgekeurd: True), kwaliteitslus 2 ronde(s), poort gehaald: False, eindoordeel: bevestigd (gedeeltelijk)
- Beoordeling: 16 criteria, niveaus: {'Sufficient': 9, 'Insufficient or Weak': 2, 'Good or Very Good': 5}, controle-pas paste iets aan: True, 0 vermelde gaten

### neural architecture design for low-latency object detection on edge GPUs (programme, neural_architecture_design_for_low-latency_object_detection_on_edge_GPUs_20260922_203227.json)
- Eindstatus: compleet · duur: 554.78s
- Literatuurstudie: outline ok, 5 subonderwerpen, hoofdstuk ok (324.89s)
- Onderzoeksprogramma: "What are the most effective neural architecture optimizations for achieving low-latency object detection on edge GPUs?"
  - Experiment 1: ontwerp 2 ronde(s) (goedgekeurd: False), kwaliteitslus 2 ronde(s), poort gehaald: False, eindoordeel: niet_conclusief (n.v.t._mislukt) [beste-ronde-fix greep in]
- Beoordeling: 16 criteria, niveaus: {'Sufficient': 3, 'Insufficient or Weak': 5, 'Good or Very Good': 8}, controle-pas paste iets aan: True, 2 vermelde gaten

### neural architecture design for real-time semantic segmentation on mobile devices (programme, neural_architecture_design_for_real-time_semantic_segmentation_on_mobile_devices_20260922_213209.json)
- Eindstatus: compleet · duur: 794.83s
- Literatuurstudie: outline ok, 6 subonderwerpen, hoofdstuk ok (506.68s)
- Onderzoeksprogramma: "How can neural architectures be optimized for real-time semantic segmentation on mobile devices, balancing computational efficiency, inference latency, and model size?"
  - Experiment 1: ontwerp 0 ronde(s) (goedgekeurd: True), kwaliteitslus 2 ronde(s), poort gehaald: False, eindoordeel: niet_conclusief (sterk_vereenvoudigd) [beste-ronde-fix greep in]
  - Experiment 2: ontwerp 0 ronde(s) (goedgekeurd: True), kwaliteitslus 2 ronde(s), poort gehaald: False, eindoordeel: bevestigd (sterk_vereenvoudigd) [beste-ronde-fix greep in]
- Beoordeling: 16 criteria, niveaus: {'Sufficient': 9, 'Insufficient or Weak': 3, 'Excellent': 1, 'Good or Very Good': 3}, controle-pas paste iets aan: True, 0 vermelde gaten

### neural architecture design for text classification on edge inference accelerators (programme, neural_architecture_design_for_text_classification_on_edge_inference_accelerators_20260922_214952.json)
- Eindstatus: compleet · duur: 1060.07s
- Literatuurstudie: outline ok, 5 subonderwerpen, hoofdstuk ok (821.37s)
- Onderzoeksprogramma: "How can neural architectures be optimized for text classification tasks on edge inference accelerators to maximize efficiency and accuracy?"
  - Experiment 1: ontwerp 2 ronde(s) (goedgekeurd: True), kwaliteitslus 2 ronde(s), poort gehaald: False, eindoordeel: niet_conclusief (sterk_vereenvoudigd) [beste-ronde-fix greep in]
- Beoordeling: 16 criteria, niveaus: {'Sufficient': 5, 'Insufficient or Weak': 1, 'Excellent': 2, 'Good or Very Good': 8}, controle-pas paste iets aan: True, 0 vermelde gaten

### neural architecture design for time-series anomaly detection on IoT sensor nodes (programme, neural_architecture_design_for_time-series_anomaly_detection_on_IoT_sensor_nodes_20260922_211852.json)
- Eindstatus: compleet · duur: 1588.27s
- Literatuurstudie: outline ok, 5 subonderwerpen, hoofdstuk ok (967.81s)
- Onderzoeksprogramma: "How can novel neural architecture designs enhance time-series anomaly detection on IoT sensor nodes considering the constraints of these devices?"
  - Experiment 1: ontwerp 0 ronde(s) (goedgekeurd: True), kwaliteitslus 2 ronde(s), poort gehaald: False, eindoordeel: bevestigd (gedeeltelijk) [beste-ronde-fix greep in]
  - Experiment 2: ontwerp 0 ronde(s) (goedgekeurd: True), kwaliteitslus 2 ronde(s), poort gehaald: False, eindoordeel: niet_conclusief (n.v.t._mislukt) [beste-ronde-fix greep in]
- Beoordeling: 16 criteria, niveaus: {'Sufficient': 6, 'Insufficient or Weak': 5, 'Good or Very Good': 5}, controle-pas paste iets aan: True, 2 vermelde gaten
