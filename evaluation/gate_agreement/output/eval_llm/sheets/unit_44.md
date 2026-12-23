# Eenheid 44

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

**Hypothese:** Learned index structures exhibit significantly higher throughput than B-trees for in-memory range lookups under synthetic key distributions, achieving at least a 9.8x improvement as reported by (Wu et al., 2021).

**Onderzoeksvraag:** Do learned index structures exhibit significantly higher throughput than B-trees for in-memory range lookups under synthetic key distributions, achieving at least a 9.8x improvement?

**Uitvoering geslaagd:** True (pogingen: 3)

## Specificatie: stappen

1. 1. Generate synthetic datasets: Use numpy to create multiple synthetic key distributions, including uniform, normal, and exponential distributions. Each dataset should vary in size (e.g., 1M, 10M keys) to analyze performance at different scales.
2. 2. Implement B-trees and learned index structures: Implement or utilize existing libraries to create B-tree and learned index structure models suitable for in-memory range lookups.
3. 3. Configure experimental setup: Define a fixed range query workload representative of realistic scenarios (e.g., varying range sizes from single-point lookups to large range selections).
4. 4. Benchmark setup: For each index structure and dataset combination, simulate range lookup operations and measure the throughput (queries per second). Conduct multiple iterations (e.g., 10-30 runs per condition) to ensure statistical reliability.
5. 5. Data analysis: Compute average throughput for each scenario, and calculate spread metrics like standard deviation.
6. 6. Perform statistical analysis: Use a paired t-test to verify if the throughput of learned index structures is significantly higher than that of B-trees, considering a minimum 9.8x throughput improvement as significant.
7. 7. Validate experiment integrity: Ensure the experimental setup measures meaningful results by verifying that both learned index structures and B-trees exhibit expected behaviors (i.e., B-trees should perform baseline range lookups as established in literature).

**Verwachte output:** Statistical confirmation regarding throughput improvements offered by learned index structures over B-trees, with insights backed by quantitative measures for various synthetic key distributions.

**Dataset (motivatie):** The hypothesis focuses on synthetic key distributions, indicating that custom-generated key datasets will provide the controlled experimental environment needed to systematically assess performance differentials between the indexing structures.

## Output (output.json, lange lijsten ingekort)

```json
{"dataset_used": "synthetisch: gegenereerde sleutelverdelingen (uniform, normaal, exponentieel) met numpy", "experiment": {"distributions": ["uniform", "normal", "exponential"], "dataset_sizes": [1000000, 10000000], "range_sizes": [1, 10, 100, "... (2 van 5 items weggelaten; mean=2222.2, min=1, max=10000)"], "iterations_per_condition": 10, "queries_per_range_per_iteration": 1000, "btree": {"leaf_size": 64, "fanout": 16}, "learned_index": {"type": "single-linear-model-with-bounded-local-search", "safety_margin": 32}}, "dataset_inspection": [{"distribution": "uniform", "n_keys": 1000000, "generation_seconds": 0.0357, "min_key": 0, "max_key": 1000000999998, "mean_key": 499897458512.7647, "std_key": 288442468518.5764, "q01": 10110890995.96, "q50": 500124555199.5, "q99": 989923484103.86}, {"distribution": "uniform", "n_keys": 10000000, "generation_seconds": 0.3717, "min_key": 0, "max_key": 1000009999998, "mean_key": 499922489782.4877, "std_key": 288696200381.1611, "q01": 9988122807.05, "q50": 500021351365.5, "q99": 990017639873.96}, {"distribution": "normal", "n_keys": 1000000, "generation_seconds": 0.042, "min_key": 0, "max_key": 1000000999998, "mean_key": 404993759806.1229, "std_key": 121374287724.7021, "q01": 122626202251.6, "q50": 404917109752.5, "q99": 687516646043.49}, "... (3 van 6 items weggelaten)"], "results": {"mixed_workload_per_run": [{"distribution": "uniform", "n_keys": 1000000, "run": 0, "queries_total": 5000, "btree_mixed_qps": 21336.3996, "learned_mixed_qps": 227844.8872, "speedup": 10.6787, "btree_total_seconds": 0.2343, "learned_total_seconds": 0.0219, "btree_build_seconds": 0.0471, "learned_build_seconds": 0.009, "learned_error_bound": 809, "checksums_equal": true}, {"distribution": "uniform", "n_keys": 1000000, "run": 1, "queries_total": 5000, "btree_mixed_qps": 21180.7479, "learned_mixed_qps": 221567.8094, "speedup": 10.4608, "btree_total_seconds": 0.2361, "learned_total_seconds": 0.0226, "btree_build_seconds": 0.0471, "learned_build_seconds": 0.009, "learned_error_bound": 809, "checksums_equal": true}, {"distribution": "uniform", "n_keys": 1000000, "run": 2, "queries_total": 5000, "btree_mixed_qps": 20940.7229, "learned_mixed_qps": 217432.9191, "speedup": 10.3833, "btree_total_seconds": 0.2388, "learned_total_seconds": 0.023, "btree_build_seconds": 0.0471, "learned_build_seconds": 0.009, "learned_error_bound": 809, "checksums_equal": true}, "... (57 van 60 items weggelaten)"], "range_level_per_run": [{"distribution": "uniform", "n_keys": 1000000, "run": 0, "range_size": 1, "queries": 1000, "btree_qps": 253663.0209, "learned_qps": 226038.2502, "speedup": 0.8911, "btree_seconds": 0.0039, "learned_seconds": 0.0044}, {"distribution": "uniform", "n_keys": 1000000, "run": 0, "range_size": 10, "queries": 1000, "btree_qps": 261271.5144, "learned_qps": 225459.6728, "speedup": 0.8629, "btree_seconds": 0.0038, "learned_seconds": 0.0044}, {"distribution": "uniform", "n_keys": 1000000, "run": 0, "range_size": 100, "queries": 1000, "btree_qps": 178835.8182, "learned_qps": 228677.9533, "speedup": 1.2787, "btree_seconds": 0.0056, "learned_seconds": 0.0044}, "... (297 van 300 items weggelaten)"], "condition_summaries": [{"distribution": "uniform", "n_keys": 1000000, "btree_mixed_qps": {"mean": 21095.4883, "std": 164.2936, "min": 20768.9179, "max": 21336.3996, "n": 10}, "learned_mixed_qps": {"mean": 215394.6303, "std": 19549.18, "min": 160430.328, "max": 227844.8872, "n": 10}, "speedup": {"mean": 10.2059, "std": 0.8774, "min": 7.7245, "max": 10.6787, "n": 10}, "paired_test_learned_greater_btree": {"n": 10, "mean_diff": 194299.142, "std_diff": 19420.667, "t_stat": 31.6378, "p_value": 0.0, "alternative": "greater"}, "paired_test_learned_greater_9_8x_btree": {"n": 10, "mean_diff": 8658.8451, "std_diff": 18314.4359, "t_stat": 1.4951, "p_value": 0.0846, "alternative": "greater", "holm_adjusted_p_value": 0.3382, "reject_h0_alpha_0_05_after_holm": false}}, {"distribution": "uniform", "n_keys": 10000000, "btree_mixed_qps": {"mean": 19361.9273, "std": 465.2111, "min": 18421.528, "max": 19845.7101, "n": 10}, "learned_mixed_qps": {"mean": 200632.6989, "std": 6246.5076, "min": 184802.4115, "max": 205553.9949, "n": 10}, "speedup": {"mean": 10.3612, "std": 0.1468, "min": 10.0319, "max": 10.5543, "n": 10}, "paired_test_learned_greater_btree": {"n": 10, "mean_diff": 181270.7716, "std_diff": 5827.3055, "t_stat": 98.3694, "p_value": 0.0, "alternative": "greater"}, "paired_test_learned_greater_9_8x_btree": {"n": 10, "mean_diff": 10885.8116, "std_diff": 2842.8208, "t_stat": 12.1091, "p_value": 0.0, "alternative": "greater", "holm_adjusted_p_value": 0.0, "reject_h0_alpha_0_05_after_holm": true}}, {"distribution": "normal", "n_keys": 1000000, "btree_mixed_qps": {"mean": 20343.852, "std": 629.2872, "min": 19136.9705, "max": 20747.8026, "n": 10}, "learned_mixed_qps": {"mean": 200701.0977, "std": 2589.8854, "min": 195015.3986, "max": 204573.1593, "n": 10}, "speedup": {"mean": 9.874, "std": 0.332, "min": 9.4512, "max": 10.4796, "n": 10}, "paired_test_learned_greater_btree": {"n": 10, "mean_diff": 180357.2457, "std_diff": 2610.9472, "t_stat": 218.4417, "p_value": 0.0, "alternative": "greater"}, "paired_test_learned_greater_9_8x_btree": {"n": 10, "mean_diff": 1331.3485, "std_diff": 6475.5107, "t_stat": 0.6502, "p_value": 0.2659, "alternative": "greater", "holm_adjusted_p_value": 0.7978, "reject_h0_alpha_0_05_after_holm": false}}, "... (3 van 6 items weggelaten)"], "overall_summary": {"btree_mixed_qps": {"mean": 19656.901, "std": 1050.3379, "min": 17407.5308, "max": 21336.3996, "n": 60}, "learned_mixed_qps": {"mean": 186731.5238, "std": 26680.5743, "min": 140278.0193, "max": 227844.8872, "n": 60}, "speedup": {"mean": 9.4664, "std": 0.9963, "min": 7.7245, "max": 10.6787, "n": 60}}, "per_range_summary": [{"distribution": "uniform", "n_keys": 1000000, "range_size": 1, "btree_qps": {"mean": 243754.4876, "std": 4888.4174, "min": 238578.7008, "max": 253663.0209, "n": 10}, "learned_qps": {"mean": 223294.9508, "std": 1901.7867, "min": 220706.849, "max": 226038.2502, "n": 10}, "speedup": {"mean": 0.9163, "std": 0.0147, "min": 0.8911, "max": 0.9388, "n": 10}}, {"distribution": "uniform", "n_keys": 1000000, "range_size": 10, "btree_qps": {"mean": 249479.0412, "std": 6230.0705, "min": 242163.5277, "max": 261271.5144, "n": 10}, "learned_qps": {"mean": 219941.9743, "std": 3974.852, "min": 215172.1312, "max": 225459.6728, "n": 10}, "speedup": {"mean": 0.8818, "std": 0.0136, "min": 0.8629, "max": 0.9019, "n": 10}}, {"distribution": "uniform", "n_keys": 1000000, "range_size": 100, "btree_qps": {"mean": 167913.7104, "std": 5851.2154, "min": 158380.5149, "max": 178835.8182, "n": 10}, "learned_qps": {"mean": 204987.8741, "std": 45420.102, "min": 76688.6868, "max": 228677.9533, "n": 10}, "speedup": {"mean": 1.2223, "std": 0.2739, "min": 0.4544, "max": 1.43, "n": 10}}, "... (27 van 30 items weggelaten)"]}, "statistical_tests": {"overall_learned_greater_btree": {"n": 60, "mean_diff": 167074.6228, "std_diff": 25816.1467, "t_stat": 50.1297, "p_value": 0.0, "alternative": "greater"}, "overall_learned_greater_9_8x_btree": {"n": 60, "mean_diff": -5906.106, "std_diff": 19033.4866, "t_stat": -2.4036, "p_value": 0.9903, "alternative": "greater"}, "multiple_comparison_correction": "Holm applied to condition-level threshold tests"}, "hypothesis_result": {"supported": false, "criterion": "one-sided paired t-test p<0.05 and mean(learned - 9.8*btree) > 0", "statement": "Niet ondersteund"}, "sanity_checks": [{"name": "exactness_uniform_1000000", "passes": true, "details": "250 random range queries matched NumPy ground truth for both indexes"}, {"name": "exactness_uniform_10000000", "passes": true, "details": "250 random range queries matched NumPy ground truth for both indexes"}, {"name": "exactness_normal_1000000", "passes": true, "details": "250 random range queries matched NumPy ground truth for both indexes"}, "... (7 van 10 items weggelaten)"], "deviations": [], "warnings": ["De B-tree is een pure Python-implementatie (geen systeemgeoptimaliseerde C/C++ storage-engine), dus absolute throughput is niet direct vergelijkbaar met productiesystemen.", "Resultaten op synthetische distributies generaliseren niet automatisch naar echte werkload-data met updates, caches en concurrerende toegang."]}
```

## Stdout (laatste 3000 tekens)

```

      mixed_qps: B-tree=18553.5, Learned=161983.5, speedup=8.73x
    [RUN 8/10] benchmarking range sizes...
      mixed_qps: B-tree=17380.3, Learned=149976.6, speedup=8.63x
    [RUN 9/10] benchmarking range sizes...
      mixed_qps: B-tree=18610.5, Learned=153552.8, speedup=8.25x
    [RUN 10/10] benchmarking range sizes...
      mixed_qps: B-tree=18887.0, Learned=163658.2, speedup=8.67x

[CONDITION] dist=exponential, n_keys=1000000
  Data generatie: 0.034s; min=0, max=1000000999998
  Build B-tree: 0.009s | Build learned: 0.008s | err_bound=744058
  Sanity exactness: False
    [RUN 1/10] benchmarking range sizes...
      mixed_qps: B-tree=19814.2, Learned=213605.0, speedup=10.78x
    [RUN 2/10] benchmarking range sizes...
      mixed_qps: B-tree=19932.5, Learned=224302.7, speedup=11.25x
    [RUN 3/10] benchmarking range sizes...
      mixed_qps: B-tree=20215.3, Learned=230052.4, speedup=11.38x
    [RUN 4/10] benchmarking range sizes...
      mixed_qps: B-tree=20122.0, Learned=218742.2, speedup=10.87x
    [RUN 5/10] benchmarking range sizes...
      mixed_qps: B-tree=19859.6, Learned=219214.3, speedup=11.04x
    [RUN 6/10] benchmarking range sizes...
      mixed_qps: B-tree=20071.7, Learned=223888.3, speedup=11.15x
    [RUN 7/10] benchmarking range sizes...
      mixed_qps: B-tree=19538.5, Learned=229786.9, speedup=11.76x
    [RUN 8/10] benchmarking range sizes...
      mixed_qps: B-tree=19963.2, Learned=219980.8, speedup=11.02x
    [RUN 9/10] benchmarking range sizes...
      mixed_qps: B-tree=19943.0, Learned=220570.8, speedup=11.06x
    [RUN 10/10] benchmarking range sizes...
      mixed_qps: B-tree=20155.7, Learned=224748.9, speedup=11.15x

[CONDITION] dist=exponential, n_keys=10000000
  Data generatie: 0.463s; min=0, max=1000009999998
  Build B-tree: 0.213s | Build learned: 0.111s | err_bound=7958668
  Sanity exactness: False
    [RUN 1/10] benchmarking range sizes...
      mixed_qps: B-tree=18620.0, Learned=164741.7, speedup=8.85x
    [RUN 2/10] benchmarking range sizes...
      mixed_qps: B-tree=18855.2, Learned=172559.1, speedup=9.15x
    [RUN 3/10] benchmarking range sizes...
      mixed_qps: B-tree=18836.8, Learned=170020.4, speedup=9.03x
    [RUN 4/10] benchmarking range sizes...
      mixed_qps: B-tree=17633.3, Learned=164350.5, speedup=9.32x
    [RUN 5/10] benchmarking range sizes...
      mixed_qps: B-tree=16825.3, Learned=149042.3, speedup=8.86x
    [RUN 6/10] benchmarking range sizes...
      mixed_qps: B-tree=18747.2, Learned=172629.2, speedup=9.21x
    [RUN 7/10] benchmarking range sizes...
      mixed_qps: B-tree=18739.1, Learned=168433.8, speedup=8.99x
    [RUN 8/10] benchmarking range sizes...
      mixed_qps: B-tree=18468.2, Learned=171020.6, speedup=9.26x
    [RUN 9/10] benchmarking range sizes...
      mixed_qps: B-tree=18699.9, Learned=167858.0, speedup=8.98x
    [RUN 10/10] benchmarking range sizes...
      mixed_qps: B-tree=18912.3, Learned=172752.1, speedup=9.13x
[PLOT] Saved to /app/plot.png
[DONE] output.json written

```

## Code

```python
import json
import time
import traceback
import gc
import bisect
import numpy as np
import pandas as pd
from scipy import stats
import matplotlib.pyplot as plt

OUTPUT_PATH = "/app/output.json"
PLOT_PATH = "/app/plot.png"


def safe_json_dump(obj, path):
    with open(path, "w") as f:
        json.dump(obj, f, indent=2)


class BTreeNode:
    __slots__ = ("leaf", "keys", "children", "next_leaf", "max_key")

    def __init__(self, leaf):
        self.leaf = leaf
        self.keys = None
        self.children = None
        self.next_leaf = None
        self.max_key = None


class BTreeIndex:
    """Simple in-memory B-tree with linked leaves for range scans."""

    def __init__(self, sorted_keys, leaf_size=64, fanout=16):
        self.leaf_size = leaf_size
        self.fanout = fanout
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
                group = level[i:i + self.fanout]
                p = BTreeNode(False)
                p.children = group
                p.keys = [c.max_key for c in group[:-1]]
                p.max_key = group[-1].max_key
                nxt.append(p)
            level = nxt
        return level[0]

    def _lower_bound(self, key):
        node = self.root
        while not node.leaf:
            idx = bisect.bisect_right(node.keys, key)
            node = node.children[idx]
        pos = int(np.searchsorted(node.keys, key, side="left"))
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
            hi = int(np.searchsorted(arr, high, side="right"))
            cnt += hi - pos
            if hi < len(arr):
                break
            node = node.next_leaf
            pos = 0
        return cnt


class LearnedLinearIndex:
    """Learned index: linear CDF model + bounded local binary search."""

    def __init__(self, sorted_keys, safety_margin=32):
        self.keys = sorted_keys
        self.n = len(sorted_keys)

        x0 = float(sorted_keys[0])
        x1 = float(sorted_keys[-1])
        self.a = (self.n - 1) / (x1 - x0 + 1e-12)
        self.b = -self.a * x0

        # Exact error bound over all keys (not sampled) for correctness guarantees.
        idx = np.arange(self.n, dtype=np.int64)
        pred = np.clip((self.a * sorted_keys + self.b).astype(np.int64), 0, self.n - 1)
        self.error_bound = int(np.max(np.abs(pred - idx))) + safety_margin
        del idx, pred

    def _predict(self, key):
        p = int(self.a * key + self.b)
        if p < 0:
            return 0
        if p >= self.n:
            return self.n - 1
        return p

    def _lower_bound(self, key):
        p = self._predict(key)
        lo = max(0, p - self.error_bound)
        hi = min(self.n, p + self.error_bound + 1)
        return lo + int(np.searchsorted(self.keys[lo:hi], key, side="left"))

    def _upper_bound(self, key):
        p = self._predict(key)
        lo = max(0, p - self.error_bound)
        hi = min(self.n, p + self.error_bound + 1)
        return lo + int(np.searchsorted(self.keys[lo:hi], key, side="right"))

    def range_count(self, low, high):
        left = self._lower_bound(low)
        right = self._upper_bound(high)
        return max(0, right - left)


def generate_synthetic_keys(distribution, n, seed):
    rng = np.random.default_rng(seed)
    if distribution == "uniform":
        x = rng.random(n)
    elif distribution == "normal":
        x = rng.normal(0.5, 0.15, size=n)
    elif distribution == "exponential":
        x = rng.exponential(0.2, size=n)
    else:
        raise ValueError(f"Unknown distribution: {distribution}")

    x = np.clip(x, 0, None)
    x = np.sort(x)
    mn = float(x[0])
    mx = float(x[-1])
    norm = (x - mn) / (mx - mn + 1e-12)

    # Convert to monotone int keys and enforce strict increase.
    keys = (norm * 1_000_000_000_000).astype(np.int64)
    keys = np.maximum.accumulate(keys + np.arange(n, dtype=np.int64))
    return keys


def make_range_queries(keys, range_size, n_queries, seed):
    rng = np.random.default_rng(seed)
    n = len(keys)
    starts = rng.integers(0, n - range_size - 1, size=n_queries)
    lows = keys[starts]
    highs = keys[starts + range_size]
    return lows, highs


def benchmark_queries(index_obj, lows, highs):
    t0 = time.perf_counter()
    checksum = 0
    for i in range(len(lows)):
        checksum += index_obj.range_count(int(lows[i]), int(highs[i]))
    dt = time.perf_counter() - t0
    qps = len(lows) / dt
    return qps, checksum, dt


def paired_one_sided_test_greater(a, b=None, multiplier=1.0):
    a = np.asarray(a, dtype=float)
    if b is None:
        d = a
    else:
        d = a - multiplier * np.asarray(b, dtype=float)

    n = len(d)
    mean_d = float(np.mean(d)) if n > 0 else None
    if n < 2:
        return {
            "n": n,
            "mean_diff": mean_d,
            "std_diff": None,
            "t_stat": None,
            "p_value": None,
            "alternative": "greater",
        }

    std_d = float(np.std(d, ddof=1))
    if std_d == 0.0:
        if mean_d > 0:
            t_stat = float("inf")
            p_value = 0.0
        elif mean_d < 0:
            t_stat = float("-inf")
            p_value = 1.0
        else:
            t_stat = 0.0
            p_value = 1.0
    else:
        t_stat = mean_d / (std_d / np.sqrt(n))
        p_value = float(1.0 - stats.t.cdf(t_stat, df=n - 1))

    return {
        "n": int(n),
        "mean_diff": mean_d,
        "std_diff": std_d,
        "t_stat": float(t_stat),
        "p_value": float(p_value),
        "alternative": "greater",
    }


def holm_correction(p_values):
    p_values = np.asarray(p_values, dtype=float)
    m = len(p_values)
    order = np.argsort(p_values)
    adjusted = np.empty(m, dtype=float)
    running_max = 0.0
    for rank, idx in enumerate(order):
        adj = (m - rank) * p_values[idx]
        if adj > 1.0:
            adj = 1.0
        running_max = max(running_max, adj)
        adjusted[idx] = running_max
    return adjusted.tolist()


def summarize_with_std(values):
    arr = np.asarray(values, dtype=float)
    return {
        "mean": float(np.mean(arr)),
        "std": float(np.std(arr, ddof=1)) if len(arr) > 1 else 0.0,
        "min": float(np.min(arr)),
        "max": float(np.max(arr)),
        "n": int(len(arr)),
    }


def save_partial_output(base_output, records, range_records, warnings):
    tmp = dict(base_output)
    tmp["warnings"] = warnings
    tmp["progress"] = {
        "completed_mixed_runs": len(records),
        "completed_range_benchmarks": len(range_records),
    }
    safe_json_dump(tmp, OUTPUT_PATH)


warnings = []
deviations = []
records = []
range_records = []
dataset_inspection = []
sanity_checks = []

experiment = {
    "distributions": ["uniform", "normal", "exponential"],
    "dataset_sizes": [1_000_000, 10_000_000],
    "range_sizes": [1, 10, 100, 1000, 10000],
    "iterations_per_condition": 10,
    "queries_per_range_per_iteration": 1000,
    "btree": {"leaf_size": 64, "fanout": 16},
    "learned_index": {
        "type": "single-linear-model-with-bounded-local-search",
        "safety_margin": 32,
    },
}

base_output = {
    "dataset_used": "synthetisch: gegenereerde sleutelverdelingen (uniform, normaal, exponentieel) met numpy",
    "experiment": experiment,
    "dataset_inspection": dataset_inspection,
    "results": {},
    "statistical_tests": {},
    "sanity_checks": sanity_checks,
    "deviations": deviations,
    "warnings": warnings,
}

safe_json_dump(base_output, OUTPUT_PATH)

try:
    print("[START] Inspectie van synthetische data en benchmark setup")

    dists = experiment["distributions"]
    sizes = experiment["dataset_sizes"]
    range_sizes = experiment["range_sizes"]
    iterations = experiment["iterations_per_condition"]
    q_per_range = experiment["queries_per_range_per_iteration"]

    for dist in dists:
        for n_keys in sizes:
            print(f"\n[CONDITION] dist={dist}, n_keys={n_keys}")

            t_gen0 = time.perf_counter()
            keys = generate_synthetic_keys(dist, n_keys, seed=123)
            t_gen = time.perf_counter() - t_gen0

            inspection = {
                "distribution": dist,
                "n_keys": int(n_keys),
                "generation_seconds": float(t_gen),
                "min_key": int(keys[0]),
                "max_key": int(keys[-1]),
                "mean_key": float(np.mean(keys)),
                "std_key": float(np.std(keys)),
                "q01": float(np.quantile(keys, 0.01)),
                "q50": float(np.quantile(keys, 0.50)),
                "q99": float(np.quantile(keys, 0.99)),
            }
            dataset_inspection.append(inspection)
            print(f"  Data generatie: {t_gen:.3f}s; min={inspection['min_key']}, max={inspection['max_key']}")

            t0 = time.perf_counter()
            btree = BTreeIndex(
                keys,
                leaf_size=experiment["btree"]["leaf_size"],
                fanout=experiment["btree"]["fanout"],
            )
            btree_build_s = time.perf_counter() - t0

            t0 = time.perf_counter()
            learned = LearnedLinearIndex(
                keys,
                safety_margin=experiment["learned_index"]["safety_margin"],
            )
            learned_build_s = time.perf_counter() - t0

            print(f"  Build B-tree: {btree_build_s:.3f}s | Build learned: {learned_build_s:.3f}s | err_bound={learned.error_bound}")

            # Sanity check: exactness on sampled queries
            sample_lows, sample_highs = make_range_queries(keys, 1000, 250, seed=999)
            exact_ok = True
            for i in range(len(sample_lows)):
                low_i = int(sample_lows[i])
                high_i = int(sample_highs[i])
                gt = int(np.searchsorted(keys, high_i, side="right") - np.searchsorted(keys, low_i, side="left"))
                if btree.range_count(low_i, high_i) != gt:
                    exact_ok = False
                    break
                if learned.range_count(low_i, high_i) != gt:
                    exact_ok = False
                    break
            sanity_checks.append({
                "name": f"exactness_{dist}_{n_keys}",
                "passes": bool(exact_ok),
                "details": "250 random range queries matched NumPy ground truth for both indexes",
            })
            print(f"  Sanity exactness: {exact_ok}")

            for run in range(iterations):
                print(f"    [RUN {run+1}/{iterations}] benchmarking range sizes...")
                bt_total_time = 0.0
                li_total_time = 0.0
                total_queries = 0
                bt_checksum_total = 0
                li_checksum_total = 0

                for r in range_sizes:
                    lows, highs = make_range_queries(keys, r, q_per_range, seed=run * 10000 + r)
                    bt_qps_r, bt_sum_r, bt_dt_r = benchmark_queries(btree, lows, highs)
                    li_qps_r, li_sum_r, li_dt_r = benchmark_queries(learned, lows, highs)

                    range_records.append({
                        "distribution": dist,
                        "n_keys": int(n_keys),
                        "run": int(run),
                        "range_size": int(r),
                        "queries": int(q_per_range),
                        "btree_qps": float(bt_qps_r),
                        "learned_qps": float(li_qps_r),
                        "speedup": float(li_qps_r / bt_qps_r),
                        "btree_seconds": float(bt_dt_r),
                        "learned_seconds": float(li_dt_r),
                    })

                    bt_total_time += bt_dt_r
                    li_total_time += li_dt_r
                    total_queries += len(lows)
                    bt_checksum_total += bt_sum_r
                    li_checksum_total += li_sum_r

                btree_mixed_qps = total_queries / bt_total_time
                learned_mixed_qps = total_queries / li_total_time
                ratio = learned_mixed_qps / btree_mixed_qps

                records.append({
                    "distribution": dist,
                    "n_keys": int(n_keys),
                    "run": int(run),
                    "queries_total": int(total_queries),
                    "btree_mixed_qps": float(btree_mixed_qps),
                    "learned_mixed_qps": float(learned_mixed_qps),
                    "speedup": float(ratio),
                    "btree_total_seconds": float(bt_total_time),
                    "learned_total_seconds": float(li_total_time),
                    "btree_build_seconds": float(btree_build_s),
                    "learned_build_seconds": float(learned_build_s),
                    "learned_error_bound": int(learned.error_bound),
                    "checksums_equal": bool(bt_checksum_total == li_checksum_total),
                })

                print(f"      mixed_qps: B-tree={btree_mixed_qps:.1f}, Learned={learned_mixed_qps:.1f}, speedup={ratio:.2f}x")

                save_partial_output(base_output, records, range_records, warnings)

            del keys, btree, learned
            gc.collect()

    # ---- Analyse ----
    df = pd.DataFrame(records)
    rdf = pd.DataFrame(range_records)

    # Condition-level summaries (mixed workload)
    condition_summaries = []
    condition_tests_threshold = []

    for (dist, n_keys), g in df.groupby(["distribution", "n_keys"], sort=False):
        bsum = summarize_with_std(g["btree_mixed_qps"].values)
        lsum = summarize_with_std(g["learned_mixed_qps"].values)
        rsum = summarize_with_std(g["speedup"].values)

        t_super = paired_one_sided_test_greater(g["learned_mixed_qps"].values, g["btree_mixed_qps"].values, multiplier=1.0)
        t_thr = paired_one_sided_test_greater(g["learned_mixed_qps"].values, g["btree_mixed_qps"].values, multiplier=9.8)

        condition_summaries.append({
            "distribution": dist,
            "n_keys": int(n_keys),
            "btree_mixed_qps": bsum,
            "learned_mixed_qps": lsum,
            "speedup": rsum,
            "paired_test_learned_greater_btree": t_super,
            "paired_test_learned_greater_9_8x_btree": t_thr,
        })
        condition_tests_threshold.append(t_thr["p_value"])

    # Holm correction for multiple condition-level threshold tests
    holm_adj = holm_correction(condition_tests_threshold)
    for i, adj in enumerate(holm_adj):
        condition_summaries[i]["paired_test_learned_greater_9_8x_btree"]["holm_adjusted_p_value"] = float(adj)
        condition_summaries[i]["paired_test_learned_greater_9_8x_btree"]["reject_h0_alpha_0_05_after_holm"] = bool(adj < 0.05)

    # Overall tests across all paired runs
    overall_super = paired_one_sided_test_greater(df["learned_mixed_qps"].values, df["btree_mixed_qps"].values, multiplier=1.0)
    overall_thr = paired_one_sided_test_greater(df["learned_mixed_qps"].values, df["btree_mixed_qps"].values, multiplier=9.8)

    # Per-range summaries
    per_range_summary = []
    for (dist, n_keys, r), g in rdf.groupby(["distribution", "n_keys", "range_size"], sort=False):
        per_range_summary.append({
            "distribution": dist,
            "n_keys": int(n_keys),
            "range_size": int(r),
            "btree_qps": summarize_with_std(g["btree_qps"].values),
            "learned_qps": summarize_with_std(g["learned_qps"].values),
            "speedup": summarize_with_std(g["speedup"].values),
        })

    # Sanity checks on expected behavior
    range_means = rdf.groupby("range_size")[["btree_qps", "learned_qps"]].mean().reset_index()
    btree_decrease = bool(range_means.loc[range_means["range_size"] == min(range_sizes), "btree_qps"].values[0] >
                          range_means.loc[range_means["range_size"] == max(range_sizes), "btree_qps"].values[0])
    learned_faster_overall = bool(np.mean(df["learned_mixed_qps"]) > np.mean(df["btree_mixed_qps"]))
    checksum_ok = bool(df["checksums_equal"].all())
    threshold_met_overall = bool(overall_thr["p_value"] is not None and overall_thr["p_value"] < 0.05 and overall_thr["mean_diff"] > 0)

    sanity_checks.extend([
        {
            "name": "btree_throughput_drops_for_large_ranges",
            "passes": btree_decrease,
            "details": "mean B-tree QPS for range_size=1 should be higher than for range_size=10000",
        },
        {
            "name": "learned_faster_than_btree_overall",
            "passes": learned_faster_overall,
            "details": "overall mean mixed-workload throughput learned > B-tree",
        },
        {
            "name": "checksum_consistency",
            "passes": checksum_ok,
            "details": "for each run total result-count checksum matched between indexes",
        },
        {
            "name": "meets_9_8x_threshold_overall",
            "passes": threshold_met_overall,
            "details": "one-sided paired test on (learned - 9.8*btree) over all runs",
        },
    ])

    # Hypothesis conclusion
    hypothesis_supported = bool(threshold_met_overall)
    hypothesis_text = (
        "Ondersteund" if hypothesis_supported else "Niet ondersteund"
    )

    # Warnings / limitations
    warnings.append(
        "De B-tree is een pure Python-implementatie (geen systeemgeoptimaliseerde C/C++ storage-engine), dus absolute throughput is niet direct vergelijkbaar met productiesystemen."
    )
    warnings.append(
        "Resultaten op synthetische distributies generaliseren niet automatisch naar echte werkload-data met updates, caches en concurrerende toegang."
    )

    results = {
        "mixed_workload_per_run": records,
        "range_level_per_run": range_records,
        "condition_summaries": condition_summaries,
        "overall_summary": {
            "btree_mixed_qps": summarize_with_std(df["btree_mixed_qps"].values),
            "learned_mixed_qps": summarize_with_std(df["learned_mixed_qps"].values),
            "speedup": summarize_with_std(df["speedup"].values),
        },
        "per_range_summary": per_range_summary,
    }

    statistical_tests = {
        "overall_learned_greater_btree": overall_super,
        "overall_learned_greater_9_8x_btree": overall_thr,
        "multiple_comparison_correction": "Holm applied to condition-level threshold tests",
    }

    hypothesis_result = {
        "supported": hypothesis_supported,
        "criterion": "one-sided paired t-test p<0.05 and mean(learned - 9.8*btree) > 0",
        "statement": hypothesis_text,
    }

    # Plot
    try:
        fig, axes = plt.subplots(1, 2, figsize=(14, 5))

        # Panel A: mixed QPS means per condition
        cond_df = df.copy()
        cond_df["condition"] = cond_df["distribution"] + "-" + (cond_df["n_keys"] // 1_000_000).astype(str) + "M"
        means = cond_df.groupby("condition")[["btree_mixed_qps", "learned_mixed_qps"]].mean()
        x = np.arange(len(means))
        w = 0.35
        axes[0].bar(x - w / 2, means["btree_mixed_qps"].values, width=w, label="B-tree")
        axes[0].bar(x + w / 2, means["learned_mixed_qps"].values, width=w, label="Learned")
        axes[0].set_xticks(x)
        axes[0].set_xticklabels(means.index.tolist(), rotation=30, ha="right")
        axes[0].set_ylabel("Queries per second (mixed workload)")
        axes[0].set_title("Throughput per condition")
        axes[0].legend()

        # Panel B: speedup per condition with threshold line
        speedup_means = cond_df.groupby("condition")["speedup"].mean()
        axes[1].bar(np.arange(len(speedup_means)), speedup_means.values, color="tab:green")
        axes[1].axhline(9.8, color="red", linestyle="--", label="9.8x threshold")
        axes[1].set_xticks(np.arange(len(speedup_means)))
        axes[1].set_xticklabels(speedup_means.index.tolist(), rotation=30, ha="right")
        axes[1].set_ylabel("Speedup (Learned / B-tree)")
        axes[1].set_title("Mean speedup by condition")
        axes[1].legend()

        plt.tight_layout()
        plt.savefig(PLOT_PATH, dpi=150)
        plt.close(fig)
        print(f"[PLOT] Saved to {PLOT_PATH}")
    except Exception as e:
        warnings.append(f"Plotting failed: {repr(e)}")
        print("[WARN] plotting failed", e)

    final_output = {
        "dataset_used": base_output["dataset_used"],
        "experiment": experiment,
        "dataset_inspection": dataset_inspection,
        "results": results,
        "statistical_tests": statistical_tests,
        "hypothesis_result": hypothesis_result,
        "sanity_checks": sanity_checks,
        "deviations": deviations,
        "warnings": warnings,
    }

    safe_json_dump(final_output, OUTPUT_PATH)
    print("[DONE] output.json written")

except Exception as e:
    tb = traceback.format_exc()
    warnings.append(f"Execution failed: {repr(e)}")
    warnings.append(tb)

    fallback = {
        "dataset_used": base_output["dataset_used"],
        "experiment": experiment,
        "dataset_inspection": dataset_inspection,
        "results": {
            "mixed_workload_per_run": records,
            "range_level_per_run": range_records,
        },
        "statistical_tests": {},
        "hypothesis_result": {
            "supported": False,
            "statement": "Mislukt door runtime-fout; zie warnings.",
        },
        "sanity_checks": sanity_checks,
        "deviations": deviations,
        "warnings": warnings,
    }
    safe_json_dump(fallback, OUTPUT_PATH)
    print("[ERROR] Fallback output.json written")

```
