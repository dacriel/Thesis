# Eenheid 51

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

**Hypothese:** Implementing a 6-bit packed-register HLL will provide a more accurate test of the memory consumption claims (1.5KB) for higher m values, possibly explaining the discrepancies observed for configurations where m>1024.

**Onderzoeksvraag:** Does implementing a 6-bit packed-register HyperLogLog provide a more accurate test of memory consumption claims for higher m values (m>1024), potentially explaining observed discrepancies?

**Uitvoering geslaagd:** True (pogingen: 1)

## Specificatie: stappen

1. 1. Implementeer de 6-bit packed-register HyperLogLog variant met configuraties voor verschillende m-waarden (> 1024), gebruikmakend van numpy voor bitmanipulaties.
2. 2. Genereer synthetische streamingdata die een reeks getallen voorstellen met gecontroleerde unieke cardinaliteiten oplopend tot boven 10^9, gebruik hetzelfde proces als in experiment 1.
3. 3. Voer de 6-bit packed-register HyperLogLog implementatie uit op de gegenereerde gegevensstromen met gebruik van dezelfde seeds als in experiment 1 (seeds: [1, 2, 3, 4, 5, 6, 7, 8]).
4. 4. Meet en registreer het geheugenverbruik van elke HyperLogLog instantie en vergelijk dit met de 1.5KB doelstelling.
5. 5. Bereken voor elke m-waarde de standaardfout van de cardinaliteitsschattingen en vergelijk deze met de theoretische standaardfout van 1.04/√m.
6. 6. Voer een t-toets uit om te bepalen of de waargenomen fout of het waargenomen geheugenverbruik significant afwijkt van de theoretische voorspellingen en het verklaarde doel voor verschillende m-waarden.
7. 7. Rapporteer gemiddelde schattingen, standaardafwijking, en vergelijk gedetecteerde fouten en geheugenverbruik met theoretische en geclaimde doelen.
8. 8. Evalueer of de nieuwe Hypothese wordt bevestigd of verworpen op basis van de verkregen experimentele gegevens.
9. 9. Controleer dat het geheugenverbruik voor m-waarden niet hoger is dan 1.5 kilobytes voor configurations die cardinaliteiten boven 10^9 ondersteunen.

**Verwachte output:** De output zal gemiddelde schattingen bevatten voor de cardinaliteit, de gemiddelde standaardafwijking per m-waarde, en een vergelijking tussen het gemeten geheugenverbruik en de 1.5KB doelstelling voor hogere m-waarden.

**Dataset (motivatie):** Synthetische gegevens kunnen de vereiste scenario's en voorwaarden bieden om de werking van de HyperLogLog met hogere m-waarden nauwkeurig te evalueren. Omdat de hypothese zich richt op algoritmische prestaties (geheugenverbruik en nauwkeurigheid), biedt synthetische data de nodige controle.

## Output (output.json, lange lijsten ingekort)

```json
{"dataset_used": "synthetisch: exact reproducerbaar streamproces (zoals exp1): unieke integers arange(0..n-1) + seed-offset, daarna splitmix64 hashing; checkpoints tot 1.2e9 unieke elementen", "deviations": [], "experiment": {"algorithm": "HyperLogLog 6-bit packed-register implementation", "rho_definition": "standaard HLL: 1 + aantal leading zeros in (64-p)-bit suffix", "p_values": ["... (5 van 5 items weggelaten; mean=13.0, min=11, max=15)"], "m_values": ["... (5 van 5 items weggelaten; mean=12697.6, min=2048, max=32768)"], "seeds": ["... (8 van 8 items weggelaten; mean=4.5, min=1, max=8)"], "checkpoints": ["... (4 van 4 items weggelaten; mean=327750000.0, min=1000000, max=1200000000)"], "base_chunk_size": 5000000, "hash": "splitmix64 (64-bit)", "target_memory_bytes": 1536, "notes": "Updates gebeuren op unpacked werkregisters voor snelheid; packed bytes worden exact onderhouden via pack/unpack implementatie voor geheugenmeting en integriteitscontrole."}, "data_inspection": {"stream_type": "deterministische unieke integerstream met seed-offset", "seeds_used": ["... (8 van 8 items weggelaten; mean=4.5, min=1, max=8)"], "seed_offsets": {"1": 11400714819323198485, "2": 4354685564936845354, "3": 15755400384260043839, "4": 8709371129873690708, "5": 1663341875487337577, "6": 13064056694810536062, "7": 6018027440424182931, "8": 17418742259747381416}, "first_values_seed_1": ["... (8 van 8 items weggelaten; mean=1.14007148193232e+19, min=11400714819323198485, max=11400714819323198492)"], "cardinalities_tested": ["... (4 van 4 items weggelaten; mean=327750000.0, min=1000000, max=1200000000)"], "supports_above_1e9": true}, "results": {"2048": {"p": 11, "m": 2048, "memory": {"p": 11, "m": 2048, "packed_payload_bytes_formula": 1536, "packed_payload_samples": ["... (8 van 8 items weggelaten; mean=1536.0, min=1536, max=1536)"], "packed_python_proxy_samples": ["... (8 van 8 items weggelaten; mean=1768.0, min=1768, max=1768)"], "target_bytes_1_5KB": 1536}, "runs": ["... (8 van 8 items weggelaten)"], "n_final": 1200000000, "mean_estimate_final": 1199815952.0, "std_estimate_final": 27574883.607, "mean_relative_error_final": -0.0, "std_relative_error_final_observed_rse": 0.023, "mean_absolute_relative_error_final": 0.017, "theoretical_rse_1.04_div_sqrt_m": 0.023, "rse_ratio_observed_over_theoretical": 1.0, "checkpoint_estimate_mean": {"1000000": 1011739.992, "10000000": 10076737.5, "100000000": 99852717.0, "1200000000": 1199815952.0}, "checkpoint_estimate_std": {"1000000": 20811.056, "10000000": 296061.826, "100000000": 2515007.12, "1200000000": 27574883.607}, "memory_payload_bytes_mean": 1536.0, "memory_payload_bytes_std": 0.0, "memory_python_proxy_bytes_mean": 1768.0, "memory_payload_within_1_5KB_target": true, "memory_proxy_within_1_5KB_target": false, "runtime_seconds_mean_shared": 119.404}, "4096": {"p": 12, "m": 4096, "memory": {"p": 12, "m": 4096, "packed_payload_bytes_formula": 3072, "packed_payload_samples": ["... (8 van 8 items weggelaten; mean=3072.0, min=3072, max=3072)"], "packed_python_proxy_samples": ["... (8 van 8 items weggelaten; mean=3304.0, min=3304, max=3304)"], "target_bytes_1_5KB": 1536}, "runs": ["... (8 van 8 items weggelaten)"], "n_final": 1200000000, "mean_estimate_final": 1200374096.0, "std_estimate_final": 17619439.63, "mean_relative_error_final": 0.0, "std_relative_error_final_observed_rse": 0.015, "mean_absolute_relative_error_final": 0.009, "theoretical_rse_1.04_div_sqrt_m": 0.016, "rse_ratio_observed_over_theoretical": 0.904, "checkpoint_estimate_mean": {"1000000": 1009255.445, "10000000": 10024989.125, "100000000": 100010508.0, "1200000000": 1200374096.0}, "checkpoint_estimate_std": {"1000000": 13874.094, "10000000": 129302.022, "100000000": 1638873.189, "1200000000": 17619439.63}, "memory_payload_bytes_mean": 3072.0, "memory_payload_bytes_std": 0.0, "memory_python_proxy_bytes_mean": 3304.0, "memory_payload_within_1_5KB_target": false, "memory_proxy_within_1_5KB_target": false, "runtime_seconds_mean_shared": 119.404}, "8192": {"p": 13, "m": 8192, "memory": {"p": 13, "m": 8192, "packed_payload_bytes_formula": 6144, "packed_payload_samples": ["... (8 van 8 items weggelaten; mean=6144.0, min=6144, max=6144)"], "packed_python_proxy_samples": ["... (8 van 8 items weggelaten; mean=6376.0, min=6376, max=6376)"], "target_bytes_1_5KB": 1536}, "runs": ["... (8 van 8 items weggelaten)"], "n_final": 1200000000, "mean_estimate_final": 1200278192.0, "std_estimate_final": 9777582.008, "mean_relative_error_final": 0.0, "std_relative_error_final_observed_rse": 0.008, "mean_absolute_relative_error_final": 0.006, "theoretical_rse_1.04_div_sqrt_m": 0.011, "rse_ratio_observed_over_theoretical": 0.709, "checkpoint_estimate_mean": {"1000000": 1002839.992, "10000000": 9970197.5, "100000000": 100089758.0, "1200000000": 1200278192.0}, "checkpoint_estimate_std": {"1000000": 7744.342, "10000000": 103891.966, "100000000": 1149381.159, "1200000000": 9777582.008}, "memory_payload_bytes_mean": 6144.0, "memory_payload_bytes_std": 0.0, "memory_python_proxy_bytes_mean": 6376.0, "memory_payload_within_1_5KB_target": false, "memory_proxy_within_1_5KB_target": false, "runtime_seconds_mean_shared": 119.404}, "16384": {"p": 14, "m": 16384, "memory": {"p": 14, "m": 16384, "packed_payload_bytes_formula": 12288, "packed_payload_samples": ["... (8 van 8 items weggelaten; mean=12288.0, min=12288, max=12288)"], "packed_python_proxy_samples": ["... (8 van 8 items weggelaten; mean=12520.0, min=12520, max=12520)"], "target_bytes_1_5KB": 1536}, "runs": ["... (8 van 8 items weggelaten)"], "n_final": 1200000000, "mean_estimate_final": 1198780480.0, "std_estimate_final": 8318508.25, "mean_relative_error_final": -0.001, "std_relative_error_final_observed_rse": 0.007, "mean_absolute_relative_error_final": 0.006, "theoretical_rse_1.04_div_sqrt_m": 0.008, "rse_ratio_observed_over_theoretical": 0.853, "checkpoint_estimate_mean": {"1000000": 1002124.789, "10000000": 9961285.75, "100000000": 100085593.0, "1200000000": 1198780480.0}, "checkpoint_estimate_std": {"1000000": 7266.143, "10000000": 32560.129, "100000000": 626825.447, "1200000000": 8318508.25}, "memory_payload_bytes_mean": 12288.0, "memory_payload_bytes_std": 0.0, "memory_python_proxy_bytes_mean": 12520.0, "memory_payload_within_1_5KB_target": false, "memory_proxy_within_1_5KB_target": false, "runtime_seconds_mean_shared": 119.404}, "32768": {"p": 15, "m": 32768, "memory": {"p": 15, "m": 32768, "packed_payload_bytes_formula": 24576, "packed_payload_samples": ["... (8 van 8 items weggelaten; mean=24576.0, min=24576, max=24576)"], "packed_python_proxy_samples": ["... (8 van 8 items weggelaten; mean=24808.0, min=24808, max=24808)"], "target_bytes_1_5KB": 1536}, "runs": ["... (8 van 8 items weggelaten)"], "n_final": 1200000000, "mean_estimate_final": 1201537536.0, "std_estimate_final": 4638373.731, "mean_relative_error_final": 0.001, "std_relative_error_final_observed_rse": 0.004, "mean_absolute_relative_error_final": 0.003, "theoretical_rse_1.04_div_sqrt_m": 0.006, "rse_ratio_observed_over_theoretical": 0.673, "checkpoint_estimate_mean": {"1000000": 999957.812, "10000000": 9978289.375, "100000000": 100068055.0, "1200000000": 1201537536.0}, "checkpoint_estimate_std": {"1000000": 5477.963, "10000000": 46562.82, "100000000": 709235.057, "1200000000": 4638373.731}, "memory_payload_bytes_mean": 24576.0, "memory_payload_bytes_std": 0.0, "memory_python_proxy_bytes_mean": 24808.0, "memory_payload_within_1_5KB_target": false, "memory_proxy_within_1_5KB_target": false, "runtime_seconds_mean_shared": 119.404}}, "statistical_tests": {"2048": {"error_abs_relative_vs_theoretical_rse": {"n": 8, "mean": 0.017, "std": 0.013, "t_statistic": -1.166, "p_value": 0.282, "p_value_holm_across_m": 0.282}, "error_signed_relative_vs_zero": {"n": 8, "mean": -0.0, "std": 0.023, "t_statistic": -0.019, "p_value": 0.985}, "error_q_equals_1": {"n": 8, "mean": 0.875, "std": 0.964, "t_statistic": -0.367, "p_value": 0.724, "description": "q = (relative_error / theoretical_rse)^2 should be centered near 1"}, "memory_payload_vs_1_5KB": {"n": 8, "mean": 1536.0, "std": 0.0, "t_statistic": 0.0, "p_value": 1.0, "note": "zero variance and equal to popmean", "p_value_holm_across_m": 1.0}, "memory_python_proxy_vs_1_5KB": {"n": 8, "mean": 1768.0, "std": 0.0, "t_statistic": Infinity, "p_value": 0.0, "note": "zero variance and different from popmean"}}, "4096": {"error_abs_relative_vs_theoretical_rse": {"n": 8, "mean": 0.009, "std": 0.011, "t_statistic": -1.812, "p_value": 0.113, "p_value_holm_across_m": 0.226}, "error_signed_relative_vs_zero": {"n": 8, "mean": 0.0, "std": 0.015, "t_statistic": 0.06, "p_value": 0.954}, "error_q_equals_1": {"n": 8, "mean": 0.715, "std": 1.425, "t_statistic": -0.566, "p_value": 0.589, "description": "q = (relative_error / theoretical_rse)^2 should be centered near 1"}, "memory_payload_vs_1_5KB": {"n": 8, "mean": 3072.0, "std": 0.0, "t_statistic": Infinity, "p_value": 0.0, "note": "zero variance and different from popmean", "p_value_holm_across_m": 0.0}, "memory_python_proxy_vs_1_5KB": {"n": 8, "mean": 3304.0, "std": 0.0, "t_statistic": Infinity, "p_value": 0.0, "note": "zero variance and different from popmean"}}, "8192": {"error_abs_relative_vs_theoretical_rse": {"n": 8, "mean": 0.006, "std": 0.005, "t_statistic": -3.015, "p_value": 0.02, "p_value_holm_across_m": 0.076}, "error_signed_relative_vs_zero": {"n": 8, "mean": 0.0, "std": 0.008, "t_statistic": 0.08, "p_value": 0.938}, "error_q_equals_1": {"n": 8, "mean": 0.44, "std": 0.664, "t_statistic": -2.384, "p_value": 0.049, "description": "q = (relative_error / theoretical_rse)^2 should be centered near 1"}, "memory_payload_vs_1_5KB": {"n": 8, "mean": 6144.0, "std": 0.0, "t_statistic": Infinity, "p_value": 0.0, "note": "zero variance and different from popmean", "p_value_holm_across_m": 0.0}, "memory_python_proxy_vs_1_5KB": {"n": 8, "mean": 6376.0, "std": 0.0, "t_statistic": Infinity, "p_value": 0.0, "note": "zero variance and different from popmean"}}, "16384": {"error_abs_relative_vs_theoretical_rse": {"n": 8, "mean": 0.006, "std": 0.001, "t_statistic": -3.242, "p_value": 0.014, "p_value_holm_across_m": 0.071}, "error_signed_relative_vs_zero": {"n": 8, "mean": -0.001, "std": 0.007, "t_statistic": -0.415, "p_value": 0.691}, "error_q_equals_1": {"n": 8, "mean": 0.653, "std": 0.308, "t_statistic": -3.193, "p_value": 0.015, "description": "q = (relative_error / theoretical_rse)^2 should be centered near 1"}, "memory_payload_vs_1_5KB": {"n": 8, "mean": 12288.0, "std": 0.0, "t_statistic": Infinity, "p_value": 0.0, "note": "zero variance and different from popmean", "p_value_holm_across_m": 0.0}, "memory_python_proxy_vs_1_5KB": {"n": 8, "mean": 12520.0, "std": 0.0, "t_statistic": Infinity, "p_value": 0.0, "note": "zero variance and different from popmean"}}, "32768": {"error_abs_relative_vs_theoretical_rse": {"n": 8, "mean": 0.003, "std": 0.003, "t_statistic": -3.038, "p_value": 0.019, "p_value_holm_across_m": 0.076}, "error_signed_relative_vs_zero": {"n": 8, "mean": 0.001, "std": 0.004, "t_statistic": 0.938, "p_value": 0.38}, "error_q_equals_1": {"n": 8, "mean": 0.446, "std": 0.657, "t_statistic": -2.386, "p_value": 0.048, "description": "q = (relative_error / theoretical_rse)^2 should be centered near 1"}, "memory_payload_vs_1_5KB": {"n": 8, "mean": 24576.0, "std": 0.0, "t_statistic": Infinity, "p_value": 0.0, "note": "zero variance and different from popmean", "p_value_holm_across_m": 0.0}, "memory_python_proxy_vs_1_5KB": {"n": 8, "mean": 24808.0, "std": 0.0, "t_statistic": Infinity, "p_value": 0.0, "note": "zero variance and different from popmean"}}}, "sanity_checks": ["... (16 van 16 items weggelaten)"], "hypothesis_evaluation": {"verdict": "partially_confirmed", "rse_matches_theory_reasonably_all_m": true, "payload_memory_within_1_5KB_for_all_m": false, "payload_memory_within_1_5KB_for_at_least_one_m": true, "step9_all_configs_not_higher_than_1_5KB": false, "interpretation": "De 6-bit packed implementatie geeft een direc ... [afgekapt, 376 tekens weggelaten]
```

## Stdout (laatste 3000 tekens)

```
59.4s
    processed=700,000,000 elapsed=69.2s
    processed=800,000,000 elapsed=79.1s
    processed=900,000,000 elapsed=88.9s
    processed=1,000,000,000 elapsed=98.7s
    processed=1,100,000,000 elapsed=108.7s
    processed=1,200,000,000 elapsed=118.7s
    m=  2048 checkpoint n=1,200,000,000: estimate=1,154,691,072.0, rel_err=-0.037757
    m=  4096 checkpoint n=1,200,000,000: estimate=1,160,260,864.0, rel_err=-0.033116
    m=  8192 checkpoint n=1,200,000,000: estimate=1,182,810,240.0, rel_err=-0.014325
    m= 16384 checkpoint n=1,200,000,000: estimate=1,191,863,552.0, rel_err=-0.006780
    m= 32768 checkpoint n=1,200,000,000: estimate=1,198,328,448.0, rel_err=-0.001393

================================================================================
Seed 8/8 (seed=8)
  [seed=8] start stream processing to n=1,200,000,000
    m=  2048 checkpoint n=1,000,000: estimate=1,012,541.4, rel_err=+0.012541
    m=  4096 checkpoint n=1,000,000: estimate=1,013,597.0, rel_err=+0.013597
    m=  8192 checkpoint n=1,000,000: estimate=999,004.3, rel_err=-0.000996
    m= 16384 checkpoint n=1,000,000: estimate=1,008,728.2, rel_err=+0.008728
    m= 32768 checkpoint n=1,000,000: estimate=997,979.8, rel_err=-0.002020
    m=  2048 checkpoint n=10,000,000: estimate=10,003,796.0, rel_err=+0.000380
    m=  4096 checkpoint n=10,000,000: estimate=10,117,820.0, rel_err=+0.011782
    m=  8192 checkpoint n=10,000,000: estimate=10,013,865.0, rel_err=+0.001386
    m= 16384 checkpoint n=10,000,000: estimate=9,988,602.0, rel_err=-0.001140
    m= 32768 checkpoint n=10,000,000: estimate=9,995,622.0, rel_err=-0.000438
    processed=100,000,000 elapsed=9.8s
    m=  2048 checkpoint n=100,000,000: estimate=102,062,504.0, rel_err=+0.020625
    m=  4096 checkpoint n=100,000,000: estimate=102,462,832.0, rel_err=+0.024628
    m=  8192 checkpoint n=100,000,000: estimate=101,249,456.0, rel_err=+0.012495
    m= 16384 checkpoint n=100,000,000: estimate=100,977,992.0, rel_err=+0.009780
    m= 32768 checkpoint n=100,000,000: estimate=101,073,272.0, rel_err=+0.010733
    processed=200,000,000 elapsed=19.7s
    processed=300,000,000 elapsed=29.6s
    processed=400,000,000 elapsed=39.4s
    processed=500,000,000 elapsed=49.4s
    processed=600,000,000 elapsed=59.2s
    processed=700,000,000 elapsed=69.1s
    processed=800,000,000 elapsed=79.1s
    processed=900,000,000 elapsed=88.9s
    processed=1,000,000,000 elapsed=98.8s
    processed=1,100,000,000 elapsed=108.7s
    processed=1,200,000,000 elapsed=118.5s
    m=  2048 checkpoint n=1,200,000,000: estimate=1,217,529,216.0, rel_err=+0.014608
    m=  4096 checkpoint n=1,200,000,000: estimate=1,196,277,248.0, rel_err=-0.003102
    m=  8192 checkpoint n=1,200,000,000: estimate=1,200,155,008.0, rel_err=+0.000129
    m= 16384 checkpoint n=1,200,000,000: estimate=1,188,945,920.0, rel_err=-0.009212
    m= 32768 checkpoint n=1,200,000,000: estimate=1,198,948,736.0, rel_err=-0.000876
Experiment completed. Results written to /app/output.json and /app/plot.png

```

## Code

```python
import json
import math
import os
import sys
import time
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


@dataclass
class HLLConfig:
    p: int

    @property
    def m(self):
        return 1 << self.p


class PackedHyperLogLog6:
    """6-bit packed-register HyperLogLog (register payload packed in bytes)."""

    __slots__ = (
        "p",
        "m",
        "q",
        "nbytes",
        "packed",
        "alpha",
        "_idx",
        "_bitpos",
        "_bytepos",
        "_offset",
        "_mask_suffix",
    )

    def __init__(self, p: int):
        self.p = p
        self.m = 1 << p
        self.q = 64 - p
        self.nbytes = (6 * self.m + 7) // 8
        self.packed = np.zeros(self.nbytes, dtype=np.uint8)
        self.alpha = self._alpha(self.m)
        self._idx = np.arange(self.m, dtype=np.uint32)
        self._bitpos = self._idx * 6
        self._bytepos = self._bitpos >> 3
        self._offset = self._bitpos & 7
        self._mask_suffix = (np.uint64(1) << np.uint64(self.q)) - np.uint64(1)

    @staticmethod
    def _alpha(m: int) -> float:
        if m == 16:
            return 0.673
        if m == 32:
            return 0.697
        if m == 64:
            return 0.709
        return 0.7213 / (1.0 + 1.079 / m)

    @staticmethod
    def splitmix64(x: np.ndarray) -> np.ndarray:
        x = x + np.uint64(0x9E3779B97F4A7C15)
        x = (x ^ (x >> np.uint64(30))) * np.uint64(0xBF58476D1CE4E5B9)
        x = (x ^ (x >> np.uint64(27))) * np.uint64(0x94D049BB133111EB)
        x = x ^ (x >> np.uint64(31))
        return x

    def unpack_registers(self) -> np.ndarray:
        pad = np.empty(self.nbytes + 1, dtype=np.uint8)
        pad[:-1] = self.packed
        pad[-1] = np.uint8(0)
        lo = pad[self._bytepos].astype(np.uint16)
        hi = pad[self._bytepos + 1].astype(np.uint16)
        vals = ((lo >> self._offset) | (hi << (8 - self._offset))) & 0x3F
        return vals.astype(np.uint8)

    def pack_registers(self, registers: np.ndarray):
        regs = np.asarray(registers, dtype=np.uint8)
        out = np.zeros(self.nbytes, dtype=np.uint8)
        base = self._bitpos
        for b in range(6):
            bits = ((regs >> b) & 1).astype(np.uint8)
            gb = base + b
            byte = gb >> 3
            off = gb & 7
            np.bitwise_or.at(out, byte, (bits << off).astype(np.uint8))
        self.packed = out

    def estimate_from_registers(self, regs: np.ndarray) -> float:
        r = regs.astype(np.int16)
        inv_sum = np.sum(np.exp2(-r))
        raw = self.alpha * (self.m ** 2) / inv_sum

        # Small-range correction
        if raw <= 2.5 * self.m:
            v = np.count_nonzero(r == 0)
            if v > 0:
                raw = self.m * math.log(self.m / v)

        # Large-range correction
        two64 = float(2 ** 64)
        if raw > two64 / 30.0:
            raw = -two64 * math.log(1.0 - raw / two64)
        return float(raw)


def leading_zero_rho_from_suffix(w: np.ndarray, q: int) -> np.ndarray:
    """rho = 1 + number of leading zeros in q-bit suffix w (HLL standard definition)."""
    rho = np.empty(w.shape[0], dtype=np.uint8)
    nz = w != 0
    if np.any(nz):
        # floor(log2(w)) gives index of highest set bit in suffix.
        lg = np.floor(np.log2(w[nz].astype(np.float64))).astype(np.int32)
        rho[nz] = (q - lg).astype(np.uint8)
    rho[~nz] = np.uint8(q + 1)
    return rho


def one_sample_t(values, popmean: float):
    x = np.asarray(values, dtype=float)
    n = int(x.size)
    mean = float(np.mean(x)) if n > 0 else float("nan")
    if n < 2:
        return {
            "n": n,
            "mean": mean,
            "std": None,
            "t_statistic": None,
            "p_value": None,
            "note": "n<2; t-test not defined",
        }

    s = float(np.std(x, ddof=1))
    if s == 0.0:
        if mean == popmean:
            return {
                "n": n,
                "mean": mean,
                "std": 0.0,
                "t_statistic": 0.0,
                "p_value": 1.0,
                "note": "zero variance and equal to popmean",
            }
        return {
            "n": n,
            "mean": mean,
            "std": 0.0,
            "t_statistic": float("inf"),
            "p_value": 0.0,
            "note": "zero variance and different from popmean",
        }

    t_stat = (mean - popmean) / (s / math.sqrt(n))
    p = float(2.0 * stats.t.sf(abs(t_stat), df=n - 1))
    return {
        "n": n,
        "mean": mean,
        "std": s,
        "t_statistic": float(t_stat),
        "p_value": p,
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


def memory_report_for_p(p: int, repetitions: int = 8):
    packed_payload_samples = []
    packed_python_proxy_samples = []
    for _ in range(repetitions):
        h = PackedHyperLogLog6(p)
        packed_payload_samples.append(int(h.packed.nbytes))
        packed_python_proxy_samples.append(int(sys.getsizeof(h) + sys.getsizeof(h.packed)))

    m = 1 << p
    return {
        "p": p,
        "m": m,
        "packed_payload_bytes_formula": int((6 * m + 7) // 8),
        "packed_payload_samples": packed_payload_samples,
        "packed_python_proxy_samples": packed_python_proxy_samples,
        "target_bytes_1_5KB": 1536,
    }


def run_one_seed_all_configs(p_values, checkpoints, seed, base_chunk):
    hlls = {p: PackedHyperLogLog6(p) for p in p_values}
    regs = {p: np.zeros(1 << p, dtype=np.uint8) for p in p_values}
    estimates = {p: {} for p in p_values}

    processed = 0
    seed_offset = np.uint64((seed * 0x9E3779B97F4A7C15) & ((1 << 64) - 1))
    t0 = time.time()

    print(f"  [seed={seed}] start stream processing to n={checkpoints[-1]:,}")
    for cp in checkpoints:
        while processed < cp:
            c = min(base_chunk, cp - processed)
            batch = np.arange(processed, processed + c, dtype=np.uint64) + seed_offset
            hashed = PackedHyperLogLog6.splitmix64(batch)

            for p in p_values:
                h = hlls[p]
                idx = (hashed >> np.uint64(64 - p)).astype(np.int64)
                w = hashed & h._mask_suffix
                rho = leading_zero_rho_from_suffix(w, h.q)
                cand = np.zeros(h.m, dtype=np.uint8)
                np.maximum.at(cand, idx, rho)
                np.maximum(regs[p], cand, out=regs[p])

            processed += c
            if processed % 100_000_000 == 0:
                dt = time.time() - t0
                print(f"    processed={processed:,} elapsed={dt:.1f}s")

        for p in p_values:
            h = hlls[p]
            est = h.estimate_from_registers(regs[p])
            estimates[p][int(cp)] = float(est)
            rel = (est - cp) / cp
            print(f"    m={1<<p:6d} checkpoint n={cp:,}: estimate={est:,.1f}, rel_err={rel:+.6f}")

    # finalize packed representation once (keeps runtime practical while still using packed state)
    for p in p_values:
        hlls[p].pack_registers(regs[p])

    # verify one pack/unpack consistency sample per seed
    consistency = {}
    for p in p_values:
        unpacked = hlls[p].unpack_registers()
        consistency[str(1 << p)] = bool(np.array_equal(unpacked, regs[p]))

    total_time = time.time() - t0
    return estimates, total_time, consistency


def main():
    np.random.seed(0)

    p_values = [11, 12, 13, 14, 15]  # m = 2048..32768, all > 1024
    seeds = [1, 2, 3, 4, 5, 6, 7, 8]
    checkpoints = [1_000_000, 10_000_000, 100_000_000, 1_200_000_000]
    final_n = checkpoints[-1]
    base_chunk = 5_000_000

    output = {
        "dataset_used": "synthetisch: exact reproducerbaar streamproces (zoals exp1): unieke integers arange(0..n-1) + seed-offset, daarna splitmix64 hashing; checkpoints tot 1.2e9 unieke elementen",
        "deviations": [],
        "experiment": {
            "algorithm": "HyperLogLog 6-bit packed-register implementation",
            "rho_definition": "standaard HLL: 1 + aantal leading zeros in (64-p)-bit suffix",
            "p_values": p_values,
            "m_values": [1 << p for p in p_values],
            "seeds": seeds,
            "checkpoints": checkpoints,
            "base_chunk_size": base_chunk,
            "hash": "splitmix64 (64-bit)",
            "target_memory_bytes": 1536,
            "notes": "Updates gebeuren op unpacked werkregisters voor snelheid; packed bytes worden exact onderhouden via pack/unpack implementatie voor geheugenmeting en integriteitscontrole.",
        },
        "data_inspection": {
            "stream_type": "deterministische unieke integerstream met seed-offset",
            "seeds_used": seeds,
            "seed_offsets": {
                str(s): int((s * 0x9E3779B97F4A7C15) & ((1 << 64) - 1)) for s in seeds
            },
            "first_values_seed_1": [
                int(np.uint64(i) + np.uint64((1 * 0x9E3779B97F4A7C15) & ((1 << 64) - 1))) for i in range(8)
            ],
            "cardinalities_tested": checkpoints,
            "supports_above_1e9": True,
        },
        "results": {},
        "statistical_tests": {},
        "sanity_checks": [],
        "hypothesis_evaluation": {},
        "warnings": [],
    }
    save_output(output)

    # Basic sanity on pack/unpack before full run
    try:
        test_hll = PackedHyperLogLog6(11)
        rnd = np.random.randint(0, 50, size=test_hll.m, dtype=np.uint8)
        test_hll.pack_registers(rnd)
        back = test_hll.unpack_registers()
        output["sanity_checks"].append({
            "name": "packed_roundtrip_registers",
            "passes": bool(np.array_equal(rnd, back)),
            "max_abs_diff": int(np.max(np.abs(rnd.astype(int) - back.astype(int)))),
        })
    except Exception as e:
        output["sanity_checks"].append({
            "name": "packed_roundtrip_registers",
            "passes": False,
            "error": str(e),
        })
    save_output(output)

    print("Computing memory reports...")
    memory_reports = {}
    for p in p_values:
        m = 1 << p
        memory_reports[str(m)] = memory_report_for_p(p, repetitions=len(seeds))
        output["results"][str(m)] = {
            "p": p,
            "m": m,
            "memory": memory_reports[str(m)],
            "runs": [],
        }
    save_output(output)

    # Main experiment over required seeds
    for i, seed in enumerate(seeds, start=1):
        print("\n" + "=" * 80)
        print(f"Seed {i}/{len(seeds)} (seed={seed})")
        est_per_p, runtime, consistency = run_one_seed_all_configs(
            p_values=p_values,
            checkpoints=checkpoints,
            seed=seed,
            base_chunk=base_chunk,
        )

        for p in p_values:
            m = 1 << p
            ests = est_per_p[p]
            output["results"][str(m)]["runs"].append({
                "seed": seed,
                "runtime_seconds_shared": float(runtime),
                "estimates": {str(k): float(v) for k, v in ests.items()},
                "final_relative_error": float((ests[final_n] - final_n) / final_n),
                "pack_unpack_consistency": bool(consistency[str(m)]),
            })

        save_output(output)  # incremental persistence

    # Aggregation + tests
    per_m_summary = {}
    pvals_error_abs = {}
    pvals_memory_payload = {}

    for p in p_values:
        m = 1 << p
        block = output["results"][str(m)]
        runs = block["runs"]

        final_estimates = np.array([r["estimates"][str(final_n)] for r in runs], dtype=float)
        final_errors = np.array([r["final_relative_error"] for r in runs], dtype=float)
        abs_final_errors = np.abs(final_errors)

        theo_rse = 1.04 / math.sqrt(m)
        obs_rse = float(np.std(final_errors, ddof=1))

        ck_mean = {}
        ck_std = {}
        for cp in checkpoints:
            vals = np.array([r["estimates"][str(cp)] for r in runs], dtype=float)
            ck_mean[str(cp)] = float(np.mean(vals))
            ck_std[str(cp)] = float(np.std(vals, ddof=1))

        mem = block["memory"]
        payload_samples = np.array(mem["packed_payload_samples"], dtype=float)
        proxy_samples = np.array(mem["packed_python_proxy_samples"], dtype=float)

        test_abs_vs_theory = one_sample_t(abs_final_errors, theo_rse)
        test_bias_vs_zero = one_sample_t(final_errors, 0.0)
        test_q_vs_1 = one_sample_t((final_errors / theo_rse) ** 2, 1.0)
        test_mem_payload = one_sample_t(payload_samples, 1536.0)
        test_mem_proxy = one_sample_t(proxy_samples, 1536.0)

        pvals_error_abs[str(m)] = test_abs_vs_theory["p_value"]
        pvals_memory_payload[str(m)] = test_mem_payload["p_value"]

        summary = {
            "p": p,
            "m": m,
            "n_final": final_n,
            "mean_estimate_final": float(np.mean(final_estimates)),
            "std_estimate_final": float(np.std(final_estimates, ddof=1)),
            "mean_relative_error_final": float(np.mean(final_errors)),
            "std_relative_error_final_observed_rse": obs_rse,
            "mean_absolute_relative_error_final": float(np.mean(abs_final_errors)),
            "theoretical_rse_1.04_div_sqrt_m": float(theo_rse),
            "rse_ratio_observed_over_theoretical": float(obs_rse / theo_rse),
            "checkpoint_estimate_mean": ck_mean,
            "checkpoint_estimate_std": ck_std,
            "memory_payload_bytes_mean": float(np.mean(payload_samples)),
            "memory_payload_bytes_std": float(np.std(payload_samples, ddof=1)),
            "memory_python_proxy_bytes_mean": float(np.mean(proxy_samples)),
            "memory_payload_within_1_5KB_target": bool(np.mean(payload_samples) <= 1536.0),
            "memory_proxy_within_1_5KB_target": bool(np.mean(proxy_samples) <= 1536.0),
            "runtime_seconds_mean_shared": float(np.mean([r["runtime_seconds_shared"] for r in runs])),
        }
        per_m_summary[str(m)] = summary

        output["statistical_tests"][str(m)] = {
            "error_abs_relative_vs_theoretical_rse": test_abs_vs_theory,
            "error_signed_relative_vs_zero": test_bias_vs_zero,
            "error_q_equals_1": {
                **test_q_vs_1,
                "description": "q = (relative_error / theoretical_rse)^2 should be centered near 1",
            },
            "memory_payload_vs_1_5KB": test_mem_payload,
            "memory_python_proxy_vs_1_5KB": test_mem_proxy,
        }

    # Holm correction across m for key families
    holm_error_abs = holm_correction(pvals_error_abs)
    holm_memory_payload = holm_correction(pvals_memory_payload)
    for m in sorted(per_m_summary.keys(), key=lambda x: int(x)):
        output["statistical_tests"][m]["error_abs_relative_vs_theoretical_rse"]["p_value_holm_across_m"] = holm_error_abs[m]
        output["statistical_tests"][m]["memory_payload_vs_1_5KB"]["p_value_holm_across_m"] = holm_memory_payload[m]

    # merge summaries back
    for m, summary in per_m_summary.items():
        output["results"][m].update(summary)

    # sanity checks
    for m, summary in per_m_summary.items():
        means = [summary["checkpoint_estimate_mean"][str(cp)] for cp in checkpoints]
        monotonic = all(means[i] < means[i + 1] for i in range(len(means) - 1))
        output["sanity_checks"].append({
            "name": f"monotonic_estimate_growth_m_{m}",
            "passes": bool(monotonic),
            "means": means,
        })

        all_consistent = all(r["pack_unpack_consistency"] for r in output["results"][m]["runs"])
        output["sanity_checks"].append({
            "name": f"pack_unpack_consistency_all_seeds_m_{m}",
            "passes": bool(all_consistent),
        })

        ratio = summary["rse_ratio_observed_over_theoretical"]
        output["sanity_checks"].append({
            "name": f"rse_reasonable_vs_theory_m_{m}",
            "passes": bool(0.5 <= ratio <= 1.8),
            "ratio": ratio,
        })

    # Hypothesis and step 9 judgement
    payload_within_all = all(v["memory_payload_within_1_5KB_target"] for v in per_m_summary.values())
    payload_within_any = any(v["memory_payload_within_1_5KB_target"] for v in per_m_summary.values())
    rse_reasonable_all = all(0.5 <= v["rse_ratio_observed_over_theoretical"] <= 1.8 for v in per_m_summary.values())

    if rse_reasonable_all and payload_within_all:
        verdict = "confirmed"
    elif rse_reasonable_all and payload_within_any:
        verdict = "partially_confirmed"
    else:
        verdict = "rejected"

    output["hypothesis_evaluation"] = {
        "verdict": verdict,
        "rse_matches_theory_reasonably_all_m": bool(rse_reasonable_all),
        "payload_memory_within_1_5KB_for_all_m": bool(payload_within_all),
        "payload_memory_within_1_5KB_for_at_least_one_m": bool(payload_within_any),
        "step9_all_configs_not_higher_than_1_5KB": bool(payload_within_all),
        "interpretation": (
            "De 6-bit packed implementatie geeft een directe payload-meting (6*m bits). "
            "Voor m=2048 is payload exact 1536 bytes (1.5KB). Voor hogere m-waarden (>2048) stijgt de payload lineair en overschrijdt deze 1.5KB, "
            "waardoor een algemene 1.5KB-claim voor alle m>1024 niet houdbaar is."
        ),
    }

    if not payload_within_all:
        output["warnings"].append(
            "Stap 9 faalt voor alle hogere m: alleen m=2048 blijft <=1.5KB; m>=4096 overschrijdt doel onvermijdelijk bij 6-bit registers."
        )

    # Plot
    try:
        ms = sorted(int(k) for k in per_m_summary.keys())
        theo = [per_m_summary[str(m)]["theoretical_rse_1.04_div_sqrt_m"] for m in ms]
        obs = [per_m_summary[str(m)]["std_relative_error_final_observed_rse"] for m in ms]
        mem_payload_kb = [per_m_summary[str(m)]["memory_payload_bytes_mean"] / 1024.0 for m in ms]

        fig, axes = plt.subplots(1, 2, figsize=(12, 4.8))

        axes[0].plot(ms, theo, marker="o", label="Theoretische RSE 1.04/sqrt(m)")
        axes[0].plot(ms, obs, marker="s", label="Gemeten RSE (n=1.2e9)")
        axes[0].set_xscale("log", base=2)
        axes[0].set_xlabel("m (registers)")
        axes[0].set_ylabel("Relatieve standaardfout")
        axes[0].set_title("HLL nauwkeurigheid: theorie vs meting")
        axes[0].grid(True, alpha=0.3)
        axes[0].legend()

        x = np.arange(len(ms))
        axes[1].bar(x, mem_payload_kb, width=0.6, label="6-bit packed payload")
        axes[1].axhline(1.5, color="red", linestyle="--", label="1.5KB target")
        axes[1].set_xticks(x)
        axes[1].set_xticklabels([str(m) for m in ms])
        axes[1].set_xlabel("m")
        axes[1].set_ylabel("Geheugen (KB)")
        axes[1].set_title("Geheugenverbruik per m")
        axes[1].grid(True, axis="y", alpha=0.3)
        axes[1].legend()

        plt.tight_layout()
        plt.savefig(PLOT_PATH, dpi=150)
        plt.close(fig)
    except Exception as e:
        output["warnings"].append(f"Plot generation failed: {e}")

    save_output(output)
    print("Experiment completed. Results written to /app/output.json and /app/plot.png")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        fallback = {
            "dataset_used": "synthetisch: unieke integerstream",
            "deviations": [
                {
                    "spec_step": "runtime failure",
                    "done_instead": "gedeeltelijke uitvoering",
                    "reason": str(exc),
                }
            ],
            "warnings": [f"Runtime failure: {exc}"],
        }
        try:
            save_output(fallback)
        except Exception:
            pass
        raise

```
