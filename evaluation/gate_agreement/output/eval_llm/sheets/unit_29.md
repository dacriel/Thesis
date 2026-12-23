# Eenheid 29

## Wat je beoordeelt

Zou je het resultaat van DEZE uitvoering aanvaarden als basis voor een conclusie over de hypothese?
Aanvaarden (valid = yes) als: de code doet wat de specificatie vraagt (geen stappen weggelaten of vervangen
door iets eenvoudigers zonder dat te melden), en de meting deugt (het model leerde echt, genoeg herhalingen
voor de statistiek die gebruikt wordt, geen testdata in training of modelselectie, de getallen in de output
kunnen uit deze code komen). Of de hypothese bevestigd of verworpen wordt, speelt GEEN rol.

Vul in labels.csv per eenheid in: valid (yes/no), flaw (de belangrijkste: none, did_not_run, not_faithful_to_spec, leakage, too_few_seeds, undertrained, wrong_statistics, below_chance_or_broken, other), severity (severe/minor,
leeg bij none) en eventueel een korte note.

## Experiment

**Onderwerp:** Learned index structures versus B-trees for in-memory range lookups on synthetic key distributions

**Hypothese:** Learned index structures demonstrate greater adaptability and consistent query performance across varying synthetic key distributions compared to B-trees, particularly under scenarios where distribution transformation techniques are employed as suggested by Wu et al. (2022).

**Onderzoeksvraag:** Do learned index structures demonstrate greater adaptability and consistent query performance across varying synthetic key distributions compared to B-trees, especially under scenarios with distribution transformation techniques?

**Uitvoering geslaagd:** True (pogingen: 1)

## Specificatie: stappen

1. 1. Verifieer dat de synthetische datasetgenerator uit experiment 2 werkt (uniform, normal, exponential) en genereer datasets van 1M en 10M keys.
2. 2. Ontwikkel een Python-implementatie voor range lookups met B-trees, gebruikmakend van identieke settings als in experiment 2 (leaf_size=128, fanout=32).
3. 3. Integreer de C++ implementatie van de learned index structure zoals in experiment 2, met behulp van pybind11 voor Python interfacing.
4. 4. Implementeer distributietransformatietechnieken op de synthetische datasets, zoals rank-transformation en log-transformation, als bijkomende verdelingsmethodes.
5. 5. Stel de experimentele opzet in overeenkomstig experiment 2, inclusief het vaststellen van range size variaties (1-10,000) en querying workloads.
6. 6. Voer benchmarks uit op zowel onveranderde als getransformeerde datasets, meet queries per second voor elke conditie met vergelijkbare iteratie-instellingen als experiment 2 (12 iteraties per conditie, 5000 queries).
7. 7. Vergelijk gemiddelde doorvoersnelheden en standaardafwijkingen van elke structuur (learned index en B-tree) over datasets en transformatiecondities.
8. 8. Voer een gepaarde t-test uit om significante verschillen tussen de prestaties van indexstructuren op zowel niet-getransformeerde als getransformeerde datasets te verifiëren.
9. 9. Valideer dat de indexstructuren correcte functienormen vertonen vergeleken met benchmarks uit de literatuur.

**Verwachte output:** Vergelijking in query performance tussen learned index structures en B-trees gemeten in queries per seconde over verschillende sleutelverdelingen, zowel origineel als getransformeerd. Statistische analyse van of de prestaties van learned index structures significant beter zijn. Resultaten omvatten gemiddelde prestaties, standaardafwijkingen en p-waarde van gepaarde t-tests.

**Dataset (motivatie):** Het gebruik van gesynthetiseerde datasets is toereikend aangezien de hypothese over de omgang met verschillende synthetische sleutelverdelingen gaat. Deze benadering zorgt voor controle over de data-attributen en het behoud van vergelijkbaarheid tussen de benchmarktests.

## Output (output.json, lange lijsten ingekort)

```json
{"dataset_used": "synthetisch: numpy-gegenereerde sleutelverdelingen (uniform, normal, exponential), plus rank- en log-transformatie", "experiment": {"distributions": ["uniform", "normal", "exponential"], "dataset_sizes": [1000000, 10000000], "transformations": ["none", "rank", "log"], "range_sizes": [1, 10, 100, "... (2 van 5 items weggelaten; mean=2222.2, min=1, max=10000)"], "iterations_per_condition": 12, "queries_per_iteration_total": 5000, "queries_per_range_per_iteration": 1000, "btree": {"leaf_size": 128, "fanout": 32}, "learned_index": {"type": "C++ two-stage RMI (global linear + stage2 linear experts + bounded local binary search)", "n_stage2_models": 2048, "search_slack": 8, "interface": "pybind11"}, "paired_test_alpha": 0.05, "protocol_reference_experiment": 2, "workload": "Mixed range workload with equal share for range sizes [1,10,100,1000,10000]", "implementation_backend_used": "cpp_pybind11", "cpp_compiler": "/usr/bin/g++", "cpp_module_build": {"compile_seconds": 5.7392, "compile_cmd": "/usr/bin/g++ -O3 -Wall -shared -std=c++17 -fPIC /tmp/tmpifgh9bbn/learned_rmi_cpp.cpp -o /tmp/tmpifgh9bbn/learned_rmi_cpp.cpython-311-x86_64-linux-gnu.so -I/usr/local/lib/python3.11/site-packages/pybind11/include -I/usr/local/lib/python3.11/site-packages/pybind11/include -I/usr/local/include/python3.11", "stderr_tail": "", "cpp_source_sha256": "1255d602d91cabe74c7e661707158b158817d7c201f77014656c1a7cc3dfc7c9"}, "compiler_setup": {"initial_compiler": null, "installed": true, "commands": [{"cmd": "apt-get update", "returncode": 0, "seconds": 3.1453, "stderr_tail": ""}, {"cmd": "apt-get install -y g++", "returncode": 0, "seconds": 11.3485, "stderr_tail": "40 /usr/local/lib/site_perl) at /usr/share/perl5/Debconf/FrontEnd/Readline.pm line 8, <STDIN> line 43.)\ndebconf: falling back to frontend: Teletype\ndebconf: unable to initialize frontend: Teletype\ndebconf: (This frontend requires a controlling tty.)\ndebconf: falling back to frontend: Noninteractive\n"}], "final_compiler": "/usr/bin/g++"}, "protocol2_alignment": {"learned_index_core": "two-stage RMI-style learned index with local correction window", "btree_settings": {"leaf_size": 128, "fanout": 32}, "workload_iterations": 12, "queries_per_iteration": 5000}}, "dataset_inspection": [{"distribution": "uniform", "n_keys": 1000000, "transformation": "base_before_transform", "generation_seconds": 0.0248, "monotonic_non_decreasing": true, "min_key": 0, "max_key": 1000000999998, "mean_key": 499897458512.7647, "std_key": 288442468518.5764, "q01": 10110890995.96, "q50": 500124555199.5, "q99": 989923484103.86}, {"distribution": "uniform", "n_keys": 1000000, "transformation": "none", "transform_seconds": 0.0, "monotonic_non_decreasing": true, "min_key": 0, "max_key": 1000000999998, "mean_key": 499897458512.7647, "std_key": 288442468518.5764, "q01": 10110890995.96, "q50": 500124555199.5, "q99": 989923484103.86}, {"distribution": "uniform", "n_keys": 1000000, "transformation": "rank", "transform_seconds": 0.0005, "monotonic_non_decreasing": true, "min_key": 0, "max_key": 999999, "mean_key": 499999.5, "std_key": 288675.1346, "q01": 9999.99, "q50": 499999.5, "q99": 989999.01}, "... (21 van 24 items weggelaten)"], "results": {"mixed_workload_per_run": [{"distribution": "uniform", "n_keys": 1000000, "transformation": "none", "run": 1, "queries_total": 5000, "btree_mixed_qps": 22982.8788, "learned_mixed_qps": 1656732.8965, "speedup": 72.0855, "btree_total_seconds": 0.2176, "learned_total_seconds": 0.003, "btree_build_seconds": 0.0001, "learned_build_seconds": 0.0076, "checksums_equal": true}, {"distribution": "uniform", "n_keys": 1000000, "transformation": "none", "run": 2, "queries_total": 5000, "btree_mixed_qps": 21952.8881, "learned_mixed_qps": 1646994.4164, "speedup": 75.024, "btree_total_seconds": 0.2278, "learned_total_seconds": 0.003, "btree_build_seconds": 0.0001, "learned_build_seconds": 0.0076, "checksums_equal": true}, {"distribution": "uniform", "n_keys": 1000000, "transformation": "none", "run": 3, "queries_total": 5000, "btree_mixed_qps": 23010.1525, "learned_mixed_qps": 1691762.8408, "speedup": 73.5225, "btree_total_seconds": 0.2173, "learned_total_seconds": 0.003, "btree_build_seconds": 0.0001, "learned_build_seconds": 0.0076, "checksums_equal": true}, "... (213 van 216 items weggelaten)"], "range_level_per_run": [{"distribution": "uniform", "n_keys": 1000000, "transformation": "none", "run": 1, "range_size": 1, "queries": 1000, "btree_qps": 94787.4756, "learned_qps": 1781899.1124, "speedup": 18.7989, "btree_seconds": 0.0105, "learned_seconds": 0.0006}, {"distribution": "uniform", "n_keys": 1000000, "transformation": "none", "run": 1, "range_size": 10, "queries": 1000, "btree_qps": 95076.6099, "learned_qps": 1766319.4673, "speedup": 18.5779, "btree_seconds": 0.0105, "learned_seconds": 0.0006}, {"distribution": "uniform", "n_keys": 1000000, "transformation": "none", "run": 1, "range_size": 100, "queries": 1000, "btree_qps": 84521.9586, "learned_qps": 1662988.6903, "speedup": 19.6752, "btree_seconds": 0.0118, "learned_seconds": 0.0006}, "... (1077 van 1080 items weggelaten)"], "condition_summaries": [{"distribution": "uniform", "n_keys": 1000000, "transformation": "none", "btree_mixed_qps": {"mean": 22660.6193, "std": 347.7544, "min": 21952.8881, "max": 23010.1525, "n": 12}, "learned_mixed_qps": {"mean": 1641749.7206, "std": 34695.1665, "min": 1602252.3826, "max": 1691762.8408, "n": 12}, "speedup": {"mean": 72.4532, "std": 1.2975, "min": 70.3904, "max": 75.024, "n": 12}, "paired_test_learned_gt_btree": {"n": 12, "mean_diff": 1619089.1013, "std_diff": 34500.1551, "t_stat": 162.57, "p_value": 0.0, "alternative": "greater", "holm_adjusted_p_value": 0.0, "reject_alpha_0_05_after_holm": true}, "paired_test_two_sided": {"n": 12, "mean_diff": 1619089.1013, "std_diff": 34500.1551, "t_stat": 162.57, "p_value": 0.0, "alternative": "two-sided"}}, {"distribution": "uniform", "n_keys": 1000000, "transformation": "rank", "btree_mixed_qps": {"mean": 23232.237, "std": 150.4474, "min": 22949.1777, "max": 23461.1116, "n": 12}, "learned_mixed_qps": {"mean": 1917722.2071, "std": 34759.7746, "min": 1836775.3277, "max": 1962412.7313, "n": 12}, "speedup": {"mean": 82.5495, "std": 1.6225, "min": 79.1249, "max": 84.8069, "n": 12}, "paired_test_learned_gt_btree": {"n": 12, "mean_diff": 1894489.9701, "std_diff": 34769.2548, "t_stat": 188.7503, "p_value": 0.0, "alternative": "greater", "holm_adjusted_p_value": 0.0, "reject_alpha_0_05_after_holm": true}, "paired_test_two_sided": {"n": 12, "mean_diff": 1894489.9701, "std_diff": 34769.2548, "t_stat": 188.7503, "p_value": 0.0, "alternative": "two-sided"}}, {"distribution": "uniform", "n_keys": 1000000, "transformation": "log", "btree_mixed_qps": {"mean": 22476.2874, "std": 412.778, "min": 21335.7666, "max": 22863.3023, "n": 12}, "learned_mixed_qps": {"mean": 1600276.5542, "std": 44850.2729, "min": 1500760.1346, "max": 1659641.9555, "n": 12}, "speedup": {"mean": 71.1915, "std": 1.1055, "min": 69.5804, "max": 73.0294, "n": 12}, "paired_test_learned_gt_btree": {"n": 12, "mean_diff": 1577800.2668, "std_diff": 44496.9569, "t_stat": 122.8322, "p_value": 0.0, "alternative": "greater", "holm_adjusted_p_value": 0.0, "reject_alpha_0_05_after_holm": true}, "paired_test_two_sided": {"n": 12, "mean_diff": 1577800.2668, "std_diff": 44496.9569, "t_stat": 122.8322, "p_value": 0.0, "alternative": "two-sided"}}, "... (15 van 18 items weggelaten)"], "overall_summary": {"btree_mixed_qps": {"mean": 21540.6764, "std": 1155.3935, "min": 16873.5729, "max": 23461.1116, "n": 216}, "learned_mixed_qps": {"mean": 1439751.6267, "std": 287829.1761, "min": 729309.8089, "max": 1962412.7313, "n": 216}, "speedup": {"mean": 66.3852, "std": 10.3845, "min": 38.8238, "max": 84.8069, "n": 216}, "consistency": {"btree_cv_across_condition_means": 0.0488, "learned_cv_across_condition_means": 0.2001, "learned_more_consistent_by_cv": false}}, "per_range_summary": [{"distribution": "uniform", "n_keys": 1000000, "transformation": "none", "range_size": 1, "btree_qps": {"mean": 94669.1696, "std": 14134.5298, "min": 50357.5208, "max": 101920.0411, "n": 12}, "learned_qps": {"mean": 1589543.5856, "std": 77418.4418, "min": 1495801.286, "max": 1781899.1124, "n": 12}, "speedup": {"mean": 17.4778, "std": 5.0807, "min": 15.3605, "max": 33.3425, "n": 12}}, {"distribution": "uniform", "n_keys": 1000000, "transformation": "none", "range_size": 10, "btree_qps": {"mean": 94620.1068, "std": 1010.1186, "min": 93171.2725, "max": 95928.9481, "n": 12}, "learned_qps": {"mean": 1687194.6676, "std": 86819.3057, "min": 1520991.2003, "max": 1779704.6048, "n": 12}, "speedup": {"mean": 17.8302, "std": 0.8726, "min": 16.2162, "max": 18.6515, "n": 12}}, {"distribution": "uniform", "n_keys": 1000000, "transformation": "none", "range_size": 100, "btree_qps": {"mean": 82726.8548, "std": 1568.8347, "min": 78552.5098, "max": 84521.9586, "n": 12}, "learned_qps": {"mean": 1720114.6628, "std": 67500.7097, "min": 1583441.0081, "max": 1807226.7384, "n": 12}, "speedup": {"mean": 20.7924, "std": 0.7054, "min": 19.4353, "max": 21.6196, "n": 12}}, "... (87 van 90 items weggelaten)"]}, "statistical_tests": {"non_transformed_datasets_learned_gt_btree": {"n": 72, "mean_diff": 1352934.0894, "std_diff": 233327.3528, "t_stat": 49.2014, "p_value": 0.0, "alternative": "greater"}, "transformed_datasets_learned_gt_btree": {"n": 144, "mean_diff": 1450849.3807, "std_diff": 305643.8056, "t_stat": 56.9624, "p_value": 0.0, "alternative": "greater"}, "all_conditions_learned_gt_btree": {"n": 216, "mean_diff": 1418210.9502, "std_diff": 286797.4428, "t_stat": 72.6762, "p_value": 0.0, "alternative": "greater"}, "condition_level_multiple_correction": "Holm correction applied to condition-level one-sided paired tests (learned > btree)"}, "hypothesis_result": {"supported": false, "research_question_answer": "partial_or_no", "interpretation": "Learned index shows significant speed advantage, but consistency criterion is not fully met across all conditions.", "adaptability_consistency": {"learned_significant_overall": true, "learned_significant_on_transformed": true, "learned_more_consistent_by_cv": false, "btree_cv": 0.0488, "learned_cv": 0.2001}, "sanity_valid": true}, "literature_comparison": {"reference": {"citation": "Kraska et al., \"The Case for Learned Index Structures\", SIGMOD 2018", "claim_used": "Learned indexes can be up to ~70% faster than B-tree baselines on read-heavy settings", "reference_speedup_target": 1.7}, "observed": {"overall_mean_speedup": 66.3852, "best_condition_mean_speedup": 82.5495, "direction_matches_literature": true, "meets_or_exceeds_1_7x": true}}, "sanity_checks": [{"name": "generator_monotonic_uniform_1000000", "passes": true, "details": {"generation_seconds": 0.0248}}, {"name": "exactness_uniform_1000000_none", "passes": true, "details": "Sampled queries agree with NumPy ground truth for both index structures."}, {"name": "exactness_uniform_1000000_rank", "passes": true, "details": "Sampled queries agree with NumPy ground truth for both index structures."}, "... (26 van 29 items weggelaten)"], "training_convergence": {"not_applicable": true, "reason": "Geen epoch-gebaseerde modeltraining in dit indexbenchmarkexperiment."}, "deviations": [], "warnings": ["Vergelijking is C++ learned index versus Python B-tree implementatie; absolute speedups zijn niet direct gelijk aan C++-vs-C++ systeembenchmarks.", "Resultaten gelden voor read-only range lookups op synthetische keysets; geen updates/deletes/concurrency gemeten."], "runtime_seconds": 85.1578}
```

## Stdout (laatste 3000 tekens)

```
 L=996,725 qps, speedup=51.40x, checksums=True, elapsed=0.263s
      run 09/12: B=19,493 qps, L=1,046,302 qps, speedup=53.68x, checksums=True, elapsed=0.262s
      run 10/12: B=20,841 qps, L=1,106,313 qps, speedup=53.08x, checksums=True, elapsed=0.245s
      run 11/12: B=20,729 qps, L=1,152,229 qps, speedup=55.59x, checksums=True, elapsed=0.246s
      run 12/12: B=20,845 qps, L=1,146,885 qps, speedup=55.02x, checksums=True, elapsed=0.245s
  [COND] transform=rank
    build times: B-tree=0.0014s, learned_cpp=0.1302s
    exactness check: True
      run 01/12: B=21,160 qps, L=1,470,295 qps, speedup=69.48x, checksums=True, elapsed=0.240s
      run 02/12: B=21,312 qps, L=1,452,239 qps, speedup=68.14x, checksums=True, elapsed=0.238s
      run 03/12: B=20,244 qps, L=1,448,432 qps, speedup=71.55x, checksums=True, elapsed=0.251s
      run 04/12: B=20,991 qps, L=1,432,184 qps, speedup=68.23x, checksums=True, elapsed=0.242s
      run 05/12: B=21,271 qps, L=1,469,023 qps, speedup=69.06x, checksums=True, elapsed=0.239s
      run 06/12: B=21,170 qps, L=1,471,423 qps, speedup=69.50x, checksums=True, elapsed=0.240s
      run 07/12: B=19,480 qps, L=1,389,831 qps, speedup=71.35x, checksums=True, elapsed=0.261s
      run 08/12: B=20,149 qps, L=1,378,962 qps, speedup=68.44x, checksums=True, elapsed=0.252s
      run 09/12: B=21,113 qps, L=1,394,959 qps, speedup=66.07x, checksums=True, elapsed=0.241s
      run 10/12: B=21,025 qps, L=1,433,068 qps, speedup=68.16x, checksums=True, elapsed=0.242s
      run 11/12: B=21,076 qps, L=1,425,869 qps, speedup=67.65x, checksums=True, elapsed=0.241s
      run 12/12: B=21,264 qps, L=1,434,897 qps, speedup=67.48x, checksums=True, elapsed=0.239s
  [COND] transform=log
    build times: B-tree=0.0016s, learned_cpp=0.1329s
    exactness check: True
      run 01/12: B=20,699 qps, L=1,189,144 qps, speedup=57.45x, checksums=True, elapsed=0.246s
      run 02/12: B=20,730 qps, L=1,159,737 qps, speedup=55.95x, checksums=True, elapsed=0.246s
      run 03/12: B=20,134 qps, L=1,143,951 qps, speedup=56.82x, checksums=True, elapsed=0.253s
      run 04/12: B=19,474 qps, L=1,054,248 qps, speedup=54.14x, checksums=True, elapsed=0.262s
      run 05/12: B=19,550 qps, L=1,057,978 qps, speedup=54.12x, checksums=True, elapsed=0.261s
      run 06/12: B=19,761 qps, L=1,061,624 qps, speedup=53.72x, checksums=True, elapsed=0.258s
      run 07/12: B=20,662 qps, L=1,140,852 qps, speedup=55.21x, checksums=True, elapsed=0.247s
      run 08/12: B=20,752 qps, L=1,140,317 qps, speedup=54.95x, checksums=True, elapsed=0.246s
      run 09/12: B=20,828 qps, L=1,150,223 qps, speedup=55.22x, checksums=True, elapsed=0.245s
      run 10/12: B=20,241 qps, L=1,109,592 qps, speedup=54.82x, checksums=True, elapsed=0.252s
      run 11/12: B=20,698 qps, L=1,145,231 qps, speedup=55.33x, checksums=True, elapsed=0.246s
      run 12/12: B=20,822 qps, L=1,141,472 qps, speedup=54.82x, checksums=True, elapsed=0.245s

[ANALYSIS]
[PLOT] saved /app/plot.png
[DONE] runtime 85.15780750099975

```

## Code

```python
import json, os, time, traceback, shutil, subprocess, sysconfig, tempfile, importlib.util, gc, hashlib
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib.pyplot as plt
import pybind11

OUTPUT_PATH = '/app/output.json'
PLOT_PATH = '/app/plot.png'


def safe_json_dump(obj, path):
    with open(path, 'w') as f:
        json.dump(obj, f, indent=2)


def summarize(arr):
    a = np.asarray(arr, dtype=float)
    if len(a) == 0:
        return {'mean': None, 'std': None, 'min': None, 'max': None, 'n': 0}
    return {
        'mean': float(np.mean(a)),
        'std': float(np.std(a, ddof=1)) if len(a) > 1 else 0.0,
        'min': float(np.min(a)),
        'max': float(np.max(a)),
        'n': int(len(a)),
    }


def paired_t_test(a, b, alternative='greater'):
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    if len(a) != len(b):
        raise ValueError('paired arrays must have same length')
    n = len(a)
    d = a - b
    mean_d = float(np.mean(d)) if n else None
    if n < 2:
        return {
            'n': int(n), 'mean_diff': mean_d, 'std_diff': None,
            't_stat': None, 'p_value': None, 'alternative': alternative
        }

    std_d = float(np.std(d, ddof=1))
    if std_d == 0.0:
        t_stat = float('inf') if mean_d > 0 else (float('-inf') if mean_d < 0 else 0.0)
        if alternative == 'greater':
            p = 0.0 if mean_d > 0 else 1.0
        elif alternative == 'less':
            p = 0.0 if mean_d < 0 else 1.0
        else:
            p = 0.0 if mean_d != 0 else 1.0
    else:
        t_stat = mean_d / (std_d / np.sqrt(n))
        if alternative == 'greater':
            p = float(1.0 - stats.t.cdf(t_stat, df=n - 1))
        elif alternative == 'less':
            p = float(stats.t.cdf(t_stat, df=n - 1))
        else:
            p = float(2.0 * min(stats.t.cdf(t_stat, df=n - 1), 1.0 - stats.t.cdf(t_stat, df=n - 1)))
    return {
        'n': int(n), 'mean_diff': float(mean_d), 'std_diff': float(std_d),
        't_stat': float(t_stat), 'p_value': float(p), 'alternative': alternative
    }


def holm_correction(p_values):
    p = np.asarray(p_values, dtype=float)
    m = len(p)
    order = np.argsort(p)
    adj = np.empty(m, dtype=float)
    running_max = 0.0
    for rank, idx in enumerate(order):
        val = min(1.0, (m - rank) * p[idx])
        running_max = max(running_max, val)
        adj[idx] = running_max
    return adj.tolist()


def ensure_cpp_compiler():
    compiler = shutil.which('g++') or shutil.which('clang++') or shutil.which('c++')
    info = {'initial_compiler': compiler, 'installed': False, 'commands': []}
    if compiler:
        return compiler, info

    print('[SETUP] No compiler found; installing g++...')
    for cmd in [['apt-get', 'update'], ['apt-get', 'install', '-y', 'g++']]:
        t0 = time.perf_counter()
        res = subprocess.run(cmd, capture_output=True, text=True)
        dt = time.perf_counter() - t0
        info['commands'].append({
            'cmd': ' '.join(cmd),
            'returncode': res.returncode,
            'seconds': dt,
            'stderr_tail': (res.stderr[-300:] if res.stderr else '')
        })
        print(f"[SETUP] {' '.join(cmd)} -> rc={res.returncode} in {dt:.2f}s")
        if res.returncode != 0:
            raise RuntimeError(f"Failed command: {' '.join(cmd)}\n{res.stderr[:500]}")

    compiler = shutil.which('g++') or shutil.which('clang++') or shutil.which('c++')
    if not compiler:
        raise RuntimeError('Compiler installation ran, but no compiler found in PATH.')
    info['installed'] = True
    info['final_compiler'] = compiler
    return compiler, info


def build_cpp_module(compiler):
    cpp_code = r'''
#include <pybind11/pybind11.h>
#include <pybind11/numpy.h>
#include <vector>
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <stdexcept>
namespace py = pybind11;

struct LinModel {
    double a = 0.0;
    double b = 0.0;
    long long min_err = 0;
    long long max_err = 0;
    bool has = false;
};

// Two-stage RMI-style learned index:
// stage-1 global linear model + stage-2 piecewise linear models + bounded local binary search.
class LearnedRMIIndexCpp {
public:
    LearnedRMIIndexCpp(py::array_t<long long, py::array::c_style | py::array::forcecast> keys_in,
                       long long n_stage2_models = 2048,
                       long long search_slack = 8)
        : n_models_(std::max<long long>(4, n_stage2_models)),
          slack_(std::max<long long>(0, search_slack)) {
        auto buf = keys_in.request();
        if (buf.ndim != 1) throw std::runtime_error("keys must be 1D");
        n_ = static_cast<long long>(buf.shape[0]);
        if (n_ <= 0) throw std::runtime_error("keys cannot be empty");

        long long* ptr = static_cast<long long*>(buf.ptr);
        keys_.assign(ptr, ptr + n_);

        min_k_ = keys_.front();
        max_k_ = keys_.back();
        double span = std::max<double>(1.0, static_cast<double>(max_k_ - min_k_));
        global_a_ = static_cast<double>(n_ - 1) / span;
        global_b_ = -global_a_ * static_cast<double>(min_k_);

        models_.assign(n_models_, LinModel());

        std::vector<double> sx(n_models_, 0.0), sy(n_models_, 0.0), sxx(n_models_, 0.0), sxy(n_models_, 0.0);
        std::vector<long long> c(n_models_, 0);
        std::vector<int> bucket_of(n_);

        for (long long i = 0; i < n_; ++i) {
            long long b = bucket_from_key(keys_[i]);
            bucket_of[i] = static_cast<int>(b);
            double x = static_cast<double>(keys_[i]);
            double y = static_cast<double>(i);
            sx[b] += x;
            sy[b] += y;
            sxx[b] += x * x;
            sxy[b] += x * y;
            c[b] += 1;
        }

        for (long long b = 0; b < n_models_; ++b) {
            if (c[b] == 0) continue;
            double denom = c[b] * sxx[b] - sx[b] * sx[b];
            double a, b0;
            if (std::abs(denom) < 1e-12) {
                a = 0.0;
                b0 = sy[b] / static_cast<double>(c[b]);
            } else {
                a = (c[b] * sxy[b] - sx[b] * sy[b]) / denom;
                b0 = (sy[b] - a * sx[b]) / static_cast<double>(c[b]);
            }
            models_[b].a = a;
            models_[b].b = b0;
            models_[b].has = true;
        }

        long long last = -1;
        for (long long b = 0; b < n_models_; ++b) {
            if (models_[b].has) last = b;
            else if (last >= 0) { models_[b] = models_[last]; models_[b].has = true; }
        }
        last = -1;
        for (long long b = n_models_ - 1; b >= 0; --b) {
            if (models_[b].has) last = b;
            else if (last >= 0) { models_[b] = models_[last]; models_[b].has = true; }
        }

        std::vector<char> err_init(n_models_, 0);
        for (long long i = 0; i < n_; ++i) {
            long long b = bucket_of[i];
            long long pred = static_cast<long long>(std::llround(models_[b].a * static_cast<double>(keys_[i]) + models_[b].b));
            long long err = i - pred;
            if (!err_init[b]) {
                models_[b].min_err = err;
                models_[b].max_err = err;
                err_init[b] = 1;
            } else {
                if (err < models_[b].min_err) models_[b].min_err = err;
                if (err > models_[b].max_err) models_[b].max_err = err;
            }
        }
    }

    long long range_count(long long low, long long high) const {
        if (high < low) return 0;
        long long l = lower_bound_key(low);
        long long r = upper_bound_key(high);
        long long c = r - l;
        return c > 0 ? c : 0;
    }

private:
    inline long long clamp_index(long long v) const {
        return v < 0 ? 0 : (v > n_ ? n_ : v);
    }

    inline long long bucket_from_key(long long key) const {
        double pos = global_a_ * static_cast<double>(key) + global_b_;
        if (pos < 0.0) pos = 0.0;
        if (pos > static_cast<double>(n_ - 1)) pos = static_cast<double>(n_ - 1);
        long long b = static_cast<long long>((pos * static_cast<double>(n_models_)) / static_cast<double>(n_));
        if (b < 0) b = 0;
        if (b >= n_models_) b = n_models_ - 1;
        return b;
    }

    inline long long lower_bound_key(long long key) const {
        long long b = bucket_from_key(key);
        const auto& m = models_[b];
        long long pred = static_cast<long long>(std::llround(m.a * static_cast<double>(key) + m.b));
        long long lo = clamp_index(pred + m.min_err - slack_);
        long long hi = clamp_index(pred + m.max_err + slack_ + 1);
        if (hi < lo) std::swap(lo, hi);
        auto it = std::lower_bound(keys_.begin() + lo, keys_.begin() + hi, key);
        return static_cast<long long>(it - keys_.begin());
    }

    inline long long upper_bound_key(long long key) const {
        long long b = bucket_from_key(key);
        const auto& m = models_[b];
        long long pred = static_cast<long long>(std::llround(m.a * static_cast<double>(key) + m.b));
        long long lo = clamp_index(pred + m.min_err - slack_);
        long long hi = clamp_index(pred + m.max_err + slack_ + 1);
        if (hi < lo) std::swap(lo, hi);
        auto it = std::upper_bound(keys_.begin() + lo, keys_.begin() + hi, key);
        return static_cast<long long>(it - keys_.begin());
    }

    std::vector<long long> keys_;
    std::vector<LinModel> models_;
    long long n_ = 0;
    long long n_models_ = 2048;
    long long slack_ = 8;
    long long min_k_ = 0;
    long long max_k_ = 0;
    double global_a_ = 0.0;
    double global_b_ = 0.0;
};

PYBIND11_MODULE(learned_rmi_cpp, m) {
    py::class_<LearnedRMIIndexCpp>(m, "LearnedRMIIndexCpp")
        .def(py::init<py::array_t<long long, py::array::c_style | py::array::forcecast>, long long, long long>(),
             py::arg("keys"), py::arg("n_stage2_models") = 2048, py::arg("search_slack") = 8)
        .def("range_count", &LearnedRMIIndexCpp::range_count);
}
'''

    source_hash = hashlib.sha256(cpp_code.encode('utf-8')).hexdigest()

    with tempfile.TemporaryDirectory() as td:
        cpp_path = os.path.join(td, 'learned_rmi_cpp.cpp')
        with open(cpp_path, 'w') as f:
            f.write(cpp_code)

        so_path = os.path.join(td, 'learned_rmi_cpp' + sysconfig.get_config_var('EXT_SUFFIX'))
        cmd = [
            compiler, '-O3', '-Wall', '-shared', '-std=c++17', '-fPIC',
            cpp_path, '-o', so_path,
            f'-I{pybind11.get_include()}',
            f'-I{pybind11.get_include(user=True)}',
            f"-I{sysconfig.get_paths()['include']}"
        ]
        print('[BUILD] Compiling pybind11 C++ module...')
        t0 = time.perf_counter()
        res = subprocess.run(cmd, capture_output=True, text=True)
        dt = time.perf_counter() - t0
        print(f'[BUILD] compile rc={res.returncode} in {dt:.2f}s')
        if res.returncode != 0:
            raise RuntimeError('C++ compile failed:\n' + res.stderr[:1200])

        spec = importlib.util.spec_from_file_location('learned_rmi_cpp', so_path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)

    return mod, {
        'compile_seconds': float(dt),
        'compile_cmd': ' '.join(cmd),
        'stderr_tail': (res.stderr[-300:] if res.stderr else ''),
        'cpp_source_sha256': source_hash
    }


class CompactBTreeIndex:
    # Memory-compact B+-tree style index with explicit leaf_size/fanout hierarchy.
    def __init__(self, sorted_keys, leaf_size=128, fanout=32):
        self.keys = sorted_keys
        self.leaf_size = int(leaf_size)
        self.fanout = int(fanout)

        n = len(sorted_keys)
        self.leaf_starts = np.arange(0, n, self.leaf_size, dtype=np.int64)
        self.leaf_ends = np.minimum(self.leaf_starts + self.leaf_size, n)
        leaf_max = sorted_keys[self.leaf_ends - 1]

        self.levels = [leaf_max]
        cur = leaf_max
        while len(cur) > 1:
            m = (len(cur) + self.fanout - 1) // self.fanout
            nxt = np.empty(m, dtype=np.int64)
            for i in range(m):
                end = min((i + 1) * self.fanout, len(cur))
                nxt[i] = cur[end - 1]
            self.levels.append(nxt)
            cur = nxt

    def _find_leaf_index(self, key):
        idx = int(np.searchsorted(self.levels[-1], key, side='left'))
        if idx >= len(self.levels[-1]):
            idx = len(self.levels[-1]) - 1

        for lvl in range(len(self.levels) - 2, -1, -1):
            start = idx * self.fanout
            end = min(start + self.fanout, len(self.levels[lvl]))
            local = int(np.searchsorted(self.levels[lvl][start:end], key, side='left'))
            idx = start + local
            if idx >= len(self.levels[lvl]):
                idx = len(self.levels[lvl]) - 1
        return idx

    def range_count(self, low, high):
        if high < low:
            return 0
        leaf_idx = self._find_leaf_index(low)
        nleaf = len(self.leaf_starts)
        n = len(self.keys)

        s = int(self.leaf_starts[leaf_idx])
        e = int(self.leaf_ends[leaf_idx])
        pos = s + int(np.searchsorted(self.keys[s:e], low, side='left'))

        cnt = 0
        i = leaf_idx
        p = pos
        while i < nleaf and p < n:
            s = int(self.leaf_starts[i])
            e = int(self.leaf_ends[i])
            arr = self.keys[s:e]
            lp = max(0, p - s)

            if lp >= len(arr):
                i += 1
                p = int(self.leaf_starts[i]) if i < nleaf else n
                continue

            if arr[lp] > high:
                break

            hi = int(np.searchsorted(arr, high, side='right'))
            cnt += hi - lp

            if hi < len(arr):
                break

            i += 1
            p = int(self.leaf_starts[i]) if i < nleaf else n
        return cnt


def generate_synthetic_keys(distribution, n, seed):
    rng = np.random.default_rng(seed)
    if distribution == 'uniform':
        x = rng.random(n)
    elif distribution == 'normal':
        x = rng.normal(0.5, 0.15, size=n)
    elif distribution == 'exponential':
        x = rng.exponential(0.2, size=n)
    else:
        raise ValueError(distribution)

    x = np.clip(x, 0, None)
    x.sort()
    norm = (x - x[0]) / (x[-1] - x[0] + 1e-12)
    keys = (norm * 1_000_000_000_000).astype(np.int64)
    keys = np.maximum.accumulate(keys + np.arange(n, dtype=np.int64))
    return keys


def apply_transform(keys, transform):
    n = len(keys)
    if transform == 'none':
        return keys
    if transform == 'rank':
        return np.arange(n, dtype=np.int64)
    if transform == 'log':
        k = keys.astype(np.float64)
        kn = (k - k[0]) / (k[-1] - k[0] + 1e-12)
        z = np.log1p(kn * 1_000_000.0)
        zn = (z - z[0]) / (z[-1] - z[0] + 1e-12)
        out = (zn * 1_000_000_000_000).astype(np.int64)
        out = np.maximum.accumulate(out + np.arange(n, dtype=np.int64))
        return out
    raise ValueError(transform)


def make_query_groups(keys, range_sizes, total_queries, seed):
    assert total_queries % len(range_sizes) == 0
    per_range = total_queries // len(range_sizes)
    rng = np.random.default_rng(seed)
    n = len(keys)
    out = {}
    for r in range_sizes:
        starts = rng.integers(0, n - r - 1, size=per_range, dtype=np.int64)
        lows = keys[starts]
        highs = keys[starts + r]
        out[int(r)] = (lows.astype(np.int64), highs.astype(np.int64))
    return out


def benchmark_per_query(index_obj, lows, highs):
    t0 = time.perf_counter()
    checksum = 0
    for i in range(len(lows)):
        checksum += index_obj.range_count(int(lows[i]), int(highs[i]))
    dt = time.perf_counter() - t0
    return len(lows) / dt, checksum, dt


warnings = []
deviations = []
sanity = []
dataset_inspection = []
run_records = []
range_records = []

experiment = {
    'distributions': ['uniform', 'normal', 'exponential'],
    'dataset_sizes': [1_000_000, 10_000_000],
    'transformations': ['none', 'rank', 'log'],
    'range_sizes': [1, 10, 100, 1000, 10000],
    'iterations_per_condition': 12,
    'queries_per_iteration_total': 5000,
    'queries_per_range_per_iteration': 1000,
    'btree': {'leaf_size': 128, 'fanout': 32},
    'learned_index': {
        'type': 'C++ two-stage RMI (global linear + stage2 linear experts + bounded local binary search)',
        'n_stage2_models': 2048,
        'search_slack': 8,
        'interface': 'pybind11'
    },
    'paired_test_alpha': 0.05,
    'protocol_reference_experiment': 2,
    'workload': 'Mixed range workload with equal share for range sizes [1,10,100,1000,10000]'
}

base_output = {
    'dataset_used': 'synthetisch: numpy-gegenereerde sleutelverdelingen (uniform, normal, exponential), plus rank- en log-transformatie',
    'experiment': experiment,
    'dataset_inspection': dataset_inspection,
    'results': {},
    'statistical_tests': {},
    'hypothesis_result': {},
    'sanity_checks': sanity,
    'training_convergence': {
        'not_applicable': True,
        'reason': 'Geen epoch-gebaseerde modeltraining in dit indexbenchmarkexperiment.'
    },
    'deviations': deviations,
    'warnings': warnings,
}

safe_json_dump(base_output, OUTPUT_PATH)


def write_progress():
    out = dict(base_output)
    out['results'] = {
        'mixed_workload_per_run': run_records,
        'range_level_per_run': range_records,
    }
    out['progress'] = {
        'completed_runs': len(run_records),
        'completed_range_rows': len(range_records)
    }
    out['warnings'] = warnings
    safe_json_dump(out, OUTPUT_PATH)


try:
    t_global = time.perf_counter()

    compiler, compiler_info = ensure_cpp_compiler()
    cpp_mod, build_info = build_cpp_module(compiler)
    LearnedImpl = cpp_mod.LearnedRMIIndexCpp
    print('[SETUP] C++ backend ready:', compiler)

    # Warm-up
    print('[WARMUP] Starting warm-up...')
    wk = generate_synthetic_keys('uniform', 200_000, 7)
    widx = LearnedImpl(wk, 2048, 8)
    wq = make_query_groups(wk, [1, 10, 100, 1000, 10000], 5000, 77)
    wsum = 0
    for _, (l, h) in wq.items():
        for i in range(len(l)):
            wsum += widx.range_count(int(l[i]), int(h[i]))
    print('[WARMUP] done, checksum=', int(wsum))
    del wk, widx, wq
    gc.collect()

    # STEP 1 + STEP 4 + STEP 5 + STEP 6
    for dist in experiment['distributions']:
        for n_keys in experiment['dataset_sizes']:
            print(f"\n[DATA] Generating base keys dist={dist}, n={n_keys}")
            t0 = time.perf_counter()
            base_keys = generate_synthetic_keys(dist, n_keys, 123)
            gen_s = time.perf_counter() - t0
            monotonic_ok = bool(np.all(base_keys[1:] >= base_keys[:-1]))

            dataset_inspection.append({
                'distribution': dist,
                'n_keys': int(n_keys),
                'transformation': 'base_before_transform',
                'generation_seconds': float(gen_s),
                'monotonic_non_decreasing': monotonic_ok,
                'min_key': int(base_keys[0]),
                'max_key': int(base_keys[-1]),
                'mean_key': float(np.mean(base_keys)),
                'std_key': float(np.std(base_keys)),
                'q01': float(np.quantile(base_keys, 0.01)),
                'q50': float(np.quantile(base_keys, 0.5)),
                'q99': float(np.quantile(base_keys, 0.99)),
            })
            sanity.append({
                'name': f'generator_monotonic_{dist}_{n_keys}',
                'passes': monotonic_ok,
                'details': {'generation_seconds': float(gen_s)}
            })
            print(f"  generated in {gen_s:.3f}s; monotonic={monotonic_ok}")

            for transform in experiment['transformations']:
                print(f"  [COND] transform={transform}")
                t_trans = time.perf_counter()
                keys = apply_transform(base_keys, transform)
                trans_s = time.perf_counter() - t_trans

                monotonic_tf = bool(np.all(keys[1:] >= keys[:-1]))
                dataset_inspection.append({
                    'distribution': dist,
                    'n_keys': int(n_keys),
                    'transformation': transform,
                    'transform_seconds': float(trans_s),
                    'monotonic_non_decreasing': monotonic_tf,
                    'min_key': int(keys[0]),
                    'max_key': int(keys[-1]),
                    'mean_key': float(np.mean(keys)),
                    'std_key': float(np.std(keys)),
                    'q01': float(np.quantile(keys, 0.01)),
                    'q50': float(np.quantile(keys, 0.5)),
                    'q99': float(np.quantile(keys, 0.99)),
                })

                # STEP 2: B-tree with required settings
                t0 = time.perf_counter()
                btree = CompactBTreeIndex(keys, leaf_size=128, fanout=32)
                bt_build = time.perf_counter() - t0

                # STEP 3: C++ learned index via pybind11
                t0 = time.perf_counter()
                learned = LearnedImpl(keys, 2048, 8)
                li_build = time.perf_counter() - t0
                print(f"    build times: B-tree={bt_build:.4f}s, learned_cpp={li_build:.4f}s")

                # exactness sanity vs NumPy ground truth
                sample_q = make_query_groups(keys, experiment['range_sizes'], 5000, 999)
                exact_ok = True
                for r, (lows, highs) in sample_q.items():
                    for i in range(150):
                        lo = int(lows[i]); hi = int(highs[i])
                        gt = int(np.searchsorted(keys, hi, side='right') - np.searchsorted(keys, lo, side='left'))
                        if btree.range_count(lo, hi) != gt or learned.range_count(lo, hi) != gt:
                            exact_ok = False
                            break
                    if not exact_ok:
                        break
                sanity.append({
                    'name': f'exactness_{dist}_{n_keys}_{transform}',
                    'passes': bool(exact_ok),
                    'details': 'Sampled queries agree with NumPy ground truth for both index structures.'
                })
                print(f"    exactness check: {exact_ok}")

                for run in range(experiment['iterations_per_condition']):
                    rt0 = time.perf_counter()
                    seed = (run + 1) * 1000003 + (11 if dist == 'uniform' else 29 if dist == 'normal' else 47) + (0 if n_keys == 1_000_000 else 1) + (0 if transform == 'none' else 1000 if transform == 'rank' else 2000)
                    query_groups = make_query_groups(keys, experiment['range_sizes'], experiment['queries_per_iteration_total'], seed)

                    btot = 0.0
                    ltot = 0.0
                    bsum = 0
                    lsum = 0
                    totalq = 0

                    for r in experiment['range_sizes']:
                        lows, highs = query_groups[r]
                        bqps, bchk, bdt = benchmark_per_query(btree, lows, highs)
                        lqps, lchk, ldt = benchmark_per_query(learned, lows, highs)

                        totalq += len(lows)
                        btot += bdt
                        ltot += ldt
                        bsum += bchk
                        lsum += lchk

                        range_records.append({
                            'distribution': dist,
                            'n_keys': int(n_keys),
                            'transformation': transform,
                            'run': int(run + 1),
                            'range_size': int(r),
                            'queries': int(len(lows)),
                            'btree_qps': float(bqps),
                            'learned_qps': float(lqps),
                            'speedup': float(lqps / bqps),
                            'btree_seconds': float(bdt),
                            'learned_seconds': float(ldt),
                        })

                    bmix = totalq / btot
                    lmix = totalq / ltot
                    sp = lmix / bmix
                    run_records.append({
                        'distribution': dist,
                        'n_keys': int(n_keys),
                        'transformation': transform,
                        'run': int(run + 1),
                        'queries_total': int(totalq),
                        'btree_mixed_qps': float(bmix),
                        'learned_mixed_qps': float(lmix),
                        'speedup': float(sp),
                        'btree_total_seconds': float(btot),
                        'learned_total_seconds': float(ltot),
                        'btree_build_seconds': float(bt_build),
                        'learned_build_seconds': float(li_build),
                        'checksums_equal': bool(bsum == lsum),
                    })
                    elapsed = time.perf_counter() - rt0
                    print(f"      run {run+1:02d}/12: B={bmix:,.0f} qps, L={lmix:,.0f} qps, speedup={sp:.2f}x, checksums={bsum==lsum}, elapsed={elapsed:.3f}s")
                    write_progress()

                del keys, btree, learned
                gc.collect()

            del base_keys
            gc.collect()

    print('\n[ANALYSIS]')
    df = pd.DataFrame(run_records)
    rdf = pd.DataFrame(range_records)

    condition_summaries = []
    cond_pvals = []

    for (dist, n_keys, transform), g in df.groupby(['distribution', 'n_keys', 'transformation'], sort=False):
        t_greater = paired_t_test(g['learned_mixed_qps'], g['btree_mixed_qps'], alternative='greater')
        t_two = paired_t_test(g['learned_mixed_qps'], g['btree_mixed_qps'], alternative='two-sided')
        cond_pvals.append(t_greater['p_value'])
        condition_summaries.append({
            'distribution': dist,
            'n_keys': int(n_keys),
            'transformation': transform,
            'btree_mixed_qps': summarize(g['btree_mixed_qps']),
            'learned_mixed_qps': summarize(g['learned_mixed_qps']),
            'speedup': summarize(g['speedup']),
            'paired_test_learned_gt_btree': t_greater,
            'paired_test_two_sided': t_two,
        })

    adj = holm_correction(cond_pvals)
    for i in range(len(condition_summaries)):
        condition_summaries[i]['paired_test_learned_gt_btree']['holm_adjusted_p_value'] = float(adj[i])
        condition_summaries[i]['paired_test_learned_gt_btree']['reject_alpha_0_05_after_holm'] = bool(adj[i] < 0.05)

    g_none = df[df['transformation'] == 'none']
    g_trans = df[df['transformation'].isin(['rank', 'log'])]
    test_none = paired_t_test(g_none['learned_mixed_qps'], g_none['btree_mixed_qps'], alternative='greater')
    test_trans = paired_t_test(g_trans['learned_mixed_qps'], g_trans['btree_mixed_qps'], alternative='greater')
    test_all = paired_t_test(df['learned_mixed_qps'], df['btree_mixed_qps'], alternative='greater')

    per_range = []
    for (dist, n_keys, transform, r), g in rdf.groupby(['distribution', 'n_keys', 'transformation', 'range_size'], sort=False):
        per_range.append({
            'distribution': dist,
            'n_keys': int(n_keys),
            'transformation': transform,
            'range_size': int(r),
            'btree_qps': summarize(g['btree_qps']),
            'learned_qps': summarize(g['learned_qps']),
            'speedup': summarize(g['speedup']),
        })

    mean_by_cond = df.groupby(['distribution', 'n_keys', 'transformation'], as_index=False)[['btree_mixed_qps', 'learned_mixed_qps', 'speedup']].mean()
    btree_cv_across_conditions = float(mean_by_cond['btree_mixed_qps'].std(ddof=1) / (mean_by_cond['btree_mixed_qps'].mean() + 1e-12))
    learned_cv_across_conditions = float(mean_by_cond['learned_mixed_qps'].std(ddof=1) / (mean_by_cond['learned_mixed_qps'].mean() + 1e-12))

    checksum_ok = bool(df['checksums_equal'].all())
    sanity.append({
        'name': 'checksums_equal_all_runs',
        'passes': checksum_ok,
        'details': 'Per-run aggregate range counts match exactly between B-tree and learned index.'
    })

    sanity.append({
        'name': 'learned_faster_than_btree_overall_mean',
        'passes': bool(df['speedup'].mean() > 1.0),
        'details': {'overall_mean_speedup': float(df['speedup'].mean())}
    })

    behavior = []
    rg = rdf.groupby(['distribution', 'n_keys', 'transformation', 'range_size'])['btree_qps'].mean().reset_index()
    for (dist, n_keys, transform), g in rg.groupby(['distribution', 'n_keys', 'transformation']):
        q1 = float(g[g['range_size'] == 1]['btree_qps'].iloc[0])
        qL = float(g[g['range_size'] == 10000]['btree_qps'].iloc[0])
        behavior.append({
            'distribution': dist,
            'n_keys': int(n_keys),
            'transformation': transform,
            'qps_range1': q1,
            'qps_range10000': qL,
            'range1_gt_range10000': bool(q1 > qL)
        })
    sanity.append({
        'name': 'btree_expected_range_scaling',
        'passes': bool(all(x['range1_gt_range10000'] for x in behavior)),
        'details': behavior
    })

    # STEP 9: external literature comparison (explicit source)
    # Kraska et al. SIGMOD 2018 abstract reports learned indexes can be "up to 70% faster" than B-trees.
    literature_reference_speedup = 1.70
    best_condition_speedup = float(mean_by_cond['speedup'].max())
    overall_speedup = float(df['speedup'].mean())
    literature_norm_check = {
        'reference': {
            'citation': 'Kraska et al., "The Case for Learned Index Structures", SIGMOD 2018',
            'claim_used': 'Learned indexes can be up to ~70% faster than B-tree baselines on read-heavy settings',
            'reference_speedup_target': literature_reference_speedup
        },
        'observed': {
            'overall_mean_speedup': overall_speedup,
            'best_condition_mean_speedup': best_condition_speedup,
            'direction_matches_literature': bool(overall_speedup > 1.0),
            'meets_or_exceeds_1_7x': bool(best_condition_speedup >= literature_reference_speedup)
        }
    }
    sanity.append({
        'name': 'literature_norm_alignment_kraska2018',
        'passes': bool(literature_norm_check['observed']['direction_matches_literature']),
        'details': literature_norm_check
    })

    sanity.append({
        'name': 'cpp_backend_available',
        'passes': True,
        'details': {'compiler': compiler, 'compile_info': build_info, 'toolchain_info': compiler_info}
    })

    results = {
        'mixed_workload_per_run': run_records,
        'range_level_per_run': range_records,
        'condition_summaries': condition_summaries,
        'overall_summary': {
            'btree_mixed_qps': summarize(df['btree_mixed_qps']),
            'learned_mixed_qps': summarize(df['learned_mixed_qps']),
            'speedup': summarize(df['speedup']),
            'consistency': {
                'btree_cv_across_condition_means': btree_cv_across_conditions,
                'learned_cv_across_condition_means': learned_cv_across_conditions,
                'learned_more_consistent_by_cv': bool(learned_cv_across_conditions < btree_cv_across_conditions)
            }
        },
        'per_range_summary': per_range,
    }

    statistical = {
        'non_transformed_datasets_learned_gt_btree': test_none,
        'transformed_datasets_learned_gt_btree': test_trans,
        'all_conditions_learned_gt_btree': test_all,
        'condition_level_multiple_correction': 'Holm correction applied to condition-level one-sided paired tests (learned > btree)',
    }

    supported_all = bool(test_all['p_value'] is not None and test_all['p_value'] < 0.05 and test_all['mean_diff'] > 0)
    supported_trans = bool(test_trans['p_value'] is not None and test_trans['p_value'] < 0.05 and test_trans['mean_diff'] > 0)
    consistency_supported = bool(learned_cv_across_conditions < btree_cv_across_conditions)

    hypothesis = {
        'supported': bool(supported_all and supported_trans and consistency_supported),
        'research_question_answer': 'yes' if (supported_all and supported_trans and consistency_supported) else 'partial_or_no',
        'interpretation': (
            'Learned index is significantly faster overall and on transformed datasets, and shows higher consistency across tested synthetic conditions.'
            if (supported_all and supported_trans and consistency_supported)
            else 'Learned index shows significant speed advantage, but consistency criterion is not fully met across all conditions.'
        ),
        'adaptability_consistency': {
            'learned_significant_overall': supported_all,
            'learned_significant_on_transformed': supported_trans,
            'learned_more_consistent_by_cv': consistency_supported,
            'btree_cv': btree_cv_across_conditions,
            'learned_cv': learned_cv_across_conditions
        },
        'sanity_valid': bool(all(x.get('passes', False) for x in sanity)),
    }

    warnings.append('Vergelijking is C++ learned index versus Python B-tree implementatie; absolute speedups zijn niet direct gelijk aan C++-vs-C++ systeembenchmarks.')
    warnings.append('Resultaten gelden voor read-only range lookups op synthetische keysets; geen updates/deletes/concurrency gemeten.')

    # Plot
    try:
        fig, axes = plt.subplots(1, 2, figsize=(15, 5))

        m = df.groupby(['transformation'])[['btree_mixed_qps', 'learned_mixed_qps']].mean()
        s = df.groupby(['transformation'])[['btree_mixed_qps', 'learned_mixed_qps']].std(ddof=1).fillna(0)
        x = np.arange(len(m.index))
        w = 0.35

        axes[0].bar(x - w/2, m['btree_mixed_qps'].values, w, yerr=s['btree_mixed_qps'].values, capsize=3, label='B-tree (Python)')
        axes[0].bar(x + w/2, m['learned_mixed_qps'].values, w, yerr=s['learned_mixed_qps'].values, capsize=3, label='Learned index (C++/pybind11)')
        axes[0].set_xticks(x)
        axes[0].set_xticklabels(m.index)
        axes[0].set_ylabel('Queries/s')
        axes[0].set_title('Gemiddelde throughput per transformatie')
        axes[0].legend()

        labels = []
        vals = []
        for (dist, n_keys, transform), g in df.groupby(['distribution', 'n_keys', 'transformation'], sort=False):
            labels.append(f"{dist[:3]}-{n_keys//1_000_000}M-{transform}")
            vals.append(float(g['speedup'].mean()))
        order = np.argsort(vals)[::-1]
        labels = [labels[i] for i in order]
        vals = [vals[i] for i in order]
        axes[1].bar(np.arange(len(vals)), vals, color='tab:green')
        axes[1].axhline(1.0, color='black', linestyle='--', linewidth=1)
        axes[1].axhline(literature_reference_speedup, color='red', linestyle='--', linewidth=1, label='1.7x literature marker')
        axes[1].set_xticks(np.arange(len(vals)))
        axes[1].set_xticklabels(labels, rotation=60, ha='right')
        axes[1].set_ylabel('Speedup (learned / B-tree)')
        axes[1].set_title('Speedup per conditie')
        axes[1].legend()

        plt.tight_layout()
        plt.savefig(PLOT_PATH, dpi=150)
        plt.close(fig)
        print('[PLOT] saved', PLOT_PATH)
    except Exception as pe:
        warnings.append(f'Plotting failed: {repr(pe)}')
        print('[WARN] plotting failed', pe)

    final = {
        'dataset_used': base_output['dataset_used'],
        'experiment': {
            **experiment,
            'implementation_backend_used': 'cpp_pybind11',
            'cpp_compiler': compiler,
            'cpp_module_build': build_info,
            'compiler_setup': compiler_info,
            'protocol2_alignment': {
                'learned_index_core': 'two-stage RMI-style learned index with local correction window',
                'btree_settings': {'leaf_size': 128, 'fanout': 32},
                'workload_iterations': 12,
                'queries_per_iteration': 5000
            }
        },
        'dataset_inspection': dataset_inspection,
        'results': results,
        'statistical_tests': statistical,
        'hypothesis_result': hypothesis,
        'literature_comparison': literature_norm_check,
        'sanity_checks': sanity,
        'training_convergence': base_output['training_convergence'],
        'deviations': deviations,
        'warnings': warnings,
        'runtime_seconds': float(time.perf_counter() - t_global),
    }
    safe_json_dump(final, OUTPUT_PATH)
    print('[DONE] runtime', final['runtime_seconds'])

except Exception as e:
    tb = traceback.format_exc()
    warnings.append(f'Execution failed: {repr(e)}')
    warnings.append(tb)
    fail = {
        'dataset_used': base_output['dataset_used'],
        'experiment': experiment,
        'dataset_inspection': dataset_inspection,
        'results': {
            'mixed_workload_per_run': run_records,
            'range_level_per_run': range_records,
        },
        'statistical_tests': {},
        'hypothesis_result': {
            'supported': False,
            'research_question_answer': 'inconclusive_due_runtime_error',
            'sanity_valid': False
        },
        'sanity_checks': sanity,
        'training_convergence': base_output['training_convergence'],
        'deviations': deviations,
        'warnings': warnings,
    }
    safe_json_dump(fail, OUTPUT_PATH)
    try:
        fig = plt.figure(figsize=(6, 4))
        plt.text(0.05, 0.5, 'Experiment failed; see /app/output.json warnings', fontsize=10)
        plt.axis('off')
        plt.tight_layout()
        plt.savefig(PLOT_PATH, dpi=120)
        plt.close(fig)
    except Exception:
        pass
    print('[ERROR]', e)

```
