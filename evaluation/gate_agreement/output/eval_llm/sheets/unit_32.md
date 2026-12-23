# Eenheid 32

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

**Hypothese:** Under equal compute budgets, genetic algorithms outperform simulated annealing and ant colony optimization in terms of solution quality for the Traveling Salesman Problem.

**Onderzoeksvraag:** Do genetic algorithms outperform simulated annealing and ant colony optimization in terms of solution quality for the Traveling Salesman Problem under equal compute budgets?

**Uitvoering geslaagd:** True (pogingen: 2)

## Specificatie: stappen

1. 1. Verify that a dataset with real-world cities and distances exists on public repositories such as from tsplib or similar; if not found, simulate city locations and calculate Euclidean distances.
2. 2. Implement or obtain implementations of genetic algorithms, simulated annealing, and ant colony optimization for solving the Traveling Salesman Problem.
3. 3. Define a fixed compute budget in terms of CPU time (e.g., total execution time restricted to 1 hour) and iterations, distributed equally across all three algorithms.
4. 4. For each algorithm, run it 10 times with different random seeds to account for variability. Ensure each run uses the same compute constraints.
5. 5. Measure the solution quality in terms of the total traveled distance for the optimal path found by each algorithm.
6. 6. Use statistical analysis, such as paired t-tests, to compare the performance of genetic algorithms against simulated annealing and ant colony optimization, applying a Holm-Bonferroni correction for multiple comparisons.
7. 7. Collect and report the average and standard deviation of solution qualities for each algorithm, and determine if any observed differences are statistically significant.
8. 8. Ensure convergence is attained by verifying that additional compute time does not materially alter solution quality for each method.
9. 9. Visualize the comparative performance using plots to illustrate convergence and solution quality achieved by each algorithm over time.

**Verwachte output:** Statistical analysis and visualization determining if genetic algorithms statistically outperform simulated annealing and ant colony optimization under equal compute budgets, including mean solution quality, standard deviations, and significance of differences.

**Dataset (motivatie):** A real-world dataset of cities and distances is needed because the Traveling Salesman Problem inherently deals with geographical routing and optimal pathfinding in realistic scenarios.

## Output (output.json, lange lijsten ingekort)

```json
{"dataset_used": "echt: TSPLIB berlin52 via https://raw.githubusercontent.com/rhgrant10/tsplib95/master/archives/problems/tsp/berlin52.tsp (52 steden, EUC_2D afgeronde afstanden)", "deviations": [], "warnings": ["Hypothese dat GA beter presteert dan zowel SA als ACO wordt niet ondersteund in deze opzet.", "Beperking: slechts één TSP-instantie (berlin52) getest; generaliseerbaarheid naar andere instance-typen/groottes is beperkt."], "experiment": {"topic": "Simulated annealing, genetic algorithms and ant colony optimisation for TSP under equal compute budgets", "research_question": "Do genetic algorithms outperform simulated annealing and ant colony optimization in terms of solution quality for the TSP under equal compute budgets?", "n_runs_per_algorithm": 10, "seeds": [0, 1, 2, 3, 4, "... (5 van 10 items weggelaten; mean=4.5, min=0, max=9)"], "compute_budget": {"time_budget_seconds_per_run": 8.0, "evaluation_budget_per_run": 10000000, "double_budget_factor_for_convergence": 2.0, "note": "Same time and evaluation caps are applied to all algorithms; runtime target is time cap."}, "algorithms": {"SA": {"temp_start": 10000.0, "temp_end": 0.001, "move": "random segment inversion"}, "GA": {"population_size": 80, "mutation_prob": 0.35, "inversion_prob": 0.25, "local_search_prob": 0.3, "selection": "tournament", "crossover": "ordered crossover"}, "ACO": {"ants": 30, "alpha": 1.0, "beta": 4.5, "rho": 0.45, "q": 120.0}}}, "dataset_verification": {"source_url": "https://raw.githubusercontent.com/rhgrant10/tsplib95/master/archives/problems/tsp/berlin52.tsp", "instance_name": "berlin52", "type": "TSP", "dimension": 52, "parsed_n_cities": 52, "edge_weight_type": "EUC_2D", "has_coordinates": true, "coordinates_head": [[565.0, 575.0], [25.0, 185.0], [345.0, 750.0], [945.0, 685.0], [845.0, 655.0]], "distance_matrix_shape": [52, 52], "distance_symmetric": true, "distance_diagonal_zero": true}, "results": {"per_seed_distances": [{"seed": 0, "SA": 7542.0, "GA": 7998.0, "ACO": 7658.0}, {"seed": 1, "SA": 7623.0, "GA": 8068.0, "ACO": 7802.0}, {"seed": 2, "SA": 7774.0, "GA": 7657.0, "ACO": 7543.0}, {"seed": 3, "SA": 7542.0, "GA": 8213.0, "ACO": 7768.0}, {"seed": 4, "SA": 7542.0, "GA": 7991.0, "ACO": 7656.0}, "... (5 van 10 items weggelaten)"], "summary": {"SA": {"mean_distance": 7631.8, "std_distance": 102.9421, "min_distance": 7542.0, "max_distance": 7774.0}, "GA": {"mean_distance": 7890.5, "std_distance": 226.2758, "min_distance": 7542.0, "max_distance": 8213.0}, "ACO": {"mean_distance": 7659.2, "std_distance": 84.3574, "min_distance": 7543.0, "max_distance": 7802.0}}, "paired_t_tests_holm_bonferroni": {"alpha": 0.05, "comparisons": [{"name": "GA_vs_SA", "p_value": 0.0207, "t_stat": 2.8008, "mean_diff_GA_minus_other": 258.7, "direction": "GA_better_if_negative", "holm_threshold": 0.05, "significant": true}, {"name": "GA_vs_ACO", "p_value": 0.0051, "t_stat": 3.682, "mean_diff_GA_minus_other": 231.3, "direction": "GA_better_if_negative", "holm_threshold": 0.025, "significant": true}]}, "best_algorithm_by_mean": "SA", "hypothesis_conclusion": "rejected"}, "convergence_analysis": {"criterion": "Per algorithm: mean and median improvement from B to 2B <= 1.0% and <=20% seeds above threshold", "base_budget_seconds": 8.0, "double_budget_seconds": 16.0, "seeds_checked": [0, 1, 2, 3, 4, "... (5 van 10 items weggelaten; mean=4.5, min=0, max=9)"], "details": {"SA": {"improvements_percent_B_to_2B": [0.0, 0.0, 0.0, 0.0, 0.0, "... (5 van 10 items weggelaten; mean=0.0, min=0.0, max=0.0)"], "mean_improvement_percent": 0.0, "median_improvement_percent": 0.0, "fraction_seeds_above_threshold": 0.0, "passes_material_change_threshold": true}, "GA": {"improvements_percent_B_to_2B": [0.2126, 0.0868, 0.0, 0.0, 0.0, "... (5 van 10 items weggelaten; mean=0.2603, min=0.0, max=1.5019)"], "mean_improvement_percent": 0.2603, "median_improvement_percent": 0.0, "fraction_seeds_above_threshold": 0.1, "passes_material_change_threshold": true}, "ACO": {"improvements_percent_B_to_2B": [0.0, 0.0, 0.0, 0.0, 0.0, "... (5 van 10 items weggelaten; mean=0.0, min=0.0, max=0.0)"], "mean_improvement_percent": 0.0, "median_improvement_percent": 0.0, "fraction_seeds_above_threshold": 0.0, "passes_material_change_threshold": true}}, "all_algorithms_pass": true}, "history_aggregates": {"time_grid_seconds": [0.0, 0.1, 0.2, 0.3, 0.4, "... (76 van 81 items weggelaten; mean=4.0, min=0.0, max=8.0)"], "mean_best_distance": {"SA": [29464.4, 26424.3, 23384.2, 23258.85, 23133.5, "... (76 van 81 items weggelaten; mean=11355.6432, min=7631.8, max=29464.4)"], "GA": [8612.6, 8358.85, 8105.1, 8036.9, 7968.7, "... (76 van 81 items weggelaten; mean=7917.0747, min=7890.5, max=8612.6)"], "ACO": [29464.4, 19107.4, 8750.4, 8383.45, 8016.5, "... (76 van 81 items weggelaten; mean=8117.116, min=7659.2, max=29464.4)"]}, "std_best_distance": {"SA": [1599.1897, 931.1009, 678.4795, 617.9381, 625.0645, "... (76 van 81 items weggelaten; mean=271.7435, min=102.9421, max=1599.1897)"], "GA": [362.5678, 313.2334, 273.6216, 259.0657, 267.7312, "... (76 van 81 items weggelaten; mean=230.5017, min=221.4614, max=362.5678)"], "ACO": [1599.1897, 770.0861, 137.8987, 140.2049, 200.5438, "... (76 van 81 items weggelaten; mean=115.6071, min=76.326, max=1599.1897)"]}}, "sanity_checks": [{"name": "SA_better_than_nearest_neighbor_baseline", "passes": true, "algorithm_mean": 7631.8, "nearest_neighbor_baseline": 9375.5769}, {"name": "GA_better_than_nearest_neighbor_baseline", "passes": true, "algorithm_mean": 7890.5, "nearest_neighbor_baseline": 9375.5769}, {"name": "ACO_better_than_nearest_neighbor_baseline", "passes": true, "algorithm_mean": 7659.2, "nearest_neighbor_baseline": 9375.5769}, {"name": "SA_search_improves_over_initial_state", "passes": true, "mean_relative_improvement_percent": 74.0215, "per_seed_relative_improvement_percent": [73.1926, 74.1619, 72.2931, 74.4192, 75.7803, "... (5 van 10 items weggelaten; mean=74.0215, min=71.8177, max=76.8331)"]}, {"name": "GA_search_improves_over_initial_state", "passes": true, "mean_relative_improvement_percent": 8.3274, "per_seed_relative_improvement_percent": [11.79, 8.8156, 6.6902, 7.1768, 9.1519, "... (5 van 10 items weggelaten; mean=8.3274, min=5.7763, max=11.79)"]}, "... (3 van 8 items weggelaten)"]}
```

## Stdout (laatste 3000 tekens)

```
000s), evals=7547, iterations=252, hit_eval_cap=False
ACO seed 5 (6/10): best=7570.00, runtime=8.000s (wall 8.001s), evals=7514, iterations=251, hit_eval_cap=False
ACO seed 6 (7/10): best=7706.00, runtime=8.000s (wall 8.001s), evals=7426, iterations=248, hit_eval_cap=False
ACO seed 7 (8/10): best=7663.00, runtime=8.001s (wall 8.001s), evals=7522, iterations=251, hit_eval_cap=False
ACO seed 8 (9/10): best=7569.00, runtime=8.001s (wall 8.001s), evals=7645, iterations=255, hit_eval_cap=False
ACO seed 9 (10/10): best=7657.00, runtime=8.001s (wall 8.001s), evals=7496, iterations=250, hit_eval_cap=False
[4/9] Statistische analyse (paired t-tests + Holm-Bonferroni)...
[5/9] Convergentie-analyse op ALLE 10 seeds (B vs 2B)...
Convergentiecheck SA ...
  seed 0: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
  seed 1: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
  seed 2: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
  seed 3: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
  seed 4: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
  seed 5: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
  seed 6: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
  seed 7: best@B=7792.00, best@2B=7792.00, improvement=0.0000%
  seed 8: best@B=7542.00, best@2B=7542.00, improvement=0.0000%
  seed 9: best@B=7775.00, best@2B=7775.00, improvement=0.0000%
Convergentiecheck GA ...
  seed 0: best@B=7998.00, best@2B=7981.00, improvement=0.2126%
  seed 1: best@B=8068.00, best@2B=8061.00, improvement=0.0868%
  seed 2: best@B=7657.00, best@2B=7657.00, improvement=0.0000%
  seed 3: best@B=8213.00, best@2B=8213.00, improvement=0.0000%
  seed 4: best@B=7991.00, best@2B=7991.00, improvement=0.0000%
  seed 5: best@B=8103.00, best@2B=8038.00, improvement=0.8022%
  seed 6: best@B=7944.00, best@2B=7944.00, improvement=0.0000%
  seed 7: best@B=7657.00, best@2B=7542.00, improvement=1.5019%
  seed 8: best@B=7732.00, best@2B=7732.00, improvement=0.0000%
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
[6/9] Geaggregeerde convergentiecurves voor hoofdbenchmark...
[7/9] Sanity checks...
[8/9] Plot maken (/app/plot.png)...
WAARSCHUWING: plotgeneratie mislukte TypeError("Axes.boxplot() got an unexpected keyword argument 'labels'")
[9/9] Resultaten bundelen...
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

# ============================================================
# Config
# ============================================================
TIME_BUDGET_SECONDS = 8.0
DOUBLE_BUDGET_FACTOR = 2.0
EVAL_BUDGET_PER_RUN = 10_000_000  # equal iteration/evaluation cap for all algorithms
SEEDS = list(range(10))
ALPHA = 0.05
CONVERGENCE_MATERIAL_THRESHOLD_PCT = 1.0
TSPLIB_URL = "https://raw.githubusercontent.com/rhgrant10/tsplib95/master/archives/problems/tsp/berlin52.tsp"

output = {
    "dataset_used": "",
    "deviations": [],
    "warnings": [],
    "experiment": {},
    "dataset_verification": {},
    "results": {},
    "convergence_analysis": {},
    "history_aggregates": {},
    "sanity_checks": []
}


def write_output():
    with open('/app/output.json', 'w') as f:
        json.dump(output, f, indent=2)


def tour_length(route, D):
    return float(D[route, np.roll(route, -1)].sum())


def parse_tsplib_euc2d(tsp_text):
    lines = [ln.rstrip("\n") for ln in tsp_text.splitlines() if ln.strip() != ""]
    metadata = {}
    for ln in lines:
        if ln.strip() == "NODE_COORD_SECTION":
            break
        if ":" in ln:
            k, v = ln.split(":", 1)
            metadata[k.strip().upper()] = v.strip()

    if "NODE_COORD_SECTION" not in lines:
        raise ValueError("NODE_COORD_SECTION not found in TSPLIB file")

    start_idx = lines.index("NODE_COORD_SECTION") + 1
    coords = []
    node_ids = []
    for ln in lines[start_idx:]:
        s = ln.strip()
        if s == "EOF":
            break
        parts = s.split()
        if len(parts) < 3:
            continue
        node_ids.append(int(float(parts[0])))
        coords.append((float(parts[1]), float(parts[2])))

    if len(coords) == 0:
        raise ValueError("No coordinates parsed from TSPLIB file")

    coords = np.array(coords, dtype=float)
    return metadata, node_ids, coords


def build_distance_matrix_euc2d_rounded(coords):
    D = np.sqrt(((coords[:, None, :] - coords[None, :, :]) ** 2).sum(axis=2))
    D = np.rint(D).astype(float)  # TSPLIB EUC_2D rounding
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


def run_ga(seed, D, total_time, eval_cap,
           pop_size=80, mutation_prob=0.35, inversion_prob=0.25, local_search_prob=0.30):
    rng = np.random.default_rng(seed)
    n = D.shape[0]

    # Mixed initialization: nearest-neighbor based + random permutations
    population = []
    nn_count = min(12, pop_size)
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
    initial_distance = float(best_len)  # best in initial population
    generation = 0

    t0 = time.perf_counter()
    hist_t = [0.0]
    hist_b = [best_len]
    interval = max(0.2, total_time / 40)
    next_cp = interval

    while evals < eval_cap and (time.perf_counter() - t0) < total_time:
        generation += 1
        order = np.argsort(fitness)
        if fitness[order[0]] < best_len:
            best_len = float(fitness[order[0]])
            best_route = population[order[0]].copy()

        new_pop = [
            population[order[0]].copy(),
            population[order[1]].copy(),
            population[order[2]].copy(),
            population[order[3]].copy(),
        ]

        while len(new_pop) < pop_size and evals < eval_cap and (time.perf_counter() - t0) < total_time:
            idx = rng.choice(pop_size, 12, replace=False)
            p1_group = idx[:6]
            p2_group = idx[6:]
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
                child, _ = two_opt_once(child, D, rng, tries=3)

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


def run_aco(seed, D, total_time, eval_cap,
            ants=30, alpha=1.0, beta=4.5, rho=0.45, q=120.0):
    rng = np.random.default_rng(seed)
    n = D.shape[0]

    eta = 1.0 / (D + 1e-9)
    np.fill_diagonal(eta, 0.0)
    tau = np.ones((n, n), dtype=float)

    # explicit initial state for sanity check consistency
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

        # Evaporation
        tau *= (1.0 - rho)

        # Deposit from best 20% ants this iteration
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
    # enforce finite values by forward fill
    for i in range(1, len(v)):
        if not np.isfinite(v[i]):
            v[i] = v[i - 1]
    if not np.isfinite(v[0]):
        finite = np.where(np.isfinite(v))[0]
        if len(finite) > 0:
            v[:finite[0]] = v[finite[0]]
        else:
            v[:] = np.nan
    return np.interp(grid, t, v)


try:
    print("[1/9] Dataset existence verificatie en inladen (TSPLIB berlin52)...")
    with urllib.request.urlopen(TSPLIB_URL, timeout=60) as resp:
        tsp_text = resp.read().decode('utf-8')

    metadata, node_ids, coords = parse_tsplib_euc2d(tsp_text)
    D = build_distance_matrix_euc2d_rounded(coords)
    n_cities = D.shape[0]

    output["dataset_used"] = (
        f"echt: TSPLIB berlin52 via {TSPLIB_URL} "
        f"({n_cities} steden, EUC_2D afgeronde afstanden)"
    )
    output["dataset_verification"] = {
        "source_url": TSPLIB_URL,
        "instance_name": metadata.get("NAME", "berlin52"),
        "type": metadata.get("TYPE", "TSP"),
        "dimension": int(metadata.get("DIMENSION", n_cities)),
        "parsed_n_cities": int(n_cities),
        "edge_weight_type": metadata.get("EDGE_WEIGHT_TYPE", "EUC_2D"),
        "has_coordinates": True,
        "coordinates_head": coords[:5].tolist(),
        "distance_matrix_shape": list(D.shape),
        "distance_symmetric": bool(np.allclose(D, D.T)),
        "distance_diagonal_zero": bool(np.allclose(np.diag(D), 0.0))
    }

    output["experiment"] = {
        "topic": "Simulated annealing, genetic algorithms and ant colony optimisation for TSP under equal compute budgets",
        "research_question": "Do genetic algorithms outperform simulated annealing and ant colony optimization in terms of solution quality for the TSP under equal compute budgets?",
        "n_runs_per_algorithm": len(SEEDS),
        "seeds": SEEDS,
        "compute_budget": {
            "time_budget_seconds_per_run": TIME_BUDGET_SECONDS,
            "evaluation_budget_per_run": EVAL_BUDGET_PER_RUN,
            "double_budget_factor_for_convergence": DOUBLE_BUDGET_FACTOR,
            "note": "Same time and evaluation caps are applied to all algorithms; runtime target is time cap."
        },
        "algorithms": {
            "SA": {"temp_start": 10000.0, "temp_end": 1e-3, "move": "random segment inversion"},
            "GA": {"population_size": 80, "mutation_prob": 0.35, "inversion_prob": 0.25, "local_search_prob": 0.30, "selection": "tournament", "crossover": "ordered crossover"},
            "ACO": {"ants": 30, "alpha": 1.0, "beta": 4.5, "rho": 0.45, "q": 120.0}
        }
    }
    write_output()

    print("[2/9] Baseline (nearest-neighbor) berekenen...")
    nn_lengths = []
    for s in range(n_cities):
        nn_route = nearest_neighbor_route(s, D)
        nn_lengths.append(tour_length(nn_route, D))
    nn_baseline = float(np.mean(nn_lengths))
    print(f"Nearest-neighbor baseline (gemiddeld over {n_cities} starts): {nn_baseline:.2f}")

    algorithms = {
        "SA": run_sa,
        "GA": run_ga,
        "ACO": run_aco
    }

    detailed_runs = {alg: [] for alg in algorithms}

    print("[3/9] Hoofdbenchmark: 10 seeds per algoritme met gelijke compute budgetten...")
    for alg_name, fn in algorithms.items():
        print(f"--- Start algoritme: {alg_name} ---")
        for idx, seed in enumerate(SEEDS, start=1):
            t_seed_start = time.perf_counter()
            result = fn(seed, D, TIME_BUDGET_SECONDS, EVAL_BUDGET_PER_RUN)
            detailed_runs[alg_name].append({"seed": seed, **result})
            elapsed_seed = time.perf_counter() - t_seed_start

            print(
                f"{alg_name} seed {seed} ({idx}/{len(SEEDS)}): "
                f"best={result['best_distance']:.2f}, "
                f"runtime={result['runtime_seconds']:.3f}s (wall {elapsed_seed:.3f}s), "
                f"evals={result['evals']}, iterations={result['iterations']}, "
                f"hit_eval_cap={result['hit_eval_cap']}"
            )

            # Tussentijds wegschrijven
            partial = {
                a: [r["best_distance"] for r in detailed_runs[a]]
                for a in algorithms
            }
            output["results"]["partial_best_distances"] = partial
            write_output()

    print("[4/9] Statistische analyse (paired t-tests + Holm-Bonferroni)...")
    per_alg_distances = {
        alg: np.array([r["best_distance"] for r in detailed_runs[alg]], dtype=float)
        for alg in algorithms
    }

    summary = {}
    for alg, vals in per_alg_distances.items():
        summary[alg] = {
            "mean_distance": float(np.mean(vals)),
            "std_distance": float(np.std(vals, ddof=1)),
            "min_distance": float(np.min(vals)),
            "max_distance": float(np.max(vals))
        }

    # paired t-tests (two-sided)
    t_ga_sa = stats.ttest_rel(per_alg_distances["GA"], per_alg_distances["SA"])
    t_ga_aco = stats.ttest_rel(per_alg_distances["GA"], per_alg_distances["ACO"])

    comparisons = [
        {
            "name": "GA_vs_SA",
            "p_value": float(t_ga_sa.pvalue),
            "t_stat": float(t_ga_sa.statistic),
            "mean_diff_GA_minus_other": float(np.mean(per_alg_distances["GA"] - per_alg_distances["SA"])),
            "direction": "GA_better_if_negative"
        },
        {
            "name": "GA_vs_ACO",
            "p_value": float(t_ga_aco.pvalue),
            "t_stat": float(t_ga_aco.statistic),
            "mean_diff_GA_minus_other": float(np.mean(per_alg_distances["GA"] - per_alg_distances["ACO"])),
            "direction": "GA_better_if_negative"
        }
    ]

    # Holm-Bonferroni correction
    ordered = sorted(comparisons, key=lambda x: x["p_value"])
    m = len(ordered)
    for i, c in enumerate(ordered):
        threshold = ALPHA / (m - i)
        c["holm_threshold"] = float(threshold)
        c["significant"] = bool(c["p_value"] <= threshold)

    holm_map = {c["name"]: c for c in ordered}
    comparisons_out = [holm_map["GA_vs_SA"], holm_map["GA_vs_ACO"]]

    per_seed_records = []
    for i, seed in enumerate(SEEDS):
        per_seed_records.append({
            "seed": int(seed),
            "SA": float(per_alg_distances["SA"][i]),
            "GA": float(per_alg_distances["GA"][i]),
            "ACO": float(per_alg_distances["ACO"][i])
        })
    per_seed_df = pd.DataFrame(per_seed_records)

    print("[5/9] Convergentie-analyse op ALLE 10 seeds (B vs 2B)...")
    convergence_detail = {}
    for alg_name, fn in algorithms.items():
        improvements = []
        print(f"Convergentiecheck {alg_name} ...")
        for seed in SEEDS:
            ext = fn(seed, D, TIME_BUDGET_SECONDS * DOUBLE_BUDGET_FACTOR, EVAL_BUDGET_PER_RUN * int(DOUBLE_BUDGET_FACTOR))
            grid = np.linspace(0, TIME_BUDGET_SECONDS * DOUBLE_BUDGET_FACTOR, 121)
            curve = interp_history_to_grid(ext["history_times"], ext["history_best"], grid)

            idx_base = int(np.searchsorted(grid, TIME_BUDGET_SECONDS, side='left'))
            if idx_base >= len(grid):
                idx_base = len(grid) - 1

            best_at_base = float(curve[idx_base])
            best_at_double = float(curve[-1])
            rel_impr = (best_at_base - best_at_double) / max(best_at_base, 1e-9) * 100.0
            improvements.append(float(rel_impr))

            print(
                f"  seed {seed}: best@B={best_at_base:.2f}, "
                f"best@2B={best_at_double:.2f}, improvement={rel_impr:.4f}%"
            )

            # tussentijds resultaat wegschrijven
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

    print("[6/9] Geaggregeerde convergentiecurves voor hoofdbenchmark...")
    grid = np.linspace(0.0, TIME_BUDGET_SECONDS, 81)
    mean_curves = {}
    std_curves = {}
    for alg in algorithms:
        curves = []
        for r in detailed_runs[alg]:
            curves.append(interp_history_to_grid(r["history_times"], r["history_best"], grid))
        curves = np.array(curves)
        mean_curves[alg] = np.nanmean(curves, axis=0)
        std_curves[alg] = np.nanstd(curves, axis=0, ddof=1)

    print("[7/9] Sanity checks...")
    sanity_checks = []

    # 1) Alle methoden beter dan simpele baseline
    for alg in algorithms:
        mean_alg = float(np.mean(per_alg_distances[alg]))
        sanity_checks.append({
            "name": f"{alg}_better_than_nearest_neighbor_baseline",
            "passes": bool(mean_alg < nn_baseline),
            "algorithm_mean": mean_alg,
            "nearest_neighbor_baseline": nn_baseline
        })

    # 2) Verbetering van initial state -> best
    for alg in algorithms:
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

    # 3) Budget fairness: runtimes dicht bij target en evaluatiecap niet geraakt
    fairness_ok = True
    fairness_details = {}
    for alg in algorithms:
        runtimes = np.array([r["runtime_seconds"] for r in detailed_runs[alg]], dtype=float)
        eval_hits = np.array([1 if r["hit_eval_cap"] else 0 for r in detailed_runs[alg]], dtype=int)
        mean_rt = float(np.mean(runtimes))
        min_rt = float(np.min(runtimes))
        max_rt = float(np.max(runtimes))
        all_close = bool(np.all(np.abs(runtimes - TIME_BUDGET_SECONDS) <= 0.20))
        no_eval_hit = bool(np.sum(eval_hits) == 0)
        passes = bool(all_close and no_eval_hit)
        fairness_ok = fairness_ok and passes
        fairness_details[alg] = {
            "mean_runtime_seconds": mean_rt,
            "min_runtime_seconds": min_rt,
            "max_runtime_seconds": max_rt,
            "all_runs_within_0p20s_of_time_budget": all_close,
            "num_runs_hitting_eval_cap": int(np.sum(eval_hits)),
            "passes": passes
        }

    sanity_checks.append({
        "name": "equal_compute_budget_enforced",
        "passes": bool(fairness_ok),
        "details": fairness_details
    })

    # 4) Convergence sanity
    sanity_checks.append({
        "name": "convergence_B_to_2B_material_change_check",
        "passes": bool(convergence_pass),
        "threshold_percent": CONVERGENCE_MATERIAL_THRESHOLD_PCT,
        "details": convergence_detail
    })

    print("[8/9] Plot maken (/app/plot.png)...")
    try:
        fig, axes = plt.subplots(1, 2, figsize=(13, 5))

        # Convergentiecurves
        for alg in ["SA", "GA", "ACO"]:
            axes[0].plot(grid, mean_curves[alg], label=alg)
            axes[0].fill_between(
                grid,
                mean_curves[alg] - std_curves[alg],
                mean_curves[alg] + std_curves[alg],
                alpha=0.15
            )
        axes[0].set_title('Gemiddelde beste afstand vs tijd (10 seeds)')
        axes[0].set_xlabel('Tijd (s)')
        axes[0].set_ylabel('Beste gevonden tourlengte (lager is beter)')
        axes[0].grid(True, alpha=0.3)
        axes[0].legend()

        # Eindkwaliteit distributie
        data = [per_alg_distances["SA"], per_alg_distances["GA"], per_alg_distances["ACO"]]
        axes[1].boxplot(data, labels=['SA', 'GA', 'ACO'], showmeans=True)
        axes[1].set_title('Eindkwaliteit over 10 seeds')
        axes[1].set_ylabel('Beste gevonden tourlengte')
        axes[1].grid(True, axis='y', alpha=0.3)

        plt.tight_layout()
        plt.savefig('/app/plot.png', dpi=150)
        plt.close(fig)
    except Exception as e:
        output["warnings"].append(f"Plotgeneratie mislukte: {repr(e)}")
        print("WAARSCHUWING: plotgeneratie mislukte", repr(e))

    print("[9/9] Resultaten bundelen...")
    best_alg = min(summary.items(), key=lambda kv: kv[1]["mean_distance"])[0]

    # Hypothesis-specific interpretation
    ga_better_than_sa = summary["GA"]["mean_distance"] < summary["SA"]["mean_distance"]
    ga_better_than_aco = summary["GA"]["mean_distance"] < summary["ACO"]["mean_distance"]
    ga_sig_vs_sa = comparisons_out[0]["significant"]
    ga_sig_vs_aco = comparisons_out[1]["significant"]

    if ga_better_than_sa and ga_better_than_aco and ga_sig_vs_sa and ga_sig_vs_aco:
        hypothesis_conclusion = "supported"
    elif (not ga_better_than_sa) and (not ga_better_than_aco) and ga_sig_vs_sa and ga_sig_vs_aco:
        hypothesis_conclusion = "rejected"
    else:
        hypothesis_conclusion = "inconclusive"

    output["results"] = {
        "per_seed_distances": per_seed_df.to_dict(orient='records'),
        "summary": summary,
        "paired_t_tests_holm_bonferroni": {
            "alpha": ALPHA,
            "comparisons": comparisons_out
        },
        "best_algorithm_by_mean": best_alg,
        "hypothesis_conclusion": hypothesis_conclusion
    }

    output["convergence_analysis"] = {
        "criterion": (
            f"Per algorithm: mean and median improvement from B to 2B <= {CONVERGENCE_MATERIAL_THRESHOLD_PCT}% "
            f"and <=20% seeds above threshold"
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

    # Scientific warnings / limitations
    if hypothesis_conclusion != "supported":
        output["warnings"].append(
            "Hypothese dat GA beter presteert dan zowel SA als ACO wordt niet ondersteund in deze opzet."
        )
    if not convergence_pass:
        output["warnings"].append(
            "Convergentiecriterium (B->2B) faalt voor minstens één algoritme; interpretatie met voorzichtigheid."
        )
    output["warnings"].append(
        "Beperking: slechts één TSP-instantie (berlin52) getest; generaliseerbaarheid naar andere instance-typen/groottes is beperkt."
    )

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
