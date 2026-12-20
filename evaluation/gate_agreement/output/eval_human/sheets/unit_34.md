# Eenheid 34

## Wat je beoordeelt

Zou je het resultaat van DEZE uitvoering aanvaarden als basis voor een conclusie over de hypothese?
Aanvaarden (valid = yes) als: de code doet wat de specificatie vraagt (geen stappen weggelaten of vervangen
door iets eenvoudigers zonder dat te melden), en de meting deugt (het model leerde echt, genoeg herhalingen
voor de statistiek die gebruikt wordt, geen testdata in training of modelselectie, de getallen in de output
kunnen uit deze code komen). Of de hypothese bevestigd of verworpen wordt, speelt GEEN rol.

Vul in labels.csv per eenheid in: valid (yes/no), flaw (de belangrijkste: none, did_not_run, not_faithful_to_spec, leakage, too_few_seeds, undertrained, wrong_statistics, below_chance_or_broken, other), severity (severe/minor,
leeg bij none) en eventueel een korte note.

## Experiment

**Onderwerp:** Coverage-guided versus random input generation for detecting seeded faults (mutants) in Python functions

**Hypothese:** Coverage-guided input generation's fault detection effectiveness increases as mutation complexity rises, compared to random input generation.

**Onderzoeksvraag:** Does coverage-guided input generation's fault detection effectiveness increase more than random input generation as mutation complexity rises?

**Uitvoering geslaagd:** True (pogingen: 2)

## Specificatie: stappen

1. 1. Verifieer dat de 'nuprl-staging/humaneval-py-mutants' dataset beschikbaar is op Hugging Face; indien niet beschikbaar, genereer een alternatieve dataset door bestaande Python-functies te gebruiken en automatisch verschillende mutatiecomplexiteiten te zaaien met scripting tools, zoals mutation test libraries, die soortgelijke complexiteitspatronen kunnen introduceren.
2. 2. Laad de dataset van Python functies, inclusief gezaaide fouten.
3. 3. Classificeer de gezaaide fouten in de dataset op basis van mutatiecomplexiteit, bijvoorbeeld eenvoudig, gemiddeld en complex mutaties.
4. 4. Definieer coverage-guided input-generatie strategieën met 'hypothesis' en 'pynguin', evenals een random baseline strategie.
5. 5. Genereer inputs voor elke categorizering van mutatiecomplexiteit met elke strategie ('hypothesis', 'pynguin', en 'random').
6. 6. Voer de gegenereerde inputs uit op de functies en meet het aantal gedetecteerde fouten voor elke strategie, gesegmenteerd per complexiteitscategorie.
7. 7. Herhaal elke test minimaal 10 keer per functie en per strategie om variabiliteit te verminderen. Gebruik consistent de random seed en inputbudget zoals in experiment 2.
8. 8. Voer een statistische analyse uit, gebruikmakend van gepaarde t-tests met een Holm-correctie voor meerdere vergelijkingen, om te beoordelen of er een significant verschil is in foutdetectie per complexiteitscategorie tussen de strategieën.
9. 9. Controleer dat de baseline (random method) met redelijke kans foutdetectie scoort, en verifieer de convergentie van de inputgeneratiemethoden door de prestaties van de gegenereerde testsuites te analyseren over meerdere runs, waarbij vooral gelet wordt op de consistentie en de stabiliteit van de gegenereerde inputpatronen.
10. 10. Rapporteer de gemiddelde foutdetectieniveaus, inclusief standaarddeviatie, voor elk niveau van mutatiecomplexiteit en elke strategie. Vergelijk deze cijfers en de resultaten van de statistische toetsing.

**Verwachte output:** Een gedetailleerd verslag waarin de foutdetectie-effectiviteit van coverage-guided input generatie in vergelijking met random input generatie wordt geanalyseerd over verschillende niveaus van mutatiecomplexiteit. Inclusief gemiddelden, spreidingen en significantieanalyse van de resultaten.

**Dataset (motivatie):** The hypothesis involves detecting faults in Python functions; real-world mutant datasets are necessary to ensure the faults represent realistic scenarios and complexities.

## Output (output.json, lange lijsten ingekort)

```json
{"dataset_used": "echt: nuprl-staging/humaneval-py-mutants (Hugging Face mutantdataset)", "deviations": [], "warnings": ["Mutatiecomplexiteit is benaderd via codeverschil-score (proxy), niet via extern gevalideerde complexiteitstaxonomie.", "Analyse gebruikt één mutantdataset; generaliseerbaarheid naar andere codebases kan beperkt zijn."], "experiment": {"research_question": "Does coverage-guided input generation's fault detection effectiveness increase more than random input generation as mutation complexity rises?", "strategies": ["hypothesis_coverage_guided", "pynguin_coverage_guided", "... (2 van 4 items weggelaten)"], "required_library_presence": ["hypothesis", "pynguin", "... (3 van 5 items weggelaten)"], "external_dataset_candidate": "nuprl-staging/humaneval-py-mutants", "complexity_buckets": ["simple", "medium", "complex"], "repeats_per_function": 10, "input_budget_per_method_per_repeat": 20, "half_budget_for_convergence_check": 10, "alpha": 0.05, "seed_base": 20261104, "protocol_reference_experiment": 2, "pynguin_search_time_seconds_per_attempt": 0.25, "pynguin_max_attempts_per_repeat": 2, "pynguin_run_timeout_seconds": 3.0, "call_timeout_seconds": 0.03}, "library_check": {"pytest_imported": true, "pynguin_imported": true, "hypothesis_imported": true, "numpy_imported": true, "random_imported": true}, "dataset_inspection": {"dataset_available": true, "dataset_name": "nuprl-staging/humaneval-py-mutants", "dataset_source": "huggingface", "num_rows_total": 141, "columns": ["name", "language", "... (6 van 8 items weggelaten)"], "functions_with_at_least_1_mutant_total": 140, "mutants_per_function_total": {"min": 0, "mean": 4.099, "max": 8, "std": 1.943}, "prepared_functions_total": 140, "compile_error_functions": 0, "total_compilable_mutants": 578, "q33_threshold": 3.733, "q66_threshold": 5.797}, "function_summaries": [{"function_id": "HumanEval_76_is_simple_power", "function_name": "is_simple_power", "num_mutants_raw": 7, "num_mutants_compilable": 7, "mutants_per_complexity": {"simple": 4, "medium": 1, "complex": 2}, "mean_line_coverage_counts": {"hypothesis": 2.5, "pynguin": 3.0, "random": 2.3}, "mean_input_pattern_jaccard_over_repeats": {"hypothesis": 0.027, "pynguin": 0.02, "random": 0.0}, "function_runtime_seconds": 12.102}, {"function_id": "HumanEval_3_below_zero", "function_name": "below_zero", "num_mutants_raw": 3, "num_mutants_compilable": 3, "mutants_per_complexity": {"simple": 2, "medium": 1, "complex": 0}, "mean_line_coverage_counts": {"hypothesis": 6.0, "pynguin": 6.0, "random": 6.0}, "mean_input_pattern_jaccard_over_repeats": {"hypothesis": 0.058, "pynguin": 0.094, "random": 0.018}, "function_runtime_seconds": 8.688}, "... (138 van 140 items weggelaten)"], "aggregate": {"n_functions_benchmarked": 140, "total_function_repeat_observations": 2820, "per_complexity": {"simple": {"hypothesis": {"n_observations": 930, "mean_kill_rate": 0.861, "std_kill_rate": 0.298}, "pynguin": {"n_observations": 930, "mean_kill_rate": 0.753, "std_kill_rate": 0.388}, "coverage_mean": {"n_observations": 930, "mean_kill_rate": 0.807, "std_kill_rate": 0.26}, "random": {"n_observations": 930, "mean_kill_rate": 0.773, "std_kill_rate": 0.363}}, "medium": {"hypothesis": {"n_observations": 990, "mean_kill_rate": 0.888, "std_kill_rate": 0.281}, "pynguin": {"n_observations": 990, "mean_kill_rate": 0.834, "std_kill_rate": 0.347}, "coverage_mean": {"n_observations": 990, "mean_kill_rate": 0.861, "std_kill_rate": 0.243}, "random": {"n_observations": 990, "mean_kill_rate": 0.819, "std_kill_rate": 0.341}}, "complex": {"hypothesis": {"n_observations": 900, "mean_kill_rate": 0.916, "std_kill_rate": 0.255}, "pynguin": {"n_observations": 900, "mean_kill_rate": 0.805, "std_kill_rate": 0.371}, "coverage_mean": {"n_observations": 900, "mean_kill_rate": 0.86, "std_kill_rate": 0.248}, "random": {"n_observations": 900, "mean_kill_rate": 0.889, "std_kill_rate": 0.284}}}}, "stats": {"paired_t_tests_per_complexity": {"simple": {"n_paired": 930, "hypothesis_vs_random": {"t_statistic": 9.981, "p_value": 0.0, "mean_diff": 0.089, "paired_cohens_d": 0.327}, "pynguin_vs_random": {"t_statistic": -1.227, "p_value": 0.22, "mean_diff": -0.019, "paired_cohens_d": -0.04}, "coverage_mean_vs_random": {"t_statistic": 3.396, "p_value": 0.001, "mean_diff": 0.035, "paired_cohens_d": 0.111}}, "medium": {"n_paired": 990, "hypothesis_vs_random": {"t_statistic": 9.354, "p_value": 0.0, "mean_diff": 0.069, "paired_cohens_d": 0.297}, "pynguin_vs_random": {"t_statistic": 1.006, "p_value": 0.315, "mean_diff": 0.014, "paired_cohens_d": 0.032}, "coverage_mean_vs_random": {"t_statistic": 4.489, "p_value": 0.0, "mean_diff": 0.042, "paired_cohens_d": 0.143}}, "complex": {"n_paired": 900, "hypothesis_vs_random": {"t_statistic": 3.92, "p_value": 0.0, "mean_diff": 0.027, "paired_cohens_d": 0.131}, "pynguin_vs_random": {"t_statistic": -5.981, "p_value": 0.0, "mean_diff": -0.084, "paired_cohens_d": -0.199}, "coverage_mean_vs_random": {"t_statistic": -3.214, "p_value": 0.001, "mean_diff": -0.028, "paired_cohens_d": -0.107}}}, "holm_correction_all_comparisons": {"simple:hypothesis_vs_random": {"raw_p": 0.0, "holm_threshold": 0.006, "reject_null": true, "holm_adjusted_p": 0.0, "significant_after_holm": true}, "medium:hypothesis_vs_random": {"raw_p": 0.0, "holm_threshold": 0.006, "reject_null": true, "holm_adjusted_p": 0.0, "significant_after_holm": true}, "complex:pynguin_vs_random": {"raw_p": 0.0, "holm_threshold": 0.007, "reject_null": true, "holm_adjusted_p": 0.0, "significant_after_holm": true}, "medium:coverage_mean_vs_random": {"raw_p": 0.0, "holm_threshold": 0.008, "reject_null": true, "holm_adjusted_p": 0.0, "significant_after_holm": true}, "complex:hypothesis_vs_random": {"raw_p": 0.0, "holm_threshold": 0.01, "reject_null": true, "holm_adjusted_p": 0.0, "significant_after_holm": true}, "simple:coverage_mean_vs_random": {"raw_p": 0.001, "holm_threshold": 0.013, "reject_null": true, "holm_adjusted_p": 0.003, "significant_after_holm": true}, "complex:coverage_mean_vs_random": {"raw_p": 0.001, "holm_threshold": 0.017, "reject_null": true, "holm_adjusted_p": 0.004, "significant_after_holm": true}, "simple:pynguin_vs_random": {"raw_p": 0.22, "holm_threshold": 0.025, "reject_null": false, "holm_adjusted_p": 0.44, "significant_after_holm": false}, "medium:pynguin_vs_random": {"raw_p": 0.315, "holm_threshold": 0.05, "reject_null": false, "holm_adjusted_p": 0.44, "significant_after_holm": false}}, "trend_analysis": {"hypothesis_vs_random": {"uplift_by_complexity": {"simple": 0.089, "medium": 0.069, "complex": 0.027}, "linear_slope": -0.031, "r_value": -0.979, "p_value": 0.131}, "pynguin_vs_random": {"uplift_by_complexity": {"simple": -0.019, "medium": 0.014, "complex": -0.084}, "linear_slope": -0.032, "r_value": -0.649, "p_value": 0.55}, "coverage_mean_vs_random": {"uplift_by_complexity": {"simple": 0.035, "medium": 0.042, "complex": -0.028}, "linear_slope": -0.032, "r_value": -0.819, "p_value": 0.389}}}, "sanity_checks": [{"name": "random_baseline_detects_nonzero_faults", "passes": true, "mean_random_kill_rate": 0.826}, {"name": "coverage_guided_has_nontrivial_coverage", "passes": true, "mean_coverage_lines_hypothesis": 5.918, "mean_coverage_lines_pynguin": 5.253, "mean_coverage_lines_random": 5.779}, "... (6 van 8 items weggelaten)"], "input_convergence": {"budget_convergence": {"hypothesis": {"simple": {"n_observations": 930, "mean_half_budget_kill_rate": 0.844, "mean_full_budget_kill_rate": 0.861, "mean_gain_full_minus_half": 0.017, "run_series_mean_by_repeat": [0.854, 0.853, "... (8 van 10 items weggelaten; mean=0.861, min=0.846, max=0.873)"]}, "medium": {"n_observations": 990, "mean_half_budget_kill_rate": 0.855, "mean_full_budget_kill_rate": 0.888, "mean_gain_full_minus_half": 0.034, "run_series_mean_by_repeat": [0.881, 0.896, "... (8 van 10 items weggelaten; mean=0.888, min=0.865, max=0.901)"]}, "complex": {"n_observations": 900, "mean_half_budget_kill_rate": 0.897, "mean_full_budget_kill_rate": 0.916, "mean_gain_full_minus_half": 0.019, "run_series_mean_by_repeat": [0.912, 0.913, "... (8 van 10 items weggelaten; mean=0.916, min=0.901, max=0.932)"]}}, "pynguin": {"simple": {"n_observations": 930, "mean_half_budget_kill_rate": 0.75, "mean_full_budget_kill_rate": 0.753, "mean_gain_full_minus_half": 0.004, "run_series_mean_by_repeat": [0.745, 0.712, "... (8 van 10 items weggelaten; mean=0.753, min=0.712, max=0.795)"]}, "medium": {"n_observations": 990, "mean_half_budget_kill_rate": 0.827, "mean_full_budget_kill_rate": 0.834, "mean_gain_full_minus_half": 0.006, "run_series_mean_by_repeat": [0.814, 0.84, "... (8 van 10 items weggelaten; mean=0.834, min=0.814, max=0.847)"]}, "complex": {"n_observations": 900, "mean_half_budget_kill_rate": 0.8, "mean_full_budget_kill_rate": 0.805, "mean_gain_full_minus_half": 0.004, "run_series_mean_by_repeat": [0.811, 0.82, "... (8 van 10 items weggelaten; mean=0.805, min=0.767, max=0.833)"]}}, "random": {"simple": {"n_observations": 930, "mean_half_budget_kill_rate": 0.733, "mean_full_budget_kill_rate": 0.773, "mean_gain_full_minus_half": 0.04, "run_series_mean_by_repeat": [0.743, 0.784, "... (8 van 10 items weggelaten; mean=0.773, min=0.743, max=0.791)"]}, "medium": {"n_observations": 990, "mean_half_budget_kill_rate": 0.781, "mean_full_budget_kill_rate": 0.819, "mean_gain_full_minus_half": 0.038, "run_series_mean_by_repeat": [0.808, 0.835, "... (8 van 10 items weggelaten; mean=0.819, min=0.801, max=0.836)"]}, "complex": {"n_observations": 900, "mean_half_budget_kill_rate": 0.847, "mean_full_budget_kill_rate": 0.889, "mean_gain_full_minus_half": 0.042, "run_series_mean_by_repeat": [0.872, 0.898, "... (8 van 10 items weggelaten; mean=0.889, min=0.872, max=0.91)"]}}, "coverage_mean": {"simple": {"n_observations": 930, "mean_half_budget_kill_rate": 0.797, "mean_full_budget_kill_rate": 0.807, "mean_gain_full_minus_half": 0.011, "run_series_mean_by_repeat": [0.799, 0.782, "... (8 van 10 items weggelaten; mean=0.807, min=0.782, max=0.829)"]}, "medium": {"n_observations": 990, "mean_half_budget_kill_rate": 0.841, "mean_full_budget_kill_rate": 0.861, "mean_gain_full_minus_half": 0.02, "run_series_mean_by_repeat": [0.848, 0.868, "... (8 van 10 items weggelaten; mean=0.861, min=0.846, max=0.871)"]}, "complex": {"n_observations": 900, "mean_half_budget_kill_rate": 0.849, "mean_full_budget_kill_rate": 0.86, "mean_gain_full_minus_half": 0.012, "run_series_mean_by_repeat": [0.861, 0.866, "... (8 van 10 items weggelaten; mean=0.86, min=0.848, max=0.879)"]}}}, "input_pattern_stability": {"hypothesis": {"n_functions": 140, "mean_pairwise_jaccard_over_repeats": 0.098, "std_pairwise_jaccard_over_repeats": 0.111}, "pynguin": {"n_functions": 140, "mean_pairwise_jaccard_over_repeats": 0.14, "std_pairwise_jaccard_over_repeats": 0.236}, "random": {"n_functions": 140, "mean_pairwise_jaccard_over_repeats": 0.017, "std_pairwise_jaccard_over_repeats": 0.022}}}, "progress": {"status": "completed", "elapsed_seconds": 2699.396}, "pynguin_diagnostics": {"mean_inputs_per_run": 6.425, "std_inputs_per_run": 4.637, "min_inputs_per_run": 0, "max_inputs_per_run": 20}, "validity": {"all_sanity_checks_pass": true, "n_sanity_checks": 8, "n_passed": 8}, "hypothesis_assessment": {"hypothesis": "Coverage-guided input generation's fault detection effectiveness increases with mutation complexity versus random.", "judgement": "not_supported", "trend_slope": -0.032, "trend_p_value": 0.389}}
```

## Stdout (laatste 3000 tekens)

```
  functie 137/140 rep 4/10 tijd=0.74s cov(H/P/R)=4/4/4 inputs(H/P/R)=20/3/20
  functie 137/140 rep 5/10 tijd=0.76s cov(H/P/R)=4/4/4 inputs(H/P/R)=20/7/20
  functie 137/140 rep 6/10 tijd=0.73s cov(H/P/R)=4/2/4 inputs(H/P/R)=20/2/20
  functie 137/140 rep 7/10 tijd=0.74s cov(H/P/R)=4/4/4 inputs(H/P/R)=20/3/20
  functie 137/140 rep 8/10 tijd=0.77s cov(H/P/R)=4/4/4 inputs(H/P/R)=20/6/20
  functie 137/140 rep 9/10 tijd=0.74s cov(H/P/R)=4/1/4 inputs(H/P/R)=20/2/20
  functie 137/140 rep 10/10 tijd=0.72s cov(H/P/R)=4/1/4 inputs(H/P/R)=20/2/20
  functie 138/140 rep 1/10 tijd=0.70s cov(H/P/R)=1/1/1 inputs(H/P/R)=20/2/20
  functie 138/140 rep 2/10 tijd=0.71s cov(H/P/R)=1/1/1 inputs(H/P/R)=20/3/20
  functie 138/140 rep 3/10 tijd=0.72s cov(H/P/R)=1/1/1 inputs(H/P/R)=19/3/20
  functie 138/140 rep 4/10 tijd=0.70s cov(H/P/R)=1/1/1 inputs(H/P/R)=20/2/20
  functie 138/140 rep 5/10 tijd=0.69s cov(H/P/R)=1/1/1 inputs(H/P/R)=20/4/20
  functie 138/140 rep 6/10 tijd=0.71s cov(H/P/R)=1/1/1 inputs(H/P/R)=19/7/20
  functie 138/140 rep 7/10 tijd=0.73s cov(H/P/R)=1/1/1 inputs(H/P/R)=20/2/20
  functie 138/140 rep 8/10 tijd=0.70s cov(H/P/R)=1/1/1 inputs(H/P/R)=20/2/20
  functie 138/140 rep 9/10 tijd=0.69s cov(H/P/R)=1/1/1 inputs(H/P/R)=20/2/20
  functie 138/140 rep 10/10 tijd=0.71s cov(H/P/R)=1/1/1 inputs(H/P/R)=20/4/20
  functie 139/140 rep 1/10 tijd=1.01s cov(H/P/R)=7/6/7 inputs(H/P/R)=20/9/20
  functie 139/140 rep 2/10 tijd=0.98s cov(H/P/R)=7/7/6 inputs(H/P/R)=20/6/20
  functie 139/140 rep 3/10 tijd=1.07s cov(H/P/R)=7/7/7 inputs(H/P/R)=20/10/20
  functie 139/140 rep 4/10 tijd=1.04s cov(H/P/R)=6/7/7 inputs(H/P/R)=20/9/20
  functie 139/140 rep 5/10 tijd=1.00s cov(H/P/R)=7/7/7 inputs(H/P/R)=20/7/20
  functie 139/140 rep 6/10 tijd=1.04s cov(H/P/R)=7/7/7 inputs(H/P/R)=20/8/20
  functie 139/140 rep 7/10 tijd=0.95s cov(H/P/R)=7/7/6 inputs(H/P/R)=20/8/20
  functie 139/140 rep 8/10 tijd=1.24s cov(H/P/R)=7/7/7 inputs(H/P/R)=20/11/20
  functie 139/140 rep 9/10 tijd=1.06s cov(H/P/R)=7/7/7 inputs(H/P/R)=20/10/20
  functie 139/140 rep 10/10 tijd=1.07s cov(H/P/R)=7/7/7 inputs(H/P/R)=20/10/20
  functie 140/140 rep 1/10 tijd=1.57s cov(H/P/R)=5/5/5 inputs(H/P/R)=20/14/20
  functie 140/140 rep 2/10 tijd=1.40s cov(H/P/R)=5/5/5 inputs(H/P/R)=20/11/20
  functie 140/140 rep 3/10 tijd=1.67s cov(H/P/R)=5/5/5 inputs(H/P/R)=20/14/20
  functie 140/140 rep 4/10 tijd=1.63s cov(H/P/R)=5/5/5 inputs(H/P/R)=20/12/20
  functie 140/140 rep 5/10 tijd=1.60s cov(H/P/R)=5/5/5 inputs(H/P/R)=20/13/20
  functie 140/140 rep 6/10 tijd=1.78s cov(H/P/R)=5/5/5 inputs(H/P/R)=20/15/20
  functie 140/140 rep 7/10 tijd=1.45s cov(H/P/R)=5/5/5 inputs(H/P/R)=20/13/20
  functie 140/140 rep 8/10 tijd=1.46s cov(H/P/R)=5/5/5 inputs(H/P/R)=20/8/20
  functie 140/140 rep 9/10 tijd=1.95s cov(H/P/R)=5/5/5 inputs(H/P/R)=20/14/20
  functie 140/140 rep 10/10 tijd=1.51s cov(H/P/R)=5/5/5 inputs(H/P/R)=20/13/20
[4/10] Aggregatie + statistiek...
[5/10] Sanity checks + convergentieanalyse...
[PLOT] Geschreven naar /app/plot.png
Klaar in 2699.6s

```

## Code

```python
import os, io, ast, json, time, copy, random, signal, inspect, typing, traceback, contextlib, difflib, tempfile, shutil, gc, itertools
import multiprocessing as mp
import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
from datasets import load_dataset
from hypothesis import given, settings, strategies as st, Phase, HealthCheck, target, seed as hyp_seed
import pytest
import pynguin
import pynguin.configuration as pyg_conf

OUTPUT_PATH = "/app/output.json"
PLOT_PATH = "/app/plot.png"
os.environ["PYNGUIN_DANGER_AWARE"] = "1"

REPEATS = 10
INPUT_BUDGET = 20
HALF_BUDGET = 10
SEED_BASE = 20261104
PYNGUIN_SEARCH_TIME = 0.25
PYNGUIN_MAX_ATTEMPTS = 2
PYNGUIN_RUN_TIMEOUT_S = 3.0
CALL_TIMEOUT_S = 0.03
TRACE_TIMEOUT_S = 0.02
MAX_CONTAINER_LEN = 8
MAX_STR_LEN = 40


class _CallTimeout(Exception):
    pass


def safe_write_output(obj):
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
            json.dump(obj, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"[WARN] output.json schrijven mislukt: {e}", flush=True)


def safe_make_plot(result_obj):
    try:
        agg = result_obj.get("aggregate", {}).get("per_complexity", {})
        if not agg:
            print("[WARN] Geen aggregate data voor plot.", flush=True)
            return
        categories = ["simple", "medium", "complex"]
        strategies = ["random", "hypothesis", "pynguin", "coverage_mean"]
        labels = {
            "random": "Random",
            "hypothesis": "Hypothesis-guided",
            "pynguin": "Pynguin-guided",
            "coverage_mean": "Coverage-guided mean",
        }
        x = np.arange(len(categories), dtype=float)
        width = 0.2
        plt.figure(figsize=(10, 5.8))
        for i, s in enumerate(strategies):
            means = [agg.get(c, {}).get(s, {}).get("mean_kill_rate", np.nan) for c in categories]
            stds = [agg.get(c, {}).get(s, {}).get("std_kill_rate", 0.0) for c in categories]
            xpos = x + (i - 1.5) * width
            plt.bar(xpos, means, width=width, label=labels[s], alpha=0.85)
            plt.errorbar(xpos, means, yerr=stds, fmt="none", ecolor="black", capsize=3, linewidth=1)
        plt.xticks(x, categories)
        plt.ylim(0, 1)
        plt.ylabel("Kill-rate")
        plt.title("Faultdetectie per mutatiecomplexiteit en inputstrategie")
        plt.grid(axis="y", alpha=0.25)
        plt.legend()
        plt.tight_layout()
        plt.savefig(PLOT_PATH, dpi=170)
        plt.close()
        print(f"[PLOT] Geschreven naar {PLOT_PATH}", flush=True)
    except Exception as e:
        print(f"[WARN] Plot generatie faalde: {e}", flush=True)


def sanitize_value(v, depth=0):
    if depth > 3:
        return None
    if isinstance(v, (int, bool, type(None))):
        return v
    if isinstance(v, float):
        return float(v) if np.isfinite(v) else 0.0
    if isinstance(v, str):
        return v[:MAX_STR_LEN]
    if isinstance(v, bytes):
        return v[:MAX_STR_LEN]
    if isinstance(v, list):
        return [sanitize_value(x, depth + 1) for x in v[:MAX_CONTAINER_LEN]]
    if isinstance(v, tuple):
        return tuple(sanitize_value(x, depth + 1) for x in v[:MAX_CONTAINER_LEN])
    if isinstance(v, set):
        out = []
        for x in list(v)[:MAX_CONTAINER_LEN]:
            y = sanitize_value(x, depth + 1)
            if isinstance(y, (list, dict, set)):
                y = repr(y)
            out.append(y)
        return set(out)
    if isinstance(v, dict):
        d = {}
        for k, val in list(v.items())[:MAX_CONTAINER_LEN]:
            kk = sanitize_value(k, depth + 1)
            if isinstance(kk, (list, dict, set)):
                kk = repr(kk)
            d[kk] = sanitize_value(val, depth + 1)
        return d
    return repr(v)[:MAX_STR_LEN]


def safe_call(func, args):
    try:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            val = func(*copy.deepcopy(args))
        return ("ok", val)
    except Exception as e:
        return ("exc", type(e).__name__)


def timed_call(func, args, timeout_s=CALL_TIMEOUT_S):
    def _handler(signum, frame):
        raise _CallTimeout()

    old = signal.getsignal(signal.SIGALRM)
    signal.signal(signal.SIGALRM, _handler)
    signal.setitimer(signal.ITIMER_REAL, timeout_s)
    try:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            val = func(*copy.deepcopy(args))
        return ("ok", val)
    except _CallTimeout:
        return ("exc", "TimeoutError")
    except Exception as e:
        return ("exc", type(e).__name__)
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, old)


def first_function_name(src):
    tree = ast.parse(src)
    for n in tree.body:
        if isinstance(n, ast.FunctionDef):
            return n.name
    return None


def build_callable_from_src(src):
    ns = {}
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        exec(src, ns, ns)
    fn = first_function_name(src)
    if fn and callable(ns.get(fn)):
        return ns[fn], fn
    return None, None


def strategy_from_annotation(ann):
    origin = typing.get_origin(ann)
    args = typing.get_args(ann)
    if ann is inspect._empty or ann is typing.Any:
        return st.one_of(
            st.integers(-50, 50),
            st.floats(-50, 50, allow_nan=False, allow_infinity=False),
            st.booleans(),
            st.text(alphabet=list("abcxyz012"), min_size=0, max_size=12),
            st.lists(st.integers(-10, 10), min_size=0, max_size=6),
        )
    if ann is int:
        return st.integers(-200, 200)
    if ann is float:
        return st.floats(-200, 200, allow_nan=False, allow_infinity=False)
    if ann is bool:
        return st.booleans()
    if ann is str:
        return st.text(alphabet=list("abcxyz012 -_"), min_size=0, max_size=20)
    if ann is bytes:
        return st.binary(min_size=0, max_size=20)
    if ann is type(None):
        return st.none()
    if origin in (list, typing.List):
        return st.lists(strategy_from_annotation(args[0] if args else typing.Any), min_size=0, max_size=8)
    if origin in (set, typing.Set):
        return st.sets(strategy_from_annotation(args[0] if args else typing.Any), min_size=0, max_size=8)
    if origin in (tuple, typing.Tuple):
        if len(args) == 2 and args[1] is Ellipsis:
            return st.lists(strategy_from_annotation(args[0]), min_size=0, max_size=8).map(tuple)
        return st.tuples(*[strategy_from_annotation(a) for a in args])
    if origin in (dict, typing.Dict):
        return st.dictionaries(
            strategy_from_annotation(args[0] if args else str),
            strategy_from_annotation(args[1] if len(args) > 1 else typing.Any),
            min_size=0,
            max_size=6,
        )
    if origin is typing.Union:
        return st.one_of(*[strategy_from_annotation(a) for a in args])
    return st.integers(-20, 20)


def random_value_from_annotation(ann, rng):
    origin = typing.get_origin(ann)
    args = typing.get_args(ann)
    if ann is inspect._empty or ann is typing.Any:
        c = rng.randint(0, 4)
        if c == 0:
            return rng.randint(-50, 50)
        if c == 1:
            return rng.uniform(-50, 50)
        if c == 2:
            return bool(rng.getrandbits(1))
        if c == 3:
            return "".join(rng.choice("abcxyz012") for _ in range(rng.randint(0, 12)))
        return [rng.randint(-10, 10) for _ in range(rng.randint(0, 6))]
    if ann is int:
        return rng.randint(-200, 200)
    if ann is float:
        return rng.uniform(-200, 200)
    if ann is bool:
        return bool(rng.getrandbits(1))
    if ann is str:
        return "".join(rng.choice("abcxyz012 -_") for _ in range(rng.randint(0, 20)))
    if ann is bytes:
        return bytes(rng.randint(0, 255) for _ in range(rng.randint(0, 20)))
    if ann is type(None):
        return None
    if origin in (list, typing.List):
        return [random_value_from_annotation(args[0] if args else typing.Any, rng) for _ in range(rng.randint(0, 8))]
    if origin in (set, typing.Set):
        vals = []
        for _ in range(rng.randint(0, 8)):
            v = random_value_from_annotation(args[0] if args else typing.Any, rng)
            if isinstance(v, (list, dict, set)):
                v = repr(v)
            vals.append(v)
        return set(vals)
    if origin in (tuple, typing.Tuple):
        if len(args) == 2 and args[1] is Ellipsis:
            return tuple(random_value_from_annotation(args[0], rng) for _ in range(rng.randint(0, 8)))
        return tuple(random_value_from_annotation(a, rng) for a in args)
    return rng.randint(-20, 20)


def trace_lines_for_call(func, args, timeout_s=TRACE_TIMEOUT_S):
    import sys

    lines = set()
    code_obj = func.__code__

    def tracer(frame, event, arg):
        if event == "line" and frame.f_code == code_obj:
            lines.add(frame.f_lineno)
        return tracer

    def _handler(signum, frame):
        raise _CallTimeout()

    old_trace = sys.gettrace()
    old_sig = signal.getsignal(signal.SIGALRM)
    signal.signal(signal.SIGALRM, _handler)
    signal.setitimer(signal.ITIMER_REAL, timeout_s)
    sys.settrace(tracer)
    try:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            _ = func(*copy.deepcopy(args))
    except Exception:
        pass
    finally:
        sys.settrace(old_trace)
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, old_sig)
    return lines


def generate_hypothesis_inputs(func, tuple_strategy, budget, run_seed):
    seen_args, seen_reprs, seen_lines = [], set(), set()

    @hyp_seed(run_seed)
    @settings(
        max_examples=budget,
        deadline=None,
        derandomize=False,
        database=None,
        phases=[Phase.generate, Phase.target],
        suppress_health_check=[HealthCheck.too_slow, HealthCheck.filter_too_much],
        print_blob=False,
    )
    @given(tuple_strategy)
    def _driver(args):
        sargs = tuple(sanitize_value(a) for a in args)
        seen_lines.update(trace_lines_for_call(func, sargs))
        target(float(len(seen_lines)))
        k = repr(sargs)
        if k not in seen_reprs:
            seen_reprs.add(k)
            seen_args.append(sargs)

    try:
        _driver()
    except Exception:
        pass
    return seen_args[:budget], len(seen_lines)


def eval_expr(node, env):
    if isinstance(node, ast.Constant):
        return node.value
    if isinstance(node, ast.Name):
        return env.get(node.id, None)
    if isinstance(node, ast.List):
        return [eval_expr(e, env) for e in node.elts]
    if isinstance(node, ast.Tuple):
        return tuple(eval_expr(e, env) for e in node.elts)
    if isinstance(node, ast.Set):
        return set(eval_expr(e, env) for e in node.elts)
    if isinstance(node, ast.Dict):
        return {eval_expr(k, env): eval_expr(v, env) for k, v in zip(node.keys, node.values)}
    if isinstance(node, ast.UnaryOp):
        v = eval_expr(node.operand, env)
        try:
            if isinstance(node.op, ast.USub):
                return -v
            if isinstance(node.op, ast.UAdd):
                return +v
            if isinstance(node.op, ast.Not):
                return not v
        except Exception:
            return None
    try:
        return ast.literal_eval(node)
    except Exception:
        return None


def extract_calls_from_pynguin_test(test_path, function_name, max_calls):
    calls = []
    if not os.path.exists(test_path):
        return calls
    try:
        with open(test_path, "r", encoding="utf-8") as f:
            tree = ast.parse(f.read())
    except Exception:
        return calls

    for tf in [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name.startswith("test_")]:
        env = {}
        for stmt in tf.body:
            if isinstance(stmt, ast.Assign) and len(stmt.targets) == 1 and isinstance(stmt.targets[0], ast.Name):
                env[stmt.targets[0].id] = eval_expr(stmt.value, env)
            call = None
            if isinstance(stmt, ast.Expr) and isinstance(stmt.value, ast.Call):
                call = stmt.value
            elif isinstance(stmt, ast.Assign) and isinstance(stmt.value, ast.Call):
                call = stmt.value
            if call is not None and isinstance(call.func, ast.Attribute) and call.func.attr == function_name:
                pos = [sanitize_value(eval_expr(a, env)) for a in call.args]
                kwargs = {
                    kw.arg: sanitize_value(eval_expr(kw.value, env))
                    for kw in call.keywords
                    if kw.arg is not None
                }
                calls.append((pos, kwargs))
                if len(calls) >= max_calls:
                    return calls
    return calls


def bind_calls_to_inputs(func, calls, budget):
    sig = inspect.signature(func)
    out = []
    seen = set()
    for pos, kwargs in calls:
        try:
            b = sig.bind_partial(*pos, **kwargs)
            tup = tuple(sanitize_value(b.arguments.get(p.name, None)) for p in sig.parameters.values())
            k = repr(tup)
            if k not in seen:
                seen.add(k)
                out.append(tup)
            if len(out) >= budget:
                break
        except Exception:
            continue
    return out


def pynguin_worker(base, module_name, out_dir, seed, search_time, q):
    try:
        import os as _os
        import copy as _copy
        import pynguin.generator as _pyg_gen
        import pynguin.configuration as _pyg_conf

        _os.environ["PYNGUIN_DANGER_AWARE"] = "1"
        cfg = _copy.deepcopy(_pyg_conf.configuration)
        cfg.project_path = base
        cfg.module_name = module_name
        cfg.test_case_output.output_path = out_dir
        cfg.statistics_output.report_dir = out_dir
        cfg.statistics_output.create_coverage_report = False
        cfg.statistics_output.statistics_backend = _pyg_conf.StatisticsBackend.CSV
        cfg.algorithm = _pyg_conf.Algorithm.DYNAMOSA
        cfg.stopping.maximum_search_time = float(search_time)
        cfg.stopping.maximum_test_execution_timeout = 1
        cfg.stopping.maximum_module_execution_timeout = 2
        cfg.seeding.seed = int(seed)
        cfg.use_master_worker = False
        cfg.subprocess = False
        _pyg_conf.configuration = cfg
        rc = int(_pyg_gen.run_pynguin())
        q.put(("ok", rc))
    except Exception as e:
        q.put(("err", str(e)))


def generate_pynguin_inputs(func_src, func_name, func_obj, budget, run_seed, search_time=PYNGUIN_SEARCH_TIME, max_attempts=PYNGUIN_MAX_ATTEMPTS):
    all_inputs, seen, cov_lines, return_codes = [], set(), set(), []

    for attempt in range(max_attempts):
        if len(all_inputs) >= budget:
            break

        seed = int(run_seed + 7919 * attempt)
        base = tempfile.mkdtemp(prefix="pynguin_run_")
        module_name = f"target_{seed}_{random.randint(0, 10**6)}"
        module_path = os.path.join(base, f"{module_name}.py")
        with open(module_path, "w", encoding="utf-8") as f:
            f.write(func_src + "\n")
        out_dir = os.path.join(base, "out")
        os.makedirs(out_dir, exist_ok=True)

        q = mp.Queue()
        p = mp.Process(
            target=pynguin_worker,
            args=(base, module_name, out_dir, seed, float(search_time), q),
            daemon=True,
        )
        p.start()
        p.join(PYNGUIN_RUN_TIMEOUT_S)
        if p.is_alive():
            p.terminate()
            p.join(1)
            return_codes.append(-2)
        else:
            if not q.empty():
                status, val = q.get()
                return_codes.append(int(val) if status == "ok" else -1)
            else:
                return_codes.append(-3)

        test_path = os.path.join(out_dir, f"test_{module_name}.py")
        raw_calls = extract_calls_from_pynguin_test(test_path, func_name, max_calls=budget * 6)
        inputs = bind_calls_to_inputs(func_obj, raw_calls, budget=budget)

        for a in inputs:
            k = repr(a)
            if k not in seen:
                seen.add(k)
                all_inputs.append(a)
                cov_lines.update(trace_lines_for_call(func_obj, a))
                if len(all_inputs) >= budget:
                    break

        shutil.rmtree(base, ignore_errors=True)
        gc.collect()

    return all_inputs[:budget], len(cov_lines), return_codes


def mutation_complexity_score(correct_src, mutant_src):
    seq_diff = 1.0 - difflib.SequenceMatcher(a=correct_src, b=mutant_src).ratio()
    t_c = ast.parse(correct_src)
    t_m = ast.parse(mutant_src)
    n_c = sum(1 for _ in ast.walk(t_c))
    n_m = sum(1 for _ in ast.walk(t_m))
    node_delta = abs(n_c - n_m) / max(1, n_c)
    ctrl = (ast.If, ast.For, ast.While, ast.Try, ast.BoolOp, ast.IfExp, ast.comprehension, ast.With, ast.Match)
    c_c = sum(1 for n in ast.walk(t_c) if isinstance(n, ctrl))
    c_m = sum(1 for n in ast.walk(t_m) if isinstance(n, ctrl))
    return float(10.0 * seq_diff + 3.0 * node_delta + 0.5 * abs(c_c - c_m))


def detect_kills_full_and_half(original_func, mutants_with_cat, input_list, half_n):
    out = {
        0: {"k_full": 0, "k_half": 0, "total": 0},
        1: {"k_full": 0, "k_half": 0, "total": 0},
        2: {"k_full": 0, "k_half": 0, "total": 0},
    }
    if len(input_list) == 0:
        for _mf, cat in mutants_with_cat:
            out[cat]["total"] += 1
        return out

    orig_results = [timed_call(original_func, args, timeout_s=CALL_TIMEOUT_S) for args in input_list]
    for mf, cat in mutants_with_cat:
        out[cat]["total"] += 1
        first = None
        for i, args in enumerate(input_list):
            if timed_call(mf, args, timeout_s=CALL_TIMEOUT_S) != orig_results[i]:
                first = i
                break
        if first is not None:
            out[cat]["k_full"] += 1
            if first < half_n:
                out[cat]["k_half"] += 1
    return out


def holm_correction(p_values_dict, alpha=0.05):
    items = [(k, float(v)) for k, v in p_values_dict.items() if v is not None and np.isfinite(v)]
    m = len(items)
    if m == 0:
        return {}
    items_sorted = sorted(items, key=lambda kv: kv[1])
    out = {}
    any_prev_non = False
    for i, (name, p) in enumerate(items_sorted, start=1):
        thr = alpha / (m - i + 1)
        rej = (p <= thr) and (not any_prev_non)
        if not rej:
            any_prev_non = True
        out[name] = {
            "raw_p": p,
            "holm_threshold": thr,
            "reject_null": bool(rej),
        }
    prev = 0.0
    for i, (name, p) in enumerate(items_sorted, start=1):
        adj = min(1.0, max(prev, (m - i + 1) * p))
        out[name]["holm_adjusted_p"] = float(adj)
        out[name]["significant_after_holm"] = bool(adj < alpha)
        prev = adj
    return out


def paired_d(diff):
    arr = np.asarray(diff, dtype=float)
    if len(arr) <= 1:
        return 0.0
    denom = np.std(arr, ddof=1)
    return 0.0 if denom < 1e-12 else float(np.mean(arr) / denom)


def jaccard(a, b):
    if not a and not b:
        return 1.0
    u = len(a | b)
    if u == 0:
        return 1.0
    return float(len(a & b) / u)


def build_fallback_dataset():
    rows = []
    base_funcs = [
        ("f_absdiff", "def f_absdiff(a:int,b:int)->int:\n    return a-b if a>b else b-a\n"),
        ("f_clip", "def f_clip(x:int,lo:int,hi:int)->int:\n    if x<lo:\n        return lo\n    if x>hi:\n        return hi\n    return x\n"),
        ("f_count_pos", "def f_count_pos(xs:list)->int:\n    c=0\n    for x in xs:\n        if x>0:\n            c+=1\n    return c\n"),
        ("f_has_dup", "def f_has_dup(xs:list)->bool:\n    s=set()\n    for x in xs:\n        if x in s:\n            return True\n        s.add(x)\n    return False\n"),
    ]
    mut_ops = [
        lambda s: s.replace(">", ">=", 1),
        lambda s: s.replace("<", "<=", 1),
        lambda s: s.replace("+", "-", 1),
        lambda s: s.replace("return True", "return False", 1),
        lambda s: s.replace("return False", "return True", 1),
        lambda s: s.replace("if", "while", 1),
    ]
    for name, src in base_funcs:
        muts = []
        for op in mut_ops:
            try:
                m = op(src)
                if m != src:
                    muts.append(m)
            except Exception:
                pass
        rows.append({"name": name, "correct": src, "mutants": muts})
    return rows


result = {
    "dataset_used": "",
    "deviations": [],
    "warnings": [],
    "experiment": {
        "research_question": "Does coverage-guided input generation's fault detection effectiveness increase more than random input generation as mutation complexity rises?",
        "strategies": ["hypothesis_coverage_guided", "pynguin_coverage_guided", "random_baseline", "coverage_guided_mean"],
        "required_library_presence": ["hypothesis", "pynguin", "pytest", "numpy", "random"],
        "external_dataset_candidate": "nuprl-staging/humaneval-py-mutants",
        "complexity_buckets": ["simple", "medium", "complex"],
        "repeats_per_function": REPEATS,
        "input_budget_per_method_per_repeat": INPUT_BUDGET,
        "half_budget_for_convergence_check": HALF_BUDGET,
        "alpha": 0.05,
        "seed_base": SEED_BASE,
        "protocol_reference_experiment": 2,
        "pynguin_search_time_seconds_per_attempt": PYNGUIN_SEARCH_TIME,
        "pynguin_max_attempts_per_repeat": PYNGUIN_MAX_ATTEMPTS,
        "pynguin_run_timeout_seconds": PYNGUIN_RUN_TIMEOUT_S,
        "call_timeout_seconds": CALL_TIMEOUT_S,
    },
    "library_check": {
        "pytest_imported": True,
        "pynguin_imported": True,
        "hypothesis_imported": True,
        "numpy_imported": True,
        "random_imported": True,
    },
    "dataset_inspection": {},
    "function_summaries": [],
    "aggregate": {},
    "stats": {},
    "sanity_checks": [],
    "input_convergence": {},
    "progress": {},
}
safe_write_output(result)

try:
    started = time.time()

    print("[1/10] Verifiëren datasetbeschikbaarheid...", flush=True)
    ds_name = result["experiment"]["external_dataset_candidate"]
    dataset_rows = []
    dataset_source = ""
    try:
        ds = load_dataset(ds_name, split="train")
        dataset_rows = [ds[i] for i in range(len(ds))]
        dataset_source = "huggingface"
        result["dataset_used"] = f"echt: {ds_name} (Hugging Face mutantdataset)"
        result["dataset_inspection"]["dataset_available"] = True
    except Exception as e:
        print(f"[WARN] Externe dataset niet beschikbaar: {e}", flush=True)
        dataset_rows = build_fallback_dataset()
        dataset_source = "fallback_synthetic"
        result["dataset_used"] = "synthetisch: fallback gegenereerde Python-functies met gezaaide mutaties"
        result["dataset_inspection"]["dataset_available"] = False
        result["deviations"].append({
            "spec_step": "1/2",
            "done_instead": "Fallbackdataset met automatisch gezaaide mutaties gebruikt.",
            "reason": "nuprl-staging/humaneval-py-mutants niet laadbaar tijdens run.",
        })

    mut_count = [len(r.get("mutants", [])) if isinstance(r.get("mutants", []), list) else 0 for r in dataset_rows]
    result["dataset_inspection"].update({
        "dataset_name": ds_name if dataset_source == "huggingface" else "fallback_generated",
        "dataset_source": dataset_source,
        "num_rows_total": int(len(dataset_rows)),
        "columns": list(dataset_rows[0].keys()) if dataset_rows else [],
        "functions_with_at_least_1_mutant_total": int(sum(1 for r in dataset_rows if isinstance(r.get("mutants", []), list) and len(r.get("mutants", [])) > 0)),
        "mutants_per_function_total": {
            "min": int(np.min(mut_count)) if mut_count else 0,
            "mean": float(np.mean(mut_count)) if mut_count else 0.0,
            "max": int(np.max(mut_count)) if mut_count else 0,
            "std": float(np.std(mut_count, ddof=1)) if len(mut_count) > 1 else 0.0,
        },
    })
    safe_write_output(result)

    print("[2/10] Compilatie en voorbereiden functies/mutanten...", flush=True)
    prepared, all_scores = [], []
    compile_error_count = 0

    for idx, row in enumerate(dataset_rows):
        try:
            if "correct" not in row or "mutants" not in row:
                compile_error_count += 1
                continue
            orig, fn_name = build_callable_from_src(row["correct"])
            if orig is None:
                compile_error_count += 1
                continue
            sig = inspect.signature(orig)
            if any(p.kind in (inspect.Parameter.VAR_POSITIONAL, inspect.Parameter.VAR_KEYWORD) for p in sig.parameters.values()):
                compile_error_count += 1
                continue
            anns = [p.annotation for p in sig.parameters.values()]
            tuple_strat = st.tuples(*[strategy_from_annotation(a) for a in anns])

            muts = []
            raw_mutants = row.get("mutants", []) if isinstance(row.get("mutants", []), list) else []
            for msrc in raw_mutants:
                mf, _ = build_callable_from_src(msrc)
                if mf is None:
                    continue
                sc = mutation_complexity_score(row["correct"], msrc)
                muts.append((mf, sc))
                all_scores.append(sc)

            if len(muts) == 0:
                continue

            prepared.append({
                "name": row.get("name", f"row_{idx}"),
                "function_name": fn_name,
                "source": row["correct"],
                "original_func": orig,
                "tuple_strategy": tuple_strat,
                "annotations": anns,
                "mutants_scored": muts,
                "num_mutants_raw": len(raw_mutants),
            })
        except Exception:
            compile_error_count += 1

    if len(prepared) == 0 or len(all_scores) == 0:
        raise RuntimeError("Geen benchmarkbare functies/mutanten beschikbaar.")

    q33, q66 = np.quantile(np.array(all_scores, dtype=float), [1 / 3, 2 / 3])
    for p in prepared:
        p["mutants_with_cat"] = [
            (mf, 0 if sc <= q33 else (1 if sc <= q66 else 2), float(sc))
            for mf, sc in p["mutants_scored"]
        ]

    result["dataset_inspection"].update({
        "prepared_functions_total": int(len(prepared)),
        "compile_error_functions": int(compile_error_count),
        "total_compilable_mutants": int(sum(len(p["mutants_scored"]) for p in prepared)),
        "q33_threshold": float(q33),
        "q66_threshold": float(q66),
    })
    safe_write_output(result)

    print("[3/10] Benchmark uitvoeren op ALLE voorbereide functies...", flush=True)
    obs_by_cat = {"simple": [], "medium": [], "complex": []}
    full_rates = {s: {c: [] for c in obs_by_cat} for s in ["hypothesis", "pynguin", "random", "coverage_mean"]}
    half_rates = {s: {c: [] for c in obs_by_cat} for s in ["hypothesis", "pynguin", "random", "coverage_mean"]}
    run_series = {s: {c: {r: [] for r in range(REPEATS)} for c in obs_by_cat} for s in ["hypothesis", "pynguin", "random", "coverage_mean"]}

    cov_h, cov_p, cov_r = [], [], []
    py_rc, py_inputs = [], []

    pattern_stability_per_function = {"hypothesis": [], "pynguin": [], "random": []}

    for f_idx, p in enumerate(prepared, start=1):
        f_start = time.time()
        orig, tuple_strat, anns = p["original_func"], p["tuple_strategy"], p["annotations"]
        muts = [(mf, cat) for (mf, cat, _sc) in p["mutants_with_cat"]]

        fh, fp, fr = [], [], []
        h_signatures, p_signatures, r_signatures = [], [], []

        for rep in range(REPEATS):
            rep_start = time.time()
            run_seed = SEED_BASE + f_idx * 1000 + rep

            h_in, h_cov = generate_hypothesis_inputs(orig, tuple_strat, INPUT_BUDGET, run_seed)
            p_in, p_cov, rcs = generate_pynguin_inputs(
                p["source"], p["function_name"], orig, INPUT_BUDGET, run_seed + 17,
                search_time=PYNGUIN_SEARCH_TIME,
                max_attempts=PYNGUIN_MAX_ATTEMPTS,
            )
            rng = random.Random(run_seed)
            r_in = [tuple(sanitize_value(random_value_from_annotation(a, rng)) for a in anns) for _ in range(INPUT_BUDGET)]

            rcov = set()
            for a in r_in:
                rcov.update(trace_lines_for_call(orig, a))
            r_cov = len(rcov)

            cov_h.append(h_cov)
            cov_p.append(p_cov)
            cov_r.append(r_cov)
            py_inputs.append(len(p_in))
            py_rc.extend(rcs)

            fh.append(h_cov)
            fp.append(p_cov)
            fr.append(r_cov)

            h_signatures.append(set(repr(x) for x in h_in))
            p_signatures.append(set(repr(x) for x in p_in))
            r_signatures.append(set(repr(x) for x in r_in))

            hk = detect_kills_full_and_half(orig, muts, h_in, min(HALF_BUDGET, len(h_in)))
            pk = detect_kills_full_and_half(orig, muts, p_in, min(HALF_BUDGET, len(p_in)) if len(p_in) > 0 else 0)
            rk = detect_kills_full_and_half(orig, muts, r_in, HALF_BUDGET)

            for cidx, cname in {0: "simple", 1: "medium", 2: "complex"}.items():
                t = hk[cidx]["total"]
                if t <= 0:
                    continue
                hf = hk[cidx]["k_full"] / t
                pf = pk[cidx]["k_full"] / t
                rf = rk[cidx]["k_full"] / t
                hh = hk[cidx]["k_half"] / t
                ph = pk[cidx]["k_half"] / t
                rh = rk[cidx]["k_half"] / t
                cf = (hf + pf) / 2.0
                ch = (hh + ph) / 2.0

                obs_by_cat[cname].append({
                    "unit_id": f"{p['name']}__r{rep + 1}",
                    "hypothesis": float(hf),
                    "pynguin": float(pf),
                    "random": float(rf),
                    "coverage_mean": float(cf),
                })

                for s, v in [("hypothesis", hf), ("pynguin", pf), ("random", rf), ("coverage_mean", cf)]:
                    full_rates[s][cname].append(float(v))
                    run_series[s][cname][rep].append(float(v))
                for s, v in [("hypothesis", hh), ("pynguin", ph), ("random", rh), ("coverage_mean", ch)]:
                    half_rates[s][cname].append(float(v))

            rep_dur = time.time() - rep_start
            print(
                f"  functie {f_idx}/{len(prepared)} rep {rep + 1}/{REPEATS} "
                f"tijd={rep_dur:.2f}s cov(H/P/R)={h_cov}/{p_cov}/{r_cov} "
                f"inputs(H/P/R)={len(h_in)}/{len(p_in)}/{len(r_in)}",
                flush=True,
            )

            result["progress"] = {
                "current_function_index": int(f_idx),
                "total_functions": int(len(prepared)),
                "current_repeat": int(rep + 1),
                "repeats": int(REPEATS),
                "elapsed_seconds": float(time.time() - started),
            }
            safe_write_output(result)

        for strat_name, sigs in [("hypothesis", h_signatures), ("pynguin", p_signatures), ("random", r_signatures)]:
            if len(sigs) >= 2:
                vals = [jaccard(a, b) for a, b in itertools.combinations(sigs, 2)]
                pattern_stability_per_function[strat_name].append(float(np.mean(vals)))
            elif len(sigs) == 1:
                pattern_stability_per_function[strat_name].append(1.0)
            else:
                pattern_stability_per_function[strat_name].append(0.0)

        result["function_summaries"].append({
            "function_id": p["name"],
            "function_name": p["function_name"],
            "num_mutants_raw": int(p["num_mutants_raw"]),
            "num_mutants_compilable": int(len(muts)),
            "mutants_per_complexity": {
                "simple": int(sum(c == 0 for _mf, c in muts)),
                "medium": int(sum(c == 1 for _mf, c in muts)),
                "complex": int(sum(c == 2 for _mf, c in muts)),
            },
            "mean_line_coverage_counts": {
                "hypothesis": float(np.mean(fh)) if fh else 0.0,
                "pynguin": float(np.mean(fp)) if fp else 0.0,
                "random": float(np.mean(fr)) if fr else 0.0,
            },
            "mean_input_pattern_jaccard_over_repeats": {
                "hypothesis": float(pattern_stability_per_function["hypothesis"][-1]),
                "pynguin": float(pattern_stability_per_function["pynguin"][-1]),
                "random": float(pattern_stability_per_function["random"][-1]),
            },
            "function_runtime_seconds": float(time.time() - f_start),
        })
        safe_write_output(result)
        gc.collect()

    print("[4/10] Aggregatie + statistiek...", flush=True)
    per_complexity = {}
    for cname in ["simple", "medium", "complex"]:
        per_complexity[cname] = {}
        for s in ["hypothesis", "pynguin", "coverage_mean", "random"]:
            vals = np.array(full_rates[s][cname], dtype=float)
            per_complexity[cname][s] = {
                "n_observations": int(len(vals)),
                "mean_kill_rate": float(np.mean(vals)) if len(vals) else 0.0,
                "std_kill_rate": float(np.std(vals, ddof=1)) if len(vals) > 1 else 0.0,
            }

    result["aggregate"] = {
        "n_functions_benchmarked": int(len(prepared)),
        "total_function_repeat_observations": int(sum(len(v) for v in obs_by_cat.values())),
        "per_complexity": per_complexity,
    }

    pvals = {}
    tests_out = {}
    for cname in ["simple", "medium", "complex"]:
        rows = obs_by_cat[cname]
        h = np.array([r["hypothesis"] for r in rows], dtype=float)
        p_ = np.array([r["pynguin"] for r in rows], dtype=float)
        r = np.array([r["random"] for r in rows], dtype=float)
        c = np.array([r["coverage_mean"] for r in rows], dtype=float)

        if len(rows) >= 2:
            th = stats.ttest_rel(h, r)
            tp = stats.ttest_rel(p_, r)
            tc = stats.ttest_rel(c, r)
        else:
            th = tp = tc = type("obj", (), {"statistic": np.nan, "pvalue": np.nan})()

        tests_out[cname] = {
            "n_paired": int(len(rows)),
            "hypothesis_vs_random": {
                "t_statistic": float(th.statistic) if np.isfinite(th.statistic) else None,
                "p_value": float(th.pvalue) if np.isfinite(th.pvalue) else None,
                "mean_diff": float(np.mean(h - r)) if len(rows) else None,
                "paired_cohens_d": paired_d(h - r) if len(rows) else None,
            },
            "pynguin_vs_random": {
                "t_statistic": float(tp.statistic) if np.isfinite(tp.statistic) else None,
                "p_value": float(tp.pvalue) if np.isfinite(tp.pvalue) else None,
                "mean_diff": float(np.mean(p_ - r)) if len(rows) else None,
                "paired_cohens_d": paired_d(p_ - r) if len(rows) else None,
            },
            "coverage_mean_vs_random": {
                "t_statistic": float(tc.statistic) if np.isfinite(tc.statistic) else None,
                "p_value": float(tc.pvalue) if np.isfinite(tc.pvalue) else None,
                "mean_diff": float(np.mean(c - r)) if len(rows) else None,
                "paired_cohens_d": paired_d(c - r) if len(rows) else None,
            },
        }

        pvals[f"{cname}:hypothesis_vs_random"] = tests_out[cname]["hypothesis_vs_random"]["p_value"]
        pvals[f"{cname}:pynguin_vs_random"] = tests_out[cname]["pynguin_vs_random"]["p_value"]
        pvals[f"{cname}:coverage_mean_vs_random"] = tests_out[cname]["coverage_mean_vs_random"]["p_value"]

    def trend_for_strategy(strategy_name):
        uplift = {}
        for cname in ["simple", "medium", "complex"]:
            svals = np.array(full_rates[strategy_name][cname], dtype=float)
            rvals = np.array(full_rates["random"][cname], dtype=float)
            if len(svals) and len(rvals):
                n = min(len(svals), len(rvals))
                uplift[cname] = float(np.mean(svals[:n] - rvals[:n]))
            else:
                uplift[cname] = None
        if all(uplift[c] is not None for c in ["simple", "medium", "complex"]):
            lr = stats.linregress(np.array([1.0, 2.0, 3.0]), np.array([uplift["simple"], uplift["medium"], uplift["complex"]]))
            return {
                "uplift_by_complexity": uplift,
                "linear_slope": float(lr.slope),
                "r_value": float(lr.rvalue),
                "p_value": float(lr.pvalue),
            }
        return {"uplift_by_complexity": uplift, "linear_slope": None, "r_value": None, "p_value": None}

    result["stats"] = {
        "paired_t_tests_per_complexity": tests_out,
        "holm_correction_all_comparisons": holm_correction(pvals, alpha=0.05),
        "trend_analysis": {
            "hypothesis_vs_random": trend_for_strategy("hypothesis"),
            "pynguin_vs_random": trend_for_strategy("pynguin"),
            "coverage_mean_vs_random": trend_for_strategy("coverage_mean"),
        },
    }

    print("[5/10] Sanity checks + convergentieanalyse...", flush=True)
    rand_all = np.array([v for c in ["simple", "medium", "complex"] for v in full_rates["random"][c]], dtype=float)
    result["sanity_checks"].append({
        "name": "random_baseline_detects_nonzero_faults",
        "passes": bool(len(rand_all) > 0 and np.mean(rand_all) > 0.01),
        "mean_random_kill_rate": float(np.mean(rand_all)) if len(rand_all) else None,
    })

    mean_cov_h = float(np.mean(cov_h)) if cov_h else 0.0
    mean_cov_p = float(np.mean(cov_p)) if cov_p else 0.0
    mean_cov_r = float(np.mean(cov_r)) if cov_r else 0.0
    result["sanity_checks"].append({
        "name": "coverage_guided_has_nontrivial_coverage",
        "passes": bool((mean_cov_h > 0 or mean_cov_p > 0) and mean_cov_r > 0),
        "mean_coverage_lines_hypothesis": mean_cov_h,
        "mean_coverage_lines_pynguin": mean_cov_p,
        "mean_coverage_lines_random": mean_cov_r,
    })

    for s in ["hypothesis", "pynguin", "random", "coverage_mean"]:
        gains = []
        for cname in ["simple", "medium", "complex"]:
            f = np.array(full_rates[s][cname], float)
            h = np.array(half_rates[s][cname], float)
            if len(f) and len(h):
                gains.append(float(np.mean(f - h)))
        result["sanity_checks"].append({
            "name": f"full_budget_not_worse_than_half_{s}",
            "passes": bool((len(gains) == 0) or (np.mean(gains) >= -1e-9)),
            "mean_gain_full_minus_half": float(np.mean(gains)) if gains else None,
        })

    succ = [x for x in py_rc if x == 0]
    result["sanity_checks"].append({
        "name": "pynguin_runs_return_success_codes",
        "passes": bool(len(py_rc) > 0 and (len(succ) / len(py_rc) >= 0.7)),
        "success_fraction": float(len(succ) / len(py_rc)) if py_rc else None,
    })

    pattern_stability = {}
    for s in ["hypothesis", "pynguin", "random"]:
        vals = np.array(pattern_stability_per_function[s], dtype=float)
        pattern_stability[s] = {
            "n_functions": int(len(vals)),
            "mean_pairwise_jaccard_over_repeats": float(np.mean(vals)) if len(vals) else None,
            "std_pairwise_jaccard_over_repeats": float(np.std(vals, ddof=1)) if len(vals) > 1 else 0.0,
        }

    result["sanity_checks"].append({
        "name": "input_pattern_stability_measured",
        "passes": bool(all(pattern_stability[s]["n_functions"] > 0 for s in pattern_stability)),
        "pattern_stability_summary": pattern_stability,
    })

    conv = {}
    for s in ["hypothesis", "pynguin", "random", "coverage_mean"]:
        conv[s] = {}
        for cname in ["simple", "medium", "complex"]:
            f = np.array(full_rates[s][cname], float)
            h = np.array(half_rates[s][cname], float)
            conv[s][cname] = {
                "n_observations": int(len(f)),
                "mean_half_budget_kill_rate": float(np.mean(h)) if len(h) else None,
                "mean_full_budget_kill_rate": float(np.mean(f)) if len(f) else None,
                "mean_gain_full_minus_half": float(np.mean(f - h)) if len(f) else None,
                "run_series_mean_by_repeat": [
                    float(np.mean(np.array(run_series[s][cname][r], float))) if len(run_series[s][cname][r]) else None
                    for r in range(REPEATS)
                ],
            }
    result["input_convergence"] = {
        "budget_convergence": conv,
        "input_pattern_stability": pattern_stability,
    }

    result["pynguin_diagnostics"] = {
        "mean_inputs_per_run": float(np.mean(py_inputs)) if py_inputs else 0.0,
        "std_inputs_per_run": float(np.std(py_inputs, ddof=1)) if len(py_inputs) > 1 else 0.0,
        "min_inputs_per_run": int(np.min(py_inputs)) if py_inputs else 0,
        "max_inputs_per_run": int(np.max(py_inputs)) if py_inputs else 0,
    }

    passes = [bool(x.get("passes", False)) for x in result["sanity_checks"]]
    result["validity"] = {
        "all_sanity_checks_pass": bool(all(passes)) if passes else False,
        "n_sanity_checks": int(len(passes)),
        "n_passed": int(sum(passes)),
    }

    slope = result["stats"].get("trend_analysis", {}).get("coverage_mean_vs_random", {}).get("linear_slope", None)
    pval = result["stats"].get("trend_analysis", {}).get("coverage_mean_vs_random", {}).get("p_value", None)
    if slope is None or pval is None:
        judgement = "inconclusive"
    elif slope > 0 and pval < 0.05:
        judgement = "supported"
    elif slope <= 0:
        judgement = "not_supported"
    else:
        judgement = "inconclusive"
    result["hypothesis_assessment"] = {
        "hypothesis": "Coverage-guided input generation's fault detection effectiveness increases with mutation complexity versus random.",
        "judgement": judgement,
        "trend_slope": slope,
        "trend_p_value": pval,
    }

    if dataset_source != "huggingface":
        result["warnings"].append("Fallbackdataset gebruikt; resultaten zijn minder direct vergelijkbaar met Humaneval-mutants.")
    result["warnings"].append("Mutatiecomplexiteit is benaderd via codeverschil-score (proxy), niet via extern gevalideerde complexiteitstaxonomie.")
    result["warnings"].append("Analyse gebruikt één mutantdataset; generaliseerbaarheid naar andere codebases kan beperkt zijn.")

    result["progress"] = {
        "status": "completed",
        "elapsed_seconds": float(time.time() - started),
    }

    safe_write_output(result)
    safe_make_plot(result)
    print(f"Klaar in {time.time() - started:.1f}s", flush=True)

except Exception as e:
    result.setdefault("warnings", []).append(f"FATALE FOUT: {type(e).__name__}: {e}")
    result["traceback"] = traceback.format_exc()
    result["progress"] = {"status": "failed", "elapsed_seconds": float(time.time() - started) if 'started' in locals() else None}
    safe_write_output(result)
    safe_make_plot(result)
    print(traceback.format_exc(), flush=True)

```
