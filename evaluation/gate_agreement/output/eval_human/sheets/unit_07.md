# Eenheid 07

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

**Hypothese:** Systematic hyperparameter tuning of genetic algorithms results in comparable solution quality to simulated annealing and ant colony optimization for the Traveling Salesman Problem under similar compute budgets.

**Onderzoeksvraag:** Does systematic hyperparameter tuning of genetic algorithms result in comparable solution quality to simulated annealing and ant colony optimization for the Traveling Salesman Problem under similar compute budgets?

**Uitvoering geslaagd:** True (pogingen: 1)

## Specificatie: stappen

1. 1. Verifieer dat de TSPLIB 'berlin52' dataset beschikbaar is op de opgegeven locatie (https://raw.githubusercontent.com/rhgrant10/tsplib95/master/archives/problems/tsp/berlin52.tsp); indien niet gevonden, gebruik gesimuleerde coördinaten.
2. 2. Implementeer of verkrijg implementaties van genetic algorithms, simulated annealing en ant colony optimization voor de Traveling Salesman Problem.
3. 3. Voer systematische hyperparametertuning uit voor de genetic algorithm op de training runs. Gebruik technieken zoals grid search of random search met een vast compute budget, bijvoorbeeld een factor 2 hoger dan de experiment 1 settings, en selecteer parametercombinaties die de beste prestaties leveren.
4. 4. Pas de best gevonden hyperparameterset toe en test genetic algorithms opnieuw onder de eerder gedefinieerde compute budget en seeds (10 runs).
5. 5. Voor elke van de drie algoritmes (geoptimaliseerde genetic algorithms, simulated annealing, en ant colony optimization), voer 10 runs uit met dezelfde random seeds en compute beperkingen als in experiment 1.
6. 6. Meet de kwaliteit van de gevonden oplossingen in termen van totale gereisde afstand.
7. 7. Gebruik statistische analyses zoals gepaarde t-tests om de resultaten van de geoptimaliseerde genetic algorithms te vergelijken met die van simulated annealing en ant colony optimization, en voer een Holm-Bonferroni-correctie uit voor meervoudige vergelijkingen.
8. 8. Verzamel en rapporteer gemiddelde en standaarddeviatie van de oplossingskwaliteiten voor elk algoritme, en bepaal of waargenomen verschillen statistisch significant zijn.
9. 9. Controleer dat extra rekentijd geen wezenlijke verbetering van de oplossingskwaliteit voor elk algoritme oplevert door runs te verdubbelen in tijdsbudget, zoals in experiment 1 beschreven.
10. 10. Visualiseer vergelijkende prestaties met behulp van plots die convergentie en achieved solution quality voor elk algoritme over de tijd illustreren.

**Verwachte output:** Vergelijkbare oplossing van Genetic Algorithm met betrekking tot kwaliteitsverbeteringen ten opzichte van de oorspronkelijke instellingen, met vergelijkbare prestaties bij oplossingen gevonden door Simulated Annealing en Ant Colony Optimization. Statistisch gevalideerd met t-tests als de essentiële metrieken statistisch significant zijn. Grafieken tonen verschillen in oplossingkwaliteit en convergentie voor elk algoritme.

**Dataset (motivatie):** The hypothesis involves solving the Traveling Salesman Problem, which is defined by real-world city coordinates and distances; thus, it requires the use of an external dataset like TSPLIB's berlin52 to be meaningful.

## Output (output.json, lange lijsten ingekort)

```json
{"dataset_used": "echt: TSPLIB berlin52 via https://raw.githubusercontent.com/rhgrant10/tsplib95/master/archives/problems/tsp/berlin52.tsp (52 steden, EUC_2D afgeronde afstanden)", "deviations": [], "warnings": ["Beperking: slechts één TSP-instantie (berlin52) geëvalueerd; generaliseerbaarheid is beperkt.", "Hyperparametertuning blijft afhankelijk van gekozen zoekruimte en budget; andere ruimtes kunnen andere uitkomsten geven."], "experiment": {"topic": "Simulated annealing, GA tuning, and ACO for TSP under equal compute budgets", "research_question": "Does systematic hyperparameter tuning of GA yield solution quality comparable to SA and ACO under equal compute budgets?", "instance": "berlin52", "seeds_test_runs": [0, 1, 2, 3, 4, "... (5 van 10 items weggelaten; mean=4.5, min=0, max=9)"], "seeds_tuning_runs": [101, 102, 103, 104, 105, 106], "compute_budget_main": {"time_budget_seconds": 8.0, "evaluation_cap": 10000000}, "compute_budget_tuning": {"time_budget_seconds": 16.0, "evaluation_cap": 20000000, "relative_to_experiment1": "2x"}, "double_budget_factor_for_convergence_check": 2.0, "alpha_significance": 0.05, "tuning_total_configs": 16}, "dataset_verification": {"source_url": "https://raw.githubusercontent.com/rhgrant10/tsplib95/master/archives/problems/tsp/berlin52.tsp", "available": true, "instance_name": "berlin52", "type": "TSP", "dimension": 52, "edge_weight_type": "EUC_2D", "coords_shape": [52, 2], "distance_matrix_shape": [52, 52], "distance_symmetric": true, "distance_diagonal_zero": true, "coordinates_head": [[565.0, 575.0], [25.0, 185.0], [345.0, 750.0], [945.0, 685.0], [845.0, 655.0]]}, "tuning": {"status": "done", "method": "systematic_random_search_fixed_budget", "n_configs": 16, "tuning_seed_count": 6, "tuning_time_budget_seconds": 16.0, "tuning_eval_cap": 20000000, "records": [{"config_id": 1, "config": {"pop_size": 80, "mutation_prob": 0.35, "inversion_prob": 0.25, "local_search_prob": 0.3, "elite_count": 4, "tournament_group": 6, "two_opt_tries": 3, "nn_init_count": 12, "nn_ls_prob": 0.4, "nn_ls_tries": 10}, "seed_distances": [7542.0, 7732.0, 8019.0, 7542.0, 8089.0, 7596.0], "mean_distance": 7753.3333, "std_distance": 244.0423, "mean_runtime_seconds": 16.0003, "mean_evals": 224278.3333}, {"config_id": 2, "config": {"pop_size": 120, "mutation_prob": 0.2, "inversion_prob": 0.35, "local_search_prob": 0.8, "elite_count": 4, "tournament_group": 7, "two_opt_tries": 8, "nn_init_count": 20, "nn_ls_prob": 0.7, "nn_ls_tries": 15}, "seed_distances": [7542.0, 7542.0, 7986.0, 8066.0, 7886.0, 7542.0], "mean_distance": 7760.6667, "std_distance": 246.2346, "mean_runtime_seconds": 16.0009, "mean_evals": 83294.0}, {"config_id": 3, "config": {"pop_size": 140, "mutation_prob": 0.1, "inversion_prob": 0.2, "local_search_prob": 0.8, "elite_count": 4, "tournament_group": 7, "two_opt_tries": 3, "nn_init_count": 20, "nn_ls_prob": 0.5, "nn_ls_tries": 12}, "seed_distances": [7542.0, 7657.0, 7991.0, 8055.0, 7994.0, 7542.0], "mean_distance": 7796.8333, "std_distance": 241.9334, "mean_runtime_seconds": 16.0007, "mean_evals": 142064.3333}, {"config_id": 4, "config": {"pop_size": 140, "mutation_prob": 0.4, "inversion_prob": 0.5, "local_search_prob": 1.0, "elite_count": 6, "tournament_group": 5, "two_opt_tries": 10, "nn_init_count": 20, "nn_ls_prob": 0.3, "nn_ls_tries": 8}, "seed_distances": [7596.0, 7596.0, 7991.0, 7865.0, 7986.0, 7542.0], "mean_distance": 7762.6667, "std_distance": 208.1996, "mean_runtime_seconds": 16.0008, "mean_evals": 61156.1667}, {"config_id": 5, "config": {"pop_size": 80, "mutation_prob": 0.4, "inversion_prob": 0.5, "local_search_prob": 1.0, "elite_count": 2, "tournament_group": 7, "two_opt_tries": 6, "nn_init_count": 28, "nn_ls_prob": 0.3, "nn_ls_tries": 12}, "seed_distances": [7542.0, 7542.0, 8001.0, 7542.0, 7986.0, 7801.0], "mean_distance": 7735.6667, "std_distance": 223.543, "mean_runtime_seconds": 16.0008, "mean_evals": 87225.6667}, "... (11 van 16 items weggelaten)"], "top3_by_mean_distance": [{"config_id": 14, "config": {"pop_size": 80, "mutation_prob": 0.3, "inversion_prob": 0.5, "local_search_prob": 0.8, "elite_count": 6, "tournament_group": 7, "two_opt_tries": 10, "nn_init_count": 12, "nn_ls_prob": 0.3, "nn_ls_tries": 16}, "seed_distances": [7596.0, 7542.0, 7935.0, 7542.0, 7749.0, 7542.0], "mean_distance": 7651.0, "std_distance": 160.579, "mean_runtime_seconds": 16.0004, "mean_evals": 78035.1667}, {"config_id": 9, "config": {"pop_size": 140, "mutation_prob": 0.1, "inversion_prob": 0.5, "local_search_prob": 1.0, "elite_count": 6, "tournament_group": 9, "two_opt_tries": 6, "nn_init_count": 20, "nn_ls_prob": 0.3, "nn_ls_tries": 12}, "seed_distances": [7542.0, 7542.0, 7986.0, 7770.0, 7757.0, 7542.0], "mean_distance": 7689.8333, "std_distance": 181.2274, "mean_runtime_seconds": 16.0007, "mean_evals": 90273.1667}, {"config_id": 7, "config": {"pop_size": 140, "mutation_prob": 0.3, "inversion_prob": 0.2, "local_search_prob": 0.6, "elite_count": 2, "tournament_group": 7, "two_opt_tries": 10, "nn_init_count": 12, "nn_ls_prob": 0.5, "nn_ls_tries": 12}, "seed_distances": [7596.0, 7542.0, 7986.0, 7542.0, 7974.0, 7596.0], "mean_distance": 7706.0, "std_distance": 213.6427, "mean_runtime_seconds": 16.0006, "mean_evals": 92401.8333}], "selected_config": {"pop_size": 80, "mutation_prob": 0.3, "inversion_prob": 0.5, "local_search_prob": 0.8, "elite_count": 6, "tournament_group": 7, "two_opt_tries": 10, "nn_init_count": 12, "nn_ls_prob": 0.3, "nn_ls_tries": 16}, "default_config": {"pop_size": 80, "mutation_prob": 0.35, "inversion_prob": 0.25, "local_search_prob": 0.3, "elite_count": 4, "tournament_group": 6, "two_opt_tries": 3, "nn_init_count": 12, "nn_ls_prob": 0.4, "nn_ls_tries": 10}}, "results": {"per_seed_distances": [{"seed": 0, "GA_tuned": 7986.0, "SA": 7950.0, "ACO": 7542.0, "GA_default": 8108.0}, {"seed": 1, "GA_tuned": 8024.0, "SA": 8104.0, "ACO": 7689.0, "GA_default": 8108.0}, {"seed": 2, "GA_tuned": 7542.0, "SA": 8023.0, "ACO": 7780.0, "GA_default": 7711.0}, {"seed": 3, "GA_tuned": 7865.0, "SA": 7732.0, "ACO": 7657.0, "GA_default": 7997.0}, {"seed": 4, "GA_tuned": 7596.0, "SA": 7542.0, "ACO": 7701.0, "GA_default": 7711.0}, "... (5 van 10 items weggelaten)"], "summary": {"GA_tuned": {"mean_distance": 7781.3, "std_distance": 170.4771, "min_distance": 7542.0, "max_distance": 8024.0}, "SA": {"mean_distance": 7772.1, "std_distance": 207.1733, "min_distance": 7542.0, "max_distance": 8104.0}, "ACO": {"mean_distance": 7634.6, "std_distance": 85.5508, "min_distance": 7542.0, "max_distance": 7780.0}, "GA_default": {"mean_distance": 7835.2, "std_distance": 221.3046, "min_distance": 7542.0, "max_distance": 8108.0}}, "paired_t_tests_holm_bonferroni_primary": {"alpha": 0.05, "comparisons": [{"name": "GA_tuned_vs_SA", "p_value_raw": 0.8941, "p_value_holm": 0.8941, "t_stat": 0.137, "mean_diff_GA_tuned_minus_other": 9.2, "direction": "GA_tuned_better_if_negative", "significant_after_holm": false}, {"name": "GA_tuned_vs_ACO", "p_value_raw": 0.0618, "p_value_holm": 0.1236, "t_stat": 2.1323, "mean_diff_GA_tuned_minus_other": 146.7, "direction": "GA_tuned_better_if_negative", "significant_after_holm": false}]}, "paired_t_test_tuned_vs_default_exploratory": {"name": "GA_tuned_vs_GA_default", "p_value": 0.2398, "t_stat": -1.2587, "mean_diff_tuned_minus_default": -53.9, "direction": "tuned_better_if_negative"}, "relative_mean_gap_percent": {"GA_tuned_minus_SA_percent": 0.1184, "GA_tuned_minus_ACO_percent": 1.9215}, "best_algorithm_by_mean_primary": "ACO", "hypothesis_conclusion": "supported"}, "convergence_analysis": {"criterion": "Per algoritme: mean en mediaan verbetering van B naar 2B <= 1.0% en <=20% seeds boven drempel", "base_budget_seconds": 8.0, "double_budget_seconds": 16.0, "seeds_checked": [0, 1, 2, 3, 4, "... (5 van 10 items weggelaten; mean=4.5, min=0, max=9)"], "details": {"GA_tuned": {"improvements_percent_B_to_2B": [0.0, 0.4736, 0.0, 0.1526, 0.0, "... (5 van 10 items weggelaten; mean=0.2118, min=0.0, max=1.4914)"], "mean_improvement_percent": 0.2118, "median_improvement_percent": 0.0, "fraction_seeds_above_threshold": 0.1, "passes_material_change_threshold": true}, "SA": {"improvements_percent_B_to_2B": [0.0, 0.0, 0.0, 0.0, 0.0, "... (5 van 10 items weggelaten; mean=0.0, min=0.0, max=0.0)"], "mean_improvement_percent": 0.0, "median_improvement_percent": 0.0, "fraction_seeds_above_threshold": 0.0, "passes_material_change_threshold": true}, "ACO": {"improvements_percent_B_to_2B": [0.0, 0.0, 0.0, 0.0, 0.0, "... (5 van 10 items weggelaten; mean=0.0, min=0.0, max=0.0)"], "mean_improvement_percent": 0.0, "median_improvement_percent": 0.0, "fraction_seeds_above_threshold": 0.0, "passes_material_change_threshold": true}}, "all_algorithms_pass": true}, "history_aggregates": {"time_grid_seconds": [0.0, 0.1, 0.2, 0.3, 0.4, "... (76 van 81 items weggelaten; mean=4.0, min=0.0, max=8.0)"], "mean_best_distance": {"GA_tuned": [8507.9, 8299.95, 8092.0, 8002.55, 7913.1, "... (76 van 81 items weggelaten; mean=7814.558, min=7781.3, max=8507.9)"], "SA": [29464.4, 26819.2, 24174.0, 23811.75, 23449.5, "... (76 van 81 items weggelaten; mean=11304.3278, min=7772.1, max=29464.4)"], "ACO": [29464.4, 18997.25, 8530.1, 8305.5, 8080.9, "... (76 van 81 items weggelaten; mean=8095.5198, min=7634.6, max=29464.4)"]}, "std_best_distance": {"GA_tuned": [336.3039, 327.6581, 325.2018, 286.9138, 269.9207, "... (76 van 81 items weggelaten; mean=180.6617, min=161.9911, max=336.3039)"], "SA": [1599.1897, 763.132, 436.1373, 486.8872, 714.7793, "... (76 van 81 items weggelaten; mean=320.7218, min=153.5651, max=1599.1897)"], "ACO": [1599.1897, 805.257, 214.5561, 150.0611, 119.4631, "... (76 van 81 items weggelaten; mean=118.0266, min=72.4165, max=1599.1897)"]}}, "training_convergence": {"not_applicable": {"reason": "Dit experiment gebruikt tijdgebudgetteerde metaheuristieken (GA/SA/ACO), geen epoch-gebaseerde modeltraining."}}, "sanity_checks": [{"name": "GA_tuned_better_than_nearest_neighbor_baseline", "passes": true, "algorithm_mean": 7781.3, "nearest_neighbor_baseline": 9375.5769}, {"name": "SA_better_than_nearest_neighbor_baseline", "passes": true, "algorithm_mean": 7772.1, "nearest_neighbor_baseline": 9375.5769}, {"name": "ACO_better_than_nearest_neighbor_baseline", "passes": true, "algorithm_mean": 7634.6, "nearest_neighbor_baseline": 9375.5769}, {"name": "GA_default_better_than_nearest_neighbor_baseline", "passes": true, "algorithm_mean": 7835.2, "nearest_neighbor_baseline": 9375.5769}, {"name": "GA_tuned_search_improves_over_initial_state", "passes": true, "mean_relative_improvement_percent": 8.4684, "per_seed_relative_improvement_percent": [8.3439, 9.3128, 8.0916, 11.1099, 7.1507, "... (5 van 10 items weggelaten; mean=8.4684, min=4.9354, max=12.4323)"]}, "... (6 van 11 items weggelaten)"]}
```

## Stdout (laatste 3000 tekens)

```
terations=1455, hit_eval_cap=False
GA_default seed 4 (5/10): best=7711.00, runtime=8.000s (wall 8.004s), evals=116400, iterations=1454, hit_eval_cap=False
GA_default seed 5 (6/10): best=7842.00, runtime=8.000s (wall 8.004s), evals=116826, iterations=1460, hit_eval_cap=False
GA_default seed 6 (7/10): best=8080.00, runtime=8.000s (wall 8.005s), evals=117627, iterations=1470, hit_eval_cap=False
GA_default seed 7 (8/10): best=7657.00, runtime=8.000s (wall 8.005s), evals=117131, iterations=1464, hit_eval_cap=False
GA_default seed 8 (9/10): best=7596.00, runtime=8.001s (wall 8.005s), evals=116535, iterations=1456, hit_eval_cap=False
GA_default seed 9 (10/10): best=7542.00, runtime=8.000s (wall 8.004s), evals=117125, iterations=1464, hit_eval_cap=False
[6/10 + 7/10 + 8/10] Statistische analyse (paired t-tests + Holm), samenvattingen en sanity checks...
[9/10] Convergentie-budgetcheck B vs 2B voor GA_tuned/SA/ACO...
Convergentiecheck GA_tuned ...
  seed 0: best@B=7986.00, best@2B=7986.00, improvement=0.0000%
  seed 1: best@B=8024.00, best@2B=7986.00, improvement=0.4736%
  seed 2: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
  seed 3: best@B=7865.00, best@2B=7853.00, improvement=0.1526%
  seed 4: best@B=7596.00, best@2B=7596.00, improvement=0.0000%
  seed 5: best@B=7762.00, best@2B=7762.00, improvement=0.0000%
  seed 6: best@B=7930.00, best@2B=7930.00, improvement=0.0000%
  seed 7: best@B=7596.00, best@2B=7596.00, improvement=0.0000%
  seed 8: best@B=7711.00, best@2B=7596.00, improvement=1.4914%
  seed 9: best@B=7801.00, best@2B=7801.00, improvement=0.0000%
Convergentiecheck SA ...
  seed 0: best@B=8021.00, best@2B=8021.00, improvement=0.0000%
  seed 1: best@B=8074.00, best@2B=8074.00, improvement=0.0000%
  seed 2: best@B=7667.00, best@2B=7667.00, improvement=0.0000%
  seed 3: best@B=7952.00, best@2B=7952.00, improvement=0.0000%
  seed 4: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
  seed 5: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
  seed 6: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
  seed 7: best@B=7726.00, best@2B=7726.00, improvement=0.0000%
  seed 8: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
  seed 9: best@B=7902.00, best@2B=7902.00, improvement=0.0000%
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
[10/10] Convergentiecurves, plot en conclusie opbouwen...
Klaar. output.json en plot.png zijn geschreven.

```

## Code

```python
import json
import time
import traceback
import urllib.request
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
import tsplib95
from statsmodels.stats.multitest import multipletests

# ============================================================
# Config
# ============================================================
TIME_BUDGET_SECONDS = 8.0              # base budget B (as in protocol style)
DOUBLE_BUDGET_FACTOR = 2.0             # 2B for convergence-validity check
EVAL_BUDGET_PER_RUN = 10_000_000       # generous eval cap, time should bind
SEEDS_TEST = list(range(10))
ALPHA = 0.05
CONVERGENCE_MATERIAL_THRESHOLD_PCT = 1.0
TSPLIB_URL = "https://raw.githubusercontent.com/rhgrant10/tsplib95/master/archives/problems/tsp/berlin52.tsp"

# Tuning: systematic random search under 2x compute budget
TUNING_TIME_BUDGET_SECONDS = TIME_BUDGET_SECONDS * 2.0
TUNING_EVAL_BUDGET = int(EVAL_BUDGET_PER_RUN * 2.0)
TUNING_SEEDS = [101, 102, 103, 104, 105, 106]
N_TUNING_CONFIGS_TOTAL = 16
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
            "reason": "Dit experiment gebruikt tijdgebudgetteerde metaheuristieken (GA/SA/ACO), geen epoch-gebaseerde modeltraining."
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
    for _ in range(tries):
        i, j = sorted(rng.integers(0, n, 2))
        if i == j:
            continue
        cand = best.copy()
        cand[i:j + 1] = cand[i:j + 1][::-1]
        cand_len = tour_length(cand, D)
        if cand_len < best_len:
            best, best_len = cand, cand_len
    return best, best_len


def record_checkpoint(hist_t, hist_b, elapsed, current_best, next_cp, interval, total_time):
    while next_cp <= total_time + 1e-12 and elapsed >= next_cp:
        hist_t.append(float(next_cp))
        hist_b.append(float(current_best))
        next_cp += interval
    return next_cp


def run_sa(seed, D, total_time, eval_cap, temp_start=15000.0, temp_end=1e-4):
    rng = np.random.default_rng(seed)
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
    nn_init_count=12,
    nn_ls_prob=0.40,
    nn_ls_tries=10
):
    rng = np.random.default_rng(seed)
    n = D.shape[0]

    population = []
    nn_count = int(min(nn_init_count, pop_size, n))
    starts = rng.choice(n, size=nn_count, replace=False)
    for s in starts:
        route = nearest_neighbor_route(int(s), D)
        if rng.random() < nn_ls_prob:
            route, _ = two_opt_once(route, D, rng, tries=nn_ls_tries)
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
                child, _ = two_opt_once(child, D, rng, tries=two_opt_tries)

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


def run_aco(seed, D, total_time, eval_cap, ants=40, alpha=1.0, beta=5.0, rho=0.55, q=180.0):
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
    evals = 0
    iteration = 0

    hist_t = [0.0]
    hist_b = [best_len]
    interval = max(0.2, total_time / 40)
    next_cp = interval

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

            if length < best_len:
                best_len = float(length)
                best_route = tour.copy()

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


def sample_ga_config(rng):
    # Search space includes stronger memetic variants than the default
    space = {
        "pop_size": [80, 100, 120, 140],
        "mutation_prob": [0.10, 0.20, 0.30, 0.40],
        "inversion_prob": [0.20, 0.35, 0.50],
        "local_search_prob": [0.30, 0.60, 0.80, 1.00],
        "elite_count": [2, 4, 6],
        "tournament_group": [5, 7, 9],
        "two_opt_tries": [3, 6, 10],
        "nn_init_count": [12, 20, 28],
        "nn_ls_prob": [0.30, 0.50, 0.70],
        "nn_ls_tries": [8, 12, 16]
    }
    cfg = {}
    for k, vals in space.items():
        chosen = rng.choice(vals)
        cfg[k] = chosen.item() if hasattr(chosen, 'item') else chosen

    if cfg["elite_count"] >= cfg["pop_size"]:
        cfg["elite_count"] = max(1, cfg["pop_size"] // 10)
    cfg["nn_init_count"] = int(min(cfg["nn_init_count"], cfg["pop_size"]))
    return cfg


try:
    print("[1/10] TSPLIB berlin52 dataset verificatie...")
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
        "topic": "Simulated annealing, GA tuning, and ACO for TSP under equal compute budgets",
        "research_question": "Does systematic hyperparameter tuning of GA yield solution quality comparable to SA and ACO under equal compute budgets?",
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
            "relative_to_experiment1": "2x"
        },
        "double_budget_factor_for_convergence_check": DOUBLE_BUDGET_FACTOR,
        "alpha_significance": ALPHA,
        "tuning_total_configs": N_TUNING_CONFIGS_TOTAL
    }
    write_output()

    print("[2/10] Nearest-neighbor baseline berekenen...")
    nn_lengths = []
    for s in range(n_cities):
        nn_route = nearest_neighbor_route(s, D)
        nn_lengths.append(tour_length(nn_route, D))
    nn_baseline = float(np.mean(nn_lengths))
    print(f"NN-baseline mean route length: {nn_baseline:.2f}")

    print("[3/10] Systematische GA hyperparametertuning (fixed budget per config, 2x compute)...")
    default_ga_config = {
        "pop_size": 80,
        "mutation_prob": 0.35,
        "inversion_prob": 0.25,
        "local_search_prob": 0.30,
        "elite_count": 4,
        "tournament_group": 6,
        "two_opt_tries": 3,
        "nn_init_count": 12,
        "nn_ls_prob": 0.40,
        "nn_ls_tries": 10
    }

    # Include default + one strong hand-crafted memetic candidate + random unique samples
    memetic_anchor = {
        "pop_size": 120,
        "mutation_prob": 0.20,
        "inversion_prob": 0.35,
        "local_search_prob": 0.80,
        "elite_count": 4,
        "tournament_group": 7,
        "two_opt_tries": 8,
        "nn_init_count": 20,
        "nn_ls_prob": 0.70,
        "nn_ls_tries": 15
    }

    rng_tune = np.random.default_rng(TUNING_RANDOM_SEED)
    tuning_configs = [default_ga_config, memetic_anchor]
    seen = {tuple(sorted(default_ga_config.items())), tuple(sorted(memetic_anchor.items()))}

    while len(tuning_configs) < N_TUNING_CONFIGS_TOTAL:
        cfg = sample_ga_config(rng_tune)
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
            rr = run_ga(seed, D, TUNING_TIME_BUDGET_SECONDS, TUNING_EVAL_BUDGET, **cfg)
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

    # Select by mean distance, then lower std as tie-break
    tuning_records_sorted = sorted(tuning_records, key=lambda r: (r["mean_distance"], r["std_distance"]))
    best_tuned = tuning_records_sorted[0]["config"]

    output["tuning"] = {
        "status": "done",
        "method": "systematic_random_search_fixed_budget",
        "n_configs": len(tuning_configs),
        "tuning_seed_count": len(TUNING_SEEDS),
        "tuning_time_budget_seconds": TUNING_TIME_BUDGET_SECONDS,
        "tuning_eval_cap": TUNING_EVAL_BUDGET,
        "records": tuning_records,
        "top3_by_mean_distance": tuning_records_sorted[:3],
        "selected_config": best_tuned,
        "default_config": default_ga_config
    }
    write_output()
    print("Beste GA-config uit tuning:", best_tuned)

    print("[4/10 + 5/10] Hoofdbenchmark op 10 gedeelde seeds (GA_tuned, SA, ACO) + GA_default referentie...")
    algorithms_main = {
        "GA_tuned": lambda seed: run_ga(seed, D, TIME_BUDGET_SECONDS, EVAL_BUDGET_PER_RUN, **best_tuned),
        "SA": lambda seed: run_sa(seed, D, TIME_BUDGET_SECONDS, EVAL_BUDGET_PER_RUN),
        "ACO": lambda seed: run_aco(seed, D, TIME_BUDGET_SECONDS, EVAL_BUDGET_PER_RUN),
    }
    algorithms_extra = {
        "GA_default": lambda seed: run_ga(seed, D, TIME_BUDGET_SECONDS, EVAL_BUDGET_PER_RUN, **default_ga_config)
    }

    detailed_runs = {alg: [] for alg in list(algorithms_main.keys()) + list(algorithms_extra.keys())}

    for alg_name, fn in {**algorithms_main, **algorithms_extra}.items():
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

    print("[6/10 + 7/10 + 8/10] Statistische analyse (paired t-tests + Holm), samenvattingen en sanity checks...")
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

    t_stat_ga_sa, p_ga_sa = safe_ttest_rel(per_alg_distances["GA_tuned"], per_alg_distances["SA"])
    t_stat_ga_aco, p_ga_aco = safe_ttest_rel(per_alg_distances["GA_tuned"], per_alg_distances["ACO"])
    t_stat_ga_default, p_ga_default = safe_ttest_rel(per_alg_distances["GA_tuned"], per_alg_distances["GA_default"])

    pvals_primary = [p_ga_sa, p_ga_aco]
    reject_holm, pvals_holm, _, _ = multipletests(pvals_primary, alpha=ALPHA, method='holm')

    comparisons_primary = [
        {
            "name": "GA_tuned_vs_SA",
            "p_value_raw": float(p_ga_sa),
            "p_value_holm": float(pvals_holm[0]),
            "t_stat": float(t_stat_ga_sa),
            "mean_diff_GA_tuned_minus_other": float(np.mean(per_alg_distances["GA_tuned"] - per_alg_distances["SA"])),
            "direction": "GA_tuned_better_if_negative",
            "significant_after_holm": bool(reject_holm[0])
        },
        {
            "name": "GA_tuned_vs_ACO",
            "p_value_raw": float(p_ga_aco),
            "p_value_holm": float(pvals_holm[1]),
            "t_stat": float(t_stat_ga_aco),
            "mean_diff_GA_tuned_minus_other": float(np.mean(per_alg_distances["GA_tuned"] - per_alg_distances["ACO"])),
            "direction": "GA_tuned_better_if_negative",
            "significant_after_holm": bool(reject_holm[1])
        }
    ]

    comparison_tuned_vs_default = {
        "name": "GA_tuned_vs_GA_default",
        "p_value": float(p_ga_default),
        "t_stat": float(t_stat_ga_default),
        "mean_diff_tuned_minus_default": float(np.mean(per_alg_distances["GA_tuned"] - per_alg_distances["GA_default"])),
        "direction": "tuned_better_if_negative"
    }

    per_seed_records = []
    for i, seed in enumerate(SEEDS_TEST):
        per_seed_records.append({
            "seed": int(seed),
            "GA_tuned": float(per_alg_distances["GA_tuned"][i]),
            "SA": float(per_alg_distances["SA"][i]),
            "ACO": float(per_alg_distances["ACO"][i]),
            "GA_default": float(per_alg_distances["GA_default"][i])
        })
    per_seed_df = pd.DataFrame(per_seed_records)

    print("[9/10] Convergentie-budgetcheck B vs 2B voor GA_tuned/SA/ACO...")
    convergence_detail = {}
    for alg_name in ["GA_tuned", "SA", "ACO"]:
        improvements = []
        print(f"Convergentiecheck {alg_name} ...")

        for seed in SEEDS_TEST:
            if alg_name == "GA_tuned":
                ext = run_ga(seed, D, TIME_BUDGET_SECONDS * DOUBLE_BUDGET_FACTOR,
                             EVAL_BUDGET_PER_RUN * int(DOUBLE_BUDGET_FACTOR), **best_tuned)
            elif alg_name == "SA":
                ext = run_sa(seed, D, TIME_BUDGET_SECONDS * DOUBLE_BUDGET_FACTOR,
                             EVAL_BUDGET_PER_RUN * int(DOUBLE_BUDGET_FACTOR))
            else:
                ext = run_aco(seed, D, TIME_BUDGET_SECONDS * DOUBLE_BUDGET_FACTOR,
                              EVAL_BUDGET_PER_RUN * int(DOUBLE_BUDGET_FACTOR))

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

    print("[10/10] Convergentiecurves, plot en conclusie opbouwen...")
    grid = np.linspace(0.0, TIME_BUDGET_SECONDS, 81)
    mean_curves, std_curves = {}, {}
    for alg in algorithms_main:
        curves = [interp_history_to_grid(r["history_times"], r["history_best"], grid) for r in detailed_runs[alg]]
        curves = np.array(curves)
        mean_curves[alg] = np.nanmean(curves, axis=0)
        std_curves[alg] = np.nanstd(curves, axis=0, ddof=1)

    sanity_checks = []

    for alg in ["GA_tuned", "SA", "ACO", "GA_default"]:
        mean_alg = float(np.mean(per_alg_distances[alg]))
        sanity_checks.append({
            "name": f"{alg}_better_than_nearest_neighbor_baseline",
            "passes": bool(mean_alg < nn_baseline),
            "algorithm_mean": mean_alg,
            "nearest_neighbor_baseline": nn_baseline
        })

    for alg in ["GA_tuned", "SA", "ACO", "GA_default"]:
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
    for alg in ["GA_tuned", "SA", "ACO"]:
        runtimes = np.array([r["runtime_seconds"] for r in detailed_runs[alg]], dtype=float)
        eval_hits = np.array([1 if r["hit_eval_cap"] else 0 for r in detailed_runs[alg]], dtype=int)
        all_close = bool(np.all(np.abs(runtimes - TIME_BUDGET_SECONDS) <= 0.20))
        no_eval_hit = bool(np.sum(eval_hits) == 0)
        passes = bool(all_close and no_eval_hit)
        fairness_ok = fairness_ok and passes
        fairness_details[alg] = {
            "mean_runtime_seconds": float(np.mean(runtimes)),
            "min_runtime_seconds": float(np.min(runtimes)),
            "max_runtime_seconds": float(np.max(runtimes)),
            "all_runs_within_0p20s_of_time_budget": all_close,
            "num_runs_hitting_eval_cap": int(np.sum(eval_hits)),
            "passes": passes
        }
    sanity_checks.append({
        "name": "equal_compute_budget_enforced_primary_algorithms",
        "passes": bool(fairness_ok),
        "details": fairness_details
    })

    sanity_checks.append({
        "name": "convergence_B_to_2B_material_change_check",
        "passes": bool(convergence_pass),
        "threshold_percent": CONVERGENCE_MATERIAL_THRESHOLD_PCT,
        "details": convergence_detail
    })

    tuning_gain = float(summary["GA_default"]["mean_distance"] - summary["GA_tuned"]["mean_distance"])
    sanity_checks.append({
        "name": "ga_tuning_non_degradation_vs_default",
        "passes": bool(tuning_gain >= 0.0),
        "mean_distance_default_minus_tuned": tuning_gain,
        "interpretation": "positief betekent tuned beter (lagere afstand)"
    })

    # Build results/conclusion
    best_alg = min({k: v for k, v in summary.items() if k in ["GA_tuned", "SA", "ACO"]}.items(),
                   key=lambda kv: kv[1]["mean_distance"])[0]

    ga_better_than_sa = summary["GA_tuned"]["mean_distance"] < summary["SA"]["mean_distance"]
    ga_better_than_aco = summary["GA_tuned"]["mean_distance"] < summary["ACO"]["mean_distance"]
    ga_sig_vs_sa = comparisons_primary[0]["significant_after_holm"]
    ga_sig_vs_aco = comparisons_primary[1]["significant_after_holm"]

    rel_gap_sa = (summary["GA_tuned"]["mean_distance"] - summary["SA"]["mean_distance"]) / summary["SA"]["mean_distance"] * 100.0
    rel_gap_aco = (summary["GA_tuned"]["mean_distance"] - summary["ACO"]["mean_distance"]) / summary["ACO"]["mean_distance"] * 100.0

    comparable_to_sa = bool((rel_gap_sa <= 2.0) and (not ga_sig_vs_sa or ga_better_than_sa))
    comparable_to_aco = bool((rel_gap_aco <= 2.0) and (not ga_sig_vs_aco or ga_better_than_aco))

    if comparable_to_sa and comparable_to_aco:
        hypothesis_conclusion = "supported"
    elif (not comparable_to_sa) and (not comparable_to_aco):
        hypothesis_conclusion = "rejected"
    else:
        hypothesis_conclusion = "partially_supported"

    output["results"] = {
        "per_seed_distances": per_seed_df.to_dict(orient='records'),
        "summary": summary,
        "paired_t_tests_holm_bonferroni_primary": {
            "alpha": ALPHA,
            "comparisons": comparisons_primary
        },
        "paired_t_test_tuned_vs_default_exploratory": comparison_tuned_vs_default,
        "relative_mean_gap_percent": {
            "GA_tuned_minus_SA_percent": float(rel_gap_sa),
            "GA_tuned_minus_ACO_percent": float(rel_gap_aco)
        },
        "best_algorithm_by_mean_primary": best_alg,
        "hypothesis_conclusion": hypothesis_conclusion
    }

    output["convergence_analysis"] = {
        "criterion": (
            f"Per algoritme: mean en mediaan verbetering van B naar 2B <= {CONVERGENCE_MATERIAL_THRESHOLD_PCT}% "
            f"en <=20% seeds boven drempel"
        ),
        "base_budget_seconds": TIME_BUDGET_SECONDS,
        "double_budget_seconds": TIME_BUDGET_SECONDS * DOUBLE_BUDGET_FACTOR,
        "seeds_checked": SEEDS_TEST,
        "details": convergence_detail,
        "all_algorithms_pass": bool(convergence_pass)
    }

    output["history_aggregates"] = {
        "time_grid_seconds": [float(x) for x in grid],
        "mean_best_distance": {alg: [float(x) for x in curve] for alg, curve in mean_curves.items()},
        "std_best_distance": {alg: [float(x) for x in curve] for alg, curve in std_curves.items()}
    }

    output["sanity_checks"] = sanity_checks

    # Warnings/limitations
    if hypothesis_conclusion != "supported":
        output["warnings"].append("Hypothese is niet volledig ondersteund onder deze opzet en budgetten.")
    if not convergence_pass:
        output["warnings"].append("Convergentiecriterium (B->2B) faalt voor minstens één algoritme; interpretatie met voorzichtigheid.")
    if dataset_source == "synthetic_fallback":
        output["warnings"].append("Fallback naar synthetische data gebruikt; externe validiteit t.o.v. echte TSPLIB-instantie is beperkt.")
    output["warnings"].append("Beperking: slechts één TSP-instantie (berlin52) geëvalueerd; generaliseerbaarheid is beperkt.")
    output["warnings"].append("Hyperparametertuning blijft afhankelijk van gekozen zoekruimte en budget; andere ruimtes kunnen andere uitkomsten geven.")

    # Plot
    try:
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))

        for alg in ["GA_tuned", "SA", "ACO"]:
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
            per_alg_distances["GA_default"],
            per_alg_distances["GA_tuned"],
            per_alg_distances["SA"],
            per_alg_distances["ACO"],
        ]
        axes[0, 1].boxplot(data, showmeans=True)
        axes[0, 1].set_xticks([1, 2, 3, 4])
        axes[0, 1].set_xticklabels(['GA_def', 'GA_tuned', 'SA', 'ACO'])
        axes[0, 1].set_title('Eindkwaliteit over 10 seeds')
        axes[0, 1].set_ylabel('Beste gevonden tourlengte')
        axes[0, 1].grid(True, axis='y', alpha=0.3)

        cfg_ids = [r["config_id"] for r in tuning_records]
        cfg_means = [r["mean_distance"] for r in tuning_records]
        cfg_stds = [r["std_distance"] for r in tuning_records]
        axes[1, 0].errorbar(cfg_ids, cfg_means, yerr=cfg_stds, fmt='o-', capsize=3)
        axes[1, 0].set_title('GA tuning: configscore (mean ± sd over tuning seeds)')
        axes[1, 0].set_xlabel('Config ID')
        axes[1, 0].set_ylabel('Tourlengte')
        axes[1, 0].grid(True, alpha=0.3)

        algs = ["GA_tuned", "SA", "ACO"]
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

    # Attempt tiny fallback plot so pipeline still has /app/plot.png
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
