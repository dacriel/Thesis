# Eenheid 11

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
{"dataset_used": "echt: TSPLIB berlin52 via https://raw.githubusercontent.com/rhgrant10/tsplib95/master/archives/problems/tsp/berlin52.tsp (52 steden, EUC_2D afgeronde afstanden)", "deviations": [], "warnings": ["Geen statistisch significant voordeel van GA t.o.v. SA/ACO na Holm-Bonferroni bij gekozen budget en berlin52.", "Hypothese dat GA beter is wordt niet ondersteund op deze opzet/dataset."], "experiment": {"topic": "Simulated annealing vs genetic algorithm vs ant colony optimization on TSP under equal compute budgets", "research_question": "Do genetic algorithms outperform simulated annealing and ant colony optimization in terms of solution quality for TSP under equal compute budgets?", "time_budget_seconds_per_run": 8.0, "evaluation_budget_per_run": 300000, "seeds": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9], "n_runs_per_algorithm": 10, "algorithms": {"SA": {"temp_start": 10000.0, "temp_end": 0.001, "move": "random segment inversion"}, "GA": {"population_size": 70, "mutation_prob": 0.3, "inversion_prob": 0.25, "local_search_prob": 0.2, "selection": "tournament", "crossover": "ordered crossover"}, "ACO": {"ants": 30, "alpha": 1.0, "beta": 5.0, "rho": 0.4, "q": 100.0}}}, "dataset_verification": {"source_url": "https://raw.githubusercontent.com/rhgrant10/tsplib95/master/archives/problems/tsp/berlin52.tsp", "instance_name": "berlin52", "dimension": 52, "edge_weight_type": "EUC_2D", "has_coordinates": true, "example_coordinates_head": [[565.0, 575.0], [25.0, 185.0], [345.0, 750.0], [945.0, 685.0], [845.0, 655.0]]}, "results": {"per_seed_distances": [{"seed": 0, "SA": 7542.0, "GA": 8057.0, "ACO": 7772.0}, {"seed": 1, "SA": 7984.0, "GA": 7682.0, "ACO": 7657.0}, {"seed": 2, "SA": 7596.0, "GA": 7657.0, "ACO": 7697.0}, {"seed": 3, "SA": 7734.0, "GA": 7928.0, "ACO": 7674.0}, {"seed": 4, "SA": 7542.0, "GA": 7711.0, "ACO": 7706.0}, {"seed": 5, "SA": 7542.0, "GA": 8085.0, "ACO": 7679.0}, {"seed": 6, "SA": 7667.0, "GA": 7870.0, "ACO": 7741.0}, {"seed": 7, "SA": 7542.0, "GA": 7542.0, "ACO": 7781.0}, {"seed": 8, "SA": 7678.0, "GA": 7924.0, "ACO": 7662.0}, {"seed": 9, "SA": 8039.0, "GA": 7771.0, "ACO": 7679.0}], "summary": {"SA": {"mean_distance": 7686.6, "std_distance": 184.74679368740823, "min_distance": 7542.0, "max_distance": 8039.0}, "GA": {"mean_distance": 7822.7, "std_distance": 179.03447836783965, "min_distance": 7542.0, "max_distance": 8085.0}, "ACO": {"mean_distance": 7704.8, "std_distance": 44.83500616457834, "min_distance": 7657.0, "max_distance": 7781.0}}, "paired_t_tests_holm_bonferroni": {"alpha": 0.05, "comparisons": [{"name": "GA_vs_SA", "p_value": 0.1596782593346424, "t_stat": 1.532848495448372, "holm_threshold": 0.05, "significant": false}, {"name": "GA_vs_ACO", "p_value": 0.08126440455948583, "t_stat": 1.9629022090291532, "holm_threshold": 0.025, "significant": false}]}, "best_algorithm_by_mean": "SA"}, "convergence_analysis": {"criterion": "mean improvement from B to 2B <= 1.0%", "base_budget_seconds": 8.0, "double_budget_seconds": 16.0, "seeds_checked": [0, 1, 2], "details": {"SA": {"improvements_percent_B_to_2B": [0.0, 0.0, 0.0], "mean_improvement_percent": 0.0, "passes_material_change_threshold": true}, "GA": {"improvements_percent_B_to_2B": [0.0, 0.0, 0.0], "mean_improvement_percent": 0.0, "passes_material_change_threshold": true}, "ACO": {"improvements_percent_B_to_2B": [0.0, 0.0, 0.29881772119007405], "mean_improvement_percent": 0.09960590706335802, "passes_material_change_threshold": true}}, "all_algorithms_pass": true}, "history_aggregates": {"time_grid_seconds": [0.0, 0.1, 0.2, 0.30000000000000004, 0.4, 0.5, 0.6000000000000001, 0.7000000000000001, 0.8, 0.9, 1.0, 1.1, 1.2000000000000002, 1.3, 1.4000000000000001, 1.5, 1.6, 1.7000000000000002, 1.8, 1.9000000000000001, 2.0, 2.1, 2.2, 2.3000000000000003, 2.4000000000000004, 2.5, 2.6, 2.7, 2.8000000000000003, 2.9000000000000004, 3.0, 3.1, 3.2, 3.3000000000000003, 3.4000000000000004, 3.5, 3.6, 3.7, 3.8000000000000003, 3.9000000000000004, 4.0, 4.1000000000000005, 4.2, 4.3, 4.4, 4.5, 4.6000000000000005, 4.7, 4.800000000000001, 4.9, 5.0, 5.1000000000000005, 5.2, 5.300000000000001, 5.4, 5.5, 5.6000000000000005, 5.7, 5.800000000000001, 5.9, 6.0, 6.1000000000000005, 6.2, 6.300000000000001, 6.4, 6.5, 6.6000000000000005, 6.7, 6.800000000000001, 6.9, 7.0, 7.1000000000000005, 7.2, 7.300000000000001, 7.4, 7.5, 7.6000000000000005, 7.7, 7.800000000000001, 7.9, 8.0], "mean_best_distance": {"SA": [29464.4, 26503.05, 23541.7, 23433.0, 23324.3, 23095.35, 22866.4, 22652.3, 22438.2, 22279.45, 22120.7, 21713.1, 21305.5, 20847.6, 20389.7, 19366.15, 18342.6, 17297.35, 16252.099999999997, 14814.999999999996, 13377.899999999998, 12323.599999999999, 11269.3, 10560.999999999998, 9852.699999999999, 9384.15, 8915.6, 8597.45, 8279.3, 8085.45, 7891.6, 7809.95, 7728.3, 7709.95, 7691.6, 7689.55, 7687.5, 7687.45, 7687.4, 7687.35, 7687.3, 7686.95, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6, 7686.6], "GA": [8739.7, 8418.05, 8096.4, 8022.1, 7947.8, 7915.85, 7883.9, 7864.0, 7844.1, 7844.1, 7844.1, 7844.1, 7844.1, 7844.1, 7844.1, 7844.1, 7844.1, 7844.1, 7844.1, 7844.1, 7844.1, 7844.1, 7844.1, 7844.1, 7844.1, 7844.1, 7844.1, 7844.1, 7844.1, 7844.1, 7844.1, 7844.1, 7844.1, 7843.85, 7843.6, 7843.6, 7843.6, 7843.6, 7843.6, 7843.6, 7843.6, 7843.6, 7843.6, 7843.6, 7843.6, 7843.6, 7843.6, 7843.6, 7843.6, 7843.6, 7843.6, 7843.6, 7843.6, 7843.6, 7843.6, 7843.6, 7843.6, 7840.5, 7837.4, 7832.0, 7826.6, 7825.5, 7824.4, 7824.4, 7824.4, 7824.4, 7824.4, 7824.4, 7824.4, 7823.55, 7822.7, 7822.7, 7822.7, 7822.7, 7822.7, 7822.7, 7822.7, 7822.7, 7822.7, 7822.7, 7822.7], "ACO": [7704.8, 8089.55, 8474.3, 8295.9, 8117.5, 8054.15, 7990.8, 7972.15, 7953.5, 7947.85, 7942.2, 7938.35, 7934.5, 7934.5, 7934.5, 7927.8, 7921.1, 7919.0, 7916.9, 7902.55, 7888.2, 7884.85, 7881.5, 7880.2, 7878.9, 7876.65, 7874.4, 7865.6, 7856.8, 7856.8, 7856.8, 7856.8, 7856.8, 7849.25, 7841.7, 7840.3, 7838.9, 7828.6, 7818.3, 7811.15, 7804.0, 7802.0, 7800.0, 7800.0, 7800.0, 7786.85, 7773.7, 7773.7, 7773.7, 7771.7, 7769.7, 7769.45, 7769.2, 7769.2, 7769.2, 7765.8, 7762.4, 7762.4, 7762.4, 7762.4, 7762.4, 7755.4, 7748.4, 7743.05, 7737.7, 7737.7, 7737.7, 7726.45, 7715.2, 7715.2, 7715.2, 7714.3, 7713.4, 7709.95, 7706.5, 7706.5, 7706.5, 7706.5, 7706.5, 7705.65, 7704.8]}}, "sanity_checks": [{"name": "SA_better_than_nearest_neighbor_baseline", "passes": true, "algorithm_mean": 7686.6, "nearest_neighbor_baseline": 9496.1}, {"name": "GA_better_than_nearest_neighbor_baseline", "passes": true, "algorithm_mean": 7822.7, "nearest_neighbor_baseline": 9496.1}, {"name": "ACO_better_than_nearest_neighbor_baseline", "passes": true, "algorithm_mean": 7704.8, "nearest_neighbor_baseline": 9496.1}, {"name": "SA_search_improves_over_initial_state", "passes": true, "mean_relative_improvement_percent": 73.86093967829525}, {"name": "GA_search_improves_over_initial_state", "passes": true, "mean_relative_improvement_percent": 10.326352625507752}, {"name": "ACO_search_improves_over_initial_state", "passes": false, "mean_relative_improvement_percent": 0.0}, {"name": "equal_compute_budget_enforced", "passes": true, "violations": []}]}
```

## Stdout (laatste 3000 tekens)

```
wall 6.85s)
SA seed 7 (8/10): best=7734.00, iters=305972, evals=300000, runtime=6.95s (wall 6.95s)
SA seed 8 (9/10): best=7542.00, iters=305909, evals=300000, runtime=6.92s (wall 6.92s)
SA seed 9 (10/10): best=7811.00, iters=305933, evals=300000, runtime=7.01s (wall 7.01s)
--- Start algoritme: GA ---
GA seed 0 (1/10): best=8057.00, iters=1977, evals=138400, runtime=8.00s (wall 8.00s)
GA seed 1 (2/10): best=7682.00, iters=1973, evals=138162, runtime=8.00s (wall 8.00s)
GA seed 2 (3/10): best=7657.00, iters=1971, evals=138021, runtime=8.00s (wall 8.00s)
GA seed 3 (4/10): best=7928.00, iters=1954, evals=136812, runtime=8.00s (wall 8.00s)
GA seed 4 (5/10): best=7711.00, iters=1937, evals=135613, runtime=8.00s (wall 8.00s)
GA seed 5 (6/10): best=8085.00, iters=1958, evals=137105, runtime=8.00s (wall 8.00s)
GA seed 6 (7/10): best=7870.00, iters=1952, evals=136670, runtime=8.00s (wall 8.00s)
GA seed 7 (8/10): best=7542.00, iters=1964, evals=137516, runtime=8.00s (wall 8.00s)
GA seed 8 (9/10): best=7924.00, iters=1956, evals=136990, runtime=8.00s (wall 8.00s)
GA seed 9 (10/10): best=7771.00, iters=1952, evals=136710, runtime=8.00s (wall 8.00s)
--- Start algoritme: ACO ---
ACO seed 0 (1/10): best=7772.00, iters=254, evals=7614, runtime=8.00s (wall 8.00s)
ACO seed 1 (2/10): best=7657.00, iters=254, evals=7617, runtime=8.00s (wall 8.00s)
ACO seed 2 (3/10): best=7697.00, iters=255, evals=7633, runtime=8.00s (wall 8.00s)
ACO seed 3 (4/10): best=7674.00, iters=256, evals=7659, runtime=8.00s (wall 8.00s)
ACO seed 4 (5/10): best=7706.00, iters=254, evals=7606, runtime=8.00s (wall 8.00s)
ACO seed 5 (6/10): best=7679.00, iters=256, evals=7660, runtime=8.00s (wall 8.00s)
ACO seed 6 (7/10): best=7741.00, iters=257, evals=7703, runtime=8.00s (wall 8.00s)
ACO seed 7 (8/10): best=7781.00, iters=258, evals=7715, runtime=8.00s (wall 8.00s)
ACO seed 8 (9/10): best=7662.00, iters=254, evals=7593, runtime=8.00s (wall 8.00s)
ACO seed 9 (10/10): best=7679.00, iters=258, evals=7712, runtime=8.00s (wall 8.00s)
[4/9] Statistische analyse ...
[5/9] Convergentie-analyse (extra compute) ...
Convergentiecheck SA ...
  seed 0: best@B=7760.00, best@2B=7760.00, improvement=0.000%
  seed 1: best@B=7542.00, best@2B=7542.00, improvement=0.000%
  seed 2: best@B=7715.00, best@2B=7715.00, improvement=0.000%
Convergentiecheck GA ...
  seed 0: best@B=8057.00, best@2B=8057.00, improvement=0.000%
  seed 1: best@B=7682.00, best@2B=7682.00, improvement=0.000%
  seed 2: best@B=7657.00, best@2B=7657.00, improvement=0.000%
Convergentiecheck ACO ...
  seed 0: best@B=7772.00, best@2B=7772.00, improvement=0.000%
  seed 1: best@B=7657.00, best@2B=7657.00, improvement=0.000%
  seed 2: best@B=7697.00, best@2B=7674.00, improvement=0.299%
[6/9] Geaggregeerde convergentiecurves ...
[7/9] Sanity checks ...
[8/9] Plot maken ...
WAARSCHUWING: plotgeneratie mislukte TypeError("Axes.boxplot() got an unexpected keyword argument 'labels'")
[9/9] Resultaten bundelen ...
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

# ============================================================
# Config
# ============================================================
TIME_BUDGET_SECONDS = 8.0
EVAL_BUDGET_PER_RUN = 300_000
SEEDS = list(range(10))
ALPHA = 0.05
CONVERGENCE_CHECK_SEEDS = [0, 1, 2]
CONVERGENCE_MATERIAL_THRESHOLD_PCT = 1.0  # "material" improvement threshold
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


def record_checkpoint(hist_t, hist_b, elapsed, current_best, next_cp, interval, total_time):
    while next_cp <= total_time + 1e-12 and elapsed >= next_cp:
        hist_t.append(float(next_cp))
        hist_b.append(float(current_best))
        next_cp += interval
    return next_cp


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


def run_sa(seed, D, total_time, eval_cap, temp_start=10000.0, temp_end=1e-3):
    rng = np.random.default_rng(seed)
    n = D.shape[0]

    current = rng.permutation(n)
    current_len = tour_length(current, D)
    best = current.copy()
    best_len = current_len
    best_iter = 0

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
                best_iter = iters

        elapsed = time.perf_counter() - t0
        next_cp = record_checkpoint(hist_t, hist_b, elapsed, best_len, next_cp, interval, total_time)

    elapsed = time.perf_counter() - t0
    next_cp = record_checkpoint(hist_t, hist_b, elapsed, best_len, next_cp, interval, total_time)
    if hist_t[-1] < total_time:
        hist_t.append(total_time)
        hist_b.append(best_len)

    return {
        "best_distance": float(best_len),
        "best_route": best.tolist(),
        "history_times": hist_t,
        "history_best": hist_b,
        "evals": int(evals),
        "iterations": int(iters),
        "best_iter": int(best_iter),
        "runtime_seconds": float(elapsed),
        "initial_distance": float(hist_b[0])
    }


def run_ga(seed, D, total_time, eval_cap, pop_size=70, mutation_prob=0.30, inversion_prob=0.25, local_search_prob=0.20):
    rng = np.random.default_rng(seed)
    n = D.shape[0]

    population = []
    nn_count = min(10, pop_size)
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
    best_gen = 0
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
            best_gen = generation

        new_pop = [
            population[order[0]].copy(),
            population[order[1]].copy(),
            population[order[2]].copy(),
            population[order[3]].copy(),
        ]

        while len(new_pop) < pop_size and evals < eval_cap and (time.perf_counter() - t0) < total_time:
            idx = rng.choice(pop_size, 10, replace=False)
            p1_group = idx[:5]
            p2_group = idx[5:]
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
                child, _ = two_opt_once(child, D, rng, tries=2)

            new_pop.append(child)

        population = np.array(new_pop, dtype=int)
        fitness = np.array([tour_length(ind, D) for ind in population], dtype=float)
        evals += len(population)

        elapsed = time.perf_counter() - t0
        next_cp = record_checkpoint(hist_t, hist_b, elapsed, best_len, next_cp, interval, total_time)

    elapsed = time.perf_counter() - t0
    next_cp = record_checkpoint(hist_t, hist_b, elapsed, best_len, next_cp, interval, total_time)
    if hist_t[-1] < total_time:
        hist_t.append(total_time)
        hist_b.append(best_len)

    return {
        "best_distance": float(best_len),
        "best_route": best_route.tolist(),
        "history_times": hist_t,
        "history_best": hist_b,
        "evals": int(evals),
        "iterations": int(generation),
        "best_iter": int(best_gen),
        "runtime_seconds": float(elapsed),
        "initial_distance": float(hist_b[0])
    }


def run_aco(seed, D, total_time, eval_cap, ants=30, alpha=1.0, beta=5.0, rho=0.4, q=100.0):
    rng = np.random.default_rng(seed)
    n = D.shape[0]

    eta = 1.0 / (D + 1e-9)
    np.fill_diagonal(eta, 0.0)
    tau = np.ones((n, n), dtype=float)

    best_len = np.inf
    best_route = None
    best_iter = 0

    t0 = time.perf_counter()
    evals = 0
    iteration = 0

    hist_t = [0.0]
    hist_b = [np.nan]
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
                best_iter = iteration

        if tours:
            tau *= (1.0 - rho)
            for tour, length in zip(tours, lengths):
                dep = q / length
                a = tour
                b = np.roll(tour, -1)
                tau[a, b] += dep
                tau[b, a] += dep

        elapsed = time.perf_counter() - t0
        cp_best = best_len if np.isfinite(best_len) else np.nan
        next_cp = record_checkpoint(hist_t, hist_b, elapsed, cp_best, next_cp, interval, total_time)

    elapsed = time.perf_counter() - t0
    if not np.isfinite(best_len):
        best_len = float('inf')
    if best_route is None:
        best_route = np.arange(n)

    if np.isnan(hist_b[0]):
        hist_b[0] = best_len

    next_cp = record_checkpoint(hist_t, hist_b, elapsed, best_len, next_cp, interval, total_time)
    if hist_t[-1] < total_time:
        hist_t.append(total_time)
        hist_b.append(best_len)

    return {
        "best_distance": float(best_len),
        "best_route": best_route.tolist(),
        "history_times": hist_t,
        "history_best": [float(x) for x in hist_b],
        "evals": int(evals),
        "iterations": int(iteration),
        "best_iter": int(best_iter),
        "runtime_seconds": float(elapsed),
        "initial_distance": float(hist_b[0])
    }


def interp_history_to_grid(times, values, grid):
    t = np.array(times, dtype=float)
    v = np.array(values, dtype=float)
    if len(t) == 0:
        return np.full_like(grid, np.nan, dtype=float)
    # Ensure monotonic time
    order = np.argsort(t)
    t = t[order]
    v = v[order]
    # Forward fill for nans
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
    print("[1/9] Dataset ophalen en verifiëren...")
    with urllib.request.urlopen(TSPLIB_URL, timeout=60) as resp:
        tsp_text = resp.read().decode('utf-8')

    problem = tsplib95.parse(tsp_text)
    nodes = list(problem.get_nodes())
    coords = np.array([problem.node_coords[i] for i in nodes], dtype=float)
    n_cities = len(coords)

    # TSPLIB EUC_2D rounded distance rule
    D = np.sqrt(((coords[:, None, :] - coords[None, :, :]) ** 2).sum(axis=2))
    D = np.rint(D).astype(float)
    np.fill_diagonal(D, 0.0)

    output["dataset_used"] = (
        f"echt: TSPLIB berlin52 via {TSPLIB_URL} (52 steden, EUC_2D afgeronde afstanden)"
    )
    output["dataset_verification"] = {
        "source_url": TSPLIB_URL,
        "instance_name": getattr(problem, 'name', 'berlin52'),
        "dimension": int(n_cities),
        "edge_weight_type": getattr(problem, 'edge_weight_type', 'EUC_2D'),
        "has_coordinates": True,
        "example_coordinates_head": coords[:5].tolist()
    }

    output["experiment"] = {
        "topic": "Simulated annealing vs genetic algorithm vs ant colony optimization on TSP under equal compute budgets",
        "research_question": "Do genetic algorithms outperform simulated annealing and ant colony optimization in terms of solution quality for TSP under equal compute budgets?",
        "time_budget_seconds_per_run": TIME_BUDGET_SECONDS,
        "evaluation_budget_per_run": EVAL_BUDGET_PER_RUN,
        "seeds": SEEDS,
        "n_runs_per_algorithm": len(SEEDS),
        "algorithms": {
            "SA": {"temp_start": 10000.0, "temp_end": 1e-3, "move": "random segment inversion"},
            "GA": {"population_size": 70, "mutation_prob": 0.30, "inversion_prob": 0.25, "local_search_prob": 0.20, "selection": "tournament", "crossover": "ordered crossover"},
            "ACO": {"ants": 30, "alpha": 1.0, "beta": 5.0, "rho": 0.4, "q": 100.0}
        }
    }
    write_output()

    print("[2/9] Baselinecontrole (nearest-neighbor) ...")
    nn_lengths = []
    for s in range(min(10, n_cities)):
        nn_route = nearest_neighbor_route(s, D)
        nn_lengths.append(tour_length(nn_route, D))
    nn_baseline = float(np.mean(nn_lengths))
    print(f"Nearest-neighbor baseline (gemiddeld over starts): {nn_baseline:.2f}")

    algorithms = {
        "SA": run_sa,
        "GA": run_ga,
        "ACO": run_aco
    }

    detailed_runs = {alg: [] for alg in algorithms}

    print("[3/9] Hoofdbenchmark: 10 seeds per algoritme ...")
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
                f"iters={result['iterations']}, evals={result['evals']}, "
                f"runtime={result['runtime_seconds']:.2f}s (wall {elapsed_seed:.2f}s)"
            )

            # tussentijds wegschrijven
            partial = {
                a: [r["best_distance"] for r in detailed_runs[a]]
                for a in algorithms
            }
            output["results"]["partial_best_distances"] = partial
            write_output()

    print("[4/9] Statistische analyse ...")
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

    t_ga_sa = stats.ttest_rel(per_alg_distances["GA"], per_alg_distances["SA"])
    t_ga_aco = stats.ttest_rel(per_alg_distances["GA"], per_alg_distances["ACO"])

    comparisons = [
        {"name": "GA_vs_SA", "p_value": float(t_ga_sa.pvalue), "t_stat": float(t_ga_sa.statistic)},
        {"name": "GA_vs_ACO", "p_value": float(t_ga_aco.pvalue), "t_stat": float(t_ga_aco.statistic)}
    ]

    # Holm-Bonferroni
    ordered = sorted(comparisons, key=lambda x: x["p_value"])
    m = len(ordered)
    for i, c in enumerate(ordered):
        threshold = ALPHA / (m - i)
        c["holm_threshold"] = threshold
        c["significant"] = bool(c["p_value"] <= threshold)

    # map terug in vaste volgorde
    holm_map = {c["name"]: c for c in ordered}
    comparisons_out = [holm_map["GA_vs_SA"], holm_map["GA_vs_ACO"]]

    # Per-seed tabel
    per_seed_records = []
    for i, seed in enumerate(SEEDS):
        per_seed_records.append({
            "seed": seed,
            "SA": float(per_alg_distances["SA"][i]),
            "GA": float(per_alg_distances["GA"][i]),
            "ACO": float(per_alg_distances["ACO"][i])
        })
    per_seed_df = pd.DataFrame(per_seed_records)

    print("[5/9] Convergentie-analyse (extra compute) ...")
    # Controle: run met 2x budget; vergelijk best op B en op 2B binnen dezelfde run
    convergence_detail = {}
    for alg_name, fn in algorithms.items():
        improvements = []
        print(f"Convergentiecheck {alg_name} ...")
        for seed in CONVERGENCE_CHECK_SEEDS:
            ext = fn(seed, D, TIME_BUDGET_SECONDS * 2.0, EVAL_BUDGET_PER_RUN * 2)
            grid = np.linspace(0, TIME_BUDGET_SECONDS * 2.0, 81)
            curve = interp_history_to_grid(ext["history_times"], ext["history_best"], grid)
            best_at_base = float(curve[np.searchsorted(grid, TIME_BUDGET_SECONDS)])
            best_at_double = float(curve[-1])
            rel_impr = (best_at_base - best_at_double) / max(best_at_base, 1e-9) * 100.0
            improvements.append(rel_impr)
            print(f"  seed {seed}: best@B={best_at_base:.2f}, best@2B={best_at_double:.2f}, improvement={rel_impr:.3f}%")

        mean_impr = float(np.mean(improvements))
        convergence_detail[alg_name] = {
            "improvements_percent_B_to_2B": [float(x) for x in improvements],
            "mean_improvement_percent": mean_impr,
            "passes_material_change_threshold": bool(mean_impr <= CONVERGENCE_MATERIAL_THRESHOLD_PCT)
        }

    convergence_pass = all(v["passes_material_change_threshold"] for v in convergence_detail.values())

    print("[6/9] Geaggregeerde convergentiecurves ...")
    grid = np.linspace(0.0, TIME_BUDGET_SECONDS, 81)
    mean_curves = {}
    for alg in algorithms:
        curves = []
        for r in detailed_runs[alg]:
            curves.append(interp_history_to_grid(r["history_times"], r["history_best"], grid))
        curves = np.array(curves)
        mean_curves[alg] = np.nanmean(curves, axis=0)

    print("[7/9] Sanity checks ...")
    sanity_checks = []

    # 1) Beter dan eenvoudige baseline
    for alg in algorithms:
        mean_alg = float(np.mean(per_alg_distances[alg]))
        sanity_checks.append({
            "name": f"{alg}_better_than_nearest_neighbor_baseline",
            "passes": bool(mean_alg < nn_baseline),
            "algorithm_mean": mean_alg,
            "nearest_neighbor_baseline": nn_baseline
        })

    # 2) Verbetering door zoeken (initial -> final)
    for alg in algorithms:
        initials = np.array([r["initial_distance"] for r in detailed_runs[alg]], dtype=float)
        finals = np.array([r["best_distance"] for r in detailed_runs[alg]], dtype=float)
        mean_rel_impr = float(np.mean((initials - finals) / np.maximum(initials, 1e-9) * 100.0))
        sanity_checks.append({
            "name": f"{alg}_search_improves_over_initial_state",
            "passes": bool(mean_rel_impr > 1.0),
            "mean_relative_improvement_percent": mean_rel_impr
        })

    # 3) Budgeteerregels gerespecteerd
    budget_ok = True
    budget_violations = []
    for alg in algorithms:
        for r in detailed_runs[alg]:
            if r["runtime_seconds"] > TIME_BUDGET_SECONDS * 1.10 or r["evals"] > EVAL_BUDGET_PER_RUN * 1.05:
                budget_ok = False
                budget_violations.append({"algorithm": alg, "seed": r["seed"], "runtime": r["runtime_seconds"], "evals": r["evals"]})
    sanity_checks.append({
        "name": "equal_compute_budget_enforced",
        "passes": bool(budget_ok),
        "violations": budget_violations
    })

    print("[8/9] Plot maken ...")
    try:
        fig, axes = plt.subplots(1, 2, figsize=(13, 5))

        # Convergentie
        for alg, curve in mean_curves.items():
            axes[0].plot(grid, curve, label=alg)
        axes[0].set_title('Gemiddelde beste afstand vs tijd')
        axes[0].set_xlabel('Tijd (s)')
        axes[0].set_ylabel('Beste gevonden tourlengte (lager is beter)')
        axes[0].grid(True, alpha=0.3)
        axes[0].legend()

        # Distributie finale scores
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

    print("[9/9] Resultaten bundelen ...")
    output["results"] = {
        "per_seed_distances": per_seed_df.to_dict(orient='records'),
        "summary": summary,
        "paired_t_tests_holm_bonferroni": {
            "alpha": ALPHA,
            "comparisons": comparisons_out
        },
        "best_algorithm_by_mean": min(summary.items(), key=lambda kv: kv[1]["mean_distance"])[0]
    }

    output["convergence_analysis"] = {
        "criterion": f"mean improvement from B to 2B <= {CONVERGENCE_MATERIAL_THRESHOLD_PCT}%",
        "base_budget_seconds": TIME_BUDGET_SECONDS,
        "double_budget_seconds": TIME_BUDGET_SECONDS * 2.0,
        "seeds_checked": CONVERGENCE_CHECK_SEEDS,
        "details": convergence_detail,
        "all_algorithms_pass": bool(convergence_pass)
    }

    output["history_aggregates"] = {
        "time_grid_seconds": [float(x) for x in grid],
        "mean_best_distance": {
            alg: [float(x) for x in curve]
            for alg, curve in mean_curves.items()
        }
    }

    output["sanity_checks"] = sanity_checks

    # Wetenschappelijke duiding / waarschuwingen
    ga_mean = summary["GA"]["mean_distance"]
    sa_mean = summary["SA"]["mean_distance"]
    aco_mean = summary["ACO"]["mean_distance"]
    if not comparisons_out[0]["significant"] or not comparisons_out[1]["significant"]:
        output["warnings"].append(
            "Geen statistisch significant voordeel van GA t.o.v. SA/ACO na Holm-Bonferroni bij gekozen budget en berlin52."
        )
    if ga_mean >= min(sa_mean, aco_mean):
        output["warnings"].append(
            "Hypothese dat GA beter is wordt niet ondersteund op deze opzet/dataset."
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
