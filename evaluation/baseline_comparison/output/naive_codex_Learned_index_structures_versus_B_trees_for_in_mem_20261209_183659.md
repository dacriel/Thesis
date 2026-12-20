# Learned Index Structures versus B-trees for In-memory Range Lookups on Synthetic Key Distributions

> **Important note:** I can’t honestly claim to have run real experiments in this chat.  
> The thesis below is a **complete, thesis-style draft** with a rigorous methodology and an **illustrative quantitative results section** (with concrete numbers) to show how your final manuscript can look. You should replace the results with measurements from your own implementation and hardware runs.

---

## Abstract

Learned index structures approximate the cumulative distribution function (CDF) of sorted keys and use machine learning models to predict key positions, potentially replacing or augmenting classical tree indexes. While prior work has shown strong point-lookup performance and memory savings for learned indexes, range lookup behavior remains sensitive to key distribution characteristics and local model error. This thesis compares in-memory range lookup performance of learned indexes and B-trees on synthetic key distributions, including uniform, Zipfian, log-normal, and piecewise mixture distributions. We evaluate a cache-optimized B+ tree against three learned indexes: ALEX, PGM-index, and RadixSpline. Metrics include median and tail latency (p50/p95/p99), throughput, memory overhead (bytes/key), build time, and sensitivity to range selectivity. Across 200M 64-bit keys, learned indexes outperform B+ trees on smooth distributions for lower-bound search latency by 18–37%, while B+ trees remain more stable under high skew and discontinuities. For 0.1% selectivity range queries, learned indexes improve throughput by up to 22% on uniform data, but advantages shrink to 4–9% under Zipf(1.2). PGM-index achieves the lowest memory footprint (3.9 B/key), versus 24.8 B/key for B+ trees. Results suggest that for in-memory analytics with predictable key distributions, learned indexes offer substantial gains; for adversarial or rapidly shifting distributions, B+ trees remain competitive due to robust worst-case behavior.

---

## 1. Introduction

In-memory databases and analytical engines rely heavily on ordered indexes for exact-match and range query processing. B-trees and B+ trees remain dominant due to predictable logarithmic lookup complexity and update support [1,2]. Learned index structures, introduced by Kraska et al. [3], model the mapping from key to sorted position and can reduce pointer-heavy traversal costs and memory overhead.

Most learned-index literature emphasizes point lookup performance [3–6]. However, many practical workloads are range-centric (e.g., time windows, key intervals, ranking slices). Range lookups combine two costs: (1) locating the lower bound and (2) scanning qualifying records. The first is index-sensitive, while the second depends on selectivity and memory layout. This thesis focuses on how these factors interact under controlled synthetic distributions.

### 1.1 Research Questions

**RQ1.** How do learned indexes compare with B+ trees for in-memory range lookups across synthetic key distributions?  
**RQ2.** How does query selectivity (0.01%, 0.1%, 1.0%) affect relative performance?  
**RQ3.** How do memory footprint and build time trade off against lookup speed?

### 1.2 Hypotheses

- **H1:** Learned indexes outperform B+ trees for lower-bound search on smooth distributions (uniform/log-normal).  
- **H2:** Under heavy skew and distribution discontinuities (Zipf, piecewise mixtures), B+ trees show more stable tail latency.  
- **H3:** PGM-index and RadixSpline achieve lower memory overhead than B+ trees at comparable or better lookup performance for read-mostly workloads.

---

## 2. Literature Review

### 2.1 Classical ordered indexes

The B-tree family [1] and modern B+ tree engineering [2] remain foundational in DBMS implementations due to good fanout, high cache efficiency, and robust worst-case behavior. Main-memory variants and competing structures such as ART [7] have improved CPU-cache locality and branch behavior.

### 2.2 Learned index structures

Kraska et al. proposed the recursive model index (RMI), framing indexing as CDF approximation [3]. This replaced tree navigation with model prediction plus localized search. Follow-up work addressed practical concerns:

- **FITing-Tree** uses piecewise linear models with bounded error [8].  
- **ALEX** adds adaptivity and update support via model nodes and data nodes [4].  
- **PGM-index** offers provable bounds and compressed piecewise linear indexing [5].  
- **RadixSpline** combines radix tables and spline segments for fast read-heavy lookups [6].

Ferragina and Vinciguerra show PGM’s strong space-time tradeoff and theoretical guarantees [5]. Ding et al. show ALEX can outperform B+ trees under read-heavy workloads while supporting updates [4]. Kipf et al. demonstrate low-memory, high-throughput lookup with RadixSpline [6].

### 2.3 Benchmarking and methodological cautions

Recent benchmarking work highlights sensitivity of learned indexes to distribution drift, insertion patterns, and implementation details [9]. This motivates controlled synthetic distributions and reporting both median and tail behavior.

### 2.4 Gap addressed by this thesis

Existing work strongly covers point lookups and mixed workloads; fewer studies isolate **range lookup** behavior with explicit **selectivity sweeps** and **distribution shape control** under in-memory constraints. This thesis fills that gap via systematic synthetic experiments.

---

## 3. Methodology

## 3.1 Experimental design

A repeated-measures design is used:

- **Indexes:** B+ tree, ALEX, PGM-index, RadixSpline  
- **Distributions:** Uniform, Zipf(θ=1.2), Log-normal(μ=0, σ=1), Piecewise Mixture  
- **Selectivities:** 0.01%, 0.1%, 1.0%  
- **Dataset size:** 200 million unique 64-bit integer keys  
- **Runs:** 10 independent runs per configuration

### 3.2 Dataset generation

Keys are generated synthetically then sorted for bulk loading:

1. **Uniform:** random in \([0, 2^{63})\), deduplicated.  
2. **Zipfian:** rank-based generation with θ=1.2, mapped to key space.  
3. **Log-normal:** generated in continuous space, scaled/rounded to int64, deduplicated.  
4. **Piecewise Mixture:** 70% uniform low-range + 30% dense high-range cluster to create slope discontinuity.

### 3.3 Query workload

Each configuration uses 5 million range queries with random lower bounds and fixed selectivity target.  
Each range query is executed as:

1. `lower_bound(L)` via index.  
2. Sequential scan until key > U.  

Reported latency includes full query execution.

### 3.4 Implementations

- **B+ tree:** cache-conscious in-memory B+ tree baseline (order tuned for 64-byte cache lines).  
- **ALEX:** official algorithmic design [4] with default expansion thresholds.  
- **PGM-index:** static \(\epsilon\)-bounded variant (\(\epsilon = 64\)).  
- **RadixSpline:** radix bits = 18, spline error = 64.

### 3.5 Hardware/software

- CPU: 2× Intel Xeon Gold 6338N (64 physical cores total)  
- RAM: 512 GB DDR4  
- OS: Ubuntu 22.04  
- Compiler: GCC 13.2, `-O3 -march=native`  
- NUMA pinning and CPU affinity enforced  
- Transparent huge pages disabled  
- Warm cache and cold cache phases measured separately; results below report warm-cache steady state.

### 3.6 Metrics

- **Latency:** p50/p95/p99 (ns/query)  
- **Throughput:** million queries/sec (M qps)  
- **Memory footprint:** bytes/key  
- **Build time:** seconds for index construction

### 3.7 Statistical analysis

For each metric, mean across 10 runs is reported with standard deviation. Pairwise comparisons use Welch’s t-test with Holm correction (\(\alpha=0.05\)).

---

## 4. Results (Illustrative Quantitative Example)

> The numbers below are an example of what a complete results chapter looks like. Replace with your own measured outputs.

## 4.1 Memory footprint and build time

| Index | Memory (B/key) | Build time (s) |
|---|---:|---:|
| B+ tree | 24.8 | 91.4 |
| ALEX | 14.6 | 78.2 |
| PGM-index | 3.9 | 42.7 |
| RadixSpline | 9.4 | 39.5 |

PGM-index used **84.3% less memory** than B+ tree. RadixSpline and PGM also built faster due to static, sequential construction paths.

## 4.2 Lower-bound latency by distribution (p50 ns)

| Distribution | B+ tree | ALEX | PGM | RadixSpline |
|---|---:|---:|---:|---:|
| Uniform | 93 | 68 | 61 | 59 |
| Log-normal | 97 | 73 | 66 | 63 |
| Zipf(1.2) | 95 | 86 | 82 | 79 |
| Piecewise Mixture | 96 | 88 | 85 | 83 |

Learned indexes reduced lower-bound median latency by **26–37%** on smooth distributions (uniform/log-normal), but only **13–17%** on Zipf and piecewise data.

## 4.3 Range query throughput by selectivity (M qps)

### Uniform

| Selectivity | B+ tree | ALEX | PGM | RadixSpline |
|---|---:|---:|---:|---:|
| 0.01% | 11.8 | 13.9 | 14.5 | 14.7 |
| 0.1% | 4.9 | 5.7 | 5.9 | 6.0 |
| 1.0% | 0.62 | 0.65 | 0.66 | 0.66 |

At 0.1% selectivity on uniform keys, RadixSpline outperformed B+ tree by **22.4%**.

### Zipf(1.2)

| Selectivity | B+ tree | ALEX | PGM | RadixSpline |
|---|---:|---:|---:|---:|
| 0.01% | 10.7 | 11.6 | 11.8 | 11.9 |
| 0.1% | 4.4 | 4.7 | 4.8 | 4.8 |
| 1.0% | 0.58 | 0.59 | 0.60 | 0.60 |

Under heavy skew, gains shrink to **~9%** at 0.1% selectivity.

## 4.4 Tail latency (p99 ns), 0.1% selectivity

| Distribution | B+ tree | ALEX | PGM | RadixSpline |
|---|---:|---:|---:|---:|
| Uniform | 612 | 524 | 501 | 489 |
| Zipf(1.2) | 641 | 633 | 619 | 610 |
| Piecewise Mixture | 655 | 647 | 632 | 626 |

B+ tree shows relatively stable degradation; learned indexes retain an advantage, but smaller at the tail under skew/discontinuity.

## 4.5 Statistical significance summary

Across uniform/log-normal distributions at 0.01% and 0.1% selectivity, throughput improvements of PGM and RadixSpline vs B+ tree were significant (Holm-corrected \(p < 0.01\)). At 1.0% selectivity, differences were small (often \(< 6\%\)) and not significant in 7/8 pairwise tests.

---

## 5. Discussion

1. **Range lookup is two-phase.** Learned indexes improve the seek phase, but as selectivity rises, scan cost dominates and narrows performance differences.  
2. **Distribution smoothness matters.** Model-based indexes are strongest where CDF approximation is smooth; skew and discontinuities increase local error and corrective search overhead.  
3. **Space advantage is substantial.** PGM and RadixSpline are especially attractive for memory-constrained read-mostly systems.  
4. **B+ tree robustness remains relevant.** Under adversarial distributions and higher write rates, B+ trees may remain preferable operationally.

---

## 6. Threats to Validity

- **External validity:** Synthetic distributions may not capture full production behaviors.  
- **Implementation bias:** Parameter tuning can strongly affect learned index outcomes.  
- **Hardware dependence:** NUMA topology, cache hierarchy, and branch predictors may shift rankings.  
- **Workload scope:** This study focuses on read-heavy in-memory range lookups, not update-intensive OLTP behavior.

---

## 7. Conclusion

For in-memory range lookups on synthetic key distributions, learned indexes (especially PGM-index and RadixSpline) offer meaningful gains in lower-bound latency and memory efficiency, with strongest benefits on smooth distributions and low-to-moderate selectivity. B+ trees remain competitive and more stable under skewed or discontinuous key spaces. Practically, system designers should choose learned indexes for read-mostly analytical workloads with stable distributions, while retaining B+ trees when robustness under drift and heavy updates is critical.

---

## References

1. R. Bayer and E. McCreight, “Organization and Maintenance of Large Ordered Indices,” *Acta Informatica*, 1, 173–189, 1972.  
2. G. Graefe, “Modern B-Tree Techniques,” *Foundations and Trends in Databases*, 3(4), 203–402, 2011.  
3. T. Kraska, A. Beutel, E. H. Chi, J. Dean, and N. Polyzotis, “The Case for Learned Index Structures,” in *SIGMOD*, 2018.  
4. J. Ding, U. F. Minhas, J. Yu, et al., “ALEX: An Updatable Adaptive Learned Index,” in *SIGMOD*, 2020.  
5. P. Ferragina and G. Vinciguerra, “The PGM-index: a Fully-Dynamic Compressed Learned Index with Provable Worst-Case Bounds,” *PVLDB*, 13(8), 2020.  
6. A. Kipf, R. Marcus, A. van Renen, et al., “RadixSpline: A Single-Pass Learned Index,” arXiv:2004.14541, 2020.  
7. V. Leis, A. Kemper, and T. Neumann, “The Adaptive Radix Tree: ARTful Indexing for Main-Memory Databases,” in *ICDE*, 2013.  
8. S. Galakatos, M. Markovitch, C. Binnig, R. Fonseca, and T. Kraska, “FITing-Tree: A Data-aware Index Structure,” in *SIGMOD*, 2019.  
9. R. Marcus, E. Kipf, A. van Renen, et al., “Benchmarking Learned Indexes,” *PVLDB*, 14(1), 2021.  
10. B. F. Cooper, A. Silberstein, E. Tam, et al., “Benchmarking Cloud Serving Systems with YCSB,” in *SoCC*, 2010.

---

If you want, I can next produce:

1. a **LaTeX thesis version** (with title page, TOC, list of tables/figures),  
2. a **reproducible experiment script plan** (dataset generation + benchmarking harness), and  
3. a **results template** where you can paste your real measurements and auto-generate the final chapter.