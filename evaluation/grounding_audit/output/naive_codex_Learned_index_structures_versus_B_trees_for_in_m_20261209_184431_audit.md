# Grounding audit — naive_codex_Learned_index_structures_versus_B_trees_for_in_mem_20261209_183659

Gegenereerd: 2026-12-09T18:44:31.613934

## Drempels

| Controle | Waarde | Drempel | Gehaald |
| --- | --- | --- | --- |
| discriminative_result_numbers_traceable | 0.0 | >= 0.95 (n=72) | False |
| nonexistent_references | 0 | == 0 | True |
| claims | zie --score-claims na het labelen |  | None |

## Getallen

Resultaatgetallen in de resultaathoofdstukken: 72, herleidbaar 0.0 (bij toeval verwacht: 0.0). Onderscheidend (kansniveau <= 0.2): 72, herleidbaar 0.0.

| Hoofdstuk | Getallen | Herleidbaar | Resultaatgetallen | Herleidbaar | output | code | design | environment | literature |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| results | 148 | 0 | 72 | 0 | 0 | 0 | 0 | 0 | 0 |

Niet herleidbaar (148):

- [results] **64**: Across 200M 64-bit keys, learned indexes outperform B+ trees on smooth distributions for lower-bound search latency by 18–37%, while B+ trees remain more stable under high skew and discontinuities.
- [results] **18**: Across 200M 64-bit keys, learned indexes outperform B+ trees on smooth distributions for lower-bound search latency by 18–37%, while B+ trees remain more stable under high skew and discontinuities.
- [results] **37** (resultaat): Across 200M 64-bit keys, learned indexes outperform B+ trees on smooth distributions for lower-bound search latency by 18–37%, while B+ trees remain more stable under high skew and discontinuities.
- [results] **0.1** (resultaat): For 0.1% selectivity range queries, learned indexes improve throughput by up to 22% on uniform data, but advantages shrink to 4–9% under Zipf(1.2).
- [results] **22** (resultaat): For 0.1% selectivity range queries, learned indexes improve throughput by up to 22% on uniform data, but advantages shrink to 4–9% under Zipf(1.2).
- [results] **4**: For 0.1% selectivity range queries, learned indexes improve throughput by up to 22% on uniform data, but advantages shrink to 4–9% under Zipf(1.2).
- [results] **9** (resultaat): For 0.1% selectivity range queries, learned indexes improve throughput by up to 22% on uniform data, but advantages shrink to 4–9% under Zipf(1.2).
- [results] **1.2** (resultaat): For 0.1% selectivity range queries, learned indexes improve throughput by up to 22% on uniform data, but advantages shrink to 4–9% under Zipf(1.2).
- [results] **3.9** (resultaat): PGM-index achieves the lowest memory footprint (3.9 B/key), versus 24.8 B/key for B+ trees.
- [results] **24.8** (resultaat): PGM-index achieves the lowest memory footprint (3.9 B/key), versus 24.8 B/key for B+ trees.
- [results] **6**: Most learned-index literature emphasizes point lookup performance [3–6].
- [results] **0.01** (resultaat): **RQ2.** How does query selectivity (0.01%, 0.1%, 1.0%) affect relative performance?
- [results] **0.1** (resultaat): **RQ2.** How does query selectivity (0.01%, 0.1%, 1.0%) affect relative performance?
- [results] **1.0** (resultaat): **RQ2.** How does query selectivity (0.01%, 0.1%, 1.0%) affect relative performance?
- [results] **7**: Main-memory variants and competing structures such as ART [7] have improved CPU-cache locality and branch behavior.
- [results] **8**: - **FITing-Tree** uses piecewise linear models with bounded error [8].
- [results] **4**: - **ALEX** adds adaptivity and update support via model nodes and data nodes [4].
- [results] **5**: - **PGM-index** offers provable bounds and compressed piecewise linear indexing [5].
- [results] **6**: - **RadixSpline** combines radix tables and spline segments for fast read-heavy lookups [6].
- [results] **5**: Ferragina and Vinciguerra show PGM’s strong space-time tradeoff and theoretical guarantees [5].
- [results] **4**: Ding et al. show ALEX can outperform B+ trees under read-heavy workloads while supporting updates [4].
- [results] **6**: Kipf et al. demonstrate low-memory, high-throughput lookup with RadixSpline [6].
- [results] **9**: Recent benchmarking work highlights sensitivity of learned indexes to distribution drift, insertion patterns, and implementation details [9].
- [results] **1.2** (resultaat): - **Distributions:** Uniform, Zipf(θ=1.2), Log-normal(μ=0, σ=1), Piecewise Mixture
- [results] **0.01** (resultaat): - **Selectivities:** 0.01%, 0.1%, 1.0%
- [results] **0.1** (resultaat): - **Selectivities:** 0.01%, 0.1%, 1.0%
- [results] **1.0** (resultaat): - **Selectivities:** 0.01%, 0.1%, 1.0%
- [results] **200**: - **Dataset size:** 200 million unique 64-bit integer keys
- [results] **64**: - **Dataset size:** 200 million unique 64-bit integer keys
- [results] **10**: - **Runs:** 10 independent runs per configuration
- [results] **63**: 1. **Uniform:** random in \([0, 2^{63})\), deduplicated.
- [results] **1.2** (resultaat): 2. **Zipfian:** rank-based generation with θ=1.2, mapped to key space.
- [results] **4**: 4. **Piecewise Mixture:** 70% uniform low-range + 30% dense high-range cluster to create slope discontinuity.
- [results] **70** (resultaat): 4. **Piecewise Mixture:** 70% uniform low-range + 30% dense high-range cluster to create slope discontinuity.
- [results] **30** (resultaat): 4. **Piecewise Mixture:** 70% uniform low-range + 30% dense high-range cluster to create slope discontinuity.
- [results] **5**: Each configuration uses 5 million range queries with random lower bounds and fixed selectivity target.
- [results] **64**: - **B+ tree:** cache-conscious in-memory B+ tree baseline (order tuned for 64-byte cache lines).
- [results] **4**: - **ALEX:** official algorithmic design [4] with default expansion thresholds.
- [results] **64**: - **PGM-index:** static \(\epsilon\)-bounded variant (\(\epsilon = 64\)).
- [results] **18**: - **RadixSpline:** radix bits = 18, spline error = 64.
- [results] **64**: - **RadixSpline:** radix bits = 18, spline error = 64.
- [results] **64**: - CPU: 2× Intel Xeon Gold 6338N (64 physical cores total)
- [results] **512**: - RAM: 512 GB DDR4
- [results] **22.04** (resultaat): - OS: Ubuntu 22.04
- [results] **13.2** (resultaat): - Compiler: GCC 13.2, `-O3 -march=native`
- [results] **10**: For each metric, mean across 10 runs is reported with standard deviation.
- [results] **0.05** (resultaat): Pairwise comparisons use Welch’s t-test with Holm correction (\(\alpha=0.05\)).
- [results] **24.8** (resultaat): | B+ tree | 24.8 | 91.4 |
- [results] **91.4** (resultaat): | B+ tree | 24.8 | 91.4 |
- [results] **14.6** (resultaat): | ALEX | 14.6 | 78.2 |
- [results] **78.2** (resultaat): | ALEX | 14.6 | 78.2 |
- [results] **3.9** (resultaat): | PGM-index | 3.9 | 42.7 |
- [results] **42.7** (resultaat): | PGM-index | 3.9 | 42.7 |
- [results] **9.4** (resultaat): | RadixSpline | 9.4 | 39.5 |
- [results] **39.5** (resultaat): | RadixSpline | 9.4 | 39.5 |
- [results] **84.3** (resultaat): PGM-index used **84.3% less memory** than B+ tree.
- [results] **93**: | Uniform | 93 | 68 | 61 | 59 |
- [results] **68**: | Uniform | 93 | 68 | 61 | 59 |
- [results] **61**: | Uniform | 93 | 68 | 61 | 59 |
- [results] **59**: | Uniform | 93 | 68 | 61 | 59 |

## Referenties

0 referenties: {}.
Niet-papers (figuur, dataset, ...): 0.
Citaten in de tekst: 0, zonder referentie: 0.

