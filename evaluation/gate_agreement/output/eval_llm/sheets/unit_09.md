# Eenheid 09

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
{"dataset_used": "synthetisch: unieke integerstream (arange) + seed-offset, gehasht met splitmix64; cardinaliteiten [1e6, 1e7, 1e8, 1.2e9]", "deviations": [{"spec_step": "1", "done_instead": "rho bepaald via trailing-zero positie in suffixbits i.p.v. leading-zero positie.", "reason": "Onder uniforme hashing distributie-equivalent, maar vectoriseerbaar in NumPy."}], "experiment": {"algorithm": "HyperLogLog with 6-bit packed registers", "p_values": [11, "... (3 van 4 items weggelaten; mean=12.5, min=11, max=14)"], "m_values": [2048, "... (3 van 4 items weggelaten; mean=7680.0, min=2048, max=16384)"], "seeds": [1, "... (7 van 8 items weggelaten; mean=4.5, min=1, max=8)"], "checkpoints": [1000000, "... (3 van 4 items weggelaten; mean=327750000.0, min=1000000, max=1200000000)"], "base_chunk_size": 5000000, "hash": "splitmix64 (64-bit)", "memory_target_bytes": 1536}, "data_inspection": {"stream_type": "synthetic deterministic integer stream", "example_first_values_seed_1": [11400714819323198485, "... (4 van 5 items weggelaten; mean=1.14007148193232e+19, min=11400714819323198485, max=11400714819323198489)"], "cardinalities_tested": [1000000, "... (3 van 4 items weggelaten; mean=327750000.0, min=1000000, max=1200000000)"], "supports_above_1e9": true}, "results": {"2048": {"p": 11, "m": 2048, "runs": [{"seed": 1, "runtime_seconds_shared": 103.197, "estimates": {"1000000": 987407.812, "10000000": 9791505.0, "100000000": 98005560.0, "1200000000": 1160108928.0}, "final_relative_error": -0.033}, "... (7 van 8 items weggelaten)"], "memory": {"p": 11, "m": 2048, "packed_payload_bytes": 1536, "packed_payload_samples": [1536, "... (7 van 8 items weggelaten; mean=1536.0, min=1536, max=1536)"], "packed_python_proxy_samples": [1744, "... (7 van 8 items weggelaten; mean=1744.0, min=1744, max=1744)"], "byte_register_python_proxy_samples": [2216, "... (7 van 8 items weggelaten; mean=2216.0, min=2216, max=2216)"], "theoretical_target_1_5KB_bytes": 1536}, "n_final": 1200000000, "mean_estimate_final": 1191161744.0, "std_estimate_final": 20667277.486, "standard_error_of_mean_estimate_final": 7306986.03, "mean_relative_error_final": -0.007, "std_relative_error_final_observed_rse": 0.017, "theoretical_rse_1.04_div_sqrt_m": 0.023, "rse_ratio_observed_over_theoretical": 0.749, "mean_absolute_relative_error_final": 0.016, "checkpoint_estimate_mean": {"1000000": 991624.07, "10000000": 10080824.0, "100000000": 100239517.0, "1200000000": 1191161744.0}, "checkpoint_estimate_std": {"1000000": 22780.665, "10000000": 204946.512, "100000000": 3096723.431, "1200000000": 20667277.486}, "memory_payload_bytes_mean": 1536.0, "memory_python_proxy_bytes_mean": 1744.0, "memory_payload_within_1_5KB_target": true, "memory_proxy_within_1_5KB_target": false, "runtime_seconds_mean_shared": 102.345}, "4096": {"p": 12, "m": 4096, "runs": [{"seed": 1, "runtime_seconds_shared": 103.197, "estimates": {"1000000": 994808.938, "10000000": 9909378.0, "100000000": 98987856.0, "1200000000": 1198784384.0}, "final_relative_error": -0.001}, "... (7 van 8 items weggelaten)"], "memory": {"p": 12, "m": 4096, "packed_payload_bytes": 3072, "packed_payload_samples": [3072, "... (7 van 8 items weggelaten; mean=3072.0, min=3072, max=3072)"], "packed_python_proxy_samples": [3280, "... (7 van 8 items weggelaten; mean=3280.0, min=3280, max=3280)"], "byte_register_python_proxy_samples": [4264, "... (7 van 8 items weggelaten; mean=4264.0, min=4264, max=4264)"], "theoretical_target_1_5KB_bytes": 1536}, "n_final": 1200000000, "mean_estimate_final": 1208107248.0, "std_estimate_final": 16045744.464, "standard_error_of_mean_estimate_final": 5673027.36, "mean_relative_error_final": 0.007, "std_relative_error_final_observed_rse": 0.013, "theoretical_rse_1.04_div_sqrt_m": 0.016, "rse_ratio_observed_over_theoretical": 0.823, "mean_absolute_relative_error_final": 0.012, "checkpoint_estimate_mean": {"1000000": 996767.305, "10000000": 9993203.75, "100000000": 100123943.0, "1200000000": 1208107248.0}, "checkpoint_estimate_std": {"1000000": 12052.524, "10000000": 167616.783, "100000000": 1923009.86, "1200000000": 16045744.464}, "memory_payload_bytes_mean": 3072.0, "memory_python_proxy_bytes_mean": 3280.0, "memory_payload_within_1_5KB_target": false, "memory_proxy_within_1_5KB_target": false, "runtime_seconds_mean_shared": 102.345}, "8192": {"p": 13, "m": 8192, "runs": [{"seed": 1, "runtime_seconds_shared": 103.197, "estimates": {"1000000": 1011765.5, "10000000": 10052270.0, "100000000": 98183616.0, "1200000000": 1193966720.0}, "final_relative_error": -0.005}, "... (7 van 8 items weggelaten)"], "memory": {"p": 13, "m": 8192, "packed_payload_bytes": 6144, "packed_payload_samples": [6144, "... (7 van 8 items weggelaten; mean=6144.0, min=6144, max=6144)"], "packed_python_proxy_samples": [6352, "... (7 van 8 items weggelaten; mean=6352.0, min=6352, max=6352)"], "byte_register_python_proxy_samples": [8360, "... (7 van 8 items weggelaten; mean=8360.0, min=8360, max=8360)"], "theoretical_target_1_5KB_bytes": 1536}, "n_final": 1200000000, "mean_estimate_final": 1199364816.0, "std_estimate_final": 8390588.538, "standard_error_of_mean_estimate_final": 2966521.027, "mean_relative_error_final": -0.001, "std_relative_error_final_observed_rse": 0.007, "theoretical_rse_1.04_div_sqrt_m": 0.011, "rse_ratio_observed_over_theoretical": 0.609, "mean_absolute_relative_error_final": 0.005, "checkpoint_estimate_mean": {"1000000": 1003660.539, "10000000": 10052840.625, "100000000": 100170291.0, "1200000000": 1199364816.0}, "checkpoint_estimate_std": {"1000000": 9778.564, "10000000": 115885.525, "100000000": 1796875.578, "1200000000": 8390588.538}, "memory_payload_bytes_mean": 6144.0, "memory_python_proxy_bytes_mean": 6352.0, "memory_payload_within_1_5KB_target": false, "memory_proxy_within_1_5KB_target": false, "runtime_seconds_mean_shared": 102.345}, "16384": {"p": 14, "m": 16384, "runs": [{"seed": 1, "runtime_seconds_shared": 103.197, "estimates": {"1000000": 1000077.5, "10000000": 10051900.0, "100000000": 98217112.0, "1200000000": 1199794944.0}, "final_relative_error": -0.0}, "... (7 van 8 items weggelaten)"], "memory": {"p": 14, "m": 16384, "packed_payload_bytes": 12288, "packed_payload_samples": [12288, "... (7 van 8 items weggelaten; mean=12288.0, min=12288, max=12288)"], "packed_python_proxy_samples": [12496, "... (7 van 8 items weggelaten; mean=12496.0, min=12496, max=12496)"], "byte_register_python_proxy_samples": [16552, "... (7 van 8 items weggelaten; mean=16552.0, min=16552, max=16552)"], "theoretical_target_1_5KB_bytes": 1536}, "n_final": 1200000000, "mean_estimate_final": 1202015904.0, "std_estimate_final": 7033664.096, "standard_error_of_mean_estimate_final": 2486775.789, "mean_relative_error_final": 0.002, "std_relative_error_final_observed_rse": 0.006, "theoretical_rse_1.04_div_sqrt_m": 0.008, "rse_ratio_observed_over_theoretical": 0.721, "mean_absolute_relative_error_final": 0.005, "checkpoint_estimate_mean": {"1000000": 1002426.305, "10000000": 10019416.625, "100000000": 100069857.0, "1200000000": 1202015904.0}, "checkpoint_estimate_std": {"1000000": 6711.549, "10000000": 72225.356, "100000000": 1147410.883, "1200000000": 7033664.096}, "memory_payload_bytes_mean": 12288.0, "memory_python_proxy_bytes_mean": 12496.0, "memory_payload_within_1_5KB_target": false, "memory_proxy_within_1_5KB_target": false, "runtime_seconds_mean_shared": 102.345}}, "statistical_tests": {"2048": {"error_t_test_q_equals_1": {"description": "One-sample t-test on q=(relative_error/theoretical_rse)^2 against mean 1", "t_statistic": -1.742, "p_value": 0.125, "sample_mean_q": 0.594}, "error_t_test_bias_equals_0": {"description": "One-sample t-test on signed relative errors against mean 0", "t_statistic": -1.21, "p_value": 0.266, "sample_mean_error": -0.007}, "memory_t_test_payload_vs_1_5KB": {"n": 8, "mean": 1536.0, "std": 0.0, "t_statistic": 0.0, "p_value": 1.0, "note": "zero variance and equal to popmean"}, "memory_t_test_python_proxy_vs_1_5KB": {"n": 8, "mean": 1744.0, "std": 0.0, "t_statistic": Infinity, "p_value": 0.0, "note": "zero variance and different from popmean"}}, "4096": {"error_t_test_q_equals_1": {"description": "One-sample t-test on q=(relative_error/theoretical_rse)^2 against mean 1", "t_statistic": -0.665, "p_value": 0.527, "sample_mean_q": 0.765}, "error_t_test_bias_equals_0": {"description": "One-sample t-test on signed relative errors against mean 0", "t_statistic": 1.429, "p_value": 0.196, "sample_mean_error": 0.007}, "memory_t_test_payload_vs_1_5KB": {"n": 8, "mean": 3072.0, "std": 0.0, "t_statistic": Infinity, "p_value": 0.0, "note": "zero variance and different from popmean"}, "memory_t_test_python_proxy_vs_1_5KB": {"n": 8, "mean": 3280.0, "std": 0.0, "t_statistic": Infinity, "p_value": 0.0, "note": "zero variance and different from popmean"}}, "8192": {"error_t_test_q_equals_1": {"description": "One-sample t-test on q=(relative_error/theoretical_rse)^2 against mean 1", "t_statistic": -4.114, "p_value": 0.004, "sample_mean_q": 0.326}, "error_t_test_bias_equals_0": {"description": "One-sample t-test on signed relative errors against mean 0", "t_statistic": -0.214, "p_value": 0.837, "sample_mean_error": -0.001}, "memory_t_test_payload_vs_1_5KB": {"n": 8, "mean": 6144.0, "std": 0.0, "t_statistic": Infinity, "p_value": 0.0, "note": "zero variance and different from popmean"}, "memory_t_test_python_proxy_vs_1_5KB": {"n": 8, "mean": 6352.0, "std": 0.0, "t_statistic": Infinity, "p_value": 0.0, "note": "zero variance and different from popmean"}}, "16384": {"error_t_test_q_equals_1": {"description": "One-sample t-test on q=(relative_error/theoretical_rse)^2 against mean 1", "t_statistic": -3.448, "p_value": 0.011, "sample_mean_q": 0.498}, "error_t_test_bias_equals_0": {"description": "One-sample t-test on signed relative errors against mean 0", "t_statistic": 0.811, "p_value": 0.444, "sample_mean_error": 0.002}, "memory_t_test_payload_vs_1_5KB": {"n": 8, "mean": 12288.0, "std": 0.0, "t_statistic": Infinity, "p_value": 0.0, "note": "zero variance and different from popmean"}, "memory_t_test_python_proxy_vs_1_5KB": {"n": 8, "mean": 12496.0, "std": 0.0, "t_statistic": Infinity, "p_value": 0.0, "note": "zero variance and different from popmean"}}}, "sanity_checks": [{"name": "packed_roundtrip_registers", "passes": true, "max_abs_diff": 0}, "... (12 van 13 items weggelaten)"], "hypothesis_evaluation": {"verdict": "partially_confirmed", "rse_matches_theory_for_all_tested_m": true, "memory_payload_within_1_5KB_for_all_tested_m": false, "memory_payload_within_1_5KB_for_at_least_one_tested_m": true, "step9_all_configs_not_higher_than_1_5KB": false, "interpretation": "6-bit packing geeft een preciezere meting van pure register-payload (6*m bits) en verkleint de representatiebias t.o.v. byte-register proxy. Voor m=2048 is payload exact 1.5KB; voor hogere m (4096, 8192, 16384) ligt payload noodzakelijk boven 1.5KB, dus de claim houdt niet voor alle m>1024."}, "warnings": ["Niet alle m>1024 configuraties blijven <=1.5KB payload; alleen m=2048 haalt exact 1.5KB met 6-bit packing."]}
```

## Stdout (laatste 3000 tekens)

```
n=100,000,000: estimate=101,182,488.0, rel_err=0.011825
    p=13 m=8192 checkpoint n=100,000,000: estimate=101,250,600.0, rel_err=0.012506
    p=14 m=16384 checkpoint n=100,000,000: estimate=100,277,736.0, rel_err=0.002777
    processed=200,000,000 elapsed=16.8s
    processed=300,000,000 elapsed=25.3s
    processed=400,000,000 elapsed=33.8s
    processed=500,000,000 elapsed=42.3s
    processed=600,000,000 elapsed=50.8s
    processed=700,000,000 elapsed=59.6s
    processed=800,000,000 elapsed=68.2s
    processed=900,000,000 elapsed=76.8s
    processed=1,000,000,000 elapsed=85.2s
    processed=1,100,000,000 elapsed=93.8s
    processed=1,200,000,000 elapsed=102.3s
    p=11 m=2048 checkpoint n=1,200,000,000: estimate=1,187,776,896.0, rel_err=-0.010186
    p=12 m=4096 checkpoint n=1,200,000,000: estimate=1,214,214,272.0, rel_err=0.011845
    p=13 m=8192 checkpoint n=1,200,000,000: estimate=1,203,787,520.0, rel_err=0.003156
    p=14 m=16384 checkpoint n=1,200,000,000: estimate=1,198,614,912.0, rel_err=-0.001154

===========================================================================
Seed 8/8 (seed=8)
    p=11 m=2048 checkpoint n=1,000,000: estimate=994,369.8, rel_err=-0.005630
    p=12 m=4096 checkpoint n=1,000,000: estimate=1,016,067.3, rel_err=0.016067
    p=13 m=8192 checkpoint n=1,000,000: estimate=1,009,059.6, rel_err=0.009060
    p=14 m=16384 checkpoint n=1,000,000: estimate=997,713.5, rel_err=-0.002286
    p=11 m=2048 checkpoint n=10,000,000: estimate=10,331,174.0, rel_err=0.033117
    p=12 m=4096 checkpoint n=10,000,000: estimate=10,338,855.0, rel_err=0.033885
    p=13 m=8192 checkpoint n=10,000,000: estimate=10,173,775.0, rel_err=0.017378
    p=14 m=16384 checkpoint n=10,000,000: estimate=10,161,030.0, rel_err=0.016103
    processed=100,000,000 elapsed=8.4s
    p=11 m=2048 checkpoint n=100,000,000: estimate=105,064,040.0, rel_err=0.050640
    p=12 m=4096 checkpoint n=100,000,000: estimate=104,070,304.0, rel_err=0.040703
    p=13 m=8192 checkpoint n=100,000,000: estimate=103,605,016.0, rel_err=0.036050
    p=14 m=16384 checkpoint n=100,000,000: estimate=101,449,040.0, rel_err=0.014490
    processed=200,000,000 elapsed=16.9s
    processed=300,000,000 elapsed=25.5s
    processed=400,000,000 elapsed=34.0s
    processed=500,000,000 elapsed=42.5s
    processed=600,000,000 elapsed=51.1s
    processed=700,000,000 elapsed=59.7s
    processed=800,000,000 elapsed=68.3s
    processed=900,000,000 elapsed=76.9s
    processed=1,000,000,000 elapsed=85.5s
    processed=1,100,000,000 elapsed=94.0s
    processed=1,200,000,000 elapsed=102.6s
    p=11 m=2048 checkpoint n=1,200,000,000: estimate=1,212,829,952.0, rel_err=0.010692
    p=12 m=4096 checkpoint n=1,200,000,000: estimate=1,234,022,144.0, rel_err=0.028352
    p=13 m=8192 checkpoint n=1,200,000,000: estimate=1,211,636,224.0, rel_err=0.009697
    p=14 m=16384 checkpoint n=1,200,000,000: estimate=1,209,420,032.0, rel_err=0.007850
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
    """HyperLogLog with 6-bit packed registers (payload-level packing)."""

    __slots__ = ("p", "m", "nbytes", "packed", "alpha", "maxbits", "mask", "_idx")

    def __init__(self, p: int):
        self.p = p
        self.m = 1 << p
        self.nbytes = (6 * self.m + 7) // 8
        self.packed = np.zeros(self.nbytes, dtype=np.uint8)
        self.alpha = self._alpha(self.m)
        self.maxbits = 64 - p
        self.mask = (np.uint64(1) << np.uint64(self.maxbits)) - np.uint64(1)
        self._idx = np.arange(self.m, dtype=np.uint32)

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

        bitpos = self._idx * 6
        bytepos = bitpos >> 3
        offset = bitpos & 7

        lo = pad[bytepos].astype(np.uint16)
        hi = pad[bytepos + 1].astype(np.uint16)
        vals = ((lo >> offset) | (hi << (8 - offset))) & 0x3F
        return vals.astype(np.uint8)

    def pack_registers(self, registers: np.ndarray):
        regs = np.asarray(registers, dtype=np.uint8)
        out = np.zeros(self.nbytes, dtype=np.uint8)
        base = self._idx * 6

        for b in range(6):
            bits = ((regs >> b) & 1).astype(np.uint8)
            gb = base + b
            byte = gb >> 3
            off = gb & 7
            np.bitwise_or.at(out, byte, (bits << off).astype(np.uint8))

        self.packed = out

    def add_hashed_batch(self, hashed: np.ndarray):
        idx = (hashed >> np.uint64(64 - self.p)).astype(np.int64)
        w = hashed & self.mask

        # Equivalent geometric variant: trailing-zero location on suffix bits.
        low = w & (-w)
        tz = np.where(w != 0, np.log2(low).astype(np.int16), self.maxbits)
        rho = (tz + 1).astype(np.uint8)

        # Per-register max in this batch
        cand = np.zeros(self.m, dtype=np.uint8)
        np.maximum.at(cand, idx, rho)

        # Merge into packed state
        regs = self.unpack_registers()
        np.maximum(regs, cand, out=regs)
        self.pack_registers(regs)

    def estimate(self) -> float:
        regs = self.unpack_registers().astype(np.int16)
        inv_sum = np.sum(np.exp2(-regs))
        raw = self.alpha * (self.m ** 2) / inv_sum

        if raw <= 2.5 * self.m:
            v = np.count_nonzero(regs == 0)
            if v > 0:
                raw = self.m * math.log(self.m / v)

        two64 = float(2 ** 64)
        if raw > two64 / 30.0:
            raw = -two64 * math.log(1.0 - raw / two64)

        return float(raw)


class ByteRegisterHLLMemoryProxy:
    """Only for memory-comparison context with classic uint8 registers."""

    __slots__ = ("p", "m", "registers")

    def __init__(self, p: int):
        self.p = p
        self.m = 1 << p
        self.registers = np.zeros(self.m, dtype=np.uint8)


def one_sample_t(values, popmean: float):
    x = np.asarray(values, dtype=float)
    n = int(x.size)
    mean = float(np.mean(x))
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


def memory_report_for_p(p: int, repetitions: int = 8):
    packed_payload = []
    packed_proxy = []
    byte_proxy = []

    for _ in range(repetitions):
        h = PackedHyperLogLog6(p)
        payload = int(h.packed.nbytes)
        proxy = int(sys.getsizeof(h) + sys.getsizeof(h.packed))
        packed_payload.append(payload)
        packed_proxy.append(proxy)

        b = ByteRegisterHLLMemoryProxy(p)
        byte_proxy.append(int(sys.getsizeof(b) + sys.getsizeof(b.registers)))

    m = 1 << p
    return {
        "p": p,
        "m": m,
        "packed_payload_bytes": int((6 * m + 7) // 8),
        "packed_payload_samples": packed_payload,
        "packed_python_proxy_samples": packed_proxy,
        "byte_register_python_proxy_samples": byte_proxy,
        "theoretical_target_1_5KB_bytes": 1536,
    }


def run_one_seed_all_configs(p_values, checkpoints, seed, base_chunk):
    hlls = {p: PackedHyperLogLog6(p) for p in p_values}
    estimates = {p: {} for p in p_values}

    processed = 0
    seed_offset = np.uint64((seed * 0x9E3779B97F4A7C15) & ((1 << 64) - 1))
    t0 = time.time()

    for cp in checkpoints:
        while processed < cp:
            c = min(base_chunk, cp - processed)
            batch = np.arange(processed, processed + c, dtype=np.uint64) + seed_offset
            hashed = PackedHyperLogLog6.splitmix64(batch)
            for p in p_values:
                hlls[p].add_hashed_batch(hashed)
            processed += c

            if processed % 100_000_000 == 0:
                dt = time.time() - t0
                print(f"    processed={processed:,} elapsed={dt:.1f}s")

        for p in p_values:
            est = hlls[p].estimate()
            estimates[p][int(cp)] = float(est)
            rel = (est - cp) / cp
            print(f"    p={p} m={1<<p} checkpoint n={cp:,}: estimate={est:,.1f}, rel_err={rel:.6f}")

    total_time = time.time() - t0
    return estimates, total_time


def main():
    np.random.seed(0)

    p_values = [11, 12, 13, 14]  # all >1024 in m
    seeds = [1, 2, 3, 4, 5, 6, 7, 8]
    checkpoints = [1_000_000, 10_000_000, 100_000_000, 1_200_000_000]
    final_n = checkpoints[-1]
    base_chunk = 5_000_000

    output = {
        "dataset_used": "synthetisch: unieke integerstream (arange) + seed-offset, gehasht met splitmix64; cardinaliteiten [1e6, 1e7, 1e8, 1.2e9]",
        "deviations": [],
        "experiment": {
            "algorithm": "HyperLogLog with 6-bit packed registers",
            "p_values": p_values,
            "m_values": [1 << p for p in p_values],
            "seeds": seeds,
            "checkpoints": checkpoints,
            "base_chunk_size": base_chunk,
            "hash": "splitmix64 (64-bit)",
            "memory_target_bytes": 1536,
        },
        "data_inspection": {
            "stream_type": "synthetic deterministic integer stream",
            "example_first_values_seed_1": [
                int((np.uint64(i) + np.uint64((1 * 0x9E3779B97F4A7C15) & ((1 << 64) - 1))))
                for i in range(5)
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

    output["deviations"].append({
        "spec_step": "1",
        "done_instead": "rho bepaald via trailing-zero positie in suffixbits i.p.v. leading-zero positie.",
        "reason": "Onder uniforme hashing distributie-equivalent, maar vectoriseerbaar in NumPy.",
    })

    save_output(output)

    # sanity: pack/unpack roundtrip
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

    # Memory reports first
    memory_reports = {}
    print("Computing memory reports...")
    for p in p_values:
        rep = memory_report_for_p(p, repetitions=len(seeds))
        memory_reports[str(1 << p)] = rep

    # initialize result containers
    for p in p_values:
        m = 1 << p
        output["results"][str(m)] = {
            "p": p,
            "m": m,
            "runs": [],
            "memory": memory_reports[str(m)],
        }

    save_output(output)

    # Main experiment
    for seed_idx, seed in enumerate(seeds, start=1):
        print("\n" + "=" * 75)
        print(f"Seed {seed_idx}/{len(seeds)} (seed={seed})")

        estimates_per_p, runtime = run_one_seed_all_configs(
            p_values=p_values,
            checkpoints=checkpoints,
            seed=seed,
            base_chunk=base_chunk,
        )

        for p in p_values:
            m = 1 << p
            ests = estimates_per_p[p]
            rec = {
                "seed": seed,
                "runtime_seconds_shared": float(runtime),
                "estimates": {str(k): float(v) for k, v in ests.items()},
                "final_relative_error": float((ests[final_n] - final_n) / final_n),
            }
            output["results"][str(m)]["runs"].append(rec)

        save_output(output)

    # Aggregate + stats
    per_m_summary = {}
    for p in p_values:
        m = 1 << p
        block = output["results"][str(m)]
        runs = block["runs"]

        final_estimates = np.array([r["estimates"][str(final_n)] for r in runs], dtype=float)
        final_errors = np.array([r["final_relative_error"] for r in runs], dtype=float)
        abs_err = np.abs(final_errors)

        theo_rse = 1.04 / math.sqrt(m)
        obs_rse = float(np.std(final_errors, ddof=1))

        per_checkpoint_mean = {}
        per_checkpoint_std = {}
        for cp in checkpoints:
            vals = np.array([r["estimates"][str(cp)] for r in runs], dtype=float)
            per_checkpoint_mean[str(cp)] = float(np.mean(vals))
            per_checkpoint_std[str(cp)] = float(np.std(vals, ddof=1))

        mem = block["memory"]
        payload_samples = np.array(mem["packed_payload_samples"], dtype=float)
        proxy_samples = np.array(mem["packed_python_proxy_samples"], dtype=float)

        mem_payload_mean = float(np.mean(payload_samples))
        mem_proxy_mean = float(np.mean(proxy_samples))

        summary = {
            "p": p,
            "m": m,
            "n_final": final_n,
            "mean_estimate_final": float(np.mean(final_estimates)),
            "std_estimate_final": float(np.std(final_estimates, ddof=1)),
            "standard_error_of_mean_estimate_final": float(np.std(final_estimates, ddof=1) / math.sqrt(len(final_estimates))),
            "mean_relative_error_final": float(np.mean(final_errors)),
            "std_relative_error_final_observed_rse": obs_rse,
            "theoretical_rse_1.04_div_sqrt_m": float(theo_rse),
            "rse_ratio_observed_over_theoretical": float(obs_rse / theo_rse),
            "mean_absolute_relative_error_final": float(np.mean(abs_err)),
            "checkpoint_estimate_mean": per_checkpoint_mean,
            "checkpoint_estimate_std": per_checkpoint_std,
            "memory_payload_bytes_mean": mem_payload_mean,
            "memory_python_proxy_bytes_mean": mem_proxy_mean,
            "memory_payload_within_1_5KB_target": bool(mem_payload_mean <= 1536.0),
            "memory_proxy_within_1_5KB_target": bool(mem_proxy_mean <= 1536.0),
            "runtime_seconds_mean_shared": float(np.mean([r["runtime_seconds_shared"] for r in runs])),
        }

        per_m_summary[str(m)] = summary

        # Error t-tests
        q_vals = (final_errors / theo_rse) ** 2
        t_q = stats.ttest_1samp(q_vals, popmean=1.0)
        t_bias = stats.ttest_1samp(final_errors, popmean=0.0)

        # Memory t-tests vs 1.5KB target
        mem_t_payload = one_sample_t(payload_samples, 1536.0)
        mem_t_proxy = one_sample_t(proxy_samples, 1536.0)

        output["statistical_tests"][str(m)] = {
            "error_t_test_q_equals_1": {
                "description": "One-sample t-test on q=(relative_error/theoretical_rse)^2 against mean 1",
                "t_statistic": float(t_q.statistic),
                "p_value": float(t_q.pvalue),
                "sample_mean_q": float(np.mean(q_vals)),
            },
            "error_t_test_bias_equals_0": {
                "description": "One-sample t-test on signed relative errors against mean 0",
                "t_statistic": float(t_bias.statistic),
                "p_value": float(t_bias.pvalue),
                "sample_mean_error": float(np.mean(final_errors)),
            },
            "memory_t_test_payload_vs_1_5KB": mem_t_payload,
            "memory_t_test_python_proxy_vs_1_5KB": mem_t_proxy,
        }

    # Replace results with compact summaries
    for m_str, summary in per_m_summary.items():
        output["results"][m_str].update(summary)

    # Sanity checks
    for m_str, summary in per_m_summary.items():
        means = [summary["checkpoint_estimate_mean"][str(cp)] for cp in checkpoints]
        monotonic = all(means[i] < means[i + 1] for i in range(len(means) - 1))
        output["sanity_checks"].append({
            "name": f"monotonic_estimate_growth_m_{m_str}",
            "passes": bool(monotonic),
            "means": means,
        })

        output["sanity_checks"].append({
            "name": f"reasonable_final_bias_m_{m_str}",
            "passes": bool(abs(summary["mean_relative_error_final"]) < 0.05),
            "mean_relative_error_final": summary["mean_relative_error_final"],
        })

        ratio = summary["rse_ratio_observed_over_theoretical"]
        output["sanity_checks"].append({
            "name": f"rse_close_to_theory_m_{m_str}",
            "passes": bool(0.5 <= ratio <= 1.6),
            "ratio": ratio,
        })

    # Hypothesis evaluation
    rse_close_all = all(
        0.5 <= v["rse_ratio_observed_over_theoretical"] <= 1.6 for v in per_m_summary.values()
    )
    payload_within_all = all(v["memory_payload_within_1_5KB_target"] for v in per_m_summary.values())
    payload_within_any = any(v["memory_payload_within_1_5KB_target"] for v in per_m_summary.values())

    if rse_close_all and payload_within_all:
        verdict = "confirmed"
    elif rse_close_all and payload_within_any:
        verdict = "partially_confirmed"
    else:
        verdict = "rejected"

    output["hypothesis_evaluation"] = {
        "verdict": verdict,
        "rse_matches_theory_for_all_tested_m": bool(rse_close_all),
        "memory_payload_within_1_5KB_for_all_tested_m": bool(payload_within_all),
        "memory_payload_within_1_5KB_for_at_least_one_tested_m": bool(payload_within_any),
        "step9_all_configs_not_higher_than_1_5KB": bool(payload_within_all),
        "interpretation": (
            "6-bit packing geeft een preciezere meting van pure register-payload (6*m bits) en verkleint de representatiebias t.o.v. byte-register proxy. "
            "Voor m=2048 is payload exact 1.5KB; voor hogere m (4096, 8192, 16384) ligt payload noodzakelijk boven 1.5KB, dus de claim houdt niet voor alle m>1024."
        ),
    }

    # warnings
    if not payload_within_all:
        output["warnings"].append(
            "Niet alle m>1024 configuraties blijven <=1.5KB payload; alleen m=2048 haalt exact 1.5KB met 6-bit packing."
        )

    # Plot
    try:
        ms = sorted(int(k) for k in per_m_summary.keys())
        theo = [per_m_summary[str(m)]["theoretical_rse_1.04_div_sqrt_m"] for m in ms]
        obs = [per_m_summary[str(m)]["std_relative_error_final_observed_rse"] for m in ms]
        mem_payload_kb = [per_m_summary[str(m)]["memory_payload_bytes_mean"] / 1024.0 for m in ms]
        mem_proxy_kb = [per_m_summary[str(m)]["memory_python_proxy_bytes_mean"] / 1024.0 for m in ms]

        fig, axes = plt.subplots(1, 2, figsize=(12, 4.8))

        axes[0].plot(ms, theo, marker="o", label="Theoretische RSE 1.04/sqrt(m)")
        axes[0].plot(ms, obs, marker="s", label="Gemeten RSE (n=1.2e9)")
        axes[0].set_xscale("log", base=2)
        axes[0].set_xlabel("m (registers)")
        axes[0].set_ylabel("Relatieve standaardfout")
        axes[0].set_title("HLL-nauwkeurigheid: theorie vs meting")
        axes[0].grid(True, alpha=0.3)
        axes[0].legend()

        x = np.arange(len(ms))
        w = 0.36
        axes[1].bar(x - w / 2, mem_payload_kb, width=w, label="6-bit payload", alpha=0.9)
        axes[1].bar(x + w / 2, mem_proxy_kb, width=w, label="Python proxy", alpha=0.7)
        axes[1].axhline(1.5, color="red", linestyle="--", label="1.5KB target")
        axes[1].set_xticks(x)
        axes[1].set_xticklabels([str(m) for m in ms])
        axes[1].set_xlabel("m")
        axes[1].set_ylabel("Geheugen (KB)")
        axes[1].set_title("Geheugenmeting: payload vs Python-proxy")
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
