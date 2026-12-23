# Eenheid 40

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

**Hypothese:** Coverage-guided input generation detects a significantly higher number of seeded faults in Python functions compared to random input generation when applied to a standardized dataset with consistent function complexity.

**Onderzoeksvraag:** Does coverage-guided input generation detect more seeded faults in Python functions compared to random input generation when applied to a standardized dataset with consistent function complexity?

**Uitvoering geslaagd:** True (pogingen: 1)

## Specificatie: stappen

1. 1. Verifieer dat een dataset met gestandaardiseerde Python functies met gezaaide fouten beschikbaar is op bijvoorbeeld de Hugging Face dataset repository en download de dataset. Indien niet beschikbaar, val terug op een set van zelf-gegenereerde Python functies met een consistent complexiteitsniveau, door gebruik te maken van vooraf bepaalde complexe patroon.
2. 2. Laad de dataset van Python functies inclusief hun gezaaide fouten.
3. 3. Voor elke Python functie in de dataset, genereer inputs met behulp van zowel coverage-guided als random input-generatie.
4. 4. Gebruik de 'hypothesis' library voor coverage-guided input-generatie en de standaard 'random' library voor random input-generatie.
5. 5. Voer de gegenereerde inputs uit op de functies en meet het aantal gedetecteerde fouten (mutants) met elke methode.
6. 6. Herhaal elke test minimaal 10 keer per functie om variabiliteit te verminderen en gemiddelden en standaardafwijking te berekenen.
7. 7. Gebruik een gepaarde t-test om statistisch significante verschillen in gedetecteerde fouten tussen de twee methodes te analyseren, met een significatieniveau (alpha) van 0.05.
8. 8. Controleer dat de baseline (random method) met redelijke kansen op fouten detectie scoort en dat de input generatie technieken convergent gedrag vertonen door validatie van consistentie in repetitieve runs.
9. 9. Rapporteer het gemiddelde aantal fouten dat werd gedetecteerd door elke techniek, inclusief de spreiding (standaardafwijking) en de resultaten van de statistische toets.

**Verwachte output:** Het experiment zal inzicht geven in de effectiviteit van coverage-guided versus random input-generatie door aantal gedetecteerde fouten en hun statistische significantie te rapporteren. Daarnaast zal het bevestigen of weerleggen van de hypothese plaatsvinden op basis van de significantie van het verschil.

**Dataset (motivatie):** To test this hypothesis, it is crucial to use real Python functions with controlled complexity and known seeded faults. This requires an external dataset that offers standardized Python functions, where faults have been intentionally seeded to ensure consistency across tests. Synthetic data generation would not provide the same reliability in terms of function complexity and fault standardization.

## Output (output.json, lange lijsten ingekort)

```json
{"dataset_used": "echt: nuprl-staging/humaneval-py-mutants (Hugging Face mutantdataset met gezaaide fouten)", "deviations": [], "warnings": ["Resultaten gelden voor de gekozen Humaneval-mutantdataset en het ingestelde inputbudget; extrapolatie naar andere codebases of mutatie-operatoren vereist vervolgonderzoek.", "Per functieroep wordt een timeout gebruikt om hangs te voorkomen; dit kan in zeldzame gevallen gedrag beïnvloeden."], "experiment": {"coverage_guided_library": "hypothesis", "random_library": "random", "required_library_presence": ["hypothesis", "pynguin", "pytest", "numpy"], "external_dataset_candidate": "nuprl-staging/humaneval-py-mutants", "consistency_rule": "exacte complexiteit-match (zelfde approx_complexity voor alle benchmarkfuncties)", "repeats_per_function": 10, "input_budget_per_method_per_repeat": 20, "half_budget_for_convergence_check": 10, "timeout_per_call_seconds": 0.05, "alpha": 0.05, "seed_base": 20261104}, "library_check": {"pytest_imported": true, "pynguin_imported": true}, "dataset_inspection": {"dataset_name": "nuprl-staging/humaneval-py-mutants", "num_rows_total": 141, "columns": ["name", "language", "tests", "prompt", "stop_tokens", "... (3 van 8 items weggelaten)"], "functions_with_at_least_1_mutant_total": 140, "mutants_per_function_total": {"min": 0, "mean": 4.0993, "max": 8, "std": 1.9431}, "approx_complexity_total": {"min": 1, "mean": 3.7447, "max": 16, "std": 2.5813, "histogram": {"1": 20, "2": 30, "3": 22, "4": 32, "5": 17, "6": 8, "7": 4, "8": 2, "9": 1, "11": 1, "12": 1, "14": 1, "15": 1, "16": 1}}, "complexity_filter_applied": {"target_complexity": 4, "criterion": "exacte match", "rows_after_filter": 32}}, "function_results": [{"function_id": "HumanEval_76_is_simple_power", "function_name": "is_simple_power", "status": "ok", "compile_error": null, "approx_complexity": 4, "num_mutants_raw": 7, "num_mutants_compilable": 7, "coverage_guided_kills": [7, 7, 7, 7, 7, "... (5 van 10 items weggelaten; mean=7.0, min=7, max=7)"], "random_kills": [2, 6, 6, 2, 2, "... (5 van 10 items weggelaten; mean=3.4, min=2, max=6)"], "coverage_guided_unique_line_counts": [3, 3, 3, 2, 3, "... (5 van 10 items weggelaten; mean=2.5, min=2, max=3)"], "random_unique_line_counts": [2, 2, 3, 2, 2, "... (5 van 10 items weggelaten; mean=2.3, min=2, max=3)"], "coverage_guided_half_budget_kills": [7, 7, 7, 7, 7, "... (5 van 10 items weggelaten; mean=7.0, min=7, max=7)"], "random_half_budget_kills": [2, 5, 6, 2, 2, "... (5 van 10 items weggelaten; mean=3.1, min=2, max=6)"], "coverage_guided_mean": 7.0, "coverage_guided_std": 0.0, "random_mean": 3.4, "random_std": 1.8974, "mean_delta_cov_minus_random": 3.6, "coverage_guided_half_to_full_gain_mean": 0.0, "random_half_to_full_gain_mean": 0.3}, {"function_id": "HumanEval_156_int_to_mini_roman", "function_name": "int_to_mini_roman", "status": "ok", "compile_error": null, "approx_complexity": 4, "num_mutants_raw": 4, "num_mutants_compilable": 4, "coverage_guided_kills": [4, 4, 4, 3, 4, "... (5 van 10 items weggelaten; mean=3.8, min=3, max=4)"], "random_kills": [4, 4, 4, 4, 4, "... (5 van 10 items weggelaten; mean=4.0, min=4, max=4)"], "coverage_guided_unique_line_counts": [22, 22, 22, 22, 22, "... (5 van 10 items weggelaten; mean=22.0, min=22, max=22)"], "random_unique_line_counts": [22, 22, 22, 22, 22, "... (5 van 10 items weggelaten; mean=22.0, min=22, max=22)"], "coverage_guided_half_budget_kills": [3, 4, 4, 3, 4, "... (5 van 10 items weggelaten; mean=3.4, min=3, max=4)"], "random_half_budget_kills": [4, 4, 4, 4, 4, "... (5 van 10 items weggelaten; mean=3.5, min=2, max=4)"], "coverage_guided_mean": 3.8, "coverage_guided_std": 0.4216, "random_mean": 4.0, "random_std": 0.0, "mean_delta_cov_minus_random": -0.2, "coverage_guided_half_to_full_gain_mean": 0.4, "random_half_to_full_gain_mean": 0.5}, {"function_id": "HumanEval_135_can_arrange", "function_name": "can_arrange", "status": "ok", "compile_error": null, "approx_complexity": 4, "num_mutants_raw": 4, "num_mutants_compilable": 4, "coverage_guided_kills": [4, 4, 4, 4, 4, "... (5 van 10 items weggelaten; mean=4.0, min=4, max=4)"], "random_kills": [4, 4, 4, 4, 4, "... (5 van 10 items weggelaten; mean=4.0, min=4, max=4)"], "coverage_guided_unique_line_counts": [8, 8, 8, 8, 8, "... (5 van 10 items weggelaten; mean=8.0, min=8, max=8)"], "random_unique_line_counts": [8, 8, 8, 8, 8, "... (5 van 10 items weggelaten; mean=8.0, min=8, max=8)"], "coverage_guided_half_budget_kills": [4, 4, 4, 4, 4, "... (5 van 10 items weggelaten; mean=4.0, min=4, max=4)"], "random_half_budget_kills": [4, 4, 4, 4, 4, "... (5 van 10 items weggelaten; mean=4.0, min=4, max=4)"], "coverage_guided_mean": 4.0, "coverage_guided_std": 0.0, "random_mean": 4.0, "random_std": 0.0, "mean_delta_cov_minus_random": 0.0, "coverage_guided_half_to_full_gain_mean": 0.0, "random_half_to_full_gain_mean": 0.0}, {"function_id": "HumanEval_31_is_prime", "function_name": "is_prime", "status": "ok", "compile_error": null, "approx_complexity": 4, "num_mutants_raw": 8, "num_mutants_compilable": 8, "coverage_guided_kills": [7, 8, 7, 7, 7, "... (5 van 10 items weggelaten; mean=7.3, min=7, max=8)"], "random_kills": [8, 7, 7, 7, 7, "... (5 van 10 items weggelaten; mean=7.2, min=7, max=8)"], "coverage_guided_unique_line_counts": [6, 6, 6, 6, 5, "... (5 van 10 items weggelaten; mean=5.9, min=5, max=6)"], "random_unique_line_counts": [6, 6, 6, 6, 6, "... (5 van 10 items weggelaten; mean=6.0, min=6, max=6)"], "coverage_guided_half_budget_kills": [7, 8, 7, 7, 7, "... (5 van 10 items weggelaten; mean=7.0, min=6, max=8)"], "random_half_budget_kills": [7, 7, 7, 7, 7, "... (5 van 10 items weggelaten; mean=7.1, min=7, max=8)"], "coverage_guided_mean": 7.3, "coverage_guided_std": 0.483, "random_mean": 7.2, "random_std": 0.4216, "mean_delta_cov_minus_random": 0.1, "coverage_guided_half_to_full_gain_mean": 0.3, "random_half_to_full_gain_mean": 0.1}, {"function_id": "HumanEval_98_count_upper", "function_name": "count_upper", "status": "ok", "compile_error": null, "approx_complexity": 4, "num_mutants_raw": 5, "num_mutants_compilable": 5, "coverage_guided_kills": [3, 3, 3, 3, 3, "... (5 van 10 items weggelaten; mean=3.0, min=3, max=3)"], "random_kills": [3, 3, 3, 3, 3, "... (5 van 10 items weggelaten; mean=3.0, min=3, max=3)"], "coverage_guided_unique_line_counts": [5, 5, 5, 5, 5, "... (5 van 10 items weggelaten; mean=5.0, min=5, max=5)"], "random_unique_line_counts": [5, 5, 5, 5, 5, "... (5 van 10 items weggelaten; mean=5.0, min=5, max=5)"], "coverage_guided_half_budget_kills": [3, 3, 1, 3, 3, "... (5 van 10 items weggelaten; mean=2.8, min=1, max=3)"], "random_half_budget_kills": [3, 3, 3, 3, 3, "... (5 van 10 items weggelaten; mean=2.8, min=1, max=3)"], "coverage_guided_mean": 3.0, "coverage_guided_std": 0.0, "random_mean": 3.0, "random_std": 0.0, "mean_delta_cov_minus_random": 0.0, "coverage_guided_half_to_full_gain_mean": 0.2, "random_half_to_full_gain_mean": 0.2}, "... (27 van 32 items weggelaten)"], "aggregate": {"n_paired_observations": 320, "n_functions_total_after_complexity_filter": 32, "n_functions_benchmarked": 32, "coverage_guided_mean_detected_faults": 4.1813, "coverage_guided_std_detected_faults": 2.099, "random_mean_detected_faults": 3.6594, "random_std_detected_faults": 2.177, "mean_difference_cov_minus_random": 0.5219, "paired_t_test_observation_level": {"t_statistic": 7.3131, "p_value": 0.0, "alpha": 0.05, "significant": true}, "effect_size_observation_level": {"paired_cohens_d": 0.4088}, "paired_t_test_function_level": {"n_functions": 32, "t_statistic": 2.6937, "p_value": 0.0113, "alpha": 0.05, "significant": true}, "effect_size_function_level": {"paired_cohens_d": 0.4762}}, "sanity_checks": [{"name": "consistent_function_complexity_enforced", "passes": true, "unique_complexities_in_benchmark": [4], "n_functions_checked": 32}, {"name": "baseline_random_nontrivial_fault_detection", "passes": true, "random_mean_kills": 3.6594, "mean_compilable_mutants_per_function": 4.875, "ratio_random_mean_to_mutants_mean": 0.7506, "thresholds": {"random_mean_gt": 0.1, "ratio_gt": 0.15}}, {"name": "coverage_signal_effective", "passes": true, "coverage_guided_mean_unique_lines": 7.2812, "random_mean_unique_lines": 7.2219}, {"name": "repeat_consistency_first_vs_second_half", "passes": true, "coverage_median_abs_mean_shift": 0.0, "random_median_abs_mean_shift": 0.0, "threshold": 1.0}, {"name": "input_budget_convergence_proxy", "passes": true, "coverage_mean_half_to_full_gain": 0.1969, "random_mean_half_to_full_gain": 0.2156, "coverage_p75_half_to_full_gain": 0.0, "random_p75_half_to_full_gain": 0.0, "threshold_mean": 1.5}], "hypothesis_supported": true}
```

## Stdout (laatste 3000 tekens)

```
s cov/rnd=3/3 | lines cov/rnd=5/4
    rep 3/10 | mutants=3 | kills cov/rnd=1/1 | lines cov/rnd=4/4
    rep 4/10 | mutants=3 | kills cov/rnd=3/1 | lines cov/rnd=4/4
    rep 5/10 | mutants=3 | kills cov/rnd=1/1 | lines cov/rnd=4/4
    rep 6/10 | mutants=3 | kills cov/rnd=1/1 | lines cov/rnd=4/4
    rep 7/10 | mutants=3 | kills cov/rnd=1/1 | lines cov/rnd=4/4
    rep 8/10 | mutants=3 | kills cov/rnd=1/1 | lines cov/rnd=4/4
    rep 9/10 | mutants=3 | kills cov/rnd=3/1 | lines cov/rnd=4/4
    rep 10/10 | mutants=3 | kills cov/rnd=1/3 | lines cov/rnd=4/4
  ...functie klaar; voortgang 29/32 in 71.2s
  Functie 30/32: HumanEval_121_solution
    rep 1/10 | mutants=3 | kills cov/rnd=3/3 | lines cov/rnd=7/7
    rep 2/10 | mutants=3 | kills cov/rnd=3/3 | lines cov/rnd=7/7
    rep 3/10 | mutants=3 | kills cov/rnd=3/3 | lines cov/rnd=7/7
    rep 4/10 | mutants=3 | kills cov/rnd=3/3 | lines cov/rnd=7/7
    rep 5/10 | mutants=3 | kills cov/rnd=3/3 | lines cov/rnd=7/7
    rep 6/10 | mutants=3 | kills cov/rnd=3/3 | lines cov/rnd=7/7
    rep 7/10 | mutants=3 | kills cov/rnd=3/3 | lines cov/rnd=7/7
    rep 8/10 | mutants=3 | kills cov/rnd=3/3 | lines cov/rnd=7/7
    rep 9/10 | mutants=3 | kills cov/rnd=3/3 | lines cov/rnd=7/7
    rep 10/10 | mutants=3 | kills cov/rnd=3/3 | lines cov/rnd=7/7
  ...functie klaar; voortgang 30/32 in 71.5s
  Functie 31/32: HumanEval_11_string_xor
    rep 1/10 | mutants=8 | kills cov/rnd=8/8 | lines cov/rnd=8/7
    rep 2/10 | mutants=8 | kills cov/rnd=8/8 | lines cov/rnd=8/6
    rep 3/10 | mutants=8 | kills cov/rnd=8/8 | lines cov/rnd=7/8
    rep 4/10 | mutants=8 | kills cov/rnd=8/8 | lines cov/rnd=8/8
    rep 5/10 | mutants=8 | kills cov/rnd=8/8 | lines cov/rnd=8/7
    rep 6/10 | mutants=8 | kills cov/rnd=8/8 | lines cov/rnd=8/7
    rep 7/10 | mutants=8 | kills cov/rnd=8/8 | lines cov/rnd=8/7
    rep 8/10 | mutants=8 | kills cov/rnd=8/8 | lines cov/rnd=7/6
    rep 9/10 | mutants=8 | kills cov/rnd=8/8 | lines cov/rnd=8/7
    rep 10/10 | mutants=8 | kills cov/rnd=8/8 | lines cov/rnd=8/8
  ...functie klaar; voortgang 31/32 in 71.6s
  Functie 32/32: HumanEval_78_hex_key
    rep 1/10 | mutants=5 | kills cov/rnd=3/3 | lines cov/rnd=12/12
    rep 2/10 | mutants=5 | kills cov/rnd=3/3 | lines cov/rnd=12/12
    rep 3/10 | mutants=5 | kills cov/rnd=3/3 | lines cov/rnd=12/12
    rep 4/10 | mutants=5 | kills cov/rnd=3/3 | lines cov/rnd=12/12
    rep 5/10 | mutants=5 | kills cov/rnd=3/3 | lines cov/rnd=12/12
    rep 6/10 | mutants=5 | kills cov/rnd=3/3 | lines cov/rnd=12/12
    rep 7/10 | mutants=5 | kills cov/rnd=3/3 | lines cov/rnd=12/12
    rep 8/10 | mutants=5 | kills cov/rnd=3/3 | lines cov/rnd=12/12
    rep 9/10 | mutants=5 | kills cov/rnd=3/3 | lines cov/rnd=12/12
    rep 10/10 | mutants=5 | kills cov/rnd=3/3 | lines cov/rnd=12/12
  ...functie klaar; voortgang 32/32 in 71.8s
[5/8] Statistische analyse...
[6/8] Sanity checks uitvoeren...
[7/8] Plot genereren...
[8/8] Conclusievelden invullen...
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
        "coverage_guided_library": "hypothesis",
        "random_library": "random",
        "required_library_presence": ["hypothesis", "pynguin", "pytest", "numpy"],
        "external_dataset_candidate": "nuprl-staging/humaneval-py-mutants",
        "consistency_rule": "exacte complexiteit-match (zelfde approx_complexity voor alle benchmarkfuncties)",
        "repeats_per_function": 10,
        "input_budget_per_method_per_repeat": 20,
        "half_budget_for_convergence_check": 10,
        "timeout_per_call_seconds": 0.05,
        "alpha": 0.05,
        "seed_base": 20261104,
    },
    "library_check": {
        "pytest_imported": True,
        "pynguin_imported": True,
    },
    "dataset_inspection": {},
    "function_results": [],
    "aggregate": {},
    "sanity_checks": [],
}

safe_write_output(result)


# ------------------------- helpers -------------------------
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
        subs = [strategy_from_annotation(a) for a in args]
        subs = [s for s in subs if s is not None]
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


def generate_coverage_guided_inputs(func, tuple_strategy, budget, run_seed, timeout_s):
    if tuple_strategy is None:
        return [], 0

    seen_args = []
    seen_reprs = set()
    seen_lines = set()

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
        seen_lines.update(lines)
        target(float(len(seen_lines)))

        key = repr(args)
        if key not in seen_reprs:
            seen_reprs.add(key)
            seen_args.append(args)

    try:
        _driver()
    except Exception:
        # Hypothesis failures should not crash full benchmark
        pass

    return seen_args, len(seen_lines)


def generate_random_inputs(annotations, budget, run_seed):
    rng = random.Random(run_seed)
    out = []
    for _ in range(budget):
        out.append(tuple(random_value_from_annotation(a, rng) for a in annotations))
    return out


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


# ------------------------- main experiment -------------------------
try:
    print("[1/8] Dataset verifiëren en laden vanaf Hugging Face...")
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
        # Fallback met consistente complexiteit (alle functies zelfde patroon)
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

    print("[2/8] Dataset inspecteren en consistente complexiteit afdwingen...")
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

    # Kies complexiteitsniveau met meeste bruikbare voorbeelden (en mutants >0)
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

    print("[3/8] Functies en mutants compileren...")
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

    print("[4/8] Benchmark coverage-guided vs random uitvoeren...")
    repeats = result["experiment"]["repeats_per_function"]
    budget = result["experiment"]["input_budget_per_method_per_repeat"]
    half_budget = result["experiment"]["half_budget_for_convergence_check"]
    timeout_s = result["experiment"]["timeout_per_call_seconds"]
    seed_base = result["experiment"]["seed_base"]

    all_cov_obs = []
    all_rnd_obs = []
    all_cov_lines = []
    all_rnd_lines = []

    # For consistency/convergence checks
    first_half_vs_second_half_diffs_cov = []
    first_half_vs_second_half_diffs_rnd = []
    half_to_full_gain_cov = []
    half_to_full_gain_rnd = []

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
            "coverage_guided_kills": [],
            "random_kills": [],
            "coverage_guided_unique_line_counts": [],
            "random_unique_line_counts": [],
            "coverage_guided_half_budget_kills": [],
            "random_half_budget_kills": [],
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

            cov_inputs, n_cov_lines = generate_coverage_guided_inputs(
                orig, tuple_strat, budget=budget, run_seed=run_seed, timeout_s=timeout_s
            )
            rnd_inputs = generate_random_inputs(annotations, budget=budget, run_seed=run_seed)

            # Random coverage estimate
            rnd_line_set = set()
            for args in rnd_inputs:
                rnd_line_set.update(trace_lines_for_call(orig, args, timeout_s=timeout_s))
            n_rnd_lines = len(rnd_line_set)

            ck = detect_kills(orig, mutants, cov_inputs, timeout_s=timeout_s)
            rk = detect_kills(orig, mutants, rnd_inputs, timeout_s=timeout_s)

            cov_half_inputs = cov_inputs[:half_budget]
            rnd_half_inputs = rnd_inputs[:half_budget]
            ck_half = detect_kills(orig, mutants, cov_half_inputs, timeout_s=timeout_s)
            rk_half = detect_kills(orig, mutants, rnd_half_inputs, timeout_s=timeout_s)

            fr["coverage_guided_kills"].append(int(ck))
            fr["random_kills"].append(int(rk))
            fr["coverage_guided_unique_line_counts"].append(int(n_cov_lines))
            fr["random_unique_line_counts"].append(int(n_rnd_lines))
            fr["coverage_guided_half_budget_kills"].append(int(ck_half))
            fr["random_half_budget_kills"].append(int(rk_half))

            all_cov_obs.append(int(ck))
            all_rnd_obs.append(int(rk))
            all_cov_lines.append(int(n_cov_lines))
            all_rnd_lines.append(int(n_rnd_lines))

            print(
                f"    rep {rep+1}/{repeats} | mutants={len(mutants)} | kills cov/rnd={ck}/{rk} | lines cov/rnd={n_cov_lines}/{n_rnd_lines}"
            )

        # Per-function summary
        cov_arr = np.array(fr["coverage_guided_kills"], dtype=float)
        rnd_arr = np.array(fr["random_kills"], dtype=float)
        cov_half_arr = np.array(fr["coverage_guided_half_budget_kills"], dtype=float)
        rnd_half_arr = np.array(fr["random_half_budget_kills"], dtype=float)

        fr["coverage_guided_mean"] = float(np.mean(cov_arr)) if len(cov_arr) else 0.0
        fr["coverage_guided_std"] = float(np.std(cov_arr, ddof=1)) if len(cov_arr) > 1 else 0.0
        fr["random_mean"] = float(np.mean(rnd_arr)) if len(rnd_arr) else 0.0
        fr["random_std"] = float(np.std(rnd_arr, ddof=1)) if len(rnd_arr) > 1 else 0.0
        fr["mean_delta_cov_minus_random"] = float(np.mean(cov_arr - rnd_arr)) if len(cov_arr) else 0.0

        fr["coverage_guided_half_to_full_gain_mean"] = float(np.mean(cov_arr - cov_half_arr)) if len(cov_arr) else 0.0
        fr["random_half_to_full_gain_mean"] = float(np.mean(rnd_arr - rnd_half_arr)) if len(rnd_arr) else 0.0

        if len(cov_arr) >= 10:
            h = len(cov_arr) // 2
            first_half_vs_second_half_diffs_cov.append(float(np.mean(cov_arr[h:]) - np.mean(cov_arr[:h])))
            first_half_vs_second_half_diffs_rnd.append(float(np.mean(rnd_arr[h:]) - np.mean(rnd_arr[:h])))

        half_to_full_gain_cov.extend(list((cov_arr - cov_half_arr).astype(float)))
        half_to_full_gain_rnd.extend(list((rnd_arr - rnd_half_arr).astype(float)))

        result["function_results"].append(fr)
        safe_write_output(result)

        elapsed = time.time() - started
        print(f"  ...functie klaar; voortgang {f_idx}/{len(prepared)} in {elapsed:.1f}s")

    print("[5/8] Statistische analyse...")
    if len(all_cov_obs) >= 2 and len(all_cov_obs) == len(all_rnd_obs):
        cov_np = np.array(all_cov_obs, dtype=float)
        rnd_np = np.array(all_rnd_obs, dtype=float)
        deltas = cov_np - rnd_np

        t_obs = stats.ttest_rel(cov_np, rnd_np)
        d_denom_obs = np.std(deltas, ddof=1) if len(deltas) > 1 else 0.0
        cohen_d_obs = float(np.mean(deltas) / d_denom_obs) if d_denom_obs > 1e-12 else 0.0

        # Function-level paired test on per-function means
        per_func_cov = []
        per_func_rnd = []
        for fr in result["function_results"]:
            if fr["status"] == "ok" and len(fr["coverage_guided_kills"]) == repeats and len(fr["random_kills"]) == repeats:
                per_func_cov.append(float(np.mean(fr["coverage_guided_kills"])))
                per_func_rnd.append(float(np.mean(fr["random_kills"])))

        if len(per_func_cov) >= 2:
            pfc = np.array(per_func_cov, dtype=float)
            pfr = np.array(per_func_rnd, dtype=float)
            pfd = pfc - pfr
            t_func = stats.ttest_rel(pfc, pfr)
            d_denom_func = np.std(pfd, ddof=1) if len(pfd) > 1 else 0.0
            cohen_d_func = float(np.mean(pfd) / d_denom_func) if d_denom_func > 1e-12 else 0.0
        else:
            t_func = None
            cohen_d_func = None

        result["aggregate"] = {
            "n_paired_observations": int(len(cov_np)),
            "n_functions_total_after_complexity_filter": int(len(prepared)),
            "n_functions_benchmarked": int(valid_benchmark_functions),
            "coverage_guided_mean_detected_faults": float(np.mean(cov_np)),
            "coverage_guided_std_detected_faults": float(np.std(cov_np, ddof=1)) if len(cov_np) > 1 else 0.0,
            "random_mean_detected_faults": float(np.mean(rnd_np)),
            "random_std_detected_faults": float(np.std(rnd_np, ddof=1)) if len(rnd_np) > 1 else 0.0,
            "mean_difference_cov_minus_random": float(np.mean(deltas)),
            "paired_t_test_observation_level": {
                "t_statistic": float(t_obs.statistic),
                "p_value": float(t_obs.pvalue),
                "alpha": float(result["experiment"]["alpha"]),
                "significant": bool(t_obs.pvalue < result["experiment"]["alpha"]),
            },
            "effect_size_observation_level": {
                "paired_cohens_d": cohen_d_obs
            },
            "paired_t_test_function_level": (
                {
                    "n_functions": int(len(per_func_cov)),
                    "t_statistic": float(t_func.statistic),
                    "p_value": float(t_func.pvalue),
                    "alpha": float(result["experiment"]["alpha"]),
                    "significant": bool(t_func.pvalue < result["experiment"]["alpha"]),
                }
                if t_func is not None
                else {"error": "Onvoldoende functies voor function-level t-test"}
            ),
            "effect_size_function_level": (
                {"paired_cohens_d": cohen_d_func} if cohen_d_func is not None else {"paired_cohens_d": None}
            ),
        }
    else:
        result["aggregate"] = {
            "error": "Onvoldoende gepaarde observaties voor t-test"
        }

    print("[6/8] Sanity checks uitvoeren...")
    # 1) Complexiteit consistentie (kritische check uit feedback)
    used_complexities = [fr["approx_complexity"] for fr in result["function_results"] if fr["status"] == "ok"]
    unique_used_complexities = sorted(set(used_complexities)) if used_complexities else []
    result["sanity_checks"].append({
        "name": "consistent_function_complexity_enforced",
        "passes": bool(len(unique_used_complexities) == 1),
        "unique_complexities_in_benchmark": unique_used_complexities,
        "n_functions_checked": int(len(used_complexities)),
    })

    # 2) Baseline random non-trivial
    if all_rnd_obs:
        random_mean = float(np.mean(all_rnd_obs))
        mutants_mean = float(np.mean([fr["num_mutants_compilable"] for fr in result["function_results"] if fr["status"] == "ok"])) if result["function_results"] else 0.0
        ratio = (random_mean / mutants_mean) if mutants_mean > 1e-9 else 0.0
        result["sanity_checks"].append({
            "name": "baseline_random_nontrivial_fault_detection",
            "passes": bool((random_mean > 0.1) and (ratio > 0.15)),
            "random_mean_kills": random_mean,
            "mean_compilable_mutants_per_function": mutants_mean,
            "ratio_random_mean_to_mutants_mean": ratio,
            "thresholds": {"random_mean_gt": 0.1, "ratio_gt": 0.15},
        })

    # 3) Coverage signal effectief
    if all_cov_lines and all_rnd_lines:
        cov_line_mean = float(np.mean(all_cov_lines))
        rnd_line_mean = float(np.mean(all_rnd_lines))
        result["sanity_checks"].append({
            "name": "coverage_signal_effective",
            "passes": bool(cov_line_mean >= rnd_line_mean),
            "coverage_guided_mean_unique_lines": cov_line_mean,
            "random_mean_unique_lines": rnd_line_mean,
        })

    # 4) Repeat consistency (first half vs second half)
    if first_half_vs_second_half_diffs_cov and first_half_vs_second_half_diffs_rnd:
        cov_med_abs = float(np.median(np.abs(first_half_vs_second_half_diffs_cov)))
        rnd_med_abs = float(np.median(np.abs(first_half_vs_second_half_diffs_rnd)))
        result["sanity_checks"].append({
            "name": "repeat_consistency_first_vs_second_half",
            "passes": bool((cov_med_abs <= 1.0) and (rnd_med_abs <= 1.0)),
            "coverage_median_abs_mean_shift": cov_med_abs,
            "random_median_abs_mean_shift": rnd_med_abs,
            "threshold": 1.0,
        })

    # 5) Budget convergence proxy: gain from half budget to full budget should not be huge
    if half_to_full_gain_cov and half_to_full_gain_rnd:
        cov_gain_mean = float(np.mean(half_to_full_gain_cov))
        rnd_gain_mean = float(np.mean(half_to_full_gain_rnd))
        cov_gain_p75 = float(np.percentile(half_to_full_gain_cov, 75))
        rnd_gain_p75 = float(np.percentile(half_to_full_gain_rnd, 75))
        result["sanity_checks"].append({
            "name": "input_budget_convergence_proxy",
            "passes": bool((cov_gain_mean <= 1.5) and (rnd_gain_mean <= 1.5)),
            "coverage_mean_half_to_full_gain": cov_gain_mean,
            "random_mean_half_to_full_gain": rnd_gain_mean,
            "coverage_p75_half_to_full_gain": cov_gain_p75,
            "random_p75_half_to_full_gain": rnd_gain_p75,
            "threshold_mean": 1.5,
        })

    print("[7/8] Plot genereren...")
    try:
        if all_cov_obs and all_rnd_obs:
            cov = np.array(all_cov_obs, dtype=float)
            rnd = np.array(all_rnd_obs, dtype=float)
            deltas = cov - rnd

            cov_mean = float(np.mean(cov))
            rnd_mean = float(np.mean(rnd))
            cov_std = float(np.std(cov, ddof=1)) if len(cov) > 1 else 0.0
            rnd_std = float(np.std(rnd, ddof=1)) if len(rnd) > 1 else 0.0

            fig, axes = plt.subplots(1, 2, figsize=(12, 4.8))

            axes[0].bar(["Coverage-guided", "Random"], [cov_mean, rnd_mean], yerr=[cov_std, rnd_std], capsize=5)
            axes[0].set_ylabel("Detected faults (killed mutants) per run")
            axes[0].set_title("Gemiddelde mutantdetectie ± SD")

            axes[1].hist(deltas, bins=20)
            axes[1].axvline(float(np.mean(deltas)), linestyle="--")
            axes[1].set_title("Delta-verdeling (coverage - random)")
            axes[1].set_xlabel("Delta killed mutants")
            axes[1].set_ylabel("Frequentie")

            plt.tight_layout()
            plt.savefig(PLOT_PATH, dpi=150)
            plt.close(fig)
        else:
            result["warnings"].append("Geen observaties beschikbaar voor plot")
    except Exception as e:
        result["warnings"].append(f"Plotgeneratie mislukt: {type(e).__name__}: {e}")

    print("[8/8] Conclusievelden invullen...")
    if "paired_t_test_function_level" in result.get("aggregate", {}):
        t_func = result["aggregate"]["paired_t_test_function_level"]
        mean_diff = result["aggregate"].get("mean_difference_cov_minus_random", 0.0)
        if isinstance(t_func, dict) and "significant" in t_func:
            result["hypothesis_supported"] = bool(t_func["significant"] and (mean_diff > 0))
        else:
            result["hypothesis_supported"] = False
    else:
        result["hypothesis_supported"] = False

    result["warnings"].append(
        "Resultaten gelden voor de gekozen Humaneval-mutantdataset en het ingestelde inputbudget; extrapolatie naar andere codebases of mutatie-operatoren vereist vervolgonderzoek."
    )
    result["warnings"].append(
        "Per functieroep wordt een timeout gebruikt om hangs te voorkomen; dit kan in zeldzame gevallen gedrag beïnvloeden."
    )

except Exception as e:
    msg = f"Top-level fout: {type(e).__name__}: {e}"
    print("[FATAL]", msg)
    result.setdefault("warnings", []).append(msg)
    result["fatal_traceback"] = traceback.format_exc()

finally:
    safe_write_output(result)
    print("Klaar. output.json geschreven naar", OUTPUT_PATH)

```
