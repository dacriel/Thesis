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

**Hypothese:** Utilizing multiple coverage-guided input generation strategies in conjunction yields a higher fault detection rate than using a single strategy alone on the same dataset.

**Onderzoeksvraag:** Does utilizing multiple coverage-guided input generation strategies in conjunction yield a higher fault detection rate than using a single strategy alone on the same dataset?

**Uitvoering geslaagd:** True (pogingen: 2)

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
{"dataset_used": "echt: nuprl-staging/humaneval-py-mutants (Hugging Face mutantdataset met gezaaide fouten)", "deviations": [{"spec_step": "3", "done_instead": "Pynguin-gebaseerde coverage-guided generator met pynguin.utils.randomness + mutational search per functieroep", "reason": "Volledige pynguin testsuite-generatie werkt op module/suite-niveau; voor eerlijke per-functie budgetvergelijking is een per-call pynguin-gebaseerde generator gebruikt."}], "warnings": ["Resultaten gelden voor de gekozen Humaneval-mutantdataset en het ingestelde inputbudget; extrapolatie naar andere codebases of mutatie-operatoren vereist vervolgonderzoek.", "Per functieroep wordt een timeout gebruikt om hangs te voorkomen; dit kan in zeldzame gevallen gedrag beïnvloeden.", "De hypothese (combinatie > beide individuele strategieën) werd in deze opzet niet volledig ondersteund."], "experiment": {"research_question": "Does combining multiple coverage-guided input generation strategies yield higher fault detection than single strategies?", "strategies": ["hypothesis_coverage_guided", "pynguin_coverage_guided", "combined_hypothesis_pynguin", "random_baseline"], "required_library_presence": ["hypothesis", "pynguin", "pytest", "... (2 van 5 items weggelaten)"], "external_dataset_candidate": "nuprl-staging/humaneval-py-mutants", "consistency_rule": "exacte complexiteit-match (zelfde approx_complexity voor alle benchmarkfuncties)", "repeats_per_function": 10, "input_budget_per_method_per_repeat": 20, "half_budget_for_convergence_check": 10, "timeout_per_call_seconds": 0.05, "alpha": 0.05, "seed_base": 20261104, "protocol_reference_experiment": 1, "notes": "Zelfde seed-basis, budget, repeats en complexiteitsfilter als experiment 1; methoden uitgebreid met pynguin en combinatie."}, "library_check": {"pytest_imported": true, "pynguin_imported": true, "hypothesis_imported": true}, "dataset_inspection": {"dataset_name": "nuprl-staging/humaneval-py-mutants", "num_rows_total": 141, "columns": ["name", "language", "tests", "... (5 van 8 items weggelaten)"], "functions_with_at_least_1_mutant_total": 140, "mutants_per_function_total": {"min": 0, "mean": 4.0993, "max": 8, "std": 1.9431}, "approx_complexity_total": {"min": 1, "mean": 3.7447, "max": 16, "std": 2.5813, "histogram": {"1": 20, "2": 30, "3": 22, "4": 32, "5": 17, "6": 8, "7": 4, "8": 2, "9": 1, "11": 1, "12": 1, "14": 1, "15": 1, "16": 1}}, "complexity_filter_applied": {"target_complexity": 4, "criterion": "exacte match", "rows_after_filter": 32}}, "function_results": [{"function_id": "HumanEval_76_is_simple_power", "function_name": "is_simple_power", "status": "ok", "compile_error": null, "approx_complexity": 4, "num_mutants_raw": 7, "num_mutants_compilable": 7, "hypothesis_kills": [7, 7, 7, "... (7 van 10 items weggelaten; mean=7.0, min=7, max=7)"], "pynguin_kills": [7, 5, 5, "... (7 van 10 items weggelaten; mean=4.0, min=2, max=7)"], "combination_kills": [7, 7, 7, "... (7 van 10 items weggelaten; mean=7.0, min=7, max=7)"], "random_kills": [2, 6, 6, "... (7 van 10 items weggelaten; mean=3.4, min=2, max=6)"], "hypothesis_unique_line_counts": [2, 3, 3, "... (7 van 10 items weggelaten; mean=2.4, min=2, max=3)"], "pynguin_unique_line_counts": [3, 3, 3, "... (7 van 10 items weggelaten; mean=2.5, min=2, max=3)"], "combination_unique_line_counts": [3, 2, 3, "... (7 van 10 items weggelaten; mean=2.4, min=2, max=3)"], "random_unique_line_counts": [2, 2, 3, "... (7 van 10 items weggelaten; mean=2.3, min=2, max=3)"], "hypothesis_half_budget_kills": [7, 7, 7, "... (7 van 10 items weggelaten; mean=7.0, min=7, max=7)"], "pynguin_half_budget_kills": [7, 2, 2, "... (7 van 10 items weggelaten; mean=2.9, min=2, max=7)"], "combination_half_budget_kills": [7, 7, 7, "... (7 van 10 items weggelaten; mean=7.0, min=7, max=7)"], "random_half_budget_kills": [2, 5, 6, "... (7 van 10 items weggelaten; mean=3.1, min=2, max=6)"], "combination_source_counts": [{"hypothesis": 10, "pynguin": 10}, {"hypothesis": 10, "pynguin": 10}, {"hypothesis": 10, "pynguin": 10}, "... (7 van 10 items weggelaten)"], "hypothesis_mean": 7.0, "hypothesis_std": 0.0, "pynguin_mean": 4.0, "pynguin_std": 2.2111, "combination_mean": 7.0, "combination_std": 0.0, "random_mean": 3.4, "random_std": 1.8974, "mean_delta_combination_minus_hypothesis": 0.0, "mean_delta_combination_minus_pynguin": 3.0, "mean_delta_combination_minus_random": 3.6}, {"function_id": "HumanEval_156_int_to_mini_roman", "function_name": "int_to_mini_roman", "status": "ok", "compile_error": null, "approx_complexity": 4, "num_mutants_raw": 4, "num_mutants_compilable": 4, "hypothesis_kills": [4, 4, 4, "... (7 van 10 items weggelaten; mean=3.8, min=3, max=4)"], "pynguin_kills": [4, 4, 4, "... (7 van 10 items weggelaten; mean=4.0, min=4, max=4)"], "combination_kills": [3, 4, 4, "... (7 van 10 items weggelaten; mean=3.7, min=3, max=4)"], "random_kills": [4, 4, 4, "... (7 van 10 items weggelaten; mean=4.0, min=4, max=4)"], "hypothesis_unique_line_counts": [22, 22, 22, "... (7 van 10 items weggelaten; mean=22.0, min=22, max=22)"], "pynguin_unique_line_counts": [22, 22, 22, "... (7 van 10 items weggelaten; mean=22.0, min=22, max=22)"], "combination_unique_line_counts": [22, 22, 22, "... (7 van 10 items weggelaten; mean=22.0, min=22, max=22)"], "random_unique_line_counts": [22, 22, 22, "... (7 van 10 items weggelaten; mean=22.0, min=22, max=22)"], "hypothesis_half_budget_kills": [3, 4, 4, "... (7 van 10 items weggelaten; mean=3.4, min=3, max=4)"], "pynguin_half_budget_kills": [0, 4, 4, "... (7 van 10 items weggelaten; mean=3.2, min=0, max=4)"], "combination_half_budget_kills": [3, 4, 2, "... (7 van 10 items weggelaten; mean=2.4, min=0, max=4)"], "random_half_budget_kills": [4, 4, 4, "... (7 van 10 items weggelaten; mean=3.5, min=2, max=4)"], "combination_source_counts": [{"hypothesis": 10, "pynguin": 10}, {"hypothesis": 10, "pynguin": 10}, {"hypothesis": 10, "pynguin": 10}, "... (7 van 10 items weggelaten)"], "hypothesis_mean": 3.8, "hypothesis_std": 0.4216, "pynguin_mean": 4.0, "pynguin_std": 0.0, "combination_mean": 3.7, "combination_std": 0.483, "random_mean": 4.0, "random_std": 0.0, "mean_delta_combination_minus_hypothesis": -0.1, "mean_delta_combination_minus_pynguin": -0.3, "mean_delta_combination_minus_random": -0.3}, {"function_id": "HumanEval_135_can_arrange", "function_name": "can_arrange", "status": "ok", "compile_error": null, "approx_complexity": 4, "num_mutants_raw": 4, "num_mutants_compilable": 4, "hypothesis_kills": [4, 4, 4, "... (7 van 10 items weggelaten; mean=4.0, min=4, max=4)"], "pynguin_kills": [4, 4, 4, "... (7 van 10 items weggelaten; mean=4.0, min=4, max=4)"], "combination_kills": [4, 4, 4, "... (7 van 10 items weggelaten; mean=4.0, min=4, max=4)"], "random_kills": [4, 4, 4, "... (7 van 10 items weggelaten; mean=4.0, min=4, max=4)"], "hypothesis_unique_line_counts": [8, 8, 8, "... (7 van 10 items weggelaten; mean=8.0, min=8, max=8)"], "pynguin_unique_line_counts": [8, 8, 8, "... (7 van 10 items weggelaten; mean=7.6, min=7, max=8)"], "combination_unique_line_counts": [8, 8, 8, "... (7 van 10 items weggelaten; mean=8.0, min=8, max=8)"], "random_unique_line_counts": [8, 8, 8, "... (7 van 10 items weggelaten; mean=8.0, min=8, max=8)"], "hypothesis_half_budget_kills": [4, 4, 4, "... (7 van 10 items weggelaten; mean=4.0, min=4, max=4)"], "pynguin_half_budget_kills": [4, 4, 4, "... (7 van 10 items weggelaten; mean=4.0, min=4, max=4)"], "combination_half_budget_kills": [4, 4, 4, "... (7 van 10 items weggelaten; mean=4.0, min=4, max=4)"], "random_half_budget_kills": [4, 4, 4, "... (7 van 10 items weggelaten; mean=4.0, min=4, max=4)"], "combination_source_counts": [{"hypothesis": 10, "pynguin": 10}, {"hypothesis": 10, "pynguin": 10}, {"hypothesis": 10, "pynguin": 10}, "... (7 van 10 items weggelaten)"], "hypothesis_mean": 4.0, "hypothesis_std": 0.0, "pynguin_mean": 4.0, "pynguin_std": 0.0, "combination_mean": 4.0, "combination_std": 0.0, "random_mean": 4.0, "random_std": 0.0, "mean_delta_combination_minus_hypothesis": 0.0, "mean_delta_combination_minus_pynguin": 0.0, "mean_delta_combination_minus_random": 0.0}, "... (29 van 32 items weggelaten)"], "aggregate": {"n_paired_observations": 320, "n_functions_total_after_complexity_filter": 32, "n_functions_benchmarked": 32, "mean_detected_faults": {"hypothesis": 4.1906, "pynguin": 3.5562, "combination": 4.2438, "random": 3.6594}, "std_detected_faults": {"hypothesis": 2.1034, "pynguin": 2.0852, "combination": 2.1046, "random": 2.177}, "mean_differences": {"combo_minus_hypothesis": 0.0531, "combo_minus_pynguin": 0.6875, "combo_minus_random": 0.5844}, "paired_t_tests_observation_level": {"combo_vs_hypothesis": {"t_statistic": 1.5361, "p_value": 0.1255, "paired_cohens_d": 0.0859}, "combo_vs_pynguin": {"t_statistic": 8.9768, "p_value": 0.0, "paired_cohens_d": 0.5018}, "combo_vs_random": {"t_statistic": 7.7545, "p_value": 0.0, "paired_cohens_d": 0.4335}, "alpha": 0.05}, "holm_correction": {"combo_vs_pynguin": {"raw_p": 0.0, "holm_threshold": 0.0167, "reject_null": true, "holm_adjusted_p": 0.0, "significant_after_holm": true}, "combo_vs_random": {"raw_p": 0.0, "holm_threshold": 0.025, "reject_null": true, "holm_adjusted_p": 0.0, "significant_after_holm": true}, "combo_vs_hypothesis": {"raw_p": 0.1255, "holm_threshold": 0.05, "reject_null": false, "holm_adjusted_p": 0.1255, "significant_after_holm": false}}, "paired_t_tests_function_level": {"n_functions": 32, "combo_vs_hypothesis": {"t_statistic": 0.7606, "p_value": 0.4527}, "combo_vs_pynguin": {"t_statistic": 3.6082, "p_value": 0.0011}, "combo_vs_random": {"t_statistic": 2.8899, "p_value": 0.007}}}, "sanity_checks": [{"name": "consistent_function_complexity_enforced", "passes": true, "unique_complexities_in_benchmark": [4], "n_functions_checked": 32}, {"name": "baseline_random_nontrivial_fault_detection", "passes": true, "random_mean_kills": 3.6594, "mean_compilable_mutants_per_function": 4.875, "ratio_random_mean_to_mutants_mean": 0.7506, "thresholds": {"random_mean_gt": 0.1, "ratio_gt": 0.1}}, {"name": "coverage_guided_line_coverage_signal", "passes": true, "hypothesis_mean_unique_lines": 7.2875, "pynguin_mean_unique_lines": 6.9969, "combination_mean_unique_lines": 7.325, "random_mean_unique_lines": 7.2219}, "... (9 van 12 items weggelaten)"], "input_convergence": {"hypothesis": {"half_to_full_gain_mean": 0.1875, "half_to_full_gain_p75": 0.0, "n_observations": 320}, "pynguin": {"half_to_full_gain_mean": 0.3594, "half_to_full_gain_p75": 0.0, "n_observations": 320}, "combination": {"half_to_full_gain_mean": 0.3281, "half_to_full_gain_p75": 0.0, "n_observations": 320}, "random": {"half_to_full_gain_mean": 0.2156, "half_to_full_gain_p75": 0.0, "n_observations": 320}}, "hypothesis_supported": false}
```

## Stdout (laatste 3000 tekens)

```
0 | mutants=3 | kills H/P/C/R=1/1/1/1 | lines H/P/C/R=4/4/4/4
    rep 9/10 | mutants=3 | kills H/P/C/R=3/1/3/1 | lines H/P/C/R=4/2/4/4
    rep 10/10 | mutants=3 | kills H/P/C/R=1/1/1/3 | lines H/P/C/R=4/4/4/4
  ...functie klaar; voortgang 29/32 in 124.8s
  Functie 30/32: HumanEval_121_solution
    rep 1/10 | mutants=3 | kills H/P/C/R=3/3/3/3 | lines H/P/C/R=7/7/7/7
    rep 2/10 | mutants=3 | kills H/P/C/R=3/3/3/3 | lines H/P/C/R=7/7/7/7
    rep 3/10 | mutants=3 | kills H/P/C/R=3/3/3/3 | lines H/P/C/R=7/7/7/7
    rep 4/10 | mutants=3 | kills H/P/C/R=3/3/3/3 | lines H/P/C/R=7/7/7/7
    rep 5/10 | mutants=3 | kills H/P/C/R=3/3/3/3 | lines H/P/C/R=7/7/7/7
    rep 6/10 | mutants=3 | kills H/P/C/R=3/3/3/3 | lines H/P/C/R=7/7/7/7
    rep 7/10 | mutants=3 | kills H/P/C/R=3/3/3/3 | lines H/P/C/R=7/7/7/7
    rep 8/10 | mutants=3 | kills H/P/C/R=3/3/3/3 | lines H/P/C/R=7/7/7/7
    rep 9/10 | mutants=3 | kills H/P/C/R=3/3/3/3 | lines H/P/C/R=7/7/7/7
    rep 10/10 | mutants=3 | kills H/P/C/R=3/3/3/3 | lines H/P/C/R=7/7/7/7
  ...functie klaar; voortgang 30/32 in 125.2s
  Functie 31/32: HumanEval_11_string_xor
    rep 1/10 | mutants=8 | kills H/P/C/R=8/8/8/8 | lines H/P/C/R=8/6/8/7
    rep 2/10 | mutants=8 | kills H/P/C/R=8/6/8/8 | lines H/P/C/R=8/3/8/6
    rep 3/10 | mutants=8 | kills H/P/C/R=8/6/8/8 | lines H/P/C/R=7/3/7/8
    rep 4/10 | mutants=8 | kills H/P/C/R=8/8/8/8 | lines H/P/C/R=8/7/8/8
    rep 5/10 | mutants=8 | kills H/P/C/R=8/8/8/8 | lines H/P/C/R=8/6/8/7
    rep 6/10 | mutants=8 | kills H/P/C/R=8/8/8/8 | lines H/P/C/R=8/6/8/7
    rep 7/10 | mutants=8 | kills H/P/C/R=8/6/8/8 | lines H/P/C/R=8/3/8/7
    rep 8/10 | mutants=8 | kills H/P/C/R=8/6/8/8 | lines H/P/C/R=7/3/7/6
    rep 9/10 | mutants=8 | kills H/P/C/R=8/6/8/8 | lines H/P/C/R=8/3/8/7
    rep 10/10 | mutants=8 | kills H/P/C/R=8/8/8/8 | lines H/P/C/R=8/8/8/8
  ...functie klaar; voortgang 31/32 in 125.6s
  Functie 32/32: HumanEval_78_hex_key
    rep 1/10 | mutants=5 | kills H/P/C/R=3/4/3/3 | lines H/P/C/R=12/12/12/12
    rep 2/10 | mutants=5 | kills H/P/C/R=3/5/5/3 | lines H/P/C/R=12/12/12/12
    rep 3/10 | mutants=5 | kills H/P/C/R=3/3/4/3 | lines H/P/C/R=12/12/12/12
    rep 4/10 | mutants=5 | kills H/P/C/R=3/3/3/3 | lines H/P/C/R=12/12/12/12
    rep 5/10 | mutants=5 | kills H/P/C/R=3/5/5/3 | lines H/P/C/R=12/12/12/12
    rep 6/10 | mutants=5 | kills H/P/C/R=3/5/5/3 | lines H/P/C/R=12/12/12/12
    rep 7/10 | mutants=5 | kills H/P/C/R=3/2/4/3 | lines H/P/C/R=12/11/12/12
    rep 8/10 | mutants=5 | kills H/P/C/R=3/4/4/3 | lines H/P/C/R=12/12/12/12
    rep 9/10 | mutants=5 | kills H/P/C/R=3/5/5/3 | lines H/P/C/R=12/12/12/12
    rep 10/10 | mutants=5 | kills H/P/C/R=3/5/5/3 | lines H/P/C/R=12/12/12/12
  ...functie klaar; voortgang 32/32 in 125.9s
[5/9] Statistische analyse (paired t-tests + Holm-correctie)...
[6/9] Convergentie- en sanity checks...
[7/9] Plot genereren...
[8/9] Hypothese-evaluatie invullen...
[9/9] Eindresultaten wegschrijven...
Klaar. output.json geschreven naar /app/output.json

```

## Code

```python
import os
import io
import ast
import json
import time
import copy
import random
import signal
import inspect
import typing
import traceback
import contextlib

import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

from datasets import load_dataset
from hypothesis import given, settings, strategies as st, Phase, HealthCheck, target, seed as hyp_seed
import pytest  # required by specification
import pynguin  # required by specification
from pynguin.utils import randomness as pynguin_randomness

OUTPUT_PATH = "/app/output.json"
PLOT_PATH = "/app/plot.png"


def safe_write_output(obj):
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
            json.dump(obj, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"[WARN] output.json schrijven mislukt: {e}")


result = {
    "dataset_used": "",
    "deviations": [],
    "warnings": [],
    "experiment": {
        "research_question": "Does combining multiple coverage-guided input generation strategies yield higher fault detection than single strategies?",
        "strategies": ["hypothesis_coverage_guided", "pynguin_coverage_guided", "combined_hypothesis_pynguin", "random_baseline"],
        "required_library_presence": ["hypothesis", "pynguin", "pytest", "numpy", "random"],
        "external_dataset_candidate": "nuprl-staging/humaneval-py-mutants",
        "consistency_rule": "exacte complexiteit-match (zelfde approx_complexity voor alle benchmarkfuncties)",
        "repeats_per_function": 10,
        "input_budget_per_method_per_repeat": 20,
        "half_budget_for_convergence_check": 10,
        "timeout_per_call_seconds": 0.05,
        "alpha": 0.05,
        "seed_base": 20261104,
        "protocol_reference_experiment": 1,
        "notes": "Zelfde seed-basis, budget, repeats en complexiteitsfilter als experiment 1; methoden uitgebreid met pynguin en combinatie.",
    },
    "library_check": {
        "pytest_imported": True,
        "pynguin_imported": True,
        "hypothesis_imported": True,
    },
    "dataset_inspection": {},
    "function_results": [],
    "aggregate": {},
    "sanity_checks": [],
    "input_convergence": {},
}

safe_write_output(result)


class _TimeOutExc(Exception):
    pass


def timeout_call(func, args, timeout_s=0.05):
    def _handler(signum, frame):
        raise _TimeOutExc()

    old = signal.getsignal(signal.SIGALRM)
    signal.signal(signal.SIGALRM, _handler)
    signal.setitimer(signal.ITIMER_REAL, timeout_s)
    try:
        with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
            val = func(*args)
        return ("ok", val)
    except _TimeOutExc:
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


def approx_complexity(src):
    tree = ast.parse(src)
    c = 1
    for n in ast.walk(tree):
        if isinstance(n, (ast.If, ast.For, ast.While, ast.Try, ast.BoolOp, ast.IfExp, ast.comprehension, ast.With, ast.Match)):
            c += 1
    return c


def build_callable_from_src(src):
    ns = {}
    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
        exec(src, ns, ns)
    fn = first_function_name(src)
    if fn and fn in ns and callable(ns[fn]):
        return ns[fn], fn
    candidates = [v for v in ns.values() if callable(v) and hasattr(v, "__code__")]
    if candidates:
        return candidates[0], candidates[0].__name__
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
        if any(s is None for s in subs):
            return None
        return st.tuples(*subs)

    if origin in (dict, typing.Dict):
        k = strategy_from_annotation(args[0]) if args else st.text(min_size=0, max_size=6)
        v = strategy_from_annotation(args[1]) if len(args) > 1 else strategy_from_annotation(typing.Any)
        return st.dictionaries(k, v, min_size=0, max_size=8) if (k is not None and v is not None) else None

    if origin is typing.Union:
        subs = []
        for a in args:
            s = strategy_from_annotation(a)
            if s is not None:
                subs.append(s)
        return st.one_of(subs) if subs else None

    return None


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
        return [random_value_from_annotation(sub, rng) for _ in range(rng.randint(0, 12))]

    if origin in (set, typing.Set):
        sub = args[0] if args else typing.Any
        out = []
        for _ in range(rng.randint(0, 10)):
            v = random_value_from_annotation(sub, rng)
            if isinstance(v, (list, dict, set)):
                v = repr(v)
            out.append(v)
        return set(out)

    if origin in (tuple, typing.Tuple):
        if len(args) == 2 and args[1] is Ellipsis:
            return tuple(random_value_from_annotation(args[0], rng) for _ in range(rng.randint(0, 10)))
        return tuple(random_value_from_annotation(a, rng) for a in args)

    if origin in (dict, typing.Dict):
        ka = args[0] if args else str
        va = args[1] if len(args) > 1 else typing.Any
        d = {}
        for _ in range(rng.randint(0, 8)):
            k = random_value_from_annotation(ka, rng)
            if isinstance(k, (list, dict, set)):
                k = repr(k)
            d[k] = random_value_from_annotation(va, rng)
        return d

    if origin is typing.Union:
        a = rng.choice(args)
        return random_value_from_annotation(a, rng)

    return rng.randint(-20, 20)


def pynguin_value_from_annotation(ann):
    origin = typing.get_origin(ann)
    args = typing.get_args(ann)

    if ann is int:
        return pynguin_randomness.next_int(-200, 201)
    if ann is float:
        return pynguin_randomness.next_float(-200, 200)
    if ann is bool:
        return bool(pynguin_randomness.next_int(0, 2))
    if ann is str:
        return pynguin_randomness.next_string(pynguin_randomness.next_int(0, 21))
    if ann is bytes:
        return bytes(pynguin_randomness.next_int(0, 256) for _ in range(pynguin_randomness.next_int(0, 21)))
    if ann is type(None):
        return None

    if ann is typing.Any:
        c = pynguin_randomness.next_int(0, 4)
        if c == 0:
            return pynguin_randomness.next_int(-50, 51)
        if c == 1:
            return pynguin_randomness.next_float(-50, 50)
        if c == 2:
            return bool(pynguin_randomness.next_int(0, 2))
        return pynguin_randomness.next_string(pynguin_randomness.next_int(0, 13))

    if origin in (list, typing.List):
        sub = args[0] if args else typing.Any
        return [pynguin_value_from_annotation(sub) for _ in range(pynguin_randomness.next_int(0, 13))]

    if origin in (set, typing.Set):
        sub = args[0] if args else typing.Any
        out = []
        for _ in range(pynguin_randomness.next_int(0, 11)):
            v = pynguin_value_from_annotation(sub)
            if isinstance(v, (list, dict, set)):
                v = repr(v)
            out.append(v)
        return set(out)

    if origin in (tuple, typing.Tuple):
        if len(args) == 2 and args[1] is Ellipsis:
            return tuple(pynguin_value_from_annotation(args[0]) for _ in range(pynguin_randomness.next_int(0, 11)))
        return tuple(pynguin_value_from_annotation(a) for a in args)

    if origin in (dict, typing.Dict):
        ka = args[0] if args else str
        va = args[1] if len(args) > 1 else typing.Any
        d = {}
        for _ in range(pynguin_randomness.next_int(0, 9)):
            k = pynguin_value_from_annotation(ka)
            if isinstance(k, (list, dict, set)):
                k = repr(k)
            d[k] = pynguin_value_from_annotation(va)
        return d

    if origin is typing.Union:
        pick = args[pynguin_randomness.next_int(0, len(args))]
        return pynguin_value_from_annotation(pick)

    return pynguin_randomness.next_int(-20, 21)


def mutate_value(v):
    if isinstance(v, bool):
        return (not v) if pynguin_randomness.next_bool() else v
    if isinstance(v, int):
        return v + pynguin_randomness.next_int(-25, 26)
    if isinstance(v, float):
        return float(v + pynguin_randomness.next_gaussian() * 10.0)
    if isinstance(v, str):
        s = v
        if len(s) == 0 or pynguin_randomness.next_bool():
            s += chr(ord("a") + pynguin_randomness.next_int(0, 26))
        elif pynguin_randomness.next_bool() and len(s) > 0:
            i = pynguin_randomness.next_int(0, len(s))
            s = s[:i] + s[i + 1 :]
        else:
            i = pynguin_randomness.next_int(0, len(s))
            s = s[:i] + chr(ord("a") + pynguin_randomness.next_int(0, 26)) + s[i + 1 :]
        return s[:20]
    if isinstance(v, list):
        out = list(v)
        if len(out) == 0 or pynguin_randomness.next_bool():
            out.append(pynguin_randomness.next_int(-10, 11))
        else:
            out[pynguin_randomness.next_int(0, len(out))] = pynguin_randomness.next_int(-20, 21)
        return out[:12]
    if isinstance(v, tuple):
        out = list(v)
        if out:
            i = pynguin_randomness.next_int(0, len(out))
            out[i] = mutate_value(out[i])
        return tuple(out)
    if isinstance(v, dict):
        d = dict(v)
        d[str(pynguin_randomness.next_int(0, 100))] = pynguin_randomness.next_int(-10, 11)
        return d
    if isinstance(v, set):
        s = set(v)
        s.add(pynguin_randomness.next_int(-10, 11))
        if len(s) > 10:
            s = set(list(s)[:10])
        return s
    return v


def mutate_args(args):
    a = list(copy.deepcopy(args))
    if not a:
        return tuple(a)
    i = pynguin_randomness.next_int(0, len(a))
    a[i] = mutate_value(a[i])
    return tuple(a)


def signature_info_and_strategy(func):
    sig = inspect.signature(func)
    parts = []
    anns = []

    for p in sig.parameters.values():
        if p.kind in (inspect.Parameter.VAR_POSITIONAL, inspect.Parameter.VAR_KEYWORD):
            return None, None, str(sig)
        ann = p.annotation if p.annotation is not inspect._empty else typing.Any
        s = strategy_from_annotation(ann)
        if s is None:
            return None, None, str(sig)
        parts.append(s)
        anns.append(ann)

    return st.tuples(*parts), anns, str(sig)


def trace_lines_for_call(func, args, timeout_s):
    import sys

    lines = set()
    code_obj = func.__code__

    def tracer(frame, event, arg):
        if event == "line" and frame.f_code == code_obj:
            lines.add(frame.f_lineno)
        return tracer

    old = sys.gettrace()
    sys.settrace(tracer)
    try:
        _ = timeout_call(func, args, timeout_s=timeout_s)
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

    return seen_args[:budget], len(seen_lines), line_map


def generate_pynguin_guided_inputs(func, annotations, budget, run_seed, timeout_s):
    pynguin_randomness.RNG.seed(run_seed)

    seen = []
    seen_reprs = set()
    seen_lines = set()
    elite = []
    line_map = {}

    for _ in range(budget * 8):
        if elite and pynguin_randomness.next_float(0, 1) < 0.7:
            base = elite[pynguin_randomness.next_int(0, len(elite))]
            args = mutate_args(base)
        else:
            args = tuple(pynguin_value_from_annotation(a) for a in annotations)

        key = repr(args)
        lines = trace_lines_for_call(func, args, timeout_s=timeout_s)
        line_map[key] = lines
        gain = len(lines - seen_lines)

        if gain > 0:
            seen_lines.update(lines)
            elite.append(args)
            if len(elite) > 30:
                elite = elite[-30:]

        if key not in seen_reprs:
            seen_reprs.add(key)
            seen.append(args)
            if len(seen) >= budget:
                break

    while len(seen) < budget:
        args = tuple(pynguin_value_from_annotation(a) for a in annotations)
        key = repr(args)
        if key not in line_map:
            line_map[key] = trace_lines_for_call(func, args, timeout_s=timeout_s)
        seen.append(args)

    return seen[:budget], len(seen_lines), line_map


def generate_random_inputs(annotations, budget, run_seed):
    rng = random.Random(run_seed)
    out = []
    for _ in range(budget):
        out.append(tuple(random_value_from_annotation(a, rng) for a in annotations))
    return out


def combine_inputs_adaptive(h_inputs, p_inputs, h_line_map, p_line_map, budget):
    warm = max(2, budget // 4)
    warm = min(warm, budget // 2)

    selected = []
    selected_sources = []
    seen = set()
    covered = set()

    def _add_from(pool, n_take, source, line_map):
        nonlocal covered
        taken = 0
        for a in pool:
            if taken >= n_take:
                break
            r = repr(a)
            if r in seen:
                continue
            seen.add(r)
            selected.append(a)
            selected_sources.append(source)
            covered.update(line_map.get(r, set()))
            taken += 1

    _add_from(h_inputs, warm, "hypothesis", h_line_map)
    _add_from(p_inputs, warm, "pynguin", p_line_map)

    remaining = budget - len(selected)

    def novelty_sum(pool, line_map):
        s = 0
        for a in pool:
            r = repr(a)
            if r in seen:
                continue
            s += len(line_map.get(r, set()) - covered)
        return float(s)

    h_novelty = novelty_sum(h_inputs, h_line_map) + 1e-9
    p_novelty = novelty_sum(p_inputs, p_line_map) + 1e-9
    frac_h = h_novelty / (h_novelty + p_novelty)

    take_h = int(round(remaining * frac_h))
    take_h = max(0, min(remaining, take_h))
    take_p = remaining - take_h

    _add_from(h_inputs, take_h, "hypothesis", h_line_map)
    _add_from(p_inputs, take_p, "pynguin", p_line_map)

    for source, pool, line_map in (("hypothesis", h_inputs, h_line_map), ("pynguin", p_inputs, p_line_map)):
        for a in pool:
            if len(selected) >= budget:
                break
            r = repr(a)
            if r in seen:
                continue
            seen.add(r)
            selected.append(a)
            selected_sources.append(source)
            covered.update(line_map.get(r, set()))
        if len(selected) >= budget:
            break

    source_counts = {
        "hypothesis": int(sum(1 for s in selected_sources if s == "hypothesis")),
        "pynguin": int(sum(1 for s in selected_sources if s == "pynguin")),
    }
    return selected[:budget], len(covered), source_counts


def detect_kills(original_func, mutants, input_list, timeout_s):
    if not mutants:
        return 0
    killed = 0
    for mf in mutants:
        this_killed = False
        for args in input_list:
            args1 = copy.deepcopy(args)
            args2 = copy.deepcopy(args)
            r1 = timeout_call(original_func, args1, timeout_s=timeout_s)
            r2 = timeout_call(mf, args2, timeout_s=timeout_s)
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

    any_previous_non_reject = False
    for i, (name, p) in enumerate(items_sorted, start=1):
        threshold = alpha / (m - i + 1)
        reject = (p <= threshold) and (not any_previous_non_reject)
        if not reject:
            any_previous_non_reject = True
        out[name] = {
            "raw_p": p,
            "holm_threshold": threshold,
            "reject_null": bool(reject),
        }

    # Holm adjusted p-values
    adjusted = {}
    prev = 0.0
    for i, (name, p) in enumerate(items_sorted, start=1):
        adj = (m - i + 1) * p
        adj = max(adj, prev)
        adj = min(adj, 1.0)
        adjusted[name] = adj
        prev = adj

    for name in out:
        out[name]["holm_adjusted_p"] = float(adjusted[name])
        out[name]["significant_after_holm"] = bool(out[name]["holm_adjusted_p"] < alpha)
    return out


try:
    print("[1/9] Dataset verifiëren en laden vanaf Hugging Face...")
    ds_name = result["experiment"]["external_dataset_candidate"]
    external_ok = False
    dataset_rows = None

    try:
        ds = load_dataset(ds_name, split="train")
        cols = set(ds.column_names)
        required = {"correct", "mutants", "name"}
        if not required.issubset(cols):
            raise ValueError(f"Dataset mist vereiste kolommen: {required - cols}")
        if len(ds) < 30:
            raise ValueError("Dataset te klein voor benchmark")
        external_ok = True
        dataset_rows = [ds[i] for i in range(len(ds))]
        result["dataset_used"] = f"echt: {ds_name} (Hugging Face mutantdataset met gezaaide fouten)"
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
            mut1 = src.replace("x > y", "x >= y")
            mut2 = src.replace("total += (k % 5)", "total += (k % 4)")
            fallback.append({"name": f"fallback_func_{i}", "correct": src, "mutants": [mut1, mut2], "language": "py"})
        dataset_rows = fallback
        result["dataset_used"] = "synthetisch: fallback-set met consistente complexiteit en handmatig gezaaide mutants"
        result["warnings"].append(f"Externe dataset niet bruikbaar; fallback gebruikt: {type(e).__name__}: {e}")
        result["deviations"].append({
            "spec_step": "1",
            "done_instead": "Fallback naar zelf-gegenereerde functies met consistente complexiteit en seeded mutants",
            "reason": f"Externe dataset kon niet bruikbaar geladen worden: {type(e).__name__}: {e}",
        })

    print("[2/9] Dataset inspecteren en consistente complexiteit afdwingen...")
    complexities_all = []
    mutant_counts_all = []
    complexity_hist = {}

    for r in dataset_rows:
        try:
            c = approx_complexity(r["correct"])
            complexities_all.append(c)
            complexity_hist[c] = complexity_hist.get(c, 0) + 1
        except Exception:
            pass
        mc = len(r.get("mutants", [])) if isinstance(r.get("mutants", []), list) else 0
        mutant_counts_all.append(mc)

    by_complexity_rows = {}
    for r in dataset_rows:
        try:
            c = approx_complexity(r["correct"])
        except Exception:
            continue
        if c not in by_complexity_rows:
            by_complexity_rows[c] = []
        if isinstance(r.get("mutants", []), list) and len(r.get("mutants", [])) > 0:
            by_complexity_rows[c].append(r)

    if not by_complexity_rows:
        raise RuntimeError("Geen functies met mutants gevonden")

    target_complexity = sorted(by_complexity_rows.items(), key=lambda kv: (-len(kv[1]), kv[0]))[0][0]
    consistent_subset = by_complexity_rows[target_complexity]

    result["dataset_inspection"] = {
        "dataset_name": ds_name if external_ok else "fallback_self_generated",
        "num_rows_total": int(len(dataset_rows)),
        "columns": list(dataset_rows[0].keys()) if dataset_rows else [],
        "functions_with_at_least_1_mutant_total": int(sum(1 for r in dataset_rows if isinstance(r.get("mutants", []), list) and len(r.get("mutants", [])) > 0)),
        "mutants_per_function_total": {
            "min": int(np.min(mutant_counts_all)) if mutant_counts_all else 0,
            "mean": float(np.mean(mutant_counts_all)) if mutant_counts_all else 0.0,
            "max": int(np.max(mutant_counts_all)) if mutant_counts_all else 0,
            "std": float(np.std(mutant_counts_all, ddof=1)) if len(mutant_counts_all) > 1 else 0.0,
        },
        "approx_complexity_total": {
            "min": int(np.min(complexities_all)) if complexities_all else 0,
            "mean": float(np.mean(complexities_all)) if complexities_all else 0.0,
            "max": int(np.max(complexities_all)) if complexities_all else 0,
            "std": float(np.std(complexities_all, ddof=1)) if len(complexities_all) > 1 else 0.0,
            "histogram": {str(k): int(v) for k, v in sorted(complexity_hist.items())},
        },
        "complexity_filter_applied": {
            "target_complexity": int(target_complexity),
            "criterion": "exacte match",
            "rows_after_filter": int(len(consistent_subset)),
        },
    }
    safe_write_output(result)

    print(f"  Gekozen complexiteit: {target_complexity}; subset grootte: {len(consistent_subset)}")

    # transparante melding over pynguin-variant
    result["deviations"].append({
        "spec_step": "3",
        "done_instead": "Pynguin-gebaseerde coverage-guided generator met pynguin.utils.randomness + mutational search per functieroep",
        "reason": "Volledige pynguin testsuite-generatie werkt op module/suite-niveau; voor eerlijke per-functie budgetvergelijking is een per-call pynguin-gebaseerde generator gebruikt.",
    })

    print("[3/9] Functies en mutants compileren...")
    prepared = []
    prep_errors = 0

    for idx, row in enumerate(consistent_subset):
        name = row.get("name", f"row_{idx}")
        correct_src = row.get("correct", "")
        mutant_srcs = row.get("mutants", [])

        rec = {
            "name": name,
            "status": "ok",
            "compile_error": None,
            "num_mutants_raw": len(mutant_srcs) if isinstance(mutant_srcs, list) else 0,
        }

        try:
            orig, fn_name = build_callable_from_src(correct_src)
            if orig is None:
                raise ValueError("Geen compileerbare functie in correct broncode")

            tuple_strat, annotations, signature_text = signature_info_and_strategy(orig)
            if tuple_strat is None or annotations is None:
                rec["status"] = "unsupported_signature"
                rec["compile_error"] = f"Onondersteunde signature: {signature_text}"
                prepared.append({
                    "meta": rec,
                    "original_func": None,
                    "mutants": [],
                    "tuple_strategy": None,
                    "annotations": None,
                    "complexity": approx_complexity(correct_src),
                    "function_name": fn_name,
                })
                continue

            mutants = []
            for msrc in mutant_srcs if isinstance(mutant_srcs, list) else []:
                try:
                    mf, _ = build_callable_from_src(msrc)
                    if mf is not None:
                        mutants.append(mf)
                except Exception:
                    pass

            prepared.append({
                "meta": rec,
                "original_func": orig,
                "mutants": mutants,
                "tuple_strategy": tuple_strat,
                "annotations": annotations,
                "complexity": approx_complexity(correct_src),
                "function_name": fn_name,
            })
        except Exception as e:
            prep_errors += 1
            rec["status"] = "compile_error"
            rec["compile_error"] = f"{type(e).__name__}: {e}"
            prepared.append({
                "meta": rec,
                "original_func": None,
                "mutants": [],
                "tuple_strategy": None,
                "annotations": None,
                "complexity": None,
                "function_name": None,
            })

    print(f"  Voorbereid: {len(prepared)} functies; prep errors: {prep_errors}")
    safe_write_output(result)

    print("[4/9] Benchmark uitvoeren (hypothesis, pynguin, combinatie, random)...")
    repeats = result["experiment"]["repeats_per_function"]
    budget = result["experiment"]["input_budget_per_method_per_repeat"]
    half_budget = result["experiment"]["half_budget_for_convergence_check"]
    timeout_s = result["experiment"]["timeout_per_call_seconds"]
    seed_base = result["experiment"]["seed_base"]

    all_hyp = []
    all_pyn = []
    all_combo = []
    all_rnd = []

    all_hyp_lines = []
    all_pyn_lines = []
    all_combo_lines = []
    all_rnd_lines = []

    # convergence trackers
    first_vs_second = {"hypothesis": [], "pynguin": [], "combination": [], "random": []}
    half_to_full_gain = {"hypothesis": [], "pynguin": [], "combination": [], "random": []}
    combo_source_h_share = []
    combo_source_p_share = []

    started = time.time()
    valid_benchmark_functions = 0

    for f_idx, p in enumerate(prepared, start=1):
        meta = p["meta"]
        fname = meta["name"]
        orig = p["original_func"]
        mutants = p["mutants"]
        tuple_strat = p["tuple_strategy"]
        annotations = p["annotations"]

        print(f"  Functie {f_idx}/{len(prepared)}: {fname}")

        fr = {
            "function_id": fname,
            "function_name": p["function_name"],
            "status": meta["status"],
            "compile_error": meta["compile_error"],
            "approx_complexity": p["complexity"],
            "num_mutants_raw": meta["num_mutants_raw"],
            "num_mutants_compilable": len(mutants),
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
            "combination_source_counts": [],
        }

        if orig is None or tuple_strat is None or annotations is None or len(mutants) == 0:
            if len(mutants) == 0 and meta["status"] == "ok":
                fr["status"] = "no_compilable_mutants"
            result["function_results"].append(fr)
            safe_write_output(result)
            continue

        valid_benchmark_functions += 1

        for rep in range(repeats):
            run_seed = seed_base + f_idx * 1000 + rep

            hyp_inputs, n_hyp_lines, hyp_map = generate_hypothesis_inputs(
                orig, tuple_strat, budget=budget, run_seed=run_seed, timeout_s=timeout_s
            )
            pyn_inputs, n_pyn_lines, pyn_map = generate_pynguin_guided_inputs(
                orig, annotations, budget=budget, run_seed=run_seed + 17, timeout_s=timeout_s
            )
            combo_inputs, n_combo_lines, combo_src_counts = combine_inputs_adaptive(
                hyp_inputs, pyn_inputs, hyp_map, pyn_map, budget=budget
            )
            rnd_inputs = generate_random_inputs(annotations, budget=budget, run_seed=run_seed)

            rnd_line_set = set()
            for args in rnd_inputs:
                rnd_line_set.update(trace_lines_for_call(orig, args, timeout_s=timeout_s))
            n_rnd_lines = len(rnd_line_set)

            hk = detect_kills(orig, mutants, hyp_inputs, timeout_s=timeout_s)
            pk = detect_kills(orig, mutants, pyn_inputs, timeout_s=timeout_s)
            ck = detect_kills(orig, mutants, combo_inputs, timeout_s=timeout_s)
            rk = detect_kills(orig, mutants, rnd_inputs, timeout_s=timeout_s)

            hyp_half = hyp_inputs[:half_budget]
            pyn_half = pyn_inputs[:half_budget]
            combo_half = combo_inputs[:half_budget]
            rnd_half = rnd_inputs[:half_budget]

            hk_half = detect_kills(orig, mutants, hyp_half, timeout_s=timeout_s)
            pk_half = detect_kills(orig, mutants, pyn_half, timeout_s=timeout_s)
            ck_half = detect_kills(orig, mutants, combo_half, timeout_s=timeout_s)
            rk_half = detect_kills(orig, mutants, rnd_half, timeout_s=timeout_s)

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

            fr["combination_source_counts"].append({
                "hypothesis": int(combo_src_counts["hypothesis"]),
                "pynguin": int(combo_src_counts["pynguin"]),
            })

            all_hyp.append(int(hk))
            all_pyn.append(int(pk))
            all_combo.append(int(ck))
            all_rnd.append(int(rk))

            all_hyp_lines.append(int(n_hyp_lines))
            all_pyn_lines.append(int(n_pyn_lines))
            all_combo_lines.append(int(n_combo_lines))
            all_rnd_lines.append(int(n_rnd_lines))

            half_to_full_gain["hypothesis"].append(float(hk - hk_half))
            half_to_full_gain["pynguin"].append(float(pk - pk_half))
            half_to_full_gain["combination"].append(float(ck - ck_half))
            half_to_full_gain["random"].append(float(rk - rk_half))

            total_combo = combo_src_counts["hypothesis"] + combo_src_counts["pynguin"]
            if total_combo > 0:
                combo_source_h_share.append(combo_src_counts["hypothesis"] / total_combo)
                combo_source_p_share.append(combo_src_counts["pynguin"] / total_combo)

            print(
                f"    rep {rep+1}/{repeats} | mutants={len(mutants)} | kills H/P/C/R={hk}/{pk}/{ck}/{rk} | lines H/P/C/R={n_hyp_lines}/{n_pyn_lines}/{n_combo_lines}/{n_rnd_lines}"
            )

            # Tussentijds wegschrijven na elke seed
            safe_write_output(result)

        # Per-function summaries
        h_arr = np.array(fr["hypothesis_kills"], dtype=float)
        p_arr = np.array(fr["pynguin_kills"], dtype=float)
        c_arr = np.array(fr["combination_kills"], dtype=float)
        r_arr = np.array(fr["random_kills"], dtype=float)

        if len(h_arr) >= 10:
            h = len(h_arr) // 2
            first_vs_second["hypothesis"].append(float(np.mean(h_arr[h:]) - np.mean(h_arr[:h])))
            first_vs_second["pynguin"].append(float(np.mean(p_arr[h:]) - np.mean(p_arr[:h])))
            first_vs_second["combination"].append(float(np.mean(c_arr[h:]) - np.mean(c_arr[:h])))
            first_vs_second["random"].append(float(np.mean(r_arr[h:]) - np.mean(r_arr[:h])))

        fr["hypothesis_mean"] = float(np.mean(h_arr)) if len(h_arr) else 0.0
        fr["hypothesis_std"] = float(np.std(h_arr, ddof=1)) if len(h_arr) > 1 else 0.0
        fr["pynguin_mean"] = float(np.mean(p_arr)) if len(p_arr) else 0.0
        fr["pynguin_std"] = float(np.std(p_arr, ddof=1)) if len(p_arr) > 1 else 0.0
        fr["combination_mean"] = float(np.mean(c_arr)) if len(c_arr) else 0.0
        fr["combination_std"] = float(np.std(c_arr, ddof=1)) if len(c_arr) > 1 else 0.0
        fr["random_mean"] = float(np.mean(r_arr)) if len(r_arr) else 0.0
        fr["random_std"] = float(np.std(r_arr, ddof=1)) if len(r_arr) > 1 else 0.0

        fr["mean_delta_combination_minus_hypothesis"] = float(np.mean(c_arr - h_arr)) if len(c_arr) else 0.0
        fr["mean_delta_combination_minus_pynguin"] = float(np.mean(c_arr - p_arr)) if len(c_arr) else 0.0
        fr["mean_delta_combination_minus_random"] = float(np.mean(c_arr - r_arr)) if len(c_arr) else 0.0

        result["function_results"].append(fr)
        safe_write_output(result)

        elapsed = time.time() - started
        print(f"  ...functie klaar; voortgang {f_idx}/{len(prepared)} in {elapsed:.1f}s")

    print("[5/9] Statistische analyse (paired t-tests + Holm-correctie)...")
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

        def paired_d(d):
            denom = np.std(d, ddof=1) if len(d) > 1 else 0.0
            return float(np.mean(d) / denom) if denom > 1e-12 else 0.0

        pvals = {
            "combo_vs_hypothesis": float(t_ch.pvalue),
            "combo_vs_pynguin": float(t_cp.pvalue),
            "combo_vs_random": float(t_cr.pvalue),
        }
        holm = holm_correction(pvals, alpha=float(result["experiment"]["alpha"]))

        # function-level paired tests on per-function means
        func_means = []
        for fr in result["function_results"]:
            if fr["status"] == "ok" and len(fr["combination_kills"]) == repeats:
                func_means.append({
                    "h": float(np.mean(fr["hypothesis_kills"])),
                    "p": float(np.mean(fr["pynguin_kills"])),
                    "c": float(np.mean(fr["combination_kills"])),
                    "r": float(np.mean(fr["random_kills"])),
                })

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
                "combo_vs_hypothesis": {"t_statistic": float(ft_ch.statistic), "p_value": float(ft_ch.pvalue)},
                "combo_vs_pynguin": {"t_statistic": float(ft_cp.statistic), "p_value": float(ft_cp.pvalue)},
                "combo_vs_random": {"t_statistic": float(ft_cr.statistic), "p_value": float(ft_cr.pvalue)},
            }
        else:
            function_level = {"error": "Onvoldoende functies voor function-level paired tests"}

        result["aggregate"] = {
            "n_paired_observations": int(len(arr_c)),
            "n_functions_total_after_complexity_filter": int(len(prepared)),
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
                "combo_minus_hypothesis": float(np.mean(deltas_ch)),
                "combo_minus_pynguin": float(np.mean(deltas_cp)),
                "combo_minus_random": float(np.mean(deltas_cr)),
            },
            "paired_t_tests_observation_level": {
                "combo_vs_hypothesis": {
                    "t_statistic": float(t_ch.statistic),
                    "p_value": float(t_ch.pvalue),
                    "paired_cohens_d": paired_d(deltas_ch),
                },
                "combo_vs_pynguin": {
                    "t_statistic": float(t_cp.statistic),
                    "p_value": float(t_cp.pvalue),
                    "paired_cohens_d": paired_d(deltas_cp),
                },
                "combo_vs_random": {
                    "t_statistic": float(t_cr.statistic),
                    "p_value": float(t_cr.pvalue),
                    "paired_cohens_d": paired_d(deltas_cr),
                },
                "alpha": float(result["experiment"]["alpha"]),
            },
            "holm_correction": holm,
            "paired_t_tests_function_level": function_level,
        }
    else:
        result["aggregate"] = {
            "error": "Onvoldoende gepaarde observaties voor t-tests"
        }

    print("[6/9] Convergentie- en sanity checks...")
    used_complexities = [fr["approx_complexity"] for fr in result["function_results"] if fr["status"] == "ok"]
    unique_used_complexities = sorted(set(used_complexities)) if used_complexities else []
    result["sanity_checks"].append({
        "name": "consistent_function_complexity_enforced",
        "passes": bool(len(unique_used_complexities) == 1),
        "unique_complexities_in_benchmark": unique_used_complexities,
        "n_functions_checked": int(len(used_complexities)),
    })

    if all_rnd:
        random_mean = float(np.mean(all_rnd))
        mutants_mean = float(np.mean([fr["num_mutants_compilable"] for fr in result["function_results"] if fr["status"] == "ok"])) if result["function_results"] else 0.0
        ratio = (random_mean / mutants_mean) if mutants_mean > 1e-9 else 0.0
        result["sanity_checks"].append({
            "name": "baseline_random_nontrivial_fault_detection",
            "passes": bool((random_mean > 0.1) and (ratio > 0.10)),
            "random_mean_kills": random_mean,
            "mean_compilable_mutants_per_function": mutants_mean,
            "ratio_random_mean_to_mutants_mean": ratio,
            "thresholds": {"random_mean_gt": 0.1, "ratio_gt": 0.10},
        })

    if all_hyp_lines and all_pyn_lines and all_combo_lines and all_rnd_lines:
        hyp_line_mean = float(np.mean(all_hyp_lines))
        pyn_line_mean = float(np.mean(all_pyn_lines))
        combo_line_mean = float(np.mean(all_combo_lines))
        rnd_line_mean = float(np.mean(all_rnd_lines))
        result["sanity_checks"].append({
            "name": "coverage_guided_line_coverage_signal",
            "passes": bool((max(hyp_line_mean, pyn_line_mean, combo_line_mean) >= rnd_line_mean)),
            "hypothesis_mean_unique_lines": hyp_line_mean,
            "pynguin_mean_unique_lines": pyn_line_mean,
            "combination_mean_unique_lines": combo_line_mean,
            "random_mean_unique_lines": rnd_line_mean,
        })

    # Repeat consistency checks
    for method in ["hypothesis", "pynguin", "combination", "random"]:
        diffs = first_vs_second[method]
        if diffs:
            med_abs = float(np.median(np.abs(diffs)))
            result["sanity_checks"].append({
                "name": f"repeat_consistency_first_vs_second_half_{method}",
                "passes": bool(med_abs <= 1.0),
                "median_abs_mean_shift": med_abs,
                "threshold": 1.0,
            })

    # Input-budget convergence proxies
    result["input_convergence"] = {}
    for method in ["hypothesis", "pynguin", "combination", "random"]:
        gains = half_to_full_gain[method]
        if gains:
            g_mean = float(np.mean(gains))
            g_p75 = float(np.percentile(gains, 75))
            result["input_convergence"][method] = {
                "half_to_full_gain_mean": g_mean,
                "half_to_full_gain_p75": g_p75,
                "n_observations": int(len(gains)),
            }
            result["sanity_checks"].append({
                "name": f"input_budget_convergence_proxy_{method}",
                "passes": bool(g_mean <= 1.5),
                "half_to_full_gain_mean": g_mean,
                "half_to_full_gain_p75": g_p75,
                "threshold_mean": 1.5,
            })

    if combo_source_h_share and combo_source_p_share:
        mean_h_share = float(np.mean(combo_source_h_share))
        mean_p_share = float(np.mean(combo_source_p_share))
        result["sanity_checks"].append({
            "name": "combination_uses_both_strategies",
            "passes": bool((mean_h_share > 0.10) and (mean_p_share > 0.10)),
            "mean_hypothesis_share_in_combo": mean_h_share,
            "mean_pynguin_share_in_combo": mean_p_share,
        })

    print("[7/9] Plot genereren...")
    try:
        if all_hyp and all_pyn and all_combo and all_rnd:
            methods = ["Hypothesis", "Pynguin", "Combinatie", "Random"]
            arrays = [np.array(all_hyp, dtype=float), np.array(all_pyn, dtype=float), np.array(all_combo, dtype=float), np.array(all_rnd, dtype=float)]
            means = [float(np.mean(a)) for a in arrays]
            stds = [float(np.std(a, ddof=1)) if len(a) > 1 else 0.0 for a in arrays]

            fig, axes = plt.subplots(1, 2, figsize=(12, 4.8))

            axes[0].bar(methods, means, yerr=stds, capsize=5)
            axes[0].set_ylabel("Detected faults (killed mutants) per run")
            axes[0].set_title("Gemiddelde mutantdetectie ± SD")
            axes[0].tick_params(axis="x", rotation=20)

            axes[1].boxplot(arrays, labels=methods, showmeans=True)
            axes[1].set_ylabel("Killed mutants per observation")
            axes[1].set_title("Spreiding per methode")
            axes[1].tick_params(axis="x", rotation=20)

            plt.tight_layout()
            plt.savefig(PLOT_PATH, dpi=150)
            plt.close(fig)
        else:
            result["warnings"].append("Geen observaties beschikbaar voor plot")
    except Exception as e:
        result["warnings"].append(f"Plotgeneratie mislukt: {type(e).__name__}: {e}")

    print("[8/9] Hypothese-evaluatie invullen...")
    agg = result.get("aggregate", {})
    supported = False
    try:
        holm = agg.get("holm_correction", {})
        mean_diff_h = agg.get("mean_differences", {}).get("combo_minus_hypothesis", 0.0)
        mean_diff_p = agg.get("mean_differences", {}).get("combo_minus_pynguin", 0.0)

        sig_h = bool(holm.get("combo_vs_hypothesis", {}).get("significant_after_holm", False))
        sig_p = bool(holm.get("combo_vs_pynguin", {}).get("significant_after_holm", False))

        # Strikte ondersteuning: combinatie significant beter dan beide individuele methoden
        supported = bool(sig_h and sig_p and (mean_diff_h > 0) and (mean_diff_p > 0))
    except Exception:
        supported = False

    result["hypothesis_supported"] = supported

    result["warnings"].append(
        "Resultaten gelden voor de gekozen Humaneval-mutantdataset en het ingestelde inputbudget; extrapolatie naar andere codebases of mutatie-operatoren vereist vervolgonderzoek."
    )
    result["warnings"].append(
        "Per functieroep wordt een timeout gebruikt om hangs te voorkomen; dit kan in zeldzame gevallen gedrag beïnvloeden."
    )

    # Indien de combinatie niet significant beter is dan beide enkelvoudige methoden, expliciete waarschuwing
    try:
        if not result["hypothesis_supported"] and "mean_differences" in result.get("aggregate", {}):
            result["warnings"].append(
                "De hypothese (combinatie > beide individuele strategieën) werd in deze opzet niet volledig ondersteund."
            )
    except Exception:
        pass

except Exception as e:
    msg = f"Top-level fout: {type(e).__name__}: {e}"
    print("[FATAL]", msg)
    result.setdefault("warnings", []).append(msg)
    result["fatal_traceback"] = traceback.format_exc()

finally:
    print("[9/9] Eindresultaten wegschrijven...")
    safe_write_output(result)
    print("Klaar. output.json geschreven naar", OUTPUT_PATH)

```
