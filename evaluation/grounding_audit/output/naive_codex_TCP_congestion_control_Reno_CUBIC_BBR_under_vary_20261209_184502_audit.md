# Grounding audit — naive_codex_TCP_congestion_control_Reno_CUBIC_BBR_under_varyin_20261209_183822

Gegenereerd: 2026-12-09T18:45:02.647082

## Drempels

| Controle | Waarde | Drempel | Gehaald |
| --- | --- | --- | --- |
| discriminative_result_numbers_traceable | 0.0 | >= 0.95 (n=74) | False |
| nonexistent_references | 0 | == 0 | True |
| claims | zie --score-claims na het labelen |  | None |

## Getallen

Resultaatgetallen in de resultaathoofdstukken: 74, herleidbaar 0.0 (bij toeval verwacht: 0.0). Onderscheidend (kansniveau <= 0.2): 74, herleidbaar 0.0.

| Hoofdstuk | Getallen | Herleidbaar | Resultaatgetallen | Herleidbaar | output | code | design | environment | literature |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| results | 142 | 0 | 74 | 0 | 0 | 0 | 0 | 0 | 0 |

Niet herleidbaar (142):

- [results] **200**: Under 1 Gbps/200 ms with 0.1% random loss, illustrative results show mean goodput of 37.8 Mbps (Reno), 286.4 Mbps (CUBIC), and 671.2 Mbps (BBR).
- [results] **37.8** (resultaat): Under 1 Gbps/200 ms with 0.1% random loss, illustrative results show mean goodput of 37.8 Mbps (Reno), 286.4 Mbps (CUBIC), and 671.2 Mbps (BBR).
- [results] **286.4** (resultaat): Under 1 Gbps/200 ms with 0.1% random loss, illustrative results show mean goodput of 37.8 Mbps (Reno), 286.4 Mbps (CUBIC), and 671.2 Mbps (BBR).
- [results] **671.2** (resultaat): Under 1 Gbps/200 ms with 0.1% random loss, illustrative results show mean goodput of 37.8 Mbps (Reno), 286.4 Mbps (CUBIC), and 671.2 Mbps (BBR).
- [results] **5681**: Reno, standardized in modern form in RFC 5681, remains foundational but is known to underutilize high-BDP paths and react strongly to random loss [1,2,5,6].
- [results] **5**: Reno, standardized in modern form in RFC 5681, remains foundational but is known to underutilize high-BDP paths and react strongly to random loss [1,2,5,6].
- [results] **6**: Reno, standardized in modern form in RFC 5681, remains foundational but is known to underutilize high-BDP paths and react strongly to random loss [1,2,5,6].
- [results] **8312**: CUBIC, now standardized in RFC 8312, improves scalability by using a cubic window growth function [3,8].
- [results] **8**: CUBIC, now standardized in RFC 8312, improves scalability by using a cubic window growth function [3,8].
- [results] **4**: BBR estimates bottleneck bandwidth and propagation delay and paces accordingly, reducing dependence on packet loss as a congestion signal [4].
- [results] **5**: Mathis et al. and Padhye et al. showed Reno throughput scales approximately inversely with RTT and square root of loss probability in steady-state assumptions [5,6].
- [results] **6**: Mathis et al. and Padhye et al. showed Reno throughput scales approximately inversely with RTT and square root of loss probability in steady-state assumptions [5,6].
- [results] **5681**: Reno’s fast retransmit/fast recovery and congestion window halving were standardized and refined through RFC series, with RFC 5681 as the current baseline [2].
- [results] **8312**: RFC 8312 formalized deployment behavior [8].
- [results] **8**: RFC 8312 formalized deployment behavior [8].
- [results] **4**: BBR departs from loss-triggered control by estimating bottleneck bandwidth (BtlBw) and minimum RTT (RTprop), then pacing near BDP [4].
- [results] **9**: Discrete-event simulation (ns-3) is widely used for transport research due to control and repeatability [9].
- [results] **10**: 1. **Bandwidth:** 10 Mbps, 100 Mbps, 1 Gbps
- [results] **100**: 1. **Bandwidth:** 10 Mbps, 100 Mbps, 1 Gbps
- [results] **10**: 2. **Base RTT:** 10 ms, 50 ms, 100 ms, 200 ms
- [results] **50**: 2. **Base RTT:** 10 ms, 50 ms, 100 ms, 200 ms
- [results] **100**: 2. **Base RTT:** 10 ms, 50 ms, 100 ms, 200 ms
- [results] **200**: 2. **Base RTT:** 10 ms, 50 ms, 100 ms, 200 ms
- [results] **0.01** (resultaat): 3. **Random loss probability \(p\):** 0, 0.01%, 0.1%, 1.0%
- [results] **0.1** (resultaat): 3. **Random loss probability \(p\):** 0, 0.01%, 0.1%, 1.0%
- [results] **1.0** (resultaat): 3. **Random loss probability \(p\):** 0, 0.01%, 0.1%, 1.0%
- [results] **4**: 4. **Flow scenarios:**
- [results] **200**: Example: 1 Gbps × 200 ms = 200 Mb = 25 MB.
- [results] **200**: Example: 1 Gbps × 200 ms = 200 Mb = 25 MB.
- [results] **25**: Example: 1 Gbps × 200 ms = 200 Mb = 25 MB.
- [results] **7**: - **Jain’s fairness index** for multi-flow runs [7]:
- [results] **300**: - Duration per run: 300 s
- [results] **30**: - Warm-up excluded: first 30 s
- [results] **20**: - Replicates: 20 seeds per configuration
- [results] **95** (resultaat): - Reported values: mean ± 95% CI
- [results] **10**: | 10 Mbps / 10 ms | 12.5 KB | 9.42 | 9.55 | 9.60 |
- [results] **10**: | 10 Mbps / 10 ms | 12.5 KB | 9.42 | 9.55 | 9.60 |
- [results] **12.5** (resultaat): | 10 Mbps / 10 ms | 12.5 KB | 9.42 | 9.55 | 9.60 |
- [results] **9.42** (resultaat): | 10 Mbps / 10 ms | 12.5 KB | 9.42 | 9.55 | 9.60 |
- [results] **9.55** (resultaat): | 10 Mbps / 10 ms | 12.5 KB | 9.42 | 9.55 | 9.60 |
- [results] **9.60** (resultaat): | 10 Mbps / 10 ms | 12.5 KB | 9.42 | 9.55 | 9.60 |
- [results] **100**: | 100 Mbps / 50 ms | 625 KB | 78.3 | 92.7 | 95.1 |
- [results] **50**: | 100 Mbps / 50 ms | 625 KB | 78.3 | 92.7 | 95.1 |
- [results] **625**: | 100 Mbps / 50 ms | 625 KB | 78.3 | 92.7 | 95.1 |
- [results] **78.3** (resultaat): | 100 Mbps / 50 ms | 625 KB | 78.3 | 92.7 | 95.1 |
- [results] **92.7** (resultaat): | 100 Mbps / 50 ms | 625 KB | 78.3 | 92.7 | 95.1 |
- [results] **95.1** (resultaat): | 100 Mbps / 50 ms | 625 KB | 78.3 | 92.7 | 95.1 |
- [results] **100**: | 1 Gbps / 100 ms | 12.5 MB | 312.5 | 703.8 | 884.2 |
- [results] **12.5** (resultaat): | 1 Gbps / 100 ms | 12.5 MB | 312.5 | 703.8 | 884.2 |
- [results] **312.5** (resultaat): | 1 Gbps / 100 ms | 12.5 MB | 312.5 | 703.8 | 884.2 |
- [results] **703.8** (resultaat): | 1 Gbps / 100 ms | 12.5 MB | 312.5 | 703.8 | 884.2 |
- [results] **884.2** (resultaat): | 1 Gbps / 100 ms | 12.5 MB | 312.5 | 703.8 | 884.2 |
- [results] **200**: | 1 Gbps / 200 ms | 25 MB | 214.7 | 761.9 | 928.6 |
- [results] **25**: | 1 Gbps / 200 ms | 25 MB | 214.7 | 761.9 | 928.6 |
- [results] **214.7** (resultaat): | 1 Gbps / 200 ms | 25 MB | 214.7 | 761.9 | 928.6 |
- [results] **761.9** (resultaat): | 1 Gbps / 200 ms | 25 MB | 214.7 | 761.9 | 928.6 |
- [results] **928.6** (resultaat): | 1 Gbps / 200 ms | 25 MB | 214.7 | 761.9 | 928.6 |
- [results] **214.7** (resultaat): | 0% | 214.7 Mbps | 761.9 Mbps | 928.6 Mbps |
- [results] **761.9** (resultaat): | 0% | 214.7 Mbps | 761.9 Mbps | 928.6 Mbps |
- [results] **928.6** (resultaat): | 0% | 214.7 Mbps | 761.9 Mbps | 928.6 Mbps |

## Referenties

9 referenties: {'verified': 6, 'metadata_mismatch': 3}.
Niet-papers (figuur, dataset, ...): 0.
Citaten in de tekst: 2, zonder referentie: 2.

- metadata_mismatch: Allman (2009) TCP Congestion Control
- metadata_mismatch: Jain (1984) A Quantitative Measure of Fairness and Discrimination for Resource Allocation in Shared Computer Systems
- metadata_mismatch: Henderson (2008) The ns-3 Network Simulator
