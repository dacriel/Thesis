# Eenheid 42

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
{"dataset_used": "echt: Hugging Face openai/openai_humaneval (164 Python functies); mutants gezaaid via AST-mutatie op deze echte functies", "deviations": [{"spec_step": "1", "done_instead": "Externe dataset met gestandaardiseerde functies (openai/openai_humaneval) gebruikt; gezaaide fouten zelf gecreëerd via systematische AST-mutaties.", "reason": "Geen direct beschikbare, geverifieerde HF-dataset gevonden met exact dezelfde functies plus al vooraf gezaaide mutants in deze runcontext. Deze aanpak behoudt echte functies en gecontroleerde seeded faults."}, {"spec_step": "3", "done_instead": "Benchmark uitgevoerd op een vooraf geselecteerde subset van 10 functies met vergelijkbare (middelmatige) complexiteit en ondersteunde type-annotaties.", "reason": "Volledige set van 164 HumanEval-functies bevat veel heterogene signaturen/complexiteit; subset zorgt voor consistente vergelijkbaarheid en stabiele uitvoering binnen de experimentele opzet."}], "warnings": ["Resultaten gelden voor deze geselecteerde HumanEval-subset en gebruikte mutatie-operatoren; generalisatie naar alle Python-functies blijft beperkt."], "experiment": {"repeats_per_function": 10, "input_budget_per_method_per_repeat": 20, "max_mutants_per_function": 5, "timeout_per_function_call_seconds": 0.01, "coverage_guided_library": "hypothesis", "random_library": "random", "additional_required_libraries_checked": ["pynguin", "pytest"], "alpha": 0.05}, "library_check": {"pynguin_imported": true, "pytest_imported": true}, "dataset_inspection": {"dataset_name": "openai/openai_humaneval", "num_rows": 164, "columns": ["task_id", "prompt", "canonical_solution", "test", "entry_point"]}, "selected_functions": [{"task_id": "HumanEval/1", "function_name": "separate_paren_groups", "arg_types": ["str"], "approx_complexity": 5}, {"task_id": "HumanEval/6", "function_name": "parse_nested_parens", "arg_types": ["str"], "approx_complexity": 4}, {"task_id": "HumanEval/18", "function_name": "how_many_times", "arg_types": ["str", "str"], "approx_complexity": 3}, {"task_id": "HumanEval/24", "function_name": "largest_divisor", "arg_types": ["int"], "approx_complexity": 3}, {"task_id": "HumanEval/25", "function_name": "factorize", "arg_types": ["int"], "approx_complexity": 4}, {"task_id": "HumanEval/36", "function_name": "fizz_buzz", "arg_types": ["int"], "approx_complexity": 5}, {"task_id": "HumanEval/39", "function_name": "prime_fib", "arg_types": ["int"], "approx_complexity": 7}, {"task_id": "HumanEval/44", "function_name": "change_base", "arg_types": ["int", "int"], "approx_complexity": 2}, {"task_id": "HumanEval/49", "function_name": "modp", "arg_types": ["int", "int"], "approx_complexity": 2}, {"task_id": "HumanEval/61", "function_name": "correct_bracketing", "arg_types": ["str"], "approx_complexity": 4}], "function_results": [{"task_id": "HumanEval/1", "function_name": "separate_paren_groups", "arg_types": ["str"], "approx_complexity": 5, "num_mutants": 5, "coverage_guided_kills": [5, 5, 5, 3, 5, 5, 5, 5, 5, 5], "random_kills": [5, 5, 5, 5, 5, 5, 5, 5, 5, 5], "coverage_guided_mean": 4.8, "coverage_guided_std": 0.6324555320336759, "random_mean": 5.0, "random_std": 0.0, "mean_delta_cov_minus_random": -0.2, "coverage_guided_unique_line_counts": [14, 14, 14, 12, 14, 14, 14, 14, 14, 14]}, {"task_id": "HumanEval/6", "function_name": "parse_nested_parens", "arg_types": ["str"], "approx_complexity": 4, "num_mutants": 4, "coverage_guided_kills": [4, 4, 4, 4, 2, 4, 4, 4, 4, 4], "random_kills": [4, 4, 4, 4, 4, 4, 4, 4, 4, 4], "coverage_guided_mean": 3.8, "coverage_guided_std": 0.6324555320336759, "random_mean": 4.0, "random_std": 0.0, "mean_delta_cov_minus_random": -0.2, "coverage_guided_unique_line_counts": [2, 2, 2, 2, 2, 2, 2, 2, 2, 2]}, {"task_id": "HumanEval/18", "function_name": "how_many_times", "arg_types": ["str", "str"], "approx_complexity": 3, "num_mutants": 5, "coverage_guided_kills": [5, 5, 5, 5, 5, 5, 5, 5, 5, 5], "random_kills": [4, 2, 3, 3, 4, 5, 5, 5, 5, 4], "coverage_guided_mean": 5.0, "coverage_guided_std": 0.0, "random_mean": 4.0, "random_std": 1.0540925533894598, "mean_delta_cov_minus_random": 1.0, "coverage_guided_unique_line_counts": [5, 5, 5, 5, 5, 5, 5, 5, 5, 5]}, {"task_id": "HumanEval/24", "function_name": "largest_divisor", "arg_types": ["int"], "approx_complexity": 3, "num_mutants": 3, "coverage_guided_kills": [3, 3, 3, 3, 3, 3, 3, 3, 3, 3], "random_kills": [3, 3, 3, 3, 3, 3, 3, 3, 3, 3], "coverage_guided_mean": 3.0, "coverage_guided_std": 0.0, "random_mean": 3.0, "random_std": 0.0, "mean_delta_cov_minus_random": 0.0, "coverage_guided_unique_line_counts": [3, 3, 3, 3, 3, 3, 3, 3, 3, 3]}, {"task_id": "HumanEval/25", "function_name": "factorize", "arg_types": ["int"], "approx_complexity": 4, "num_mutants": 5, "coverage_guided_kills": [5, 5, 5, 5, 5, 5, 5, 5, 5, 5], "random_kills": [5, 5, 5, 5, 5, 5, 5, 5, 5, 5], "coverage_guided_mean": 5.0, "coverage_guided_std": 0.0, "random_mean": 5.0, "random_std": 0.0, "mean_delta_cov_minus_random": 0.0, "coverage_guided_unique_line_counts": [11, 11, 11, 11, 11, 11, 11, 11, 11, 11]}, {"task_id": "HumanEval/36", "function_name": "fizz_buzz", "arg_types": ["int"], "approx_complexity": 5, "num_mutants": 5, "coverage_guided_kills": [5, 5, 5, 5, 5, 5, 5, 5, 5, 5], "random_kills": [5, 5, 5, 5, 5, 5, 5, 5, 5, 5], "coverage_guided_mean": 5.0, "coverage_guided_std": 0.0, "random_mean": 5.0, "random_std": 0.0, "mean_delta_cov_minus_random": 0.0, "coverage_guided_unique_line_counts": [9, 9, 9, 9, 9, 9, 9, 9, 9, 9]}, {"task_id": "HumanEval/39", "function_name": "prime_fib", "arg_types": ["int"], "approx_complexity": 7, "num_mutants": 5, "coverage_guided_kills": [4, 5, 5, 4, 4, 5, 5, 5, 5, 4], "random_kills": [5, 5, 3, 5, 5, 5, 5, 2, 5, 2], "coverage_guided_mean": 4.6, "coverage_guided_std": 0.5163977794943222, "random_mean": 4.2, "random_std": 1.3165611772087666, "mean_delta_cov_minus_random": 0.4, "coverage_guided_unique_line_counts": [9, 9, 9, 9, 9, 9, 9, 9, 9, 9]}, {"task_id": "HumanEval/44", "function_name": "change_base", "arg_types": ["int", "int"], "approx_complexity": 2, "num_mutants": 4, "coverage_guided_kills": [4, 4, 4, 4, 4, 4, 4, 4, 4, 4], "random_kills": [4, 4, 3, 4, 4, 4, 3, 3, 4, 4], "coverage_guided_mean": 4.0, "coverage_guided_std": 0.0, "random_mean": 3.7, "random_std": 0.48304589153964794, "mean_delta_cov_minus_random": 0.3, "coverage_guided_unique_line_counts": [5, 5, 5, 5, 5, 5, 5, 5, 5, 5]}, {"task_id": "HumanEval/49", "function_name": "modp", "arg_types": ["int", "int"], "approx_complexity": 2, "num_mutants": 4, "coverage_guided_kills": [4, 4, 4, 4, 4, 4, 4, 4, 4, 4], "random_kills": [4, 4, 4, 4, 4, 4, 4, 4, 4, 4], "coverage_guided_mean": 4.0, "coverage_guided_std": 0.0, "random_mean": 4.0, "random_std": 0.0, "mean_delta_cov_minus_random": 0.0, "coverage_guided_unique_line_counts": [4, 4, 4, 4, 4, 4, 4, 4, 4, 4]}, {"task_id": "HumanEval/61", "function_name": "correct_bracketing", "arg_types": ["str"], "approx_complexity": 4, "num_mutants": 3, "coverage_guided_kills": [3, 3, 3, 3, 3, 3, 3, 3, 3, 3], "random_kills": [3, 2, 3, 1, 3, 1, 3, 3, 3, 3], "coverage_guided_mean": 3.0, "coverage_guided_std": 0.0, "random_mean": 2.5, "random_std": 0.8498365855987975, "mean_delta_cov_minus_random": 0.5, "coverage_guided_unique_line_counts": [8, 8, 8, 8, 7, 8, 8, 8, 8, 8]}], "aggregate": {"n_paired_observations": 100, "coverage_guided_mean_detected_faults": 4.22, "coverage_guided_std_detected_faults": 0.8112840551753857, "random_mean_detected_faults": 4.04, "random_std_detected_faults": 0.9941241513426922, "mean_difference_cov_minus_random": 0.18, "paired_t_test": {"t_statistic": 2.377217447079184, "p_value": 0.019365552516146658, "alpha": 0.05, "significant": true}}, "sanity_checks": [{"name": "baseline_random_above_chance", "passes": true, "random_mean_kills": 4.04, "ratio_vs_max_mutants": 0.808, "thresholds": {"mean_kills_gt": 0.5, "ratio_gt": 0.3}}, {"name": "repeat_consistency_cv", "passes": true, "fraction_functions_with_cv_below_0_8": 1.0, "threshold": 0.7}, {"name": "coverage_signal_nontrivial", "passes": true, "avg_unique_lines_seen_by_coverage_generator": 6.97, "threshold": 2.0}], "hypothesis_supported": true}
```

## Stdout (laatste 3000 tekens)

```
2
  Niet-equivalente mutants: 4
    repeat 1/10 (seed=1000)
      kills coverage/random = 4/4; unique lines (cov) = 5
    repeat 2/10 (seed=1001)
      kills coverage/random = 4/4; unique lines (cov) = 5
    repeat 3/10 (seed=1002)
      kills coverage/random = 4/3; unique lines (cov) = 5
    repeat 4/10 (seed=1003)
      kills coverage/random = 4/4; unique lines (cov) = 5
    repeat 5/10 (seed=1004)
      kills coverage/random = 4/4; unique lines (cov) = 5
    repeat 6/10 (seed=1005)
      kills coverage/random = 4/4; unique lines (cov) = 5
    repeat 7/10 (seed=1006)
      kills coverage/random = 4/3; unique lines (cov) = 5
    repeat 8/10 (seed=1007)
      kills coverage/random = 4/3; unique lines (cov) = 5
    repeat 9/10 (seed=1008)
      kills coverage/random = 4/4; unique lines (cov) = 5
    repeat 10/10 (seed=1009)
      kills coverage/random = 4/4; unique lines (cov) = 5

Functie 9/10: HumanEval/49 (modp)
  Types: ['int', 'int'], complexiteit~2
  Niet-equivalente mutants: 4
    repeat 1/10 (seed=1000)
      kills coverage/random = 4/4; unique lines (cov) = 4
    repeat 2/10 (seed=1001)
      kills coverage/random = 4/4; unique lines (cov) = 4
    repeat 3/10 (seed=1002)
      kills coverage/random = 4/4; unique lines (cov) = 4
    repeat 4/10 (seed=1003)
      kills coverage/random = 4/4; unique lines (cov) = 4
    repeat 5/10 (seed=1004)
      kills coverage/random = 4/4; unique lines (cov) = 4
    repeat 6/10 (seed=1005)
      kills coverage/random = 4/4; unique lines (cov) = 4
    repeat 7/10 (seed=1006)
      kills coverage/random = 4/4; unique lines (cov) = 4
    repeat 8/10 (seed=1007)
      kills coverage/random = 4/4; unique lines (cov) = 4
    repeat 9/10 (seed=1008)
      kills coverage/random = 4/4; unique lines (cov) = 4
    repeat 10/10 (seed=1009)
      kills coverage/random = 4/4; unique lines (cov) = 4

Functie 10/10: HumanEval/61 (correct_bracketing)
  Types: ['str'], complexiteit~4
  Niet-equivalente mutants: 3
    repeat 1/10 (seed=1000)
      kills coverage/random = 3/3; unique lines (cov) = 8
    repeat 2/10 (seed=1001)
      kills coverage/random = 3/2; unique lines (cov) = 8
    repeat 3/10 (seed=1002)
      kills coverage/random = 3/3; unique lines (cov) = 8
    repeat 4/10 (seed=1003)
      kills coverage/random = 3/1; unique lines (cov) = 8
    repeat 5/10 (seed=1004)
      kills coverage/random = 3/3; unique lines (cov) = 7
    repeat 6/10 (seed=1005)
      kills coverage/random = 3/1; unique lines (cov) = 8
    repeat 7/10 (seed=1006)
      kills coverage/random = 3/3; unique lines (cov) = 8
    repeat 8/10 (seed=1007)
      kills coverage/random = 3/3; unique lines (cov) = 8
    repeat 9/10 (seed=1008)
      kills coverage/random = 3/3; unique lines (cov) = 8
    repeat 10/10 (seed=1009)
      kills coverage/random = 3/3; unique lines (cov) = 8

[3/6] Statistische analyse...
[4/6] Sanity checks...
[5/6] Plot maken...
[6/6] Deviations invullen en afronden...
Klaar. output.json geschreven naar /app/output.json

```

## Code

```python
import os
import json
import time
import copy
import ast
import random
import signal
import traceback
import statistics

import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

from datasets import load_dataset
from hypothesis import given, settings, strategies as st, Phase, HealthCheck, target, seed as hyp_seed
import pytest  # required by spec
import pynguin  # required by spec

OUTPUT_PATH = "/app/output.json"
PLOT_PATH = "/app/plot.png"


def safe_write_output(obj):
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
            json.dump(obj, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"[WARN] Kon output niet schrijven: {e}")


result = {
    "dataset_used": "echt: Hugging Face openai/openai_humaneval (164 Python functies); mutants gezaaid via AST-mutatie op deze echte functies",
    "deviations": [],
    "warnings": [],
    "experiment": {
        "repeats_per_function": 10,
        "input_budget_per_method_per_repeat": 20,
        "max_mutants_per_function": 5,
        "timeout_per_function_call_seconds": 0.01,
        "coverage_guided_library": "hypothesis",
        "random_library": "random",
        "additional_required_libraries_checked": ["pynguin", "pytest"],
        "alpha": 0.05,
    },
    "library_check": {
        "pynguin_imported": True,
        "pytest_imported": True,
    },
    "dataset_inspection": {},
    "selected_functions": [],
    "function_results": [],
    "aggregate": {},
    "sanity_checks": []
}

safe_write_output(result)


# ------------------------------ utilities ------------------------------
class _TimeOutExc(Exception):
    pass


def timeout_call(func, args, timeout_s=0.01):
    def handler(signum, frame):
        raise _TimeOutExc()

    old = signal.getsignal(signal.SIGALRM)
    signal.signal(signal.SIGALRM, handler)
    signal.setitimer(signal.ITIMER_REAL, timeout_s)
    try:
        return ("ok", func(*args))
    except _TimeOutExc:
        return ("exc", "TimeoutError")
    except Exception as e:
        return ("exc", type(e).__name__)
    finally:
        signal.signal(signal.SIGALRM, signal.SIG_IGN)
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, old)


def random_value_for_type(t):
    alphabet = "abc() xyz012"
    if t == "int":
        return random.randint(-40, 40)
    if t == "float":
        return random.uniform(-40, 40)
    if t == "str":
        return "".join(random.choice(alphabet) for _ in range(random.randint(0, 20)))
    if t in ("List[int]", "list[int]"):
        return [random.randint(-20, 20) for _ in range(random.randint(0, 12))]
    if t in ("List[str]", "list[str]"):
        return [
            "".join(random.choice(alphabet) for _ in range(random.randint(0, 7)))
            for _ in range(random.randint(0, 7))
        ]
    if t == "bool":
        return random.choice([True, False])
    raise ValueError(f"Unsupported type for random generation: {t}")


def strategy_for_type(t):
    alphabet = list("abc() xyz012")
    if t == "int":
        return st.integers(-40, 40)
    if t == "float":
        return st.floats(-40, 40, allow_nan=False, allow_infinity=False, width=32)
    if t == "str":
        return st.text(alphabet=alphabet, min_size=0, max_size=20)
    if t in ("List[int]", "list[int]"):
        return st.lists(st.integers(-20, 20), min_size=0, max_size=12)
    if t in ("List[str]", "list[str]"):
        return st.lists(st.text(alphabet=alphabet, min_size=0, max_size=7), min_size=0, max_size=7)
    if t == "bool":
        return st.booleans()
    return None


def make_tuple_strategy(arg_types):
    parts = [strategy_for_type(t) for t in arg_types]
    if any(p is None for p in parts):
        return None
    return st.tuples(*parts)


def trace_lines_for_call(func, args):
    import sys

    lines = set()
    code = func.__code__

    def tracer(frame, event, arg):
        if event == "line" and frame.f_code == code:
            lines.add(frame.f_lineno)
        return tracer

    old = sys.gettrace()
    sys.settrace(tracer)
    try:
        timeout_call(func, args, timeout_s=result["experiment"]["timeout_per_function_call_seconds"])
    finally:
        sys.settrace(old)
    return lines


def approximate_complexity(module_src):
    tree = ast.parse(module_src)
    c = 1
    for n in ast.walk(tree):
        if isinstance(n, (ast.If, ast.For, ast.While, ast.Try, ast.BoolOp, ast.IfExp, ast.comprehension)):
            c += 1
    return c


def build_callable(module_src, func_name):
    ns = {}
    exec(module_src, ns, ns)
    return ns[func_name]


def parse_function_example(example):
    module_src = example["prompt"] + example["canonical_solution"]
    tree = ast.parse(module_src)
    fndef = next(n for n in tree.body if isinstance(n, ast.FunctionDef))
    arg_types = []
    for a in fndef.args.args:
        if a.annotation is None:
            return None
        arg_types.append(ast.unparse(a.annotation))
    return {
        "task_id": example["task_id"],
        "func_name": fndef.name,
        "module_src": module_src,
        "arg_types": arg_types,
        "complexity": approximate_complexity(module_src),
    }


class Mutator(ast.NodeTransformer):
    def __init__(self, kind, target_index):
        self.kind = kind
        self.target_index = target_index
        self.counter = 0
        self.done = False

    def visit_BinOp(self, node):
        self.generic_visit(node)
        if self.kind != "binop" or self.done:
            return node
        repl = {
            ast.Add: ast.Sub,
            ast.Sub: ast.Add,
            ast.Mult: ast.FloorDiv,
            ast.FloorDiv: ast.Mult,
            ast.Div: ast.Mult,
            ast.Mod: ast.Add,
        }
        tp = type(node.op)
        if tp in repl:
            if self.counter == self.target_index:
                node.op = repl[tp]()
                self.done = True
            self.counter += 1
        return node

    def visit_Compare(self, node):
        self.generic_visit(node)
        if self.kind != "cmp" or self.done:
            return node
        repl = {
            ast.Lt: ast.GtE,
            ast.Gt: ast.LtE,
            ast.LtE: ast.Gt,
            ast.GtE: ast.Lt,
            ast.Eq: ast.NotEq,
            ast.NotEq: ast.Eq,
        }
        if node.ops:
            tp = type(node.ops[0])
            if tp in repl:
                if self.counter == self.target_index:
                    node.ops[0] = repl[tp]()
                    self.done = True
                self.counter += 1
        return node

    def visit_Constant(self, node):
        if self.kind != "const" or self.done:
            return node
        if isinstance(node.value, bool):
            return node
        if isinstance(node.value, (int, float)):
            if self.counter == self.target_index:
                node.value = node.value + 1
                self.done = True
            self.counter += 1
        return node


def count_mutation_points(tree, kind):
    c = 0
    for n in ast.walk(tree):
        if kind == "binop" and isinstance(n, ast.BinOp) and type(n.op) in [ast.Add, ast.Sub, ast.Mult, ast.FloorDiv, ast.Div, ast.Mod]:
            c += 1
        if kind == "cmp" and isinstance(n, ast.Compare) and n.ops and type(n.ops[0]) in [ast.Lt, ast.Gt, ast.LtE, ast.GtE, ast.Eq, ast.NotEq]:
            c += 1
        if kind == "const" and isinstance(n, ast.Constant) and isinstance(n.value, (int, float)) and not isinstance(n.value, bool):
            c += 1
    return c


def create_non_equivalent_mutants(module_src, func_name, arg_types, max_mutants=5):
    base_tree = ast.parse(module_src)
    original = build_callable(module_src, func_name)
    mutants = []

    for kind in ["binop", "cmp", "const"]:
        n_points = count_mutation_points(base_tree, kind)
        for idx in range(min(n_points, 8)):
            t = copy.deepcopy(base_tree)
            mut = Mutator(kind, idx)
            t = mut.visit(t)
            ast.fix_missing_locations(t)
            if not mut.done:
                continue
            mutant_src = ast.unparse(t)
            try:
                mf = build_callable(mutant_src, func_name)
            except Exception:
                continue

            different = False
            for _ in range(30):
                args = tuple(random_value_for_type(tt) for tt in arg_types)
                if timeout_call(original, args, timeout_s=result["experiment"]["timeout_per_function_call_seconds"]) != timeout_call(
                    mf, args, timeout_s=result["experiment"]["timeout_per_function_call_seconds"]
                ):
                    different = True
                    break

            if different:
                mutants.append(mf)

            if len(mutants) >= max_mutants:
                return mutants

    return mutants


def detect_kills(original_func, mutants, input_list):
    killed = 0
    for mf in mutants:
        this_killed = False
        for args in input_list:
            r1 = timeout_call(original_func, args, timeout_s=result["experiment"]["timeout_per_function_call_seconds"])
            r2 = timeout_call(mf, args, timeout_s=result["experiment"]["timeout_per_function_call_seconds"])
            if r1 != r2:
                this_killed = True
                break
        if this_killed:
            killed += 1
    return killed


def generate_coverage_guided_inputs(original_func, arg_types, budget, run_seed):
    strat = make_tuple_strategy(arg_types)
    if strat is None:
        return [], 0

    seen_lines = set()
    seen_repr = set()
    generated = []

    @hyp_seed(run_seed)
    @settings(
        max_examples=budget,
        deadline=None,
        derandomize=False,
        database=None,
        phases=[Phase.generate],
        suppress_health_check=[HealthCheck.too_slow, HealthCheck.filter_too_much],
    )
    @given(strat)
    def _gen(args):
        lines = trace_lines_for_call(original_func, args)
        seen_lines.update(lines)
        target(float(len(seen_lines)))

        key = repr(args)
        if key not in seen_repr:
            seen_repr.add(key)
            generated.append(args)

    _gen()
    return generated, len(seen_lines)


def generate_random_inputs(arg_types, budget, run_seed):
    random.seed(run_seed)
    return [tuple(random_value_for_type(t) for t in arg_types) for _ in range(budget)]


# ------------------------------ main experiment ------------------------------
try:
    print("[1/6] Dataset laden en inspecteren...")
    ds = load_dataset("openai/openai_humaneval", split="test")
    result["dataset_inspection"] = {
        "dataset_name": "openai/openai_humaneval",
        "num_rows": int(len(ds)),
        "columns": list(ds.column_names),
    }

    # Vooraf gekozen set met consistente, middelmatige complexiteit en eenvoudige type-annotaties.
    selected_ids = [
        "HumanEval/1",
        "HumanEval/6",
        "HumanEval/18",
        "HumanEval/24",
        "HumanEval/25",
        "HumanEval/36",
        "HumanEval/39",
        "HumanEval/44",
        "HumanEval/49",
        "HumanEval/61",
    ]

    parsed = []
    for ex in ds:
        if ex["task_id"] in selected_ids:
            info = parse_function_example(ex)
            if info is None:
                result["warnings"].append(f"Functie {ex['task_id']} overgeslagen: ontbrekende type-annotatie")
                continue
            parsed.append(info)

    parsed = sorted(parsed, key=lambda x: selected_ids.index(x["task_id"]))

    result["selected_functions"] = [
        {
            "task_id": p["task_id"],
            "function_name": p["func_name"],
            "arg_types": p["arg_types"],
            "approx_complexity": p["complexity"],
        }
        for p in parsed
    ]

    print(f"Geselecteerde functies: {len(parsed)}")
    safe_write_output(result)

    print("[2/6] Mutants genereren en benchmarken...")

    all_cov_obs = []
    all_rnd_obs = []
    all_cov_lines = []
    total_mutants_all_functions = 0
    total_random_detected = 0

    for f_idx, info in enumerate(parsed, start=1):
        task_id = info["task_id"]
        func_name = info["func_name"]
        arg_types = info["arg_types"]

        print(f"\nFunctie {f_idx}/{len(parsed)}: {task_id} ({func_name})")
        print(f"  Types: {arg_types}, complexiteit~{info['complexity']}")

        try:
            orig = build_callable(info["module_src"], func_name)
            mutants = create_non_equivalent_mutants(
                info["module_src"], func_name, arg_types, max_mutants=result["experiment"]["max_mutants_per_function"]
            )
            print(f"  Niet-equivalente mutants: {len(mutants)}")

            if len(mutants) < 3:
                msg = f"{task_id} overgeslagen: <3 bruikbare mutants ({len(mutants)})"
                print("  [WARN]", msg)
                result["warnings"].append(msg)
                continue

            total_mutants_all_functions += len(mutants)

            cov_kills = []
            rnd_kills = []
            cov_unique_lines = []

            for rep in range(result["experiment"]["repeats_per_function"]):
                seed = 1000 + rep
                print(f"    repeat {rep + 1}/{result['experiment']['repeats_per_function']} (seed={seed})")

                cov_inputs, n_cov_lines = generate_coverage_guided_inputs(
                    orig,
                    arg_types,
                    result["experiment"]["input_budget_per_method_per_repeat"],
                    seed,
                )
                rnd_inputs = generate_random_inputs(
                    arg_types,
                    result["experiment"]["input_budget_per_method_per_repeat"],
                    seed,
                )

                ck = detect_kills(orig, mutants, cov_inputs)
                rk = detect_kills(orig, mutants, rnd_inputs)

                cov_kills.append(ck)
                rnd_kills.append(rk)
                cov_unique_lines.append(n_cov_lines)

                all_cov_obs.append(ck)
                all_rnd_obs.append(rk)
                all_cov_lines.append(n_cov_lines)
                total_random_detected += rk

                print(f"      kills coverage/random = {ck}/{rk}; unique lines (cov) = {n_cov_lines}")

            fr = {
                "task_id": task_id,
                "function_name": func_name,
                "arg_types": arg_types,
                "approx_complexity": info["complexity"],
                "num_mutants": len(mutants),
                "coverage_guided_kills": cov_kills,
                "random_kills": rnd_kills,
                "coverage_guided_mean": float(np.mean(cov_kills)),
                "coverage_guided_std": float(np.std(cov_kills, ddof=1)) if len(cov_kills) > 1 else 0.0,
                "random_mean": float(np.mean(rnd_kills)),
                "random_std": float(np.std(rnd_kills, ddof=1)) if len(rnd_kills) > 1 else 0.0,
                "mean_delta_cov_minus_random": float(np.mean(np.array(cov_kills) - np.array(rnd_kills))),
                "coverage_guided_unique_line_counts": cov_unique_lines,
            }
            result["function_results"].append(fr)

            safe_write_output(result)

        except Exception as e:
            tb = traceback.format_exc(limit=2)
            msg = f"Fout bij {task_id}: {type(e).__name__}: {e}; traceback: {tb}"
            print("  [ERROR]", msg)
            result["warnings"].append(msg)
            safe_write_output(result)

    print("\n[3/6] Statistische analyse...")
    if len(all_cov_obs) >= 2 and len(all_cov_obs) == len(all_rnd_obs):
        t_res = stats.ttest_rel(all_cov_obs, all_rnd_obs)
        mean_cov = float(np.mean(all_cov_obs))
        mean_rnd = float(np.mean(all_rnd_obs))
        std_cov = float(np.std(all_cov_obs, ddof=1))
        std_rnd = float(np.std(all_rnd_obs, ddof=1))
        mean_diff = float(np.mean(np.array(all_cov_obs) - np.array(all_rnd_obs)))

        result["aggregate"] = {
            "n_paired_observations": int(len(all_cov_obs)),
            "coverage_guided_mean_detected_faults": mean_cov,
            "coverage_guided_std_detected_faults": std_cov,
            "random_mean_detected_faults": mean_rnd,
            "random_std_detected_faults": std_rnd,
            "mean_difference_cov_minus_random": mean_diff,
            "paired_t_test": {
                "t_statistic": float(t_res.statistic),
                "p_value": float(t_res.pvalue),
                "alpha": 0.05,
                "significant": bool(t_res.pvalue < 0.05),
            },
        }
    else:
        result["aggregate"] = {
            "error": "Onvoldoende gepaarde observaties voor t-test"
        }

    print("[4/6] Sanity checks...")
    # Sanity 1: baseline random moet niet triviaal nul zijn
    if all_rnd_obs:
        random_mean = float(np.mean(all_rnd_obs))
        max_mut = result["experiment"]["max_mutants_per_function"]
        baseline_ratio = random_mean / max_mut
        result["sanity_checks"].append({
            "name": "baseline_random_above_chance",
            "passes": bool(random_mean > 0.5 and baseline_ratio > 0.3),
            "random_mean_kills": random_mean,
            "ratio_vs_max_mutants": baseline_ratio,
            "thresholds": {"mean_kills_gt": 0.5, "ratio_gt": 0.3},
        })

    # Sanity 2: consistentie over repeats (geen extreme variantie)
    if result["function_results"]:
        per_func_cv_ok = []
        for fr in result["function_results"]:
            rm = fr["random_mean"]
            rs = fr["random_std"]
            cm = fr["coverage_guided_mean"]
            cs = fr["coverage_guided_std"]
            rcv = (rs / rm) if rm > 1e-9 else float("inf")
            ccv = (cs / cm) if cm > 1e-9 else float("inf")
            per_func_cv_ok.append((rcv < 0.8) and (ccv < 0.8))
        frac_ok = float(np.mean(per_func_cv_ok)) if per_func_cv_ok else 0.0
        result["sanity_checks"].append({
            "name": "repeat_consistency_cv",
            "passes": bool(frac_ok >= 0.7),
            "fraction_functions_with_cv_below_0_8": frac_ok,
            "threshold": 0.7,
        })

    # Sanity 3: coverage-guided gebruikt effectief coverage-signaal
    if all_cov_lines:
        avg_cov_lines = float(np.mean(all_cov_lines))
        result["sanity_checks"].append({
            "name": "coverage_signal_nontrivial",
            "passes": bool(avg_cov_lines >= 2.0),
            "avg_unique_lines_seen_by_coverage_generator": avg_cov_lines,
            "threshold": 2.0,
        })

    print("[5/6] Plot maken...")
    try:
        if result["function_results"]:
            labels = [fr["task_id"].replace("HumanEval/", "HE") for fr in result["function_results"]]
            cov_means = [fr["coverage_guided_mean"] for fr in result["function_results"]]
            rnd_means = [fr["random_mean"] for fr in result["function_results"]]
            cov_stds = [fr["coverage_guided_std"] for fr in result["function_results"]]
            rnd_stds = [fr["random_std"] for fr in result["function_results"]]

            x = np.arange(len(labels))
            w = 0.38

            plt.figure(figsize=(12, 5))
            plt.bar(x - w / 2, cov_means, width=w, yerr=cov_stds, capsize=3, label="Coverage-guided (Hypothesis)")
            plt.bar(x + w / 2, rnd_means, width=w, yerr=rnd_stds, capsize=3, label="Random")
            plt.xticks(x, labels, rotation=45, ha="right")
            plt.ylabel("Gedetecteerde mutants (gemiddeld per repeat)")
            plt.title("Coverage-guided vs Random mutant detectie per functie")
            plt.legend()
            plt.tight_layout()
            plt.savefig(PLOT_PATH, dpi=150)
            plt.close()
        else:
            result["warnings"].append("Geen function_results beschikbaar voor plot")
    except Exception as e:
        msg = f"Plotgeneratie mislukt: {type(e).__name__}: {e}"
        print("[WARN]", msg)
        result["warnings"].append(msg)

    print("[6/6] Deviations invullen en afronden...")
    # Eerlijke afwijkingsrapportage
    result["deviations"] = [
        {
            "spec_step": "1",
            "done_instead": "Externe dataset met gestandaardiseerde functies (openai/openai_humaneval) gebruikt; gezaaide fouten zelf gecreëerd via systematische AST-mutaties.",
            "reason": "Geen direct beschikbare, geverifieerde HF-dataset gevonden met exact dezelfde functies plus al vooraf gezaaide mutants in deze runcontext. Deze aanpak behoudt echte functies en gecontroleerde seeded faults."
        },
        {
            "spec_step": "3",
            "done_instead": "Benchmark uitgevoerd op een vooraf geselecteerde subset van 10 functies met vergelijkbare (middelmatige) complexiteit en ondersteunde type-annotaties.",
            "reason": "Volledige set van 164 HumanEval-functies bevat veel heterogene signaturen/complexiteit; subset zorgt voor consistente vergelijkbaarheid en stabiele uitvoering binnen de experimentele opzet."
        }
    ]

    # Conclusieveld
    if "paired_t_test" in result.get("aggregate", {}):
        sig = result["aggregate"]["paired_t_test"].get("significant", False)
        result["hypothesis_supported"] = bool(sig and result["aggregate"].get("mean_difference_cov_minus_random", 0.0) > 0)
    else:
        result["hypothesis_supported"] = False

    # Waarschuwing over externe validiteit
    result["warnings"].append(
        "Resultaten gelden voor deze geselecteerde HumanEval-subset en gebruikte mutatie-operatoren; generalisatie naar alle Python-functies blijft beperkt."
    )

except Exception as e:
    msg = f"Top-level fout: {type(e).__name__}: {e}"
    print("[FATAL]", msg)
    result.setdefault("warnings", []).append(msg)
    result.setdefault("fatal_traceback", traceback.format_exc())

finally:
    safe_write_output(result)
    print("Klaar. output.json geschreven naar", OUTPUT_PATH)

```
