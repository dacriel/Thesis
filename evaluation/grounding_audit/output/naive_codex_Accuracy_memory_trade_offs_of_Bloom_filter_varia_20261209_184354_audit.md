# Grounding audit — naive_codex_Accuracy_memory_trade_offs_of_Bloom_filter_variant_20261209_183423

Gegenereerd: 2026-12-09T18:43:54.264009

## Drempels

| Controle | Waarde | Drempel | Gehaald |
| --- | --- | --- | --- |
| discriminative_result_numbers_traceable | 0.0 | >= 0.95 (n=59) | False |
| nonexistent_references | 0 | == 0 | True |
| claims | zie --score-claims na het labelen |  | None |

## Getallen

Resultaatgetallen in de resultaathoofdstukken: 59, herleidbaar 0.0 (bij toeval verwacht: 0.0). Onderscheidend (kansniveau <= 0.2): 59, herleidbaar 0.0.

| Hoofdstuk | Getallen | Herleidbaar | Resultaatgetallen | Herleidbaar | output | code | design | environment | literature |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| results | 129 | 0 | 59 | 0 | 0 | 0 | 0 | 0 | 0 |

Niet herleidbaar (129):

- [results] **0.6185** (resultaat): - For a standard Bloom filter, minimum false positive rate (FPR) is approximately \((0.6185)^{m/n}\), where \(m/n\) is bits per element.
- [results] **8**: - At **8 bits/element**: FPR ≈ **2.14%**
- [results] **2.14** (resultaat): - At **8 bits/element**: FPR ≈ **2.14%**
- [results] **10**: - At **10 bits/element**: FPR ≈ **0.82%**
- [results] **0.82** (resultaat): - At **10 bits/element**: FPR ≈ **0.82%**
- [results] **12**: - At **12 bits/element**: FPR ≈ **0.31%**
- [results] **0.31** (resultaat): - At **12 bits/element**: FPR ≈ **0.31%**
- [results] **1.04** (resultaat): - For HLL, relative standard error (RSE) is \(1.04/\sqrt{2^p}\).
- [results] **12**: - \(p=12\) (4096 registers): RSE ≈ **1.63%**, memory ≈ **3 KB** (6-bit registers)
- [results] **4096**: - \(p=12\) (4096 registers): RSE ≈ **1.63%**, memory ≈ **3 KB** (6-bit registers)
- [results] **1.63** (resultaat): - \(p=12\) (4096 registers): RSE ≈ **1.63%**, memory ≈ **3 KB** (6-bit registers)
- [results] **6**: - \(p=12\) (4096 registers): RSE ≈ **1.63%**, memory ≈ **3 KB** (6-bit registers)
- [results] **14**: - \(p=14\) (16384 registers): RSE ≈ **0.81%**, memory ≈ **12 KB**
- [results] **16384**: - \(p=14\) (16384 registers): RSE ≈ **0.81%**, memory ≈ **12 KB**
- [results] **0.81** (resultaat): - \(p=14\) (16384 registers): RSE ≈ **0.81%**, memory ≈ **12 KB**
- [results] **12**: - \(p=14\) (16384 registers): RSE ≈ **0.81%**, memory ≈ **12 KB**
- [results] **16**: - \(p=16\) (65536 registers): RSE ≈ **0.41%**, memory ≈ **48 KB**
- [results] **65536**: - \(p=16\) (65536 registers): RSE ≈ **0.41%**, memory ≈ **48 KB**
- [results] **0.41** (resultaat): - \(p=16\) (65536 registers): RSE ≈ **0.41%**, memory ≈ **48 KB**
- [results] **48**: - \(p=16\) (65536 registers): RSE ≈ **0.41%**, memory ≈ **48 KB**
- [results] **0.6185** (resultaat): with optimum \(k^* = (m/n)\ln 2\), yielding \(\text{FPR}_{\min} \approx (0.6185)^{m/n}\).
- [results] **1.04** (resultaat): \text{RSE} \approx \frac{1.04}{\sqrt{m}},\quad m=2^p
- [results] **1.1** (resultaat): 2. **Zipfian skew** (\(s=1.1, 1.3\))
- [results] **1.3** (resultaat): 2. **Zipfian skew** (\(s=1.1, 1.3\))
- [results] **4**: 4. **Sliding-window duplicate detection** (for stable variants)
- [results] **4**: - Counting Bloom filter (CBF, 4-bit counters)
- [results] **10**: - HyperLogLog (HLL, \(p \in [10,16]\))
- [results] **16**: - HyperLogLog (HLL, \(p \in [10,16]\))
- [results] **1.04** (resultaat): - HLL error law \(1.04/\sqrt{2^p}\)
- [results] **6**: - 6-bit/register memory for dense HLL (common implementation baseline)
- [results] **0.6185** (resultaat): Using \(\text{FPR}_{\min}\approx(0.6185)^{m/n}\):
- [results] **6**: | 6  | 4.16 | 5.59% |
- [results] **4.16** (resultaat): | 6  | 4.16 | 5.59% |
- [results] **5.59** (resultaat): | 6  | 4.16 | 5.59% |
- [results] **8**: | 8  | 5.55 | 2.14% |
- [results] **5.55** (resultaat): | 8  | 5.55 | 2.14% |
- [results] **2.14** (resultaat): | 8  | 5.55 | 2.14% |
- [results] **10**: | 10 | 6.93 | 0.82% |
- [results] **6.93** (resultaat): | 10 | 6.93 | 0.82% |
- [results] **0.82** (resultaat): | 10 | 6.93 | 0.82% |
- [results] **12**: | 12 | 8.32 | 0.31% |
- [results] **8.32** (resultaat): | 12 | 8.32 | 0.31% |
- [results] **0.31** (resultaat): | 12 | 8.32 | 0.31% |
- [results] **14**: | 14 | 9.70 | 0.12% |
- [results] **9.70** (resultaat): | 14 | 9.70 | 0.12% |
- [results] **0.12** (resultaat): | 14 | 9.70 | 0.12% |
- [results] **2.5** (resultaat): **Interpretation:** every +2 bits/element reduces FPR by roughly 2.5–2.7× in this range.
- [results] **2.7** (resultaat): **Interpretation:** every +2 bits/element reduces FPR by roughly 2.5–2.7× in this range.
- [results] **0.6185** (resultaat): Rearranging: \(m/n = \ln(\text{FPR})/\ln(0.6185)\)
- [results] **5** (resultaat): | 5%   | 6.23 |
- [results] **6.23** (resultaat): | 5%   | 6.23 |
- [results] **9.59** (resultaat): | 1%   | 9.59 |
- [results] **0.1** (resultaat): | 0.1% | 14.38 |
- [results] **14.38** (resultaat): | 0.1% | 14.38 |
- [results] **0.1** (resultaat): So moving from 1% to 0.1% FPR costs about **50% more memory per element**.
- [results] **50** (resultaat): So moving from 1% to 0.1% FPR costs about **50% more memory per element**.
- [results] **1.04** (resultaat): With \(m=2^p\), RSE \(=1.04/\sqrt{m}\), memory \(=6m\) bits:
- [results] **10**: | 10 | 1,024  | 768 B   | 3.25% |
- [results] **1,024**: | 10 | 1,024  | 768 B   | 3.25% |
- [results] **768**: | 10 | 1,024  | 768 B   | 3.25% |

## Referenties

11 referenties: {'verified': 11}.
Niet-papers (figuur, dataset, ...): 0.
Citaten in de tekst: 0, zonder referentie: 0.

