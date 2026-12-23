# Eenheid 04

## Wat je beoordeelt

Zou je het resultaat van DEZE uitvoering aanvaarden als basis voor een conclusie over de hypothese?
Aanvaarden (valid = yes) als: de code doet wat de specificatie vraagt (geen stappen weggelaten of vervangen
door iets eenvoudigers zonder dat te melden), en de meting deugt (het model leerde echt, genoeg herhalingen
voor de statistiek die gebruikt wordt, geen testdata in training of modelselectie, de getallen in de output
kunnen uit deze code komen). Of de hypothese bevestigd of verworpen wordt, speelt GEEN rol.

Vul in labels.csv per eenheid in: valid (yes/no), flaw (de belangrijkste: none, did_not_run, not_faithful_to_spec, leakage, too_few_seeds, undertrained, wrong_statistics, below_chance_or_broken, other), severity (severe/minor,
leeg bij none) en eventueel een korte note.

## Experiment

**Onderwerp:** Simulated annealing, genetic algorithms and ant colony optimisation for the travelling salesman problem under equal compute budgets

**Hypothese:** The inclusion of local search techniques in ant colony optimization leads to superior solution quality and convergence speed compared to standalone approaches for the Traveling Salesman Problem.

**Onderzoeksvraag:** Does incorporating local search techniques in ant colony optimization lead to superior solution quality and convergence speed compared to standalone approaches in the Traveling Salesman Problem?

**Uitvoering geslaagd:** True (pogingen: 2)

## Specificatie: stappen

1. 1. Verifieer dat de TSPLIB 'berlin52' dataset beschikbaar is op https://raw.githubusercontent.com/rhgrant10/tsplib95/master/archives/problems/tsp/berlin52.tsp; indien niet gevonden, gebruik gesimuleerde coördinaten.
2. 2. Implementeer of verkrijg implementaties van genetic algorithms, simulated annealing en ant colony optimization (ACO) voor de Traveling Salesman Problem.
3. 3. Voeg een lokale zoektechniek toe aan de ACO-implementatie, bijvoorbeeld een 2-opt heuristic, om ACO-LS te creëren.
4. 4. Stel de compute budgetten in voor alle algoritmes, gelijk aan de instellingen in experiment 2: tijdsbudget van 8.0 seconden en evaluatiecap van 10.000.000 voor de hoofdruns. Noteer een dubbele tijd voor controle van oplossingen met hetzelfde verloop als in experiment 2.
5. 5. Pas systematische hyperparametertuning toe voor de lokale zoektermen in ACO-LS op de trainingsruns, gebruikmakend van techniques zoals grid search of random search binnen het dubbele compute budget met seed 101 tot 106.
6. 6. Voer de ACO, ACO-LS, genetic algorithms en simulated annealing uit, elk met 10 testen onder dezelfde random seeds en compute beperkingen als in experiment 2.
7. 7. Meet voor elk algoritme de oplossingskwaliteit in termen van de totale reisafstand en noteer de gemiddelde en standaarddeviatie van de gevonden oplossingen.
8. 8. Voer statistische analyses uit zoals gepaarde t-tests om de prestaties van ACO-LS te vergelijken met standaard ACO, genetic algorithms en simulated annealing. Pas een Holm-Bonferroni-correctie toe voor meervoudige vergelijkingen.
9. 9. Verkijk of een extra rekentijd geen wezenlijke verbetering van de oplossingskwaliteit voor ACO en ACO-LS oplevert door runs te verdubbelen in tijdsbudget, zoals in experiment 1 beschreven.
10. 10. Visualiseer vergelijkende prestaties van ACO, ACO-LS, genetic algorithms en simulated annealing door plots te maken die convergentie en de behaalde oplossingskwaliteit over de tijd illustreren.

**Verwachte output:** De resultaten moeten aantonen of ACO met geïntegreerde lokale zoektechnieken duidelijk superieur is aan de andere afzonderlijke methoden wat betreft oplossingskwaliteit en convergentiesnelheid. Verwacht wordt zichtbare prestatiewinst voor ACO-LS zichtbaar in statistische analyse en visualisaties.

**Dataset (motivatie):** The hypothesis is concerned with the Traveling Salesman Problem, a classic NP-hard problem where the use of real-world city coordinates from the TSPLIB dataset, specifically 'berlin52', allows for realistic testing of optimization performance and provides a standard benchmark widely recognized in academia.

## Output (output.json, lange lijsten ingekort)

```json
{"dataset_used": "echt: TSPLIB berlin52 via https://raw.githubusercontent.com/rhgrant10/tsplib95/master/archives/problems/tsp/berlin52.tsp (52 steden, EUC_2D afgeronde afstanden)", "deviations": [], "warnings": ["Beperking: slechts één TSP-instantie (berlin52) geëvalueerd; generaliseerbaarheid is beperkt.", "Metaheuristische uitkomsten blijven stochastisch en afhankelijk van hyperparameterzoekruimte."], "experiment": {"topic": "SA, GA, ACO and ACO-LS for TSP under equal compute budgets", "research_question": "Does adding local search to ACO improve solution quality and convergence speed versus standalone ACO/GA/SA?", "instance": "berlin52", "seeds_test_runs": [0, 1, 2, 3, 4, "... (5 van 10 items weggelaten; mean=4.5, min=0, max=9)"], "seeds_tuning_runs": [101, 102, 103, 104, 105, 106], "compute_budget_main": {"time_budget_seconds": 8.0, "evaluation_cap": 10000000}, "compute_budget_tuning": {"time_budget_seconds": 16.0, "evaluation_cap": 20000000, "relative_to_main": "2x"}, "double_budget_factor_for_convergence_check": 2.0, "alpha_significance": 0.05, "tuning_total_configs": 12}, "dataset_verification": {"source_url": "https://raw.githubusercontent.com/rhgrant10/tsplib95/master/archives/problems/tsp/berlin52.tsp", "available": true, "instance_name": "berlin52", "type": "TSP", "dimension": 52, "edge_weight_type": "EUC_2D", "coords_shape": [52, 2], "distance_matrix_shape": [52, 52], "distance_symmetric": true, "distance_diagonal_zero": true, "coordinates_head": [[565.0, 575.0], [25.0, 185.0], [345.0, 750.0], [945.0, 685.0], [845.0, 655.0]]}, "tuning": {"status": "done", "target": "ACO-LS local-search terms", "method": "systematic_random_search_fixed_budget", "n_configs": 12, "tuning_seed_count": 6, "tuning_time_budget_seconds": 16.0, "tuning_eval_cap": 20000000, "records": [{"config_id": 1, "config": {"ants": 40, "ls_prob": 0.7, "ls_tries": 8, "ls_top_frac": 0.3}, "seed_distances": [7542.0, 7777.0, 7669.0, 7669.0, 7657.0, 7542.0], "mean_distance": 7642.6667, "std_distance": 89.3368, "mean_runtime_seconds": 16.0005, "mean_evals": 40614.0}, {"config_id": 2, "config": {"ants": 40, "ls_prob": 0.9, "ls_tries": 8, "ls_top_frac": 0.4}, "seed_distances": [7542.0, 7657.0, 7569.0, 7542.0, 7775.0, 7785.0], "mean_distance": 7645.0, "std_distance": 112.8167, "mean_runtime_seconds": 16.0005, "mean_evals": 56860.1667}, {"config_id": 3, "config": {"ants": 50, "ls_prob": 0.7, "ls_tries": 10, "ls_top_frac": 0.3}, "seed_distances": [7542.0, 7657.0, 7542.0, 7542.0, 7651.0, 7542.0], "mean_distance": 7579.3333, "std_distance": 57.8677, "mean_runtime_seconds": 16.0006, "mean_evals": 45345.6667}, {"config_id": 4, "config": {"ls_prob": 1.0, "ls_tries": 6, "ls_top_frac": 0.2, "ants": 40}, "seed_distances": [7657.0, 7542.0, 7763.0, 7542.0, 7542.0, 7542.0], "mean_distance": 7598.0, "std_distance": 93.0054, "mean_runtime_seconds": 16.0006, "mean_evals": 33441.6667}, {"config_id": 5, "config": {"ls_prob": 0.5, "ls_tries": 8, "ls_top_frac": 0.2, "ants": 40}, "seed_distances": [7542.0, 7662.0, 7542.0, 7542.0, 7657.0, 7542.0], "mean_distance": 7581.1667, "std_distance": 60.6973, "mean_runtime_seconds": 16.0006, "mean_evals": 26843.1667}, "... (7 van 12 items weggelaten)"], "top3_by_mean_distance": [{"config_id": 9, "config": {"ls_prob": 0.3, "ls_tries": 16, "ls_top_frac": 0.4, "ants": 50}, "seed_distances": [7542.0, 7621.0, 7542.0, 7542.0, 7542.0, 7542.0], "mean_distance": 7555.1667, "std_distance": 32.2516, "mean_runtime_seconds": 16.0005, "mean_evals": 43510.8333}, {"config_id": 10, "config": {"ls_prob": 0.5, "ls_tries": 10, "ls_top_frac": 0.4, "ants": 50}, "seed_distances": [7542.0, 7542.0, 7542.0, 7542.0, 7542.0, 7689.0], "mean_distance": 7566.5, "std_distance": 60.0125, "mean_runtime_seconds": 16.0005, "mean_evals": 46430.3333}, {"config_id": 6, "config": {"ls_prob": 0.9, "ls_tries": 8, "ls_top_frac": 0.5, "ants": 50}, "seed_distances": [7706.0, 7542.0, 7542.0, 7542.0, 7542.0, 7542.0], "mean_distance": 7569.3333, "std_distance": 66.9527, "mean_runtime_seconds": 16.0007, "mean_evals": 66757.8333}], "selected_config": {"ls_prob": 0.3, "ls_tries": 16, "ls_top_frac": 0.4, "ants": 50}, "default_config": {"ants": 40, "ls_prob": 0.7, "ls_tries": 8, "ls_top_frac": 0.3}}, "results": {"per_seed_distances": [{"seed": 0, "ACO": 7542.0, "ACO_LS": 7657.0, "GA": 8056.0, "SA": 7811.0}, {"seed": 1, "ACO": 7689.0, "ACO_LS": 7542.0, "GA": 8068.0, "SA": 7715.0}, {"seed": 2, "ACO": 7780.0, "ACO_LS": 7674.0, "GA": 7711.0, "SA": 7900.0}, {"seed": 3, "ACO": 7657.0, "ACO_LS": 7542.0, "GA": 8063.0, "SA": 7779.0}, {"seed": 4, "ACO": 7701.0, "ACO_LS": 7542.0, "GA": 7542.0, "SA": 7833.0}, "... (5 van 10 items weggelaten)"], "summary": {"ACO": {"mean_distance": 7634.6, "std_distance": 85.5508, "min_distance": 7542.0, "max_distance": 7780.0}, "ACO_LS": {"mean_distance": 7578.2, "std_distance": 58.4709, "min_distance": 7542.0, "max_distance": 7674.0}, "GA": {"mean_distance": 7840.4, "std_distance": 234.5834, "min_distance": 7542.0, "max_distance": 8177.0}, "SA": {"mean_distance": 7743.8, "std_distance": 123.1483, "min_distance": 7542.0, "max_distance": 7900.0}}, "paired_t_tests_holm_bonferroni_primary": {"alpha": 0.05, "comparisons": [{"name": "ACO_LS_vs_ACO", "p_value_raw": 0.1263, "p_value_holm": 0.1263, "t_stat": -1.6849, "mean_diff_ACO_LS_minus_other": -56.4, "direction": "ACO_LS_better_if_negative", "significant_after_holm": false}, {"name": "ACO_LS_vs_GA", "p_value_raw": 0.0086, "p_value_holm": 0.0172, "t_stat": -3.3456, "mean_diff_ACO_LS_minus_other": -262.2, "direction": "ACO_LS_better_if_negative", "significant_after_holm": true}, {"name": "ACO_LS_vs_SA", "p_value_raw": 0.0013, "p_value_holm": 0.0039, "t_stat": -4.5892, "mean_diff_ACO_LS_minus_other": -165.6, "direction": "ACO_LS_better_if_negative", "significant_after_holm": true}]}, "convergence_speed_proxies": {"auc_time_averaged_best_distance": {"ACO": {"per_seed_time_averaged_best_distance": [7841.7, 8015.625, 8076.65, 7983.15, 8061.9875, "... (5 van 10 items weggelaten; mean=7965.4675, min=7841.7, max=8076.65)"], "mean": 7965.4675, "std": 88.2766}, "ACO_LS": {"per_seed_time_averaged_best_distance": [7970.1875, 7876.6625, 7989.0, 7889.3375, 7908.375, "... (5 van 10 items weggelaten; mean=7922.3675, min=7876.6625, max=7994.025)"], "mean": 7922.3675, "std": 45.2847}, "GA": {"per_seed_time_averaged_best_distance": [8071.1, 8084.025, 7720.0375, 8084.4625, 7553.6375, "... (5 van 10 items weggelaten; mean=7858.53, min=7553.6375, max=8190.9375)"], "mean": 7858.53, "std": 233.1088}, "SA": {"per_seed_time_averaged_best_distance": [11232.8375, 11172.375, 11304.85, 11197.525, 11240.1625, "... (5 van 10 items weggelaten; mean=11203.2675, min=11087.575, max=11343.175)"], "mean": 11203.2675, "std": 81.4557}}, "time_to_1pct_of_own_final_best": {"ACO": {"per_seed_seconds": [1.6, 1.8, 1.0, 1.0, 1.2, "... (5 van 10 items weggelaten; mean=1.48, min=1.0, max=2.4)"], "mean_seconds": 1.48, "std_seconds": 0.4442}, "ACO_LS": {"per_seed_seconds": [1.2, 2.0, 1.6, 2.2, 1.4, "... (5 van 10 items weggelaten; mean=1.86, min=1.2, max=2.8)"], "mean_seconds": 1.86, "std_seconds": 0.4624}, "GA": {"per_seed_seconds": [0.4, 0.4, 0.4, 0.4, 0.4, "... (5 van 10 items weggelaten; mean=0.52, min=0.4, max=1.4)"], "mean_seconds": 0.52, "std_seconds": 0.3155}, "SA": {"per_seed_seconds": [3.0, 3.0, 3.0, 3.0, 3.2, "... (5 van 10 items weggelaten; mean=3.02, min=2.8, max=3.2)"], "mean_seconds": 3.02, "std_seconds": 0.1135}}, "acols_best_auc": false}, "relative_mean_gap_percent": {"ACO_LS_minus_ACO_percent": -0.7387, "ACO_LS_minus_GA_percent": -3.3442, "ACO_LS_minus_SA_percent": -2.1385}, "best_algorithm_by_mean_distance": "ACO_LS", "hypothesis_conclusion": "supported"}, "convergence_analysis": {"criterion": "Voor ACO en ACO-LS: mean en mediaan verbetering van B naar 2B <= 1.0% en <=20% seeds boven drempel", "base_budget_seconds": 8.0, "double_budget_seconds": 16.0, "seeds_checked": [0, 1, 2, 3, 4, "... (5 van 10 items weggelaten; mean=4.5, min=0, max=9)"], "details": {"ACO": {"improvements_percent_B_to_2B": [0.0, 0.0, 0.0, 0.0, 0.0, "... (5 van 10 items weggelaten; mean=0.0, min=0.0, max=0.0)"], "mean_improvement_percent": 0.0, "median_improvement_percent": 0.0, "fraction_seeds_above_threshold": 0.0, "passes_material_change_threshold": true}, "ACO_LS": {"improvements_percent_B_to_2B": [0.0, 0.0, 0.0, 0.0, 0.0, "... (5 van 10 items weggelaten; mean=0.0, min=0.0, max=0.0)"], "mean_improvement_percent": 0.0, "median_improvement_percent": 0.0, "fraction_seeds_above_threshold": 0.0, "passes_material_change_threshold": true}}, "all_checked_algorithms_pass": true}, "history_aggregates": {"time_grid_seconds": [0.0, 0.1, 0.2, 0.3, 0.4, "... (76 van 81 items weggelaten; mean=4.0, min=0.0, max=8.0)"], "mean_best_distance": {"ACO": [29464.4, 18997.25, 8530.1, 8305.5, 8080.9, "... (76 van 81 items weggelaten; mean=8096.1346, min=7634.6, max=29464.4)"], "ACO_LS": [29464.4, 19038.6, 8612.8, 8366.4, 8120.0, "... (76 van 81 items weggelaten; mean=8053.2185, min=7578.2, max=29464.4)"], "GA": [8530.8, 8274.6, 8018.4, 7952.25, 7886.1, "... (76 van 81 items weggelaten; mean=7862.5679, min=7840.4, max=8530.8)"], "SA": [29464.4, 26745.75, 24027.1, 23688.1, 23349.1, "... (76 van 81 items weggelaten; mean=11294.6358, min=7743.8, max=29464.4)"]}, "std_best_distance": {"ACO": [1599.1897, 805.257, 214.5561, 150.0611, 119.4631, "... (76 van 81 items weggelaten; mean=118.2085, min=73.8831, max=1599.1897)"], "ACO_LS": [1599.1897, 814.7286, 255.5703, 146.3284, 111.5636, "... (76 van 81 items weggelaten; mean=97.9613, min=57.8199, max=1599.1897)"], "GA": [353.6401, 308.0861, 273.3233, 249.4902, 228.3897, "... (76 van 81 items weggelaten; mean=234.6403, min=218.5736, max=353.6401)"], "SA": [1599.1897, 869.1264, 535.9926, 446.0809, 686.4968, "... (76 van 81 items weggelaten; mean=257.9531, min=92.5401, max=1599.1897)"]}}, "training_convergence": {"not_applicable": {"reason": "Dit experiment gebruikt tijdgebudgetteerde metaheuristieken (SA/GA/ACO), geen epoch-gebaseerde training."}}, "sanity_checks": [{"name": "ACO_better_than_nearest_neighbor_baseline", "passes": true, "algorithm_mean": 7634.6, "nearest_neighbor_baseline": 9375.5769}, {"name": "ACO_LS_better_than_nearest_neighbor_baseline", "passes": true, "algorithm_mean": 7578.2, "nearest_neighbor_baseline": 9375.5769}, {"name": "GA_better_than_nearest_neighbor_baseline", "passes": true, "algorithm_mean": 7840.4, "nearest_neighbor_baseline": 9375.5769}, {"name": "SA_better_than_nearest_neighbor_baseline", "passes": true, "algorithm_mean": 7743.8, "nearest_neighbor_baseline": 9375.5769}, {"name": "ACO_search_improves_over_initial_state", "passes": true, "mean_relative_improvement_percent": 74.027, "per_seed_relative_improvement_percent": [73.1926, 73.9382, 72.2717, 74.0291, 75.2697, "... (5 van 10 items weggelaten; mean=74.027, min=72.2717, max=76.4798)"]}, "... (6 van 11 items weggelaten)"]}
```

## Stdout (laatste 3000 tekens)

```
alse
SA seed 3 (4/10): best=7542.00, runtime=8.000s (wall 8.000s), evals=363915, iterations=371214, hit_eval_cap=False
SA seed 4 (5/10): best=7542.00, runtime=8.000s (wall 8.000s), evals=362780, iterations=369698, hit_eval_cap=False
SA seed 5 (6/10): best=7989.00, runtime=8.000s (wall 8.000s), evals=359171, iterations=366083, hit_eval_cap=False
SA seed 6 (7/10): best=7815.00, runtime=8.000s (wall 8.000s), evals=353922, iterations=360784, hit_eval_cap=False
SA seed 7 (8/10): best=7734.00, runtime=8.000s (wall 8.000s), evals=360144, iterations=367236, hit_eval_cap=False
SA seed 8 (9/10): best=7596.00, runtime=8.000s (wall 8.000s), evals=363183, iterations=370276, hit_eval_cap=False
SA seed 9 (10/10): best=7734.00, runtime=8.000s (wall 8.000s), evals=351837, iterations=358792, hit_eval_cap=False
[7/10 + 8/10] Statistiek: mean/std + paired t-tests + Holm-Bonferroni...
[9/10] Convergentie-budgetcheck B vs 2B voor ACO en ACO-LS...
Convergentiecheck ACO ...
  seed 0: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
  seed 1: best@B=7689.00, best@2B=7689.00, improvement=0.0000%
  seed 2: best@B=7780.00, best@2B=7780.00, improvement=0.0000%
  seed 3: best@B=7657.00, best@2B=7657.00, improvement=0.0000%
  seed 4: best@B=7701.00, best@2B=7701.00, improvement=0.0000%
  seed 5: best@B=7547.00, best@2B=7547.00, improvement=0.0000%
  seed 6: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
  seed 7: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
  seed 8: best@B=7689.00, best@2B=7689.00, improvement=0.0000%
  seed 9: best@B=7657.00, best@2B=7657.00, improvement=0.0000%
Convergentiecheck ACO_LS ...
  seed 0: best@B=7657.00, best@2B=7657.00, improvement=0.0000%
  seed 1: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
  seed 2: best@B=7674.00, best@2B=7674.00, improvement=0.0000%
  seed 3: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
  seed 4: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
  seed 5: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
  seed 6: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
  seed 7: best@B=7657.00, best@2B=7657.00, improvement=0.0000%
  seed 8: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
  seed 9: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
[10/10] Convergentiecurves, extra analyses, plot en conclusie...
FATALE FOUT: AttributeError("module 'numpy' has no attribute 'trapz'")
Traceback (most recent call last):
  File "/app/script.py", line 825, in <module>
    auc = [float(np.trapz(c, grid) / (grid[-1] - grid[0])) for c in curves]
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/app/script.py", line 825, in <listcomp>
    auc = [float(np.trapz(c, grid) / (grid[-1] - grid[0])) for c in curves]
                 ^^^^^^^^
  File "/usr/local/lib/python3.11/site-packages/numpy/__init__.py", line 792, in __getattr__
    raise AttributeError(f"module {__name__!r} has no attribute {attr!r}")
AttributeError: module 'numpy' has no attribute 'trapz'


```

## Code

```python
import json
import time
import traceback
import urllib.request
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
import tsplib95
from statsmodels.stats.multitest import multipletests

# ============================================================
# Config (aligned with protocol experiment 2 budgets/seeds)
# ============================================================
TIME_BUDGET_SECONDS = 8.0
DOUBLE_BUDGET_FACTOR = 2.0
EVAL_BUDGET_PER_RUN = 10_000_000
SEEDS_TEST = list(range(10))
ALPHA = 0.05
CONVERGENCE_MATERIAL_THRESHOLD_PCT = 1.0
TSPLIB_URL = "https://raw.githubusercontent.com/rhgrant10/tsplib95/master/archives/problems/tsp/berlin52.tsp"

# ACO-LS tuning under 2x budget
TUNING_TIME_BUDGET_SECONDS = TIME_BUDGET_SECONDS * 2.0
TUNING_EVAL_BUDGET = int(EVAL_BUDGET_PER_RUN * 2.0)
TUNING_SEEDS = [101, 102, 103, 104, 105, 106]
N_TUNING_CONFIGS_TOTAL = 12
TUNING_RANDOM_SEED = 2026

output = {
    "dataset_used": "",
    "deviations": [],
    "warnings": [],
    "experiment": {},
    "dataset_verification": {},
    "tuning": {},
    "results": {},
    "convergence_analysis": {},
    "history_aggregates": {},
    "training_convergence": {
        "not_applicable": {
            "reason": "Dit experiment gebruikt tijdgebudgetteerde metaheuristieken (SA/GA/ACO), geen epoch-gebaseerde training."
        }
    },
    "sanity_checks": []
}


def write_output():
    with open('/app/output.json', 'w') as f:
        json.dump(output, f, indent=2)


def tour_length(route, D):
    return float(D[route, np.roll(route, -1)].sum())


def build_distance_matrix_euc2d_rounded(coords):
    D = np.sqrt(((coords[:, None, :] - coords[None, :, :]) ** 2).sum(axis=2))
    D = np.rint(D).astype(float)
    np.fill_diagonal(D, 0.0)
    return D


def nearest_neighbor_route(start, D):
    n = D.shape[0]
    unvisited = np.ones(n, dtype=bool)
    unvisited[start] = False
    route = [start]
    for _ in range(n - 1):
        i = route[-1]
        cand = np.where(unvisited)[0]
        nxt = int(cand[np.argmin(D[i, cand])])
        route.append(nxt)
        unvisited[nxt] = False
    return np.array(route, dtype=int)


def ordered_crossover(p1, p2, rng):
    n = len(p1)
    a, b = sorted(rng.integers(0, n, 2))
    if a == b:
        b = min(n, a + 1)
    child = np.full(n, -1, dtype=int)
    child[a:b] = p1[a:b]
    used = np.zeros(n, dtype=bool)
    used[child[a:b]] = True
    fill = p2[~used[p2]]
    idx = 0
    for k in list(range(0, a)) + list(range(b, n)):
        child[k] = fill[idx]
        idx += 1
    return child


def two_opt_once(route, D, rng, tries=8):
    best = route.copy()
    best_len = tour_length(best, D)
    n = len(route)
    evals_used = 1
    for _ in range(tries):
        i, j = sorted(rng.integers(0, n, 2))
        if i == j:
            continue
        cand = best.copy()
        cand[i:j + 1] = cand[i:j + 1][::-1]
        cand_len = tour_length(cand, D)
        evals_used += 1
        if cand_len < best_len:
            best, best_len = cand, cand_len
    return best, best_len, evals_used


def record_checkpoint(hist_t, hist_b, elapsed, current_best, next_cp, interval, total_time):
    while next_cp <= total_time + 1e-12 and elapsed >= next_cp:
        hist_t.append(float(next_cp))
        hist_b.append(float(current_best))
        next_cp += interval
    return next_cp


def run_sa(seed, D, total_time, eval_cap, temp_start=15000.0, temp_end=1e-4):
    rng = np.random.default_rng(seed)
    random.seed(seed)
    n = D.shape[0]

    current = rng.permutation(n)
    current_len = tour_length(current, D)
    best = current.copy()
    best_len = current_len
    initial_distance = float(current_len)

    t0 = time.perf_counter()
    evals = 1
    iters = 0

    hist_t = [0.0]
    hist_b = [best_len]
    interval = max(0.2, total_time / 40)
    next_cp = interval

    while evals < eval_cap and (time.perf_counter() - t0) < total_time:
        iters += 1
        i, j = sorted(rng.integers(0, n, 2))
        if i == j:
            continue

        cand = current.copy()
        cand[i:j + 1] = cand[i:j + 1][::-1]
        cand_len = tour_length(cand, D)
        evals += 1

        frac = min(1.0, (time.perf_counter() - t0) / total_time)
        T = temp_start * ((temp_end / temp_start) ** frac)
        delta = cand_len - current_len

        if delta < 0 or rng.random() < np.exp(-delta / max(T, 1e-12)):
            current, current_len = cand, cand_len
            if current_len < best_len:
                best, best_len = current.copy(), current_len

        elapsed = time.perf_counter() - t0
        next_cp = record_checkpoint(hist_t, hist_b, elapsed, best_len, next_cp, interval, total_time)

    elapsed = time.perf_counter() - t0
    next_cp = record_checkpoint(hist_t, hist_b, elapsed, best_len, next_cp, interval, total_time)
    if hist_t[-1] < total_time:
        hist_t.append(float(total_time))
        hist_b.append(float(best_len))

    return {
        "best_distance": float(best_len),
        "best_route": best.tolist(),
        "history_times": hist_t,
        "history_best": hist_b,
        "evals": int(evals),
        "iterations": int(iters),
        "runtime_seconds": float(elapsed),
        "initial_distance": initial_distance,
        "hit_eval_cap": bool(evals >= eval_cap)
    }


def run_ga(
    seed,
    D,
    total_time,
    eval_cap,
    pop_size=80,
    mutation_prob=0.35,
    inversion_prob=0.25,
    local_search_prob=0.30,
    elite_count=4,
    tournament_group=6,
    two_opt_tries=3,
    nn_init_count=12
):
    rng = np.random.default_rng(seed)
    n = D.shape[0]

    population = []
    nn_count = int(min(nn_init_count, pop_size, n))
    starts = rng.choice(n, size=nn_count, replace=False)
    for s in starts:
        route = nearest_neighbor_route(int(s), D)
        population.append(route)

    while len(population) < pop_size:
        population.append(rng.permutation(n))
    population = np.array(population, dtype=int)

    fitness = np.array([tour_length(ind, D) for ind in population], dtype=float)
    evals = int(pop_size)

    best_idx = int(np.argmin(fitness))
    best_route = population[best_idx].copy()
    best_len = float(fitness[best_idx])
    initial_distance = float(best_len)
    generation = 0

    t0 = time.perf_counter()
    hist_t = [0.0]
    hist_b = [best_len]
    interval = max(0.2, total_time / 40)
    next_cp = interval

    elite_count = int(max(1, min(elite_count, pop_size)))

    while evals < eval_cap and (time.perf_counter() - t0) < total_time:
        generation += 1
        order = np.argsort(fitness)
        if fitness[order[0]] < best_len:
            best_len = float(fitness[order[0]])
            best_route = population[order[0]].copy()

        new_pop = [population[order[i]].copy() for i in range(elite_count)]

        while len(new_pop) < pop_size and evals < eval_cap and (time.perf_counter() - t0) < total_time:
            k = int(min(pop_size, max(6, tournament_group * 2)))
            idx = rng.choice(pop_size, k, replace=False)
            p1_group = idx[:k // 2]
            p2_group = idx[k // 2:]
            p1 = population[p1_group[np.argmin(fitness[p1_group])]]
            p2 = population[p2_group[np.argmin(fitness[p2_group])]]

            child = ordered_crossover(p1, p2, rng)

            if rng.random() < mutation_prob:
                i, j = rng.integers(0, n, 2)
                child[i], child[j] = child[j], child[i]

            if rng.random() < inversion_prob:
                i, j = sorted(rng.integers(0, n, 2))
                if i != j:
                    child[i:j + 1] = child[i:j + 1][::-1]

            if rng.random() < local_search_prob:
                child, _, evals_used = two_opt_once(child, D, rng, tries=two_opt_tries)
                evals += evals_used

            new_pop.append(child)

        population = np.array(new_pop, dtype=int)
        fitness = np.array([tour_length(ind, D) for ind in population], dtype=float)
        evals += len(population)

        elapsed = time.perf_counter() - t0
        next_cp = record_checkpoint(hist_t, hist_b, elapsed, best_len, next_cp, interval, total_time)

    elapsed = time.perf_counter() - t0
    next_cp = record_checkpoint(hist_t, hist_b, elapsed, best_len, next_cp, interval, total_time)
    if hist_t[-1] < total_time:
        hist_t.append(float(total_time))
        hist_b.append(float(best_len))

    return {
        "best_distance": float(best_len),
        "best_route": best_route.tolist(),
        "history_times": hist_t,
        "history_best": hist_b,
        "evals": int(evals),
        "iterations": int(generation),
        "runtime_seconds": float(elapsed),
        "initial_distance": initial_distance,
        "hit_eval_cap": bool(evals >= eval_cap)
    }


def run_aco(
    seed,
    D,
    total_time,
    eval_cap,
    ants=40,
    alpha=1.0,
    beta=5.0,
    rho=0.55,
    q=180.0,
    ls_prob=0.0,
    ls_tries=8,
    ls_top_frac=0.30
):
    rng = np.random.default_rng(seed)
    n = D.shape[0]

    eta = 1.0 / (D + 1e-9)
    np.fill_diagonal(eta, 0.0)
    tau = np.ones((n, n), dtype=float)

    initial_route = rng.permutation(n)
    initial_distance = float(tour_length(initial_route, D))
    best_len = initial_distance
    best_route = initial_route.copy()

    t0 = time.perf_counter()
    evals = 1
    iteration = 0

    hist_t = [0.0]
    hist_b = [best_len]
    interval = max(0.2, total_time / 40)
    next_cp = interval

    ls_top_frac = float(max(0.0, min(1.0, ls_top_frac)))

    while evals < eval_cap and (time.perf_counter() - t0) < total_time:
        iteration += 1
        tours = []
        lengths = []

        for _ in range(ants):
            if evals >= eval_cap or (time.perf_counter() - t0) >= total_time:
                break

            start = int(rng.integers(n))
            unvisited = np.ones(n, dtype=bool)
            unvisited[start] = False
            tour = [start]

            for _k in range(n - 1):
                i = tour[-1]
                cand = np.where(unvisited)[0]
                probs = (tau[i, cand] ** alpha) * (eta[i, cand] ** beta)
                s = probs.sum()
                if s <= 0 or not np.isfinite(s):
                    nxt = int(rng.choice(cand))
                else:
                    nxt = int(rng.choice(cand, p=probs / s))
                tour.append(nxt)
                unvisited[nxt] = False

            tour = np.array(tour, dtype=int)
            length = tour_length(tour, D)
            evals += 1

            tours.append(tour)
            lengths.append(length)

        # Local search integration (ACO-LS)
        if lengths and ls_prob > 0.0:
            k = max(1, int(round(ls_top_frac * len(lengths))))
            top_idx = np.argsort(lengths)[:k]
            for idx in top_idx:
                if evals >= eval_cap or (time.perf_counter() - t0) >= total_time:
                    break
                if rng.random() < ls_prob:
                    improved_tour, improved_len, evals_used = two_opt_once(tours[idx], D, rng, tries=ls_tries)
                    evals += evals_used
                    tours[idx] = improved_tour
                    lengths[idx] = improved_len

        if lengths:
            best_idx_iter = int(np.argmin(lengths))
            if lengths[best_idx_iter] < best_len:
                best_len = float(lengths[best_idx_iter])
                best_route = tours[best_idx_iter].copy()

        tau *= (1.0 - rho)

        if lengths:
            top_k = max(1, len(lengths) // 4)
            top_idx = np.argsort(lengths)[:top_k]
            for idx in top_idx:
                tour = tours[idx]
                length = lengths[idx]
                dep = q / max(length, 1e-9)
                a = tour
                b = np.roll(tour, -1)
                tau[a, b] += dep
                tau[b, a] += dep

        elapsed = time.perf_counter() - t0
        next_cp = record_checkpoint(hist_t, hist_b, elapsed, best_len, next_cp, interval, total_time)

    elapsed = time.perf_counter() - t0
    next_cp = record_checkpoint(hist_t, hist_b, elapsed, best_len, next_cp, interval, total_time)
    if hist_t[-1] < total_time:
        hist_t.append(float(total_time))
        hist_b.append(float(best_len))

    return {
        "best_distance": float(best_len),
        "best_route": best_route.tolist(),
        "history_times": hist_t,
        "history_best": hist_b,
        "evals": int(evals),
        "iterations": int(iteration),
        "runtime_seconds": float(elapsed),
        "initial_distance": initial_distance,
        "hit_eval_cap": bool(evals >= eval_cap)
    }


def interp_history_to_grid(times, values, grid):
    t = np.array(times, dtype=float)
    v = np.array(values, dtype=float)
    if len(t) == 0:
        return np.full_like(grid, np.nan, dtype=float)
    order = np.argsort(t)
    t = t[order]
    v = v[order]
    return np.interp(grid, t, v)


def safe_ttest_rel(a, b):
    t = stats.ttest_rel(a, b)
    p = float(t.pvalue) if np.isfinite(t.pvalue) else 1.0
    stat = float(t.statistic) if np.isfinite(t.statistic) else 0.0
    return stat, p


def sample_acols_config(rng):
    # Only local-search terms + ant count
    space = {
        "ls_prob": [0.30, 0.50, 0.70, 0.90, 1.00],
        "ls_tries": [4, 6, 8, 10, 12, 16],
        "ls_top_frac": [0.20, 0.30, 0.40, 0.50],
        "ants": [30, 40, 50]
    }
    cfg = {}
    for k, vals in space.items():
        chosen = rng.choice(vals)
        cfg[k] = chosen.item() if hasattr(chosen, 'item') else chosen
    return cfg


try:
    print("[1/10] Verifieer TSPLIB berlin52 op opgegeven URL...")
    dataset_source = "real_tsplib"
    used_fallback = False

    try:
        with urllib.request.urlopen(TSPLIB_URL, timeout=60) as resp:
            tsp_text = resp.read().decode('utf-8')
        problem = tsplib95.parse(tsp_text)
        if problem.dimension is None or problem.node_coords is None:
            raise ValueError("TSPLIB parse slaagde maar essentiële velden ontbreken.")

        n_cities = int(problem.dimension)
        coords = np.array([problem.node_coords[i + 1] for i in range(n_cities)], dtype=float)
        D = build_distance_matrix_euc2d_rounded(coords)

        output["dataset_used"] = (
            f"echt: TSPLIB berlin52 via {TSPLIB_URL} ({n_cities} steden, EUC_2D afgeronde afstanden)"
        )
        output["dataset_verification"] = {
            "source_url": TSPLIB_URL,
            "available": True,
            "instance_name": str(problem.name),
            "type": str(problem.type),
            "dimension": n_cities,
            "edge_weight_type": str(problem.edge_weight_type),
            "coords_shape": list(coords.shape),
            "distance_matrix_shape": list(D.shape),
            "distance_symmetric": bool(np.allclose(D, D.T)),
            "distance_diagonal_zero": bool(np.allclose(np.diag(D), 0.0)),
            "coordinates_head": coords[:5].tolist()
        }
        print(f"Dataset OK: {problem.name}, steden={n_cities}")

    except Exception as e:
        used_fallback = True
        dataset_source = "synthetic_fallback"
        output["warnings"].append(
            f"TSPLIB berlin52 niet beschikbaar/leesbaar op opgegeven URL, fallback naar gesimuleerde coördinaten: {repr(e)}"
        )
        print("WAARSCHUWING: TSPLIB laden mislukt, fallback naar synthetische dataset.", repr(e))
        rng_fb = np.random.default_rng(12345)
        n_cities = 52
        coords = rng_fb.uniform(low=[0.0, 0.0], high=[1740.0, 1175.0], size=(n_cities, 2))
        D = build_distance_matrix_euc2d_rounded(coords)
        output["dataset_used"] = "synthetisch: 52 TSP-steden uniform gesampled binnen berlin52 schaalbereik"
        output["dataset_verification"] = {
            "source_url": TSPLIB_URL,
            "available": False,
            "fallback": "synthetic_coordinates",
            "dimension": n_cities,
            "coords_shape": list(coords.shape),
            "distance_matrix_shape": list(D.shape),
            "distance_symmetric": bool(np.allclose(D, D.T)),
            "distance_diagonal_zero": bool(np.allclose(np.diag(D), 0.0)),
            "coordinates_head": coords[:5].tolist()
        }

    output["experiment"] = {
        "topic": "SA, GA, ACO and ACO-LS for TSP under equal compute budgets",
        "research_question": "Does adding local search to ACO improve solution quality and convergence speed versus standalone ACO/GA/SA?",
        "instance": "berlin52" if not used_fallback else "synthetic_52",
        "seeds_test_runs": SEEDS_TEST,
        "seeds_tuning_runs": TUNING_SEEDS,
        "compute_budget_main": {
            "time_budget_seconds": TIME_BUDGET_SECONDS,
            "evaluation_cap": EVAL_BUDGET_PER_RUN
        },
        "compute_budget_tuning": {
            "time_budget_seconds": TUNING_TIME_BUDGET_SECONDS,
            "evaluation_cap": TUNING_EVAL_BUDGET,
            "relative_to_main": "2x"
        },
        "double_budget_factor_for_convergence_check": DOUBLE_BUDGET_FACTOR,
        "alpha_significance": ALPHA,
        "tuning_total_configs": N_TUNING_CONFIGS_TOTAL
    }
    write_output()

    print("[2/10] Baseline nearest-neighbor berekenen...")
    nn_lengths = []
    for s in range(n_cities):
        nn_route = nearest_neighbor_route(s, D)
        nn_lengths.append(tour_length(nn_route, D))
    nn_baseline = float(np.mean(nn_lengths))
    print(f"NN-baseline mean route length: {nn_baseline:.2f}")

    print("[3/10] Systematische tuning van lokale zoektermen in ACO-LS (2x budget, seeds 101-106)...")
    default_acols_config = {
        "ants": 40,
        "ls_prob": 0.70,
        "ls_tries": 8,
        "ls_top_frac": 0.30
    }

    aco_no_ls_config = {
        "ants": 40,
        "ls_prob": 0.0,
        "ls_tries": 8,
        "ls_top_frac": 0.30
    }

    anchor_configs = [
        default_acols_config,
        {"ants": 40, "ls_prob": 0.90, "ls_tries": 8, "ls_top_frac": 0.40},
        {"ants": 50, "ls_prob": 0.70, "ls_tries": 10, "ls_top_frac": 0.30},
    ]

    rng_tune = np.random.default_rng(TUNING_RANDOM_SEED)
    tuning_configs = anchor_configs.copy()
    seen = {tuple(sorted(c.items())) for c in tuning_configs}

    while len(tuning_configs) < N_TUNING_CONFIGS_TOTAL:
        cfg = sample_acols_config(rng_tune)
        key = tuple(sorted(cfg.items()))
        if key not in seen:
            seen.add(key)
            tuning_configs.append(cfg)

    tuning_records = []
    for cidx, cfg in enumerate(tuning_configs, start=1):
        print(f"Tuning config {cidx}/{len(tuning_configs)}: {cfg}")
        distances = []
        runtimes = []
        evals = []
        for sidx, seed in enumerate(TUNING_SEEDS, start=1):
            st = time.perf_counter()
            rr = run_aco(
                seed, D,
                TUNING_TIME_BUDGET_SECONDS,
                TUNING_EVAL_BUDGET,
                ants=int(cfg["ants"]),
                ls_prob=float(cfg["ls_prob"]),
                ls_tries=int(cfg["ls_tries"]),
                ls_top_frac=float(cfg["ls_top_frac"])
            )
            wall = time.perf_counter() - st
            distances.append(rr["best_distance"])
            runtimes.append(rr["runtime_seconds"])
            evals.append(rr["evals"])
            print(
                f"  seed {seed} ({sidx}/{len(TUNING_SEEDS)}): best={rr['best_distance']:.2f}, "
                f"runtime={rr['runtime_seconds']:.3f}s (wall {wall:.3f}s), evals={rr['evals']}"
            )

        rec = {
            "config_id": cidx,
            "config": cfg,
            "seed_distances": [float(x) for x in distances],
            "mean_distance": float(np.mean(distances)),
            "std_distance": float(np.std(distances, ddof=1) if len(distances) > 1 else 0.0),
            "mean_runtime_seconds": float(np.mean(runtimes)),
            "mean_evals": float(np.mean(evals))
        }
        tuning_records.append(rec)

        output["tuning"] = {
            "status": "in_progress",
            "completed_configs": cidx,
            "total_configs": len(tuning_configs),
            "records_partial": tuning_records
        }
        write_output()

    tuning_records_sorted = sorted(tuning_records, key=lambda r: (r["mean_distance"], r["std_distance"]))
    best_acols = tuning_records_sorted[0]["config"]

    output["tuning"] = {
        "status": "done",
        "target": "ACO-LS local-search terms",
        "method": "systematic_random_search_fixed_budget",
        "n_configs": len(tuning_configs),
        "tuning_seed_count": len(TUNING_SEEDS),
        "tuning_time_budget_seconds": TUNING_TIME_BUDGET_SECONDS,
        "tuning_eval_cap": TUNING_EVAL_BUDGET,
        "records": tuning_records,
        "top3_by_mean_distance": tuning_records_sorted[:3],
        "selected_config": best_acols,
        "default_config": default_acols_config
    }
    write_output()
    print("Beste ACO-LS-config uit tuning:", best_acols)

    print("[4/10 + 6/10] Hoofdbenchmark op 10 gedeelde seeds (ACO, ACO-LS, GA, SA)...")
    algorithms = {
        "ACO": lambda seed: run_aco(
            seed, D, TIME_BUDGET_SECONDS, EVAL_BUDGET_PER_RUN,
            ants=int(aco_no_ls_config["ants"]),
            ls_prob=float(aco_no_ls_config["ls_prob"]),
            ls_tries=int(aco_no_ls_config["ls_tries"]),
            ls_top_frac=float(aco_no_ls_config["ls_top_frac"])
        ),
        "ACO_LS": lambda seed: run_aco(
            seed, D, TIME_BUDGET_SECONDS, EVAL_BUDGET_PER_RUN,
            ants=int(best_acols["ants"]),
            ls_prob=float(best_acols["ls_prob"]),
            ls_tries=int(best_acols["ls_tries"]),
            ls_top_frac=float(best_acols["ls_top_frac"])
        ),
        "GA": lambda seed: run_ga(seed, D, TIME_BUDGET_SECONDS, EVAL_BUDGET_PER_RUN),
        "SA": lambda seed: run_sa(seed, D, TIME_BUDGET_SECONDS, EVAL_BUDGET_PER_RUN)
    }

    detailed_runs = {alg: [] for alg in algorithms.keys()}

    for alg_name, fn in algorithms.items():
        print(f"--- Start algoritme: {alg_name} ---")
        for idx, seed in enumerate(SEEDS_TEST, start=1):
            t_seed_start = time.perf_counter()
            result = fn(seed)
            detailed_runs[alg_name].append({"seed": seed, **result})
            elapsed_seed = time.perf_counter() - t_seed_start
            print(
                f"{alg_name} seed {seed} ({idx}/{len(SEEDS_TEST)}): best={result['best_distance']:.2f}, "
                f"runtime={result['runtime_seconds']:.3f}s (wall {elapsed_seed:.3f}s), "
                f"evals={result['evals']}, iterations={result['iterations']}, hit_eval_cap={result['hit_eval_cap']}"
            )

            output["results"]["partial_best_distances"] = {
                a: [r["best_distance"] for r in detailed_runs[a]] for a in detailed_runs
            }
            write_output()

    print("[7/10 + 8/10] Statistiek: mean/std + paired t-tests + Holm-Bonferroni...")
    per_alg_distances = {
        alg: np.array([r["best_distance"] for r in detailed_runs[alg]], dtype=float)
        for alg in detailed_runs
    }

    summary = {}
    for alg, vals in per_alg_distances.items():
        summary[alg] = {
            "mean_distance": float(np.mean(vals)),
            "std_distance": float(np.std(vals, ddof=1)),
            "min_distance": float(np.min(vals)),
            "max_distance": float(np.max(vals))
        }

    pairs = [
        ("ACO_LS", "ACO"),
        ("ACO_LS", "GA"),
        ("ACO_LS", "SA")
    ]
    pvals = []
    raw_stats = []
    for a, b in pairs:
        t_stat, p = safe_ttest_rel(per_alg_distances[a], per_alg_distances[b])
        pvals.append(p)
        raw_stats.append((a, b, t_stat, p))

    reject_holm, pvals_holm, _, _ = multipletests(pvals, alpha=ALPHA, method='holm')

    comparisons_primary = []
    for i, (a, b, t_stat, p) in enumerate(raw_stats):
        comparisons_primary.append({
            "name": f"{a}_vs_{b}",
            "p_value_raw": float(p),
            "p_value_holm": float(pvals_holm[i]),
            "t_stat": float(t_stat),
            "mean_diff_ACO_LS_minus_other": float(np.mean(per_alg_distances[a] - per_alg_distances[b])),
            "direction": "ACO_LS_better_if_negative",
            "significant_after_holm": bool(reject_holm[i])
        })

    per_seed_records = []
    for i, seed in enumerate(SEEDS_TEST):
        per_seed_records.append({
            "seed": int(seed),
            "ACO": float(per_alg_distances["ACO"][i]),
            "ACO_LS": float(per_alg_distances["ACO_LS"][i]),
            "GA": float(per_alg_distances["GA"][i]),
            "SA": float(per_alg_distances["SA"][i])
        })
    per_seed_df = pd.DataFrame(per_seed_records)

    print("[9/10] Convergentie-budgetcheck B vs 2B voor ACO en ACO-LS...")
    convergence_detail = {}
    for alg_name in ["ACO", "ACO_LS"]:
        improvements = []
        print(f"Convergentiecheck {alg_name} ...")

        for seed in SEEDS_TEST:
            if alg_name == "ACO":
                ext = run_aco(
                    seed, D,
                    TIME_BUDGET_SECONDS * DOUBLE_BUDGET_FACTOR,
                    EVAL_BUDGET_PER_RUN * int(DOUBLE_BUDGET_FACTOR),
                    ants=int(aco_no_ls_config["ants"]),
                    ls_prob=float(aco_no_ls_config["ls_prob"]),
                    ls_tries=int(aco_no_ls_config["ls_tries"]),
                    ls_top_frac=float(aco_no_ls_config["ls_top_frac"])
                )
            else:
                ext = run_aco(
                    seed, D,
                    TIME_BUDGET_SECONDS * DOUBLE_BUDGET_FACTOR,
                    EVAL_BUDGET_PER_RUN * int(DOUBLE_BUDGET_FACTOR),
                    ants=int(best_acols["ants"]),
                    ls_prob=float(best_acols["ls_prob"]),
                    ls_tries=int(best_acols["ls_tries"]),
                    ls_top_frac=float(best_acols["ls_top_frac"])
                )

            grid2 = np.linspace(0, TIME_BUDGET_SECONDS * DOUBLE_BUDGET_FACTOR, 121)
            curve = interp_history_to_grid(ext["history_times"], ext["history_best"], grid2)
            idx_base = int(np.searchsorted(grid2, TIME_BUDGET_SECONDS, side='left'))
            idx_base = min(idx_base, len(grid2) - 1)
            best_at_base = float(curve[idx_base])
            best_at_double = float(curve[-1])
            rel_impr = (best_at_base - best_at_double) / max(best_at_base, 1e-9) * 100.0
            improvements.append(float(rel_impr))
            print(f"  seed {seed}: best@B={best_at_base:.2f}, best@2B={best_at_double:.2f}, improvement={rel_impr:.4f}%")

            output["convergence_analysis"][f"partial_{alg_name}"] = {
                "checked_seeds": int(len(improvements)),
                "improvements_percent_B_to_2B": [float(x) for x in improvements]
            }
            write_output()

        improvements_arr = np.array(improvements, dtype=float)
        mean_impr = float(np.mean(improvements_arr))
        median_impr = float(np.median(improvements_arr))
        frac_over_threshold = float(np.mean(improvements_arr > CONVERGENCE_MATERIAL_THRESHOLD_PCT))
        convergence_detail[alg_name] = {
            "improvements_percent_B_to_2B": [float(x) for x in improvements],
            "mean_improvement_percent": mean_impr,
            "median_improvement_percent": median_impr,
            "fraction_seeds_above_threshold": frac_over_threshold,
            "passes_material_change_threshold": bool(
                (mean_impr <= CONVERGENCE_MATERIAL_THRESHOLD_PCT) and
                (median_impr <= CONVERGENCE_MATERIAL_THRESHOLD_PCT) and
                (frac_over_threshold <= 0.2)
            )
        }

    convergence_pass = all(v["passes_material_change_threshold"] for v in convergence_detail.values())

    print("[10/10] Convergentiecurves, extra analyses, plot en conclusie...")
    grid = np.linspace(0.0, TIME_BUDGET_SECONDS, 81)
    mean_curves, std_curves = {}, {}
    for alg in algorithms:
        curves = [interp_history_to_grid(r["history_times"], r["history_best"], grid) for r in detailed_runs[alg]]
        curves = np.array(curves)
        mean_curves[alg] = np.nanmean(curves, axis=0)
        std_curves[alg] = np.nanstd(curves, axis=0, ddof=1)

    # Convergence speed proxy: area under best-so-far curve (lower is better)
    auc_scores = {}
    for alg in algorithms:
        curves = [interp_history_to_grid(r["history_times"], r["history_best"], grid) for r in detailed_runs[alg]]
        auc = [float(np.trapz(c, grid) / (grid[-1] - grid[0])) for c in curves]
        auc_scores[alg] = {
            "per_seed_time_averaged_best_distance": auc,
            "mean": float(np.mean(auc)),
            "std": float(np.std(auc, ddof=1))
        }

    # Time-to-target: first time reaching within 1% of own final best (smaller = faster)
    ttt = {}
    for alg in algorithms:
        per_seed = []
        for r in detailed_runs[alg]:
            t = np.array(r["history_times"], dtype=float)
            b = np.array(r["history_best"], dtype=float)
            target = float(r["best_distance"] * 1.01)
            idx = np.where(b <= target)[0]
            reach_t = float(t[idx[0]]) if len(idx) > 0 else float(TIME_BUDGET_SECONDS)
            per_seed.append(reach_t)
        ttt[alg] = {
            "per_seed_seconds": [float(x) for x in per_seed],
            "mean_seconds": float(np.mean(per_seed)),
            "std_seconds": float(np.std(per_seed, ddof=1))
        }

    sanity_checks = []

    for alg in ["ACO", "ACO_LS", "GA", "SA"]:
        mean_alg = float(np.mean(per_alg_distances[alg]))
        sanity_checks.append({
            "name": f"{alg}_better_than_nearest_neighbor_baseline",
            "passes": bool(mean_alg < nn_baseline),
            "algorithm_mean": mean_alg,
            "nearest_neighbor_baseline": nn_baseline
        })

    for alg in ["ACO", "ACO_LS", "GA", "SA"]:
        initials = np.array([r["initial_distance"] for r in detailed_runs[alg]], dtype=float)
        finals = np.array([r["best_distance"] for r in detailed_runs[alg]], dtype=float)
        rel_improvements = (initials - finals) / np.maximum(initials, 1e-9) * 100.0
        mean_rel_impr = float(np.mean(rel_improvements))
        sanity_checks.append({
            "name": f"{alg}_search_improves_over_initial_state",
            "passes": bool(mean_rel_impr > 1.0),
            "mean_relative_improvement_percent": mean_rel_impr,
            "per_seed_relative_improvement_percent": [float(x) for x in rel_improvements]
        })

    fairness_ok = True
    fairness_details = {}
    for alg in ["ACO", "ACO_LS", "GA", "SA"]:
        runtimes = np.array([r["runtime_seconds"] for r in detailed_runs[alg]], dtype=float)
        eval_hits = np.array([1 if r["hit_eval_cap"] else 0 for r in detailed_runs[alg]], dtype=int)
        all_close = bool(np.all(np.abs(runtimes - TIME_BUDGET_SECONDS) <= 0.25))
        no_eval_hit = bool(np.sum(eval_hits) == 0)
        passes = bool(all_close and no_eval_hit)
        fairness_ok = fairness_ok and passes
        fairness_details[alg] = {
            "mean_runtime_seconds": float(np.mean(runtimes)),
            "min_runtime_seconds": float(np.min(runtimes)),
            "max_runtime_seconds": float(np.max(runtimes)),
            "all_runs_within_0p25s_of_time_budget": all_close,
            "num_runs_hitting_eval_cap": int(np.sum(eval_hits)),
            "passes": passes
        }
    sanity_checks.append({
        "name": "equal_compute_budget_enforced_all_algorithms",
        "passes": bool(fairness_ok),
        "details": fairness_details
    })

    sanity_checks.append({
        "name": "convergence_B_to_2B_material_change_check_for_ACO_and_ACO_LS",
        "passes": bool(convergence_pass),
        "threshold_percent": CONVERGENCE_MATERIAL_THRESHOLD_PCT,
        "details": convergence_detail
    })

    acols_vs_aco_mean_diff = float(summary["ACO_LS"]["mean_distance"] - summary["ACO"]["mean_distance"])
    sanity_checks.append({
        "name": "acols_not_worse_than_aco_mean_distance",
        "passes": bool(acols_vs_aco_mean_diff <= 0.0),
        "mean_diff_ACO_LS_minus_ACO": acols_vs_aco_mean_diff
    })

    acols_better_quality = summary["ACO_LS"]["mean_distance"] < min(summary["ACO"]["mean_distance"], summary["GA"]["mean_distance"], summary["SA"]["mean_distance"])
    acols_faster_auc = auc_scores["ACO_LS"]["mean"] < min(auc_scores["ACO"]["mean"], auc_scores["GA"]["mean"], auc_scores["SA"]["mean"])

    sig_map = {c["name"]: c["significant_after_holm"] for c in comparisons_primary}
    sig_vs_aco = sig_map.get("ACO_LS_vs_ACO", False)
    sig_vs_ga = sig_map.get("ACO_LS_vs_GA", False)
    sig_vs_sa = sig_map.get("ACO_LS_vs_SA", False)

    if acols_better_quality and (sig_vs_aco or sig_vs_ga or sig_vs_sa):
        hypothesis_conclusion = "supported"
    elif acols_better_quality:
        hypothesis_conclusion = "partially_supported"
    else:
        hypothesis_conclusion = "rejected"

    output["results"] = {
        "per_seed_distances": per_seed_df.to_dict(orient='records'),
        "summary": summary,
        "paired_t_tests_holm_bonferroni_primary": {
            "alpha": ALPHA,
            "comparisons": comparisons_primary
        },
        "convergence_speed_proxies": {
            "auc_time_averaged_best_distance": auc_scores,
            "time_to_1pct_of_own_final_best": ttt,
            "acols_best_auc": bool(acols_faster_auc)
        },
        "relative_mean_gap_percent": {
            "ACO_LS_minus_ACO_percent": float((summary["ACO_LS"]["mean_distance"] - summary["ACO"]["mean_distance"]) / max(summary["ACO"]["mean_distance"], 1e-9) * 100.0),
            "ACO_LS_minus_GA_percent": float((summary["ACO_LS"]["mean_distance"] - summary["GA"]["mean_distance"]) / max(summary["GA"]["mean_distance"], 1e-9) * 100.0),
            "ACO_LS_minus_SA_percent": float((summary["ACO_LS"]["mean_distance"] - summary["SA"]["mean_distance"]) / max(summary["SA"]["mean_distance"], 1e-9) * 100.0)
        },
        "best_algorithm_by_mean_distance": min(summary.items(), key=lambda kv: kv[1]["mean_distance"])[0],
        "hypothesis_conclusion": hypothesis_conclusion
    }

    output["convergence_analysis"] = {
        "criterion": (
            f"Voor ACO en ACO-LS: mean en mediaan verbetering van B naar 2B <= {CONVERGENCE_MATERIAL_THRESHOLD_PCT}% "
            f"en <=20% seeds boven drempel"
        ),
        "base_budget_seconds": TIME_BUDGET_SECONDS,
        "double_budget_seconds": TIME_BUDGET_SECONDS * DOUBLE_BUDGET_FACTOR,
        "seeds_checked": SEEDS_TEST,
        "details": convergence_detail,
        "all_checked_algorithms_pass": bool(convergence_pass)
    }

    output["history_aggregates"] = {
        "time_grid_seconds": [float(x) for x in grid],
        "mean_best_distance": {alg: [float(x) for x in curve] for alg, curve in mean_curves.items()},
        "std_best_distance": {alg: [float(x) for x in curve] for alg, curve in std_curves.items()}
    }

    output["sanity_checks"] = sanity_checks

    if hypothesis_conclusion != "supported":
        output["warnings"].append("Hypothese is niet volledig ondersteund onder deze opzet en budgetten.")
    if not convergence_pass:
        output["warnings"].append("Convergentiecriterium (B->2B) faalt voor ACO en/of ACO-LS; interpretatie met voorzichtigheid.")
    if dataset_source == "synthetic_fallback":
        output["warnings"].append("Fallback naar synthetische data gebruikt; externe validiteit t.o.v. echte TSPLIB-instantie is beperkt.")
    output["warnings"].append("Beperking: slechts één TSP-instantie (berlin52) geëvalueerd; generaliseerbaarheid is beperkt.")
    output["warnings"].append("Metaheuristische uitkomsten blijven stochastisch en afhankelijk van hyperparameterzoekruimte.")

    try:
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))

        for alg in ["ACO", "ACO_LS", "GA", "SA"]:
            axes[0, 0].plot(grid, mean_curves[alg], label=alg)
            axes[0, 0].fill_between(
                grid,
                mean_curves[alg] - std_curves[alg],
                mean_curves[alg] + std_curves[alg],
                alpha=0.15
            )
        axes[0, 0].set_title('Gemiddelde beste afstand vs tijd (10 seeds)')
        axes[0, 0].set_xlabel('Tijd (s)')
        axes[0, 0].set_ylabel('Beste tourlengte (lager is beter)')
        axes[0, 0].grid(True, alpha=0.3)
        axes[0, 0].legend()

        data = [
            per_alg_distances["ACO"],
            per_alg_distances["ACO_LS"],
            per_alg_distances["GA"],
            per_alg_distances["SA"]
        ]
        axes[0, 1].boxplot(data, showmeans=True)
        axes[0, 1].set_xticks([1, 2, 3, 4])
        axes[0, 1].set_xticklabels(['ACO', 'ACO-LS', 'GA', 'SA'])
        axes[0, 1].set_title('Eindkwaliteit over 10 seeds')
        axes[0, 1].set_ylabel('Beste gevonden tourlengte')
        axes[0, 1].grid(True, axis='y', alpha=0.3)

        cfg_ids = [r["config_id"] for r in tuning_records]
        cfg_means = [r["mean_distance"] for r in tuning_records]
        cfg_stds = [r["std_distance"] for r in tuning_records]
        axes[1, 0].errorbar(cfg_ids, cfg_means, yerr=cfg_stds, fmt='o-', capsize=3)
        axes[1, 0].set_title('ACO-LS tuning: configscore (mean ± sd over tuning seeds)')
        axes[1, 0].set_xlabel('Config ID')
        axes[1, 0].set_ylabel('Tourlengte')
        axes[1, 0].grid(True, alpha=0.3)

        algs = ["ACO", "ACO_LS"]
        mean_impr = [convergence_detail[a]["mean_improvement_percent"] for a in algs]
        axes[1, 1].bar(algs, mean_impr)
        axes[1, 1].axhline(CONVERGENCE_MATERIAL_THRESHOLD_PCT, linestyle='--', linewidth=1)
        axes[1, 1].set_title('Gem. verbetering (%) bij budgetverdbeling B→2B')
        axes[1, 1].set_ylabel('Verbetering % (positief = beter met 2B)')
        axes[1, 1].grid(True, axis='y', alpha=0.3)

        plt.tight_layout()
        plt.savefig('/app/plot.png', dpi=150)
        plt.close(fig)
    except Exception as e:
        output["warnings"].append(f"Plotgeneratie mislukte: {repr(e)}")
        print("WAARSCHUWING: plotgeneratie mislukte", repr(e))

    write_output()
    print("Klaar. output.json en plot.png zijn geschreven.")

except Exception as e:
    print("FATALE FOUT:", repr(e))
    print(traceback.format_exc())
    output["warnings"].append(f"Fatale fout: {repr(e)}")
    output["warnings"].append(traceback.format_exc())
    if output.get("dataset_used", "") == "":
        output["dataset_used"] = "onbekend door fout vóór datasetselectie"

    try:
        plt.figure(figsize=(4, 3))
        plt.text(0.05, 0.5, "Experiment failed; see output.json warnings", fontsize=9)
        plt.axis('off')
        plt.tight_layout()
        plt.savefig('/app/plot.png', dpi=120)
        plt.close()
    except Exception:
        pass

    write_output()

```
