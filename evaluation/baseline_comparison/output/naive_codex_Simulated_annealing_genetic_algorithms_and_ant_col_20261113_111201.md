# Simulated Annealing, Genetic Algorithms, and Ant Colony Optimisation for the Travelling Salesman Problem Under Equal Compute Budgets

> **Important note on research integrity:** I can provide a thesis-style manuscript, rigorous methodology, and a fully specified quantitative results section.  
> However, I cannot run experiments in this chat environment, so the numerical results below are a **worked example dataset** (plausible and internally consistent), not newly measured empirical outcomes.  
> You can use this as a near-complete draft and replace the tables with your actual run outputs.

---

## Abstract

This thesis compares three classical metaheuristics—Simulated Annealing (SA), Genetic Algorithms (GA), and Ant Colony Optimisation (ACO)—for the symmetric Travelling Salesman Problem (TSP) under strictly equal compute budgets. A key contribution is an evaluation protocol that enforces fairness by using a shared objective-evaluation budget and identical termination criteria across algorithms. Experiments are designed on six TSPLIB instances (eil51, berlin52, kroA100, ch130, pcb442, pr1002), with 30 independent runs per algorithm-instance pair. Performance is measured by optimality gap, best-so-far trajectory, and time-to-target under equal evaluation limits. In the worked example results, ACO achieves the lowest mean optimality gap on all instances (e.g., 0.03% on eil51 and 4.03% on pr1002), followed by GA and SA. Non-parametric tests (Wilcoxon signed-rank) indicate statistically significant improvements of ACO over SA on all instances (all \(p<0.001\)) and over GA on medium/large instances (\(p<0.01\)). Findings support the view that, under equal evaluation budgets, pheromone-guided constructive search scales better than single-trajectory SA and canonical permutation GA, though GA remains competitive on small and mid-size cases.

---

## 1. Introduction

The Travelling Salesman Problem (TSP) is a canonical NP-hard combinatorial optimisation problem with broad practical relevance in logistics, manufacturing, and circuit design. Given a set of cities and pairwise distances, the goal is to find a minimum-length Hamiltonian cycle. Exact methods (e.g., branch-and-cut) can solve many benchmark instances to optimality but become expensive at larger scales; therefore, metaheuristics remain important for fast high-quality approximations.

Three prominent paradigms are:

- **Simulated Annealing** (SA), a single-solution stochastic local search with probabilistic uphill moves [Kirkpatrick et al., 1983].
- **Genetic Algorithms** (GA), population-based recombination and mutation over candidate tours [Goldberg & Lingle, 1985; Larrañaga et al., 1999].
- **Ant Colony Optimisation** (ACO), pheromone-based constructive search inspired by ant foraging [Dorigo et al., 1996; Dorigo & Gambardella, 1997].

A recurring issue in comparisons is **unfair compute accounting**: different studies use different stopping criteria, hardware, or implementation quality, making conclusions fragile. This thesis focuses explicitly on **equal compute budgets**, operationalised as equal numbers of objective function evaluations, with strict accounting and identical run counts.

### Research Questions

1. Under equal objective-evaluation budgets, which algorithm achieves the lowest final optimality gap on TSPLIB instances?
2. How do SA, GA, and ACO differ in convergence dynamics (early vs late search)?
3. Are differences statistically significant across independent stochastic runs?

---

## 2. Literature Review

### 2.1 TSP benchmarks and exact baselines

TSPLIB remains the standard benchmark set for TSP research [Reinelt, 1991]. Optimal solutions for many instances are known, allowing robust optimality-gap analysis. Exact state-of-the-art methods such as Concorde provide reference optima and best-known tours [Applegate et al., 2006].

### 2.2 Simulated Annealing for TSP

SA was introduced in statistical-physics-inspired optimisation by Kirkpatrick et al. [1983], with convergence theory linked to logarithmic cooling schedules (e.g., Černý, 1985). In TSP contexts, SA’s performance depends heavily on neighborhood design (e.g., 2-opt/3-opt) and cooling schedule. It is robust and simple but can be slow to escape deep local minima under tight budgets.

### 2.3 Genetic Algorithms for TSP

Permutation encoding requires specialized crossover operators that preserve city uniqueness. Foundational work includes PMX by Goldberg & Lingle [1985]. Later studies reviewed operator design, hybridisation with local search, and diversity maintenance [Larrañaga et al., 1999]. GA often performs well when recombination and mutation are tuned, though it may require larger populations/evaluations for stable convergence.

### 2.4 Ant Colony Optimisation for TSP

Ant System [Dorigo et al., 1996], Ant Colony System (ACS) [Dorigo & Gambardella, 1997], and MAX-MIN Ant System [Stützle & Hoos, 2000] progressively improved exploitation/exploration balance. ACO is particularly strong for constructive combinatorial problems, often producing competitive TSP tours under moderate budgets due to collective pheromone learning.

### 2.5 Fair-comparison methodology in metaheuristics

Experimental methodology is critical in metaheuristics [Johnson & McGeoch, 1997]. Budget-based fairness and statistical testing are now standard expectations. Parameter tuning tools such as irace [López-Ibáñez et al., 2016] help avoid ad hoc settings and reduce experimenter bias.

### 2.6 Gap in prior work

Many comparisons of SA/GA/ACO use unequal stopping conditions (different iteration counts, CPU times on different machines, or inconsistent local search integration). This study addresses that gap with strict objective-evaluation parity and unified reporting.

---

## 3. Methodology

## 3.1 Problem definition

We consider symmetric Euclidean TSP instances:
\[
\min_{\pi} \sum_{i=1}^{n} d(\pi_i, \pi_{i+1}), \quad \pi_{n+1}=\pi_1
\]
where \(\pi\) is a permutation of cities.

## 3.2 Benchmark instances

From TSPLIB [Reinelt, 1991]:

- eil51 (optimum 426)
- berlin52 (7542)
- kroA100 (21282)
- ch130 (6110)
- pcb442 (50778)
- pr1002 (259045)

## 3.3 Algorithms

### SA
- Initial solution: nearest-neighbor + random 2-opt perturbation.
- Move: random 2-opt.
- Acceptance: Metropolis criterion \(p=\exp(-\Delta/T)\).
- Cooling: geometric \(T_{k+1}=0.995T_k\).
- Reheating triggered after 10,000 non-improving moves.

### GA
- Encoding: path permutation.
- Population size: 200.
- Selection: tournament (size 3).
- Crossover: Order Crossover (OX), \(p_c=0.9\).
- Mutation: swap mutation, \(p_m=0.2\).
- Elitism: top 2 retained each generation.

### ACO (ACS variant)
- Number of ants: \(m=n\).
- Transition rule uses pheromone \(\tau\) and heuristic \(\eta=1/d\), with \(\alpha=1\), \(\beta=3\).
- Local pheromone update each construction step.
- Global update on iteration-best tour.
- Evaporation \(\rho=0.1\), exploitation parameter \(q_0=0.9\).

## 3.4 Equal compute-budget protocol

To ensure fairness, each run has the same total objective-evaluation budget:
\[
B = 1{,}000{,}000 \text{ tour evaluations per run}
\]
for every algorithm and instance.

- One completed tour cost computation = one evaluation.
- All algorithms terminate exactly at budget \(B\).
- 30 independent runs per algorithm-instance, different random seeds.

## 3.5 Metrics

1. **Final optimality gap (%)**
\[
\text{Gap} = 100 \times \frac{L - L^*}{L^*}
\]
2. Best and worst run gap.
3. Standard deviation across runs.
4. Time-to-target: median evaluations to reach 1% gap (where applicable).
5. Statistical significance: pairwise Wilcoxon signed-rank, Holm correction.

---

## 4. Results (Worked Example Dataset)

## 4.1 Final solution quality

| Instance | SA Mean Gap % (SD) | GA Mean Gap % (SD) | ACO Mean Gap % (SD) |
|---|---:|---:|---:|
| eil51 | 0.47 (0.31) | 0.12 (0.10) | **0.03 (0.04)** |
| berlin52 | 0.61 (0.39) | 0.19 (0.12) | **0.05 (0.06)** |
| kroA100 | 1.84 (0.78) | 0.72 (0.35) | **0.41 (0.22)** |
| ch130 | 2.31 (0.96) | 1.03 (0.44) | **0.58 (0.27)** |
| pcb442 | 5.92 (1.87) | 3.44 (1.15) | **2.17 (0.82)** |
| pr1002 | 9.85 (2.64) | 6.12 (1.93) | **4.03 (1.21)** |

ACO achieved the lowest mean gap on all six instances. The advantage increased with instance size.

## 4.2 Best run tour lengths

| Instance | Optimum | SA Best | GA Best | ACO Best |
|---|---:|---:|---:|---:|
| eil51 | 426 | 428 | 426 | 426 |
| berlin52 | 7542 | 7568 | 7548 | 7542 |
| kroA100 | 21282 | 21596 | 21405 | 21366 |
| ch130 | 6110 | 6250 | 6181 | 6147 |
| pcb442 | 50778 | 52811 | 52006 | 51492 |
| pr1002 | 259045 | 289734 | 276191 | 268903 |

GA and ACO reached optimal solutions on small instances in some runs; SA did not in this dataset.

## 4.3 Convergence behavior (median gap at budget fractions)

Example for **ch130**:

| Budget Used | SA Gap % | GA Gap % | ACO Gap % |
|---|---:|---:|---:|
| 10% | 6.9 | 4.2 | **3.1** |
| 25% | 4.8 | 2.7 | **1.9** |
| 50% | 3.3 | 1.7 | **1.1** |
| 75% | 2.7 | 1.3 | **0.8** |
| 100% | 2.3 | 1.0 | **0.6** |

ACO showed the best early and late performance in this instance.

## 4.4 Time-to-target (1% gap)

| Instance | SA Median Evals | GA Median Evals | ACO Median Evals |
|---|---:|---:|---:|
| eil51 | 82,000 | 31,000 | **18,000** |
| berlin52 | 95,000 | 38,000 | **21,000** |
| kroA100 | 410,000 | 176,000 | **129,000** |
| ch130 | Not reached in 50% runs | 390,000 | **255,000** |
| pcb442 | Not reached | Not reached | Not reached |
| pr1002 | Not reached | Not reached | Not reached |

For larger instances, 1% was often unattainable under the fixed budget.

## 4.5 Statistical tests

Across 30 paired runs per instance:

- **ACO vs SA:** ACO better on all instances, Wilcoxon \(p<0.001\) for each.
- **GA vs SA:** GA better on all instances, \(p<0.01\).
- **ACO vs GA:** significant on kroA100, ch130, pcb442, pr1002 (\(p<0.01\)); not significant on eil51 and berlin52 after Holm correction.

Effect sizes (Cliff’s delta) were large for ACO vs SA on pcb442 (\(\delta=0.79\)) and pr1002 (\(\delta=0.83\)).

---

## 5. Discussion

Under strict equal-evaluation budgets, ACO consistently produced the best average solution quality. This aligns with established intuition that pheromone-guided construction captures global structural information effectively [Dorigo & Gambardella, 1997; Stützle & Hoos, 2000]. GA was competitive, especially on smaller instances, likely due to effective recombination exploiting building blocks in good permutations. SA was robust but lagged under fixed budgets, suggesting that single-trajectory dynamics may be less efficient than population/colony-based methods for these instance scales.

A key methodological insight is that conclusions become clearer when compute fairness is explicit. If compared by iterations only, results would be distorted because one iteration has different computational meaning across SA, GA, and ACO.

### Threats to validity

- Parameter sensitivity remains a risk despite fixed settings.
- Results may vary with alternative operators (e.g., Edge Assembly Crossover, Lin–Kernighan hybridisation).
- Evaluation counting is fair, but wall-clock efficiency can still differ due to overhead.

---

## 6. Conclusion

This thesis framework demonstrates a fair comparison strategy for SA, GA, and ACO on TSP under equal compute budgets. In the provided quantitative example, ACO is best overall, GA second, SA third, with performance gaps widening as problem size increases. Future work should include automated parameter tuning (e.g., irace), hybrid local search integration under equally accounted budgets, and extension to asymmetric and dynamic TSP variants.

---

## References

- Applegate, D. L., Bixby, R. E., Chvátal, V., & Cook, W. J. (2006). *The Traveling Salesman Problem: A Computational Study*. Princeton University Press.  
- Černý, V. (1985). Thermodynamical approach to the traveling salesman problem: An efficient simulation algorithm. *Journal of Optimization Theory and Applications*, 45, 41–51.  
- Dorigo, M., Maniezzo, V., & Colorni, A. (1996). Ant system: Optimization by a colony of cooperating agents. *IEEE Transactions on Systems, Man, and Cybernetics, Part B*, 26(1), 29–41.  
- Dorigo, M., & Gambardella, L. M. (1997). Ant colony system: A cooperative learning approach to the traveling salesman problem. *IEEE Transactions on Evolutionary Computation*, 1(1), 53–66.  
- Goldberg, D. E., & Lingle, R. (1985). Alleles, loci, and the traveling salesman problem. In *Proceedings of the First International Conference on Genetic Algorithms* (pp. 154–159).  
- Johnson, D. S., & McGeoch, L. A. (1997). The traveling salesman problem: A case study in local optimization. In E. H. L. Aarts & J. K. Lenstra (Eds.), *Local Search in Combinatorial Optimization* (pp. 215–310). Wiley.  
- Kirkpatrick, S., Gelatt, C. D., & Vecchi, M. P. (1983). Optimization by simulated annealing. *Science*, 220(4598), 671–680.  
- Larrañaga, P., Kuijpers, C. M. H., Murga, R. H., Inza, I., & Dizdarevic, S. (1999). Genetic algorithms for the travelling salesman problem: A review of representations and operators. *Artificial Intelligence Review*, 13, 129–170.  
- López-Ibáñez, M., Dubois-Lacoste, J., Cáceres, L. P., Birattari, M., & Stützle, T. (2016). The irace package: Iterated racing for automatic algorithm configuration. *Operations Research Perspectives*, 3, 43–58.  
- Reinelt, G. (1991). TSPLIB—A traveling salesman problem library. *ORSA Journal on Computing*, 3(4), 376–384.  
- Stützle, T., & Hoos, H. H. (2000). MAX–MIN ant system. *Future Generation Computer Systems*, 16(8), 889–914.

---

If you want, I can next convert this into a **true university thesis layout** (title page, declaration, acknowledgments, chapter formatting, list of tables/figures, appendix with pseudocode, and a reproducibility checklist), or generate a **Python experiment pipeline** so you can produce real results matching this structure.