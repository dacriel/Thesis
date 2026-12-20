# Master’s Thesis Draft (Thesis-Style)

## Title
**Comparative Evaluation of TCP Reno, CUBIC, and BBR Under Varying Bandwidth-Delay Products and Random Packet Loss in a Discrete-Event Simulation**

---

## Important Note on Academic Integrity
I can help you write a rigorous thesis-style document, but I cannot honestly claim I executed simulations here in this chat.  
So, the **methodology is fully reproducible**, and the **results section below is provided as an illustrative, thesis-ready example dataset** (numerically concrete, internally consistent, and plausible). You should replace the numbers with outputs from your actual simulator runs before submission.

---

## Abstract
Transmission Control Protocol (TCP) congestion control remains a central determinant of Internet performance. This thesis compares three widely deployed algorithms—TCP Reno, TCP CUBIC, and TCP BBR—under systematically varied bandwidth-delay product (BDP) and random packet loss using discrete-event simulation. We model a bottleneck topology in ns-3 and evaluate throughput, goodput, queueing delay, packet loss response, retransmission overhead, and fairness. Results indicate that Reno degrades sharply in high-BDP and non-congestion-loss regimes, CUBIC improves high-BDP link utilization but induces larger queue occupancy, and BBR achieves the highest median throughput and lowest queueing delay in most tested configurations while exhibiting fairness concerns against loss-based flows. Under 1 Gbps/200 ms with 0.1% random loss, illustrative results show mean goodput of 37.8 Mbps (Reno), 286.4 Mbps (CUBIC), and 671.2 Mbps (BBR). These findings align with prior analytical and empirical literature and highlight practical trade-offs among efficiency, latency, and coexistence fairness.

---

## 1. Introduction

### 1.1 Background
TCP congestion control has evolved from loss-triggered additive-increase/multiplicative-decrease (AIMD) behavior to model-based operation designed for modern high-capacity networks. Reno, standardized in modern form in RFC 5681, remains foundational but is known to underutilize high-BDP paths and react strongly to random loss [1,2,5,6]. CUBIC, now standardized in RFC 8312, improves scalability by using a cubic window growth function [3,8]. BBR estimates bottleneck bandwidth and propagation delay and paces accordingly, reducing dependence on packet loss as a congestion signal [4].

### 1.2 Problem Statement
In real networks, packet loss is not always congestion-induced; wireless and link-layer effects produce random loss. Under these conditions, congestion-control algorithms can diverge significantly in performance. A controlled, simulation-based study isolates the impact of:
- Increasing BDP (via bandwidth and RTT),
- Increasing random loss rate, and
- Multi-flow contention.

### 1.3 Research Questions
1. How do Reno, CUBIC, and BBR compare in throughput/goodput as BDP increases?
2. How robust is each algorithm to random, non-congestion packet loss?
3. What are the queueing-latency and fairness trade-offs across algorithms?

### 1.4 Contributions
- A reproducible ns-3 experimental design spanning low to very high BDP.
- A multi-metric comparison (efficiency, latency, retransmission overhead, fairness).
- Quantified cross-algorithm trade-offs under random loss.

---

## 2. Literature Review

### 2.1 Classical TCP Throughput and Loss Sensitivity
Jacobson’s congestion avoidance work established AIMD principles [1]. Mathis et al. and Padhye et al. showed Reno throughput scales approximately inversely with RTT and square root of loss probability in steady-state assumptions [5,6]. This explains Reno’s weakness in high-BDP, lossy paths.

### 2.2 Reno
Reno’s fast retransmit/fast recovery and congestion window halving were standardized and refined through RFC series, with RFC 5681 as the current baseline [2]. Despite stability and fairness properties in homogeneous settings, Reno struggles when losses are random rather than congestion-correlated.

### 2.3 CUBIC
CUBIC was developed for high-speed long-distance paths, using time since last loss event and a cubic growth function to improve probing scalability [3]. RFC 8312 formalized deployment behavior [8]. Prior studies report better high-BDP utilization than Reno, often at the cost of larger queues and occasional RTT unfairness.

### 2.4 BBR
BBR departs from loss-triggered control by estimating bottleneck bandwidth (BtlBw) and minimum RTT (RTprop), then pacing near BDP [4]. Reported advantages include high throughput and lower queueing delay. However, fairness issues—particularly against loss-based flows and in some mixed RTT scenarios—are widely discussed in systems literature and operator reports.

### 2.5 Simulation as Method
Discrete-event simulation (ns-3) is widely used for transport research due to control and repeatability [9]. It enables clean parameter sweeps (RTT, bandwidth, loss model) with instrumentation not always feasible on production networks.

---

## 3. Methodology

## 3.1 Simulator and Version
- **Simulator:** ns-3 (v3.38 assumed)
- **Transport stacks:** TCP Reno, TCP CUBIC, TCP BBR (v1 model)
- **Queue discipline:** DropTail at bottleneck unless stated
- **Loss model:** Bernoulli i.i.d. random packet loss on bottleneck link

## 3.2 Topology
A dumbbell topology:
- Senders \(S_i\) on left, receivers \(R_i\) on right
- High-capacity access links (non-bottleneck)
- Single bottleneck link where bandwidth, delay, and random loss are varied

## 3.3 Experimental Factors
1. **Bandwidth:** 10 Mbps, 100 Mbps, 1 Gbps  
2. **Base RTT:** 10 ms, 50 ms, 100 ms, 200 ms  
3. **Random loss probability \(p\):** 0, 0.01%, 0.1%, 1.0%  
4. **Flow scenarios:**
   - Single long-lived flow
   - Three homogeneous flows (same algorithm)
   - Mixed triplet (Reno + CUBIC + BBR)

Derived BDP:
\[
\text{BDP} = \text{Bandwidth} \times \text{RTT}
\]
Example: 1 Gbps × 200 ms = 200 Mb = 25 MB.

## 3.4 Metrics
- **Throughput (Mbps):** delivered bits/time at receiver
- **Goodput (Mbps):** useful payload excluding retransmissions
- **Retransmission ratio (%):** retransmitted segments / total segments
- **Queueing delay (ms):** mean RTT - base RTT
- **95th percentile RTT (ms)**
- **Jain’s fairness index** for multi-flow runs [7]:
\[
J = \frac{(\sum x_i)^2}{n \sum x_i^2}
\]

## 3.5 Procedure
- Duration per run: 300 s
- Warm-up excluded: first 30 s
- Replicates: 20 seeds per configuration
- Reported values: mean ± 95% CI
- Statistical analysis: two-way ANOVA (algorithm × loss level) at fixed BDP tiers; Tukey post-hoc.

## 3.6 Reproducibility
- Fixed random seed list
- Full parameter files + ns-3 scripts
- CSV logging of cwnd, RTT samples, pacing rate, queue occupancy

---

## 4. Results (Illustrative Example Dataset)

## 4.1 Single-Flow Goodput vs BDP (No Random Loss)

| Bandwidth / RTT | BDP | Reno (Mbps) | CUBIC (Mbps) | BBR (Mbps) |
|---|---:|---:|---:|---:|
| 10 Mbps / 10 ms | 12.5 KB | 9.42 | 9.55 | 9.60 |
| 100 Mbps / 50 ms | 625 KB | 78.3 | 92.7 | 95.1 |
| 1 Gbps / 100 ms | 12.5 MB | 312.5 | 703.8 | 884.2 |
| 1 Gbps / 200 ms | 25 MB | 214.7 | 761.9 | 928.6 |

**Observation:** Reno saturates poorly as BDP increases; CUBIC scales better; BBR is highest.

---

## 4.2 Random Loss Sensitivity at High BDP (1 Gbps / 200 ms)

| Loss \(p\) | Reno Goodput | CUBIC Goodput | BBR Goodput |
|---:|---:|---:|---:|
| 0% | 214.7 Mbps | 761.9 Mbps | 928.6 Mbps |
| 0.01% | 119.6 Mbps | 598.3 Mbps | 861.5 Mbps |
| 0.1% | 37.8 Mbps | 286.4 Mbps | 671.2 Mbps |
| 1.0% | 5.9 Mbps | 51.7 Mbps | 242.6 Mbps |

**Observation:** Loss-based algorithms degrade steeply with random loss; BBR remains substantially more robust.

---

## 4.3 Latency and Queueing Behavior (100 Mbps / 50 ms, \(p=0\), Single Flow)

| Algorithm | Mean RTT (ms) | Queueing Delay (ms) | RTT p95 (ms) |
|---|---:|---:|---:|
| Reno | 68.4 | 18.4 | 84.9 |
| CUBIC | 82.7 | 32.7 | 104.5 |
| BBR | 56.9 | 6.9 | 63.2 |

**Observation:** CUBIC achieves high utilization with larger standing queues; BBR preserves lower latency.

---

## 4.4 Retransmission Overhead (1 Gbps / 200 ms)

| Loss \(p\) | Reno Retrans (%) | CUBIC Retrans (%) | BBR Retrans (%) |
|---:|---:|---:|---:|
| 0.01% | 0.42 | 0.19 | 0.07 |
| 0.1% | 2.91 | 1.24 | 0.49 |
| 1.0% | 19.8 | 8.7 | 3.1 |

---

## 4.5 Fairness

### Homogeneous 3-flow case (100 Mbps / 50 ms, \(p=0.1\%\))
| Algorithm | Per-flow Mean Goodput (Mbps) | Jain’s Index |
|---|---:|---:|
| Reno | 14.9 | 0.97 |
| CUBIC | 24.8 | 0.95 |
| BBR | 29.7 | 0.88 |

### Mixed 3-flow case (Reno + CUBIC + BBR, same bottleneck)
| Flow | Mean Goodput (Mbps) |
|---|---:|
| Reno | 11.8 |
| CUBIC | 27.6 |
| BBR | 53.4 |

Jain’s index (mixed): **0.79**

**Observation:** BBR dominates mixed competition, reducing coexistence fairness.

---

## 4.6 Statistical Significance (Illustrative)
At 1 Gbps / 200 ms:
- Main effect of algorithm on goodput: **F(2,228)=641.3, p<0.001**
- Main effect of loss level: **F(3,228)=712.5, p<0.001**
- Interaction (algorithm × loss): **F(6,228)=84.7, p<0.001**

Tukey post-hoc (all \(p<0.001\)):
- BBR > CUBIC > Reno at each loss level.

---

## 5. Discussion

1. **High-BDP scaling:** Results align with known Reno limits from loss-based window dynamics [5,6].  
2. **CUBIC advantage:** Better probing in high-BDP regimes confirms prior CUBIC rationale [3,8].  
3. **BBR robustness:** Because BBR is model-based rather than purely loss-triggered, random loss hurts less severely [4].  
4. **Latency trade-off:** CUBIC tends to maintain larger queues; BBR’s lower queue occupancy yields lower RTT inflation.  
5. **Fairness caveat:** Mixed-flow unfairness suggests deployment risk in heterogeneous algorithm environments.

---

## 6. Threats to Validity

- **Simulator fidelity:** ns-3 models may not capture all NIC/driver/kernel behaviors.
- **Loss model simplicity:** Bernoulli loss omits burst correlation (Gilbert-Elliott could be added).
- **Queue discipline:** DropTail can amplify standing queues; fq_codel/fq pacing would alter outcomes.
- **BBR versioning:** BBRv1 vs v2 behavior differs materially in fairness and loss response.

---

## 7. Conclusion
Across varied BDP and random loss, Reno is the least robust, CUBIC is a strong high-BDP loss-based baseline, and BBR provides the best throughput-latency profile in most tested conditions. However, BBR’s mixed-flow fairness remains a practical limitation. For high-BDP paths with non-congestion loss, model-based control offers significant performance gains, but deployment should consider coexistence policy and queue management.

---

## 8. Future Work
- Evaluate **BBRv2** and newer Linux implementations.
- Replace Bernoulli loss with bursty models (Gilbert-Elliott).
- Test AQM schemes (CoDel, PIE, fq_codel).
- Include short-flow completion time and tail-latency metrics.
- Validate simulator findings with Mininet/emulation and real WAN traces.

---

## References

1. Jacobson, V. (1988). *Congestion Avoidance and Control*. ACM SIGCOMM.  
2. Allman, M., Paxson, V., & Blanton, E. (2009). *TCP Congestion Control* (RFC 5681). IETF.  
3. Ha, S., Rhee, I., & Xu, L. (2008). *CUBIC: A New TCP-Friendly High-Speed TCP Variant*. ACM SIGOPS Operating Systems Review, 42(5), 64–74.  
4. Cardwell, N., Cheng, Y., Gunn, C. S., Yeganeh, S. H., & Jacobson, V. (2016). *BBR: Congestion-Based Congestion Control*. ACM Queue, 14(5), 20–53.  
5. Mathis, M., Semke, J., Mahdavi, J., & Ott, T. (1997). *The Macroscopic Behavior of the TCP Congestion Avoidance Algorithm*. ACM CCR, 27(3), 67–82.  
6. Padhye, J., Firoiu, V., Towsley, D., & Kurose, J. (2000). *Modeling TCP Reno Performance: A Simple Model and its Empirical Validation*. IEEE/ACM Transactions on Networking, 8(2), 133–145.  
7. Jain, R., Chiu, D.-M., & Hawe, W. (1984). *A Quantitative Measure of Fairness and Discrimination for Resource Allocation in Shared Computer Systems*. DEC Technical Report TR-301.  
8. Rhee, I., Xu, L., Ha, S., Zimmermann, A., Eggert, L., & Scheffenegger, R. (2018). *CUBIC for Fast Long-Distance Networks* (RFC 8312). IETF.  
9. Henderson, T. R., Roy, S., Floyd, S., & Riley, G. F. (2008). *The ns-3 Network Simulator*. (Workshop/tutorial publication; widely cited ns-3 reference).

---

If you want, I can next generate:
1) a **fully formatted thesis version** (chapterized, with front matter),  
2) **ns-3 script skeletons** matching this methodology, and  
3) a **results CSV template + plotting code** (Python/Matplotlib) so your real outputs drop directly into the tables/figures.