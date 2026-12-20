# Eenheid 12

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

**Uitvoering geslaagd:** True (pogingen: 1)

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
{"dataset_used": "synthetisch: numpy-gegenereerde sleutelverdelingen (uniform, normal, exponential)", "experiment": {"distributions": ["uniform", "normal", "exponential"], "dataset_sizes": [1000000, 10000000], "range_sizes": [1, 10, 100, "... (2 van 5 items weggelaten; mean=2222.2, min=1, max=10000)"], "iterations_per_condition": 12, "queries_per_range_per_iteration": 5000, "btree": {"leaf_size": 128, "fanout": 32}, "learned_index": {"type": "learned empirical-CDF table + local binary search", "n_bins": 65536}, "significance_alpha": 0.05}, "dataset_inspection": [{"distribution": "uniform", "n_keys": 1000000, "generation_seconds": 0.0355, "min_key": 0, "max_key": 1000000999998, "mean_key": 499897458512.7647, "std_key": 288442468518.5764, "q01": 10110890995.96, "q50": 500124555199.5, "q99": 989923484103.86, "linear_rank_model_r2": 1.0}, {"distribution": "uniform", "n_keys": 10000000, "generation_seconds": 0.3912, "min_key": 0, "max_key": 1000009999998, "mean_key": 499922489782.4877, "std_key": 288696200381.1611, "q01": 9988122807.05, "q50": 500021351365.5, "q99": 990017639873.96, "linear_rank_model_r2": 1.0}, {"distribution": "normal", "n_keys": 1000000, "generation_seconds": 0.0313, "min_key": 0, "max_key": 1000000999998, "mean_key": 404993759806.1229, "std_key": 121374287724.7021, "q01": 122626202251.6, "q50": 404917109752.5, "q99": 687516646043.49, "linear_rank_model_r2": 0.9552}, "... (3 van 6 items weggelaten)"], "results": {"mixed_workload_per_run": [{"distribution": "uniform", "n_keys": 1000000, "run": 0, "queries_total": 25000, "btree_mixed_qps": 40016.4653, "learned_mixed_qps": 258765.6636, "speedup": 6.4665, "btree_total_seconds": 0.6247, "learned_total_seconds": 0.0966, "btree_build_seconds": 0.0064, "learned_build_seconds": 0.006, "checksums_equal": true}, {"distribution": "uniform", "n_keys": 1000000, "run": 1, "queries_total": 25000, "btree_mixed_qps": 40014.5099, "learned_mixed_qps": 261644.3209, "speedup": 6.5387, "btree_total_seconds": 0.6248, "learned_total_seconds": 0.0955, "btree_build_seconds": 0.0064, "learned_build_seconds": 0.006, "checksums_equal": true}, {"distribution": "uniform", "n_keys": 1000000, "run": 2, "queries_total": 25000, "btree_mixed_qps": 39163.5273, "learned_mixed_qps": 259265.6783, "speedup": 6.6201, "btree_total_seconds": 0.6383, "learned_total_seconds": 0.0964, "btree_build_seconds": 0.0064, "learned_build_seconds": 0.006, "checksums_equal": true}, "... (69 van 72 items weggelaten)"], "range_level_per_run": [{"distribution": "uniform", "n_keys": 1000000, "run": 0, "range_size": 1, "queries": 5000, "btree_qps": 278336.4454, "learned_qps": 258346.7708, "speedup": 0.9282, "btree_seconds": 0.018, "learned_seconds": 0.0194}, {"distribution": "uniform", "n_keys": 1000000, "run": 0, "range_size": 10, "queries": 5000, "btree_qps": 291717.8388, "learned_qps": 262751.1559, "speedup": 0.9007, "btree_seconds": 0.0171, "learned_seconds": 0.019}, {"distribution": "uniform", "n_keys": 1000000, "run": 0, "range_size": 100, "queries": 5000, "btree_qps": 231354.3651, "learned_qps": 265032.8908, "speedup": 1.1456, "btree_seconds": 0.0216, "learned_seconds": 0.0189}, "... (357 van 360 items weggelaten)"], "condition_summaries": [{"distribution": "uniform", "n_keys": 1000000, "btree_mixed_qps": {"mean": 39218.2572, "std": 657.7006, "min": 37892.2315, "max": 40016.4653, "n": 12}, "learned_mixed_qps": {"mean": 254163.7848, "std": 5019.058, "min": 241812.1651, "max": 261644.3209, "n": 12}, "speedup": {"mean": 6.4812, "std": 0.1083, "min": 6.3138, "max": 6.6652, "n": 12}, "paired_test_learned_greater_btree": {"n": 12, "mean_diff": 214945.5276, "std_diff": 4651.7764, "t_stat": 160.0664, "p_value": 0.0, "alternative": "greater"}, "paired_test_learned_greater_9_8x_btree": {"n": 12, "mean_diff": -130175.1358, "std_diff": 5261.8414, "t_stat": -85.7, "p_value": 1.0, "alternative": "greater", "holm_adjusted_p_value": 1.0, "reject_h0_alpha_0_05_after_holm": false}}, {"distribution": "uniform", "n_keys": 10000000, "btree_mixed_qps": {"mean": 34100.679, "std": 1333.523, "min": 30025.5902, "max": 34884.5473, "n": 12}, "learned_mixed_qps": {"mean": 221566.1612, "std": 12576.1794, "min": 183370.1803, "max": 229259.9294, "n": 12}, "speedup": {"mean": 6.4941, "std": 0.1826, "min": 6.1071, "max": 6.7263, "n": 12}, "paired_test_learned_greater_btree": {"n": 12, "mean_diff": 187465.4822, "std_diff": 11379.697, "t_stat": 57.0665, "p_value": 0.0, "alternative": "greater"}, "paired_test_learned_greater_9_8x_btree": {"n": 12, "mean_diff": -112620.4928, "std_diff": 5533.9122, "t_stat": -70.4978, "p_value": 1.0, "alternative": "greater", "holm_adjusted_p_value": 1.0, "reject_h0_alpha_0_05_after_holm": false}}, {"distribution": "normal", "n_keys": 1000000, "btree_mixed_qps": {"mean": 37712.9399, "std": 503.0951, "min": 36691.1061, "max": 38253.1933, "n": 12}, "learned_mixed_qps": {"mean": 240263.7018, "std": 8891.1452, "min": 214053.4278, "max": 245427.2799, "n": 12}, "speedup": {"mean": 6.3712, "std": 0.2309, "min": 5.6805, "max": 6.6257, "n": 12}, "paired_test_learned_greater_btree": {"n": 12, "mean_diff": 202550.7619, "std_diff": 8780.3744, "t_stat": 79.9119, "p_value": 0.0, "alternative": "greater"}, "paired_test_learned_greater_9_8x_btree": {"n": 12, "mean_diff": -129323.1094, "std_diff": 9038.6292, "t_stat": -49.5638, "p_value": 1.0, "alternative": "greater", "holm_adjusted_p_value": 1.0, "reject_h0_alpha_0_05_after_holm": false}}, "... (3 van 6 items weggelaten)"], "overall_summary": {"btree_mixed_qps": {"mean": 35831.2207, "std": 2292.7367, "min": 30025.5902, "max": 40016.4653, "n": 72}, "learned_mixed_qps": {"mean": 230339.0587, "std": 16453.2541, "min": 183370.1803, "max": 261644.3209, "n": 72}, "speedup": {"mean": 6.4271, "std": 0.1607, "min": 5.6805, "max": 6.7263, "n": 72}}, "per_range_summary": [{"distribution": "uniform", "n_keys": 1000000, "range_size": 1, "btree_qps": {"mean": 276072.054, "std": 6138.5234, "min": 266849.3482, "max": 287326.1031, "n": 12}, "learned_qps": {"mean": 252649.0511, "std": 3262.6414, "min": 249003.2028, "max": 258931.09, "n": 12}, "speedup": {"mean": 0.9156, "std": 0.0231, "min": 0.8808, "max": 0.9482, "n": 12}}, {"distribution": "uniform", "n_keys": 1000000, "range_size": 10, "btree_qps": {"mean": 281184.2424, "std": 5554.6327, "min": 273672.1632, "max": 291717.8388, "n": 12}, "learned_qps": {"mean": 256210.1419, "std": 4441.7626, "min": 248457.9705, "max": 262751.1559, "n": 12}, "speedup": {"mean": 0.9113, "std": 0.0115, "min": 0.8873, "max": 0.9254, "n": 12}}, {"distribution": "uniform", "n_keys": 1000000, "range_size": 100, "btree_qps": {"mean": 221964.5956, "std": 9305.1319, "min": 195703.9155, "max": 231354.3651, "n": 12}, "learned_qps": {"mean": 256120.6381, "std": 7565.9359, "min": 235740.2269, "max": 265032.8908, "n": 12}, "speedup": {"mean": 1.1546, "std": 0.0215, "min": 1.1304, "max": 1.2046, "n": 12}}, "... (27 van 30 items weggelaten)"], "integrity_validation": {"literature_baseline_comparison": {"reference": {"source_note": "Systems literature (including learned-index benchmarking papers such as Wu et al., 2021) typically reports native C/C++ in-memory B-tree point lookup in the million-QPS scale (hardware/implementation dependent).", "native_btree_point_lookup_qps_lower_bound_reference": 1000000}, "measured_btree_point_lookup_qps": 244441.1643, "native_level_match": false, "behavioral_alignment_pass": true}}}, "statistical_tests": {"overall_learned_greater_btree": {"n": 72, "mean_diff": 194507.8381, "std_diff": 14323.1962, "t_stat": 115.2294, "p_value": 0.0, "alternative": "greater"}, "overall_learned_greater_9_8x_btree": {"n": 72, "mean_diff": -120806.9039, "std_diff": 9033.1185, "t_stat": -113.4803, "p_value": 1.0, "alternative": "greater"}, "multiple_comparison_correction": "Holm correction applied to condition-level 9.8x threshold tests"}, "hypothesis_result": {"supported": false, "criterion": "one-sided paired t-test on (learned - 9.8*btree): p<0.05 and mean_diff>0", "research_question_answer": "no", "sanity_valid": true}, "sanity_checks": [{"name": "exactness_uniform_1000000", "passes": true, "details": "400 sampled range queries matched NumPy ground truth for both indexes"}, {"name": "exactness_uniform_10000000", "passes": true, "details": "400 sampled range queries matched NumPy ground truth for both indexes"}, {"name": "exactness_normal_1000000", "passes": true, "details": "400 sampled range queries matched NumPy ground truth for both indexes"}, "... (8 van 11 items weggelaten)"], "deviations": [], "warnings": ["Absolute B-tree point-lookup throughput is below native C/C++ literature levels; this benchmark uses a pure Python B-tree. Interpretation should focus on controlled relative comparison trends rather than absolute production-engine throughput.", "Only synthetic key distributions were used; generalization to real workloads with updates, cache effects, and concurrency is limited.", "One learned-index family (empirical CDF table) was evaluated; results may differ for other learned-index architectures."], "runtime_seconds": 61.5579}
```

## Stdout (laatste 3000 tekens)

```
qps B=33632.7, L=220396.2, speedup=6.55x, run_time=0.86s
    [RUN 5/12] mixed_qps B=34091.0, L=219162.8, speedup=6.43x, run_time=0.85s
    [RUN 6/12] mixed_qps B=34396.1, L=221273.7, speedup=6.43x, run_time=0.84s
    [RUN 7/12] mixed_qps B=33882.4, L=218315.6, speedup=6.44x, run_time=0.85s
    [RUN 8/12] mixed_qps B=33961.1, L=219620.7, speedup=6.47x, run_time=0.85s
    [RUN 9/12] mixed_qps B=34007.0, L=219787.7, speedup=6.46x, run_time=0.85s
    [RUN 10/12] mixed_qps B=34027.7, L=211233.3, speedup=6.21x, run_time=0.85s
    [RUN 11/12] mixed_qps B=34003.1, L=217489.5, speedup=6.40x, run_time=0.85s
    [RUN 12/12] mixed_qps B=33138.0, L=218500.1, speedup=6.59x, run_time=0.87s

[CONDITION] dist=exponential, n_keys=1000000
  data generated in 0.041s; linear rank-model R^2=0.74965
  build times: B-tree=0.004s, Learned=0.006s
  exactness sanity: True
    [RUN 1/12] mixed_qps B=37214.0, L=237053.3, speedup=6.37x, run_time=0.78s
    [RUN 2/12] mixed_qps B=35580.2, L=237924.3, speedup=6.69x, run_time=0.81s
    [RUN 3/12] mixed_qps B=35351.7, L=232886.6, speedup=6.59x, run_time=0.82s
    [RUN 4/12] mixed_qps B=36945.4, L=235823.5, speedup=6.38x, run_time=0.78s
    [RUN 5/12] mixed_qps B=37117.7, L=237877.0, speedup=6.41x, run_time=0.78s
    [RUN 6/12] mixed_qps B=36447.6, L=240712.8, speedup=6.60x, run_time=0.79s
    [RUN 7/12] mixed_qps B=37057.2, L=239197.9, speedup=6.45x, run_time=0.78s
    [RUN 8/12] mixed_qps B=37160.7, L=239976.9, speedup=6.46x, run_time=0.78s
    [RUN 9/12] mixed_qps B=36846.3, L=237654.9, speedup=6.45x, run_time=0.78s
    [RUN 10/12] mixed_qps B=37262.2, L=240125.8, speedup=6.44x, run_time=0.78s
    [RUN 11/12] mixed_qps B=36005.6, L=228103.2, speedup=6.34x, run_time=0.81s
    [RUN 12/12] mixed_qps B=36527.1, L=239789.0, speedup=6.56x, run_time=0.79s

[CONDITION] dist=exponential, n_keys=10000000
  data generated in 0.413s; linear rank-model R^2=0.74848
  build times: B-tree=0.048s, Learned=0.076s
  exactness sanity: True
    [RUN 1/12] mixed_qps B=33934.7, L=209292.5, speedup=6.17x, run_time=0.86s
    [RUN 2/12] mixed_qps B=33019.9, L=214043.5, speedup=6.48x, run_time=0.88s
    [RUN 3/12] mixed_qps B=32487.1, L=204231.8, speedup=6.29x, run_time=0.89s
    [RUN 4/12] mixed_qps B=33197.3, L=210517.5, speedup=6.34x, run_time=0.87s
    [RUN 5/12] mixed_qps B=34233.2, L=214869.9, speedup=6.28x, run_time=0.85s
    [RUN 6/12] mixed_qps B=33315.1, L=213564.0, speedup=6.41x, run_time=0.87s
    [RUN 7/12] mixed_qps B=33837.6, L=214246.8, speedup=6.33x, run_time=0.86s
    [RUN 8/12] mixed_qps B=34077.4, L=211927.4, speedup=6.22x, run_time=0.85s
    [RUN 9/12] mixed_qps B=33973.6, L=215430.7, speedup=6.34x, run_time=0.85s
    [RUN 10/12] mixed_qps B=33144.3, L=202587.5, speedup=6.11x, run_time=0.88s
    [RUN 11/12] mixed_qps B=33662.6, L=209532.3, speedup=6.22x, run_time=0.86s
    [RUN 12/12] mixed_qps B=33612.5, L=212102.4, speedup=6.31x, run_time=0.86s

[ANALYSIS] Aggregating results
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
from sklearn.linear_model import LinearRegression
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
    """In-memory B-tree with linked leaves for range scans."""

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
            # Important: bisect_left to choose first child with max_key >= key
            idx = bisect.bisect_left(node.keys, key)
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


class LearnedCDFIndex:
    """
    Learned index based on empirical CDF table:
    - 'Training': build bin-wise cumulative offsets from data.
    - Query: map key -> bin via learned scaling, then local binary search in the bin slice.
    """

    def __init__(self, sorted_keys, n_bins=65536):
        self.keys = sorted_keys
        self.n = len(sorted_keys)
        self.n_bins = int(n_bins)

        self.min_k = int(sorted_keys[0])
        self.max_k = int(sorted_keys[-1])
        self.span = max(1, self.max_k - self.min_k + 1)

        shifted = (sorted_keys - self.min_k).astype(np.int64)
        bins = (shifted * self.n_bins) // self.span
        bins = np.clip(bins, 0, self.n_bins - 1)
        counts = np.bincount(bins, minlength=self.n_bins)

        self.offsets = np.empty(self.n_bins + 1, dtype=np.int64)
        self.offsets[0] = 0
        np.cumsum(counts, out=self.offsets[1:])

    def _bin(self, key):
        b = ((int(key) - self.min_k) * self.n_bins) // self.span
        if b < 0:
            return 0
        if b >= self.n_bins:
            return self.n_bins - 1
        return int(b)

    def _lower_bound(self, key):
        b = self._bin(key)
        lo = int(self.offsets[b])
        hi = int(self.offsets[b + 1])
        return lo + int(np.searchsorted(self.keys[lo:hi], key, side="left"))

    def _upper_bound(self, key):
        b = self._bin(key)
        lo = int(self.offsets[b])
        hi = int(self.offsets[b + 1])
        return lo + int(np.searchsorted(self.keys[lo:hi], key, side="right"))

    def range_count(self, low, high):
        return max(0, self._upper_bound(high) - self._lower_bound(low))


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
    norm = (x - x[0]) / (x[-1] - x[0] + 1e-12)

    keys = (norm * 1_000_000_000_000).astype(np.int64)
    keys = np.maximum.accumulate(keys + np.arange(n, dtype=np.int64))
    return keys


def make_range_queries(keys, range_size, n_queries, seed):
    rng = np.random.default_rng(seed)
    starts = rng.integers(0, len(keys) - range_size - 1, size=n_queries)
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


def summarize(values):
    arr = np.asarray(values, dtype=float)
    return {
        "mean": float(np.mean(arr)),
        "std": float(np.std(arr, ddof=1)) if len(arr) > 1 else 0.0,
        "min": float(np.min(arr)),
        "max": float(np.max(arr)),
        "n": int(len(arr)),
    }


def paired_one_sided_test_greater(learned_vals, btree_vals=None, multiplier=1.0):
    a = np.asarray(learned_vals, dtype=float)
    if btree_vals is None:
        d = a
    else:
        d = a - multiplier * np.asarray(btree_vals, dtype=float)

    n = len(d)
    mean_d = float(np.mean(d)) if n > 0 else None
    if n < 2:
        return {
            "n": int(n),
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
        adj = min(1.0, (m - rank) * p_values[idx])
        running_max = max(running_max, adj)
        adjusted[idx] = running_max
    return adjusted.tolist()


def write_progress(base_output, records, range_records, warnings):
    tmp = dict(base_output)
    tmp["warnings"] = warnings
    tmp["progress"] = {
        "completed_mixed_runs": len(records),
        "completed_range_rows": len(range_records),
    }
    safe_json_dump(tmp, OUTPUT_PATH)


warnings = []
deviations = []
dataset_inspection = []
records = []
range_records = []
sanity_checks = []

experiment = {
    "distributions": ["uniform", "normal", "exponential"],
    "dataset_sizes": [1_000_000, 10_000_000],
    "range_sizes": [1, 10, 100, 1000, 10000],
    "iterations_per_condition": 12,
    "queries_per_range_per_iteration": 5000,
    "btree": {"leaf_size": 128, "fanout": 32},
    "learned_index": {
        "type": "learned empirical-CDF table + local binary search",
        "n_bins": 65536,
    },
    "significance_alpha": 0.05,
}

base_output = {
    "dataset_used": "synthetisch: numpy-gegenereerde sleutelverdelingen (uniform, normal, exponential)",
    "experiment": experiment,
    "dataset_inspection": dataset_inspection,
    "results": {},
    "statistical_tests": {},
    "hypothesis_result": {},
    "sanity_checks": sanity_checks,
    "deviations": deviations,
    "warnings": warnings,
}

safe_json_dump(base_output, OUTPUT_PATH)

try:
    print("[START] Synthetic data inspection + benchmark")
    t_global0 = time.perf_counter()

    dists = experiment["distributions"]
    sizes = experiment["dataset_sizes"]
    range_sizes = experiment["range_sizes"]
    iterations = experiment["iterations_per_condition"]
    q_per_range = experiment["queries_per_range_per_iteration"]

    for dist in dists:
        for n_keys in sizes:
            print(f"\n[CONDITION] dist={dist}, n_keys={n_keys}")

            t0 = time.perf_counter()
            keys = generate_synthetic_keys(dist, n_keys, seed=123)
            t_gen = time.perf_counter() - t0

            # Learnability inspection via sampled linear regression (key -> rank)
            sample_idx = np.linspace(0, n_keys - 1, min(100_000, n_keys), dtype=np.int64)
            X = keys[sample_idx].reshape(-1, 1).astype(np.float64)
            y = sample_idx.astype(np.float64)
            linreg = LinearRegression().fit(X, y)
            r2 = float(linreg.score(X, y))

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
                "linear_rank_model_r2": r2,
            }
            dataset_inspection.append(inspection)
            print(f"  data generated in {t_gen:.3f}s; linear rank-model R^2={r2:.5f}")

            t0 = time.perf_counter()
            btree = BTreeIndex(
                keys,
                leaf_size=experiment["btree"]["leaf_size"],
                fanout=experiment["btree"]["fanout"],
            )
            btree_build_s = time.perf_counter() - t0

            t0 = time.perf_counter()
            learned = LearnedCDFIndex(keys, n_bins=experiment["learned_index"]["n_bins"])
            learned_build_s = time.perf_counter() - t0

            print(f"  build times: B-tree={btree_build_s:.3f}s, Learned={learned_build_s:.3f}s")

            # Exactness sanity check
            sample_lows, sample_highs = make_range_queries(keys, 1000, 400, seed=999)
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
                "details": "400 sampled range queries matched NumPy ground truth for both indexes",
            })
            print(f"  exactness sanity: {exact_ok}")

            for run in range(iterations):
                print(f"    [RUN {run + 1}/{iterations}]", end=" ")
                run_t0 = time.perf_counter()

                bt_total_time = 0.0
                li_total_time = 0.0
                total_queries = 0
                bt_checksum_total = 0
                li_checksum_total = 0

                for r in range_sizes:
                    lows, highs = make_range_queries(keys, r, q_per_range, seed=run * 100000 + r)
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
                speedup = learned_mixed_qps / btree_mixed_qps

                records.append({
                    "distribution": dist,
                    "n_keys": int(n_keys),
                    "run": int(run),
                    "queries_total": int(total_queries),
                    "btree_mixed_qps": float(btree_mixed_qps),
                    "learned_mixed_qps": float(learned_mixed_qps),
                    "speedup": float(speedup),
                    "btree_total_seconds": float(bt_total_time),
                    "learned_total_seconds": float(li_total_time),
                    "btree_build_seconds": float(btree_build_s),
                    "learned_build_seconds": float(learned_build_s),
                    "checksums_equal": bool(bt_checksum_total == li_checksum_total),
                })

                run_dt = time.perf_counter() - run_t0
                print(
                    f"mixed_qps B={btree_mixed_qps:.1f}, L={learned_mixed_qps:.1f}, "
                    f"speedup={speedup:.2f}x, run_time={run_dt:.2f}s"
                )

                write_progress(base_output, records, range_records, warnings)

            del keys, btree, learned
            gc.collect()

    # ----- Analysis -----
    print("\n[ANALYSIS] Aggregating results")
    df = pd.DataFrame(records)
    rdf = pd.DataFrame(range_records)

    condition_summaries = []
    cond_thr_pvals = []

    for (dist, n_keys), g in df.groupby(["distribution", "n_keys"], sort=False):
        test_super = paired_one_sided_test_greater(g["learned_mixed_qps"].values, g["btree_mixed_qps"].values, 1.0)
        test_thr = paired_one_sided_test_greater(g["learned_mixed_qps"].values, g["btree_mixed_qps"].values, 9.8)

        condition_summaries.append({
            "distribution": dist,
            "n_keys": int(n_keys),
            "btree_mixed_qps": summarize(g["btree_mixed_qps"].values),
            "learned_mixed_qps": summarize(g["learned_mixed_qps"].values),
            "speedup": summarize(g["speedup"].values),
            "paired_test_learned_greater_btree": test_super,
            "paired_test_learned_greater_9_8x_btree": test_thr,
        })
        cond_thr_pvals.append(test_thr["p_value"])

    # Multiple-comparison correction on condition-level threshold tests
    holm_adj = holm_correction(cond_thr_pvals)
    for i, adj in enumerate(holm_adj):
        condition_summaries[i]["paired_test_learned_greater_9_8x_btree"]["holm_adjusted_p_value"] = float(adj)
        condition_summaries[i]["paired_test_learned_greater_9_8x_btree"]["reject_h0_alpha_0_05_after_holm"] = bool(adj < 0.05)

    overall_super = paired_one_sided_test_greater(df["learned_mixed_qps"].values, df["btree_mixed_qps"].values, 1.0)
    overall_thr = paired_one_sided_test_greater(df["learned_mixed_qps"].values, df["btree_mixed_qps"].values, 9.8)

    # Per-range summaries
    per_range_summary = []
    for (dist, n_keys, r), g in rdf.groupby(["distribution", "n_keys", "range_size"], sort=False):
        per_range_summary.append({
            "distribution": dist,
            "n_keys": int(n_keys),
            "range_size": int(r),
            "btree_qps": summarize(g["btree_qps"].values),
            "learned_qps": summarize(g["learned_qps"].values),
            "speedup": summarize(g["speedup"].values),
        })

    # ----- Step 7: integrity validation including explicit literature baseline comparison -----
    range_means = rdf.groupby(["distribution", "n_keys", "range_size"])[["btree_qps", "learned_qps"]].mean().reset_index()

    btree_drop_per_condition = []
    for (dist, n_keys), g in range_means.groupby(["distribution", "n_keys"]):
        q_small = float(g.loc[g["range_size"] == min(range_sizes), "btree_qps"].iloc[0])
        q_large = float(g.loc[g["range_size"] == max(range_sizes), "btree_qps"].iloc[0])
        btree_drop_per_condition.append({
            "distribution": dist,
            "n_keys": int(n_keys),
            "btree_qps_range1": q_small,
            "btree_qps_range10000": q_large,
            "range1_greater_than_range10000": bool(q_small > q_large),
        })

    btree_range_behavior_ok = bool(all(x["range1_greater_than_range10000"] for x in btree_drop_per_condition))
    checksum_ok = bool(df["checksums_equal"].all())

    # Explicit literature baseline check (as requested in quality feedback)
    # We compare our measured B-tree point-lookup throughput with a native-system reference scale.
    literature_reference = {
        "source_note": (
            "Systems literature (including learned-index benchmarking papers such as Wu et al., 2021) "
            "typically reports native C/C++ in-memory B-tree point lookup in the million-QPS scale "
            "(hardware/implementation dependent)."
        ),
        "native_btree_point_lookup_qps_lower_bound_reference": 1_000_000,
    }

    measured_btree_point_qps = float(rdf.loc[rdf["range_size"] == 1, "btree_qps"].mean())
    measured_btree_large_range_qps = float(rdf.loc[rdf["range_size"] == 10000, "btree_qps"].mean())
    native_level_match = bool(measured_btree_point_qps >= literature_reference["native_btree_point_lookup_qps_lower_bound_reference"])

    # We treat behavioral alignment as the core integrity criterion; absolute native-level matching is reported explicitly.
    literature_behavior_alignment = bool(
        btree_range_behavior_ok and measured_btree_point_qps > 50_000 and measured_btree_large_range_qps > 1_000
    )

    sanity_checks.extend([
        {
            "name": "checksum_consistency_all_runs",
            "passes": checksum_ok,
            "details": "B-tree and learned index produced identical aggregate result counts per run",
        },
        {
            "name": "btree_expected_range_behavior",
            "passes": btree_range_behavior_ok,
            "details": "For every condition, B-tree QPS(range_size=1) > QPS(range_size=10000)",
            "per_condition": btree_drop_per_condition,
        },
        {
            "name": "btree_nontrivial_python_baseline",
            "passes": bool(measured_btree_point_qps > 50_000),
            "details": {
                "mean_point_lookup_qps": measured_btree_point_qps,
                "criterion": "> 50k QPS in this CPU-bound Python setup",
            },
        },
        {
            "name": "literature_baseline_check_executed",
            "passes": literature_behavior_alignment,
            "details": {
                "literature_reference": literature_reference,
                "measured_btree_point_lookup_qps": measured_btree_point_qps,
                "measured_btree_large_range_qps": measured_btree_large_range_qps,
                "native_level_match": native_level_match,
                "interpretation": (
                    "Behavioral trend aligns with literature expectations (throughput drops for large ranges); "
                    "absolute native-level QPS match is not expected for pure Python implementation."
                ),
            },
        },
        {
            "name": "learned_faster_than_btree_overall_mean",
            "passes": bool(float(np.mean(df["learned_mixed_qps"])) > float(np.mean(df["btree_mixed_qps"]))),
            "details": "Mean mixed-workload throughput of learned index exceeds B-tree",
        },
    ])

    all_sanity_pass = bool(all(x.get("passes", False) for x in sanity_checks))

    # Hypothesis evaluation (kept separate from sanity checks so validity is not conflated with outcome)
    threshold_supported = bool(
        overall_thr["p_value"] is not None
        and overall_thr["p_value"] < experiment["significance_alpha"]
        and overall_thr["mean_diff"] > 0
    )

    if not native_level_match:
        warnings.append(
            "Absolute B-tree point-lookup throughput is below native C/C++ literature levels; this benchmark uses a pure Python B-tree. "
            "Interpretation should focus on controlled relative comparison trends rather than absolute production-engine throughput."
        )

    warnings.append(
        "Only synthetic key distributions were used; generalization to real workloads with updates, cache effects, and concurrency is limited."
    )
    warnings.append(
        "One learned-index family (empirical CDF table) was evaluated; results may differ for other learned-index architectures."
    )

    results = {
        "mixed_workload_per_run": records,
        "range_level_per_run": range_records,
        "condition_summaries": condition_summaries,
        "overall_summary": {
            "btree_mixed_qps": summarize(df["btree_mixed_qps"].values),
            "learned_mixed_qps": summarize(df["learned_mixed_qps"].values),
            "speedup": summarize(df["speedup"].values),
        },
        "per_range_summary": per_range_summary,
        "integrity_validation": {
            "literature_baseline_comparison": {
                "reference": literature_reference,
                "measured_btree_point_lookup_qps": measured_btree_point_qps,
                "native_level_match": native_level_match,
                "behavioral_alignment_pass": literature_behavior_alignment,
            }
        },
    }

    statistical_tests = {
        "overall_learned_greater_btree": overall_super,
        "overall_learned_greater_9_8x_btree": overall_thr,
        "multiple_comparison_correction": "Holm correction applied to condition-level 9.8x threshold tests",
    }

    hypothesis_result = {
        "supported": threshold_supported,
        "criterion": "one-sided paired t-test on (learned - 9.8*btree): p<0.05 and mean_diff>0",
        "research_question_answer": "yes" if threshold_supported else "no",
        "sanity_valid": all_sanity_pass,
    }

    # Plot
    try:
        fig, axes = plt.subplots(1, 2, figsize=(14, 5))

        cond_df = df.copy()
        cond_df["condition"] = cond_df["distribution"] + "-" + (cond_df["n_keys"] // 1_000_000).astype(str) + "M"

        means = cond_df.groupby("condition")[["btree_mixed_qps", "learned_mixed_qps"]].mean()
        x = np.arange(len(means))
        w = 0.36
        axes[0].bar(x - w / 2, means["btree_mixed_qps"].values, width=w, label="B-tree")
        axes[0].bar(x + w / 2, means["learned_mixed_qps"].values, width=w, label="Learned CDF index")
        axes[0].set_xticks(x)
        axes[0].set_xticklabels(means.index.tolist(), rotation=30, ha="right")
        axes[0].set_ylabel("Queries per second (mixed workload)")
        axes[0].set_title("Throughput per condition")
        axes[0].legend()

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
        "runtime_seconds": float(time.perf_counter() - t_global0),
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
            "research_question_answer": "inconclusive_due_runtime_error",
            "sanity_valid": False,
        },
        "sanity_checks": sanity_checks,
        "deviations": deviations,
        "warnings": warnings,
    }
    safe_json_dump(fallback, OUTPUT_PATH)
    print("[ERROR] Fallback output.json written")

```
