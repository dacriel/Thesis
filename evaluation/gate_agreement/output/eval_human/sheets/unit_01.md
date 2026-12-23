# Eenheid 01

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

**Hypothese:** The performance gain of learned index structures over B-trees could be further increased by implementing the index in a native language (C++/Rust), achieving closer to the 9.8x speedup under the same synthetic key distributions.

**Onderzoeksvraag:** Does implementing learned index structures in a native language like C++ or Rust lead to a performance gain, potentially achieving closer to the 9.8x speedup over B-trees under synthetic key distributions?

**Uitvoering geslaagd:** True (pogingen: 1)

## Specificatie: stappen

1. 1. Generate synthetic datasets: Use numpy to create synthetic key distributions (uniform, normal, exponential) with sizes 1M and 10M keys.
2. 2. Implement learned index structure in C++: Develop a C++ implementation of the learned index structure using the same architecture as in experiment 1 (learned empirical-CDF table + local binary search) while interfacing with Python using pybind11.
3. 3. Implement B-trees in Python for comparison: Ensure implementation matches settings from experiment 1 (leaf_size=128, fanout=32).
4. 4. Configure experimental setup: Use identical range query workloads as experiment 1, with range sizes from 1 to 10,000, ensuring the task complexity remains constant for comparison.
5. 5. Integrate the C++ based learned index structure with the benchmarking setup: Ensure seamless operation within the Python environment for consistent testing alongside the B-tree implementation.
6. 6. Benchmark setup: For each index structure and dataset combination, perform range lookup operations, measuring throughput in queries per second over 12 iterations per condition, each handling 5000 queries.
7. 7. Data analysis: Compute and compare the average throughput and standard deviation across conditions, focusing on differences in performance relative to the B-tree baseline.
8. 8. Perform statistical analysis: Use a paired t-test to determine if the learned index structure implemented in C++ shows a statistically significant improvement in throughput over the B-tree, aiming to confirm if the 9.8x speedup is approached.
9. 9. Validate experiment integrity: Ensure both index structures exhibit correct behavior according to literature benchmarks and standard expectations for the respective algorithms.

**Verwachte output:** Published results detailing any increased performance of learned index structures implemented in C++ relative to B-trees, with statistical confidence regarding the significance of throughput improvements.

**Dataset (motivatie):** Synthetic datasets are sufficient to test this hypothesis because we are interested in the performance characteristics under controlled key distributions, which synthetic data can accurately provide.

## Output (output.json, lange lijsten ingekort)

```json
{"dataset_used": "synthetisch: numpy-gegenereerde sleutelverdelingen (uniform, normal, exponential)", "experiment": {"distributions": ["uniform", "normal", "exponential"], "dataset_sizes": [1000000, 10000000], "range_sizes": [1, 10, 100, "... (2 van 5 items weggelaten; mean=2222.2, min=1, max=10000)"], "iterations_per_condition": 12, "queries_per_iteration_total": 5000, "queries_per_range_per_iteration": 1000, "btree": {"leaf_size": 128, "fanout": 32}, "learned_index": {"type": "C++ learned empirical-CDF table + local binary search", "n_bins": 65536}, "benchmark_interface": "symmetric per-query loops for both learned index and B-tree", "paired_test_alpha": 0.05, "protocol_reference_experiment": 1, "implementation_backend_used": "cpp_pybind11", "cpp_compiler": "/usr/bin/g++", "cpp_module_build": {"compile_seconds": 5.7516, "compile_cmd": "/usr/bin/g++ -O3 -Wall -shared -std=c++17 -fPIC /tmp/tmpm4ygyff2/learned_index_cpp.cpp -o /tmp/tmpm4ygyff2/learned_index_cpp.cpython-311-x86_64-linux-gnu.so -I/usr/local/lib/python3.11/site-packages/pybind11/include -I/usr/local/lib/python3.11/site-packages/pybind11/include -I/usr/local/include/python3.11", "stderr_tail": ""}, "compiler_setup": {"initial_compiler": null, "installed": true, "commands": [{"cmd": "apt-get update", "returncode": 0, "seconds": 2.9889, "stderr_tail": ""}, {"cmd": "apt-get install -y g++", "returncode": 0, "seconds": 11.1104, "stderr_tail": "40 /usr/local/lib/site_perl) at /usr/share/perl5/Debconf/FrontEnd/Readline.pm line 8, <STDIN> line 43.)\ndebconf: falling back to frontend: Teletype\ndebconf: unable to initialize frontend: Teletype\ndebconf: (This frontend requires a controlling tty.)\ndebconf: falling back to frontend: Noninteractive\n"}], "final_compiler": "/usr/bin/g++"}}, "dataset_inspection": [{"distribution": "uniform", "n_keys": 1000000, "generation_seconds": 0.0291, "min_key": 0, "max_key": 1000000999998, "mean_key": 499897458512.7647, "std_key": 288442468518.5764, "q01": 10110890995.96, "q50": 500124555199.5, "q99": 989923484103.86, "sample_unique_ratio_200k": 1.0}, {"distribution": "uniform", "n_keys": 10000000, "generation_seconds": 0.4444, "min_key": 0, "max_key": 1000009999998, "mean_key": 499922489782.4877, "std_key": 288696200381.1611, "q01": 9988122807.05, "q50": 500021351365.5, "q99": 990017639873.96, "sample_unique_ratio_200k": 1.0}, {"distribution": "normal", "n_keys": 1000000, "generation_seconds": 0.0698, "min_key": 0, "max_key": 1000000999998, "mean_key": 404993759806.1229, "std_key": 121374287724.7021, "q01": 122626202251.6, "q50": 404917109752.5, "q99": 687516646043.49, "sample_unique_ratio_200k": 1.0}, "... (3 van 6 items weggelaten)"], "results": {"mixed_workload_per_run": [{"distribution": "uniform", "n_keys": 1000000, "run": 1, "queries_total": 5000, "btree_mixed_qps": 35471.0086, "learned_mixed_qps": 1490060.2548, "speedup": 42.0078, "btree_total_seconds": 0.141, "learned_total_seconds": 0.0034, "btree_build_seconds": 0.0053, "learned_build_seconds": 0.0031, "checksums_equal": true, "interface_symmetry": "per-query for both"}, {"distribution": "uniform", "n_keys": 1000000, "run": 2, "queries_total": 5000, "btree_mixed_qps": 35779.7184, "learned_mixed_qps": 1474377.8199, "speedup": 41.2071, "btree_total_seconds": 0.1397, "learned_total_seconds": 0.0034, "btree_build_seconds": 0.0053, "learned_build_seconds": 0.0031, "checksums_equal": true, "interface_symmetry": "per-query for both"}, {"distribution": "uniform", "n_keys": 1000000, "run": 3, "queries_total": 5000, "btree_mixed_qps": 35923.6111, "learned_mixed_qps": 1481173.8361, "speedup": 41.2312, "btree_total_seconds": 0.1392, "learned_total_seconds": 0.0034, "btree_build_seconds": 0.0053, "learned_build_seconds": 0.0031, "checksums_equal": true, "interface_symmetry": "per-query for both"}, "... (69 van 72 items weggelaten)"], "range_level_per_run": [{"distribution": "uniform", "n_keys": 1000000, "run": 1, "range_size": 1, "queries": 1000, "btree_qps": 224520.514, "learned_qps": 1449134.6491, "speedup": 6.4544, "btree_seconds": 0.0045, "learned_seconds": 0.0007}, {"distribution": "uniform", "n_keys": 1000000, "run": 1, "range_size": 10, "queries": 1000, "btree_qps": 245934.1551, "learned_qps": 1564142.3494, "speedup": 6.36, "btree_seconds": 0.0041, "learned_seconds": 0.0006}, {"distribution": "uniform", "n_keys": 1000000, "run": 1, "range_size": 100, "queries": 1000, "btree_qps": 194830.6746, "learned_qps": 1543533.8275, "speedup": 7.9224, "btree_seconds": 0.0051, "learned_seconds": 0.0006}, "... (357 van 360 items weggelaten)"], "condition_summaries": [{"distribution": "uniform", "n_keys": 1000000, "btree_mixed_qps": {"mean": 35585.667, "std": 543.7029, "min": 34629.8584, "max": 36074.4473, "n": 12}, "learned_mixed_qps": {"mean": 1483904.4131, "std": 24500.2542, "min": 1433580.7696, "max": 1522361.5115, "n": 12}, "speedup": {"mean": 41.707, "std": 0.8686, "min": 40.2568, "max": 43.436, "n": 12}, "paired_test_learned_gt_btree": {"n": 12, "mean_diff": 1448318.7461, "std_diff": 24420.7344, "t_stat": 205.4452, "p_value": 0.0, "alternative": "greater", "holm_adjusted_p_value": 0.0, "reject_alpha_0_05_after_holm": true}, "paired_test_learned_gt_9_8x_btree": {"n": 12, "mean_diff": 1135164.8765, "std_diff": 24241.1277, "t_stat": 162.2171, "p_value": 0.0, "alternative": "greater", "holm_adjusted_p_value": 0.0, "reject_alpha_0_05_after_holm": true}}, {"distribution": "uniform", "n_keys": 10000000, "btree_mixed_qps": {"mean": 32000.3766, "std": 1329.7391, "min": 29711.1431, "max": 33196.2236, "n": 12}, "learned_mixed_qps": {"mean": 1052229.7569, "std": 52532.1419, "min": 971606.7364, "max": 1125771.1535, "n": 12}, "speedup": {"mean": 32.8789, "std": 0.777, "min": 31.7644, "max": 34.2306, "n": 12}, "paired_test_learned_gt_btree": {"n": 12, "mean_diff": 1020229.3803, "std_diff": 51367.9077, "t_stat": 68.8013, "p_value": 0.0, "alternative": "greater", "holm_adjusted_p_value": 0.0, "reject_alpha_0_05_after_holm": true}, "paired_test_learned_gt_9_8x_btree": {"n": 12, "mean_diff": 738626.0666, "std_diff": 41553.2053, "t_stat": 61.5759, "p_value": 0.0, "alternative": "greater", "holm_adjusted_p_value": 0.0, "reject_alpha_0_05_after_holm": true}}, {"distribution": "normal", "n_keys": 1000000, "btree_mixed_qps": {"mean": 34654.3667, "std": 1910.8734, "min": 30595.6529, "max": 36327.2803, "n": 12}, "learned_mixed_qps": {"mean": 1504654.8391, "std": 70324.1291, "min": 1341300.2995, "max": 1614283.1777, "n": 12}, "speedup": {"mean": 43.4901, "std": 2.2754, "min": 40.5863, "max": 49.6077, "n": 12}, "paired_test_learned_gt_btree": {"n": 12, "mean_diff": 1470000.4724, "std_diff": 69287.099, "t_stat": 73.4946, "p_value": 0.0, "alternative": "greater", "holm_adjusted_p_value": 0.0, "reject_alpha_0_05_after_holm": true}, "paired_test_learned_gt_9_8x_btree": {"n": 12, "mean_diff": 1165042.0454, "std_diff": 61980.0682, "t_stat": 65.1149, "p_value": 0.0, "alternative": "greater", "holm_adjusted_p_value": 0.0, "reject_alpha_0_05_after_holm": true}}, "... (3 van 6 items weggelaten)"], "overall_summary": {"btree_mixed_qps": {"mean": 33072.5709, "std": 2480.8202, "min": 24464.1494, "max": 36327.2803, "n": 72}, "learned_mixed_qps": {"mean": 1213442.0701, "std": 275042.0008, "min": 608233.955, "max": 1614283.1777, "n": 72}, "speedup": {"mean": 36.3763, "std": 6.3917, "min": 23.1851, "max": 49.6077, "n": 72}}, "per_range_summary": [{"distribution": "uniform", "n_keys": 1000000, "range_size": 1, "btree_qps": {"mean": 243105.6052, "std": 6573.0187, "min": 224520.514, "max": 249270.0749, "n": 12}, "learned_qps": {"mean": 1460905.0608, "std": 45521.9835, "min": 1368951.6293, "max": 1509791.7535, "n": 12}, "speedup": {"mean": 6.0124, "std": 0.2188, "min": 5.6068, "max": 6.4544, "n": 12}}, {"distribution": "uniform", "n_keys": 1000000, "range_size": 10, "btree_qps": {"mean": 252944.8514, "std": 5573.5857, "min": 245934.1551, "max": 263513.7076, "n": 12}, "learned_qps": {"mean": 1598715.1154, "std": 52139.9905, "min": 1526391.3064, "max": 1682850.0751, "n": 12}, "speedup": {"mean": 6.3204, "std": 0.1516, "min": 6.0859, "max": 6.5151, "n": 12}}, {"distribution": "uniform", "n_keys": 1000000, "range_size": 100, "btree_qps": {"mean": 194855.146, "std": 3130.9854, "min": 189164.9352, "max": 200522.6824, "n": 12}, "learned_qps": {"mean": 1505985.9992, "std": 53583.4096, "min": 1397356.4806, "max": 1574607.2537, "n": 12}, "speedup": {"mean": 7.7288, "std": 0.2484, "min": 7.2715, "max": 8.134, "n": 12}}, "... (27 van 30 items weggelaten)"]}, "statistical_tests": {"overall_learned_gt_btree": {"n": 72, "mean_diff": 1180369.4992, "std_diff": 273009.0757, "t_stat": 36.6866, "p_value": 0.0, "alternative": "greater"}, "overall_learned_gt_9_8x_btree": {"n": 72, "mean_diff": 889330.8751, "std_diff": 255460.8097, "t_stat": 29.5396, "p_value": 0.0, "alternative": "greater"}, "condition_level_multiple_correction": "Holm correction applied separately for H1: learned>btree and H1: learned>9.8*btree"}, "hypothesis_result": {"supported": true, "approaches_9_8x_supported": true, "research_question_answer": "yes", "interpretation": "C++ learned index significantly outperforms Python B-tree baseline and statistically exceeds 9.8x overall.", "sanity_valid": true}, "sanity_checks": [{"name": "exactness_uniform_1000000", "passes": true, "details": "Sampled queries agree with NumPy ground truth for both index structures."}, {"name": "exactness_uniform_10000000", "passes": true, "details": "Sampled queries agree with NumPy ground truth for both index structures."}, {"name": "exactness_normal_1000000", "passes": true, "details": "Sampled queries agree with NumPy ground truth for both index structures."}, "... (8 van 11 items weggelaten)"], "literature_comparison": {"reference_speedup": 9.8, "reference_source": "Protocol reference experiment target", "overall_mean_speedup": 36.3763, "overall_paired_test_learned_gt_9_8x": {"n": 72, "mean_diff": 889330.8751, "std_diff": 255460.8097, "t_stat": 29.5396, "p_value": 0.0, "alternative": "greater"}, "condition_mean_speedups": [{"distribution": "uniform", "n_keys": 1000000, "mean_speedup": 41.707, "meets_9_8x": true}, {"distribution": "uniform", "n_keys": 10000000, "mean_speedup": 32.8789, "meets_9_8x": true}, {"distribution": "normal", "n_keys": 1000000, "mean_speedup": 43.4901, "meets_9_8x": true}, "... (3 van 6 items weggelaten)"]}, "training_convergence": {"not_applicable": true, "reason": "Geen epoch-gebaseerde modeltraining in dit indexbenchmarkexperiment."}, "deviations": [], "warnings": ["Benchmark vergelijkt C++ learned index met Python B-tree implementatie; conclusies zijn niet gelijk aan vergelijking met een native C++/Rust B-tree.", "Alleen synthetische key-distributies (uniform/normal/exponential), read-only range lookups; geen updates/concurrency."], "runtime_seconds": 35.4116}
```

## Stdout (laatste 3000 tekens)

```
: B=31,731 qps, L=983,983 qps, speedup=31.01x, checksums=True, elapsed=0.163s
    run 09/12: B=26,780 qps, L=898,061 qps, speedup=33.53x, checksums=True, elapsed=0.193s
    run 10/12: B=24,464 qps, L=653,511 qps, speedup=26.71x, checksums=True, elapsed=0.214s
    run 11/12: B=26,234 qps, L=608,234 qps, speedup=23.19x, checksums=True, elapsed=0.200s
    run 12/12: B=32,177 qps, L=750,443 qps, speedup=23.32x, checksums=True, elapsed=0.163s

[CONDITION] dist=exponential, n=1000000
  generated in 0.037s
  build times: B-tree=0.0044s, learned_cpp=0.0034s
  exactness check: True
    run 01/12: B=34,574 qps, L=1,485,757 qps, speedup=42.97x, checksums=True, elapsed=0.148s
    run 02/12: B=35,165 qps, L=1,453,335 qps, speedup=41.33x, checksums=True, elapsed=0.146s
    run 03/12: B=35,267 qps, L=1,443,999 qps, speedup=40.94x, checksums=True, elapsed=0.146s
    run 04/12: B=35,376 qps, L=1,440,693 qps, speedup=40.73x, checksums=True, elapsed=0.145s
    run 05/12: B=35,512 qps, L=1,470,257 qps, speedup=41.40x, checksums=True, elapsed=0.145s
    run 06/12: B=35,250 qps, L=1,456,055 qps, speedup=41.31x, checksums=True, elapsed=0.146s
    run 07/12: B=33,425 qps, L=1,441,245 qps, speedup=43.12x, checksums=True, elapsed=0.154s
    run 08/12: B=31,183 qps, L=1,261,514 qps, speedup=40.46x, checksums=True, elapsed=0.165s
    run 09/12: B=31,118 qps, L=1,326,090 qps, speedup=42.62x, checksums=True, elapsed=0.165s
    run 10/12: B=34,287 qps, L=1,432,837 qps, speedup=41.79x, checksums=True, elapsed=0.150s
    run 11/12: B=34,522 qps, L=1,400,548 qps, speedup=40.57x, checksums=True, elapsed=0.149s
    run 12/12: B=33,467 qps, L=1,404,400 qps, speedup=41.96x, checksums=True, elapsed=0.154s

[CONDITION] dist=exponential, n=10000000
  generated in 0.476s
  build times: B-tree=0.0497s, learned_cpp=0.0608s
  exactness check: True
    run 01/12: B=32,334 qps, L=962,901 qps, speedup=29.78x, checksums=True, elapsed=0.160s
    run 02/12: B=32,825 qps, L=947,588 qps, speedup=28.87x, checksums=True, elapsed=0.158s
    run 03/12: B=32,771 qps, L=962,267 qps, speedup=29.36x, checksums=True, elapsed=0.158s
    run 04/12: B=31,875 qps, L=932,607 qps, speedup=29.26x, checksums=True, elapsed=0.163s
    run 05/12: B=31,728 qps, L=905,851 qps, speedup=28.55x, checksums=True, elapsed=0.164s
    run 06/12: B=32,206 qps, L=833,701 qps, speedup=25.89x, checksums=True, elapsed=0.162s
    run 07/12: B=32,756 qps, L=918,589 qps, speedup=28.04x, checksums=True, elapsed=0.159s
    run 08/12: B=30,064 qps, L=847,509 qps, speedup=28.19x, checksums=True, elapsed=0.173s
    run 09/12: B=29,559 qps, L=847,520 qps, speedup=28.67x, checksums=True, elapsed=0.176s
    run 10/12: B=30,884 qps, L=811,924 qps, speedup=26.29x, checksums=True, elapsed=0.169s
    run 11/12: B=31,487 qps, L=867,224 qps, speedup=27.54x, checksums=True, elapsed=0.165s
    run 12/12: B=32,953 qps, L=973,095 qps, speedup=29.53x, checksums=True, elapsed=0.157s

[ANALYSIS]
[PLOT] saved /app/plot.png
[DONE] runtime 35.411592935000044

```

## Code

```python
import json, os, time, traceback, bisect, shutil, subprocess, sysconfig, tempfile, importlib.util, gc
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib.pyplot as plt
from sklearn.utils import check_random_state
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

def paired_t_greater(a, b, multiplier=1.0):
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    d = a - multiplier * b
    n = len(d)
    mean_d = float(np.mean(d)) if n else None
    if n < 2:
        return {'n': int(n), 'mean_diff': mean_d, 'std_diff': None, 't_stat': None, 'p_value': None, 'alternative': 'greater'}
    std_d = float(np.std(d, ddof=1))
    if std_d == 0.0:
        t_stat = float('inf') if mean_d > 0 else (float('-inf') if mean_d < 0 else 0.0)
        p = 0.0 if mean_d > 0 else 1.0
    else:
        t_stat = mean_d / (std_d / np.sqrt(n))
        p = float(1.0 - stats.t.cdf(t_stat, df=n - 1))
    return {
        'n': int(n), 'mean_diff': mean_d, 'std_diff': std_d,
        't_stat': float(t_stat), 'p_value': float(p), 'alternative': 'greater'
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
#include <stdexcept>
#include <cstdint>
namespace py = pybind11;

class LearnedCDFIndexCpp {
public:
    LearnedCDFIndexCpp(py::array_t<long long, py::array::c_style | py::array::forcecast> keys_in,
                       long long n_bins)
        : n_bins_(n_bins) {
        auto buf = keys_in.request();
        if (buf.ndim != 1) throw std::runtime_error("keys must be 1D");
        n_ = static_cast<long long>(buf.shape[0]);
        if (n_ <= 0) throw std::runtime_error("keys cannot be empty");

        long long* ptr = static_cast<long long*>(buf.ptr);
        keys_.assign(ptr, ptr + n_);

        min_k_ = keys_.front();
        max_k_ = keys_.back();
        span_ = std::max<long long>(1, max_k_ - min_k_ + 1);

        std::vector<long long> counts(n_bins_, 0);
        for (long long i = 0; i < n_; ++i) {
            long long b = ((keys_[i] - min_k_) * n_bins_) / span_;
            if (b < 0) b = 0;
            if (b >= n_bins_) b = n_bins_ - 1;
            counts[b]++;
        }

        offsets_.resize(n_bins_ + 1);
        offsets_[0] = 0;
        for (long long i = 0; i < n_bins_; ++i) {
            offsets_[i + 1] = offsets_[i] + counts[i];
        }
    }

    long long range_count(long long low, long long high) const {
        long long l = lower_bound_global(low);
        long long r = upper_bound_global(high);
        long long c = r - l;
        return c > 0 ? c : 0;
    }

private:
    inline long long clamp_bin(long long key) const {
        long long b = ((key - min_k_) * n_bins_) / span_;
        if (b < 0) return 0;
        if (b >= n_bins_) return n_bins_ - 1;
        return b;
    }

    inline long long lower_bound_global(long long key) const {
        long long b = clamp_bin(key);
        long long lo = offsets_[b];
        long long hi = offsets_[b + 1];
        auto it = std::lower_bound(keys_.begin() + lo, keys_.begin() + hi, key);
        return static_cast<long long>(it - keys_.begin());
    }

    inline long long upper_bound_global(long long key) const {
        long long b = clamp_bin(key);
        long long lo = offsets_[b];
        long long hi = offsets_[b + 1];
        auto it = std::upper_bound(keys_.begin() + lo, keys_.begin() + hi, key);
        return static_cast<long long>(it - keys_.begin());
    }

    std::vector<long long> keys_;
    std::vector<long long> offsets_;
    long long n_ = 0;
    long long n_bins_ = 65536;
    long long min_k_ = 0;
    long long max_k_ = 0;
    long long span_ = 1;
};

PYBIND11_MODULE(learned_index_cpp, m) {
    py::class_<LearnedCDFIndexCpp>(m, "LearnedCDFIndexCpp")
        .def(py::init<py::array_t<long long, py::array::c_style | py::array::forcecast>, long long>(),
             py::arg("keys"), py::arg("n_bins") = 65536)
        .def("range_count", &LearnedCDFIndexCpp::range_count);
}
'''

    with tempfile.TemporaryDirectory() as td:
        cpp_path = os.path.join(td, 'learned_index_cpp.cpp')
        with open(cpp_path, 'w') as f:
            f.write(cpp_code)

        so_path = os.path.join(td, 'learned_index_cpp' + sysconfig.get_config_var('EXT_SUFFIX'))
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

        spec = importlib.util.spec_from_file_location('learned_index_cpp', so_path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)

    return mod, {
        'compile_seconds': float(dt),
        'compile_cmd': ' '.join(cmd),
        'stderr_tail': (res.stderr[-300:] if res.stderr else '')
    }

class BTreeNode:
    __slots__ = ('leaf', 'keys', 'children', 'next_leaf', 'max_key')
    def __init__(self, leaf):
        self.leaf = leaf
        self.keys = None
        self.children = None
        self.next_leaf = None
        self.max_key = None

class BTreeIndex:
    def __init__(self, sorted_keys, leaf_size=128, fanout=32):
        self.leaf_size = int(leaf_size)
        self.fanout = int(fanout)
        self.root = self._build(sorted_keys)

    def _build(self, keys):
        leaves = []
        for i in range(0, len(keys), self.leaf_size):
            node = BTreeNode(True)
            arr = keys[i:i + self.leaf_size]
            node.keys = arr
            node.max_key = int(arr[-1])
            if leaves:
                leaves[-1].next_leaf = node
            leaves.append(node)

        level = leaves
        while len(level) > 1:
            nxt = []
            for i in range(0, len(level), self.fanout):
                grp = level[i:i + self.fanout]
                p = BTreeNode(False)
                p.children = grp
                p.keys = [c.max_key for c in grp[:-1]]
                p.max_key = grp[-1].max_key
                nxt.append(p)
            level = nxt
        return level[0]

    def _lower_bound(self, key):
        node = self.root
        while not node.leaf:
            idx = bisect.bisect_left(node.keys, key)
            node = node.children[idx]
        pos = int(np.searchsorted(node.keys, key, side='left'))
        return node, pos

    def range_count(self, low, high):
        node, pos = self._lower_bound(low)
        cnt = 0
        while node is not None:
            arr = node.keys
            if pos >= len(arr):
                node = node.next_leaf
                pos = 0
                continue
            if arr[pos] > high:
                break
            hi = int(np.searchsorted(arr, high, side='right'))
            cnt += hi - pos
            if hi < len(arr):
                break
            node = node.next_leaf
            pos = 0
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
    x = np.sort(x)
    norm = (x - x[0]) / (x[-1] - x[0] + 1e-12)
    keys = (norm * 1_000_000_000_000).astype(np.int64)
    keys = np.maximum.accumulate(keys + np.arange(n, dtype=np.int64))
    return keys

def make_query_groups(keys, range_sizes, total_queries, seed):
    assert total_queries % len(range_sizes) == 0
    per_range = total_queries // len(range_sizes)
    rng = check_random_state(seed)
    out = {}
    n = len(keys)
    for r in range_sizes:
        starts = rng.randint(0, n - r - 1, size=per_range, dtype=np.int64)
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
    'range_sizes': [1, 10, 100, 1000, 10000],
    'iterations_per_condition': 12,
    'queries_per_iteration_total': 5000,
    'queries_per_range_per_iteration': 1000,
    'btree': {'leaf_size': 128, 'fanout': 32},
    'learned_index': {'type': 'C++ learned empirical-CDF table + local binary search', 'n_bins': 65536},
    'benchmark_interface': 'symmetric per-query loops for both learned index and B-tree',
    'paired_test_alpha': 0.05,
    'protocol_reference_experiment': 1,
}

base_output = {
    'dataset_used': 'synthetisch: numpy-gegenereerde sleutelverdelingen (uniform, normal, exponential)',
    'experiment': experiment,
    'dataset_inspection': dataset_inspection,
    'results': {},
    'statistical_tests': {},
    'hypothesis_result': {},
    'sanity_checks': sanity,
    'training_convergence': {'not_applicable': True, 'reason': 'Geen epoch-gebaseerde modeltraining in dit indexbenchmarkexperiment.'},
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
    LearnedImpl = cpp_mod.LearnedCDFIndexCpp
    print('[SETUP] C++ backend ready:', compiler)

    # Warm-up for fairer timing stability
    print('[WARMUP] Starting warm-up...')
    wk = generate_synthetic_keys('uniform', 200_000, 7)
    widx = LearnedImpl(wk, 65536)
    wq = make_query_groups(wk, [1, 10, 100, 1000, 10000], 5000, 77)
    wsum = 0
    for r, (l, h) in wq.items():
        for i in range(len(l)):
            wsum += widx.range_count(int(l[i]), int(h[i]))
    print('[WARMUP] done, checksum=', int(wsum))
    del wk, widx, wq
    gc.collect()

    for dist in experiment['distributions']:
        for n_keys in experiment['dataset_sizes']:
            print(f"\n[CONDITION] dist={dist}, n={n_keys}")
            t0 = time.perf_counter()
            keys = generate_synthetic_keys(dist, n_keys, 123)
            gen_s = time.perf_counter() - t0
            dataset_inspection.append({
                'distribution': dist,
                'n_keys': int(n_keys),
                'generation_seconds': float(gen_s),
                'min_key': int(keys[0]),
                'max_key': int(keys[-1]),
                'mean_key': float(np.mean(keys)),
                'std_key': float(np.std(keys)),
                'q01': float(np.quantile(keys, 0.01)),
                'q50': float(np.quantile(keys, 0.5)),
                'q99': float(np.quantile(keys, 0.99)),
                'sample_unique_ratio_200k': float(len(np.unique(keys[:min(len(keys), 200000)])) / min(len(keys), 200000)),
            })
            print(f"  generated in {gen_s:.3f}s")

            t0 = time.perf_counter()
            btree = BTreeIndex(keys, leaf_size=128, fanout=32)
            bt_build = time.perf_counter() - t0
            t0 = time.perf_counter()
            learned = LearnedImpl(keys, 65536)
            li_build = time.perf_counter() - t0
            print(f"  build times: B-tree={bt_build:.4f}s, learned_cpp={li_build:.4f}s")

            # Exactness sanity against NumPy ground truth
            sample_q = make_query_groups(keys, experiment['range_sizes'], 5000, 999)
            exact_ok = True
            for r, (lows, highs) in sample_q.items():
                for i in range(100):
                    lo = int(lows[i]); hi = int(highs[i])
                    gt = int(np.searchsorted(keys, hi, side='right') - np.searchsorted(keys, lo, side='left'))
                    if btree.range_count(lo, hi) != gt or learned.range_count(lo, hi) != gt:
                        exact_ok = False
                        break
                if not exact_ok:
                    break
            sanity.append({
                'name': f'exactness_{dist}_{n_keys}',
                'passes': bool(exact_ok),
                'details': 'Sampled queries agree with NumPy ground truth for both index structures.'
            })
            print('  exactness check:', exact_ok)

            for run in range(experiment['iterations_per_condition']):
                rt0 = time.perf_counter()
                seed = 100000 * run + (11 if dist == 'uniform' else 29 if dist == 'normal' else 47) + (0 if n_keys == 1_000_000 else 1)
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
                    'interface_symmetry': 'per-query for both',
                })
                print(f"    run {run+1:02d}/12: B={bmix:,.0f} qps, L={lmix:,.0f} qps, speedup={sp:.2f}x, checksums={bsum==lsum}, elapsed={time.perf_counter()-rt0:.3f}s")
                write_progress()

            del keys, btree, learned
            gc.collect()

    print('\n[ANALYSIS]')
    df = pd.DataFrame(run_records)
    rdf = pd.DataFrame(range_records)

    cond_summ = []
    pvals_gt1 = []
    pvals_gt98 = []
    for (dist, n_keys), g in df.groupby(['distribution', 'n_keys'], sort=False):
        t1 = paired_t_greater(g['learned_mixed_qps'], g['btree_mixed_qps'], 1.0)
        t98 = paired_t_greater(g['learned_mixed_qps'], g['btree_mixed_qps'], 9.8)
        pvals_gt1.append(t1['p_value'])
        pvals_gt98.append(t98['p_value'])
        cond_summ.append({
            'distribution': dist,
            'n_keys': int(n_keys),
            'btree_mixed_qps': summarize(g['btree_mixed_qps']),
            'learned_mixed_qps': summarize(g['learned_mixed_qps']),
            'speedup': summarize(g['speedup']),
            'paired_test_learned_gt_btree': t1,
            'paired_test_learned_gt_9_8x_btree': t98,
        })

    adj1 = holm_correction(pvals_gt1)
    adj98 = holm_correction(pvals_gt98)
    for i in range(len(cond_summ)):
        cond_summ[i]['paired_test_learned_gt_btree']['holm_adjusted_p_value'] = float(adj1[i])
        cond_summ[i]['paired_test_learned_gt_btree']['reject_alpha_0_05_after_holm'] = bool(adj1[i] < 0.05)
        cond_summ[i]['paired_test_learned_gt_9_8x_btree']['holm_adjusted_p_value'] = float(adj98[i])
        cond_summ[i]['paired_test_learned_gt_9_8x_btree']['reject_alpha_0_05_after_holm'] = bool(adj98[i] < 0.05)

    overall1 = paired_t_greater(df['learned_mixed_qps'], df['btree_mixed_qps'], 1.0)
    overall98 = paired_t_greater(df['learned_mixed_qps'], df['btree_mixed_qps'], 9.8)

    per_range = []
    for (dist, n_keys, r), g in rdf.groupby(['distribution', 'n_keys', 'range_size'], sort=False):
        per_range.append({
            'distribution': dist,
            'n_keys': int(n_keys),
            'range_size': int(r),
            'btree_qps': summarize(g['btree_qps']),
            'learned_qps': summarize(g['learned_qps']),
            'speedup': summarize(g['speedup']),
        })

    checksum_ok = bool(df['checksums_equal'].all())
    sanity.append({
        'name': 'checksums_equal_all_runs',
        'passes': checksum_ok,
        'details': 'Per-run aggregate range counts match exactly between B-tree and learned index.'
    })

    mean_sp = float(df['speedup'].mean())
    sanity.append({
        'name': 'learned_faster_than_btree_mean',
        'passes': bool(mean_sp > 1.0),
        'details': {'overall_mean_speedup': mean_sp}
    })

    # Standard expected behavior: B-tree throughput should decline with larger ranges
    btree_range_means = rdf.groupby(['distribution', 'n_keys', 'range_size'])['btree_qps'].mean().reset_index()
    behavior = []
    for (dist, n), g in btree_range_means.groupby(['distribution', 'n_keys']):
        q1 = float(g[g['range_size'] == 1]['btree_qps'].iloc[0])
        qL = float(g[g['range_size'] == 10000]['btree_qps'].iloc[0])
        behavior.append({
            'distribution': dist,
            'n_keys': int(n),
            'qps_range1': q1,
            'qps_range10000': qL,
            'range1_gt_range10000': bool(q1 > qL)
        })
    sanity.append({
        'name': 'btree_expected_range_scaling',
        'passes': bool(all(x['range1_gt_range10000'] for x in behavior)),
        'details': behavior
    })

    # Explicit literature/protocol reference benchmark comparison (addressing step 9)
    cond_means = []
    for c in cond_summ:
        cond_means.append({
            'distribution': c['distribution'],
            'n_keys': c['n_keys'],
            'mean_speedup': c['speedup']['mean'],
            'meets_9_8x': bool(c['speedup']['mean'] >= 9.8)
        })
    sanity.append({
        'name': 'literature_reference_9_8x_speedup_check',
        'passes': bool(any(x['meets_9_8x'] for x in cond_means)),
        'details': {
            'reference_speedup': 9.8,
            'reference_context': 'Protocol target from prior learned-index benchmarks',
            'condition_mean_speedups': cond_means,
            'overall_mean_speedup': mean_sp
        }
    })

    sanity.append({
        'name': 'cpp_backend_available',
        'passes': True,
        'details': {'compiler': compiler, 'compile_info': build_info, 'toolchain_info': compiler_info}
    })

    results = {
        'mixed_workload_per_run': run_records,
        'range_level_per_run': range_records,
        'condition_summaries': cond_summ,
        'overall_summary': {
            'btree_mixed_qps': summarize(df['btree_mixed_qps']),
            'learned_mixed_qps': summarize(df['learned_mixed_qps']),
            'speedup': summarize(df['speedup']),
        },
        'per_range_summary': per_range,
    }

    statistical = {
        'overall_learned_gt_btree': overall1,
        'overall_learned_gt_9_8x_btree': overall98,
        'condition_level_multiple_correction': 'Holm correction applied separately for H1: learned>btree and H1: learned>9.8*btree',
    }

    primary_supported = overall1['p_value'] is not None and overall1['p_value'] < 0.05 and overall1['mean_diff'] > 0
    reaches_9_8 = overall98['p_value'] is not None and overall98['p_value'] < 0.05 and overall98['mean_diff'] > 0

    hypothesis = {
        'supported': bool(primary_supported),
        'approaches_9_8x_supported': bool(reaches_9_8),
        'research_question_answer': 'yes' if primary_supported else 'no',
        'interpretation': 'C++ learned index significantly outperforms Python B-tree baseline' + (' and statistically exceeds 9.8x overall.' if reaches_9_8 else ', but does not statistically exceed the 9.8x threshold overall.'),
        'sanity_valid': bool(all(x.get('passes', False) for x in sanity)),
    }

    warnings.append('Benchmark vergelijkt C++ learned index met Python B-tree implementatie; conclusies zijn niet gelijk aan vergelijking met een native C++/Rust B-tree.')
    warnings.append('Alleen synthetische key-distributies (uniform/normal/exponential), read-only range lookups; geen updates/concurrency.')

    # Plot
    try:
        fig, axes = plt.subplots(1, 2, figsize=(14, 5))
        cdf = df.copy()
        cdf['condition'] = cdf['distribution'] + '-' + (cdf['n_keys'] // 1_000_000).astype(str) + 'M'

        means = cdf.groupby('condition')[['btree_mixed_qps', 'learned_mixed_qps']].mean()
        errs = cdf.groupby('condition')[['btree_mixed_qps', 'learned_mixed_qps']].std(ddof=1).fillna(0)
        x = np.arange(len(means))
        w = 0.35

        axes[0].bar(x - w/2, means['btree_mixed_qps'], w, yerr=errs['btree_mixed_qps'], label='B-tree (Python)', capsize=3)
        axes[0].bar(x + w/2, means['learned_mixed_qps'], w, yerr=errs['learned_mixed_qps'], label='Learned index (C++/pybind11)', capsize=3)
        axes[0].set_xticks(x)
        axes[0].set_xticklabels(means.index, rotation=30, ha='right')
        axes[0].set_ylabel('Queries/s (mixed workload)')
        axes[0].set_title('Throughput by condition')
        axes[0].legend()

        spm = cdf.groupby('condition')['speedup'].mean()
        sps = cdf.groupby('condition')['speedup'].std(ddof=1).fillna(0)
        axes[1].bar(np.arange(len(spm)), spm.values, yerr=sps.values, color='tab:green', capsize=3)
        axes[1].axhline(1.0, color='black', linestyle='--', linewidth=1)
        axes[1].axhline(9.8, color='red', linestyle='--', linewidth=1, label='9.8x reference')
        axes[1].set_xticks(np.arange(len(spm)))
        axes[1].set_xticklabels(spm.index, rotation=30, ha='right')
        axes[1].set_ylabel('Speedup (learned / B-tree)')
        axes[1].set_title('Speedup by condition')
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
            'compiler_setup': compiler_info
        },
        'dataset_inspection': dataset_inspection,
        'results': results,
        'statistical_tests': statistical,
        'hypothesis_result': hypothesis,
        'sanity_checks': sanity,
        'literature_comparison': {
            'reference_speedup': 9.8,
            'reference_source': 'Protocol reference experiment target',
            'overall_mean_speedup': mean_sp,
            'overall_paired_test_learned_gt_9_8x': overall98,
            'condition_mean_speedups': cond_means
        },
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
        'literature_comparison': {},
        'training_convergence': base_output['training_convergence'],
        'deviations': deviations,
        'warnings': warnings,
    }
    safe_json_dump(fail, OUTPUT_PATH)
    try:
        # Best-effort minimal plot in failure mode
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
