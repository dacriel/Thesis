# Eenheid 26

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

**Hypothese:** Utilizing multiple coverage-guided input generation strategies in conjunction yields a higher fault detection rate than using a single strategy alone on the same dataset.

**Onderzoeksvraag:** Does utilizing multiple coverage-guided input generation strategies in conjunction yield a higher fault detection rate than using a single strategy alone on the same dataset?

**Uitvoering geslaagd:** True (pogingen: 1)

## Specificatie: stappen

1. 1. Verifieer dat een dataset met gestandaardiseerde Python functies met gezaaide fouten beschikbaar is op bijvoorbeeld de Hugging Face dataset repository en download de dataset. Indien niet beschikbaar, val terug op een set van zelf-gegenereerde Python functies met een consistent complexiteitsniveau, door gebruik te maken van vooraf bepaalde complexe patroon.
2. 2. Laad de dataset van Python functies inclusief hun gezaaide fouten.
3. 3. Definieer meerdere coverage-guided input-generatie strategieën. Gebruik 'hypothesis' voor een strategie en 'pynguin' voor een tweede strategie.
4. 4. Genereer inputs voor elke functie in de dataset met behulp van de individuele strategieën ('hypothesis' en 'pynguin'), en vervolgens in combinatie.
5. 5. Voer de gegenereerde inputs uit op de functies en meet het aantal gedetecteerde fouten (mutants) voor elke individuele strategie en hun combinatie.
6. 6. Herhaal elke test minimaal 10 keer per functie om variabiliteit te verminderen. Hanteer hetzelfde inputbudget en gebruik consistent dezelfde random seed basis als experiment 1.
7. 7. Gebruik een gepaarde t-test en eventueel een Holm-correctie voor meerdere vergelijkingen om het effect van de gecombineerde strategieën tegen de individuele te analyseren, met een alpha van 0.05.
8. 8. Controleer dat de baseline (random method) met redelijke kansen op fouten detectie scoort en dat de input generatie technieken convergent gedrag vertonen door validatie van consistentie in repetitieve runs.
9. 9. Rapporteer het gemiddelde aantal fouten dat werd gedetecteerd door elke techniek, inclusief de spreiding (standaardafwijking), vergelijking tussen methoden, en de resultaten van de statistische toets.

**Verwachte output:** The experiment will produce a comparison of fault detection rates between individual coverage-guided techniques and their combination. It will demonstrate the effectiveness of combining methods versus using them independently. Statistical significance of the findings will be reported with mean and standard deviation values.

**Dataset (motivatie):** The hypothesis explicitly concerns the detection of seeded faults in predefined Python functions. Synthetic data may not replicate the intricacies and fault patterns found in real-world datasets, making an external dataset necessary.

## Output (output.json, lange lijsten ingekort)

```json
{"dataset_used": "echt: nuprl-staging/humaneval-py-mutants (Hugging Face, gestandaardiseerde Python functies met mutants)", "deviations": [], "warnings": ["Pynguin subprocess timeouts traden op in 50/1400 runs; die runs gebruikten mogelijk minder of geen pynguin-inputs."], "experiment": {"research_question": "Does utilizing multiple coverage-guided input generation strategies in conjunction yield a higher fault detection rate than using a single strategy alone on the same dataset?", "hypothesis": "Utilizing multiple coverage-guided input generation strategies in conjunction yields a higher fault detection rate than using a single strategy alone on the same dataset.", "protocol_reference_experiment": 1, "strategies": ["random_baseline", "hypothesis_coverage_guided", "pynguin_testsuite_generation_coverage_guided", "combined_hypothesis_plus_pynguin"], "repeats_per_function": 10, "input_budget_per_method_per_repeat": 20, "half_budget_for_convergence_check": 10, "timeout_per_call_seconds": 0.1, "pynguin_maximum_search_time_seconds": 1, "pynguin_wall_timeout_seconds": 6, "pynguin_algorithm": "DYNAMOSA", "alpha": 0.05, "seed_base": 20261104}, "library_check": {"pytest_imported": true, "hypothesis_imported": true, "pynguin_imported": true, "numpy_imported": true, "random_imported": true}, "dataset_inspection": {"dataset_name": "nuprl-staging/humaneval-py-mutants", "num_rows_total": 141, "columns": ["name", "language", "tests", "... (5 van 8 items weggelaten)"], "functions_with_at_least_1_mutant": 140, "mutants_per_function": {"min": 0, "mean": 4.0993, "max": 8, "std": 1.9431}, "approx_complexity": {"min": 1, "mean": 3.7447, "max": 16, "std": 2.5813, "histogram": {"1": 20, "2": 30, "3": 22, "4": 32, "5": 17, "6": 8, "7": 4, "8": 2, "9": 1, "11": 1, "12": 1, "14": 1, "15": 1, "16": 1}}}, "function_results": [{"function_id": "HumanEval_76_is_simple_power", "function_name": "is_simple_power", "status": "ok", "compile_error": null, "approx_complexity": 4, "num_mutants_raw": 7, "num_mutants_compilable": 7, "hypothesis_kills": [7, 7, 7, "... (7 van 10 items weggelaten; mean=7.0, min=7, max=7)"], "pynguin_kills": [7, 6, 7, "... (7 van 10 items weggelaten; mean=6.4, min=6, max=7)"], "combination_kills": [7, 7, 7, "... (7 van 10 items weggelaten; mean=7.0, min=7, max=7)"], "random_kills": [7, 5, 2, "... (7 van 10 items weggelaten; mean=3.9, min=2, max=7)"], "hypothesis_unique_line_counts": [2, 3, 3, "... (7 van 10 items weggelaten; mean=2.4, min=2, max=3)"], "pynguin_unique_line_counts": [3, 3, 3, "... (7 van 10 items weggelaten; mean=3.0, min=3, max=3)"], "combination_unique_line_counts": [3, 3, 3, "... (7 van 10 items weggelaten; mean=3.0, min=3, max=3)"], "random_unique_line_counts": [3, 3, 2, "... (7 van 10 items weggelaten; mean=2.6, min=2, max=3)"], "hypothesis_half_budget_kills": [7, 7, 7, "... (7 van 10 items weggelaten; mean=7.0, min=7, max=7)"], "pynguin_half_budget_kills": [7, 6, 7, "... (7 van 10 items weggelaten; mean=6.4, min=6, max=7)"], "combination_half_budget_kills": [7, 7, 7, "... (7 van 10 items weggelaten; mean=7.0, min=7, max=7)"], "random_half_budget_kills": [7, 5, 2, "... (7 van 10 items weggelaten; mean=3.8, min=2, max=7)"], "pynguin_inputs_count": [20, 20, 20, "... (7 van 10 items weggelaten; mean=20.0, min=20, max=20)"], "combination_source_counts": [{"hypothesis": 19, "pynguin": 1}, {"hypothesis": 20, "pynguin": 0}, {"hypothesis": 20, "pynguin": 0}, "... (7 van 10 items weggelaten)"], "pynguin_meta": [{"elapsed_s": 1.8027, "timed_out": false, "returncode": 0, "test_file_exists": true, "n_recorded_raw": 504}, {"elapsed_s": 1.2627, "timed_out": false, "returncode": 0, "test_file_exists": true, "n_recorded_raw": 7}, {"elapsed_s": 1.2155, "timed_out": false, "returncode": 0, "test_file_exists": true, "n_recorded_raw": 6}, "... (7 van 10 items weggelaten)"], "hypothesis_mean": 7.0, "hypothesis_std": 0.0, "pynguin_mean": 6.4, "pynguin_std": 0.5164, "combination_mean": 7.0, "combination_std": 0.0, "random_mean": 3.9, "random_std": 2.1318, "mean_delta_combination_minus_hypothesis": 0.0, "mean_delta_combination_minus_pynguin": 0.6, "mean_delta_combination_minus_random": 3.1}, {"function_id": "HumanEval_3_below_zero", "function_name": "below_zero", "status": "ok", "compile_error": null, "approx_complexity": 3, "num_mutants_raw": 3, "num_mutants_compilable": 3, "hypothesis_kills": [3, 3, 3, "... (7 van 10 items weggelaten; mean=3.0, min=3, max=3)"], "pynguin_kills": [1, 2, 2, "... (7 van 10 items weggelaten; mean=1.8, min=1, max=3)"], "combination_kills": [3, 3, 3, "... (7 van 10 items weggelaten; mean=3.0, min=3, max=3)"], "random_kills": [2, 2, 2, "... (7 van 10 items weggelaten; mean=2.2, min=2, max=3)"], "hypothesis_unique_line_counts": [6, 6, 6, "... (7 van 10 items weggelaten; mean=6.0, min=6, max=6)"], "pynguin_unique_line_counts": [6, 6, 6, "... (7 van 10 items weggelaten; mean=6.0, min=6, max=6)"], "combination_unique_line_counts": [6, 6, 6, "... (7 van 10 items weggelaten; mean=6.0, min=6, max=6)"], "random_unique_line_counts": [6, 6, 6, "... (7 van 10 items weggelaten; mean=6.0, min=6, max=6)"], "hypothesis_half_budget_kills": [3, 3, 3, "... (7 van 10 items weggelaten; mean=3.0, min=3, max=3)"], "pynguin_half_budget_kills": [1, 2, 2, "... (7 van 10 items weggelaten; mean=1.8, min=1, max=3)"], "combination_half_budget_kills": [3, 3, 3, "... (7 van 10 items weggelaten; mean=3.0, min=3, max=3)"], "random_half_budget_kills": [2, 2, 2, "... (7 van 10 items weggelaten; mean=2.1, min=2, max=3)"], "pynguin_inputs_count": [20, 20, 20, "... (7 van 10 items weggelaten; mean=20.0, min=20, max=20)"], "combination_source_counts": [{"hypothesis": 20, "pynguin": 0}, {"hypothesis": 20, "pynguin": 0}, {"hypothesis": 20, "pynguin": 0}, "... (7 van 10 items weggelaten)"], "pynguin_meta": [{"elapsed_s": 1.2183, "timed_out": false, "returncode": 0, "test_file_exists": true, "n_recorded_raw": 7}, {"elapsed_s": 1.1873, "timed_out": false, "returncode": 0, "test_file_exists": true, "n_recorded_raw": 5}, {"elapsed_s": 1.1847, "timed_out": false, "returncode": 0, "test_file_exists": true, "n_recorded_raw": 3}, "... (7 van 10 items weggelaten)"], "hypothesis_mean": 3.0, "hypothesis_std": 0.0, "pynguin_mean": 1.8, "pynguin_std": 0.6325, "combination_mean": 3.0, "combination_std": 0.0, "random_mean": 2.2, "random_std": 0.4216, "mean_delta_combination_minus_hypothesis": 0.0, "mean_delta_combination_minus_pynguin": 1.2, "mean_delta_combination_minus_random": 0.8}, {"function_id": "HumanEval_122_add_elements", "function_name": "add_elements", "status": "ok", "compile_error": null, "approx_complexity": 5, "num_mutants_raw": 4, "num_mutants_compilable": 4, "hypothesis_kills": [4, 4, 4, "... (7 van 10 items weggelaten; mean=4.0, min=4, max=4)"], "pynguin_kills": [4, 4, 4, "... (7 van 10 items weggelaten; mean=4.0, min=4, max=4)"], "combination_kills": [4, 4, 4, "... (7 van 10 items weggelaten; mean=4.0, min=4, max=4)"], "random_kills": [4, 4, 4, "... (7 van 10 items weggelaten; mean=3.9, min=3, max=4)"], "hypothesis_unique_line_counts": [3, 3, 3, "... (7 van 10 items weggelaten; mean=3.0, min=3, max=3)"], "pynguin_unique_line_counts": [3, 3, 3, "... (7 van 10 items weggelaten; mean=3.0, min=3, max=3)"], "combination_unique_line_counts": [3, 3, 3, "... (7 van 10 items weggelaten; mean=3.0, min=3, max=3)"], "random_unique_line_counts": [3, 3, 3, "... (7 van 10 items weggelaten; mean=3.0, min=3, max=3)"], "hypothesis_half_budget_kills": [4, 4, 4, "... (7 van 10 items weggelaten; mean=4.0, min=4, max=4)"], "pynguin_half_budget_kills": [4, 4, 4, "... (7 van 10 items weggelaten; mean=4.0, min=4, max=4)"], "combination_half_budget_kills": [4, 4, 4, "... (7 van 10 items weggelaten; mean=4.0, min=4, max=4)"], "random_half_budget_kills": [4, 4, 4, "... (7 van 10 items weggelaten; mean=3.6, min=2, max=4)"], "pynguin_inputs_count": [20, 20, 20, "... (7 van 10 items weggelaten; mean=20.0, min=20, max=20)"], "combination_source_counts": [{"hypothesis": 20, "pynguin": 0}, {"hypothesis": 20, "pynguin": 0}, {"hypothesis": 20, "pynguin": 0}, "... (7 van 10 items weggelaten)"], "pynguin_meta": [{"elapsed_s": 2.2116, "timed_out": false, "returncode": 0, "test_file_exists": true, "n_recorded_raw": 2}, {"elapsed_s": 2.231, "timed_out": false, "returncode": 0, "test_file_exists": true, "n_recorded_raw": 3}, {"elapsed_s": 2.2214, "timed_out": false, "returncode": 0, "test_file_exists": true, "n_recorded_raw": 3}, "... (7 van 10 items weggelaten)"], "hypothesis_mean": 4.0, "hypothesis_std": 0.0, "pynguin_mean": 4.0, "pynguin_std": 0.0, "combination_mean": 4.0, "combination_std": 0.0, "random_mean": 3.9, "random_std": 0.3162, "mean_delta_combination_minus_hypothesis": 0.0, "mean_delta_combination_minus_pynguin": 0.0, "mean_delta_combination_minus_random": 0.1}, "... (138 van 141 items weggelaten)"], "aggregate": {"n_paired_observations": 1400, "n_functions_total_dataset": 141, "n_functions_benchmarked": 140, "mean_detected_faults": {"hypothesis": 3.7136, "pynguin": 0.9257, "combination": 3.7543, "random": 3.5036}, "std_detected_faults": {"hypothesis": 1.8962, "pynguin": 1.7727, "combination": 1.8824, "random": 1.8916}, "mean_differences": {"combination_minus_hypothesis": 0.0407, "combination_minus_pynguin": 2.8286, "combination_minus_random": 0.2507}}, "statistics": {"paired_t_tests_observation_level": {"alpha": 0.05, "combination_vs_hypothesis": {"t_statistic": 5.4657, "p_value": 0.0}, "combination_vs_pynguin": {"t_statistic": 47.1232, "p_value": 0.0}, "combination_vs_random": {"t_statistic": 11.6764, "p_value": 0.0}}, "holm_correction": {"combination_vs_pynguin": {"raw_p": 0.0, "holm_threshold": 0.0167, "holm_adjusted_p": 0.0, "significant_after_holm": true}, "combination_vs_random": {"raw_p": 0.0, "holm_threshold": 0.025, "holm_adjusted_p": 0.0, "significant_after_holm": true}, "combination_vs_hypothesis": {"raw_p": 0.0, "holm_threshold": 0.05, "holm_adjusted_p": 0.0, "significant_after_holm": true}}, "paired_t_tests_function_level": {"n_functions": 140, "combination_vs_hypothesis": {"t_statistic": 2.2962, "p_value": 0.0232}, "combination_vs_pynguin": {"t_statistic": 15.3396, "p_value": 0.0}, "combination_vs_random": {"t_statistic": 4.8073, "p_value": 0.0}}}, "input_convergence": {"half_budget_gain_mean": {"hypothesis": 0.1114, "pynguin": 0.005, "combination": 0.0879, "random": 0.1814}, "repeat_drift_mean_second_minus_first_half": {"hypothesis": 0.0043, "pynguin": -0.0143, "combination": -0.0057, "random": 0.0157}, "pynguin_nonempty_input_rate": 0.2721, "pynguin_timeout_rate": 0.0357}, "sanity_checks": [{"name": "random_baseline_detects_faults_above_zero", "passes": true, "value": 3.5036}, {"name": "combined_not_worse_than_best_single_on_average", "passes": true, "means": {"hypothesis": 3.7136, "pynguin": 0.9257, "combination": 3.7543, "random": 3.5036}}, {"name": "pynguin_often_produces_nonempty_inputs", "passes": false, "value": 0.2721}, {"name": "full_budget_not_worse_than_half_for_guided_mean", "passes": true, "half_budget_gain_mean": {"hypothesis": 0.1114, "pynguin": 0.005, "combination": 0.0879, "random": 0.1814}}]}
```

## Stdout (laatste 3000 tekens)

```
10 | kills H/P/C/R=2/0/2/2 | lines H/P/C/R=1/0/1/1 | py_inputs=0 | py_to=False
    rep 3/10 | kills H/P/C/R=2/0/2/2 | lines H/P/C/R=1/0/1/1 | py_inputs=0 | py_to=False
    rep 4/10 | kills H/P/C/R=2/0/2/2 | lines H/P/C/R=1/0/1/1 | py_inputs=0 | py_to=False
    rep 5/10 | kills H/P/C/R=2/0/2/2 | lines H/P/C/R=1/0/1/1 | py_inputs=0 | py_to=False
    rep 6/10 | kills H/P/C/R=2/0/2/2 | lines H/P/C/R=1/0/1/1 | py_inputs=0 | py_to=False
    rep 7/10 | kills H/P/C/R=2/0/2/2 | lines H/P/C/R=1/0/1/1 | py_inputs=0 | py_to=False
    rep 8/10 | kills H/P/C/R=2/0/2/2 | lines H/P/C/R=1/0/1/1 | py_inputs=0 | py_to=False
    rep 9/10 | kills H/P/C/R=2/0/2/2 | lines H/P/C/R=1/0/1/1 | py_inputs=0 | py_to=False
    rep 10/10 | kills H/P/C/R=2/0/2/2 | lines H/P/C/R=1/0/1/1 | py_inputs=0 | py_to=False
  ...functie klaar; voortgang 139/141 in 38.87 min
  Functie 140/141: HumanEval_88_sort_array | mutants=5
    rep 1/10 | kills H/P/C/R=5/0/5/5 | lines H/P/C/R=7/0/7/7 | py_inputs=0 | py_to=False
    rep 2/10 | kills H/P/C/R=5/0/5/5 | lines H/P/C/R=7/0/7/7 | py_inputs=0 | py_to=False
    rep 3/10 | kills H/P/C/R=4/0/4/5 | lines H/P/C/R=7/0/7/7 | py_inputs=0 | py_to=False
    rep 4/10 | kills H/P/C/R=5/0/5/5 | lines H/P/C/R=7/0/7/7 | py_inputs=0 | py_to=False
    rep 5/10 | kills H/P/C/R=5/0/5/5 | lines H/P/C/R=7/0/7/7 | py_inputs=0 | py_to=False
    rep 6/10 | kills H/P/C/R=5/0/5/5 | lines H/P/C/R=7/0/7/7 | py_inputs=0 | py_to=False
    rep 7/10 | kills H/P/C/R=5/0/5/5 | lines H/P/C/R=7/0/7/7 | py_inputs=0 | py_to=False
    rep 8/10 | kills H/P/C/R=5/0/5/5 | lines H/P/C/R=7/0/7/7 | py_inputs=0 | py_to=False
    rep 9/10 | kills H/P/C/R=5/0/5/5 | lines H/P/C/R=7/0/7/7 | py_inputs=0 | py_to=False
    rep 10/10 | kills H/P/C/R=5/0/5/5 | lines H/P/C/R=7/0/7/7 | py_inputs=0 | py_to=False
  ...functie klaar; voortgang 140/141 in 39.06 min
  Functie 141/141: HumanEval_94_skjkasdkd | mutants=4
    rep 1/10 | kills H/P/C/R=4/0/4/4 | lines H/P/C/R=5/0/5/5 | py_inputs=0 | py_to=False
    rep 2/10 | kills H/P/C/R=4/0/4/4 | lines H/P/C/R=5/0/5/5 | py_inputs=0 | py_to=False
    rep 3/10 | kills H/P/C/R=4/0/4/4 | lines H/P/C/R=5/0/5/5 | py_inputs=0 | py_to=False
    rep 4/10 | kills H/P/C/R=4/0/4/4 | lines H/P/C/R=5/0/5/5 | py_inputs=0 | py_to=False
    rep 5/10 | kills H/P/C/R=4/0/4/4 | lines H/P/C/R=5/0/5/5 | py_inputs=0 | py_to=False
    rep 6/10 | kills H/P/C/R=4/0/4/4 | lines H/P/C/R=5/0/5/5 | py_inputs=0 | py_to=False
    rep 7/10 | kills H/P/C/R=4/0/4/4 | lines H/P/C/R=5/0/5/5 | py_inputs=0 | py_to=False
    rep 8/10 | kills H/P/C/R=4/0/4/4 | lines H/P/C/R=5/0/5/5 | py_inputs=0 | py_to=False
    rep 9/10 | kills H/P/C/R=4/0/4/4 | lines H/P/C/R=5/0/5/5 | py_inputs=0 | py_to=False
    rep 10/10 | kills H/P/C/R=4/0/4/4 | lines H/P/C/R=5/0/5/5 | py_inputs=0 | py_to=False
  ...functie klaar; voortgang 141/141 in 39.25 min
[7/9] Statistische analyse: paired t-test + Holm-correctie...
[8/9] Sanity checks + convergentiecontrole...
[9/9] Resultaten en visualisatie wegschrijven...
Klaar.

```

## Code

```python
import os
import io
import re
import ast
import json
import sys
import time
import copy
import signal
import random
import inspect
import typing
import traceback
import contextlib
import tempfile
import subprocess
import importlib.util

import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
from datasets import load_dataset
from hypothesis import given, settings, strategies as st, Phase, HealthCheck, target, seed as hyp_seed
import pytest  # required
import pynguin  # required

OUTPUT_PATH = "/app/output.json"
PLOT_PATH = "/app/plot.png"

# Experiment settings
REPEATS = 10
INPUT_BUDGET = 20
HALF_BUDGET = 10
TIMEOUT_CALL_S = 0.1
PYNGUIN_SEARCH_TIME_S = 1
PYNGUIN_WALL_TIMEOUT_S = 6
SEED_BASE = 20261104
ALPHA = 0.05


result = {
    "dataset_used": "",
    "deviations": [],
    "warnings": [],
    "experiment": {
        "research_question": "Does utilizing multiple coverage-guided input generation strategies in conjunction yield a higher fault detection rate than using a single strategy alone on the same dataset?",
        "hypothesis": "Utilizing multiple coverage-guided input generation strategies in conjunction yields a higher fault detection rate than using a single strategy alone on the same dataset.",
        "protocol_reference_experiment": 1,
        "strategies": [
            "random_baseline",
            "hypothesis_coverage_guided",
            "pynguin_testsuite_generation_coverage_guided",
            "combined_hypothesis_plus_pynguin",
        ],
        "repeats_per_function": REPEATS,
        "input_budget_per_method_per_repeat": INPUT_BUDGET,
        "half_budget_for_convergence_check": HALF_BUDGET,
        "timeout_per_call_seconds": TIMEOUT_CALL_S,
        "pynguin_maximum_search_time_seconds": PYNGUIN_SEARCH_TIME_S,
        "pynguin_wall_timeout_seconds": PYNGUIN_WALL_TIMEOUT_S,
        "pynguin_algorithm": "DYNAMOSA",
        "alpha": ALPHA,
        "seed_base": SEED_BASE,
    },
    "library_check": {
        "pytest_imported": True,
        "hypothesis_imported": True,
        "pynguin_imported": True,
        "numpy_imported": True,
        "random_imported": True,
    },
    "dataset_inspection": {},
    "function_results": [],
    "aggregate": {},
    "statistics": {},
    "input_convergence": {},
    "sanity_checks": [],
}


def safe_write_output():
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"[WARN] schrijven output mislukt: {e}")


def safe_plot():
    try:
        agg = result.get("aggregate", {})
        means = agg.get("mean_detected_faults", {})
        stds = agg.get("std_detected_faults", {})
        if not means:
            plt.figure(figsize=(7, 4))
            plt.text(0.05, 0.5, "Geen aggregate resultaten beschikbaar", fontsize=11)
            plt.axis("off")
            plt.tight_layout()
            plt.savefig(PLOT_PATH, dpi=140)
            plt.close()
            return

        labels = ["random", "hypothesis", "pynguin", "combination"]
        vals = [float(means.get(k, 0.0)) for k in labels]
        errs = [float(stds.get(k, 0.0)) for k in labels]

        plt.figure(figsize=(8, 4.8))
        x = np.arange(len(labels))
        plt.bar(x, vals, yerr=errs, capsize=4, color=["#8c8c8c", "#1f77b4", "#ff7f0e", "#2ca02c"])
        plt.xticks(x, labels)
        plt.ylabel("Gemiddeld # gedetecteerde mutants")
        plt.title("Fault-detectie per inputgeneratiestrategie")
        plt.tight_layout()
        plt.savefig(PLOT_PATH, dpi=150)
        plt.close()
    except Exception as e:
        print(f"[WARN] plot maken mislukt: {e}")


class _TimeOutExc(Exception):
    pass


def timeout_call(func, args, timeout_s=0.1):
    def _handler(signum, frame):
        raise _TimeOutExc()

    old = signal.getsignal(signal.SIGALRM)
    signal.signal(signal.SIGALRM, _handler)
    signal.setitimer(signal.ITIMER_REAL, timeout_s)
    try:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            val = func(*copy.deepcopy(args))
        return ("ok", val)
    except _TimeOutExc:
        return ("exc", "TimeoutError")
    except Exception as e:
        return ("exc", type(e).__name__)
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, old)


def timeout_run_callable(callable_no_args, timeout_s=0.5):
    def _handler(signum, frame):
        raise _TimeOutExc()

    old = signal.getsignal(signal.SIGALRM)
    signal.signal(signal.SIGALRM, _handler)
    signal.setitimer(signal.ITIMER_REAL, timeout_s)
    try:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            callable_no_args()
        return "ok"
    except Exception as e:
        return type(e).__name__
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, old)


def extract_expected_name(row_name):
    m = re.match(r"HumanEval_\d+_(.*)", str(row_name))
    return m.group(1) if m else None


def first_function_name(src):
    tree = ast.parse(src)
    for n in tree.body:
        if isinstance(n, ast.FunctionDef):
            return n.name
    return None


def approx_complexity(src):
    tree = ast.parse(src)
    c = 1
    for n in ast.walk(tree):
        if isinstance(n, (ast.If, ast.For, ast.While, ast.Try, ast.BoolOp, ast.IfExp, ast.comprehension, ast.With, ast.Match)):
            c += 1
    return c


def build_callable_from_src(src, expected_name=None):
    ns = {}
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        exec(src, ns, ns)

    if expected_name and expected_name in ns and callable(ns[expected_name]):
        return ns[expected_name], expected_name

    fn = first_function_name(src)
    if fn and fn in ns and callable(ns[fn]):
        return ns[fn], fn

    candidates = [(k, v) for k, v in ns.items() if callable(v) and hasattr(v, "__code__")]
    if candidates:
        return candidates[0][1], candidates[0][0]
    return None, None


def strategy_from_annotation(ann):
    origin = typing.get_origin(ann)
    args = typing.get_args(ann)

    if ann is int:
        return st.integers(-200, 200)
    if ann is float:
        return st.floats(-200, 200, allow_nan=False, allow_infinity=False, width=32)
    if ann is bool:
        return st.booleans()
    if ann is str:
        return st.text(alphabet=list("abcxyz012 -_()[]{}"), min_size=0, max_size=20)
    if ann is bytes:
        return st.binary(min_size=0, max_size=20)
    if ann is type(None):
        return st.none()

    if ann is typing.Any:
        return st.one_of(
            st.integers(-50, 50),
            st.floats(-50, 50, allow_nan=False, allow_infinity=False, width=32),
            st.booleans(),
            st.text(alphabet=list("abcxyz012"), min_size=0, max_size=12),
        )

    if origin in (list, typing.List):
        sub = strategy_from_annotation(args[0]) if args else strategy_from_annotation(typing.Any)
        return st.lists(sub, min_size=0, max_size=12) if sub is not None else None

    if origin in (set, typing.Set):
        sub = strategy_from_annotation(args[0]) if args else strategy_from_annotation(typing.Any)
        return st.sets(sub, min_size=0, max_size=10) if sub is not None else None

    if origin in (tuple, typing.Tuple):
        if len(args) == 2 and args[1] is Ellipsis:
            sub = strategy_from_annotation(args[0])
            return st.lists(sub, min_size=0, max_size=10).map(tuple) if sub is not None else None
        subs = [strategy_from_annotation(a) for a in args]
        return st.tuples(*subs) if all(s is not None for s in subs) else None

    if origin in (dict, typing.Dict):
        k = strategy_from_annotation(args[0]) if args else strategy_from_annotation(str)
        v = strategy_from_annotation(args[1]) if len(args) > 1 else strategy_from_annotation(typing.Any)
        return st.dictionaries(k, v, min_size=0, max_size=8) if (k is not None and v is not None) else None

    if origin is typing.Union:
        subs = []
        for a in args:
            s = strategy_from_annotation(a)
            if s is not None:
                subs.append(s)
        return st.one_of(subs) if subs else None

    return st.one_of(st.integers(-20, 20), st.text(alphabet=list("abcxyz"), min_size=0, max_size=10), st.booleans())


def random_value_from_annotation(ann, rng):
    origin = typing.get_origin(ann)
    args = typing.get_args(ann)

    if ann is int:
        return rng.randint(-200, 200)
    if ann is float:
        return rng.uniform(-200, 200)
    if ann is bool:
        return rng.choice([True, False])
    if ann is str:
        alphabet = "abcxyz012 -_()[]{}"
        return "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 20)))
    if ann is bytes:
        return bytes(rng.randint(0, 255) for _ in range(rng.randint(0, 20)))
    if ann is type(None):
        return None

    if ann is typing.Any:
        c = rng.randint(0, 3)
        if c == 0:
            return rng.randint(-50, 50)
        if c == 1:
            return rng.uniform(-50, 50)
        if c == 2:
            return "".join(rng.choice("abcxyz012") for _ in range(rng.randint(0, 12)))
        return rng.choice([True, False])

    if origin in (list, typing.List):
        sub = args[0] if args else typing.Any
        return [random_value_from_annotation(sub, rng) for _ in range(rng.randint(0, 8))]

    if origin in (set, typing.Set):
        sub = args[0] if args else typing.Any
        out = []
        for _ in range(rng.randint(0, 8)):
            v = random_value_from_annotation(sub, rng)
            if isinstance(v, (list, dict, set)):
                v = repr(v)
            out.append(v)
        return set(out)

    if origin in (tuple, typing.Tuple):
        if len(args) == 2 and args[1] is Ellipsis:
            return tuple(random_value_from_annotation(args[0], rng) for _ in range(rng.randint(0, 8)))
        return tuple(random_value_from_annotation(a, rng) for a in args)

    if origin in (dict, typing.Dict):
        ka = args[0] if args else str
        va = args[1] if len(args) > 1 else typing.Any
        d = {}
        for _ in range(rng.randint(0, 6)):
            k = random_value_from_annotation(ka, rng)
            if isinstance(k, (list, dict, set)):
                k = repr(k)
            d[k] = random_value_from_annotation(va, rng)
        return d

    if origin is typing.Union:
        pick = rng.choice(args) if args else typing.Any
        return random_value_from_annotation(pick, rng)

    return rng.randint(-20, 20)


def signature_info_and_strategy(func):
    sig = inspect.signature(func)
    parts = []
    anns = []
    names = []

    for p in sig.parameters.values():
        if p.kind in (inspect.Parameter.VAR_POSITIONAL, inspect.Parameter.VAR_KEYWORD):
            return None, None, None, str(sig)
        ann = p.annotation if p.annotation is not inspect._empty else typing.Any
        s = strategy_from_annotation(ann)
        if s is None:
            return None, None, None, str(sig)
        parts.append(s)
        anns.append(ann)
        names.append(p.name)

    return st.tuples(*parts), anns, names, str(sig)


def trace_lines_for_call(func, args, timeout_s):
    lines = set()
    code_obj = func.__code__

    def tracer(frame, event, arg):
        if event == "line" and frame.f_code == code_obj:
            lines.add(frame.f_lineno)
        return tracer

    old = sys.gettrace()
    sys.settrace(tracer)
    try:
        timeout_call(func, args, timeout_s=timeout_s)
    finally:
        sys.settrace(old)
    return lines


def generate_hypothesis_inputs(func, tuple_strategy, budget, run_seed, timeout_s):
    if tuple_strategy is None:
        return [], 0, {}

    seen_args = []
    seen_reprs = set()
    seen_lines = set()
    line_map = {}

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
        lines = trace_lines_for_call(func, args, timeout_s=timeout_s)
        line_map[repr(args)] = lines
        seen_lines.update(lines)
        target(float(len(seen_lines)))

        key = repr(args)
        if key not in seen_reprs:
            seen_reprs.add(key)
            seen_args.append(args)

    try:
        _driver()
    except Exception:
        pass

    if not seen_args:
        seen_args = [tuple()]
    while len(seen_args) < budget:
        seen_args.append(seen_args[len(seen_args) % len(seen_args)])

    return seen_args[:budget], len(seen_lines), line_map


def run_pynguin_and_collect_inputs(source_code, expected_func_name, param_names, budget, seed):
    workdir = tempfile.mkdtemp(prefix="pynguin_run_", dir="/tmp")
    module_name = "target_module"
    mod_path = os.path.join(workdir, module_name + ".py")
    out_dir = os.path.join(workdir, "out")
    os.makedirs(out_dir, exist_ok=True)

    with open(mod_path, "w", encoding="utf-8") as f:
        f.write(source_code)

    env = os.environ.copy()
    env["PYNGUIN_DANGER_AWARE"] = "1"

    cmd = [
        sys.executable,
        "-m",
        "pynguin",
        "--project-path",
        workdir,
        "--module-name",
        module_name,
        "--output-path",
        out_dir,
        "--maximum-search-time",
        str(PYNGUIN_SEARCH_TIME_S),
        "--algorithm",
        "DYNAMOSA",
        "--seed",
        str(seed),
    ]

    start = time.time()
    timed_out = False
    try:
        proc = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            env=env,
            timeout=PYNGUIN_WALL_TIMEOUT_S,
        )
    except subprocess.TimeoutExpired:
        timed_out = True
        proc = None
    elapsed = time.time() - start

    test_file = os.path.join(out_dir, f"test_{module_name}.py")
    meta = {
        "elapsed_s": float(elapsed),
        "timed_out": bool(timed_out),
        "returncode": None,
        "test_file_exists": bool(os.path.exists(test_file)),
        "n_recorded_raw": 0,
        "stdout_tail": "",
    }

    if timed_out:
        meta["stdout_tail"] = f"TimeoutExpired after {PYNGUIN_WALL_TIMEOUT_S}s"
        return [], meta

    if proc is not None:
        meta["returncode"] = int(proc.returncode)
        meta["stdout_tail"] = proc.stdout[-800:] if proc.stdout else ""

    if proc is None or proc.returncode != 0 or not os.path.exists(test_file):
        return [], meta

    recorded = []
    try:
        spec = importlib.util.spec_from_file_location(module_name, mod_path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[module_name] = module
        spec.loader.exec_module(module)

        if not hasattr(module, expected_func_name):
            return [], meta

        original = getattr(module, expected_func_name)
        sig = inspect.signature(original)

        def wrapper(*args, **kwargs):
            try:
                bound = sig.bind_partial(*args, **kwargs)
                bound.apply_defaults()
                tup = tuple(bound.arguments.get(n) for n in param_names)
                recorded.append(tup)
            except Exception:
                pass
            return original(*args, **kwargs)

        setattr(module, expected_func_name, wrapper)

        g = {"__name__": "__pynguin_test__"}
        with open(test_file, "r", encoding="utf-8") as f:
            code = f.read()
        exec(compile(code, test_file, "exec"), g, g)

        for k, v in sorted(g.items()):
            if k.startswith("test_") and callable(v):
                timeout_run_callable(v, timeout_s=0.5)
    except Exception:
        meta["stdout_tail"] += "\nEXEC_ERR:" + traceback.format_exc()[-500:]

    meta["n_recorded_raw"] = int(len(recorded))

    if len(recorded) == 0:
        return [], meta

    while len(recorded) < budget:
        recorded.append(recorded[len(recorded) % len(recorded)])

    return recorded[:budget], meta


def generate_random_inputs(annotations, budget, run_seed):
    rng = random.Random(run_seed)
    return [tuple(random_value_from_annotation(a, rng) for a in annotations) for _ in range(budget)]


def combine_inputs_adaptive(h_inputs, p_inputs, h_line_map, p_line_map, budget):
    candidates = []
    seen = set()
    for source, pool in (("hypothesis", h_inputs), ("pynguin", p_inputs)):
        for a in pool:
            r = repr(a)
            if r in seen:
                continue
            seen.add(r)
            candidates.append((a, source))

    selected = []
    selected_sources = []
    used = set()
    covered = set()

    warm = min(len(candidates), max(2, budget // 4))

    def _map_for(source):
        return h_line_map if source == "hypothesis" else p_line_map

    for source, pool in (("hypothesis", h_inputs), ("pynguin", p_inputs)):
        for a in pool:
            if len(selected) >= warm:
                break
            r = repr(a)
            if r in used:
                continue
            used.add(r)
            selected.append(a)
            selected_sources.append(source)
            covered.update(_map_for(source).get(r, set()))
        if len(selected) >= warm:
            break

    while len(selected) < budget and len(used) < len(candidates):
        best = None
        best_gain = -1
        for a, source in candidates:
            r = repr(a)
            if r in used:
                continue
            gain = len(_map_for(source).get(r, set()) - covered)
            if gain > best_gain:
                best_gain = gain
                best = (a, source, r)
        if best is None:
            break
        a, source, r = best
        used.add(r)
        selected.append(a)
        selected_sources.append(source)
        covered.update(_map_for(source).get(r, set()))

    if len(selected) < budget:
        for a, source in candidates:
            if len(selected) >= budget:
                break
            selected.append(a)
            selected_sources.append(source)

    while len(selected) < budget:
        if h_inputs:
            selected.append(h_inputs[len(selected) % len(h_inputs)])
            selected_sources.append("hypothesis")
        elif p_inputs:
            selected.append(p_inputs[len(selected) % len(p_inputs)])
            selected_sources.append("pynguin")
        else:
            selected.append(tuple())
            selected_sources.append("none")

    source_counts = {
        "hypothesis": int(sum(1 for s in selected_sources if s == "hypothesis")),
        "pynguin": int(sum(1 for s in selected_sources if s == "pynguin")),
    }
    return selected[:budget], len(covered), source_counts


def detect_kills(original_func, mutants, input_list, timeout_s):
    if not mutants or not input_list:
        return 0
    killed = 0
    for mf in mutants:
        this_killed = False
        for args in input_list:
            r1 = timeout_call(original_func, args, timeout_s=timeout_s)
            r2 = timeout_call(mf, args, timeout_s=timeout_s)
            if r1 != r2:
                this_killed = True
                break
        if this_killed:
            killed += 1
    return killed


def holm_correction(p_values_dict, alpha=0.05):
    items = [(k, float(v)) for k, v in p_values_dict.items() if v is not None and np.isfinite(v)]
    m = len(items)
    if m == 0:
        return {}

    items_sorted = sorted(items, key=lambda kv: kv[1])
    out = {}

    for i, (name, p) in enumerate(items_sorted, start=1):
        out[name] = {
            "raw_p": p,
            "holm_threshold": alpha / (m - i + 1),
        }

    prev = 0.0
    for i, (name, p) in enumerate(items_sorted, start=1):
        adj = (m - i + 1) * p
        adj = max(adj, prev)
        adj = min(adj, 1.0)
        out[name]["holm_adjusted_p"] = float(adj)
        out[name]["significant_after_holm"] = bool(adj < alpha)
        prev = adj

    return out


safe_write_output()

try:
    print("[1/9] Verifiëren en laden externe mutantdataset...")
    ds_name = "nuprl-staging/humaneval-py-mutants"
    dataset_rows = []
    external_ok = False

    try:
        ds = load_dataset(ds_name, split="train")
        cols = set(ds.column_names)
        required = {"name", "correct", "mutants"}
        if not required.issubset(cols):
            raise ValueError(f"Dataset mist vereiste kolommen: {required - cols}")
        if len(ds) < 20:
            raise ValueError("Dataset te klein")
        dataset_rows = [ds[i] for i in range(len(ds))]
        external_ok = True
        result["dataset_used"] = f"echt: {ds_name} (Hugging Face, gestandaardiseerde Python functies met mutants)"
        print(f"  Externe dataset geladen: {len(dataset_rows)} rijen")
    except Exception as e:
        print(f"  [WARN] Externe dataset niet bruikbaar: {e}")
        fallback = []
        for i in range(40):
            src = (
                "def candidate(x: int, y: int) -> int:\n"
                "    total = 0\n"
                "    if x > y:\n"
                "        for k in range(y, x):\n"
                "            total += (k % 3)\n"
                "    else:\n"
                "        for k in range(x, y):\n"
                "            total += (k % 5)\n"
                "    if (x + y) % 2 == 0:\n"
                "        return total + x - y\n"
                "    return total + y - x\n"
            )
            fallback.append(
                {
                    "name": f"Fallback_{i}_candidate",
                    "correct": src,
                    "mutants": [
                        src.replace("x > y", "x >= y"),
                        src.replace("(k % 5)", "(k % 4)"),
                    ],
                    "language": "py",
                }
            )
        dataset_rows = fallback
        result["dataset_used"] = "synthetisch: fallback-set met consistente complexiteit en seeded mutants"
        result["warnings"].append(f"Externe dataset niet bruikbaar; fallback gebruikt: {type(e).__name__}: {e}")
        result["deviations"].append(
            {
                "spec_step": "1",
                "done_instead": "Fallback naar zelf-gegenereerde functies met consistente complexiteit en seeded mutants",
                "reason": f"Externe dataset kon niet bruikbaar geladen worden: {type(e).__name__}: {e}",
            }
        )

    print("[2/9] Dataset inspecteren...")
    complexities = []
    mutant_counts = []
    complexity_hist = {}
    for r in dataset_rows:
        try:
            c = approx_complexity(r["correct"])
            complexities.append(c)
            complexity_hist[c] = complexity_hist.get(c, 0) + 1
        except Exception:
            pass
        mc = len(r.get("mutants", [])) if isinstance(r.get("mutants", []), list) else 0
        mutant_counts.append(mc)

    result["dataset_inspection"] = {
        "dataset_name": ds_name if external_ok else "fallback_self_generated",
        "num_rows_total": int(len(dataset_rows)),
        "columns": list(dataset_rows[0].keys()) if dataset_rows else [],
        "functions_with_at_least_1_mutant": int(sum(1 for r in dataset_rows if isinstance(r.get("mutants", []), list) and len(r.get("mutants", [])) > 0)),
        "mutants_per_function": {
            "min": int(np.min(mutant_counts)) if mutant_counts else 0,
            "mean": float(np.mean(mutant_counts)) if mutant_counts else 0.0,
            "max": int(np.max(mutant_counts)) if mutant_counts else 0,
            "std": float(np.std(mutant_counts, ddof=1)) if len(mutant_counts) > 1 else 0.0,
        },
        "approx_complexity": {
            "min": int(np.min(complexities)) if complexities else 0,
            "mean": float(np.mean(complexities)) if complexities else 0.0,
            "max": int(np.max(complexities)) if complexities else 0,
            "std": float(np.std(complexities, ddof=1)) if len(complexities) > 1 else 0.0,
            "histogram": {str(k): int(v) for k, v in sorted(complexity_hist.items())},
        },
    }
    safe_write_output()

    print("[3/9] Functies en mutants compileren + strategieën definiëren...")
    prepared = []
    prep_errors = 0
    unsupported = 0

    for idx, row in enumerate(dataset_rows):
        name = row.get("name", f"row_{idx}")
        correct_src = row.get("correct", "")
        mutant_srcs = row.get("mutants", [])

        rec = {
            "name": name,
            "status": "ok",
            "compile_error": None,
            "num_mutants_raw": len(mutant_srcs) if isinstance(mutant_srcs, list) else 0,
        }

        expected_name = extract_expected_name(name)

        try:
            orig, fn_name = build_callable_from_src(correct_src, expected_name)
            if orig is None:
                raise ValueError("Geen compileerbare functie in correct broncode")

            tuple_strat, annotations, param_names, signature_text = signature_info_and_strategy(orig)
            if tuple_strat is None or annotations is None or param_names is None:
                rec["status"] = "unsupported_signature"
                rec["compile_error"] = f"Onondersteunde signature: {signature_text}"
                unsupported += 1
                prepared.append(
                    {
                        "meta": rec,
                        "original_func": None,
                        "mutants": [],
                        "tuple_strategy": None,
                        "annotations": None,
                        "param_names": None,
                        "complexity": approx_complexity(correct_src),
                        "function_name": fn_name or expected_name,
                        "correct_src": correct_src,
                    }
                )
                continue

            mutants = []
            for msrc in mutant_srcs if isinstance(mutant_srcs, list) else []:
                try:
                    mf, _ = build_callable_from_src(msrc, fn_name or expected_name)
                    if mf is not None:
                        mutants.append(mf)
                except Exception:
                    pass

            if len(mutants) == 0:
                rec["status"] = "no_compilable_mutants"

            prepared.append(
                {
                    "meta": rec,
                    "original_func": orig,
                    "mutants": mutants,
                    "tuple_strategy": tuple_strat,
                    "annotations": annotations,
                    "param_names": param_names,
                    "complexity": approx_complexity(correct_src),
                    "function_name": fn_name or expected_name,
                    "correct_src": correct_src,
                }
            )
        except Exception as e:
            prep_errors += 1
            rec["status"] = "compile_error"
            rec["compile_error"] = f"{type(e).__name__}: {e}"
            prepared.append(
                {
                    "meta": rec,
                    "original_func": None,
                    "mutants": [],
                    "tuple_strategy": None,
                    "annotations": None,
                    "param_names": None,
                    "complexity": None,
                    "function_name": expected_name,
                    "correct_src": correct_src,
                }
            )

    print(f"  Voorbereid: {len(prepared)} functies | prep errors: {prep_errors} | unsupported signatures: {unsupported}")
    safe_write_output()

    print("[4-6/9] Benchmark uitvoeren per functie x repeat (random, hypothesis, pynguin, combinatie)...")

    all_hyp = []
    all_pyn = []
    all_combo = []
    all_rnd = []

    half_gain = {"hypothesis": [], "pynguin": [], "combination": [], "random": []}
    repeat_drift = {"hypothesis": [], "pynguin": [], "combination": [], "random": []}

    pynguin_nonempty = 0
    pynguin_total_runs = 0
    pynguin_timeout_count = 0

    started = time.time()
    valid_benchmark_functions = 0

    for f_idx, p in enumerate(prepared, start=1):
        meta = p["meta"]
        fname = meta["name"]

        fr = {
            "function_id": fname,
            "function_name": p["function_name"],
            "status": meta["status"],
            "compile_error": meta["compile_error"],
            "approx_complexity": p["complexity"],
            "num_mutants_raw": meta["num_mutants_raw"],
            "num_mutants_compilable": len(p["mutants"]),
            "hypothesis_kills": [],
            "pynguin_kills": [],
            "combination_kills": [],
            "random_kills": [],
            "hypothesis_unique_line_counts": [],
            "pynguin_unique_line_counts": [],
            "combination_unique_line_counts": [],
            "random_unique_line_counts": [],
            "hypothesis_half_budget_kills": [],
            "pynguin_half_budget_kills": [],
            "combination_half_budget_kills": [],
            "random_half_budget_kills": [],
            "pynguin_inputs_count": [],
            "combination_source_counts": [],
            "pynguin_meta": [],
        }

        orig = p["original_func"]
        mutants = p["mutants"]
        tuple_strat = p["tuple_strategy"]
        annotations = p["annotations"]
        param_names = p["param_names"]

        if (orig is None) or (tuple_strat is None) or (annotations is None) or (param_names is None) or (len(mutants) == 0):
            result["function_results"].append(fr)
            safe_write_output()
            continue

        valid_benchmark_functions += 1

        print(f"  Functie {f_idx}/{len(prepared)}: {fname} | mutants={len(mutants)}")

        for rep in range(REPEATS):
            run_seed = SEED_BASE + f_idx * 1000 + rep

            hyp_inputs, n_hyp_lines, hyp_map = generate_hypothesis_inputs(
                orig, tuple_strat, budget=INPUT_BUDGET, run_seed=run_seed, timeout_s=TIMEOUT_CALL_S
            )

            pyn_inputs, pyn_meta = run_pynguin_and_collect_inputs(
                source_code=p["correct_src"],
                expected_func_name=p["function_name"],
                param_names=param_names,
                budget=INPUT_BUDGET,
                seed=run_seed + 17,
            )
            pynguin_total_runs += 1
            if pyn_meta.get("timed_out", False):
                pynguin_timeout_count += 1
            if len(pyn_inputs) > 0:
                pynguin_nonempty += 1

            pyn_map = {}
            pyn_line_union = set()
            for args in pyn_inputs:
                lines = trace_lines_for_call(orig, args, timeout_s=TIMEOUT_CALL_S)
                pyn_map[repr(args)] = lines
                pyn_line_union.update(lines)
            n_pyn_lines = len(pyn_line_union)

            combo_inputs, n_combo_lines, combo_src_counts = combine_inputs_adaptive(
                hyp_inputs, pyn_inputs, hyp_map, pyn_map, budget=INPUT_BUDGET
            )

            rnd_inputs = generate_random_inputs(annotations, INPUT_BUDGET, run_seed + 33)
            rnd_line_union = set()
            for args in rnd_inputs:
                rnd_line_union.update(trace_lines_for_call(orig, args, timeout_s=TIMEOUT_CALL_S))
            n_rnd_lines = len(rnd_line_union)

            hk = detect_kills(orig, mutants, hyp_inputs, timeout_s=TIMEOUT_CALL_S)
            pk = detect_kills(orig, mutants, pyn_inputs, timeout_s=TIMEOUT_CALL_S)
            ck = detect_kills(orig, mutants, combo_inputs, timeout_s=TIMEOUT_CALL_S)
            rk = detect_kills(orig, mutants, rnd_inputs, timeout_s=TIMEOUT_CALL_S)

            hyp_half = hyp_inputs[:HALF_BUDGET]
            pyn_half = pyn_inputs[:HALF_BUDGET]
            combo_half = combo_inputs[:HALF_BUDGET]
            rnd_half = rnd_inputs[:HALF_BUDGET]

            hk_half = detect_kills(orig, mutants, hyp_half, timeout_s=TIMEOUT_CALL_S)
            pk_half = detect_kills(orig, mutants, pyn_half, timeout_s=TIMEOUT_CALL_S)
            ck_half = detect_kills(orig, mutants, combo_half, timeout_s=TIMEOUT_CALL_S)
            rk_half = detect_kills(orig, mutants, rnd_half, timeout_s=TIMEOUT_CALL_S)

            fr["hypothesis_kills"].append(int(hk))
            fr["pynguin_kills"].append(int(pk))
            fr["combination_kills"].append(int(ck))
            fr["random_kills"].append(int(rk))

            fr["hypothesis_unique_line_counts"].append(int(n_hyp_lines))
            fr["pynguin_unique_line_counts"].append(int(n_pyn_lines))
            fr["combination_unique_line_counts"].append(int(n_combo_lines))
            fr["random_unique_line_counts"].append(int(n_rnd_lines))

            fr["hypothesis_half_budget_kills"].append(int(hk_half))
            fr["pynguin_half_budget_kills"].append(int(pk_half))
            fr["combination_half_budget_kills"].append(int(ck_half))
            fr["random_half_budget_kills"].append(int(rk_half))

            fr["pynguin_inputs_count"].append(int(len(pyn_inputs)))
            fr["combination_source_counts"].append({
                "hypothesis": int(combo_src_counts["hypothesis"]),
                "pynguin": int(combo_src_counts["pynguin"]),
            })
            fr["pynguin_meta"].append(
                {
                    "elapsed_s": float(pyn_meta.get("elapsed_s", 0.0)),
                    "timed_out": bool(pyn_meta.get("timed_out", False)),
                    "returncode": pyn_meta.get("returncode", None),
                    "test_file_exists": bool(pyn_meta.get("test_file_exists", False)),
                    "n_recorded_raw": int(pyn_meta.get("n_recorded_raw", 0)),
                }
            )

            all_hyp.append(int(hk))
            all_pyn.append(int(pk))
            all_combo.append(int(ck))
            all_rnd.append(int(rk))

            half_gain["hypothesis"].append(float(hk - hk_half))
            half_gain["pynguin"].append(float(pk - pk_half))
            half_gain["combination"].append(float(ck - ck_half))
            half_gain["random"].append(float(rk - rk_half))

            print(
                f"    rep {rep+1}/{REPEATS} | kills H/P/C/R={hk}/{pk}/{ck}/{rk} | lines H/P/C/R={n_hyp_lines}/{n_pyn_lines}/{n_combo_lines}/{n_rnd_lines} | py_inputs={len(pyn_inputs)} | py_to={pyn_meta.get('timed_out', False)}"
            )

            safe_write_output()

        h_arr = np.array(fr["hypothesis_kills"], dtype=float)
        p_arr = np.array(fr["pynguin_kills"], dtype=float)
        c_arr = np.array(fr["combination_kills"], dtype=float)
        r_arr = np.array(fr["random_kills"], dtype=float)

        if len(h_arr) >= 2:
            mid = len(h_arr) // 2
            repeat_drift["hypothesis"].append(float(np.mean(h_arr[mid:]) - np.mean(h_arr[:mid])))
            repeat_drift["pynguin"].append(float(np.mean(p_arr[mid:]) - np.mean(p_arr[:mid])))
            repeat_drift["combination"].append(float(np.mean(c_arr[mid:]) - np.mean(c_arr[:mid])))
            repeat_drift["random"].append(float(np.mean(r_arr[mid:]) - np.mean(r_arr[:mid])))

        for key, arr in (("hypothesis", h_arr), ("pynguin", p_arr), ("combination", c_arr), ("random", r_arr)):
            fr[f"{key}_mean"] = float(np.mean(arr)) if len(arr) else 0.0
            fr[f"{key}_std"] = float(np.std(arr, ddof=1)) if len(arr) > 1 else 0.0

        fr["mean_delta_combination_minus_hypothesis"] = float(np.mean(c_arr - h_arr)) if len(c_arr) else 0.0
        fr["mean_delta_combination_minus_pynguin"] = float(np.mean(c_arr - p_arr)) if len(c_arr) else 0.0
        fr["mean_delta_combination_minus_random"] = float(np.mean(c_arr - r_arr)) if len(c_arr) else 0.0

        result["function_results"].append(fr)
        safe_write_output()

        elapsed = time.time() - started
        print(f"  ...functie klaar; voortgang {f_idx}/{len(prepared)} in {elapsed/60.0:.2f} min")

    print("[7/9] Statistische analyse: paired t-test + Holm-correctie...")
    if len(all_combo) >= 2 and len(all_combo) == len(all_hyp) == len(all_pyn) == len(all_rnd):
        arr_h = np.array(all_hyp, dtype=float)
        arr_p = np.array(all_pyn, dtype=float)
        arr_c = np.array(all_combo, dtype=float)
        arr_r = np.array(all_rnd, dtype=float)

        deltas_ch = arr_c - arr_h
        deltas_cp = arr_c - arr_p
        deltas_cr = arr_c - arr_r

        t_ch = stats.ttest_rel(arr_c, arr_h)
        t_cp = stats.ttest_rel(arr_c, arr_p)
        t_cr = stats.ttest_rel(arr_c, arr_r)

        pvals = {
            "combination_vs_hypothesis": float(t_ch.pvalue),
            "combination_vs_pynguin": float(t_cp.pvalue),
            "combination_vs_random": float(t_cr.pvalue),
        }
        holm = holm_correction(pvals, alpha=ALPHA)

        func_means = []
        for fr in result["function_results"]:
            if fr.get("status") == "ok" and len(fr.get("combination_kills", [])) == REPEATS:
                func_means.append(
                    {
                        "h": float(np.mean(fr["hypothesis_kills"])),
                        "p": float(np.mean(fr["pynguin_kills"])),
                        "c": float(np.mean(fr["combination_kills"])),
                        "r": float(np.mean(fr["random_kills"])),
                    }
                )

        function_level = {}
        if len(func_means) >= 2:
            fh = np.array([x["h"] for x in func_means], dtype=float)
            fp = np.array([x["p"] for x in func_means], dtype=float)
            fc = np.array([x["c"] for x in func_means], dtype=float)
            frn = np.array([x["r"] for x in func_means], dtype=float)

            ft_ch = stats.ttest_rel(fc, fh)
            ft_cp = stats.ttest_rel(fc, fp)
            ft_cr = stats.ttest_rel(fc, frn)

            function_level = {
                "n_functions": int(len(func_means)),
                "combination_vs_hypothesis": {"t_statistic": float(ft_ch.statistic), "p_value": float(ft_ch.pvalue)},
                "combination_vs_pynguin": {"t_statistic": float(ft_cp.statistic), "p_value": float(ft_cp.pvalue)},
                "combination_vs_random": {"t_statistic": float(ft_cr.statistic), "p_value": float(ft_cr.pvalue)},
            }
        else:
            function_level = {"error": "Onvoldoende functies voor function-level paired tests"}

        result["aggregate"] = {
            "n_paired_observations": int(len(arr_c)),
            "n_functions_total_dataset": int(len(prepared)),
            "n_functions_benchmarked": int(valid_benchmark_functions),
            "mean_detected_faults": {
                "hypothesis": float(np.mean(arr_h)),
                "pynguin": float(np.mean(arr_p)),
                "combination": float(np.mean(arr_c)),
                "random": float(np.mean(arr_r)),
            },
            "std_detected_faults": {
                "hypothesis": float(np.std(arr_h, ddof=1)) if len(arr_h) > 1 else 0.0,
                "pynguin": float(np.std(arr_p, ddof=1)) if len(arr_p) > 1 else 0.0,
                "combination": float(np.std(arr_c, ddof=1)) if len(arr_c) > 1 else 0.0,
                "random": float(np.std(arr_r, ddof=1)) if len(arr_r) > 1 else 0.0,
            },
            "mean_differences": {
                "combination_minus_hypothesis": float(np.mean(deltas_ch)),
                "combination_minus_pynguin": float(np.mean(deltas_cp)),
                "combination_minus_random": float(np.mean(deltas_cr)),
            },
        }

        result["statistics"] = {
            "paired_t_tests_observation_level": {
                "alpha": ALPHA,
                "combination_vs_hypothesis": {"t_statistic": float(t_ch.statistic), "p_value": float(t_ch.pvalue)},
                "combination_vs_pynguin": {"t_statistic": float(t_cp.statistic), "p_value": float(t_cp.pvalue)},
                "combination_vs_random": {"t_statistic": float(t_cr.statistic), "p_value": float(t_cr.pvalue)},
            },
            "holm_correction": holm,
            "paired_t_tests_function_level": function_level,
        }

    else:
        result["warnings"].append("Onvoldoende gekoppelde observaties voor t-test analyse")

    print("[8/9] Sanity checks + convergentiecontrole...")
    py_nonempty_rate = float(pynguin_nonempty / pynguin_total_runs) if pynguin_total_runs else 0.0
    result["input_convergence"] = {
        "half_budget_gain_mean": {k: (float(np.mean(v)) if v else 0.0) for k, v in half_gain.items()},
        "repeat_drift_mean_second_minus_first_half": {k: (float(np.mean(v)) if v else 0.0) for k, v in repeat_drift.items()},
        "pynguin_nonempty_input_rate": py_nonempty_rate,
        "pynguin_timeout_rate": float(pynguin_timeout_count / pynguin_total_runs) if pynguin_total_runs else 0.0,
    }

    means = result.get("aggregate", {}).get("mean_detected_faults", {})
    random_mean = float(means.get("random", 0.0))
    combo_mean = float(means.get("combination", 0.0))
    hyp_mean = float(means.get("hypothesis", 0.0))
    pyn_mean = float(means.get("pynguin", 0.0))

    result["sanity_checks"] = [
        {
            "name": "random_baseline_detects_faults_above_zero",
            "passes": bool(random_mean > 0.1),
            "value": random_mean,
        },
        {
            "name": "combined_not_worse_than_best_single_on_average",
            "passes": bool(combo_mean >= max(hyp_mean, pyn_mean) - 1e-9),
            "means": means,
        },
        {
            "name": "pynguin_often_produces_nonempty_inputs",
            "passes": bool(py_nonempty_rate >= 0.8),
            "value": py_nonempty_rate,
        },
        {
            "name": "full_budget_not_worse_than_half_for_guided_mean",
            "passes": bool(
                result["input_convergence"]["half_budget_gain_mean"]["hypothesis"] >= -0.05
                and result["input_convergence"]["half_budget_gain_mean"]["pynguin"] >= -0.05
            ),
            "half_budget_gain_mean": result["input_convergence"]["half_budget_gain_mean"],
        },
    ]

    if pynguin_timeout_count > 0:
        result["warnings"].append(
            f"Pynguin subprocess timeouts traden op in {pynguin_timeout_count}/{pynguin_total_runs} runs; die runs gebruikten mogelijk minder of geen pynguin-inputs."
        )

    print("[9/9] Resultaten en visualisatie wegschrijven...")
    safe_write_output()
    safe_plot()

except Exception as e:
    result["warnings"].append(f"Fatale fout: {type(e).__name__}: {e}")
    result["warnings"].append(traceback.format_exc()[-3000:])
    safe_write_output()
    safe_plot()
    print("[FATAL]", type(e).__name__, e)

finally:
    safe_write_output()
    safe_plot()
    print("Klaar.")

```
