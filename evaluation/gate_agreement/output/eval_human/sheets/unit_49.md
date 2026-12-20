# Eenheid 49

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
{"dataset_used": "echt: nuprl-staging/humaneval-py-mutants (Hugging Face, externe mutantdataset met gezaaide fouten)", "deviations": [], "warnings": ["Resultaten gelden voor de gebruikte mutantdataset en ingestelde inputbudgetten; generalisatie naar andere codebases of mutatie-operatoren vereist vervolgonderzoek."], "experiment": {"coverage_guided_library": "hypothesis", "random_library": "random", "additional_required_libraries_checked": ["pytest", "pynguin"], "dataset_candidate": "nuprl-staging/humaneval-py-mutants", "repeats_per_function": 10, "input_budget_per_method_per_repeat": 40, "half_budget_for_convergence_check": 20, "timeout_per_call_seconds": 0.02, "alpha": 0.05, "seed_base": 202600}, "library_check": {"pytest_imported": true, "pynguin_imported": true}, "dataset_inspection": {"dataset_name": "nuprl-staging/humaneval-py-mutants", "num_rows": 141, "columns": ["name", "language", "tests", "prompt", "stop_tokens", "... (3 van 8 items weggelaten)"], "functions_with_at_least_1_mutant": 140, "mutants_per_function": {"min": 0, "mean": 4.0993, "max": 8, "std": 1.9431}, "approx_complexity": {"min": 1, "mean": 3.7447, "max": 16, "std": 2.5813}}, "function_results": [{"function_id": "HumanEval_76_is_simple_power", "function_name": "is_simple_power", "status": "ok", "compile_error": null, "approx_complexity": 4, "num_mutants_raw": 7, "num_mutants_compilable": 7, "coverage_guided_kills": [7, 7, 7, 7, 7, "... (5 van 10 items weggelaten; mean=7.0, min=7, max=7)"], "random_kills": [4, 3, 2, 3, 7, "... (5 van 10 items weggelaten; mean=4.0, min=2, max=7)"], "coverage_guided_unique_line_counts": [3, 3, 3, 3, 3, "... (5 van 10 items weggelaten; mean=3.0, min=3, max=3)"], "random_unique_line_counts": [3, 3, 2, 3, 3, "... (5 van 10 items weggelaten; mean=2.8, min=2, max=3)"], "coverage_guided_half_budget_kills": [7, 7, 7, 7, 7, "... (5 van 10 items weggelaten; mean=7.0, min=7, max=7)"], "random_half_budget_kills": [4, 3, 2, 2, 6, "... (5 van 10 items weggelaten; mean=3.7, min=2, max=7)"], "coverage_guided_mean": 7.0, "coverage_guided_std": 0.0, "random_mean": 4.0, "random_std": 1.9437, "mean_delta_cov_minus_random": 3.0, "coverage_guided_half_to_full_gain_mean": 0.0, "random_half_to_full_gain_mean": 0.3}, {"function_id": "HumanEval_3_below_zero", "function_name": "below_zero", "status": "ok", "compile_error": null, "approx_complexity": 3, "num_mutants_raw": 3, "num_mutants_compilable": 3, "coverage_guided_kills": [3, 3, 3, 3, 3, "... (5 van 10 items weggelaten; mean=3.0, min=3, max=3)"], "random_kills": [2, 2, 2, 2, 2, "... (5 van 10 items weggelaten; mean=2.0, min=2, max=2)"], "coverage_guided_unique_line_counts": [6, 6, 6, 6, 6, "... (5 van 10 items weggelaten; mean=6.0, min=6, max=6)"], "random_unique_line_counts": [6, 6, 6, 6, 6, "... (5 van 10 items weggelaten; mean=6.0, min=6, max=6)"], "coverage_guided_half_budget_kills": [3, 3, 3, 3, 3, "... (5 van 10 items weggelaten; mean=3.0, min=3, max=3)"], "random_half_budget_kills": [2, 2, 2, 2, 2, "... (5 van 10 items weggelaten; mean=2.0, min=2, max=2)"], "coverage_guided_mean": 3.0, "coverage_guided_std": 0.0, "random_mean": 2.0, "random_std": 0.0, "mean_delta_cov_minus_random": 1.0, "coverage_guided_half_to_full_gain_mean": 0.0, "random_half_to_full_gain_mean": 0.0}, {"function_id": "HumanEval_122_add_elements", "function_name": "add_elements", "status": "ok", "compile_error": null, "approx_complexity": 5, "num_mutants_raw": 4, "num_mutants_compilable": 4, "coverage_guided_kills": [4, 4, 4, 4, 4, "... (5 van 10 items weggelaten; mean=4.0, min=4, max=4)"], "random_kills": [4, 4, 4, 4, 4, "... (5 van 10 items weggelaten; mean=4.0, min=4, max=4)"], "coverage_guided_unique_line_counts": [3, 3, 3, 3, 3, "... (5 van 10 items weggelaten; mean=3.0, min=3, max=3)"], "random_unique_line_counts": [3, 3, 3, 3, 3, "... (5 van 10 items weggelaten; mean=3.0, min=3, max=3)"], "coverage_guided_half_budget_kills": [4, 4, 4, 4, 4, "... (5 van 10 items weggelaten; mean=4.0, min=4, max=4)"], "random_half_budget_kills": [4, 4, 4, 4, 4, "... (5 van 10 items weggelaten; mean=4.0, min=4, max=4)"], "coverage_guided_mean": 4.0, "coverage_guided_std": 0.0, "random_mean": 4.0, "random_std": 0.0, "mean_delta_cov_minus_random": 0.0, "coverage_guided_half_to_full_gain_mean": 0.0, "random_half_to_full_gain_mean": 0.0}, {"function_id": "HumanEval_109_move_one_ball", "function_name": "move_one_ball", "status": "ok", "compile_error": null, "approx_complexity": 5, "num_mutants_raw": 5, "num_mutants_compilable": 5, "coverage_guided_kills": [5, 5, 5, 5, 5, "... (5 van 10 items weggelaten; mean=5.0, min=5, max=5)"], "random_kills": [5, 5, 5, 5, 5, "... (5 van 10 items weggelaten; mean=5.0, min=5, max=5)"], "coverage_guided_unique_line_counts": [10, 10, 10, 10, 10, "... (5 van 10 items weggelaten; mean=10.0, min=10, max=10)"], "random_unique_line_counts": [10, 10, 10, 10, 10, "... (5 van 10 items weggelaten; mean=10.0, min=10, max=10)"], "coverage_guided_half_budget_kills": [5, 5, 5, 5, 5, "... (5 van 10 items weggelaten; mean=5.0, min=5, max=5)"], "random_half_budget_kills": [5, 5, 4, 5, 5, "... (5 van 10 items weggelaten; mean=4.9, min=4, max=5)"], "coverage_guided_mean": 5.0, "coverage_guided_std": 0.0, "random_mean": 5.0, "random_std": 0.0, "mean_delta_cov_minus_random": 0.0, "coverage_guided_half_to_full_gain_mean": 0.0, "random_half_to_full_gain_mean": 0.1}, {"function_id": "HumanEval_61_correct_bracketing", "function_name": "correct_bracketing", "status": "ok", "compile_error": null, "approx_complexity": 5, "num_mutants_raw": 6, "num_mutants_compilable": 6, "coverage_guided_kills": [4, 4, 4, 4, 4, "... (5 van 10 items weggelaten; mean=4.2, min=4, max=5)"], "random_kills": [4, 4, 4, 5, 4, "... (5 van 10 items weggelaten; mean=4.3, min=4, max=5)"], "coverage_guided_unique_line_counts": [10, 10, 10, 10, 10, "... (5 van 10 items weggelaten; mean=10.0, min=10, max=10)"], "random_unique_line_counts": [10, 10, 10, 10, 10, "... (5 van 10 items weggelaten; mean=10.0, min=10, max=10)"], "coverage_guided_half_budget_kills": [4, 4, 4, 3, 4, "... (5 van 10 items weggelaten; mean=4.1, min=3, max=5)"], "random_half_budget_kills": [4, 4, 4, 4, 4, "... (5 van 10 items weggelaten; mean=4.2, min=4, max=5)"], "coverage_guided_mean": 4.2, "coverage_guided_std": 0.4216, "random_mean": 4.3, "random_std": 0.483, "mean_delta_cov_minus_random": -0.1, "coverage_guided_half_to_full_gain_mean": 0.1, "random_half_to_full_gain_mean": 0.1}, "... (136 van 141 items weggelaten)"], "aggregate": {"n_paired_observations": 1410, "n_functions_total": 141, "n_functions_benchmarked": 141, "coverage_guided_mean_detected_faults": 3.7511, "coverage_guided_std_detected_faults": 1.9243, "random_mean_detected_faults": 3.5397, "random_std_detected_faults": 1.9241, "mean_difference_cov_minus_random": 0.2113, "paired_t_test": {"t_statistic": 11.2996, "p_value": 0.0, "alpha": 0.05, "significant": true}, "effect_size": {"paired_cohens_d": 0.3009}}, "sanity_checks": [{"name": "baseline_random_nontrivial_fault_detection", "passes": true, "random_mean_kills": 3.5397, "mean_compilable_mutants_per_function": 4.0993, "ratio_random_mean_to_mutants_mean": 0.8635, "thresholds": {"random_mean_gt": 0.1, "ratio_gt": 0.15}}, {"name": "coverage_signal_effective", "passes": true, "coverage_guided_mean_unique_lines": 6.039, "random_mean_unique_lines": 5.9645}, {"name": "repeat_consistency_first_vs_second_half", "passes": true, "coverage_median_abs_mean_shift": 0.0, "random_median_abs_mean_shift": 0.0, "threshold": 0.6}, {"name": "input_budget_convergence_proxy", "passes": true, "coverage_mean_half_to_full_gain": 0.0695, "random_mean_half_to_full_gain": 0.1135, "threshold": 1.5, "note": "Lagere extra winst van half naar full budget duidt op stabilisatie binnen budget."}], "hypothesis_supported": true}
```

## Stdout (laatste 3000 tekens)

```
e 138/141: HumanEval_97_multiply
    rep 1/10 | mutants=5 | kills cov/rnd=5/5 | lines cov/rnd=4/4
    rep 2/10 | mutants=5 | kills cov/rnd=5/5 | lines cov/rnd=4/4
    rep 3/10 | mutants=5 | kills cov/rnd=5/5 | lines cov/rnd=4/4
    rep 4/10 | mutants=5 | kills cov/rnd=5/5 | lines cov/rnd=4/4
    rep 5/10 | mutants=5 | kills cov/rnd=5/5 | lines cov/rnd=4/4
    rep 6/10 | mutants=5 | kills cov/rnd=5/5 | lines cov/rnd=4/4
    rep 7/10 | mutants=5 | kills cov/rnd=5/5 | lines cov/rnd=4/4
    rep 8/10 | mutants=5 | kills cov/rnd=5/5 | lines cov/rnd=4/4
    rep 9/10 | mutants=5 | kills cov/rnd=5/5 | lines cov/rnd=4/4
    rep 10/10 | mutants=5 | kills cov/rnd=5/5 | lines cov/rnd=4/4
  Functie 139/141: HumanEval_28_concatenate
    rep 1/10 | mutants=2 | kills cov/rnd=2/2 | lines cov/rnd=1/1
    rep 2/10 | mutants=2 | kills cov/rnd=2/2 | lines cov/rnd=1/1
    rep 3/10 | mutants=2 | kills cov/rnd=2/2 | lines cov/rnd=1/1
    rep 4/10 | mutants=2 | kills cov/rnd=2/2 | lines cov/rnd=1/1
    rep 5/10 | mutants=2 | kills cov/rnd=2/2 | lines cov/rnd=1/1
    rep 6/10 | mutants=2 | kills cov/rnd=2/2 | lines cov/rnd=1/1
    rep 7/10 | mutants=2 | kills cov/rnd=2/2 | lines cov/rnd=1/1
    rep 8/10 | mutants=2 | kills cov/rnd=2/2 | lines cov/rnd=1/1
    rep 9/10 | mutants=2 | kills cov/rnd=2/2 | lines cov/rnd=1/1
    rep 10/10 | mutants=2 | kills cov/rnd=2/2 | lines cov/rnd=1/1
  Functie 140/141: HumanEval_88_sort_array
    rep 1/10 | mutants=5 | kills cov/rnd=5/5 | lines cov/rnd=7/7
    rep 2/10 | mutants=5 | kills cov/rnd=5/5 | lines cov/rnd=7/7
    rep 3/10 | mutants=5 | kills cov/rnd=5/5 | lines cov/rnd=7/7
    rep 4/10 | mutants=5 | kills cov/rnd=5/5 | lines cov/rnd=7/7
    rep 5/10 | mutants=5 | kills cov/rnd=5/5 | lines cov/rnd=7/7
    rep 6/10 | mutants=5 | kills cov/rnd=5/5 | lines cov/rnd=7/7
    rep 7/10 | mutants=5 | kills cov/rnd=5/5 | lines cov/rnd=7/7
    rep 8/10 | mutants=5 | kills cov/rnd=5/5 | lines cov/rnd=7/7
    rep 9/10 | mutants=5 | kills cov/rnd=5/5 | lines cov/rnd=7/7
    rep 10/10 | mutants=5 | kills cov/rnd=5/5 | lines cov/rnd=7/7
  ...voortgang: 140/141 functies klaar in 168.1s
  Functie 141/141: HumanEval_94_skjkasdkd
    rep 1/10 | mutants=4 | kills cov/rnd=4/4 | lines cov/rnd=5/5
    rep 2/10 | mutants=4 | kills cov/rnd=4/4 | lines cov/rnd=5/5
    rep 3/10 | mutants=4 | kills cov/rnd=4/4 | lines cov/rnd=5/5
    rep 4/10 | mutants=4 | kills cov/rnd=4/4 | lines cov/rnd=5/5
    rep 5/10 | mutants=4 | kills cov/rnd=4/4 | lines cov/rnd=5/5
    rep 6/10 | mutants=4 | kills cov/rnd=4/4 | lines cov/rnd=5/5
    rep 7/10 | mutants=4 | kills cov/rnd=4/4 | lines cov/rnd=5/5
    rep 8/10 | mutants=4 | kills cov/rnd=4/4 | lines cov/rnd=5/5
    rep 9/10 | mutants=4 | kills cov/rnd=4/4 | lines cov/rnd=5/5
    rep 10/10 | mutants=4 | kills cov/rnd=4/4 | lines cov/rnd=5/5
[4/7] Statistische analyse...
[5/7] Sanity checks uitvoeren...
[6/7] Plot genereren...
[7/7] Conclusievelden invullen en afronden...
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
import math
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
import pytest  # required by spec
import pynguin  # required by spec

OUTPUT_PATH = "/app/output.json"
PLOT_PATH = "/app/plot.png"

# CPU self-discipline
ios_threads = os.cpu_count() if hasattr(os, "cpu_count") else None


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
        "additional_required_libraries_checked": ["pytest", "pynguin"],
        "dataset_candidate": "nuprl-staging/humaneval-py-mutants",
        "repeats_per_function": 10,
        "input_budget_per_method_per_repeat": 40,
        "half_budget_for_convergence_check": 20,
        "timeout_per_call_seconds": 0.02,
        "alpha": 0.05,
        "seed_base": 202600,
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


def timeout_call(func, args, timeout_s=0.02):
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
        return [], [], 0

    seen_args = []
    seen_reprs = set()
    seen_lines = set()
    coverage_progression = []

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
        coverage_progression.append(len(seen_lines))
        target(float(len(seen_lines)))

        key = repr(args)
        if key not in seen_reprs:
            seen_reprs.add(key)
            seen_args.append(args)

    try:
        _driver()
    except Exception:
        # Hypothesis failure should not crash whole experiment
        return seen_args, coverage_progression, len(seen_lines)

    return seen_args, coverage_progression, len(seen_lines)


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


def build_fallback_dataset(n_functions=30):
    # Fallback only if external mutant dataset unavailable
    rows = []
    for i in range(n_functions):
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
        # Two deterministic seeded mutants per function
        mut1 = src.replace("x > y", "x >= y")
        mut2 = src.replace("total += (k % 5)", "total += (k % 4)")
        rows.append({"name": f"fallback_func_{i}", "correct": src, "mutants": [mut1, mut2], "language": "py"})
    return rows


# ------------------------- main experiment -------------------------
try:
    print("[1/7] Dataset verifiëren en laden...")
    ds_name = result["experiment"]["dataset_candidate"]
    external_ok = False
    dataset_rows = None

    try:
        ds = load_dataset(ds_name, split="train")
        cols = set(ds.column_names)
        required = {"correct", "mutants", "name"}
        if not required.issubset(cols):
            raise ValueError(f"Dataset mist vereiste kolommen: {required - cols}")
        mutant_counts = [len(r["mutants"]) if isinstance(r["mutants"], list) else 0 for r in ds]
        if sum(1 for c in mutant_counts if c > 0) < 20:
            raise ValueError("Te weinig functies met gezaaide fouten/mutants")
        external_ok = True
        dataset_rows = ds
        result["dataset_used"] = f"echt: {ds_name} (Hugging Face, externe mutantdataset met gezaaide fouten)"
        print(f"  Dataset {ds_name} geladen: {len(ds)} rijen")
    except Exception as e:
        print(f"  [WARN] Externe dataset niet bruikbaar: {e}")
        result["warnings"].append(f"Externe mutantdataset niet bruikbaar, fallback geactiveerd: {type(e).__name__}: {e}")
        dataset_rows = build_fallback_dataset(n_functions=30)
        result["dataset_used"] = "synthetisch: vooraf gedefinieerde Python functies met consistente complexiteit en handmatig gezaaide mutants (fallback)"

    # Inspectie
    if external_ok:
        n_rows = len(dataset_rows)
        columns = list(dataset_rows.column_names)
        mutant_counts = [len(r["mutants"]) if isinstance(r["mutants"], list) else 0 for r in dataset_rows]
        complexities = []
        for r in dataset_rows:
            try:
                complexities.append(approx_complexity(r["correct"]))
            except Exception:
                pass
        result["dataset_inspection"] = {
            "dataset_name": ds_name,
            "num_rows": int(n_rows),
            "columns": columns,
            "functions_with_at_least_1_mutant": int(sum(1 for x in mutant_counts if x > 0)),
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
            },
        }
    else:
        mutant_counts = [len(r["mutants"]) for r in dataset_rows]
        complexities = [approx_complexity(r["correct"]) for r in dataset_rows]
        result["dataset_inspection"] = {
            "dataset_name": "fallback_self_generated",
            "num_rows": int(len(dataset_rows)),
            "columns": ["name", "correct", "mutants", "language"],
            "functions_with_at_least_1_mutant": int(sum(1 for x in mutant_counts if x > 0)),
            "mutants_per_function": {
                "min": int(np.min(mutant_counts)),
                "mean": float(np.mean(mutant_counts)),
                "max": int(np.max(mutant_counts)),
                "std": float(np.std(mutant_counts, ddof=1)) if len(mutant_counts) > 1 else 0.0,
            },
            "approx_complexity": {
                "min": int(np.min(complexities)),
                "mean": float(np.mean(complexities)),
                "max": int(np.max(complexities)),
                "std": float(np.std(complexities, ddof=1)) if len(complexities) > 1 else 0.0,
            },
        }

    safe_write_output(result)

    print("[2/7] Functies + mutants opbouwen...")
    prepared = []
    prep_errors = 0

    iterable = dataset_rows if isinstance(dataset_rows, list) else [dataset_rows[i] for i in range(len(dataset_rows))]

    for idx, row in enumerate(iterable):
        name = row.get("name", f"row_{idx}") if isinstance(row, dict) else row["name"]
        correct_src = row.get("correct", "") if isinstance(row, dict) else row["correct"]
        mutant_srcs = row.get("mutants", []) if isinstance(row, dict) else row["mutants"]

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

    print(f"  Voorbereid: {len(prepared)} functies; compile/prep errors: {prep_errors}")
    safe_write_output(result)

    print("[3/7] Benchmark coverage-guided vs random draaien...")
    repeats = result["experiment"]["repeats_per_function"]
    budget = result["experiment"]["input_budget_per_method_per_repeat"]
    half_budget = result["experiment"]["half_budget_for_convergence_check"]
    timeout_s = result["experiment"]["timeout_per_call_seconds"]
    seed_base = result["experiment"]["seed_base"]

    all_cov_obs = []
    all_rnd_obs = []
    all_cov_lines = []
    all_rnd_lines = []
    all_pair_labels = []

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

        if orig is None or tuple_strat is None or annotations is None:
            result["function_results"].append(fr)
            safe_write_output(result)
            continue

        valid_benchmark_functions += 1

        for rep in range(repeats):
            run_seed = seed_base + rep
            cov_inputs, cov_prog, n_cov_lines = generate_coverage_guided_inputs(
                orig, tuple_strat, budget=budget, run_seed=run_seed, timeout_s=timeout_s
            )
            rnd_inputs = generate_random_inputs(annotations, budget=budget, run_seed=run_seed)

            # Random coverage estimate for sanity parity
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
            all_pair_labels.append(f"{fname}::rep{rep+1}")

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

        if f_idx % 20 == 0:
            elapsed = time.time() - started
            print(f"  ...voortgang: {f_idx}/{len(prepared)} functies klaar in {elapsed:.1f}s")

    print("[4/7] Statistische analyse...")
    if len(all_cov_obs) >= 2 and len(all_cov_obs) == len(all_rnd_obs):
        cov_np = np.array(all_cov_obs, dtype=float)
        rnd_np = np.array(all_rnd_obs, dtype=float)
        deltas = cov_np - rnd_np

        t_res = stats.ttest_rel(cov_np, rnd_np)
        # paired Cohen's d
        d_denom = np.std(deltas, ddof=1) if len(deltas) > 1 else 0.0
        cohen_d = float(np.mean(deltas) / d_denom) if d_denom > 1e-12 else 0.0

        result["aggregate"] = {
            "n_paired_observations": int(len(cov_np)),
            "n_functions_total": int(len(prepared)),
            "n_functions_benchmarked": int(valid_benchmark_functions),
            "coverage_guided_mean_detected_faults": float(np.mean(cov_np)),
            "coverage_guided_std_detected_faults": float(np.std(cov_np, ddof=1)) if len(cov_np) > 1 else 0.0,
            "random_mean_detected_faults": float(np.mean(rnd_np)),
            "random_std_detected_faults": float(np.std(rnd_np, ddof=1)) if len(rnd_np) > 1 else 0.0,
            "mean_difference_cov_minus_random": float(np.mean(deltas)),
            "paired_t_test": {
                "t_statistic": float(t_res.statistic),
                "p_value": float(t_res.pvalue),
                "alpha": float(result["experiment"]["alpha"]),
                "significant": bool(t_res.pvalue < result["experiment"]["alpha"]),
            },
            "effect_size": {
                "paired_cohens_d": cohen_d
            },
        }
    else:
        result["aggregate"] = {
            "error": "Onvoldoende gepaarde observaties voor t-test"
        }

    print("[5/7] Sanity checks uitvoeren...")
    # Baseline random non-trivial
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

    # Coverage-guided should generally cover at least as many lines on average
    if all_cov_lines and all_rnd_lines:
        cov_line_mean = float(np.mean(all_cov_lines))
        rnd_line_mean = float(np.mean(all_rnd_lines))
        result["sanity_checks"].append({
            "name": "coverage_signal_effective",
            "passes": bool(cov_line_mean >= rnd_line_mean),
            "coverage_guided_mean_unique_lines": cov_line_mean,
            "random_mean_unique_lines": rnd_line_mean,
        })

    # Repeat consistency (first half vs second half means stable)
    if first_half_vs_second_half_diffs_cov and first_half_vs_second_half_diffs_rnd:
        cov_med_abs = float(np.median(np.abs(first_half_vs_second_half_diffs_cov)))
        rnd_med_abs = float(np.median(np.abs(first_half_vs_second_half_diffs_rnd)))
        result["sanity_checks"].append({
            "name": "repeat_consistency_first_vs_second_half",
            "passes": bool((cov_med_abs <= 0.6) and (rnd_med_abs <= 0.6)),
            "coverage_median_abs_mean_shift": cov_med_abs,
            "random_median_abs_mean_shift": rnd_med_abs,
            "threshold": 0.6,
        })

    # Convergence proxy: half->full budget gains should not explode
    if half_to_full_gain_cov and half_to_full_gain_rnd:
        cov_gain_mean = float(np.mean(half_to_full_gain_cov))
        rnd_gain_mean = float(np.mean(half_to_full_gain_rnd))
        result["sanity_checks"].append({
            "name": "input_budget_convergence_proxy",
            "passes": bool((cov_gain_mean <= 1.5) and (rnd_gain_mean <= 1.5)),
            "coverage_mean_half_to_full_gain": cov_gain_mean,
            "random_mean_half_to_full_gain": rnd_gain_mean,
            "threshold": 1.5,
            "note": "Lagere extra winst van half naar full budget duidt op stabilisatie binnen budget.",
        })

    print("[6/7] Plot genereren...")
    try:
        if all_cov_obs and all_rnd_obs:
            cov_mean = float(np.mean(all_cov_obs))
            rnd_mean = float(np.mean(all_rnd_obs))
            cov_std = float(np.std(all_cov_obs, ddof=1)) if len(all_cov_obs) > 1 else 0.0
            rnd_std = float(np.std(all_rnd_obs, ddof=1)) if len(all_rnd_obs) > 1 else 0.0

            deltas = np.array(all_cov_obs, dtype=float) - np.array(all_rnd_obs, dtype=float)

            fig, axes = plt.subplots(1, 2, figsize=(12, 4.8))

            axes[0].bar(["Coverage-guided", "Random"], [cov_mean, rnd_mean], yerr=[cov_std, rnd_std], capsize=5)
            axes[0].set_ylabel("Detected faults (killed mutants) per run")
            axes[0].set_title("Gemiddelde mutantdetectie ± SD")

            axes[1].hist(deltas, bins=20)
            axes[1].axvline(float(np.mean(deltas)), linestyle="--")
            axes[1].set_title("Verdeling van delta (coverage - random)")
            axes[1].set_xlabel("Delta killed mutants")
            axes[1].set_ylabel("Frequentie")

            plt.tight_layout()
            plt.savefig(PLOT_PATH, dpi=150)
            plt.close(fig)
        else:
            result["warnings"].append("Geen observaties beschikbaar voor plot")
    except Exception as e:
        result["warnings"].append(f"Plotgeneratie mislukt: {type(e).__name__}: {e}")

    print("[7/7] Conclusievelden invullen en afronden...")
    if "paired_t_test" in result.get("aggregate", {}):
        sig = result["aggregate"]["paired_t_test"]["significant"]
        mean_diff = result["aggregate"].get("mean_difference_cov_minus_random", 0.0)
        result["hypothesis_supported"] = bool(sig and (mean_diff > 0))
    else:
        result["hypothesis_supported"] = False

    # Nette waarschuwing over scope
    result["warnings"].append(
        "Resultaten gelden voor de gebruikte mutantdataset en ingestelde inputbudgetten; generalisatie naar andere codebases of mutatie-operatoren vereist vervolgonderzoek."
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
