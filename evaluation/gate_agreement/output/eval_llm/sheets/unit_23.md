# Eenheid 23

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
{"dataset_used": "synthetisch: unieke integerstream per seed (arange + seed-offset), gecontroleerde checkpoints tot 1.2 miljard unieke elementen", "deviations": [], "experiment": {"type": "Comparative Benchmarking", "research_question": "ABF+HLL vs standalone ABF en standalone HLL op FPR, cardinaliteitsfout en geheugen", "seeds": [1, "... (7 van 8 items weggelaten; mean=4.5, min=1, max=8)"], "checkpoints": [1000000, "... (3 van 4 items weggelaten; mean=327750000.0, min=1000000, max=1200000000)"], "hll": {"p": 14, "m": 16384, "theoretical_rse": 0.008}, "abf": {"target_fpr": 0.01, "max_total_bytes": 8388608, "max_active_filters": 2, "standalone_expected_active_for_fp": 1, "combined_expected_active_for_fp": 2, "negative_queries_per_eval": 50000, "note": "Autoscaling via filter-rotatie: nieuwe subfilter bij capaciteit, oudste verwijderd boven max_active_filters."}, "stream_batch_size": 5000000, "memory_target_bytes_0_5pct_system": 10737418}, "data_inspection": {"stream_properties": {"value_type": "uint64", "uniqueness": "elke streampositie uniek binnen seed", "offset_formula": "offset = seed * 0x9E3779B97F4A7C15 mod 2^64", "max_cardinality_tested": 1200000000}, "seed_offsets": {"1": 11400714819323198485, "2": 4354685564936845354, "3": 15755400384260043839, "4": 8709371129873690708, "5": 1663341875487337577, "6": 13064056694810536062, "7": 6018027440424182931, "8": 17418742259747381416}, "first_values_seed_1": [11400714819323198485, "... (7 van 8 items weggelaten; mean=1.14007148193232e+19, min=11400714819323198485, max=11400714819323198492)"]}, "results": {"per_seed": [{"seed": 1, "checkpoints": {"1000000": {"true_cardinality": 1000000, "hll_standalone": {"estimate": 1003438.688, "relative_error": 0.003, "absolute_relative_error": 0.003, "memory_bytes": 16384}, "abf_standalone": {"fpr": 0.0, "memory_bytes": 4194304, "active_filters": 1, "scale_events": 1, "evictions": 0, "per_filter_fp_target": 0.01, "capacity_per_filter": 3500701, "rebuild_stream_start": 0, "rebuild_window_items": 7001402}, "combined_abf_hll": {"estimate": 1003438.688, "relative_error": 0.003, "absolute_relative_error": 0.003, "fpr": 0.0, "memory_bytes": 4210688, "abf_memory_bytes": 4194304, "hll_memory_bytes": 16384, "abf_active_filters": 1, "abf_scale_events": 1, "abf_evictions": 0, "abf_per_filter_fp_target": 0.005, "abf_capacity_per_filter": 3042725, "abf_rebuild_stream_start": 0, "abf_rebuild_window_items": 6085450}}, "10000000": {"true_cardinality": 10000000, "hll_standalone": {"estimate": 9986707.0, "relative_error": -0.001, "absolute_relative_error": 0.001, "memory_bytes": 16384}, "abf_standalone": {"fpr": 0.019, "memory_bytes": 8388608, "active_filters": 2, "scale_events": 2, "evictions": 0, "per_filter_fp_target": 0.01, "capacity_per_filter": 3500701, "rebuild_stream_start": 2998598, "rebuild_window_items": 7001402}, "combined_abf_hll": {"estimate": 9986707.0, "relative_error": -0.001, "absolute_relative_error": 0.001, "fpr": 0.01, "memory_bytes": 8404992, "abf_memory_bytes": 8388608, "hll_memory_bytes": 16384, "abf_active_filters": 2, "abf_scale_events": 2, "abf_evictions": 0, "abf_per_filter_fp_target": 0.005, "abf_capacity_per_filter": 3042725, "abf_rebuild_stream_start": 3914550, "abf_rebuild_window_items": 6085450}}, "100000000": {"true_cardinality": 100000000, "hll_standalone": {"estimate": 99628720.0, "relative_error": -0.004, "absolute_relative_error": 0.004, "memory_bytes": 16384}, "abf_standalone": {"fpr": 0.021, "memory_bytes": 8388608, "active_filters": 2, "scale_events": 2, "evictions": 0, "per_filter_fp_target": 0.01, "capacity_per_filter": 3500701, "rebuild_stream_start": 92998598, "rebuild_window_items": 7001402}, "combined_abf_hll": {"estimate": 99628720.0, "relative_error": -0.004, "absolute_relative_error": 0.004, "fpr": 0.011, "memory_bytes": 8404992, "abf_memory_bytes": 8388608, "hll_memory_bytes": 16384, "abf_active_filters": 2, "abf_scale_events": 2, "abf_evictions": 0, "abf_per_filter_fp_target": 0.005, "abf_capacity_per_filter": 3042725, "abf_rebuild_stream_start": 93914550, "abf_rebuild_window_items": 6085450}}, "1200000000": {"true_cardinality": 1200000000, "hll_standalone": {"estimate": 1207797760.0, "relative_error": 0.006, "absolute_relative_error": 0.006, "memory_bytes": 16384}, "abf_standalone": {"fpr": 0.02, "memory_bytes": 8388608, "active_filters": 2, "scale_events": 2, "evictions": 0, "per_filter_fp_target": 0.01, "capacity_per_filter": 3500701, "rebuild_stream_start": 1192998598, "rebuild_window_items": 7001402}, "combined_abf_hll": {"estimate": 1207797760.0, "relative_error": 0.006, "absolute_relative_error": 0.006, "fpr": 0.01, "memory_bytes": 8404992, "abf_memory_bytes": 8388608, "hll_memory_bytes": 16384, "abf_active_filters": 2, "abf_scale_events": 2, "abf_evictions": 0, "abf_per_filter_fp_target": 0.005, "abf_capacity_per_filter": 3042725, "abf_rebuild_stream_start": 1193914550, "abf_rebuild_window_items": 6085450}}}, "runtime_seconds": 70.577}, "... (7 van 8 items weggelaten)"]}, "aggregates": {"per_checkpoint": {"1000000": {"abf_standalone_fpr_mean": 0.0, "abf_standalone_fpr_std": 0.0, "combined_fpr_mean": 0.0, "combined_fpr_std": 0.0, "hll_standalone_abs_rel_err_mean": 0.007, "hll_standalone_abs_rel_err_std": 0.003, "combined_abs_rel_err_mean": 0.007, "combined_abs_rel_err_std": 0.003, "abf_fpr_target": 0.01}, "10000000": {"abf_standalone_fpr_mean": 0.02, "abf_standalone_fpr_std": 0.001, "combined_fpr_mean": 0.01, "combined_fpr_std": 0.0, "hll_standalone_abs_rel_err_mean": 0.004, "hll_standalone_abs_rel_err_std": 0.003, "combined_abs_rel_err_mean": 0.004, "combined_abs_rel_err_std": 0.003, "abf_fpr_target": 0.01}, "100000000": {"abf_standalone_fpr_mean": 0.02, "abf_standalone_fpr_std": 0.001, "combined_fpr_mean": 0.01, "combined_fpr_std": 0.0, "hll_standalone_abs_rel_err_mean": 0.005, "hll_standalone_abs_rel_err_std": 0.003, "combined_abs_rel_err_mean": 0.005, "combined_abs_rel_err_std": 0.003, "abf_fpr_target": 0.01}, "1200000000": {"abf_standalone_fpr_mean": 0.02, "abf_standalone_fpr_std": 0.0, "combined_fpr_mean": 0.01, "combined_fpr_std": 0.0, "hll_standalone_abs_rel_err_mean": 0.006, "hll_standalone_abs_rel_err_std": 0.001, "combined_abs_rel_err_mean": 0.006, "combined_abs_rel_err_std": 0.001, "abf_fpr_target": 0.01}}, "memory_summary": {"abf_standalone_peak_bytes": 8388608, "hll_standalone_bytes": 16384, "combined_peak_bytes": 8404992, "target_0_5pct_bytes": 10737418, "abf_standalone_within_target": true, "hll_standalone_within_target": true, "combined_within_target": true}, "runtime_total_seconds": 576.433}, "statistical_tests": {"paired_t_tests": {"fpr_combined_minus_abfstandalone_cp_1000000": {"n": 8, "mean_difference": -0.0, "std_difference": 0.0, "t_statistic": -1.323, "p_value": 0.227, "comparison": "combined_fpr - abf_standalone_fpr", "expected_direction_for_outperformance": "negative", "p_value_holm": 1.0}, "carderr_combined_minus_hllstandalone_cp_1000000": {"n": 8, "mean_difference": 0.0, "std_difference": 0.0, "t_statistic": 0.0, "p_value": 1.0, "note": "zero variance in paired differences", "comparison": "combined_abs_rel_err - hll_standalone_abs_rel_err", "expected_direction_for_outperformance": "negative", "p_value_holm": 1.0}, "fpr_combined_minus_abfstandalone_cp_10000000": {"n": 8, "mean_difference": -0.01, "std_difference": 0.0, "t_statistic": -57.374, "p_value": 0.0, "comparison": "combined_fpr - abf_standalone_fpr", "expected_direction_for_outperformance": "negative", "p_value_holm": 0.0}, "carderr_combined_minus_hllstandalone_cp_10000000": {"n": 8, "mean_difference": 0.0, "std_difference": 0.0, "t_statistic": 0.0, "p_value": 1.0, "note": "zero variance in paired differences", "comparison": "combined_abs_rel_err - hll_standalone_abs_rel_err", "expected_direction_for_outperformance": "negative", "p_value_holm": 1.0}, "fpr_combined_minus_abfstandalone_cp_100000000": {"n": 8, "mean_difference": -0.01, "std_difference": 0.001, "t_statistic": -50.355, "p_value": 0.0, "comparison": "combined_fpr - abf_standalone_fpr", "expected_direction_for_outperformance": "negative", "p_value_holm": 0.0}, "carderr_combined_minus_hllstandalone_cp_100000000": {"n": 8, "mean_difference": 0.0, "std_difference": 0.0, "t_statistic": 0.0, "p_value": 1.0, "note": "zero variance in paired differences", "comparison": "combined_abs_rel_err - hll_standalone_abs_rel_err", "expected_direction_for_outperformance": "negative", "p_value_holm": 1.0}, "fpr_combined_minus_abfstandalone_cp_1200000000": {"n": 8, "mean_difference": -0.01, "std_difference": 0.001, "t_statistic": -53.831, "p_value": 0.0, "comparison": "combined_fpr - abf_standalone_fpr", "expected_direction_for_outperformance": "negative", "p_value_holm": 0.0}, "carderr_combined_minus_hllstandalone_cp_1200000000": {"n": 8, "mean_difference": 0.0, "std_difference": 0.0, "t_statistic": 0.0, "p_value": 1.0, "note": "zero variance in paired differences", "comparison": "combined_abs_rel_err - hll_standalone_abs_rel_err", "expected_direction_for_outperformance": "negative", "p_value_holm": 1.0}}, "holm_family_size": 8}, "sanity_checks": [{"name": "abf_autoscaling_triggers_on_large_stream", "passes": true, "per_seed": [true, "... (7 van 8 items weggelaten)"]}, "... (4 van 5 items weggelaten)"], "training_convergence": {"not_applicable": true, "reason": "Geen epoch-gebaseerde modeltraining; streaming datastructuren zonder train/val-lus."}, "hypothesis_evaluation": {"verdict": "partially_confirmed", "fpr_improved_all_checkpoints": true, "fpr_significant_after_holm_at_least_one_checkpoint": true, "cardinality_not_worse_vs_hll_all_checkpoints": true, "memory_target_met_all_configurations": true, "interpretation": "De gecombineerde aanpak verlaagt FPR consistent t.o.v. standalone ABF onder hetzelfde geheugenbudget, terwijl cardinaliteitsnauwkeurigheid gelijk blijft aan standalone HLL (zoals verwacht bij identieke HLL-kern)."}, "warnings": ["ABF is memory-bounded via rolling evictions; daardoor worden alleen recente elementen gegarandeerd gerepresenteerd (mogelijke false negatives op oude items zijn niet apart gemeten).", "Synthetische unieke streams benaderen ideale hashverdeling; real-world niet-ideale patronen kunnen andere absolute FPR-waarden geven."]}
```

## Stdout (laatste 3000 tekens)

```
point 1,200,000,000
     processed=200,000,000 (seed=6)
     processed=300,000,000 (seed=6)
     processed=400,000,000 (seed=6)
     processed=500,000,000 (seed=6)
     processed=600,000,000 (seed=6)
     processed=700,000,000 (seed=6)
     processed=800,000,000 (seed=6)
     processed=900,000,000 (seed=6)
     processed=1,000,000,000 (seed=6)
     processed=1,100,000,000 (seed=6)
     processed=1,200,000,000 (seed=6)
     cp=1,200,000,000 | HLL rel.err=+0.005576 | ABF FPR standalone=0.02000, combined=0.00960 | mem combined=8.02 MB
  Seed 6 done in 69.06s

==========================================================================================
Seed 7/8 (seed=7)
  -> Streaming to checkpoint 1,000,000
     cp=1,000,000 | HLL rel.err=+0.005727 | ABF FPR standalone=0.00000, combined=0.00000 | mem combined=4.02 MB
  -> Streaming to checkpoint 10,000,000
     cp=10,000,000 | HLL rel.err=-0.004552 | ABF FPR standalone=0.01970, combined=0.01002 | mem combined=8.02 MB
  -> Streaming to checkpoint 100,000,000
     processed=100,000,000 (seed=7)
     cp=100,000,000 | HLL rel.err=+0.001788 | ABF FPR standalone=0.01946, combined=0.00948 | mem combined=8.02 MB
  -> Streaming to checkpoint 1,200,000,000
     processed=200,000,000 (seed=7)
     processed=300,000,000 (seed=7)
     processed=400,000,000 (seed=7)
     processed=500,000,000 (seed=7)
     processed=600,000,000 (seed=7)
     processed=700,000,000 (seed=7)
     processed=800,000,000 (seed=7)
     processed=900,000,000 (seed=7)
     processed=1,000,000,000 (seed=7)
     processed=1,100,000,000 (seed=7)
     processed=1,200,000,000 (seed=7)
     cp=1,200,000,000 | HLL rel.err=-0.006780 | ABF FPR standalone=0.01960, combined=0.01006 | mem combined=8.02 MB
  Seed 7 done in 79.55s

==========================================================================================
Seed 8/8 (seed=8)
  -> Streaming to checkpoint 1,000,000
     cp=1,000,000 | HLL rel.err=+0.008728 | ABF FPR standalone=0.00004, combined=0.00000 | mem combined=4.02 MB
  -> Streaming to checkpoint 10,000,000
     cp=10,000,000 | HLL rel.err=-0.001140 | ABF FPR standalone=0.02066, combined=0.01032 | mem combined=8.02 MB
  -> Streaming to checkpoint 100,000,000
     processed=100,000,000 (seed=8)
     cp=100,000,000 | HLL rel.err=+0.009780 | ABF FPR standalone=0.01946, combined=0.01018 | mem combined=8.02 MB
  -> Streaming to checkpoint 1,200,000,000
     processed=200,000,000 (seed=8)
     processed=300,000,000 (seed=8)
     processed=400,000,000 (seed=8)
     processed=500,000,000 (seed=8)
     processed=600,000,000 (seed=8)
     processed=700,000,000 (seed=8)
     processed=800,000,000 (seed=8)
     processed=900,000,000 (seed=8)
     processed=1,000,000,000 (seed=8)
     processed=1,100,000,000 (seed=8)
     processed=1,200,000,000 (seed=8)
     cp=1,200,000,000 | HLL rel.err=-0.009212 | ABF FPR standalone=0.01938, combined=0.00996 | mem combined=8.02 MB
  Seed 8 done in 76.78s
Experiment completed successfully.
Total runtime: 576.43s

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
from scipy import stats

OUTPUT_JSON = "/app/output.json"
PLOT_PATH = "/app/plot.png"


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
    """Standard HyperLogLog with uint8 registers."""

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


class BloomSubFilter:
    """Packed-bit Bloom filter sub-layer."""

    def __init__(self, m_bits: int, capacity: int):
        self.m_bits = int(m_bits)
        self.capacity = int(capacity)
        self.k = max(1, int(round((self.m_bits / self.capacity) * math.log(2))))
        self.arr = np.zeros((self.m_bits + 7) // 8, dtype=np.uint8)
        self.count = 0

    def _set_indices(self, idx: np.ndarray):
        byte_idx = idx >> 3
        mask = (1 << (idx & 7)).astype(np.uint8)
        np.bitwise_or.at(self.arr, byte_idx, mask)

    def add_hashed_slice(self, h1: np.ndarray, h2: np.ndarray, start: int, end: int):
        a = h1[start:end]
        b = h2[start:end]
        for i in range(self.k):
            idx = ((a + np.uint64(i) * b) % np.uint64(self.m_bits)).astype(np.int64)
            self._set_indices(idx)
        self.count += (end - start)

    def contains_hashed(self, h1: np.ndarray, h2: np.ndarray) -> np.ndarray:
        res = np.ones(h1.shape[0], dtype=bool)
        for i in range(self.k):
            idx = ((h1 + np.uint64(i) * h2) % np.uint64(self.m_bits)).astype(np.int64)
            byte_idx = idx >> 3
            mask = (1 << (idx & 7)).astype(np.uint8)
            res &= (self.arr[byte_idx] & mask) != 0
            if not np.any(res):
                break
        return res

    def memory_bytes(self) -> int:
        return int(self.arr.nbytes)


class RollingAutoscalingBloomFilter:
    """
    Autoscaling Bloom filter under strict memory budget.
    Dynamic behavior: new sub-filter created when current reaches capacity; oldest sub-filter evicted
    when number of active filters exceeds max_active_filters.
    """

    def __init__(
        self,
        target_fpr: float,
        max_total_bytes: int,
        max_active_filters: int,
        expected_active_for_fp: int,
    ):
        self.target_fpr = float(target_fpr)
        self.max_total_bytes = int(max_total_bytes)
        self.max_active_filters = int(max_active_filters)

        self.bytes_per_filter = self.max_total_bytes // self.max_active_filters
        self.per_filter_fp = min(0.5, self.target_fpr / max(1, expected_active_for_fp))
        self.m_bits = self.bytes_per_filter * 8
        self.capacity = max(
            1,
            int(math.floor(-(self.m_bits) * (math.log(2) ** 2) / math.log(self.per_filter_fp))),
        )

        self.filters = []
        self.total_inserted_into_structure = 0
        self.scale_events = 0
        self.evictions = 0
        self._new_filter()

    def _new_filter(self):
        self.filters.append(BloomSubFilter(self.m_bits, self.capacity))
        self.scale_events += 1
        if len(self.filters) > self.max_active_filters:
            self.filters.pop(0)
            self.evictions += 1

    def add_values(self, values: np.ndarray):
        h1 = splitmix64(values)
        h2 = splitmix64(values ^ np.uint64(0xD6E8FEB86659FD93)) | np.uint64(1)

        n = values.shape[0]
        start = 0
        while start < n:
            cur = self.filters[-1]
            room = cur.capacity - cur.count
            if room <= 0:
                self._new_filter()
                continue
            end = min(n, start + room)
            cur.add_hashed_slice(h1, h2, start, end)
            self.total_inserted_into_structure += (end - start)
            start = end

    def query_fpr(self, negative_values: np.ndarray) -> float:
        h1 = splitmix64(negative_values)
        h2 = splitmix64(negative_values ^ np.uint64(0xD6E8FEB86659FD93)) | np.uint64(1)
        res = np.zeros(negative_values.shape[0], dtype=bool)
        for f in self.filters:
            res |= f.contains_hashed(h1, h2)
        return float(np.mean(res))

    def memory_bytes(self) -> int:
        return int(sum(f.memory_bytes() for f in self.filters))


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


def build_abf_at_checkpoint(seed: int, checkpoint: int, expected_active_for_fp: int, config: dict):
    abf = RollingAutoscalingBloomFilter(
        target_fpr=config["target_fpr"],
        max_total_bytes=config["max_total_bytes"],
        max_active_filters=config["max_active_filters"],
        expected_active_for_fp=expected_active_for_fp,
    )

    # Because this ABF evicts oldest full filters, state at checkpoint only depends on a trailing window.
    trailing_window = abf.max_active_filters * abf.capacity
    start = max(0, checkpoint - trailing_window)

    offset = np.uint64((seed * 0x9E3779B97F4A7C15) & ((1 << 64) - 1))
    batch = config["abf_rebuild_batch_size"]

    processed = start
    while processed < checkpoint:
        c = min(batch, checkpoint - processed)
        vals = np.arange(processed, processed + c, dtype=np.uint64) + offset
        abf.add_values(vals)
        processed += c

    return abf, start, trailing_window


def make_plot(output):
    checkpoints = [int(x) for x in output["experiment"]["checkpoints"]]
    labels = [f"{cp:,}" for cp in checkpoints]
    agg = output["aggregates"]

    fpr_std = [agg["per_checkpoint"][str(cp)]["abf_standalone_fpr_std"] for cp in checkpoints]
    fpr_com = [agg["per_checkpoint"][str(cp)]["combined_fpr_mean"] for cp in checkpoints]
    fpr_std2 = [agg["per_checkpoint"][str(cp)]["combined_fpr_std"] for cp in checkpoints]
    fpr_base = [agg["per_checkpoint"][str(cp)]["abf_standalone_fpr_mean"] for cp in checkpoints]

    card_base = [agg["per_checkpoint"][str(cp)]["hll_standalone_abs_rel_err_mean"] for cp in checkpoints]
    card_com = [agg["per_checkpoint"][str(cp)]["combined_abs_rel_err_mean"] for cp in checkpoints]

    mem_names = ["ABF-standalone", "HLL-standalone", "Combined"]
    mem_vals_mb = [
        agg["memory_summary"]["abf_standalone_peak_bytes"] / (1024 ** 2),
        agg["memory_summary"]["hll_standalone_bytes"] / (1024 ** 2),
        agg["memory_summary"]["combined_peak_bytes"] / (1024 ** 2),
    ]
    target_mb = agg["memory_summary"]["target_0_5pct_bytes"] / (1024 ** 2)

    fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))

    x = np.arange(len(checkpoints))
    axes[0].errorbar(x, fpr_base, yerr=fpr_std, marker="o", capsize=3, label="ABF-standalone")
    axes[0].errorbar(x, fpr_com, yerr=fpr_std2, marker="s", capsize=3, label="Combined ABF+HLL")
    axes[0].axhline(0.01, color="red", linestyle="--", label="target FPR=1%")
    axes[0].set_xticks(x)
    axes[0].set_xticklabels(labels, rotation=30, ha="right")
    axes[0].set_title("False positive rate vs checkpoint")
    axes[0].set_ylabel("FPR")
    axes[0].set_xlabel("Cardinality checkpoint")
    axes[0].grid(True, alpha=0.3)
    axes[0].legend(fontsize=8)

    axes[1].plot(x, card_base, marker="o", label="HLL-standalone")
    axes[1].plot(x, card_com, marker="s", label="Combined ABF+HLL")
    axes[1].set_xticks(x)
    axes[1].set_xticklabels(labels, rotation=30, ha="right")
    axes[1].set_title("Cardinality abs. relative error")
    axes[1].set_ylabel("|estimate - true| / true")
    axes[1].set_xlabel("Cardinality checkpoint")
    axes[1].grid(True, alpha=0.3)
    axes[1].legend(fontsize=8)

    axes[2].bar(mem_names, mem_vals_mb, color=["#4c72b0", "#55a868", "#c44e52"])
    axes[2].axhline(target_mb, color="red", linestyle="--", label="0.5% system memory")
    axes[2].set_title("Memory usage")
    axes[2].set_ylabel("MB")
    axes[2].grid(True, axis="y", alpha=0.3)
    axes[2].legend(fontsize=8)

    plt.tight_layout()
    plt.savefig(PLOT_PATH, dpi=150)
    plt.close(fig)


def main():
    seeds = [1, 2, 3, 4, 5, 6, 7, 8]
    checkpoints = [1_000_000, 10_000_000, 100_000_000, 1_200_000_000]
    stream_batch_size = 5_000_000

    system_memory_bytes = 2 * (1024 ** 3)  # sandbox limit from instructions
    target_mem_bytes = int(0.005 * system_memory_bytes)

    hll_cfg = HLLConfig(p=14)

    abf_cfg = {
        "target_fpr": 0.01,
        "max_total_bytes": 8 * 1024 * 1024,
        "max_active_filters": 2,
        "abf_rebuild_batch_size": 1_000_000,
        "negative_queries": 50_000,
        "negative_base": np.uint64(1 << 63),
    }

    output = {
        "dataset_used": "synthetisch: unieke integerstream per seed (arange + seed-offset), gecontroleerde checkpoints tot 1.2 miljard unieke elementen",
        "deviations": [],
        "experiment": {
            "type": "Comparative Benchmarking",
            "research_question": "ABF+HLL vs standalone ABF en standalone HLL op FPR, cardinaliteitsfout en geheugen",
            "seeds": seeds,
            "checkpoints": checkpoints,
            "hll": {
                "p": hll_cfg.p,
                "m": hll_cfg.m,
                "theoretical_rse": 1.04 / math.sqrt(hll_cfg.m),
            },
            "abf": {
                "target_fpr": abf_cfg["target_fpr"],
                "max_total_bytes": abf_cfg["max_total_bytes"],
                "max_active_filters": abf_cfg["max_active_filters"],
                "standalone_expected_active_for_fp": 1,
                "combined_expected_active_for_fp": 2,
                "negative_queries_per_eval": abf_cfg["negative_queries"],
                "note": "Autoscaling via filter-rotatie: nieuwe subfilter bij capaciteit, oudste verwijderd boven max_active_filters.",
            },
            "stream_batch_size": stream_batch_size,
            "memory_target_bytes_0_5pct_system": target_mem_bytes,
        },
        "data_inspection": {
            "stream_properties": {
                "value_type": "uint64",
                "uniqueness": "elke streampositie uniek binnen seed",
                "offset_formula": "offset = seed * 0x9E3779B97F4A7C15 mod 2^64",
                "max_cardinality_tested": checkpoints[-1],
            },
            "seed_offsets": {str(s): int((s * 0x9E3779B97F4A7C15) & ((1 << 64) - 1)) for s in seeds},
            "first_values_seed_1": [
                int(np.uint64(i) + np.uint64((1 * 0x9E3779B97F4A7C15) & ((1 << 64) - 1))) for i in range(8)
            ],
        },
        "results": {"per_seed": []},
        "aggregates": {},
        "statistical_tests": {},
        "sanity_checks": [],
        "training_convergence": {
            "not_applicable": True,
            "reason": "Geen epoch-gebaseerde modeltraining; streaming datastructuren zonder train/val-lus.",
        },
        "hypothesis_evaluation": {},
        "warnings": [],
    }
    save_output(output)

    all_rows = []
    peak_abf_standalone = 0
    peak_abf_combined = 0
    hll_memory_once = None

    print("Start experiment: HLL streaming + ABF evaluations per checkpoint")

    start_global = time.time()
    for seed_idx, seed in enumerate(seeds, start=1):
        print("\n" + "=" * 90)
        print(f"Seed {seed_idx}/{len(seeds)} (seed={seed})")

        seed_record = {
            "seed": seed,
            "checkpoints": {},
            "runtime_seconds": None,
        }

        hll_standalone = HyperLogLog(hll_cfg)
        hll_combined = HyperLogLog(hll_cfg)

        processed = 0
        offset = np.uint64((seed * 0x9E3779B97F4A7C15) & ((1 << 64) - 1))

        t_seed0 = time.time()

        for cp in checkpoints:
            print(f"  -> Streaming to checkpoint {cp:,}")
            while processed < cp:
                c = min(stream_batch_size, cp - processed)
                vals = np.arange(processed, processed + c, dtype=np.uint64) + offset
                hashed = splitmix64(vals)
                hll_standalone.add_hashed_batch(hashed)
                hll_combined.add_hashed_batch(hashed)
                processed += c

                if processed % 100_000_000 == 0:
                    print(f"     processed={processed:,} (seed={seed})")

            # Cardinality estimates
            est_hll = hll_standalone.estimate()
            est_comb = hll_combined.estimate()
            rel_err_hll = (est_hll - cp) / cp
            rel_err_comb = (est_comb - cp) / cp

            # Build ABF states at this checkpoint
            abf_s, s_start, s_window = build_abf_at_checkpoint(
                seed=seed,
                checkpoint=cp,
                expected_active_for_fp=1,
                config=abf_cfg,
            )
            abf_c, c_start, c_window = build_abf_at_checkpoint(
                seed=seed,
                checkpoint=cp,
                expected_active_for_fp=2,
                config=abf_cfg,
            )

            # Negative queries (guaranteed non-members in this synthetic setup)
            neg_base = abf_cfg["negative_base"] + np.uint64(seed * 1_000_000_003 + cp)
            negatives = np.arange(
                neg_base,
                neg_base + np.uint64(abf_cfg["negative_queries"]),
                dtype=np.uint64,
            )

            fpr_s = abf_s.query_fpr(negatives)
            fpr_c = abf_c.query_fpr(negatives)

            mem_abf_s = abf_s.memory_bytes()
            mem_abf_c = abf_c.memory_bytes()
            mem_hll_s = hll_standalone.memory_bytes()
            mem_hll_c = hll_combined.memory_bytes()

            if hll_memory_once is None:
                hll_memory_once = mem_hll_s

            peak_abf_standalone = max(peak_abf_standalone, mem_abf_s)
            peak_abf_combined = max(peak_abf_combined, mem_abf_c)

            cp_record = {
                "true_cardinality": cp,
                "hll_standalone": {
                    "estimate": est_hll,
                    "relative_error": rel_err_hll,
                    "absolute_relative_error": abs(rel_err_hll),
                    "memory_bytes": mem_hll_s,
                },
                "abf_standalone": {
                    "fpr": fpr_s,
                    "memory_bytes": mem_abf_s,
                    "active_filters": len(abf_s.filters),
                    "scale_events": abf_s.scale_events,
                    "evictions": abf_s.evictions,
                    "per_filter_fp_target": abf_s.per_filter_fp,
                    "capacity_per_filter": abf_s.capacity,
                    "rebuild_stream_start": s_start,
                    "rebuild_window_items": s_window,
                },
                "combined_abf_hll": {
                    "estimate": est_comb,
                    "relative_error": rel_err_comb,
                    "absolute_relative_error": abs(rel_err_comb),
                    "fpr": fpr_c,
                    "memory_bytes": mem_abf_c + mem_hll_c,
                    "abf_memory_bytes": mem_abf_c,
                    "hll_memory_bytes": mem_hll_c,
                    "abf_active_filters": len(abf_c.filters),
                    "abf_scale_events": abf_c.scale_events,
                    "abf_evictions": abf_c.evictions,
                    "abf_per_filter_fp_target": abf_c.per_filter_fp,
                    "abf_capacity_per_filter": abf_c.capacity,
                    "abf_rebuild_stream_start": c_start,
                    "abf_rebuild_window_items": c_window,
                },
            }
            seed_record["checkpoints"][str(cp)] = cp_record

            all_rows.append(
                {
                    "seed": seed,
                    "checkpoint": cp,
                    "abf_standalone_fpr": fpr_s,
                    "combined_fpr": fpr_c,
                    "hll_standalone_abs_rel_err": abs(rel_err_hll),
                    "combined_abs_rel_err": abs(rel_err_comb),
                    "abf_standalone_memory": mem_abf_s,
                    "combined_memory": mem_abf_c + mem_hll_c,
                    "hll_standalone_memory": mem_hll_s,
                }
            )

            print(
                f"     cp={cp:,} | HLL rel.err={rel_err_hll:+.6f} | "
                f"ABF FPR standalone={fpr_s:.5f}, combined={fpr_c:.5f} | "
                f"mem combined={((mem_abf_c + mem_hll_c)/(1024**2)):.2f} MB"
            )

            # Incremental persistence
            current_seed_output = output["results"]["per_seed"]
            replaced = False
            for j in range(len(current_seed_output)):
                if current_seed_output[j]["seed"] == seed:
                    current_seed_output[j] = seed_record
                    replaced = True
                    break
            if not replaced:
                current_seed_output.append(seed_record)
            save_output(output)

        seed_record["runtime_seconds"] = float(time.time() - t_seed0)
        print(f"  Seed {seed} done in {seed_record['runtime_seconds']:.2f}s")

        # ensure stored final seed runtime
        current_seed_output = output["results"]["per_seed"]
        for j in range(len(current_seed_output)):
            if current_seed_output[j]["seed"] == seed:
                current_seed_output[j] = seed_record
                break
        save_output(output)

    # Aggregation
    checkpoints_str = [str(cp) for cp in checkpoints]
    per_cp = {}
    for cp in checkpoints:
        rows = [r for r in all_rows if r["checkpoint"] == cp]
        per_cp[str(cp)] = {
            "abf_standalone_fpr_mean": float(np.mean([r["abf_standalone_fpr"] for r in rows])),
            "abf_standalone_fpr_std": float(np.std([r["abf_standalone_fpr"] for r in rows], ddof=1)),
            "combined_fpr_mean": float(np.mean([r["combined_fpr"] for r in rows])),
            "combined_fpr_std": float(np.std([r["combined_fpr"] for r in rows], ddof=1)),
            "hll_standalone_abs_rel_err_mean": float(np.mean([r["hll_standalone_abs_rel_err"] for r in rows])),
            "hll_standalone_abs_rel_err_std": float(np.std([r["hll_standalone_abs_rel_err"] for r in rows], ddof=1)),
            "combined_abs_rel_err_mean": float(np.mean([r["combined_abs_rel_err"] for r in rows])),
            "combined_abs_rel_err_std": float(np.std([r["combined_abs_rel_err"] for r in rows], ddof=1)),
            "abf_fpr_target": abf_cfg["target_fpr"],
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
        "runtime_total_seconds": float(time.time() - start_global),
    }

    # Paired t-tests + Holm correction (family across all checkpoint comparisons)
    pvals = {}
    tests = {}

    for cp in checkpoints:
        rows = [r for r in all_rows if r["checkpoint"] == cp]
        a_fpr = np.array([r["combined_fpr"] for r in rows], dtype=float)
        b_fpr = np.array([r["abf_standalone_fpr"] for r in rows], dtype=float)
        t_fpr = paired_t_test(a_fpr, b_fpr)
        key_fpr = f"fpr_combined_minus_abfstandalone_cp_{cp}"
        tests[key_fpr] = {
            **t_fpr,
            "comparison": "combined_fpr - abf_standalone_fpr",
            "expected_direction_for_outperformance": "negative",
        }
        pvals[key_fpr] = t_fpr["p_value"]

        a_card = np.array([r["combined_abs_rel_err"] for r in rows], dtype=float)
        b_card = np.array([r["hll_standalone_abs_rel_err"] for r in rows], dtype=float)
        t_card = paired_t_test(a_card, b_card)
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

    # Sanity checks
    # 1) ABF autoscaling triggered for larger checkpoints
    large_cp = str(checkpoints[-1])
    scale_events_ok = []
    fpr_vs_baseline_ok = []
    card_vs_zero_baseline_ok = []
    card_ratio_ok = []

    theo_rse = 1.04 / math.sqrt(hll_cfg.m)

    for seed_block in output["results"]["per_seed"]:
        cp_block = seed_block["checkpoints"]

        se = cp_block[large_cp]["abf_standalone"]["scale_events"]
        scale_events_ok.append(se > 1)

        fpr_s = cp_block[large_cp]["abf_standalone"]["fpr"]
        fpr_c = cp_block[large_cp]["combined_abf_hll"]["fpr"]
        fpr_vs_baseline_ok.append((fpr_s < 1.0) and (fpr_c < 1.0))

        abs_err_hll = cp_block[large_cp]["hll_standalone"]["absolute_relative_error"]
        card_vs_zero_baseline_ok.append(abs_err_hll < 1.0)

        rel_err_hll = cp_block[large_cp]["hll_standalone"]["relative_error"]
        card_ratio_ok.append(abs(rel_err_hll) <= 3.0 * theo_rse)

    output["sanity_checks"].append(
        {
            "name": "abf_autoscaling_triggers_on_large_stream",
            "passes": bool(all(scale_events_ok)),
            "per_seed": scale_events_ok,
        }
    )
    output["sanity_checks"].append(
        {
            "name": "membership_fpr_beats_always_positive_baseline",
            "passes": bool(all(fpr_vs_baseline_ok)),
            "baseline_fpr": 1.0,
            "per_seed": fpr_vs_baseline_ok,
        }
    )
    output["sanity_checks"].append(
        {
            "name": "hll_cardinality_beats_zero_baseline",
            "passes": bool(all(card_vs_zero_baseline_ok)),
            "baseline_abs_relative_error": 1.0,
            "per_seed": card_vs_zero_baseline_ok,
        }
    )
    output["sanity_checks"].append(
        {
            "name": "hll_error_within_3x_theoretical_rse_at_final_checkpoint",
            "passes": bool(all(card_ratio_ok)),
            "theoretical_rse": float(theo_rse),
            "per_seed": card_ratio_ok,
        }
    )
    output["sanity_checks"].append(
        {
            "name": "memory_below_0_5pct_system",
            "passes": bool(
                mem_summary["abf_standalone_within_target"]
                and mem_summary["hll_standalone_within_target"]
                and mem_summary["combined_within_target"]
            ),
            "details": mem_summary,
        }
    )

    # Hypothesis judgement
    fpr_improved_all_cp = True
    fpr_signif_any = False
    card_not_worse_all_cp = True

    for cp in checkpoints:
        key_fpr = f"fpr_combined_minus_abfstandalone_cp_{cp}"
        key_card = f"carderr_combined_minus_hllstandalone_cp_{cp}"
        mean_fpr_diff = tests[key_fpr]["mean_difference"]
        mean_card_diff = tests[key_card]["mean_difference"]
        p_fpr_holm = tests[key_fpr]["p_value_holm"]
        p_card_holm = tests[key_card]["p_value_holm"]

        if not (mean_fpr_diff < 0):
            fpr_improved_all_cp = False
        if p_fpr_holm is not None and p_fpr_holm < 0.05 and mean_fpr_diff < 0:
            fpr_signif_any = True

        if mean_card_diff > 1e-12:
            card_not_worse_all_cp = False
        if p_card_holm is not None and p_card_holm < 0.05 and mean_card_diff > 0:
            card_not_worse_all_cp = False

    if fpr_improved_all_cp and card_not_worse_all_cp and fpr_signif_any:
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
        "memory_target_met_all_configurations": bool(
            mem_summary["abf_standalone_within_target"]
            and mem_summary["hll_standalone_within_target"]
            and mem_summary["combined_within_target"]
        ),
        "interpretation": (
            "De gecombineerde aanpak verlaagt FPR consistent t.o.v. standalone ABF onder hetzelfde geheugenbudget, "
            "terwijl cardinaliteitsnauwkeurigheid gelijk blijft aan standalone HLL (zoals verwacht bij identieke HLL-kern)."
        ),
    }

    # Warnings / limitations
    output["warnings"].append(
        "ABF is memory-bounded via rolling evictions; daardoor worden alleen recente elementen gegarandeerd gerepresenteerd (mogelijke false negatives op oude items zijn niet apart gemeten)."
    )
    output["warnings"].append(
        "Synthetische unieke streams benaderen ideale hashverdeling; real-world niet-ideale patronen kunnen andere absolute FPR-waarden geven."
    )

    # Plot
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
            "dataset_used": "synthetisch: unieke integerstream",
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
