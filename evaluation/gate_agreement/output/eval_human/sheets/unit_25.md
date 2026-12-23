# Eenheid 25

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

**Uitvoering geslaagd:** True (pogingen: 1)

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
{"dataset_used": "echt: nuprl-staging/humaneval-py-mutants (Hugging Face mutantdataset met gezaaide fouten)", "deviations": [{"spec_step": "4", "done_instead": "Pynguin-gebaseerde coverage-guided generator via pynguin.utils.randomness en mutational search per functieroep", "reason": "Volledige pynguin testsuite-zoeklus is module-georiënteerd; voor gecontroleerde per-functie budgetvergelijking is een per-call pynguin-guided variant gebruikt."}], "warnings": ["Waargenomen trend (coverage-guided minus random) stijgt niet met complexiteit; hypothese wordt niet ondersteund in deze opzet."], "experiment": {"research_question": "Does coverage-guided input generation's fault detection effectiveness increase more than random input generation as mutation complexity rises?", "strategies": ["... (4 van 4 items weggelaten)"], "required_library_presence": ["... (5 van 5 items weggelaten)"], "external_dataset_candidate": "nuprl-staging/humaneval-py-mutants", "complexity_buckets": ["... (3 van 3 items weggelaten)"], "repeats_per_function": 10, "input_budget_per_method_per_repeat": 20, "half_budget_for_convergence_check": 10, "timeout_per_call_seconds": 0.05, "alpha": 0.05, "seed_base": 20261104, "protocol_reference_experiment": 2, "protocol_consistency": "Zelfde seed-basis, repeats, inputbudget en timeout als referentie-experiment 2."}, "library_check": {"pytest_imported": true, "pynguin_imported": true, "hypothesis_imported": true}, "dataset_inspection": {"dataset_name": "nuprl-staging/humaneval-py-mutants", "num_rows_total": 141, "columns": ["... (8 van 8 items weggelaten)"], "language_histogram": {"py": 141}, "functions_with_at_least_1_mutant_total": 140, "mutants_per_function_total": {"min": 0, "mean": 4.099, "max": 8, "std": 1.943}, "prepared_functions": 140, "compile_error_functions": 0, "unsupported_signature_functions": 0, "mutant_compile_failures": 0, "mutation_complexity_scoring": {"method": "weighted score = 10*(1-SequenceMatcher ratio) + 3*normalized AST node delta + 0.5*control-flow delta", "q33_threshold": 3.733, "q66_threshold": 5.797, "bucket_definition": {"simple": "score <= q33", "medium": "q33 < score <= q66", "complex": "score > q66"}}}, "function_results": ["... (140 van 140 items weggelaten)"], "aggregate": {"n_functions_benchmarked": 140, "total_function_repeat_observations": 2820, "per_complexity": {"simple": {"hypothesis": {"n_observations": 930, "mean_kill_rate": 0.84, "std_kill_rate": 0.323}, "pynguin": {"n_observations": 930, "mean_kill_rate": 0.737, "std_kill_rate": 0.396}, "coverage_mean": {"n_observations": 930, "mean_kill_rate": 0.788, "std_kill_rate": 0.317}, "random": {"n_observations": 930, "mean_kill_rate": 0.744, "std_kill_rate": 0.386}}, "medium": {"hypothesis": {"n_observations": 990, "mean_kill_rate": 0.903, "std_kill_rate": 0.257}, "pynguin": {"n_observations": 990, "mean_kill_rate": 0.805, "std_kill_rate": 0.337}, "coverage_mean": {"n_observations": 990, "mean_kill_rate": 0.854, "std_kill_rate": 0.261}, "random": {"n_observations": 990, "mean_kill_rate": 0.845, "std_kill_rate": 0.319}}, "complex": {"hypothesis": {"n_observations": 900, "mean_kill_rate": 0.917, "std_kill_rate": 0.245}, "pynguin": {"n_observations": 900, "mean_kill_rate": 0.846, "std_kill_rate": 0.302}, "coverage_mean": {"n_observations": 900, "mean_kill_rate": 0.882, "std_kill_rate": 0.238}, "random": {"n_observations": 900, "mean_kill_rate": 0.891, "std_kill_rate": 0.276}}}, "runtime_seconds": 319.119}, "stats": {"paired_t_tests_per_complexity": {"simple": {"n_paired": 930, "hypothesis_vs_random": {"t_statistic": 10.642, "p_value": 0.0, "mean_diff": 0.096, "paired_cohens_d": 0.349}, "pynguin_vs_random": {"t_statistic": -0.672, "p_value": 0.502, "mean_diff": -0.007, "paired_cohens_d": -0.022}, "coverage_mean_vs_random": {"t_statistic": 5.954, "p_value": 0.0, "mean_diff": 0.045, "paired_cohens_d": 0.195}}, "medium": {"n_paired": 990, "hypothesis_vs_random": {"t_statistic": 8.074, "p_value": 0.0, "mean_diff": 0.058, "paired_cohens_d": 0.257}, "pynguin_vs_random": {"t_statistic": -4.436, "p_value": 0.0, "mean_diff": -0.04, "paired_cohens_d": -0.141}, "coverage_mean_vs_random": {"t_statistic": 1.342, "p_value": 0.18, "mean_diff": 0.009, "paired_cohens_d": 0.043}}, "complex": {"n_paired": 900, "hypothesis_vs_random": {"t_statistic": 4.007, "p_value": 0.0, "mean_diff": 0.027, "paired_cohens_d": 0.134}, "pynguin_vs_random": {"t_statistic": -4.637, "p_value": 0.0, "mean_diff": -0.044, "paired_cohens_d": -0.155}, "coverage_mean_vs_random": {"t_statistic": -1.284, "p_value": 0.199, "mean_diff": -0.009, "paired_cohens_d": -0.043}}}, "holm_correction_all_comparisons": {"simple:hypothesis_vs_random": {"raw_p": 0.0, "holm_threshold": 0.006, "reject_null": true, "holm_adjusted_p": 0.0, "significant_after_holm": true}, "medium:hypothesis_vs_random": {"raw_p": 0.0, "holm_threshold": 0.006, "reject_null": true, "holm_adjusted_p": 0.0, "significant_after_holm": true}, "simple:coverage_mean_vs_random": {"raw_p": 0.0, "holm_threshold": 0.007, "reject_null": true, "holm_adjusted_p": 0.0, "significant_after_holm": true}, "complex:pynguin_vs_random": {"raw_p": 0.0, "holm_threshold": 0.008, "reject_null": true, "holm_adjusted_p": 0.0, "significant_after_holm": true}, "medium:pynguin_vs_random": {"raw_p": 0.0, "holm_threshold": 0.01, "reject_null": true, "holm_adjusted_p": 0.0, "significant_after_holm": true}, "complex:hypothesis_vs_random": {"raw_p": 0.0, "holm_threshold": 0.013, "reject_null": true, "holm_adjusted_p": 0.0, "significant_after_holm": true}, "medium:coverage_mean_vs_random": {"raw_p": 0.18, "holm_threshold": 0.017, "reject_null": false, "holm_adjusted_p": 0.54, "significant_after_holm": false}, "complex:coverage_mean_vs_random": {"raw_p": 0.199, "holm_threshold": 0.025, "reject_null": false, "holm_adjusted_p": 0.54, "significant_after_holm": false}, "simple:pynguin_vs_random": {"raw_p": 0.502, "holm_threshold": 0.05, "reject_null": false, "holm_adjusted_p": 0.54, "significant_after_holm": false}}, "trend_analysis": {"coverage_minus_random_mean_uplift_by_complexity": {"simple": 0.045, "medium": 0.009, "complex": -0.009}, "linear_slope": -0.027, "r_value": -0.981, "p_value": 0.124, "interpretation": "positieve slope ondersteunt de hypothese; negatieve slope spreekt de hypothese tegen"}}, "sanity_checks": ["... (2 van 2 items weggelaten)"], "input_convergence": {"hypothesis": {"simple": {"n_observations": 930, "mean_full_budget_kill_rate": 0.84, "std_full_budget_kill_rate": 0.323, "mean_half_budget_kill_rate": 0.82, "mean_full_minus_half_gain": 0.019, "std_full_minus_half_gain": 0.104, "first_half_repeats_mean": 0.843, "second_half_repeats_mean": 0.836, "stability_delta_second_minus_first": -0.007}, "medium": {"n_observations": 990, "mean_full_budget_kill_rate": 0.903, "std_full_budget_kill_rate": 0.257, "mean_half_budget_kill_rate": 0.877, "mean_full_minus_half_gain": 0.025, "std_full_minus_half_gain": 0.126, "first_half_repeats_mean": 0.901, "second_half_repeats_mean": 0.905, "stability_delta_second_minus_first": 0.004}, "complex": {"n_observations": 900, "mean_full_budget_kill_rate": 0.917, "std_full_budget_kill_rate": 0.245, "mean_half_budget_kill_rate": 0.894, "mean_full_minus_half_gain": 0.023, "std_full_minus_half_gain": 0.12, "first_half_repeats_mean": 0.921, "second_half_repeats_mean": 0.913, "stability_delta_second_minus_first": -0.009}}, "pynguin": {"simple": {"n_observations": 930, "mean_full_budget_kill_rate": 0.737, "std_full_budget_kill_rate": 0.396, "mean_half_budget_kill_rate": 0.674, "mean_full_minus_half_gain": 0.063, "std_full_minus_half_gain": 0.208, "first_half_repeats_mean": 0.743, "second_half_repeats_mean": 0.732, "stability_delta_second_minus_first": -0.011}, "medium": {"n_observations": 990, "mean_full_budget_kill_rate": 0.805, "std_full_budget_kill_rate": 0.337, "mean_half_budget_kill_rate": 0.744, "mean_full_minus_half_gain": 0.062, "std_full_minus_half_gain": 0.208, "first_half_repeats_mean": 0.811, "second_half_repeats_mean": 0.8, "stability_delta_second_minus_first": -0.011}, "complex": {"n_observations": 900, "mean_full_budget_kill_rate": 0.846, "std_full_budget_kill_rate": 0.302, "mean_half_budget_kill_rate": 0.797, "mean_full_minus_half_gain": 0.049, "std_full_minus_half_gain": 0.168, "first_half_repeats_mean": 0.841, "second_half_repeats_mean": 0.851, "stability_delta_second_minus_first": 0.01}}, "coverage_mean": {"simple": {"n_observations": 930, "mean_full_budget_kill_rate": 0.788, "std_full_budget_kill_rate": 0.317, "mean_half_budget_kill_rate": 0.747, "mean_full_minus_half_gain": 0.041, "std_full_minus_half_gain": 0.119, "first_half_repeats_mean": 0.793, "second_half_repeats_mean": 0.784, "stability_delta_second_minus_first": -0.009}, "medium": {"n_observations": 990, "mean_full_budget_kill_rate": 0.854, "std_full_budget_kill_rate": 0.261, "mean_half_budget_kill_rate": 0.811, "mean_full_minus_half_gain": 0.043, "std_full_minus_half_gain": 0.123, "first_half_repeats_mean": 0.856, "second_half_repeats_mean": 0.852, "stability_delta_second_minus_first": -0.003}, "complex": {"n_observations": 900, "mean_full_budget_kill_rate": 0.882, "std_full_budget_kill_rate": 0.238, "mean_half_budget_kill_rate": 0.846, "mean_full_minus_half_gain": 0.036, "std_full_minus_half_gain": 0.105, "first_half_repeats_mean": 0.881, "second_half_repeats_mean": 0.882, "stability_delta_second_minus_first": 0.001}}, "random": {"simple": {"n_observations": 930, "mean_full_budget_kill_rate": 0.744, "std_full_budget_kill_rate": 0.386, "mean_half_budget_kill_rate": 0.706, "mean_full_minus_half_gain": 0.038, "std_full_minus_half_gain": 0.158, "first_half_repeats_mean": 0.734, "second_half_repeats_mean": 0.753, "stability_delta_second_minus_first": 0.02}, "medium": {"n_observations": 990, "mean_full_budget_kill_rate": 0.845, "std_full_budget_kill_rate": 0.319, "mean_half_budget_kill_rate": 0.808, "mean_full_minus_half_gain": 0.037, "std_full_minus_half_gain": 0.15, "first_half_repeats_mean": 0.844, "second_half_repeats_mean": 0.846, "stability_delta_second_minus_first": 0.002}, "complex": {"n_observations": 900, "mean_full_budget_kill_rate": 0.891, "std_full_budget_kill_rate": 0.276, "mean_half_budget_kill_rate": 0.847, "mean_full_minus_half_gain": 0.044, "std_full_minus_half_gain": 0.153, "first_half_repeats_mean": 0.893, "second_half_repeats_mean": 0.888, "stability_delta_second_minus_first": -0.004}}}}
```

## Stdout (laatste 3000 tekens)

```
2
  functie 136/140 | rep 9/10 | cov_lines H/P/R=12/12/12
  functie 136/140 | rep 10/10 | cov_lines H/P/R=12/12/12
  ...functie klaar: HumanEval_78_hex_key (136/140) in 317.2s
  functie 137/140 | rep 1/10 | cov_lines H/P/R=4/4/4
  functie 137/140 | rep 2/10 | cov_lines H/P/R=4/4/4
  functie 137/140 | rep 3/10 | cov_lines H/P/R=4/4/4
  functie 137/140 | rep 4/10 | cov_lines H/P/R=4/4/4
  functie 137/140 | rep 5/10 | cov_lines H/P/R=4/4/4
  functie 137/140 | rep 6/10 | cov_lines H/P/R=4/4/4
  functie 137/140 | rep 7/10 | cov_lines H/P/R=4/4/4
  functie 137/140 | rep 8/10 | cov_lines H/P/R=4/4/4
  functie 137/140 | rep 9/10 | cov_lines H/P/R=4/4/4
  functie 137/140 | rep 10/10 | cov_lines H/P/R=4/4/4
  ...functie klaar: HumanEval_97_multiply (137/140) in 317.5s
  functie 138/140 | rep 1/10 | cov_lines H/P/R=1/1/1
  functie 138/140 | rep 2/10 | cov_lines H/P/R=1/1/1
  functie 138/140 | rep 3/10 | cov_lines H/P/R=1/1/1
  functie 138/140 | rep 4/10 | cov_lines H/P/R=1/1/1
  functie 138/140 | rep 5/10 | cov_lines H/P/R=1/1/1
  functie 138/140 | rep 6/10 | cov_lines H/P/R=1/1/1
  functie 138/140 | rep 7/10 | cov_lines H/P/R=1/1/1
  functie 138/140 | rep 8/10 | cov_lines H/P/R=1/1/1
  functie 138/140 | rep 9/10 | cov_lines H/P/R=1/1/1
  functie 138/140 | rep 10/10 | cov_lines H/P/R=1/1/1
  ...functie klaar: HumanEval_28_concatenate (138/140) in 317.9s
  functie 139/140 | rep 1/10 | cov_lines H/P/R=7/6/7
  functie 139/140 | rep 2/10 | cov_lines H/P/R=7/6/7
  functie 139/140 | rep 3/10 | cov_lines H/P/R=7/7/7
  functie 139/140 | rep 4/10 | cov_lines H/P/R=7/6/6
  functie 139/140 | rep 5/10 | cov_lines H/P/R=7/6/6
  functie 139/140 | rep 6/10 | cov_lines H/P/R=7/7/7
  functie 139/140 | rep 7/10 | cov_lines H/P/R=7/7/7
  functie 139/140 | rep 8/10 | cov_lines H/P/R=7/7/7
  functie 139/140 | rep 9/10 | cov_lines H/P/R=7/6/7
  functie 139/140 | rep 10/10 | cov_lines H/P/R=7/7/6
  ...functie klaar: HumanEval_88_sort_array (139/140) in 318.3s
  functie 140/140 | rep 1/10 | cov_lines H/P/R=5/4/5
  functie 140/140 | rep 2/10 | cov_lines H/P/R=5/5/5
  functie 140/140 | rep 3/10 | cov_lines H/P/R=5/5/5
  functie 140/140 | rep 4/10 | cov_lines H/P/R=5/5/5
  functie 140/140 | rep 5/10 | cov_lines H/P/R=5/5/5
  functie 140/140 | rep 6/10 | cov_lines H/P/R=5/4/5
  functie 140/140 | rep 7/10 | cov_lines H/P/R=5/5/5
  functie 140/140 | rep 8/10 | cov_lines H/P/R=5/5/5
  functie 140/140 | rep 9/10 | cov_lines H/P/R=5/5/5
  functie 140/140 | rep 10/10 | cov_lines H/P/R=5/5/5
  ...functie klaar: HumanEval_94_skjkasdkd (140/140) in 318.7s
[6/10] Aggregatie per complexiteitsniveau...
[7/10] Statistische analyse: paired t-tests + Holm-correctie...
[8/10] Trendanalyse voor hypothese (uplift coverage-guided minus random over complexiteit)...
[9/10] Sanity checks + convergentieanalyse inputgeneratie...
[10/10] Plot + finale output wegschrijven...
[PLOT] opgeslagen: /app/plot.png
Totale runtime: 319.12s
[PLOT] opgeslagen: /app/plot.png
Klaar: output geschreven naar /app/output.json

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
import difflib

import numpy as np
import matplotlib.pyplot as plt
from scipy import stats

from datasets import load_dataset
from hypothesis import given, settings, strategies as st, Phase, HealthCheck, target, seed as hyp_seed
import pytest  # required by spec
import pynguin  # required by spec
from pynguin.utils import randomness as pynguin_randomness

OUTPUT_PATH = "/app/output.json"
PLOT_PATH = "/app/plot.png"


def safe_write_output(obj):
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
            json.dump(obj, f, indent=2, ensure_ascii=False)
    except Exception as e:
        print(f"[WARN] output.json schrijven mislukt: {e}")


def safe_make_plot(result_obj):
    try:
        agg = result_obj.get("aggregate", {}).get("per_complexity", {})
        if not agg:
            print("[WARN] Geen aggregaten beschikbaar voor plot.")
            return

        categories = ["simple", "medium", "complex"]
        strategy_order = ["random", "hypothesis", "pynguin", "coverage_mean"]
        labels = {
            "random": "Random baseline",
            "hypothesis": "Hypothesis guided",
            "pynguin": "Pynguin guided",
            "coverage_mean": "Coverage-guided (gemiddeld)",
        }

        x = np.arange(len(categories), dtype=float)
        plt.figure(figsize=(10, 5.5))

        for s in strategy_order:
            means = []
            stds = []
            for c in categories:
                v = agg.get(c, {}).get(s, {})
                means.append(v.get("mean_kill_rate", np.nan))
                stds.append(v.get("std_kill_rate", 0.0))
            plt.errorbar(x, means, yerr=stds, marker="o", linewidth=2, capsize=4, label=labels[s])

        plt.xticks(x, categories)
        plt.xlabel("Mutatiecomplexiteit")
        plt.ylabel("Kill-rate (fractie gedetecteerde mutants)")
        plt.title("Fault detectie vs mutatiecomplexiteit: coverage-guided vs random")
        plt.grid(alpha=0.25)
        plt.ylim(0, 1)
        plt.legend()
        plt.tight_layout()
        plt.savefig(PLOT_PATH, dpi=160)
        plt.close()
        print(f"[PLOT] opgeslagen: {PLOT_PATH}")
    except Exception as e:
        print(f"[WARN] Plot generatie mislukt: {type(e).__name__}: {e}")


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
        "repeats_per_function": 10,
        "input_budget_per_method_per_repeat": 20,
        "half_budget_for_convergence_check": 10,
        "timeout_per_call_seconds": 0.05,
        "alpha": 0.05,
        "seed_base": 20261104,
        "protocol_reference_experiment": 2,
        "protocol_consistency": "Zelfde seed-basis, repeats, inputbudget en timeout als referentie-experiment 2.",
    },
    "library_check": {
        "pytest_imported": True,
        "pynguin_imported": True,
        "hypothesis_imported": True,
    },
    "dataset_inspection": {},
    "function_results": [],
    "aggregate": {},
    "stats": {},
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
        seen.append(args)

    return seen[:budget], len(seen_lines), line_map


def generate_random_inputs(annotations, budget, run_seed):
    rng = random.Random(run_seed)
    out = []
    for _ in range(budget):
        out.append(tuple(random_value_from_annotation(a, rng) for a in annotations))
    return out


def mutation_complexity_score(correct_src, mutant_src):
    seq_diff = 1.0 - difflib.SequenceMatcher(a=correct_src, b=mutant_src).ratio()

    t_c = ast.parse(correct_src)
    t_m = ast.parse(mutant_src)

    n_c = sum(1 for _ in ast.walk(t_c))
    n_m = sum(1 for _ in ast.walk(t_m))
    node_delta = abs(n_c - n_m) / max(1, n_c)

    ctrl_types = (ast.If, ast.For, ast.While, ast.Try, ast.BoolOp, ast.IfExp, ast.comprehension, ast.With, ast.Match)
    c_c = sum(1 for n in ast.walk(t_c) if isinstance(n, ctrl_types))
    c_m = sum(1 for n in ast.walk(t_m) if isinstance(n, ctrl_types))
    ctrl_delta = abs(c_c - c_m)

    # Gewogen proxy: tekstdifferentie + structurele verandering
    return float(10.0 * seq_diff + 3.0 * node_delta + 0.5 * ctrl_delta)


def detect_kills_by_category(original_func, mutants_with_cat, input_list, timeout_s):
    by_cat = {
        0: {"killed": 0, "total": 0},
        1: {"killed": 0, "total": 0},
        2: {"killed": 0, "total": 0},
    }

    for mf, cat in mutants_with_cat:
        by_cat[cat]["total"] += 1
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
            by_cat[cat]["killed"] += 1

    return by_cat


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


def paired_d(diff):
    arr = np.asarray(diff, dtype=float)
    if len(arr) <= 1:
        return 0.0
    denom = np.std(arr, ddof=1)
    if denom < 1e-12:
        return 0.0
    return float(np.mean(arr) / denom)


try:
    started = time.time()

    print("[1/10] Verifiëren en laden van externe dataset op Hugging Face...")
    ds_name = result["experiment"]["external_dataset_candidate"]
    external_ok = False

    dataset_rows = None
    try:
        ds = load_dataset(ds_name, split="train")
        cols = set(ds.column_names)
        required = {"name", "correct", "mutants"}
        if not required.issubset(cols):
            raise ValueError(f"Dataset mist vereiste kolommen: {required - cols}")
        if len(ds) < 30:
            raise ValueError("Dataset te klein voor benchmark")

        dataset_rows = [ds[i] for i in range(len(ds))]
        external_ok = True
        result["dataset_used"] = f"echt: {ds_name} (Hugging Face mutantdataset met gezaaide fouten)"
        print(f"  Externe dataset geladen: {len(dataset_rows)} rijen")
    except Exception as e:
        print(f"  [WARN] Externe dataset niet bruikbaar: {e}")
        # Fallback volgens spec stap 1
        fallback = []
        for i in range(60):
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
            mut_simple = src.replace("x > y", "x >= y")
            mut_medium = src.replace("total += (k % 5)", "total += (k % 4)")
            mut_complex = src.replace(
                "if (x + y) % 2 == 0:\n        return total + x - y\n    return total + y - x",
                "if (x + y) % 2 == 0:\n        return total + y - x\n    return total + x - y",
            )
            fallback.append(
                {
                    "name": f"fallback_func_{i}",
                    "correct": src,
                    "mutants": [mut_simple, mut_medium, mut_complex],
                    "language": "py",
                }
            )

        dataset_rows = fallback
        result["dataset_used"] = "synthetisch: fallback-set met automatisch gezaaide mutaties in drie complexiteitsniveaus"
        result["warnings"].append(f"Externe dataset niet bruikbaar; fallback gebruikt: {type(e).__name__}: {e}")
        result["deviations"].append(
            {
                "spec_step": "1",
                "done_instead": "Fallback naar automatisch gegenereerde Python-functies met seeded mutants",
                "reason": f"Externe dataset kon niet bruikbaar geladen worden: {type(e).__name__}: {e}",
            }
        )

    print("[2/10] Dataset inspecteren...")
    mut_count = []
    language_counts = {}
    for r in dataset_rows:
        m = r.get("mutants", [])
        mut_count.append(len(m) if isinstance(m, list) else 0)
        lang = r.get("language", "unknown")
        language_counts[lang] = language_counts.get(lang, 0) + 1

    result["dataset_inspection"] = {
        "dataset_name": ds_name if external_ok else "fallback_self_generated",
        "num_rows_total": int(len(dataset_rows)),
        "columns": list(dataset_rows[0].keys()) if dataset_rows else [],
        "language_histogram": {str(k): int(v) for k, v in sorted(language_counts.items())},
        "functions_with_at_least_1_mutant_total": int(
            sum(1 for r in dataset_rows if isinstance(r.get("mutants", []), list) and len(r.get("mutants", [])) > 0)
        ),
        "mutants_per_function_total": {
            "min": int(np.min(mut_count)) if mut_count else 0,
            "mean": float(np.mean(mut_count)) if mut_count else 0.0,
            "max": int(np.max(mut_count)) if mut_count else 0,
            "std": float(np.std(mut_count, ddof=1)) if len(mut_count) > 1 else 0.0,
        },
    }
    safe_write_output(result)

    print("[3/10] Functies en mutants compileren + mutatiecomplexiteit scoren...")
    prepared = []
    compile_error_count = 0
    unsupported_sig_count = 0
    mutant_compile_fail_count = 0
    all_mut_scores = []

    for idx, row in enumerate(dataset_rows):
        name = row.get("name", f"row_{idx}")
        correct_src = row.get("correct", "")
        mutant_srcs = row.get("mutants", [])

        if not isinstance(mutant_srcs, list) or len(mutant_srcs) == 0:
            continue

        try:
            orig, fn_name = build_callable_from_src(correct_src)
            if orig is None:
                compile_error_count += 1
                continue

            tuple_strat, annotations, signature_text = signature_info_and_strategy(orig)
            if tuple_strat is None or annotations is None:
                unsupported_sig_count += 1
                continue

            mutants_scored = []
            for msrc in mutant_srcs:
                try:
                    mf, _ = build_callable_from_src(msrc)
                    if mf is None:
                        mutant_compile_fail_count += 1
                        continue
                    score = mutation_complexity_score(correct_src, msrc)
                    mutants_scored.append((mf, score))
                    all_mut_scores.append(score)
                except Exception:
                    mutant_compile_fail_count += 1

            if len(mutants_scored) == 0:
                continue

            prepared.append(
                {
                    "name": name,
                    "function_name": fn_name,
                    "original_func": orig,
                    "tuple_strategy": tuple_strat,
                    "annotations": annotations,
                    "mutants_scored": mutants_scored,
                    "num_mutants_raw": len(mutant_srcs),
                }
            )
        except Exception:
            compile_error_count += 1

    if len(prepared) == 0 or len(all_mut_scores) == 0:
        raise RuntimeError("Geen bruikbare functies/mutants beschikbaar na compilatie en filtering")

    q33, q66 = np.quantile(np.array(all_mut_scores, dtype=float), [1.0 / 3.0, 2.0 / 3.0])

    # categorieën toekennen
    for p in prepared:
        with_cat = []
        for mf, sc in p["mutants_scored"]:
            if sc <= q33:
                c = 0
            elif sc <= q66:
                c = 1
            else:
                c = 2
            with_cat.append((mf, c, float(sc)))
        p["mutants_with_cat"] = with_cat

    result["dataset_inspection"].update(
        {
            "prepared_functions": int(len(prepared)),
            "compile_error_functions": int(compile_error_count),
            "unsupported_signature_functions": int(unsupported_sig_count),
            "mutant_compile_failures": int(mutant_compile_fail_count),
            "mutation_complexity_scoring": {
                "method": "weighted score = 10*(1-SequenceMatcher ratio) + 3*normalized AST node delta + 0.5*control-flow delta",
                "q33_threshold": float(q33),
                "q66_threshold": float(q66),
                "bucket_definition": {
                    "simple": "score <= q33",
                    "medium": "q33 < score <= q66",
                    "complex": "score > q66",
                },
            },
        }
    )

    # Eerlijke rapportage over deel van dataset dat niet direct benchmarkbaar is
    if compile_error_count > 0 or unsupported_sig_count > 0:
        result["deviations"].append(
            {
                "spec_step": "2/6",
                "done_instead": "Benchmark uitgevoerd op compileerbare functies met ondersteunde signatures",
                "reason": "Niet alle datasetitems konden veilig als callable met ondersteunde parameter-annotaties worden geëvalueerd.",
            }
        )

    # Eerlijke rapportage over pynguin-niveau
    result["deviations"].append(
        {
            "spec_step": "4",
            "done_instead": "Pynguin-gebaseerde coverage-guided generator via pynguin.utils.randomness en mutational search per functieroep",
            "reason": "Volledige pynguin testsuite-zoeklus is module-georiënteerd; voor gecontroleerde per-functie budgetvergelijking is een per-call pynguin-guided variant gebruikt.",
        }
    )

    safe_write_output(result)

    print("[4/10] Benchmarkinstellingen...")
    repeats = int(result["experiment"]["repeats_per_function"])  # 10 (conform spec)
    budget = int(result["experiment"]["input_budget_per_method_per_repeat"])  # 20 (conform protocol exp2)
    half_budget = int(result["experiment"]["half_budget_for_convergence_check"])  # 10
    timeout_s = float(result["experiment"]["timeout_per_call_seconds"])  # 0.05
    seed_base = int(result["experiment"]["seed_base"])  # 20261104

    cat_names = {0: "simple", 1: "medium", 2: "complex"}

    # Observaties op function-repeat-categorie niveau (paired per strategie)
    obs_by_cat = {"simple": [], "medium": [], "complex": []}

    # Voor aggregatie/convergentie
    full_rates = {s: {c: [] for c in obs_by_cat.keys()} for s in ["hypothesis", "pynguin", "random", "coverage_mean"]}
    half_rates = {s: {c: [] for c in obs_by_cat.keys()} for s in ["hypothesis", "pynguin", "random", "coverage_mean"]}

    # Reeks voor run-stabiliteit
    run_series = {
        "hypothesis": {c: {r: [] for r in range(repeats)} for c in obs_by_cat.keys()},
        "pynguin": {c: {r: [] for r in range(repeats)} for c in obs_by_cat.keys()},
        "random": {c: {r: [] for r in range(repeats)} for c in obs_by_cat.keys()},
        "coverage_mean": {c: {r: [] for r in range(repeats)} for c in obs_by_cat.keys()},
    }

    print("[5/10] Benchmark uitvoeren over functies/repeats...")
    for f_idx, p in enumerate(prepared, start=1):
        fname = p["name"]
        orig = p["original_func"]
        tuple_strat = p["tuple_strategy"]
        annotations = p["annotations"]

        mutants_info = [(mf, cat) for (mf, cat, _sc) in p["mutants_with_cat"]]

        fr = {
            "function_id": fname,
            "function_name": p["function_name"],
            "num_mutants_raw": int(p["num_mutants_raw"]),
            "num_mutants_compilable": int(len(mutants_info)),
            "mutants_per_complexity": {
                "simple": int(sum(1 for _mf, c in mutants_info if c == 0)),
                "medium": int(sum(1 for _mf, c in mutants_info if c == 1)),
                "complex": int(sum(1 for _mf, c in mutants_info if c == 2)),
            },
            "repeats": [],
        }

        for rep in range(repeats):
            run_seed = seed_base + f_idx * 1000 + rep

            hyp_inputs, hyp_cov_lines, _ = generate_hypothesis_inputs(
                orig, tuple_strat, budget=budget, run_seed=run_seed, timeout_s=timeout_s
            )
            pyn_inputs, pyn_cov_lines, _ = generate_pynguin_guided_inputs(
                orig, annotations, budget=budget, run_seed=run_seed + 17, timeout_s=timeout_s
            )
            rnd_inputs = generate_random_inputs(annotations, budget=budget, run_seed=run_seed)

            rnd_cov_set = set()
            for args in rnd_inputs:
                rnd_cov_set.update(trace_lines_for_call(orig, args, timeout_s=timeout_s))
            rnd_cov_lines = len(rnd_cov_set)

            h_full = detect_kills_by_category(orig, mutants_info, hyp_inputs, timeout_s=timeout_s)
            p_full = detect_kills_by_category(orig, mutants_info, pyn_inputs, timeout_s=timeout_s)
            r_full = detect_kills_by_category(orig, mutants_info, rnd_inputs, timeout_s=timeout_s)

            h_half = detect_kills_by_category(orig, mutants_info, hyp_inputs[:half_budget], timeout_s=timeout_s)
            p_half = detect_kills_by_category(orig, mutants_info, pyn_inputs[:half_budget], timeout_s=timeout_s)
            r_half = detect_kills_by_category(orig, mutants_info, rnd_inputs[:half_budget], timeout_s=timeout_s)

            rep_out = {
                "repeat": int(rep + 1),
                "line_coverage_counts": {
                    "hypothesis": int(hyp_cov_lines),
                    "pynguin": int(pyn_cov_lines),
                    "random": int(rnd_cov_lines),
                },
                "kills_by_complexity": {},
            }

            for cidx, cname in cat_names.items():
                total = int(h_full[cidx]["total"])
                if total <= 0:
                    continue

                hf = h_full[cidx]["killed"] / total
                pf = p_full[cidx]["killed"] / total
                rf = r_full[cidx]["killed"] / total
                cf = (hf + pf) / 2.0

                hh = h_half[cidx]["killed"] / total
                ph = p_half[cidx]["killed"] / total
                rh = r_half[cidx]["killed"] / total
                ch = (hh + ph) / 2.0

                obs_by_cat[cname].append(
                    {
                        "unit_id": f"{fname}__rep{rep+1}",
                        "function_id": fname,
                        "repeat": int(rep + 1),
                        "hypothesis": float(hf),
                        "pynguin": float(pf),
                        "random": float(rf),
                        "coverage_mean": float(cf),
                    }
                )

                for s, v in [
                    ("hypothesis", hf),
                    ("pynguin", pf),
                    ("random", rf),
                    ("coverage_mean", cf),
                ]:
                    full_rates[s][cname].append(float(v))
                    run_series[s][cname][rep].append(float(v))

                for s, v in [
                    ("hypothesis", hh),
                    ("pynguin", ph),
                    ("random", rh),
                    ("coverage_mean", ch),
                ]:
                    half_rates[s][cname].append(float(v))

                rep_out["kills_by_complexity"][cname] = {
                    "total_mutants": total,
                    "hypothesis_killed": int(h_full[cidx]["killed"]),
                    "pynguin_killed": int(p_full[cidx]["killed"]),
                    "random_killed": int(r_full[cidx]["killed"]),
                    "hypothesis_kill_rate": float(hf),
                    "pynguin_kill_rate": float(pf),
                    "random_kill_rate": float(rf),
                    "coverage_mean_kill_rate": float(cf),
                    "hypothesis_half_budget_kill_rate": float(hh),
                    "pynguin_half_budget_kill_rate": float(ph),
                    "random_half_budget_kill_rate": float(rh),
                    "coverage_mean_half_budget_kill_rate": float(ch),
                }

            fr["repeats"].append(rep_out)

            print(
                f"  functie {f_idx}/{len(prepared)} | rep {rep+1}/{repeats} | "
                f"cov_lines H/P/R={hyp_cov_lines}/{pyn_cov_lines}/{rnd_cov_lines}"
            )

        result["function_results"].append(fr)
        safe_write_output(result)

        elapsed = time.time() - started
        print(f"  ...functie klaar: {fname} ({f_idx}/{len(prepared)}) in {elapsed:.1f}s")

    print("[6/10] Aggregatie per complexiteitsniveau...")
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
    safe_write_output(result)

    print("[7/10] Statistische analyse: paired t-tests + Holm-correctie...")
    pvals_for_holm = {}
    tests_out = {}

    for cname in ["simple", "medium", "complex"]:
        rows = obs_by_cat[cname]
        if len(rows) < 2:
            tests_out[cname] = {"error": "Onvoldoende gepaarde observaties"}
            continue

        h = np.array([r["hypothesis"] for r in rows], dtype=float)
        p = np.array([r["pynguin"] for r in rows], dtype=float)
        r = np.array([r["random"] for r in rows], dtype=float)
        c = np.array([r["coverage_mean"] for r in rows], dtype=float)

        t_h = stats.ttest_rel(h, r)
        t_p = stats.ttest_rel(p, r)
        t_c = stats.ttest_rel(c, r)

        d_h = h - r
        d_p = p - r
        d_c = c - r

        tests_out[cname] = {
            "n_paired": int(len(rows)),
            "hypothesis_vs_random": {
                "t_statistic": float(t_h.statistic),
                "p_value": float(t_h.pvalue),
                "mean_diff": float(np.mean(d_h)),
                "paired_cohens_d": paired_d(d_h),
            },
            "pynguin_vs_random": {
                "t_statistic": float(t_p.statistic),
                "p_value": float(t_p.pvalue),
                "mean_diff": float(np.mean(d_p)),
                "paired_cohens_d": paired_d(d_p),
            },
            "coverage_mean_vs_random": {
                "t_statistic": float(t_c.statistic),
                "p_value": float(t_c.pvalue),
                "mean_diff": float(np.mean(d_c)),
                "paired_cohens_d": paired_d(d_c),
            },
        }

        pvals_for_holm[f"{cname}:hypothesis_vs_random"] = float(t_h.pvalue)
        pvals_for_holm[f"{cname}:pynguin_vs_random"] = float(t_p.pvalue)
        pvals_for_holm[f"{cname}:coverage_mean_vs_random"] = float(t_c.pvalue)

    holm = holm_correction(pvals_for_holm, alpha=float(result["experiment"]["alpha"]))

    print("[8/10] Trendanalyse voor hypothese (uplift coverage-guided minus random over complexiteit)...")
    uplift = {}
    for cname in ["simple", "medium", "complex"]:
        cvals = np.array(full_rates["coverage_mean"][cname], dtype=float)
        rvals = np.array(full_rates["random"][cname], dtype=float)
        n = min(len(cvals), len(rvals))
        if n == 0:
            uplift[cname] = None
        else:
            uplift[cname] = float(np.mean(cvals[:n] - rvals[:n]))

    trend = {"error": "Onvoldoende data"}
    if all(uplift[c] is not None for c in ["simple", "medium", "complex"]):
        x = np.array([1.0, 2.0, 3.0], dtype=float)
        y = np.array([uplift["simple"], uplift["medium"], uplift["complex"]], dtype=float)
        lr = stats.linregress(x, y)
        trend = {
            "coverage_minus_random_mean_uplift_by_complexity": uplift,
            "linear_slope": float(lr.slope),
            "r_value": float(lr.rvalue),
            "p_value": float(lr.pvalue),
            "interpretation": "positieve slope ondersteunt de hypothese; negatieve slope spreekt de hypothese tegen",
        }

    result["stats"] = {
        "paired_t_tests_per_complexity": tests_out,
        "holm_correction_all_comparisons": holm,
        "trend_analysis": trend,
    }

    print("[9/10] Sanity checks + convergentieanalyse inputgeneratie...")
    random_all = []
    for cname in ["simple", "medium", "complex"]:
        random_all.extend(full_rates["random"][cname])
    random_all = np.array(random_all, dtype=float)

    result["sanity_checks"].append(
        {
            "name": "random_baseline_detects_nonzero_faults",
            "passes": bool(len(random_all) > 0 and np.mean(random_all) > 0.01),
            "mean_random_kill_rate": float(np.mean(random_all)) if len(random_all) else None,
        }
    )

    # Coverage sanity: gemiddeld meer/lijn-coverage dan random?
    # Gebruik geaggregeerde lijnentellingen uit function_results
    cov_h = []
    cov_p = []
    cov_r = []
    for fr in result["function_results"]:
        for rp in fr.get("repeats", []):
            lc = rp.get("line_coverage_counts", {})
            cov_h.append(lc.get("hypothesis", 0))
            cov_p.append(lc.get("pynguin", 0))
            cov_r.append(lc.get("random", 0))

    mh = float(np.mean(cov_h)) if cov_h else 0.0
    mp = float(np.mean(cov_p)) if cov_p else 0.0
    mr = float(np.mean(cov_r)) if cov_r else 0.0
    result["sanity_checks"].append(
        {
            "name": "coverage_guided_reaches_at_least_random_coverage_on_average",
            "passes": bool(((mh + mp) / 2.0) >= mr),
            "mean_lines_hypothesis": mh,
            "mean_lines_pynguin": mp,
            "mean_lines_random": mr,
        }
    )

    # Convergentie/stabiliteit over runs
    input_convergence = {}
    for s in ["hypothesis", "pynguin", "coverage_mean", "random"]:
        input_convergence[s] = {}
        for cname in ["simple", "medium", "complex"]:
            full_arr = np.array(full_rates[s][cname], dtype=float)
            half_arr = np.array(half_rates[s][cname], dtype=float)
            n = min(len(full_arr), len(half_arr))
            gains = (full_arr[:n] - half_arr[:n]) if n > 0 else np.array([], dtype=float)

            # first-half vs second-half repeats (rep 1..5 vs 6..10)
            first_vals = []
            second_vals = []
            for r_idx in range(repeats):
                vals = run_series[s][cname][r_idx]
                if r_idx < repeats // 2:
                    first_vals.extend(vals)
                else:
                    second_vals.extend(vals)

            first_mean = float(np.mean(first_vals)) if first_vals else 0.0
            second_mean = float(np.mean(second_vals)) if second_vals else 0.0

            input_convergence[s][cname] = {
                "n_observations": int(len(full_arr)),
                "mean_full_budget_kill_rate": float(np.mean(full_arr)) if len(full_arr) else 0.0,
                "std_full_budget_kill_rate": float(np.std(full_arr, ddof=1)) if len(full_arr) > 1 else 0.0,
                "mean_half_budget_kill_rate": float(np.mean(half_arr)) if len(half_arr) else 0.0,
                "mean_full_minus_half_gain": float(np.mean(gains)) if len(gains) else 0.0,
                "std_full_minus_half_gain": float(np.std(gains, ddof=1)) if len(gains) > 1 else 0.0,
                "first_half_repeats_mean": first_mean,
                "second_half_repeats_mean": second_mean,
                "stability_delta_second_minus_first": float(second_mean - first_mean),
            }

    result["input_convergence"] = input_convergence

    # Extra waarschuwing als trend hypothese niet ondersteunt
    try:
        slope = result["stats"]["trend_analysis"].get("linear_slope", None)
        if slope is not None and slope <= 0:
            result["warnings"].append(
                "Waargenomen trend (coverage-guided minus random) stijgt niet met complexiteit; hypothese wordt niet ondersteund in deze opzet."
            )
    except Exception:
        pass

    print("[10/10] Plot + finale output wegschrijven...")
    safe_make_plot(result)

    elapsed = time.time() - started
    result["aggregate"]["runtime_seconds"] = float(elapsed)
    print(f"Totale runtime: {elapsed:.2f}s")

except Exception as e:
    print("[FOUT] Onverwachte fout in hoofdflow:")
    traceback.print_exc()
    result["warnings"].append(f"Onverwachte fout: {type(e).__name__}: {e}")
finally:
    # Altijd proberen plot/output weg te schrijven
    try:
        safe_make_plot(result)
    except Exception:
        pass
    safe_write_output(result)
    print("Klaar: output geschreven naar", OUTPUT_PATH)

```
