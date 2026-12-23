# Eenheid 09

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
{"dataset_used": "echt: TSPLIB berlin52 via https://raw.githubusercontent.com/rhgrant10/tsplib95/master/archives/problems/tsp/berlin52.tsp (52 steden, EUC_2D afgeronde afstanden)", "deviations": [], "warnings": ["Hypothese is niet volledig ondersteund onder deze opzet en budgetten.", "Beperking: slechts één TSP-instantie (berlin52) geëvalueerd; generaliseerbaarheid is beperkt."], "experiment": {"topic": "Simulated annealing, GA tuning, and ACO for TSP under equal compute budgets", "research_question": "Does systematic hyperparameter tuning of GA yield solution quality comparable to SA and ACO under equal compute budgets?", "instance": "berlin52", "seeds_test_runs": [0, 1, 2, 3, 4, "... (5 van 10 items weggelaten; mean=4.5, min=0, max=9)"], "seeds_tuning_runs": [100, 101, 102, 103], "compute_budget_main": {"time_budget_seconds": 8.0, "evaluation_cap": 10000000}, "compute_budget_tuning": {"time_budget_seconds": 16.0, "evaluation_cap": 20000000, "relative_to_experiment1": "2x"}, "double_budget_factor_for_convergence_check": 2.0}, "dataset_verification": {"source_url": "https://raw.githubusercontent.com/rhgrant10/tsplib95/master/archives/problems/tsp/berlin52.tsp", "available": true, "instance_name": "berlin52", "type": "TSP", "dimension": 52, "edge_weight_type": "EUC_2D", "coords_shape": [52, 2], "distance_matrix_shape": [52, 52], "distance_symmetric": true, "distance_diagonal_zero": true, "coordinates_head": [[565.0, 575.0], [25.0, 185.0], [345.0, 750.0], [945.0, 685.0], [845.0, 655.0]]}, "tuning": {"status": "done", "method": "random_search_fixed_budget", "n_configs": 12, "tuning_seed_count": 4, "tuning_time_budget_seconds": 16.0, "tuning_eval_cap": 20000000, "records": [{"config_id": 1, "config": {"pop_size": 80, "mutation_prob": 0.35, "inversion_prob": 0.25, "local_search_prob": 0.3, "elite_count": 4, "tournament_group": 6, "two_opt_tries": 3, "nn_init_count": 12}, "seed_distances": [7867.0, 7596.0, 7931.0, 8113.0], "mean_distance": 7876.75, "std_distance": 214.2217, "mean_runtime_seconds": 16.0004, "mean_evals": 224106.25}, {"config_id": 2, "config": {"pop_size": 120, "mutation_prob": 0.15, "inversion_prob": 0.15, "local_search_prob": 0.45, "elite_count": 4, "tournament_group": 6, "two_opt_tries": 2, "nn_init_count": 12}, "seed_distances": [7717.0, 7711.0, 8162.0, 8356.0], "mean_distance": 7986.5, "std_distance": 324.4796, "mean_runtime_seconds": 16.0009, "mean_evals": 216043.25}, {"config_id": 3, "config": {"pop_size": 100, "mutation_prob": 0.25, "inversion_prob": 0.35, "local_search_prob": 0.6, "elite_count": 6, "tournament_group": 8, "two_opt_tries": 5, "nn_init_count": 8}, "seed_distances": [8094.0, 7711.0, 8079.0, 7909.0], "mean_distance": 7948.25, "std_distance": 179.0407, "mean_runtime_seconds": 16.0004, "mean_evals": 133954.0}, {"config_id": 4, "config": {"pop_size": 120, "mutation_prob": 0.35, "inversion_prob": 0.15, "local_search_prob": 0.3, "elite_count": 2, "tournament_group": 8, "two_opt_tries": 5, "nn_init_count": 16}, "seed_distances": [7852.0, 7749.0, 7844.0, 7657.0], "mean_distance": 7775.5, "std_distance": 91.8132, "mean_runtime_seconds": 16.0006, "mean_evals": 185983.25}, {"config_id": 5, "config": {"pop_size": 80, "mutation_prob": 0.35, "inversion_prob": 0.25, "local_search_prob": 0.6, "elite_count": 2, "tournament_group": 6, "two_opt_tries": 3, "nn_init_count": 16}, "seed_distances": [7827.0, 8096.0, 7991.0, 7542.0], "mean_distance": 7864.0, "std_distance": 241.5271, "mean_runtime_seconds": 16.0004, "mean_evals": 160026.5}, "... (7 van 12 items weggelaten)"], "selected_config": {"pop_size": 120, "mutation_prob": 0.35, "inversion_prob": 0.15, "local_search_prob": 0.3, "elite_count": 2, "tournament_group": 8, "two_opt_tries": 5, "nn_init_count": 16}, "default_config": {"pop_size": 80, "mutation_prob": 0.35, "inversion_prob": 0.25, "local_search_prob": 0.3, "elite_count": 4, "tournament_group": 6, "two_opt_tries": 3, "nn_init_count": 12}}, "results": {"per_seed_distances": [{"seed": 0, "GA_tuned": 7804.0, "SA": 7542.0, "ACO": 7658.0, "GA_default": 7998.0}, {"seed": 1, "GA_tuned": 8176.0, "SA": 7732.0, "ACO": 7802.0, "GA_default": 8061.0}, {"seed": 2, "GA_tuned": 7944.0, "SA": 7717.0, "ACO": 7543.0, "GA_default": 7657.0}, {"seed": 3, "GA_tuned": 7711.0, "SA": 7797.0, "ACO": 7768.0, "GA_default": 8213.0}, {"seed": 4, "GA_tuned": 8024.0, "SA": 8028.0, "ACO": 7656.0, "GA_default": 7991.0}, "... (5 van 10 items weggelaten)"], "summary": {"GA_tuned": {"mean_distance": 7895.1, "std_distance": 176.7235, "min_distance": 7657.0, "max_distance": 8176.0}, "SA": {"mean_distance": 7807.7, "std_distance": 191.7852, "min_distance": 7542.0, "max_distance": 8122.0}, "ACO": {"mean_distance": 7659.2, "std_distance": 84.3574, "min_distance": 7543.0, "max_distance": 7802.0}, "GA_default": {"mean_distance": 7889.8, "std_distance": 225.6757, "min_distance": 7542.0, "max_distance": 8213.0}}, "paired_t_tests_holm_bonferroni_primary": {"alpha": 0.05, "comparisons": [{"name": "GA_tuned_vs_SA", "p_value_raw": 0.3861, "p_value_holm": 0.3861, "t_stat": 0.9109, "mean_diff_GA_tuned_minus_other": 87.4, "direction": "GA_tuned_better_if_negative", "significant_after_holm": false}, {"name": "GA_tuned_vs_ACO", "p_value_raw": 0.0014, "p_value_holm": 0.0028, "t_stat": 4.5472, "mean_diff_GA_tuned_minus_other": 235.9, "direction": "GA_tuned_better_if_negative", "significant_after_holm": true}]}, "paired_t_test_tuned_vs_default_exploratory": {"name": "GA_tuned_vs_GA_default", "p_value": 0.958, "t_stat": 0.0541, "mean_diff_tuned_minus_default": 5.3, "direction": "tuned_better_if_negative"}, "relative_mean_gap_percent": {"GA_tuned_minus_SA_percent": 1.1194, "GA_tuned_minus_ACO_percent": 3.08}, "best_algorithm_by_mean_primary": "ACO", "hypothesis_conclusion": "partially_supported"}, "convergence_analysis": {"criterion": "Per algoritme: mean en mediaan verbetering van B naar 2B <= 1.0% en <=20% seeds boven drempel", "base_budget_seconds": 8.0, "double_budget_seconds": 16.0, "seeds_checked": [0, 1, 2, 3, 4, "... (5 van 10 items weggelaten; mean=4.5, min=0, max=9)"], "details": {"GA_tuned": {"improvements_percent_B_to_2B": [0.0, 0.0, 0.0, 1.4914, 0.0, "... (5 van 10 items weggelaten; mean=0.1491, min=0.0, max=1.4914)"], "mean_improvement_percent": 0.1491, "median_improvement_percent": 0.0, "fraction_seeds_above_threshold": 0.1, "passes_material_change_threshold": true}, "SA": {"improvements_percent_B_to_2B": [0.0, 0.0, 0.0, 0.0, 0.0, "... (5 van 10 items weggelaten; mean=0.0, min=0.0, max=0.0)"], "mean_improvement_percent": 0.0, "median_improvement_percent": 0.0, "fraction_seeds_above_threshold": 0.0, "passes_material_change_threshold": true}, "ACO": {"improvements_percent_B_to_2B": [0.0, 0.0, 0.0, 0.0, 0.0, "... (5 van 10 items weggelaten; mean=0.0, min=0.0, max=0.0)"], "mean_improvement_percent": 0.0, "median_improvement_percent": 0.0, "fraction_seeds_above_threshold": 0.0, "passes_material_change_threshold": true}}, "all_algorithms_pass": true}, "history_aggregates": {"time_grid_seconds": [0.0, 0.1, 0.2, 0.3, 0.4, "... (76 van 81 items weggelaten; mean=4.0, min=0.0, max=8.0)"], "mean_best_distance": {"GA_tuned": [8725.8, 8450.65, 8175.5, 8070.85, 7966.2, "... (76 van 81 items weggelaten; mean=7922.2883, min=7895.1, max=8725.8)"], "SA": [29464.4, 26657.3, 23850.2, 23636.05, 23421.9, "... (76 van 81 items weggelaten; mean=11489.108, min=7807.7, max=29464.4)"], "ACO": [29464.4, 19115.55, 8766.7, 8404.35, 8042.0, "... (76 van 81 items weggelaten; mean=8118.3407, min=7659.2, max=29464.4)"]}, "std_best_distance": {"GA_tuned": [370.7889, 318.2443, 272.4409, 224.1265, 198.389, "... (76 van 81 items weggelaten; mean=187.378, min=176.7235, max=370.7889)"], "SA": [1599.1897, 881.1563, 340.5025, 455.6238, 701.2337, "... (76 van 81 items weggelaten; mean=323.3115, min=161.6486, max=1599.1897)"], "ACO": [1599.1897, 772.0624, 174.7367, 148.0344, 219.466, "... (76 van 81 items weggelaten; mean=116.7815, min=76.326, max=1599.1897)"]}}, "training_convergence": {"not_applicable": {"reason": "Dit experiment gebruikt tijdgebudgetteerde metaheuristieken (GA/SA/ACO), geen epoch-gebaseerde modeltraining."}}, "sanity_checks": [{"name": "GA_tuned_better_than_nearest_neighbor_baseline", "passes": true, "algorithm_mean": 7895.1, "nearest_neighbor_baseline": 9375.5769}, {"name": "SA_better_than_nearest_neighbor_baseline", "passes": true, "algorithm_mean": 7807.7, "nearest_neighbor_baseline": 9375.5769}, {"name": "ACO_better_than_nearest_neighbor_baseline", "passes": true, "algorithm_mean": 7659.2, "nearest_neighbor_baseline": 9375.5769}, {"name": "GA_default_better_than_nearest_neighbor_baseline", "passes": true, "algorithm_mean": 7889.8, "nearest_neighbor_baseline": 9375.5769}, {"name": "GA_tuned_search_improves_over_initial_state", "passes": true, "mean_relative_improvement_percent": 9.417, "per_seed_relative_improvement_percent": [4.8989, 7.7617, 11.27, 6.0322, 9.4765, "... (5 van 10 items weggelaten; mean=9.417, min=4.8989, max=14.2779)"]}, "... (6 van 11 items weggelaten)"]}
```

## Stdout (laatste 3000 tekens)

```
/10): best=7991.00, runtime=8.000s (wall 8.003s), evals=116096, iterations=1451, hit_eval_cap=False
GA_default seed 5 (6/10): best=8103.00, runtime=8.000s (wall 8.004s), evals=115877, iterations=1448, hit_eval_cap=False
GA_default seed 6 (7/10): best=7944.00, runtime=8.000s (wall 8.003s), evals=116080, iterations=1450, hit_eval_cap=False
GA_default seed 7 (8/10): best=7657.00, runtime=8.001s (wall 8.004s), evals=115679, iterations=1445, hit_eval_cap=False
GA_default seed 8 (9/10): best=7732.00, runtime=8.000s (wall 8.004s), evals=116016, iterations=1450, hit_eval_cap=False
GA_default seed 9 (10/10): best=7542.00, runtime=8.000s (wall 8.004s), evals=116367, iterations=1454, hit_eval_cap=False
[5/10] Statistische analyse (paired t-tests + Holm-correctie)...
[6/10] Convergentie-budgetcheck B vs 2B voor GA_tuned/SA/ACO...
Convergentiecheck GA_tuned ...
  seed 0: best@B=7804.00, best@2B=7804.00, improvement=0.0000%
  seed 1: best@B=8176.00, best@2B=8176.00, improvement=0.0000%
  seed 2: best@B=7944.00, best@2B=7944.00, improvement=0.0000%
  seed 3: best@B=7711.00, best@2B=7596.00, improvement=1.4914%
  seed 4: best@B=8024.00, best@2B=8024.00, improvement=0.0000%
  seed 5: best@B=7749.00, best@2B=7749.00, improvement=0.0000%
  seed 6: best@B=7974.00, best@2B=7974.00, improvement=0.0000%
  seed 7: best@B=7799.00, best@2B=7799.00, improvement=0.0000%
  seed 8: best@B=7657.00, best@2B=7657.00, improvement=0.0000%
  seed 9: best@B=8113.00, best@2B=8113.00, improvement=0.0000%
Convergentiecheck SA ...
  seed 0: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
  seed 1: best@B=7775.00, best@2B=7775.00, improvement=0.0000%
  seed 2: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
  seed 3: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
  seed 4: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
  seed 5: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
  seed 6: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
  seed 7: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
  seed 8: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
  seed 9: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
Convergentiecheck ACO ...
  seed 0: best@B=7658.00, best@2B=7658.00, improvement=0.0000%
  seed 1: best@B=7802.00, best@2B=7802.00, improvement=0.0000%
  seed 2: best@B=7543.00, best@2B=7543.00, improvement=0.0000%
  seed 3: best@B=7768.00, best@2B=7768.00, improvement=0.0000%
  seed 4: best@B=7656.00, best@2B=7656.00, improvement=0.0000%
  seed 5: best@B=7570.00, best@2B=7570.00, improvement=0.0000%
  seed 6: best@B=7706.00, best@2B=7706.00, improvement=0.0000%
  seed 7: best@B=7663.00, best@2B=7663.00, improvement=0.0000%
  seed 8: best@B=7569.00, best@2B=7569.00, improvement=0.0000%
  seed 9: best@B=7657.00, best@2B=7657.00, improvement=0.0000%
[7/10] Geaggregeerde convergentiecurves hoofdbenchmark...
[8/10] Sanity checks...
[9/10] Plot maken (/app/plot.png)...
[10/10] Resultaten bundelen...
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
# Config (aligned with reference experiment 1 where applicable)
# ============================================================
TIME_BUDGET_SECONDS = 8.0
DOUBLE_BUDGET_FACTOR = 2.0
EVAL_BUDGET_PER_RUN = 10_000_000
SEEDS = list(range(10))
ALPHA = 0.05
CONVERGENCE_MATERIAL_THRESHOLD_PCT = 1.0
TSPLIB_URL = "https://raw.githubusercontent.com/rhgrant10/tsplib95/master/archives/problems/tsp/berlin52.tsp"

# GA tuning setup (systematic random search under 2x compute budget)
TUNING_TIME_BUDGET_SECONDS = TIME_BUDGET_SECONDS * 2.0
TUNING_EVAL_BUDGET = int(EVAL_BUDGET_PER_RUN * 2.0)
TUNING_SEEDS = [100, 101, 102, 103]
N_TUNING_CONFIGS_TOTAL = 12  # includes default config + 11 sampled configs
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


def two_opt_once(route, D, rng, tries=3):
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


def run_sa(seed, D, total_time, eval_cap, temp_start=10000.0, temp_end=1e-3):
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
    nn_init_count=12
):
    rng = np.random.default_rng(seed)
    n = D.shape[0]

    population = []
    nn_count = int(min(nn_init_count, pop_size, n))
    for s in rng.choice(n, size=nn_count, replace=False):
        route = nearest_neighbor_route(int(s), D)
        if rng.random() < 0.5:
            i, j = sorted(rng.integers(0, n, 2))
            if i != j:
                route[i:j + 1] = route[i:j + 1][::-1]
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
            k = int(min(pop_size, max(4, tournament_group * 2)))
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


def run_aco(seed, D, total_time, eval_cap, ants=30, alpha=1.0, beta=4.5, rho=0.45, q=120.0):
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
            top_k = max(1, len(lengths) // 5)
            top_idx = np.argsort(lengths)[:top_k]
            for idx in top_idx:
                tour = tours[idx]
                length = lengths[idx]
                dep = q / length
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
    space = {
        "pop_size": [60, 80, 100, 120],
        "mutation_prob": [0.15, 0.25, 0.35, 0.45],
        "inversion_prob": [0.15, 0.25, 0.35],
        "local_search_prob": [0.15, 0.30, 0.45, 0.60],
        "elite_count": [2, 4, 6],
        "tournament_group": [4, 6, 8],
        "two_opt_tries": [2, 3, 5],
        "nn_init_count": [8, 12, 16]
    }
    cfg = {}
    for k, vals in space.items():
        chosen = rng.choice(vals)
        cfg[k] = chosen.item() if hasattr(chosen, 'item') else chosen
    if cfg["elite_count"] >= cfg["pop_size"]:
        cfg["elite_count"] = max(1, cfg["pop_size"] // 10)
    return cfg


try:
    print("[1/10] TSPLIB berlin52 dataset verificatie...")
    dataset_source = "real_tsplib"
    used_fallback = False
    tsp_text = None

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
        "seeds_test_runs": SEEDS,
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
        "double_budget_factor_for_convergence_check": DOUBLE_BUDGET_FACTOR
    }
    write_output()

    print("[2/10] Nearest-neighbor baseline berekenen...")
    nn_lengths = []
    for s in range(n_cities):
        nn_route = nearest_neighbor_route(s, D)
        nn_lengths.append(tour_length(nn_route, D))
    nn_baseline = float(np.mean(nn_lengths))
    print(f"NN-baseline mean route length: {nn_baseline:.2f}")

    print("[3/10] GA hyperparametertuning (systematische random search, fixed budget per config)...")
    default_ga_config = {
        "pop_size": 80,
        "mutation_prob": 0.35,
        "inversion_prob": 0.25,
        "local_search_prob": 0.30,
        "elite_count": 4,
        "tournament_group": 6,
        "two_opt_tries": 3,
        "nn_init_count": 12
    }

    rng_tune = np.random.default_rng(TUNING_RANDOM_SEED)
    tuning_configs = [default_ga_config]
    seen = {tuple(sorted(default_ga_config.items()))}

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
            "mean_evals": float(np.mean(evals)),
        }
        tuning_records.append(rec)

        output["tuning"] = {
            "status": "in_progress",
            "completed_configs": cidx,
            "total_configs": len(tuning_configs),
            "records_partial": tuning_records
        }
        write_output()

    # Select best config by mean distance, then std as tie-breaker
    tuning_records_sorted = sorted(tuning_records, key=lambda r: (r["mean_distance"], r["std_distance"]))
    best_tuned = tuning_records_sorted[0]["config"]

    output["tuning"] = {
        "status": "done",
        "method": "random_search_fixed_budget",
        "n_configs": len(tuning_configs),
        "tuning_seed_count": len(TUNING_SEEDS),
        "tuning_time_budget_seconds": TUNING_TIME_BUDGET_SECONDS,
        "tuning_eval_cap": TUNING_EVAL_BUDGET,
        "records": tuning_records,
        "selected_config": best_tuned,
        "default_config": default_ga_config
    }
    write_output()
    print("Beste GA-config uit tuning:", best_tuned)

    print("[4/10] Hoofdbenchmark op 10 gedeelde seeds (GA tuned, SA, ACO + GA default referentie)...")
    algorithms_main = {
        "GA_tuned": lambda seed: run_ga(seed, D, TIME_BUDGET_SECONDS, EVAL_BUDGET_PER_RUN, **best_tuned),
        "SA": lambda seed: run_sa(seed, D, TIME_BUDGET_SECONDS, EVAL_BUDGET_PER_RUN),
        "ACO": lambda seed: run_aco(seed, D, TIME_BUDGET_SECONDS, EVAL_BUDGET_PER_RUN),
    }
    # extra reference for improvement due tuning
    algorithms_extra = {
        "GA_default": lambda seed: run_ga(seed, D, TIME_BUDGET_SECONDS, EVAL_BUDGET_PER_RUN, **default_ga_config)
    }

    detailed_runs = {alg: [] for alg in list(algorithms_main.keys()) + list(algorithms_extra.keys())}

    for alg_name, fn in {**algorithms_main, **algorithms_extra}.items():
        print(f"--- Start algoritme: {alg_name} ---")
        for idx, seed in enumerate(SEEDS, start=1):
            t_seed_start = time.perf_counter()
            result = fn(seed)
            detailed_runs[alg_name].append({"seed": seed, **result})
            elapsed_seed = time.perf_counter() - t_seed_start
            print(
                f"{alg_name} seed {seed} ({idx}/{len(SEEDS)}): best={result['best_distance']:.2f}, "
                f"runtime={result['runtime_seconds']:.3f}s (wall {elapsed_seed:.3f}s), "
                f"evals={result['evals']}, iterations={result['iterations']}, hit_eval_cap={result['hit_eval_cap']}"
            )

            output["results"]["partial_best_distances"] = {
                a: [r["best_distance"] for r in detailed_runs[a]] for a in detailed_runs
            }
            write_output()

    print("[5/10] Statistische analyse (paired t-tests + Holm-correctie)...")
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
    for i, seed in enumerate(SEEDS):
        per_seed_records.append({
            "seed": int(seed),
            "GA_tuned": float(per_alg_distances["GA_tuned"][i]),
            "SA": float(per_alg_distances["SA"][i]),
            "ACO": float(per_alg_distances["ACO"][i]),
            "GA_default": float(per_alg_distances["GA_default"][i])
        })
    per_seed_df = pd.DataFrame(per_seed_records)

    print("[6/10] Convergentie-budgetcheck B vs 2B voor GA_tuned/SA/ACO...")
    convergence_detail = {}
    for alg_name, fn in algorithms_main.items():
        improvements = []
        print(f"Convergentiecheck {alg_name} ...")
        for seed in SEEDS:
            ext = fn(seed) if DOUBLE_BUDGET_FACTOR == 1.0 else None
            if ext is None:
                # run with doubled budget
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

    print("[7/10] Geaggregeerde convergentiecurves hoofdbenchmark...")
    grid = np.linspace(0.0, TIME_BUDGET_SECONDS, 81)
    mean_curves, std_curves = {}, {}
    for alg in algorithms_main:
        curves = [interp_history_to_grid(r["history_times"], r["history_best"], grid) for r in detailed_runs[alg]]
        curves = np.array(curves)
        mean_curves[alg] = np.nanmean(curves, axis=0)
        std_curves[alg] = np.nanstd(curves, axis=0, ddof=1)

    print("[8/10] Sanity checks...")
    sanity_checks = []

    # Better than nearest-neighbor baseline
    for alg in ["GA_tuned", "SA", "ACO", "GA_default"]:
        mean_alg = float(np.mean(per_alg_distances[alg]))
        sanity_checks.append({
            "name": f"{alg}_better_than_nearest_neighbor_baseline",
            "passes": bool(mean_alg < nn_baseline),
            "algorithm_mean": mean_alg,
            "nearest_neighbor_baseline": nn_baseline
        })

    # Search improves from initial solution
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

    # Equal compute budget check on primary algorithms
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
    sanity_checks.append({"name": "equal_compute_budget_enforced_primary_algorithms", "passes": bool(fairness_ok), "details": fairness_details})

    sanity_checks.append({
        "name": "convergence_B_to_2B_material_change_check",
        "passes": bool(convergence_pass),
        "threshold_percent": CONVERGENCE_MATERIAL_THRESHOLD_PCT,
        "details": convergence_detail
    })

    # Tuning should not degrade badly vs default on average
    tuning_gain = float(summary["GA_default"]["mean_distance"] - summary["GA_tuned"]["mean_distance"])
    sanity_checks.append({
        "name": "ga_tuning_non_degradation_vs_default",
        "passes": bool(tuning_gain >= 0.0),
        "mean_distance_default_minus_tuned": tuning_gain
    })

    print("[9/10] Plot maken (/app/plot.png)...")
    try:
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))

        # Convergence curves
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

        # Final quality distributions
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

        # Tuning configs performance
        cfg_ids = [r["config_id"] for r in tuning_records]
        cfg_means = [r["mean_distance"] for r in tuning_records]
        cfg_stds = [r["std_distance"] for r in tuning_records]
        axes[1, 0].errorbar(cfg_ids, cfg_means, yerr=cfg_stds, fmt='o-', capsize=3)
        axes[1, 0].set_title('GA tuning: configscore (mean ± sd over tuning seeds)')
        axes[1, 0].set_xlabel('Config ID')
        axes[1, 0].set_ylabel('Tourlengte')
        axes[1, 0].grid(True, alpha=0.3)

        # B->2B improvements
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

    print("[10/10] Resultaten bundelen...")
    best_alg = min({k: v for k, v in summary.items() if k in ["GA_tuned", "SA", "ACO"]}.items(), key=lambda kv: kv[1]["mean_distance"])[0]

    ga_better_than_sa = summary["GA_tuned"]["mean_distance"] < summary["SA"]["mean_distance"]
    ga_better_than_aco = summary["GA_tuned"]["mean_distance"] < summary["ACO"]["mean_distance"]
    ga_sig_vs_sa = comparisons_primary[0]["significant_after_holm"]
    ga_sig_vs_aco = comparisons_primary[1]["significant_after_holm"]

    # For this experiment question, "comparable" is interpreted as non-inferior practical level + lack of significant disadvantage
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
        "seeds_checked": SEEDS,
        "details": convergence_detail,
        "all_algorithms_pass": bool(convergence_pass)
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
        output["warnings"].append("Convergentiecriterium (B->2B) faalt voor minstens één algoritme; interpretatie met voorzichtigheid.")
    if dataset_source == "synthetic_fallback":
        output["warnings"].append("Fallback naar synthetische data gebruikt; externe validiteit t.o.v. echte TSPLIB-instantie is beperkt.")
    output["warnings"].append("Beperking: slechts één TSP-instantie (berlin52) geëvalueerd; generaliseerbaarheid is beperkt.")

    write_output()
    print("Klaar. output.json en plot.png zijn geschreven.")

except Exception as e:
    print("FATALE FOUT:", repr(e))
    print(traceback.format_exc())
    output["warnings"].append(f"Fatale fout: {repr(e)}")
    output["warnings"].append(traceback.format_exc())
    if output.get("dataset_used", "") == "":
        output["dataset_used"] = "onbekend door fout vóór datasetselectie"
    write_output()

```
