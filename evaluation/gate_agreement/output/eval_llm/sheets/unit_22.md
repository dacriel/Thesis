# Eenheid 22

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

**Uitvoering geslaagd:** False (pogingen: 1)

**Laatste fout:** [GESTOPT] Het script is na 126.5s door jou gestopt.

LAATSTE STDOUT-REGELS:
  ...function done (2/141), elapsed 0.9 min
  Function 3/141: HumanEval_122_add_elements | mutants=4
    rep 1/10 | kills H/P/C/R=4/0/4/4 | lines H/P/R=3/0/3 | py_inputs=0 | py_attempts=3
    rep 2/10 | kills H/P/C/R=4/0/4/4 | lines H/P/R=3/0/3 | py_inputs=0 | py_attempts=3
    rep 3/10 | kills H/P/C/R=4/0/4/4 | lines H/P/R=3/0/3 | py_inputs=0 | py_attempts=3
    rep 4/10 | kills H/P/C/R=4/0/4/4 | lines H/P/R=3/0/3 | py_inputs=0 | py_attempts=3
    rep 5/10 | kills H/P/C/R=4/0/4/4 | lines H/P/R=3/0/3 | py_inputs=0 | py_attempts=3
    rep 6/10 | kills H/P/C/R=4/0/4/4 | lines H/P/R=3/0/3 | py_inputs=0 | py_attempts=3
    rep 7/10 | kills H/P/C/R=4/0/4/4 | lines H/P/R=3/0/3 | py_inputs=0 | py_attempts=3
    rep 8/10 | kills H/P/C/R=4/0/4/4 | lines H/P/R=3/0/3 | py_inputs=0 | py_attempts=3
    rep 9/10 | kills H/P/C/R=4/0/4/4 | lines H/P/R=3/0/3 | py_inputs=0 | py_attempts=3
    rep 10/10 | kills H/P/C/R=4/0/4/4 | lines H/P/R=3/0/3 | py_inputs=0 | py_attempts=3
  ...function done (3/141), elapsed 1.4 min
  Function 4/141: HumanEval_109_move_one_ball | mutants=5
    rep 1/10 | kills H/P/C/R=5/0/5/5 | lines H/P/R=10/0/10 | py_inputs=0 | py_attempts=3
    rep 2/10 | kills H/P/C/R=5/0/5/5 | lines H/P/R=10/0/10 | py_inputs=0 | py_attempts=3
    rep 3/10 | kills H/P/C/R=5/0/4/5 | lines H/P/R=10/0/10 | py_inputs=0 | py_attempts=3
    rep 4/10 | kills H/P/C/R=5/0/5/5 | lines H/P/R=10/0/10 | py_inputs=0 | py_attem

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
(geen output)
```

## Stdout (laatste 3000 tekens)

```
0 | kills H/P/C/R=7/0/7/2 | lines H/P/R=2/0/2 | py_inputs=0 | py_attempts=3
    rep 7/10 | kills H/P/C/R=7/0/7/3 | lines H/P/R=3/0/2 | py_inputs=0 | py_attempts=3
    rep 8/10 | kills H/P/C/R=7/0/7/2 | lines H/P/R=2/0/2 | py_inputs=0 | py_attempts=3
    rep 9/10 | kills H/P/C/R=7/0/7/7 | lines H/P/R=2/0/3 | py_inputs=0 | py_attempts=3
    rep 10/10 | kills H/P/C/R=7/0/7/2 | lines H/P/R=2/0/2 | py_inputs=0 | py_attempts=3
  ...function done (1/141), elapsed 0.5 min
  Function 2/141: HumanEval_3_below_zero | mutants=3
    rep 1/10 | kills H/P/C/R=3/0/3/2 | lines H/P/R=6/0/6 | py_inputs=0 | py_attempts=3
    rep 2/10 | kills H/P/C/R=3/0/3/2 | lines H/P/R=6/0/6 | py_inputs=0 | py_attempts=3
    rep 3/10 | kills H/P/C/R=3/0/3/2 | lines H/P/R=6/0/6 | py_inputs=0 | py_attempts=3
    rep 4/10 | kills H/P/C/R=3/0/3/2 | lines H/P/R=6/0/6 | py_inputs=0 | py_attempts=3
    rep 5/10 | kills H/P/C/R=3/0/3/2 | lines H/P/R=6/0/6 | py_inputs=0 | py_attempts=3
    rep 6/10 | kills H/P/C/R=3/0/3/2 | lines H/P/R=6/0/6 | py_inputs=0 | py_attempts=3
    rep 7/10 | kills H/P/C/R=3/0/3/2 | lines H/P/R=6/0/6 | py_inputs=0 | py_attempts=3
    rep 8/10 | kills H/P/C/R=3/0/3/2 | lines H/P/R=6/0/6 | py_inputs=0 | py_attempts=3
    rep 9/10 | kills H/P/C/R=3/0/3/2 | lines H/P/R=6/0/6 | py_inputs=0 | py_attempts=3
    rep 10/10 | kills H/P/C/R=3/0/3/2 | lines H/P/R=6/0/6 | py_inputs=0 | py_attempts=3
  ...function done (2/141), elapsed 0.9 min
  Function 3/141: HumanEval_122_add_elements | mutants=4
    rep 1/10 | kills H/P/C/R=4/0/4/4 | lines H/P/R=3/0/3 | py_inputs=0 | py_attempts=3
    rep 2/10 | kills H/P/C/R=4/0/4/4 | lines H/P/R=3/0/3 | py_inputs=0 | py_attempts=3
    rep 3/10 | kills H/P/C/R=4/0/4/4 | lines H/P/R=3/0/3 | py_inputs=0 | py_attempts=3
    rep 4/10 | kills H/P/C/R=4/0/4/4 | lines H/P/R=3/0/3 | py_inputs=0 | py_attempts=3
    rep 5/10 | kills H/P/C/R=4/0/4/4 | lines H/P/R=3/0/3 | py_inputs=0 | py_attempts=3
    rep 6/10 | kills H/P/C/R=4/0/4/4 | lines H/P/R=3/0/3 | py_inputs=0 | py_attempts=3
    rep 7/10 | kills H/P/C/R=4/0/4/4 | lines H/P/R=3/0/3 | py_inputs=0 | py_attempts=3
    rep 8/10 | kills H/P/C/R=4/0/4/4 | lines H/P/R=3/0/3 | py_inputs=0 | py_attempts=3
    rep 9/10 | kills H/P/C/R=4/0/4/4 | lines H/P/R=3/0/3 | py_inputs=0 | py_attempts=3
    rep 10/10 | kills H/P/C/R=4/0/4/4 | lines H/P/R=3/0/3 | py_inputs=0 | py_attempts=3
  ...function done (3/141), elapsed 1.4 min
  Function 4/141: HumanEval_109_move_one_ball | mutants=5
    rep 1/10 | kills H/P/C/R=5/0/5/5 | lines H/P/R=10/0/10 | py_inputs=0 | py_attempts=3
    rep 2/10 | kills H/P/C/R=5/0/5/5 | lines H/P/R=10/0/10 | py_inputs=0 | py_attempts=3
    rep 3/10 | kills H/P/C/R=5/0/4/5 | lines H/P/R=10/0/10 | py_inputs=0 | py_attempts=3
    rep 4/10 | kills H/P/C/R=5/0/5/5 | lines H/P/R=10/0/10 | py_inputs=0 | py_attempts=3
    rep 5/10 | kills H/P/C/R=5/0/5/5 | lines H/P/R=10/0/10 | py_inputs=0 | py_attempts=3
    rep 6/10 | kills H/P/C/R=5/0/5/5 | lines H/P/R=10/0/9 | py_inputs=0 | py_attempts=3

```

## Code

```python
import os
import io
import re
import ast
import sys
import json
import time
import copy
import signal
import random
import inspect
import typing
import tempfile
import subprocess
import importlib.util
import contextlib
import traceback

import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
from datasets import load_dataset
from hypothesis import given, settings, strategies as st, Phase, HealthCheck, target, seed as hyp_seed
import pytest  # required by specification
import pynguin  # required by specification

OUTPUT_PATH = "/app/output.json"
PLOT_PATH = "/app/plot.png"

REPEATS = 10
INPUT_BUDGET = 20
HALF_BUDGET = INPUT_BUDGET // 2
TIMEOUT_CALL_S = 0.05
PYNGUIN_SEARCH_TIME_S = 2.0
PYNGUIN_WALL_TIMEOUT_S = 15
PYNGUIN_MAX_ATTEMPTS = 3
SEED_BASE = 20261104  # same basis as previous experiment script
ALPHA = 0.05

result = {
    "dataset_used": "",
    "deviations": [],
    "warnings": [],
    "experiment": {
        "topic": "Coverage-guided versus random input generation for detecting seeded faults (mutants) in Python functions",
        "research_question": "Does utilizing multiple coverage-guided input generation strategies in conjunction yield a higher fault detection rate than using a single strategy alone on the same dataset?",
        "hypothesis": "Utilizing multiple coverage-guided input generation strategies in conjunction yields a higher fault detection rate than using a single strategy alone on the same dataset.",
        "protocol_reference_experiment": 1,
        "repeats_per_function": REPEATS,
        "input_budget_per_strategy": INPUT_BUDGET,
        "half_budget_convergence_check": HALF_BUDGET,
        "seed_base": SEED_BASE,
        "alpha": ALPHA,
        "pynguin_search_time_seconds": PYNGUIN_SEARCH_TIME_S,
        "pynguin_wall_timeout_seconds": PYNGUIN_WALL_TIMEOUT_S,
        "pynguin_max_attempts_per_run": PYNGUIN_MAX_ATTEMPTS,
    },
    "library_check": {
        "hypothesis_imported": True,
        "pynguin_imported": True,
        "pytest_imported": True,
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


class _TimeOutExc(Exception):
    pass


def safe_write_output():
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"[WARN] writing output failed: {e}")


def safe_plot():
    try:
        agg = result.get("aggregate", {})
        means = agg.get("mean_detected_faults", {})
        stds = agg.get("std_detected_faults", {})
        if not means:
            plt.figure(figsize=(7, 4))
            plt.text(0.1, 0.5, "No aggregate results available", fontsize=11)
            plt.axis("off")
            plt.tight_layout()
            plt.savefig(PLOT_PATH, dpi=140)
            plt.close()
            return

        labels = ["random", "hypothesis", "pynguin", "combination"]
        vals = [float(means.get(k, 0.0)) for k in labels]
        errs = [float(stds.get(k, 0.0)) for k in labels]

        plt.figure(figsize=(8.5, 5.0))
        x = np.arange(len(labels))
        colors = ["#8c8c8c", "#1f77b4", "#ff7f0e", "#2ca02c"]
        plt.bar(x, vals, yerr=errs, capsize=4, color=colors)
        plt.xticks(x, labels)
        plt.ylabel("Detected mutants (#)")
        plt.title("Fault detection per input-generation strategy")
        plt.tight_layout()
        plt.savefig(PLOT_PATH, dpi=160)
        plt.close()
    except Exception as e:
        print(f"[WARN] plot creation failed: {e}")


def timeout_call(func, args, timeout_s=0.05):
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
        return st.integers(-250, 250)
    if ann is float:
        return st.floats(-250, 250, allow_nan=False, allow_infinity=False, width=32)
    if ann is bool:
        return st.booleans()
    if ann is str:
        return st.text(alphabet=list("abcxyz012 -_()[]{}"), min_size=0, max_size=24)
    if ann is bytes:
        return st.binary(min_size=0, max_size=24)
    if ann is type(None):
        return st.none()

    if ann is typing.Any:
        return st.one_of(
            st.integers(-100, 100),
            st.floats(-100, 100, allow_nan=False, allow_infinity=False, width=32),
            st.booleans(),
            st.text(alphabet=list("abcxyz012"), min_size=0, max_size=16),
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

    return st.one_of(st.integers(-30, 30), st.text(alphabet=list("abcxyz"), min_size=0, max_size=10), st.booleans())


def random_value_from_annotation(ann, rng):
    origin = typing.get_origin(ann)
    args = typing.get_args(ann)

    if ann is int:
        return rng.randint(-250, 250)
    if ann is float:
        return rng.uniform(-250, 250)
    if ann is bool:
        return rng.choice([True, False])
    if ann is str:
        alphabet = "abcxyz012 -_()[]{}"
        return "".join(rng.choice(alphabet) for _ in range(rng.randint(0, 24)))
    if ann is bytes:
        return bytes(rng.randint(0, 255) for _ in range(rng.randint(0, 24)))
    if ann is type(None):
        return None

    if ann is typing.Any:
        c = rng.randint(0, 3)
        if c == 0:
            return rng.randint(-100, 100)
        if c == 1:
            return rng.uniform(-100, 100)
        if c == 2:
            return "".join(rng.choice("abcxyz012") for _ in range(rng.randint(0, 16)))
        return rng.choice([True, False])

    if origin in (list, typing.List):
        sub = args[0] if args else typing.Any
        return [random_value_from_annotation(sub, rng) for _ in range(rng.randint(0, 10))]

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

    return rng.randint(-25, 25)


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


def run_pynguin_once(source_code, target_func_name, param_names, budget, seed):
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
        meta["stdout_tail"] = proc.stdout[-500:] if proc.stdout else ""

    if proc is None or proc.returncode != 0 or not os.path.exists(test_file):
        return [], meta

    recorded = []
    try:
        spec = importlib.util.spec_from_file_location(module_name, mod_path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[module_name] = module
        spec.loader.exec_module(module)

        if not hasattr(module, target_func_name):
            return [], meta

        original = getattr(module, target_func_name)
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

        setattr(module, target_func_name, wrapper)

        g = {"__name__": "__pynguin_test__"}
        with open(test_file, "r", encoding="utf-8") as f:
            code = f.read()
        exec(compile(code, test_file, "exec"), g, g)

        for k, v in sorted(g.items()):
            if k.startswith("test_") and callable(v):
                timeout_run_callable(v, timeout_s=0.5)
    except Exception:
        meta["stdout_tail"] += "\nEXEC_ERR:" + traceback.format_exc()[-400:]

    meta["n_recorded_raw"] = int(len(recorded))

    if len(recorded) == 0:
        return [], meta

    while len(recorded) < budget:
        recorded.append(recorded[len(recorded) % len(recorded)])

    return recorded[:budget], meta


def run_pynguin_with_retries(source_code, target_func_name, param_names, budget, base_seed):
    best_inputs = []
    best_meta = None
    attempts = []
    for attempt in range(PYNGUIN_MAX_ATTEMPTS):
        seed = base_seed + attempt * 997
        inputs, meta = run_pynguin_once(source_code, target_func_name, param_names, budget, seed)
        meta["attempt"] = attempt + 1
        meta["seed"] = int(seed)
        attempts.append(meta)
        if len(inputs) > len(best_inputs):
            best_inputs = inputs
            best_meta = meta
        if len(inputs) >= budget:
            break
        if len(inputs) > 0 and best_meta is None:
            best_meta = meta

    if best_meta is None:
        best_meta = attempts[-1] if attempts else {"attempt": 0}

    out_meta = {
        "attempts": attempts,
        "attempts_used": len(attempts),
        "best_n_inputs": len(best_inputs),
        "best_meta": best_meta,
    }
    return best_inputs, out_meta


def generate_random_inputs(annotations, budget, run_seed):
    rng = random.Random(run_seed)
    return [tuple(random_value_from_annotation(a, rng) for a in annotations) for _ in range(budget)]


def combine_inputs_balanced(h_inputs, p_inputs, budget):
    half = budget // 2
    selected = []
    sources = []

    if h_inputs:
        for i in range(half):
            selected.append(h_inputs[i % len(h_inputs)])
            sources.append("hypothesis")
    if p_inputs:
        for i in range(half):
            selected.append(p_inputs[i % len(p_inputs)])
            sources.append("pynguin")

    # if budget odd or one side missing, fill fairly
    idx_h = 0
    idx_p = 0
    while len(selected) < budget:
        if len(h_inputs) > 0 and (len(p_inputs) == 0 or idx_h <= idx_p):
            selected.append(h_inputs[idx_h % len(h_inputs)])
            sources.append("hypothesis")
            idx_h += 1
        elif len(p_inputs) > 0:
            selected.append(p_inputs[idx_p % len(p_inputs)])
            sources.append("pynguin")
            idx_p += 1
        else:
            selected.append(tuple())
            sources.append("none")

    source_counts = {
        "hypothesis": int(sum(1 for s in sources if s == "hypothesis")),
        "pynguin": int(sum(1 for s in sources if s == "pynguin")),
        "none": int(sum(1 for s in sources if s == "none")),
    }
    return selected[:budget], source_counts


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
    print("[1/9] Verify and load external dataset with seeded mutants")
    ds_name = "nuprl-staging/humaneval-py-mutants"
    ds = load_dataset(ds_name, split="train")
    if len(ds) < 30:
        raise ValueError(f"Dataset too small: {len(ds)}")
    required = {"name", "correct", "mutants"}
    if not required.issubset(set(ds.column_names)):
        raise ValueError(f"Missing required columns: {required - set(ds.column_names)}")

    dataset_rows = [ds[i] for i in range(len(ds))]
    result["dataset_used"] = f"echt: {ds_name} (Hugging Face, standardized Python functions with seeded faults)"
    print(f"  Loaded {len(dataset_rows)} rows")

    print("[2/9] Inspect dataset")
    complexities = []
    mutant_counts = []
    for r in dataset_rows:
        try:
            complexities.append(approx_complexity(r["correct"]))
        except Exception:
            pass
        mutant_counts.append(len(r.get("mutants", [])) if isinstance(r.get("mutants", []), list) else 0)

    result["dataset_inspection"] = {
        "dataset_name": ds_name,
        "num_rows_total": int(len(dataset_rows)),
        "columns": list(ds.column_names),
        "functions_with_at_least_1_mutant": int(sum(1 for m in mutant_counts if m > 0)),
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
    safe_write_output()

    print("[3/9] Compile functions/mutants and define strategies")
    prepared = []
    skipped_no_mutants = 0
    skipped_compile = 0
    skipped_signature = 0

    for idx, row in enumerate(dataset_rows):
        rec = {
            "name": row.get("name", f"row_{idx}"),
            "status": "ok",
            "compile_error": None,
            "num_mutants_raw": len(row.get("mutants", [])) if isinstance(row.get("mutants", []), list) else 0,
        }
        expected_name = extract_expected_name(rec["name"])

        try:
            orig, fn_name = build_callable_from_src(row.get("correct", ""), expected_name)
            if orig is None:
                raise ValueError("No callable function found in source")

            tuple_strat, annotations, param_names, sig_text = signature_info_and_strategy(orig)
            if tuple_strat is None:
                rec["status"] = "unsupported_signature"
                rec["compile_error"] = f"Unsupported signature {sig_text}"
                skipped_signature += 1
                prepared.append({
                    "meta": rec,
                    "original_func": None,
                    "mutants": [],
                    "tuple_strategy": None,
                    "annotations": None,
                    "param_names": None,
                    "function_name": fn_name or expected_name,
                    "correct_src": row.get("correct", ""),
                })
                continue

            mutants = []
            for msrc in row.get("mutants", []) if isinstance(row.get("mutants", []), list) else []:
                try:
                    mf, _ = build_callable_from_src(msrc, fn_name or expected_name)
                    if mf is not None:
                        mutants.append(mf)
                except Exception:
                    pass

            if len(mutants) == 0:
                rec["status"] = "no_compilable_mutants"
                skipped_no_mutants += 1

            prepared.append({
                "meta": rec,
                "original_func": orig,
                "mutants": mutants,
                "tuple_strategy": tuple_strat,
                "annotations": annotations,
                "param_names": param_names,
                "function_name": fn_name or expected_name,
                "correct_src": row.get("correct", ""),
            })
        except Exception as e:
            rec["status"] = "compile_error"
            rec["compile_error"] = f"{type(e).__name__}: {e}"
            skipped_compile += 1
            prepared.append({
                "meta": rec,
                "original_func": None,
                "mutants": [],
                "tuple_strategy": None,
                "annotations": None,
                "param_names": None,
                "function_name": expected_name,
                "correct_src": row.get("correct", ""),
            })

    print(f"  Prepared {len(prepared)} functions | compile skips={skipped_compile} | signature skips={skipped_signature} | no mutant={skipped_no_mutants}")
    safe_write_output()

    print("[4-6/9] Run benchmark per function x repeat")
    all_hyp, all_pyn, all_combo, all_rnd = [], [], [], []
    half_gain = {"hypothesis": [], "pynguin": [], "combination": [], "random": []}
    repeat_drift = {"hypothesis": [], "pynguin": [], "combination": [], "random": []}

    pynguin_runs_total = 0
    pynguin_runs_nonempty = 0
    pynguin_attempt_total = 0
    pynguin_timeouts = 0
    combination_both_nonzero_runs = 0
    benchmarked_functions = 0

    t0 = time.time()

    for f_idx, p in enumerate(prepared, start=1):
        meta = p["meta"]
        fname = meta["name"]

        fr = {
            "function_id": fname,
            "function_name": p["function_name"],
            "status": meta["status"],
            "compile_error": meta["compile_error"],
            "num_mutants_raw": meta["num_mutants_raw"],
            "num_mutants_compilable": len(p["mutants"]),
            "hypothesis_kills": [],
            "pynguin_kills": [],
            "combination_kills": [],
            "random_kills": [],
            "hypothesis_half_budget_kills": [],
            "pynguin_half_budget_kills": [],
            "combination_half_budget_kills": [],
            "random_half_budget_kills": [],
            "hypothesis_unique_line_counts": [],
            "pynguin_unique_line_counts": [],
            "random_unique_line_counts": [],
            "combination_source_counts": [],
            "pynguin_meta": [],
        }

        orig = p["original_func"]
        mutants = p["mutants"]
        tuple_strat = p["tuple_strategy"]
        annotations = p["annotations"]
        param_names = p["param_names"]
        fn_name = p["function_name"]

        if (orig is None) or (tuple_strat is None) or (annotations is None) or (param_names is None) or (len(mutants) == 0):
            result["function_results"].append(fr)
            safe_write_output()
            continue

        benchmarked_functions += 1
        print(f"  Function {f_idx}/{len(prepared)}: {fname} | mutants={len(mutants)}")

        for rep in range(REPEATS):
            run_seed = SEED_BASE + f_idx * 1000 + rep

            h_inputs, h_lines_count, h_map = generate_hypothesis_inputs(orig, tuple_strat, INPUT_BUDGET, run_seed, TIMEOUT_CALL_S)

            p_inputs, p_meta = run_pynguin_with_retries(
                source_code=p["correct_src"],
                target_func_name=fn_name,
                param_names=param_names,
                budget=INPUT_BUDGET,
                base_seed=run_seed + 17,
            )

            pynguin_runs_total += 1
            pynguin_attempt_total += int(p_meta.get("attempts_used", 0))
            if len(p_inputs) > 0:
                pynguin_runs_nonempty += 1
            for a in p_meta.get("attempts", []):
                if a.get("timed_out", False):
                    pynguin_timeouts += 1

            p_line_union = set()
            for args in p_inputs:
                p_line_union.update(trace_lines_for_call(orig, args, timeout_s=TIMEOUT_CALL_S))
            p_lines_count = len(p_line_union)

            r_inputs = generate_random_inputs(annotations, INPUT_BUDGET, run_seed + 33)
            r_line_union = set()
            for args in r_inputs:
                r_line_union.update(trace_lines_for_call(orig, args, timeout_s=TIMEOUT_CALL_S))
            r_lines_count = len(r_line_union)

            c_inputs, c_src_counts = combine_inputs_balanced(h_inputs, p_inputs, INPUT_BUDGET)
            if c_src_counts["hypothesis"] > 0 and c_src_counts["pynguin"] > 0:
                combination_both_nonzero_runs += 1

            hk = detect_kills(orig, mutants, h_inputs, TIMEOUT_CALL_S)
            pk = detect_kills(orig, mutants, p_inputs, TIMEOUT_CALL_S) if len(p_inputs) > 0 else 0
            ck = detect_kills(orig, mutants, c_inputs, TIMEOUT_CALL_S)
            rk = detect_kills(orig, mutants, r_inputs, TIMEOUT_CALL_S)

            hk_half = detect_kills(orig, mutants, h_inputs[:HALF_BUDGET], TIMEOUT_CALL_S)
            pk_half = detect_kills(orig, mutants, p_inputs[:HALF_BUDGET], TIMEOUT_CALL_S) if len(p_inputs) > 0 else 0
            ck_half = detect_kills(orig, mutants, c_inputs[:HALF_BUDGET], TIMEOUT_CALL_S)
            rk_half = detect_kills(orig, mutants, r_inputs[:HALF_BUDGET], TIMEOUT_CALL_S)

            fr["hypothesis_kills"].append(int(hk))
            fr["pynguin_kills"].append(int(pk))
            fr["combination_kills"].append(int(ck))
            fr["random_kills"].append(int(rk))

            fr["hypothesis_half_budget_kills"].append(int(hk_half))
            fr["pynguin_half_budget_kills"].append(int(pk_half))
            fr["combination_half_budget_kills"].append(int(ck_half))
            fr["random_half_budget_kills"].append(int(rk_half))

            fr["hypothesis_unique_line_counts"].append(int(h_lines_count))
            fr["pynguin_unique_line_counts"].append(int(p_lines_count))
            fr["random_unique_line_counts"].append(int(r_lines_count))

            fr["combination_source_counts"].append(c_src_counts)
            fr["pynguin_meta"].append(p_meta)

            all_hyp.append(int(hk))
            all_pyn.append(int(pk))
            all_combo.append(int(ck))
            all_rnd.append(int(rk))

            half_gain["hypothesis"].append(float(hk - hk_half))
            half_gain["pynguin"].append(float(pk - pk_half))
            half_gain["combination"].append(float(ck - ck_half))
            half_gain["random"].append(float(rk - rk_half))

            print(
                f"    rep {rep+1}/{REPEATS} | kills H/P/C/R={hk}/{pk}/{ck}/{rk} | lines H/P/R={h_lines_count}/{p_lines_count}/{r_lines_count} | py_inputs={len(p_inputs)} | py_attempts={p_meta.get('attempts_used', 0)}"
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

        fr["hypothesis_mean"] = float(np.mean(h_arr))
        fr["pynguin_mean"] = float(np.mean(p_arr))
        fr["combination_mean"] = float(np.mean(c_arr))
        fr["random_mean"] = float(np.mean(r_arr))

        fr["mean_delta_combination_minus_hypothesis"] = float(np.mean(c_arr - h_arr))
        fr["mean_delta_combination_minus_pynguin"] = float(np.mean(c_arr - p_arr))
        fr["mean_delta_combination_minus_random"] = float(np.mean(c_arr - r_arr))

        result["function_results"].append(fr)
        safe_write_output()

        elapsed_min = (time.time() - t0) / 60.0
        print(f"  ...function done ({f_idx}/{len(prepared)}), elapsed {elapsed_min:.1f} min")

    print("[7/9] Statistical tests: paired t-tests + Holm correction")
    arr_h = np.array(all_hyp, dtype=float)
    arr_p = np.array(all_pyn, dtype=float)
    arr_c = np.array(all_combo, dtype=float)
    arr_r = np.array(all_rnd, dtype=float)

    if len(arr_c) >= 2 and len(arr_c) == len(arr_h) == len(arr_p) == len(arr_r):
        t_ch = stats.ttest_rel(arr_c, arr_h)
        t_cp = stats.ttest_rel(arr_c, arr_p)
        t_cr = stats.ttest_rel(arr_c, arr_r)

        pvals = {
            "combination_vs_hypothesis": float(t_ch.pvalue),
            "combination_vs_pynguin": float(t_cp.pvalue),
            "combination_vs_random": float(t_cr.pvalue),
        }
        holm = holm_correction(pvals, alpha=ALPHA)

        result["aggregate"] = {
            "n_paired_observations": int(len(arr_c)),
            "n_functions_total_dataset": int(len(prepared)),
            "n_functions_benchmarked": int(benchmarked_functions),
            "mean_detected_faults": {
                "hypothesis": float(np.mean(arr_h)),
                "pynguin": float(np.mean(arr_p)),
                "combination": float(np.mean(arr_c)),
                "random": float(np.mean(arr_r)),
            },
            "std_detected_faults": {
                "hypothesis": float(np.std(arr_h, ddof=1)),
                "pynguin": float(np.std(arr_p, ddof=1)),
                "combination": float(np.std(arr_c, ddof=1)),
                "random": float(np.std(arr_r, ddof=1)),
            },
            "mean_differences": {
                "combination_minus_hypothesis": float(np.mean(arr_c - arr_h)),
                "combination_minus_pynguin": float(np.mean(arr_c - arr_p)),
                "combination_minus_random": float(np.mean(arr_c - arr_r)),
            },
        }

        # function-level paired tests (repeat averages per function)
        f_means = []
        for fr in result["function_results"]:
            if fr.get("status") == "ok" and len(fr.get("combination_kills", [])) == REPEATS:
                f_means.append((
                    float(np.mean(fr["hypothesis_kills"])),
                    float(np.mean(fr["pynguin_kills"])),
                    float(np.mean(fr["combination_kills"])),
                    float(np.mean(fr["random_kills"])),
                ))

        function_level = {"n_functions": int(len(f_means))}
        if len(f_means) >= 2:
            fh = np.array([x[0] for x in f_means])
            fp = np.array([x[1] for x in f_means])
            fc = np.array([x[2] for x in f_means])
            frn = np.array([x[3] for x in f_means])
            function_level.update({
                "combination_vs_hypothesis": {
                    "t_statistic": float(stats.ttest_rel(fc, fh).statistic),
                    "p_value": float(stats.ttest_rel(fc, fh).pvalue),
                },
                "combination_vs_pynguin": {
                    "t_statistic": float(stats.ttest_rel(fc, fp).statistic),
                    "p_value": float(stats.ttest_rel(fc, fp).pvalue),
                },
                "combination_vs_random": {
                    "t_statistic": float(stats.ttest_rel(fc, frn).statistic),
                    "p_value": float(stats.ttest_rel(fc, frn).pvalue),
                },
            })

        result["statistics"] = {
            "alpha": ALPHA,
            "paired_t_tests_observation_level": {
                "combination_vs_hypothesis": {"t_statistic": float(t_ch.statistic), "p_value": float(t_ch.pvalue)},
                "combination_vs_pynguin": {"t_statistic": float(t_cp.statistic), "p_value": float(t_cp.pvalue)},
                "combination_vs_random": {"t_statistic": float(t_cr.statistic), "p_value": float(t_cr.pvalue)},
            },
            "holm_correction": holm,
            "paired_t_tests_function_level": function_level,
        }
    else:
        result["warnings"].append("Insufficient paired observations for statistical tests")

    print("[8/9] Convergence/consistency checks")
    result["input_convergence"] = {
        "half_budget_gain_mean": {k: float(np.mean(v)) if len(v) else 0.0 for k, v in half_gain.items()},
        "half_budget_gain_std": {k: float(np.std(v, ddof=1)) if len(v) > 1 else 0.0 for k, v in half_gain.items()},
        "repeat_drift_mean": {k: float(np.mean(v)) if len(v) else 0.0 for k, v in repeat_drift.items()},
        "repeat_drift_std": {k: float(np.std(v, ddof=1)) if len(v) > 1 else 0.0 for k, v in repeat_drift.items()},
    }

    py_nonempty_rate = float(pynguin_runs_nonempty / pynguin_runs_total) if pynguin_runs_total else 0.0
    comb_both_rate = float(combination_both_nonzero_runs / pynguin_runs_total) if pynguin_runs_total else 0.0
    avg_py_attempts = float(pynguin_attempt_total / pynguin_runs_total) if pynguin_runs_total else 0.0

    result["aggregate"].update({
        "pynguin_operational": {
            "runs_total": int(pynguin_runs_total),
            "runs_nonempty": int(pynguin_runs_nonempty),
            "nonempty_input_rate": py_nonempty_rate,
            "timeouts_total_attempts": int(pynguin_timeouts),
            "avg_attempts_per_run": avg_py_attempts,
        },
        "combination_source_usage": {
            "runs_with_both_sources_nonzero": int(combination_both_nonzero_runs),
            "rate_with_both_sources_nonzero": comb_both_rate,
        },
    })

    # sanity checks
    sanity = []

    mean_random = result.get("aggregate", {}).get("mean_detected_faults", {}).get("random", 0.0)
    sanity.append({
        "name": "random_baseline_detects_nontrivial_faults",
        "passes": bool(mean_random > 0.5),
        "observed_mean_random_kills": float(mean_random),
        "threshold": 0.5,
    })

    mh = result.get("aggregate", {}).get("mean_detected_faults", {}).get("hypothesis", 0.0)
    sanity.append({
        "name": "hypothesis_beats_random_on_average",
        "passes": bool(mh >= mean_random),
        "mean_hypothesis": float(mh),
        "mean_random": float(mean_random),
    })

    sanity.append({
        "name": "pynguin_often_produces_nonempty_inputs",
        "passes": bool(py_nonempty_rate >= 0.9),
        "observed_nonempty_rate": py_nonempty_rate,
        "threshold": 0.9,
    })

    sanity.append({
        "name": "combination_actually_uses_both_strategies",
        "passes": bool(comb_both_rate >= 0.9),
        "observed_rate": comb_both_rate,
        "threshold": 0.9,
    })

    rd = result["input_convergence"].get("repeat_drift_mean", {})
    max_abs_drift = max(abs(float(rd.get(k, 0.0))) for k in ["hypothesis", "pynguin", "combination", "random"])
    sanity.append({
        "name": "repeat_consistency_drift_small",
        "passes": bool(max_abs_drift <= 0.5),
        "max_abs_repeat_drift_mean": float(max_abs_drift),
        "threshold": 0.5,
    })

    result["sanity_checks"] = sanity

    failed = [s["name"] for s in sanity if not s.get("passes", False)]
    if failed:
        result["warnings"].append(f"Failed sanity checks: {failed}")

    if skipped_no_mutants > 0 or skipped_compile > 0 or skipped_signature > 0:
        result["deviations"].append({
            "spec_step": "5",
            "done_instead": "Only benchmarked functions with compilable original and at least one compilable mutant",
            "reason": f"Excluded compile/signature/no-mutant cases: compile={skipped_compile}, signature={skipped_signature}, no_mutant={skipped_no_mutants}",
        })

    print("[9/9] Save outputs")
    safe_plot()

except Exception as e:
    tb = traceback.format_exc()
    print("[FATAL]", e)
    result["warnings"].append(f"Fatal error: {type(e).__name__}: {e}")
    result["warnings"].append(tb[-2000:])

finally:
    safe_write_output()
    try:
        safe_plot()
    except Exception:
        pass
    print("Done.")

```
