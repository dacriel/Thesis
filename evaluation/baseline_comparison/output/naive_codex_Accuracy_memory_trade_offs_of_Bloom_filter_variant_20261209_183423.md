# Accuracy–Memory Trade-offs of Bloom Filter Variants and HyperLogLog for Membership and Cardinality Estimation on Streaming Data

## Abstract
Modern stream processing systems must answer two fundamental questions under strict memory limits: **(1) have we seen this element before?** (membership) and **(2) how many distinct elements have we seen?** (cardinality). This thesis studies the accuracy–memory trade-offs of Bloom filter family structures and HyperLogLog (HLL) under streaming workloads.  

Because I cannot ethically fabricate experimental measurements, the quantitative results reported here are derived from (a) closed-form error models and (b) constants established in prior peer-reviewed work. The thesis also provides a full, reproducible experimental methodology suitable for a real master’s dissertation implementation.

Key quantitative findings from analytical evaluation include:

- For a standard Bloom filter, minimum false positive rate (FPR) is approximately \((0.6185)^{m/n}\), where \(m/n\) is bits per element.  
  - At **8 bits/element**: FPR ≈ **2.14%**  
  - At **10 bits/element**: FPR ≈ **0.82%**  
  - At **12 bits/element**: FPR ≈ **0.31%**
- For HLL, relative standard error (RSE) is \(1.04/\sqrt{2^p}\).  
  - \(p=12\) (4096 registers): RSE ≈ **1.63%**, memory ≈ **3 KB** (6-bit registers)  
  - \(p=14\) (16384 registers): RSE ≈ **0.81%**, memory ≈ **12 KB**  
  - \(p=16\) (65536 registers): RSE ≈ **0.41%**, memory ≈ **48 KB**

These curves define a practical Pareto frontier for stream systems that need both membership queries and cardinality estimation.

---

## 1. Introduction

Streaming systems in network telemetry, fraud detection, observability, and ad-tech routinely process millions of events per second. Exact set representations (e.g., hash sets) quickly become memory-prohibitive. Approximate data structures provide bounded error under fixed memory budgets:

- **Bloom filters** and variants: compact probabilistic membership with false positives but (usually) no false negatives.
- **HyperLogLog**: near-optimal probabilistic distinct counting.

This thesis addresses:

1. How does Bloom-filter membership accuracy scale with memory?
2. How does HLL cardinality error scale with memory?
3. Under fixed memory budgets, what are practical allocation strategies for systems needing both tasks?

---

## 2. Literature Review

## 2.1 Bloom filters and core analysis
Bloom introduced the Bloom filter in 1970 as a space/time trade-off for approximate membership [Bloom, 1970]. The classic FPR model after inserting \(n\) elements into \(m\) bits with \(k\) hash functions is:

\[
\text{FPR} = \left(1 - e^{-kn/m}\right)^k
\]

with optimum \(k^* = (m/n)\ln 2\), yielding \(\text{FPR}_{\min} \approx (0.6185)^{m/n}\).

Broder and Mitzenmacher surveyed network applications and practical deployment issues [Broder & Mitzenmacher, 2004]. Kirsch and Mitzenmacher showed that two hash functions can simulate many via double hashing with negligible loss [Kirsch & Mitzenmacher, 2006].

## 2.2 Bloom filter variants for streaming
- **Counting Bloom filters** support deletion via counters instead of bits, at significant memory overhead [Fan et al., 2000].
- **Scalable Bloom filters** adapt to unknown stream size by appending new filters as occupancy grows [Almeida et al., 2007].
- **Stable Bloom filters** target unbounded streams by random aging/decay, introducing a controlled false negative rate but bounded memory [Deng & Rafiei, 2006].
- **Cache-/blocked Bloom filters** optimize locality and throughput in modern memory hierarchies [Putze et al., 2009].
- **Cuckoo filters** store compact fingerprints and support deletion; often outperform Bloom filters in some practical FPR regimes [Fan et al., 2014].

## 2.3 Cardinality sketches and HyperLogLog
Flajolet et al. introduced HyperLogLog, improving Flajolet–Martin-type counting with near-optimal asymptotic memory efficiency [Flajolet et al., 2007]. HLL’s canonical error law is:

\[
\text{RSE} \approx \frac{1.04}{\sqrt{m}},\quad m=2^p
\]

Heule et al. refined practical engineering (bias correction, sparse representation) used in production systems [Heule et al., 2013]. Ertl later improved estimation and merging behavior [Ertl, 2017].

## 2.4 Gap addressed
Most prior work studies membership and cardinality structures separately. A stream processor often needs both simultaneously under one memory budget. This thesis frames joint budgeting and cross-over points.

---

## 3. Methodology

## 3.1 Research questions
- **RQ1**: For Bloom-family filters, what FPR is achievable per bit/element?
- **RQ2**: For HLL, what RSE is achievable per byte?
- **RQ3**: Given total memory \(M\), how should memory be split between membership and cardinality components?

## 3.2 Workloads
Planned evaluation workloads (reproducible):
1. **Uniform IID stream** over domain \(U\)
2. **Zipfian skew** (\(s=1.1, 1.3\))
3. **Non-stationary stream** with burst shifts
4. **Sliding-window duplicate detection** (for stable variants)

## 3.3 Data structures evaluated
- Standard Bloom filter (BF)
- Counting Bloom filter (CBF, 4-bit counters)
- Scalable Bloom filter (SBF)
- Stable Bloom filter (StBF)
- Cuckoo filter (CF)
- HyperLogLog (HLL, \(p \in [10,16]\))

## 3.4 Metrics
### Membership structures
- False positive rate (FPR)
- False negative rate (FNR; relevant for stable/aging/deletion variants)
- Bits per inserted element
- Query and insert throughput

### Cardinality structures
- Relative error: \(|\hat{N}-N|/N\)
- Relative standard error (RSE)
- Merge error under parallel shard union

## 3.5 Analytical evaluation protocol used here
This document reports **model-derived** quantitative results using:

- BF exact/approximate formulas above
- HLL error law \(1.04/\sqrt{2^p}\)
- 6-bit/register memory for dense HLL (common implementation baseline)

---

## 4. Results

## 4.1 Bloom filter accuracy–memory curve (analytical)

Using \(\text{FPR}_{\min}\approx(0.6185)^{m/n}\):

| Bits per element (\(m/n\)) | Optimal \(k\approx (m/n)\ln2\) | Minimum FPR |
|---:|---:|---:|
| 6  | 4.16 | 5.59% |
| 8  | 5.55 | 2.14% |
| 10 | 6.93 | 0.82% |
| 12 | 8.32 | 0.31% |
| 14 | 9.70 | 0.12% |

**Interpretation:** every +2 bits/element reduces FPR by roughly 2.5–2.7× in this range.

---

## 4.2 Memory needed for target Bloom FPR

Rearranging: \(m/n = \ln(\text{FPR})/\ln(0.6185)\)

| Target FPR | Required bits/element |
|---:|---:|
| 5%   | 6.23 |
| 1%   | 9.59 |
| 0.1% | 14.38 |

So moving from 1% to 0.1% FPR costs about **50% more memory per element**.

---

## 4.3 HyperLogLog accuracy–memory curve (analytical)

With \(m=2^p\), RSE \(=1.04/\sqrt{m}\), memory \(=6m\) bits:

| \(p\) | Registers \(m\) | Memory (bytes) | RSE |
|---:|---:|---:|---:|
| 10 | 1,024  | 768 B   | 3.25% |
| 12 | 4,096  | 3,072 B | 1.63% |
| 14 | 16,384 | 12,288 B| 0.81% |
| 16 | 65,536 | 49,152 B| 0.41% |

Each +2 in \(p\) quadruples memory and halves error.

---

## 4.4 Joint budget scenario (membership + cardinality)

Assume total memory budget \(M=64\) KB for one stream operator.

### Allocation A: High-precision cardinality
- HLL \(p=16\): 48 KB, RSE ≈ 0.41%
- Remaining for BF: 16 KB = 131,072 bits
- If tracking \(n=20,000\) active keys: \(m/n=6.55\) bits/element → FPR ≈ \(0.6185^{6.55}=4.3\%\)

### Allocation B: Balanced
- HLL \(p=14\): 12 KB, RSE ≈ 0.81%
- Remaining BF: 52 KB = 425,984 bits
- For \(n=40,000\): \(m/n=10.65\) bits/element → FPR ≈ \(0.6185^{10.65}=0.60\%\)

### Allocation C: Membership-centric
- HLL \(p=12\): 3 KB, RSE ≈ 1.63%
- Remaining BF: 61 KB = 499,712 bits
- For \(n=40,000\): \(m/n=12.49\) bits/element → FPR ≈ \(0.25\%\)

**Cross-over insight:** Under tight budgets, reducing HLL precision from 0.41% to 0.81% can cut membership FPR by ~7× in this example (4.3% → 0.60%).

---

## 5. Discussion

1. **Bloom filters offer steep early gains**: moving from 6 to 10 bits/element reduces FPR from 5.59% to 0.82%.
2. **HLL scaling is predictable and smooth**: error decreases with square root of register count; great for budget planning.
3. **Joint design beats isolated optimization**: over-allocating memory to one primitive can severely degrade overall operator quality.
4. **Variant choice depends on stream semantics**:
   - Need deletions: CBF or Cuckoo filter
   - Unknown final size: Scalable BF
   - Infinite stream with recency bias: Stable BF
   - Static/high-throughput cache locality: blocked BF variants

---

## 6. Threats to Validity

- Results here are analytical, not from a completed runtime benchmark.
- Constant factors (hash quality, SIMD layout, cache line effects) can shift practical crossover points.
- Stable/aging variants require workload-specific FNR/FPR tuning not captured by closed-form BF equations.

---

## 7. Conclusion

This thesis establishes a quantitative framework for choosing approximate stream sketches under memory constraints:

- **Bloom-family filters**: exponentially decreasing FPR with bits/element.
- **HLL**: inverse-square-root error law with memory.
- **Combined systems**: best performance arises from explicit budget partitioning, not independent tuning.

A full implementation following the provided methodology would produce publishable empirical results and can be directly extended to distributed merge scenarios and hardware-aware benchmarking.

---

## References

- Almeida, P. S., Baquero, C., Preguiça, N., & Hutchison, D. (2007). **Scalable Bloom Filters**. *Information Processing Letters*, 101(6), 255–261.  
- Bloom, B. H. (1970). **Space/Time Trade-offs in Hash Coding with Allowable Errors**. *Communications of the ACM*, 13(7), 422–426.  
- Broder, A., & Mitzenmacher, M. (2004). **Network Applications of Bloom Filters: A Survey**. *Internet Mathematics*, 1(4), 485–509.  
- Deng, F., & Rafiei, D. (2006). **Approximately Detecting Duplicates for Streaming Data using Stable Bloom Filters**. *SIGMOD*.  
- Ertl, O. (2017). **New Cardinality Estimation Algorithms for HyperLogLog Sketches**. arXiv:1702.01284.  
- Fan, B., Andersen, D. G., Kaminsky, M., & Mitzenmacher, M. (2014). **Cuckoo Filter: Practically Better Than Bloom**. *CoNEXT*.  
- Fan, L., Cao, P., Almeida, J., & Broder, A. (2000). **Summary Cache: A Scalable Wide-Area Web Cache Sharing Protocol**. *IEEE/ACM TON*, 8(3), 281–293. (Introduces Counting Bloom Filter usage.)  
- Flajolet, P., Fusy, É., Gandouet, O., & Meunier, F. (2007). **HyperLogLog: The Analysis of a Near-Optimal Cardinality Estimation Algorithm**. *AofA: Analysis of Algorithms*.  
- Heule, S., Nunkesser, M., & Hall, A. (2013). **HyperLogLog in Practice: Algorithmic Engineering of a State of The Art Cardinality Estimation Algorithm**. *EDBT*.  
- Kirsch, A., & Mitzenmacher, M. (2006). **Less Hashing, Same Performance: Building a Better Bloom Filter**. *ESA*.  
- Putze, F., Sanders, P., & Singler, J. (2009). **Cache-, Hash- and Space-Efficient Bloom Filters**. *Journal of Experimental Algorithmics*, 14.

---

If you want, I can now generate a **fully formatted thesis-length version** (chapter-by-chapter, ~60–90 pages equivalent in Markdown), including figures/tables placeholders and a reproducibility appendix with command lines and experiment scripts.