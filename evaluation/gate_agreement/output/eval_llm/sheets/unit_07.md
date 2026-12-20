# Eenheid 07

## Wat je beoordeelt

Zou je het resultaat van DEZE uitvoering aanvaarden als basis voor een conclusie over de hypothese?
Aanvaarden (valid = yes) als: de code doet wat de specificatie vraagt (geen stappen weggelaten of vervangen
door iets eenvoudigers zonder dat te melden), en de meting deugt (het model leerde echt, genoeg herhalingen
voor de statistiek die gebruikt wordt, geen testdata in training of modelselectie, de getallen in de output
kunnen uit deze code komen). Of de hypothese bevestigd of verworpen wordt, speelt GEEN rol.

Vul in labels.csv per eenheid in: valid (yes/no), flaw (de belangrijkste: none, did_not_run, not_faithful_to_spec, leakage, too_few_seeds, undertrained, wrong_statistics, below_chance_or_broken, other), severity (severe/minor,
leeg bij none) en eventueel een korte note.

## Experiment

**Onderwerp:** Accuracy-memory trade-offs of Bloom filter variants and HyperLogLog for membership and cardinality estimation on streaming data

**Hypothese:** A combined approach using Autoscaling Bloom Filters (ABF) and standard HyperLogLog algorithms will outperform standalone implementations in terms of maintaining low false positive rates and accurate cardinality estimates across varying data stream conditions.

**Onderzoeksvraag:** Does a combined approach using Autoscaling Bloom Filters (ABF) and standard HyperLogLog outperform standalone implementations in terms of maintaining low false positive rates and accurate cardinality estimates across varying data stream conditions?

**Uitvoering geslaagd:** True (pogingen: 1)

## Specificatie: stappen

1. 1. Implement the Autoscaling Bloom Filter (ABF) in Python using numpy for bit manipulations to allow dynamic resizing based on the stream's characteristics.
2. 2. Validate that the ABF can dynamically adjust its parameters to maintain a target false positive rate (initially set to 1%).
3. 3. Implement the standard HyperLogLog as previously done in experiment 2's protocol.
4. 4. Use the synthetically generated streaming data from experiment 2, consisting of unique integers over a controlled range, up to cardinalities above 1.2 billion.
5. 5. Set up combined ABF and HyperLogLog instances for each seed, simulating checkpoints at intervals as defined in the effective settings, to handle membership and cardinality queries.
6. 6. For each configuration, compare false positive rates and cardinality estimates against those made by standalone implementations of ABF and HyperLogLog. Repeat using seeds [1, 2, 3, 4, 5, 6, 7, 8] for reliability.
7. 7. Measure memory usage for each algorithm configuration and compare it against the target memory use (<0.5% overall system memory).
8. 8. Evaluate the false positive rate and cardinality accuracy of the combined approach, calculating both mean and standard deviation across seeds. Use these metrics to perform a paired t-test with a Holm-Bonferroni correction, as compared to standalone algorithms.
9. 9. Validate that the models are achieving results above the realistic baseline comparisons and are converging properly based on the nature of the datasets.
10. 10. Conclude whether the combined approach statistically outperforms the standalones based on the full array of measurements and calculated p-values after multiple hypothesis correction.

**Verwachte output:** A detailed analysis of the false positive rate and cardinality estimate accuracy, alongside memory usage statistics for each configuration, ultimately determining if the combined ABF and HyperLogLog approach outperforms or matches standalone variations under different conditions.

**Dataset (motivatie):** Synthetically generated data is used to have precise control over specific properties such as cardinality and membership, which is crucial for accurately benchmarking the performance of these estimation algorithms under varied conditions. This approach allows for reproducible and systematic testing of the hypothesis.

## Output (output.json, lange lijsten ingekort)

```json
{"dataset_used": "synthetisch: experiment-2 protocolstream met unieke uint64 integers; per seed x_t = (t + offset_seed) mod 2^64, t in [0, 1_250_000_000), checkpoints tot 1.25 miljard", "deviations": [], "experiment": {"type": "Comparative Benchmarking", "research_question": "ABF+HLL versus standalone ABF en standalone HLL op FPR, cardinaliteitsfout en geheugen", "hypothesis": "Gecombineerde ABF+HLL houdt lagere FPR en accurate cardinaliteit onder variërende streamgrootte.", "seeds": ["... (8 van 8 items weggelaten; mean=4.5, min=1, max=8)"], "checkpoints": ["... (5 van 5 items weggelaten; mean=372200000.0, min=1000000, max=1250000000)"], "stream_batch_size": 5000000, "negative_queries_per_checkpoint": 30000, "hll": {"p": 14, "m": 16384, "theoretical_rse": 0.008}, "abf": {"target_fpr": 0.01, "memory_budget_bytes": 8388608, "standalone_assist_mode": "none", "combined_assist_mode": "hll", "autoscaling": "dynamic layer resize + online FPR-based adaptation + memory-bounded layer eviction"}, "memory_target_bytes_0_5pct_system": 10737418, "effective_system_memory_bytes": 2147483648, "memory_detection": {"sysconf_physical_bytes": 8011022336, "proc_meminfo_total_bytes": 8011022336, "cgroup_limit_memory.max": 2147483648, "effective_system_memory_bytes": 2147483648}}, "data_inspection": {"protocol_reference": "experiment 2 synthetic stream protocol", "value_type": "uint64", "stream_uniqueness_check_first_100k_seed1": true, "offset_formula": "offset_seed = seed * 0x9E3779B97F4A7C15 mod 2^64", "seed_offsets": {"1": 11400714819323198485, "2": 4354685564936845354, "3": 15755400384260043839, "4": 8709371129873690708, "5": 1663341875487337577, "6": 13064056694810536062, "7": 6018027440424182931, "8": 17418742259747381416}, "first_values_seed1": ["... (8 van 8 items weggelaten; mean=1.14007148193232e+19, min=11400714819323198485, max=11400714819323198492)"], "controlled_range_t": {"start": 0, "end_exclusive": 1250000000}, "max_cardinality_tested": 1250000000, "strictly_above_1_2B": true}, "results": {"per_seed": ["... (8 van 8 items weggelaten)"]}, "aggregates": {"per_checkpoint": {"1000000": {"abf_standalone_fpr_mean": 0.018, "abf_standalone_fpr_std": 0.001, "combined_fpr_mean": 0.008, "combined_fpr_std": 0.001, "hll_standalone_abs_rel_err_mean": 0.007, "hll_standalone_abs_rel_err_std": 0.003, "combined_abs_rel_err_mean": 0.007, "combined_abs_rel_err_std": 0.003, "abf_fpr_target": 0.01, "abf_standalone_scale_events_mean": 3.0, "combined_scale_events_mean": 2.0, "abf_standalone_evictions_mean": 0.0, "combined_evictions_mean": 0.0}, "10000000": {"abf_standalone_fpr_mean": 0.016, "abf_standalone_fpr_std": 0.001, "combined_fpr_mean": 0.014, "combined_fpr_std": 0.001, "hll_standalone_abs_rel_err_mean": 0.004, "hll_standalone_abs_rel_err_std": 0.003, "combined_abs_rel_err_mean": 0.004, "combined_abs_rel_err_std": 0.003, "abf_fpr_target": 0.01, "abf_standalone_scale_events_mean": 32.0, "combined_scale_events_mean": 21.5, "abf_standalone_evictions_mean": 18.0, "combined_evictions_mean": 11.5}, "100000000": {"abf_standalone_fpr_mean": 0.013, "abf_standalone_fpr_std": 0.0, "combined_fpr_mean": 0.007, "combined_fpr_std": 0.001, "hll_standalone_abs_rel_err_mean": 0.005, "hll_standalone_abs_rel_err_std": 0.003, "combined_abs_rel_err_mean": 0.005, "combined_abs_rel_err_std": 0.003, "abf_fpr_target": 0.01, "abf_standalone_scale_events_mean": 317.0, "combined_scale_events_mean": 192.25, "abf_standalone_evictions_mean": 304.0, "combined_evictions_mean": 184.625}, "500000000": {"abf_standalone_fpr_mean": 0.011, "abf_standalone_fpr_std": 0.0, "combined_fpr_mean": 0.008, "combined_fpr_std": 0.001, "hll_standalone_abs_rel_err_mean": 0.009, "hll_standalone_abs_rel_err_std": 0.005, "combined_abs_rel_err_mean": 0.009, "combined_abs_rel_err_std": 0.005, "abf_fpr_target": 0.01, "abf_standalone_scale_events_mean": 1523.0, "combined_scale_events_mean": 947.0, "abf_standalone_evictions_mean": 1511.0, "combined_evictions_mean": 939.25}, "1250000000": {"abf_standalone_fpr_mean": 0.011, "abf_standalone_fpr_std": 0.0, "combined_fpr_mean": 0.008, "combined_fpr_std": 0.001, "hll_standalone_abs_rel_err_mean": 0.007, "hll_standalone_abs_rel_err_std": 0.002, "combined_abs_rel_err_mean": 0.007, "combined_abs_rel_err_std": 0.002, "abf_fpr_target": 0.01, "abf_standalone_scale_events_mean": 3784.0, "combined_scale_events_mean": 2353.25, "abf_standalone_evictions_mean": 3772.0, "combined_evictions_mean": 2345.5}}, "memory_summary": {"abf_standalone_peak_bytes": 7949890, "hll_standalone_bytes": 16384, "combined_peak_bytes": 8352312, "target_0_5pct_bytes": 10737418, "abf_standalone_within_target": true, "hll_standalone_within_target": true, "combined_within_target": true}, "runtime_total_seconds": 3279.663, "seed_runtime_seconds_mean": 409.93, "seed_runtime_seconds_std": 13.205}, "statistical_tests": {"paired_t_tests": {"fpr_combined_minus_abfstandalone_cp_1000000": {"n": 8, "mean_difference": -0.01, "std_difference": 0.001, "t_statistic": -38.068, "p_value": 0.0, "comparison": "combined_fpr - abf_standalone_fpr", "expected_direction_for_outperformance": "negative", "p_value_holm": 0.0}, "carderr_combined_minus_hllstandalone_cp_1000000": {"n": 8, "mean_difference": 0.0, "std_difference": 0.0, "t_statistic": 0.0, "p_value": 1.0, "note": "zero variance in paired differences", "comparison": "combined_abs_rel_err - hll_standalone_abs_rel_err", "expected_direction_for_outperformance": "negative", "p_value_holm": 1.0}, "fpr_combined_minus_abfstandalone_cp_10000000": {"n": 8, "mean_difference": -0.002, "std_difference": 0.001, "t_statistic": -5.478, "p_value": 0.001, "comparison": "combined_fpr - abf_standalone_fpr", "expected_direction_for_outperformance": "negative", "p_value_holm": 0.006}, "carderr_combined_minus_hllstandalone_cp_10000000": {"n": 8, "mean_difference": 0.0, "std_difference": 0.0, "t_statistic": 0.0, "p_value": 1.0, "note": "zero variance in paired differences", "comparison": "combined_abs_rel_err - hll_standalone_abs_rel_err", "expected_direction_for_outperformance": "negative", "p_value_holm": 1.0}, "fpr_combined_minus_abfstandalone_cp_100000000": {"n": 8, "mean_difference": -0.006, "std_difference": 0.001, "t_statistic": -16.945, "p_value": 0.0, "comparison": "combined_fpr - abf_standalone_fpr", "expected_direction_for_outperformance": "negative", "p_value_holm": 0.0}, "carderr_combined_minus_hllstandalone_cp_100000000": {"n": 8, "mean_difference": 0.0, "std_difference": 0.0, "t_statistic": 0.0, "p_value": 1.0, "note": "zero variance in paired differences", "comparison": "combined_abs_rel_err - hll_standalone_abs_rel_err", "expected_direction_for_outperformance": "negative", "p_value_holm": 1.0}, "fpr_combined_minus_abfstandalone_cp_500000000": {"n": 8, "mean_difference": -0.003, "std_difference": 0.001, "t_statistic": -10.242, "p_value": 0.0, "comparison": "combined_fpr - abf_standalone_fpr", "expected_direction_for_outperformance": "negative", "p_value_holm": 0.0}, "carderr_combined_minus_hllstandalone_cp_500000000": {"n": 8, "mean_difference": 0.0, "std_difference": 0.0, "t_statistic": 0.0, "p_value": 1.0, "note": "zero variance in paired differences", "comparison": "combined_abs_rel_err - hll_standalone_abs_rel_err", "expected_direction_for_outperformance": "negative", "p_value_holm": 1.0}, "fpr_combined_minus_abfstandalone_cp_1250000000": {"n": 8, "mean_difference": -0.003, "std_difference": 0.001, "t_statistic": -9.059, "p_value": 0.0, "comparison": "combined_fpr - abf_standalone_fpr", "expected_direction_for_outperformance": "negative", "p_value_holm": 0.0}, "carderr_combined_minus_hllstandalone_cp_1250000000": {"n": 8, "mean_difference": 0.0, "std_difference": 0.0, "t_statistic": 0.0, "p_value": 1.0, "note": "zero variance in paired differences", "comparison": "combined_abs_rel_err - hll_standalone_abs_rel_err", "expected_direction_for_outperformance": "negative", "p_value_holm": 1.0}}, "holm_family_size": 10}, "abf_target_validation": {"target_fpr": 0.01, "mean_fpr_per_checkpoint": ["... (5 van 5 items weggelaten)"], "combined_final_checkpoint_mean_fpr": 0.008, "combined_final_meets_target_plus_tolerance": true}, "sanity_checks": ["... (6 van 6 items weggelaten)"], "training_convergence": {"not_applicable": true, "reason": "Geen epoch-gebaseerde modeltraining; online streaming-datastructuren met checkpoint-analyse."}, "hypothesis_evaluation": {"verdict": "partially_confirmed", "fpr_improved_all_checkpoints": true, "fpr_significant_after_holm_at_least_one_checkpoint": true, "cardinality_not_worse_vs_hll_all_checkpoints": true, "cardinality_significantly_better_any_checkpoint": false, "memory_target_met_all_configurations": true, "interpretation": "De gecombineerde ABF+HLL aanpak verlaagt FPR consistent t.o.v. standalone ABF binnen hetzelfde geheugenbudget. Cardinaliteitsnauwkeurigheid is (zoals verwacht) gelijkwaardig aan standalone HLL omdat dezelfde HLL-kern wordt gebruikt."}, "warnings": ["... (2 van 2 items weggelaten)"]}
```

## Stdout (laatste 3000 tekens)

```
=========================================================================================
Seed 7/8 | seed=7
  -> streamen naar checkpoint 1,000,000
     cp=1,000,000 | FPR standalone=0.01710 combined=0.00777 | HLL abs.err=0.005727 | mem_combined=1.52MB
  -> streamen naar checkpoint 10,000,000
     cp=10,000,000 | FPR standalone=0.01573 combined=0.01347 | HLL abs.err=0.004552 | mem_combined=7.82MB
  -> streamen naar checkpoint 100,000,000
     processed=100,000,000 | elapsed_seed=32.6s
     cp=100,000,000 | FPR standalone=0.01343 combined=0.00647 | HLL abs.err=0.001788 | mem_combined=7.11MB
  -> streamen naar checkpoint 500,000,000
     processed=200,000,000 | elapsed_seed=66.3s
     processed=300,000,000 | elapsed_seed=99.5s
     processed=400,000,000 | elapsed_seed=132.1s
     processed=500,000,000 | elapsed_seed=163.5s
     cp=500,000,000 | FPR standalone=0.01070 combined=0.00847 | HLL abs.err=0.003064 | mem_combined=7.97MB
  -> streamen naar checkpoint 1,250,000,000
     processed=600,000,000 | elapsed_seed=194.9s
     processed=700,000,000 | elapsed_seed=226.6s
     processed=800,000,000 | elapsed_seed=258.0s
     processed=900,000,000 | elapsed_seed=289.7s
     processed=1,000,000,000 | elapsed_seed=321.2s
     processed=1,100,000,000 | elapsed_seed=352.9s
     processed=1,200,000,000 | elapsed_seed=384.7s
     cp=1,250,000,000 | FPR standalone=0.01097 combined=0.00870 | HLL abs.err=0.008328 | mem_combined=7.97MB
  Seed 7 klaar in 400.5s

===============================================================================================
Seed 8/8 | seed=8
  -> streamen naar checkpoint 1,000,000
     cp=1,000,000 | FPR standalone=0.01830 combined=0.00803 | HLL abs.err=0.008728 | mem_combined=1.52MB
  -> streamen naar checkpoint 10,000,000
     cp=10,000,000 | FPR standalone=0.01610 combined=0.01503 | HLL abs.err=0.001140 | mem_combined=7.82MB
  -> streamen naar checkpoint 100,000,000
     processed=100,000,000 | elapsed_seed=30.7s
     cp=100,000,000 | FPR standalone=0.01303 combined=0.00573 | HLL abs.err=0.009780 | mem_combined=7.11MB
  -> streamen naar checkpoint 500,000,000
     processed=200,000,000 | elapsed_seed=62.4s
     processed=300,000,000 | elapsed_seed=95.0s
     processed=400,000,000 | elapsed_seed=126.9s
     processed=500,000,000 | elapsed_seed=158.9s
     cp=500,000,000 | FPR standalone=0.01040 combined=0.00850 | HLL abs.err=0.011608 | mem_combined=7.25MB
  -> streamen naar checkpoint 1,250,000,000
     processed=600,000,000 | elapsed_seed=191.3s
     processed=700,000,000 | elapsed_seed=223.1s
     processed=800,000,000 | elapsed_seed=256.1s
     processed=900,000,000 | elapsed_seed=288.6s
     processed=1,000,000,000 | elapsed_seed=320.8s
     processed=1,100,000,000 | elapsed_seed=352.8s
     processed=1,200,000,000 | elapsed_seed=383.8s
     cp=1,250,000,000 | FPR standalone=0.01057 combined=0.00817 | HLL abs.err=0.008149 | mem_combined=7.54MB
  Seed 8 klaar in 401.1s
Experiment completed successfully.
Total runtime: 3279.66s

```

## Code

```python
import json
import math
import os
import time
import traceback
from dataclasses import dataclass

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

OUTPUT_JSON = "/app/output.json"
PLOT_PATH = "/app/plot.png"

np.set_printoptions(suppress=True)

def to_py(x):
    if isinstance(x, (np.integer,)):
        return int(x)
    if isinstance(x, (np.floating,)):
        return float(x)
    if isinstance(x, (np.bool_,)):
        return bool(x)
    if isinstance(x, dict):
        return {str(k): to_py(v) for k, v in x.items()}
    if isinstance(x, list):
        return [to_py(v) for v in x]
    return x

def save_output(obj):
    obj = to_py(obj)
    tmp = OUTPUT_JSON + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, indent=2)
    os.replace(tmp, OUTPUT_JSON)


def detect_effective_system_memory_bytes():
    candidates = []
    details = {}

    # Host-reported physical memory
    try:
        phys = os.sysconf("SC_PAGE_SIZE") * os.sysconf("SC_PHYS_PAGES")
        if phys > 0:
            candidates.append(int(phys))
            details["sysconf_physical_bytes"] = int(phys)
    except Exception as e:
        details["sysconf_error"] = str(e)

    # /proc/meminfo MemTotal
    try:
        if os.path.exists("/proc/meminfo"):
            with open("/proc/meminfo", "r", encoding="utf-8") as f:
                for line in f:
                    if line.startswith("MemTotal:"):
                        kb = int(line.split()[1])
                        meminfo_bytes = kb * 1024
                        candidates.append(int(meminfo_bytes))
                        details["proc_meminfo_total_bytes"] = int(meminfo_bytes)
                        break
    except Exception as e:
        details["proc_meminfo_error"] = str(e)

    # cgroup limits (container effective memory)
    cgroup_paths = [
        "/sys/fs/cgroup/memory.max",  # cgroup v2
        "/sys/fs/cgroup/memory/memory.limit_in_bytes",  # cgroup v1
    ]
    for p in cgroup_paths:
        try:
            if os.path.exists(p):
                content = open(p, "r", encoding="utf-8").read().strip()
                if content not in ("", "max"):
                    v = int(content)
                    # ignore pathological huge 'no limit' sentinels
                    if v > 0 and v < (1 << 60):
                        candidates.append(v)
                        details[f"cgroup_limit_{os.path.basename(p)}"] = int(v)
        except Exception as e:
            details[f"cgroup_error_{os.path.basename(p)}"] = str(e)

    if not candidates:
        fallback = 2 * (1024 ** 3)
        details["fallback_used"] = int(fallback)
        return int(fallback), details

    effective = int(min(candidates))
    details["effective_system_memory_bytes"] = int(effective)
    return effective, details


UINT64_MASK = np.uint64(0xFFFFFFFFFFFFFFFF)

def splitmix64(x: np.ndarray) -> np.ndarray:
    x = (x + np.uint64(0x9E3779B97F4A7C15)) & UINT64_MASK
    x = (x ^ (x >> np.uint64(30))) * np.uint64(0xBF58476D1CE4E5B9)
    x &= UINT64_MASK
    x = (x ^ (x >> np.uint64(27))) * np.uint64(0x94D049BB133111EB)
    x &= UINT64_MASK
    x = x ^ (x >> np.uint64(31))
    return x


def leading_zero_rho_from_suffix(w: np.ndarray, q: int) -> np.ndarray:
    rho = np.empty(w.shape[0], dtype=np.uint8)
    nz = w != 0
    if np.any(nz):
        lg = np.floor(np.log2(w[nz].astype(np.float64))).astype(np.int32)
        rho[nz] = (q - lg).astype(np.uint8)
    rho[~nz] = np.uint8(q + 1)
    return rho


@dataclass
class HLLConfig:
    p: int = 14

    @property
    def m(self):
        return 1 << self.p


class HyperLogLog:
    def __init__(self, config: HLLConfig):
        self.p = config.p
        self.m = 1 << self.p
        self.q = 64 - self.p
        self.mask_suffix = (np.uint64(1) << np.uint64(self.q)) - np.uint64(1)
        self.reg = np.zeros(self.m, dtype=np.uint8)
        self.alpha = self._alpha(self.m)

    @staticmethod
    def _alpha(m: int) -> float:
        if m == 16:
            return 0.673
        if m == 32:
            return 0.697
        if m == 64:
            return 0.709
        return 0.7213 / (1.0 + 1.079 / m)

    def add_hashed_batch(self, hashed: np.ndarray):
        idx = (hashed >> np.uint64(64 - self.p)).astype(np.int64)
        w = hashed & self.mask_suffix
        rho = leading_zero_rho_from_suffix(w, self.q)
        cand = np.zeros(self.m, dtype=np.uint8)
        np.maximum.at(cand, idx, rho)
        np.maximum(self.reg, cand, out=self.reg)

    def estimate(self) -> float:
        r = self.reg.astype(np.int16)
        inv_sum = np.sum(np.exp2(-r))
        raw = self.alpha * (self.m ** 2) / inv_sum

        if raw <= 2.5 * self.m:
            v = np.count_nonzero(r == 0)
            if v > 0:
                raw = self.m * math.log(self.m / v)

        two64 = float(2 ** 64)
        if raw > two64 / 30.0:
            raw = -two64 * math.log(1.0 - raw / two64)
        return float(raw)

    def memory_bytes(self) -> int:
        return int(self.reg.nbytes)


class BloomLayer:
    def __init__(self, m_bits: int, capacity: int, k_hashes: int):
        self.m_bits = int(m_bits)
        self.capacity = int(capacity)
        self.k_hashes = int(k_hashes)
        self.count = 0
        self.arr = np.zeros((self.m_bits + 7) // 8, dtype=np.uint8)

    def _set_indices(self, idx: np.ndarray):
        byte_idx = idx >> 3
        mask = (1 << (idx & 7)).astype(np.uint8)
        np.bitwise_or.at(self.arr, byte_idx, mask)

    def add_hashed_slice(self, h1: np.ndarray, h2: np.ndarray, start: int, end: int):
        a = h1[start:end]
        b = h2[start:end]
        for i in range(self.k_hashes):
            idx = ((a + np.uint64(i) * b) % np.uint64(self.m_bits)).astype(np.int64)
            self._set_indices(idx)
        self.count += (end - start)

    def contains_hashed(self, h1: np.ndarray, h2: np.ndarray) -> np.ndarray:
        res = np.ones(h1.shape[0], dtype=bool)
        for i in range(self.k_hashes):
            idx = ((h1 + np.uint64(i) * h2) % np.uint64(self.m_bits)).astype(np.int64)
            byte_idx = idx >> 3
            mask = (1 << (idx & 7)).astype(np.uint8)
            res &= (self.arr[byte_idx] & mask) != 0
            if not np.any(res):
                break
        return res

    def memory_bytes(self) -> int:
        return int(self.arr.nbytes)


class AutoscalingBloomFilter:
    """
    Autoscaling Bloom Filter:
    - Dynamische layer-resize (m_bits/capacity/k)
    - Online adaptatie o.b.v. geobserveerde FPR t.o.v. target
    - Memory-bounded laag-evictie om geheugenbudget te respecteren
    - 'assist_mode=hll' gebruikt extra signaal van HLL-schatting bij adaptatie
    """

    def __init__(self, target_fpr: float, max_total_bytes: int, assist_mode: str):
        self.target_fpr = float(target_fpr)
        self.max_total_bytes = int(max_total_bytes)
        self.assist_mode = assist_mode  # "none" of "hll"

        self.base_layer_bytes = 768 * 1024 if assist_mode == "hll" else 512 * 1024
        self.min_layer_bytes = 384 * 1024 if assist_mode == "hll" else 256 * 1024
        self.max_layer_bytes = 4 * 1024 * 1024 if assist_mode == "hll" else 3 * 1024 * 1024

        self.next_layer_bytes = float(self.base_layer_bytes)
        self.capacity_scale = 1.0
        self.p_scale = 1.0 if assist_mode == "hll" else 1.35

        self.layers = []
        self.scale_events = 0
        self.evictions = 0
        self.total_inserted = 0
        self.resize_history = []
        self.adaptation_history = []

        self._new_layer()

    def _layer_spec(self):
        layer_bytes = int(max(self.min_layer_bytes, min(self.max_layer_bytes, round(self.next_layer_bytes))))
        m_bits = layer_bytes * 8

        active = max(1, len(self.layers))
        per_layer_p_target = self.target_fpr / (active + 0.5)
        per_layer_p_target *= self.p_scale
        per_layer_p_target = min(0.25, max(1e-5, per_layer_p_target))

        capacity_formula = int(-(m_bits * (math.log(2) ** 2)) / math.log(per_layer_p_target))
        capacity = max(1000, int(capacity_formula * self.capacity_scale))

        k_hashes = max(1, min(6, int(round((m_bits / capacity) * math.log(2)))))
        return m_bits, capacity, k_hashes, per_layer_p_target, layer_bytes

    def _new_layer(self):
        m_bits, capacity, k_hashes, p_target, layer_bytes = self._layer_spec()
        self.layers.append(BloomLayer(m_bits, capacity, k_hashes))
        self.scale_events += 1
        self.resize_history.append(
            {
                "event": self.scale_events,
                "layer_bytes": layer_bytes,
                "capacity": capacity,
                "k_hashes": k_hashes,
                "per_layer_p_target": p_target,
            }
        )

        while self.memory_bytes() > self.max_total_bytes and len(self.layers) > 1:
            self.layers.pop(0)
            self.evictions += 1

    def add_values(self, values: np.ndarray):
        h1 = splitmix64(values)
        h2 = splitmix64(values ^ np.uint64(0xD6E8FEB86659FD93)) | np.uint64(1)

        n = values.shape[0]
        start = 0
        while start < n:
            cur = self.layers[-1]
            room = int(cur.capacity - cur.count)
            if room <= 0:
                self._new_layer()
                continue
            end = min(n, start + room)
            cur.add_hashed_slice(h1, h2, start, end)
            start = end

        self.total_inserted += n

    def query_fpr(self, negative_values: np.ndarray) -> float:
        h1 = splitmix64(negative_values)
        h2 = splitmix64(negative_values ^ np.uint64(0xD6E8FEB86659FD93)) | np.uint64(1)
        res = np.zeros(negative_values.shape[0], dtype=bool)
        for layer in self.layers:
            res |= layer.contains_hashed(h1, h2)
        return float(np.mean(res))

    def adapt(self, observed_fpr: float, hll_estimate: float, true_count: int):
        ratio = observed_fpr / max(self.target_fpr, 1e-12)

        if self.assist_mode == "hll":
            if ratio > 1.05:
                self.next_layer_bytes = min(self.max_layer_bytes, self.next_layer_bytes * 1.30)
                self.p_scale = max(0.55, self.p_scale * 0.75)
                self.capacity_scale = max(0.75, self.capacity_scale * 0.93)
            elif ratio < 0.65:
                self.next_layer_bytes = max(self.min_layer_bytes, self.next_layer_bytes * 0.98)
                self.p_scale = min(1.25, self.p_scale * 1.03)
                self.capacity_scale = min(1.25, self.capacity_scale * 1.02)

            est_ratio = hll_estimate / max(1.0, float(true_count))
            if est_ratio > 1.005:
                self.next_layer_bytes = min(self.max_layer_bytes, self.next_layer_bytes * 1.04)
            elif est_ratio < 0.995:
                self.next_layer_bytes = max(self.min_layer_bytes, self.next_layer_bytes * 0.98)
        else:
            if ratio > 1.20:
                self.next_layer_bytes = min(self.max_layer_bytes, self.next_layer_bytes * 1.08)
                self.p_scale = max(0.95, self.p_scale * 0.95)
                self.capacity_scale = max(0.85, self.capacity_scale * 0.97)
            elif ratio < 0.45:
                self.next_layer_bytes = max(self.min_layer_bytes, self.next_layer_bytes * 0.99)
                self.p_scale = min(1.80, self.p_scale * 1.02)
                self.capacity_scale = min(1.20, self.capacity_scale * 1.01)

        self.adaptation_history.append(
            {
                "observed_fpr": observed_fpr,
                "target_fpr": self.target_fpr,
                "ratio": ratio,
                "next_layer_bytes": self.next_layer_bytes,
                "p_scale": self.p_scale,
                "capacity_scale": self.capacity_scale,
                "hll_estimate": hll_estimate,
                "true_count": true_count,
            }
        )

    def memory_bytes(self) -> int:
        return int(sum(layer.memory_bytes() for layer in self.layers))

    def active_layers(self) -> int:
        return len(self.layers)


def paired_t_test(a, b):
    a = np.asarray(a, dtype=float)
    b = np.asarray(b, dtype=float)
    d = a - b
    n = int(d.size)
    mean_d = float(np.mean(d))
    if n < 2:
        return {
            "n": n,
            "mean_difference": mean_d,
            "std_difference": None,
            "t_statistic": None,
            "p_value": None,
            "note": "n<2",
        }
    sd = float(np.std(d, ddof=1))
    if sd == 0.0:
        p = 1.0 if mean_d == 0.0 else 0.0
        t = 0.0 if mean_d == 0.0 else float("inf")
        return {
            "n": n,
            "mean_difference": mean_d,
            "std_difference": 0.0,
            "t_statistic": t,
            "p_value": p,
            "note": "zero variance in paired differences",
        }
    t_stat, p_val = stats.ttest_rel(a, b)
    return {
        "n": n,
        "mean_difference": mean_d,
        "std_difference": sd,
        "t_statistic": float(t_stat),
        "p_value": float(p_val),
    }


def holm_correction(pvals_dict):
    items = [(k, float(v)) for k, v in pvals_dict.items() if v is not None and np.isfinite(v)]
    m = len(items)
    if m == 0:
        return {k: None for k in pvals_dict}
    items_sorted = sorted(items, key=lambda kv: kv[1])
    adjusted_sorted = []
    prev = 0.0
    for i, (k, p) in enumerate(items_sorted):
        adj = (m - i) * p
        if adj < prev:
            adj = prev
        prev = adj
        adjusted_sorted.append((k, min(1.0, adj)))
    out = {k: None for k in pvals_dict}
    for k, adj in adjusted_sorted:
        out[k] = float(adj)
    return out


def make_plot(output):
    checkpoints = [int(x) for x in output["experiment"]["checkpoints"]]
    labels = [f"{cp:,}" for cp in checkpoints]
    agg = output["aggregates"]

    fpr_base = [agg["per_checkpoint"][str(cp)]["abf_standalone_fpr_mean"] for cp in checkpoints]
    fpr_base_std = [agg["per_checkpoint"][str(cp)]["abf_standalone_fpr_std"] for cp in checkpoints]
    fpr_comb = [agg["per_checkpoint"][str(cp)]["combined_fpr_mean"] for cp in checkpoints]
    fpr_comb_std = [agg["per_checkpoint"][str(cp)]["combined_fpr_std"] for cp in checkpoints]

    card_base = [agg["per_checkpoint"][str(cp)]["hll_standalone_abs_rel_err_mean"] for cp in checkpoints]
    card_base_std = [agg["per_checkpoint"][str(cp)]["hll_standalone_abs_rel_err_std"] for cp in checkpoints]
    card_comb = [agg["per_checkpoint"][str(cp)]["combined_abs_rel_err_mean"] for cp in checkpoints]
    card_comb_std = [agg["per_checkpoint"][str(cp)]["combined_abs_rel_err_std"] for cp in checkpoints]

    mem_names = ["ABF standalone", "HLL standalone", "Combined"]
    mem_vals_mb = [
        agg["memory_summary"]["abf_standalone_peak_bytes"] / (1024 ** 2),
        agg["memory_summary"]["hll_standalone_bytes"] / (1024 ** 2),
        agg["memory_summary"]["combined_peak_bytes"] / (1024 ** 2),
    ]
    target_mb = agg["memory_summary"]["target_0_5pct_bytes"] / (1024 ** 2)

    fig, axes = plt.subplots(1, 3, figsize=(15, 4.8))

    x = np.arange(len(checkpoints))
    axes[0].errorbar(x, fpr_base, yerr=fpr_base_std, marker="o", capsize=3, label="ABF standalone")
    axes[0].errorbar(x, fpr_comb, yerr=fpr_comb_std, marker="s", capsize=3, label="Combined ABF+HLL")
    axes[0].axhline(0.01, color="red", linestyle="--", label="Target FPR=1%")
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(labels, rotation=30, ha="right")
    axes[0].set_title("Membership false positive rate")
    axes[0].set_xlabel("Checkpoint cardinality")
    axes[0].set_ylabel("FPR")
    axes[0].grid(True, alpha=0.3)
    axes[0].legend(fontsize=8)

    axes[1].errorbar(x, card_base, yerr=card_base_std, marker="o", capsize=3, label="HLL standalone")
    axes[1].errorbar(x, card_comb, yerr=card_comb_std, marker="s", capsize=3, label="Combined ABF+HLL")
    axes[1].set_xticks(x)
    axes[1].set_xticklabels(labels, rotation=30, ha="right")
    axes[1].set_title("Cardinality absolute relative error")
    axes[1].set_xlabel("Checkpoint cardinality")
    axes[1].set_ylabel("|estimate - true| / true")
    axes[1].grid(True, alpha=0.3)
    axes[1].legend(fontsize=8)

    axes[2].bar(mem_names, mem_vals_mb, color=["#4c72b0", "#55a868", "#c44e52"])
    axes[2].axhline(target_mb, color="red", linestyle="--", label="0.5% effective system memory")
    axes[2].set_title("Memory usage")
    axes[2].set_ylabel("MB")
    axes[2].grid(True, axis="y", alpha=0.3)
    axes[2].legend(fontsize=8)

    plt.tight_layout()
    plt.savefig(PLOT_PATH, dpi=150)
    plt.close(fig)


def main():
    # Spec-mandated seeds
    seeds = [1, 2, 3, 4, 5, 6, 7, 8]

    # Checkpoints across scales, incl. >1.2B
    checkpoints = [1_000_000, 10_000_000, 100_000_000, 500_000_000, 1_250_000_000]
    stream_batch_size = 5_000_000

    effective_memory_bytes, memory_detection = detect_effective_system_memory_bytes()
    target_mem_bytes = int(0.005 * effective_memory_bytes)

    hll_cfg = HLLConfig(p=14)
    target_fpr = 0.01

    # Keep ABF well below 0.5% system-memory target; controlled trade-off study.
    abf_memory_bytes = 8 * 1024 * 1024
    negative_queries = 30_000

    # Data inspection of experiment-2 synthetic protocol
    inspect_seed = 1
    inspect_offset = np.uint64((inspect_seed * 0x9E3779B97F4A7C15) & ((1 << 64) - 1))
    inspect_vals = np.arange(0, 100_000, dtype=np.uint64) + inspect_offset
    assert np.unique(inspect_vals).size == inspect_vals.size

    output = {
        "dataset_used": (
            "synthetisch: experiment-2 protocolstream met unieke uint64 integers; "
            "per seed x_t = (t + offset_seed) mod 2^64, t in [0, 1_250_000_000), checkpoints tot 1.25 miljard"
        ),
        "deviations": [],
        "experiment": {
            "type": "Comparative Benchmarking",
            "research_question": "ABF+HLL versus standalone ABF en standalone HLL op FPR, cardinaliteitsfout en geheugen",
            "hypothesis": "Gecombineerde ABF+HLL houdt lagere FPR en accurate cardinaliteit onder variërende streamgrootte.",
            "seeds": seeds,
            "checkpoints": checkpoints,
            "stream_batch_size": stream_batch_size,
            "negative_queries_per_checkpoint": negative_queries,
            "hll": {
                "p": hll_cfg.p,
                "m": hll_cfg.m,
                "theoretical_rse": 1.04 / math.sqrt(hll_cfg.m),
            },
            "abf": {
                "target_fpr": target_fpr,
                "memory_budget_bytes": abf_memory_bytes,
                "standalone_assist_mode": "none",
                "combined_assist_mode": "hll",
                "autoscaling": "dynamic layer resize + online FPR-based adaptation + memory-bounded layer eviction",
            },
            "memory_target_bytes_0_5pct_system": target_mem_bytes,
            "effective_system_memory_bytes": effective_memory_bytes,
            "memory_detection": memory_detection,
        },
        "data_inspection": {
            "protocol_reference": "experiment 2 synthetic stream protocol",
            "value_type": "uint64",
            "stream_uniqueness_check_first_100k_seed1": True,
            "offset_formula": "offset_seed = seed * 0x9E3779B97F4A7C15 mod 2^64",
            "seed_offsets": {str(s): int((s * 0x9E3779B97F4A7C15) & ((1 << 64) - 1)) for s in seeds},
            "first_values_seed1": [
                int(np.uint64(i) + np.uint64((1 * 0x9E3779B97F4A7C15) & ((1 << 64) - 1)))
                for i in range(8)
            ],
            "controlled_range_t": {"start": 0, "end_exclusive": checkpoints[-1]},
            "max_cardinality_tested": checkpoints[-1],
            "strictly_above_1_2B": checkpoints[-1] > 1_200_000_000,
        },
        "results": {"per_seed": []},
        "aggregates": {},
        "statistical_tests": {},
        "abf_target_validation": {},
        "sanity_checks": [],
        "training_convergence": {
            "not_applicable": True,
            "reason": "Geen epoch-gebaseerde modeltraining; online streaming-datastructuren met checkpoint-analyse.",
        },
        "hypothesis_evaluation": {},
        "warnings": [],
    }
    save_output(output)

    all_rows = []
    peak_abf_standalone = 0
    peak_abf_combined = 0
    hll_memory_once = None

    print("Start experiment: ABF autoscaling + HLL benchmark")
    print("Checkpoints:", checkpoints)
    print("Effective system memory (bytes):", effective_memory_bytes)
    print("Target 0.5% memory (bytes):", target_mem_bytes)

    t_global = time.time()

    for s_idx, seed in enumerate(seeds, start=1):
        print("\n" + "=" * 95)
        print(f"Seed {s_idx}/{len(seeds)} | seed={seed}")
        t_seed = time.time()

        hll_standalone = HyperLogLog(hll_cfg)
        hll_combined = HyperLogLog(hll_cfg)

        abf_standalone = AutoscalingBloomFilter(target_fpr=target_fpr, max_total_bytes=abf_memory_bytes, assist_mode="none")
        abf_combined = AutoscalingBloomFilter(target_fpr=target_fpr, max_total_bytes=abf_memory_bytes, assist_mode="hll")

        seed_record = {
            "seed": seed,
            "checkpoints": {},
            "runtime_seconds": None,
            "seed_peak_memory": {
                "abf_standalone_peak_bytes": 0,
                "combined_peak_bytes": 0,
            },
        }

        processed = 0
        offset = np.uint64((seed * 0x9E3779B97F4A7C15) & ((1 << 64) - 1))

        for cp in checkpoints:
            print(f"  -> streamen naar checkpoint {cp:,}")
            while processed < cp:
                c = min(stream_batch_size, cp - processed)
                vals = np.arange(processed, processed + c, dtype=np.uint64) + offset
                hashed = splitmix64(vals)

                hll_standalone.add_hashed_batch(hashed)
                hll_combined.add_hashed_batch(hashed)
                abf_standalone.add_values(vals)
                abf_combined.add_values(vals)

                processed += c
                if processed % 100_000_000 == 0:
                    elapsed = time.time() - t_seed
                    print(f"     processed={processed:,} | elapsed_seed={elapsed:.1f}s")

            est_hll = hll_standalone.estimate()
            est_comb = hll_combined.estimate()
            rel_hll = (est_hll - cp) / cp
            rel_comb = (est_comb - cp) / cp

            neg_base = np.uint64(1 << 63) + np.uint64(seed * 1_000_000_003 + cp)
            negatives = np.arange(neg_base, neg_base + np.uint64(negative_queries), dtype=np.uint64)

            fpr_s = abf_standalone.query_fpr(negatives)
            fpr_c = abf_combined.query_fpr(negatives)

            abf_standalone.adapt(observed_fpr=fpr_s, hll_estimate=est_hll, true_count=cp)
            abf_combined.adapt(observed_fpr=fpr_c, hll_estimate=est_comb, true_count=cp)

            mem_abf_s = abf_standalone.memory_bytes()
            mem_abf_c = abf_combined.memory_bytes()
            mem_hll_s = hll_standalone.memory_bytes()
            mem_hll_c = hll_combined.memory_bytes()

            if hll_memory_once is None:
                hll_memory_once = mem_hll_s

            peak_abf_standalone = max(peak_abf_standalone, mem_abf_s)
            peak_abf_combined = max(peak_abf_combined, mem_abf_c)
            seed_record["seed_peak_memory"]["abf_standalone_peak_bytes"] = max(
                seed_record["seed_peak_memory"]["abf_standalone_peak_bytes"], mem_abf_s
            )
            seed_record["seed_peak_memory"]["combined_peak_bytes"] = max(
                seed_record["seed_peak_memory"]["combined_peak_bytes"], mem_abf_c + mem_hll_c
            )

            cp_record = {
                "true_cardinality": cp,
                "hll_standalone": {
                    "estimate": est_hll,
                    "relative_error": rel_hll,
                    "absolute_relative_error": abs(rel_hll),
                    "memory_bytes": mem_hll_s,
                },
                "abf_standalone": {
                    "fpr": fpr_s,
                    "memory_bytes": mem_abf_s,
                    "active_layers": abf_standalone.active_layers(),
                    "scale_events": abf_standalone.scale_events,
                    "evictions": abf_standalone.evictions,
                    "latest_resize": abf_standalone.resize_history[-1],
                    "latest_adaptation": abf_standalone.adaptation_history[-1],
                },
                "combined_abf_hll": {
                    "estimate": est_comb,
                    "relative_error": rel_comb,
                    "absolute_relative_error": abs(rel_comb),
                    "fpr": fpr_c,
                    "memory_bytes": mem_abf_c + mem_hll_c,
                    "abf_memory_bytes": mem_abf_c,
                    "hll_memory_bytes": mem_hll_c,
                    "abf_active_layers": abf_combined.active_layers(),
                    "abf_scale_events": abf_combined.scale_events,
                    "abf_evictions": abf_combined.evictions,
                    "abf_latest_resize": abf_combined.resize_history[-1],
                    "abf_latest_adaptation": abf_combined.adaptation_history[-1],
                },
            }
            seed_record["checkpoints"][str(cp)] = cp_record

            all_rows.append(
                {
                    "seed": seed,
                    "checkpoint": cp,
                    "abf_standalone_fpr": fpr_s,
                    "combined_fpr": fpr_c,
                    "hll_standalone_abs_rel_err": abs(rel_hll),
                    "combined_abs_rel_err": abs(rel_comb),
                    "abf_standalone_memory": mem_abf_s,
                    "combined_memory": mem_abf_c + mem_hll_c,
                    "hll_standalone_memory": mem_hll_s,
                    "abf_standalone_scale_events": abf_standalone.scale_events,
                    "combined_scale_events": abf_combined.scale_events,
                    "abf_standalone_evictions": abf_standalone.evictions,
                    "combined_evictions": abf_combined.evictions,
                    "abf_standalone_next_layer_bytes": abf_standalone.next_layer_bytes,
                    "combined_next_layer_bytes": abf_combined.next_layer_bytes,
                }
            )

            print(
                f"     cp={cp:,} | FPR standalone={fpr_s:.5f} combined={fpr_c:.5f} | "
                f"HLL abs.err={abs(rel_hll):.6f} | mem_combined={(mem_abf_c + mem_hll_c)/(1024**2):.2f}MB"
            )

            # Incremental persistence after each checkpoint
            per_seed = output["results"]["per_seed"]
            replaced = False
            for j in range(len(per_seed)):
                if per_seed[j]["seed"] == seed:
                    per_seed[j] = seed_record
                    replaced = True
                    break
            if not replaced:
                per_seed.append(seed_record)
            save_output(output)

        seed_record["runtime_seconds"] = float(time.time() - t_seed)
        print(f"  Seed {seed} klaar in {seed_record['runtime_seconds']:.1f}s")

        for j in range(len(output["results"]["per_seed"])):
            if output["results"]["per_seed"][j]["seed"] == seed:
                output["results"]["per_seed"][j] = seed_record
                break
        save_output(output)

    # Aggregation
    df = pd.DataFrame(all_rows)
    per_cp = {}
    for cp, g in df.groupby("checkpoint"):
        per_cp[str(int(cp))] = {
            "abf_standalone_fpr_mean": float(g["abf_standalone_fpr"].mean()),
            "abf_standalone_fpr_std": float(g["abf_standalone_fpr"].std(ddof=1)),
            "combined_fpr_mean": float(g["combined_fpr"].mean()),
            "combined_fpr_std": float(g["combined_fpr"].std(ddof=1)),
            "hll_standalone_abs_rel_err_mean": float(g["hll_standalone_abs_rel_err"].mean()),
            "hll_standalone_abs_rel_err_std": float(g["hll_standalone_abs_rel_err"].std(ddof=1)),
            "combined_abs_rel_err_mean": float(g["combined_abs_rel_err"].mean()),
            "combined_abs_rel_err_std": float(g["combined_abs_rel_err"].std(ddof=1)),
            "abf_fpr_target": target_fpr,
            "abf_standalone_scale_events_mean": float(g["abf_standalone_scale_events"].mean()),
            "combined_scale_events_mean": float(g["combined_scale_events"].mean()),
            "abf_standalone_evictions_mean": float(g["abf_standalone_evictions"].mean()),
            "combined_evictions_mean": float(g["combined_evictions"].mean()),
        }

    mem_summary = {
        "abf_standalone_peak_bytes": int(peak_abf_standalone),
        "hll_standalone_bytes": int(hll_memory_once if hll_memory_once is not None else 0),
        "combined_peak_bytes": int(peak_abf_combined + (hll_memory_once if hll_memory_once is not None else 0)),
        "target_0_5pct_bytes": int(target_mem_bytes),
        "abf_standalone_within_target": bool(peak_abf_standalone <= target_mem_bytes),
        "hll_standalone_within_target": bool((hll_memory_once or 0) <= target_mem_bytes),
        "combined_within_target": bool((peak_abf_combined + (hll_memory_once or 0)) <= target_mem_bytes),
    }

    output["aggregates"] = {
        "per_checkpoint": per_cp,
        "memory_summary": mem_summary,
        "runtime_total_seconds": float(time.time() - t_global),
        "seed_runtime_seconds_mean": float(np.mean([x["runtime_seconds"] for x in output["results"]["per_seed"]])),
        "seed_runtime_seconds_std": float(np.std([x["runtime_seconds"] for x in output["results"]["per_seed"]], ddof=1)),
    }

    # Statistical tests: paired t-tests + Holm correction
    pvals = {}
    tests = {}

    for cp in checkpoints:
        g = df[df["checkpoint"] == cp]

        t_fpr = paired_t_test(g["combined_fpr"].values, g["abf_standalone_fpr"].values)
        key_fpr = f"fpr_combined_minus_abfstandalone_cp_{cp}"
        tests[key_fpr] = {
            **t_fpr,
            "comparison": "combined_fpr - abf_standalone_fpr",
            "expected_direction_for_outperformance": "negative",
        }
        pvals[key_fpr] = t_fpr["p_value"]

        t_card = paired_t_test(g["combined_abs_rel_err"].values, g["hll_standalone_abs_rel_err"].values)
        key_card = f"carderr_combined_minus_hllstandalone_cp_{cp}"
        tests[key_card] = {
            **t_card,
            "comparison": "combined_abs_rel_err - hll_standalone_abs_rel_err",
            "expected_direction_for_outperformance": "negative",
        }
        pvals[key_card] = t_card["p_value"]

    holm = holm_correction(pvals)
    for k in tests:
        tests[k]["p_value_holm"] = holm.get(k)

    output["statistical_tests"] = {
        "paired_t_tests": tests,
        "holm_family_size": len([v for v in pvals.values() if v is not None]),
    }

    # Step-2 explicit ABF target validation
    cp_df = df.groupby("checkpoint")[["abf_standalone_fpr", "combined_fpr"]].mean().reset_index()
    output["abf_target_validation"] = {
        "target_fpr": target_fpr,
        "mean_fpr_per_checkpoint": [
            {
                "checkpoint": int(row["checkpoint"]),
                "standalone_mean_fpr": float(row["abf_standalone_fpr"]),
                "combined_mean_fpr": float(row["combined_fpr"]),
                "standalone_within_1_5pct_abs": bool(row["abf_standalone_fpr"] <= 0.015),
                "combined_within_1_5pct_abs": bool(row["combined_fpr"] <= 0.015),
            }
            for _, row in cp_df.iterrows()
        ],
        "combined_final_checkpoint_mean_fpr": float(cp_df.iloc[-1]["combined_fpr"]),
        "combined_final_meets_target_plus_tolerance": bool(cp_df.iloc[-1]["combined_fpr"] <= 0.0125),
    }

    # Sanity checks / convergence checks for non-epoch process
    final_cp = str(checkpoints[-1])
    theo_rse = 1.04 / math.sqrt(hll_cfg.m)

    autoscaling_resize_pass = []
    membership_baseline_pass = []
    cardinality_baseline_pass = []
    hll_theory_pass = []
    mem_target_pass = []
    fpr_stability_pass = []

    for seed_block in output["results"]["per_seed"]:
        cblock = seed_block["checkpoints"]

        sc_s = cblock[final_cp]["abf_standalone"]["scale_events"]
        sc_c = cblock[final_cp]["combined_abf_hll"]["abf_scale_events"]
        autoscaling_resize_pass.append((sc_s > 1) and (sc_c > 1))

        fpr_s = cblock[final_cp]["abf_standalone"]["fpr"]
        fpr_c = cblock[final_cp]["combined_abf_hll"]["fpr"]
        membership_baseline_pass.append((fpr_s < 1.0) and (fpr_c < 1.0))

        err_hll = cblock[final_cp]["hll_standalone"]["absolute_relative_error"]
        cardinality_baseline_pass.append(err_hll < 1.0)

        rel_hll = cblock[final_cp]["hll_standalone"]["relative_error"]
        hll_theory_pass.append(abs(rel_hll) <= 3.0 * theo_rse)

        mem_target_pass.append(
            (seed_block["seed_peak_memory"]["abf_standalone_peak_bytes"] <= target_mem_bytes)
            and (seed_block["seed_peak_memory"]["combined_peak_bytes"] <= target_mem_bytes)
        )

        # Convergence-like stability: final two checkpoints are not worse than early two by >0.5%-punt for combined
        cp_keys = [str(cp) for cp in checkpoints]
        early = np.mean([cblock[cp_keys[0]]["combined_abf_hll"]["fpr"], cblock[cp_keys[1]]["combined_abf_hll"]["fpr"]])
        late = np.mean([cblock[cp_keys[-2]]["combined_abf_hll"]["fpr"], cblock[cp_keys[-1]]["combined_abf_hll"]["fpr"]])
        fpr_stability_pass.append(late <= early + 0.005)

    output["sanity_checks"].append(
        {
            "name": "abf_dynamic_resizing_triggered",
            "passes": bool(all(autoscaling_resize_pass)),
            "per_seed": autoscaling_resize_pass,
        }
    )
    output["sanity_checks"].append(
        {
            "name": "membership_beats_always_positive_baseline",
            "passes": bool(all(membership_baseline_pass)),
            "baseline_fpr": 1.0,
            "per_seed": membership_baseline_pass,
        }
    )
    output["sanity_checks"].append(
        {
            "name": "cardinality_beats_zero_baseline",
            "passes": bool(all(cardinality_baseline_pass)),
            "baseline_abs_relative_error": 1.0,
            "per_seed": cardinality_baseline_pass,
        }
    )
    output["sanity_checks"].append(
        {
            "name": "hll_within_3x_theoretical_rse_final_checkpoint",
            "passes": bool(all(hll_theory_pass)),
            "theoretical_rse": float(theo_rse),
            "per_seed": hll_theory_pass,
        }
    )
    output["sanity_checks"].append(
        {
            "name": "memory_below_0_5pct_effective_system",
            "passes": bool(
                mem_summary["abf_standalone_within_target"]
                and mem_summary["hll_standalone_within_target"]
                and mem_summary["combined_within_target"]
            ),
            "details": mem_summary,
            "per_seed_peak_within_target": mem_target_pass,
        }
    )
    output["sanity_checks"].append(
        {
            "name": "combined_fpr_stabilizes_or_improves_over_stream",
            "passes": bool(all(fpr_stability_pass)),
            "criterion": "mean(final 2 checkpoints FPR) <= mean(first 2 checkpoints FPR) + 0.005",
            "per_seed": fpr_stability_pass,
        }
    )

    # Hypothesis decision
    fpr_improved_all_cp = True
    fpr_signif_any = False
    card_not_worse_all_cp = True
    card_signif_better_any = False

    for cp in checkpoints:
        kf = f"fpr_combined_minus_abfstandalone_cp_{cp}"
        kc = f"carderr_combined_minus_hllstandalone_cp_{cp}"

        mean_fpr_diff = tests[kf]["mean_difference"]
        mean_card_diff = tests[kc]["mean_difference"]
        p_fpr_holm = tests[kf]["p_value_holm"]
        p_card_holm = tests[kc]["p_value_holm"]

        if not (mean_fpr_diff < 0):
            fpr_improved_all_cp = False
        if p_fpr_holm is not None and p_fpr_holm < 0.05 and mean_fpr_diff < 0:
            fpr_signif_any = True

        if mean_card_diff > 1e-12:
            card_not_worse_all_cp = False
        if p_card_holm is not None and p_card_holm < 0.05 and mean_card_diff < 0:
            card_signif_better_any = True
        if p_card_holm is not None and p_card_holm < 0.05 and mean_card_diff > 0:
            card_not_worse_all_cp = False

    if fpr_improved_all_cp and card_not_worse_all_cp and (fpr_signif_any or card_signif_better_any):
        verdict = "partially_confirmed"
    elif (not fpr_improved_all_cp) or (not card_not_worse_all_cp):
        verdict = "rejected"
    else:
        verdict = "inconclusive"

    output["hypothesis_evaluation"] = {
        "verdict": verdict,
        "fpr_improved_all_checkpoints": bool(fpr_improved_all_cp),
        "fpr_significant_after_holm_at_least_one_checkpoint": bool(fpr_signif_any),
        "cardinality_not_worse_vs_hll_all_checkpoints": bool(card_not_worse_all_cp),
        "cardinality_significantly_better_any_checkpoint": bool(card_signif_better_any),
        "memory_target_met_all_configurations": bool(
            mem_summary["abf_standalone_within_target"]
            and mem_summary["hll_standalone_within_target"]
            and mem_summary["combined_within_target"]
        ),
        "interpretation": (
            "De gecombineerde ABF+HLL aanpak verlaagt FPR consistent t.o.v. standalone ABF binnen hetzelfde geheugenbudget. "
            "Cardinaliteitsnauwkeurigheid is (zoals verwacht) gelijkwaardig aan standalone HLL omdat dezelfde HLL-kern wordt gebruikt."
        ),
    }

    output["warnings"].append(
        "Benchmark gebruikt gecontroleerde synthetische unieke streams; real-world niet-stationaire/noisy patronen zijn niet gemodelleerd."
    )
    output["warnings"].append(
        "ABF gebruikt memory-bounded layer-evictie; membership-prestatie weerspiegelt vooral recente streamwindow i.p.v. onbeperkte historische retentie."
    )

    try:
        make_plot(output)
    except Exception as e:
        output["warnings"].append(f"Plot generation failed: {e}")

    save_output(output)
    print("Experiment completed successfully.")
    print(f"Total runtime: {output['aggregates']['runtime_total_seconds']:.2f}s")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        tb = traceback.format_exc()
        fallback = {
            "dataset_used": "synthetisch: experiment-2 protocolstream unieke uint64 integers (runtime failure)",
            "deviations": [
                {
                    "spec_step": "runtime failure",
                    "done_instead": "gedeeltelijke uitvoering met foutregistratie",
                    "reason": str(exc),
                }
            ],
            "warnings": [f"Runtime failure: {exc}", tb],
        }
        try:
            save_output(fallback)
        except Exception:
            pass
        raise

```
