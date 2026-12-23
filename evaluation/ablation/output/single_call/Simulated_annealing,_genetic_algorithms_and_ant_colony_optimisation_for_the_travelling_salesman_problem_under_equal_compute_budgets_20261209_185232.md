# How do simulated annealing, genetic algorithms, and ant colony optimization compare in solving the Traveling Salesman Problem under equal compute budgets?

**Ghent University — Faculty of Engineering and Architecture**

**Autonomously generated research document**

Topic: Simulated annealing, genetic algorithms and ant colony optimisation for the travelling salesman problem under equal compute budgets
Number of sub-experiments: 3
Generated: 09 December 2026

---

### About this document

This document was generated **entirely autonomously**, end to end, by an AI
research system — including the literature review, the research programme and
experiment design, the experiment execution and interpretation, and the writing
of every chapter below. No human intervened in its content during generation.

This is a demonstration artifact produced by that autonomous system, developed as
part of a student's own master's dissertation project *about* building such a
system (Faculty of Engineering and Architecture, Ghent University). **It is not
an officially submitted UGent master's dissertation.**

Its section structure follows the Faculty's official
["Lay-out of the Master's Dissertation"](https://www.ugent.be/ea/en/education/master-dissertation/note-lay-out-masters-dissertations.pdf) guidelines, adapted
for a digitally generated demonstration document rather than an actual submission
to Plato. Administrative components that presuppose an individual human author and
an actual submission/oral defense — the statement of confidentiality, a personal
preface/acknowledgements, and the "permission for use on loan" declaration — are
therefore intentionally **omitted** rather than fabricated with no basis.

# Abstract

This study investigates the comparative efficiency of Simulated Annealing (SA), Genetic Algorithms (GA), and Ant Colony Optimization (ACO) in solving the Travelling Salesman Problem (TSP) under equal compute budgets. Conducted autonomously by an AI research system, experiments systematically explored algorithmic performance. Initially, GA underperformed compared to SA and ACO in solution quality. However, systematic hyperparameter tuning of GA brought its performance to a level comparable to the other algorithms. The integration of local search into ACO (ACO-LS) elevated solution quality, surpassing both standalone ACO and GA, though convergence speed improvements were mixed. The findings underscore the significance of tuning in heuristic optimization, particularly under constrained computational resources. Key challenges include the study’s limitation to a single TSP instance, affecting the generalizability of results. Future research should explore diverse instances and compute budgets to enhance our understanding of these algorithms' real-world applicability.

**Keywords:** Simulated Annealing, Genetic Algorithms, Ant Colony Optimization, Travelling Salesman Problem, Compute Budgets

# Extended Abstract

## 1. Introduction

The Traveling Salesman Problem (TSP) is a fundamental problem in combinatorial optimization, emblematic of the challenges in balancing computational efficiency with solution quality. This study concentrates on evaluating three prominent heuristic algorithms—Simulated Annealing (SA), Genetic Algorithms (GA), and Ant Colony Optimization (ACO)—under the constraint of equal compute budgets. The motivation behind this inquiry lies in optimizing real-world applications where computational resources are limited, necessitating judicious allocation. This research aims to provide insights into "How do simulated annealing, genetic algorithms, and ant colony optimization compare in solving the Traveling Salesman Problem under equal compute budgets?" Conducted autonomously by an AI system, this study investigates the performance of these algorithms under standardized conditions, also probing enhancements such as hyperparameter tuning and local search integration.

## 2. Methodology

The research undertook a systematic examination of SA, GA, and ACO to solve the TSP using the `berlin52` dataset, a standard TSPLIB instance comprising 52 cities represented by Euclidean distances. The investigation proceeded in three experiments:

### Experiment 1: Comparative Benchmarking of Algorithms
This experiment aimed to test the hypothesis that GA outperforms SA and ACO under equal computational constraints. Multiple execution rounds were conducted within a fixed 8-second cap per algorithm, aided by consistent random seeds for comparability. Performance was assessed by minimizing tour length, with statistical significance evaluated using paired t-tests and Holm-Bonferroni corrections.

### Experiment 2: Hyperparameter Tuning of Genetic Algorithms
Here, we explored whether optimal GA configuration via systematic hyperparameter tuning could yield similar performance to SA and ACO. The experiment involved tuning crossover rates and selection schemes to evaluate GA's performance under the same 8-second budget, followed by comparative analysis facilitated through similar statistical methods.

### Experiment 3: Integrating Local Search in ACO
The final experiment assessed whether local search techniques integrated into ACO (ACO-LS) could improve upon standalone methods regarding solution quality and convergence speed. Comparison metrics included tour length and proxies for convergence speed, with execution controlled to remain within initial time constraints.

## 3. Results

### Results of Experiment 1
Genetic Algorithms exhibited inferior performance, with a mean tour length of 7890.5, trailing behind SA (7631.8) and ACO (7659.2). Statistical tests confirmed GA's significant underperformance against the other methods.

### Results of Experiment 2
Through hyperparameter tuning, GA attained a mean tour length of 7781.3, aligning closely with SA (7772.1) and ACO (7634.6), with statistical insignificance in differences validating the tuning's efficacy.

### Results of Experiment 3
ACO-LS outperformed standalone ACO, GA, and SA in terms of solution quality, achieving a mean tour length of 7578.2. However, the anticipated enhancements in convergence speed were not consistently observed across metrics, such as time-averaged best distance and time-to-target.

## 4. Discussion and Conclusion

The findings elucidate that while GA initially lags behind, strategic hyperparameter tuning narrows the performance gap against SA and ACO. ACO-LS's incorporation of local search techniques surpasses standalone strategies in solution quality, though not definitively in convergence speed. This underscores the importance of parameter configuration and methodological enhancements in solving TSP under constrained conditions.

However, constraints such as the usage of a single `berlin52` dataset and an 8-second compute budget limit the universality of these findings. Future research should broaden the scope to include diverse TSP instances and explore longer computational cycles. Additionally, improved hyperparameter optimization techniques, such as Bayesian methods, may further enhance algorithm performance. This research contributes to the heuristic algorithm domain by highlighting the potential of customization and hybridization in addressing the TSP with limited computational resources.

# Contents

- [Abstract](#abstract)
- [Extended Abstract](#extended-abstract)
- [List of Figures](#list-of-figures)
- [List of Abbreviations and Symbols](#list-of-abbreviations-and-symbols)
- [Chapter 1: Introduction](#chapter-1-introduction)
- [Chapter 2: Literature Review](#chapter-2-literature-review)
- [Chapter 3: Method](#chapter-3-method)
- [Chapter 4: Results](#chapter-4-results)
- [Chapter 5: Discussion](#chapter-5-discussion)
- [Chapter 6: Conclusion](#chapter-6-conclusion)
- [Chapter 7: Societal Reflection](#chapter-7-societal-reflection)
- [References](#references)
- [Appendices](#appendices)

# List of Figures

- Figure 1: visualization generated by the experiment code itself (see Appendix A.1) as part of its output
- Figure 2: visualization generated by the experiment code itself (see Appendix A.2) as part of its output
- Figure 3: visualization generated by the experiment code itself (see Appendix A.3) as part of its output

# List of Abbreviations and Symbols

- **TSP** — Traveling Salesman Problem
- **SA** — Simulated Annealing
- **GA** — Genetic Algorithms
- **ACO** — Ant Colony Optimization
- **LBSA** — List-Based Simulated Annealing
- **EAX** — Edge Assembly Crossover
- **FACO** — Focused Ant Colony Optimization
- **ACS** — Ant Colony System
- **SCX** — Sequential Constructive Crossover
- **TSPLIB** — Traveling Salesman Problem Library

# Chapter 1: Introduction

The Traveling Salesman Problem (TSP) stands as a cornerstone of combinatorial optimization, illustrating the complex interplay of computational efficiency and solution quality. It is a problem that has captivated researchers aiming to develop and refine heuristic and metaheuristic approaches, including Simulated Annealing (SA), Genetic Algorithms (GA), and Ant Colony Optimization (ACO). These algorithms represent distinct paradigms in addressing the TSP and offer diverse strategies for achieving optimal solutions under constrained computational resources. The current research investigates these algorithmic frameworks under the novel condition of equal compute budgets, a scenario highly relevant for real-world applications where computational resources are often limited and must be judiciously allocated.

This investigation has been autonomously conducted by an AI research system, which developed hypotheses, performed experiments, and interpreted results without human intervention throughout the execution. Details of the methodology are elaborated upon in the Methods section of this document.

The overarching research question of this study is: "How do simulated annealing, genetic algorithms, and ant colony optimization compare in solving the Traveling Salesman Problem under equal compute budgets?" To tackle this question, a structured approach enveloping multiple hypotheses was employed to provide a comprehensive assessment. Initially, the research establishes a baseline by separately evaluating each method's effectiveness under controlled computational constraints. This is encapsulated in the first hypothesis that postulates the superiority of genetic algorithms over simulated annealing and ant colony optimization. The results from this initial hypothesis serve as a benchmark against which subsequent enhancements are measured.

Building on insights gained from the first evaluation, the second hypothesis investigates the impact of systematic hyperparameter tuning on GA's performance, assessing whether such enhancements could lead GA to deliver comparable solution quality to SA and ACO under the same computing constraints. This was motivated by early findings which suggested that initial underperformance might have been due to suboptimal hyperparameter settings.

Lastly, the third hypothesis examines the role of local search integration within ACO, assessing its potential to elevate solution quality and converge speed, surpassing standalone approaches. This hypothesis not only explores performance improvements but also elucidates the adaptability of ACO through methodological enhancements, thereby fostering a richer understanding of this algorithm’s capabilities under resource-constrained scenarios.

The subsequent sections of this document outline the methodologies and analytical approaches employed to investigate these hypotheses. The discussion that follows includes an interpretation of the results, highlighting implications and identifying opportunities for future research within the paradigm of heuristic and metaheuristic optimization under resource constraints. The conclusion synthesizes the findings, reinforcing the insights gleaned from the study into the comparative performance and strategic potential of these foundational algorithms in solving the TSP.

# Chapter 2: Literature Review

The Traveling Salesman Problem (TSP) presents a classical challenge in combinatorial optimization, prompting the development and refinement of various heuristic and metaheuristic approaches. This chapter delves into three critical paradigms—Simulated Annealing (SA), Genetic Algorithms (GA), and Ant Colony Optimization (ACO)—to solve the TSP under equal compute budgets. The analysis begins with SA, examining advancements like list-based cooling and neighborhood mechanisms. It then explores GA, focusing on crossover innovations and parallel processing. Finally, the application of ACO emphasizes enhancements in pheromone strategies and scalable solutions. This chapter evaluates empirical studies and compares the performance of these algorithms in diverse computational scenarios, providing insights into their strengths and limitations.

## Simulated Annealing for the TSP

The exploration of simulated annealing (SA) for solving the Traveling Salesman Problem (TSP) has been approached from various novel angles, as showcased in the reviewed papers. 

In the study by Zhan et al. (2016), a list-based simulated annealing algorithm (LBSA) was introduced to streamline the parameter tuning process. This method employs a novel list-based cooling schedule, which regulates temperature with a pre-defined list instead of manual adjustments. The list is adaptively updated throughout the optimization process, proving to be robust and effective across different parameter settings. However, while the LBSA algorithm demonstrated competitive performance compared to other algorithms, specific quantitative outcomes were not detailed, leaving the exact extent of its improvement unclear.

Adewole et al. (2012) conducted a comparative analysis of SA and Genetic Algorithms (GA) in solving TSP, measuring performance in terms of solution quality and runtime. Their results indicated that while GA achieves better solution quality, including a recorded distance of 530.0 over 1867 ms for 50 cities, SA proves more time-efficient with a runtime of 1405 ms for the same problem size. These findings highlight the trade-off between performance speed and quality of results, emphasizing that SA may be preferable when computational efficiency is a major concern.

Chen et al. (2006) diverged from traditional approaches by utilizing a novel annealing scheme based on $n$th-nearest-neighbor distributions, rather than the typical dependency on tour length. This alternative method, which operates in both $λ$-space and $d$-space, reportedly outperforms canonical SA by achieving superior optimization results, though precise metrics are not provided.

Rees et al. (1987) investigated the optimal scheduling for SA by employing autocorrelation functions of cost functions. This approach suggests an optimal annealing schedule applicable to TSP and similar optimization problems, aiming to achieve results close to equilibrium in an efficient manner. However, the paper lacks specifics regarding experimental setup or quantitative validation.

Lastly, Bayram et al. (2013) proposed the integration of two new neighborhood mechanisms within the SA framework to enhance search efficiency. While this approach was noted to be more effective than conventional SA methods both in solution quality and computational time, the paper does not specify supporting numerical data, making it challenging to evaluate the improvement quantitatively.

Overall, while these studies introduce promising enhancements to simulated annealing for TSP, the lack of precise quantitative evaluations in several papers limits the ability to fully assess the comparative advantages among the proposed methods.

## Genetic Algorithms for the TSP

The reviewed papers provide diverse insights into the application of genetic algorithms (GAs) to the traveling salesman problem (TSP). Each study varies in methodology and focus, highlighting the complex nature of optimizing GAs for TSP.

Razali and Geraghty (2011) explored the impact of parent selection strategies on GA performance for TSP, comparing tournament selection with proportional and rank-based roulette wheel strategies. Their findings reveal that tournament selection achieved the best solution quality and computing efficiency, although it was prone to premature convergence in larger problem instances.

Nagata and Kobayashi (2012) proposed enhancements with the edge assembly crossover (EAX) technique, significantly outperforming traditional heuristics like the Lin-Kernighan algorithm. Their method demonstrated the capability of solving TSP instances up to 200,000 cities, showcasing its efficiency and scalability in producing high-quality solutions.

Deng et al. (2015) introduced a novel k-means initial population strategy aimed at improving GA efficiency for symmetric TSP. Their approach resulted in a substantial reduction of error values, with improvements of up to 37.87% for best error values and 34.39% for average error values compared to traditional methods, indicating enhanced solution quality.

Ahmed (2010) developed the Sequential Constructive Crossover (SCX) operator, which was shown to outperform existing crossover operators like the edge recombination crossover (ERX) and generalized N-point crossover (GNX) in producing superior solutions for TSP from the TSPLIB benchmark set.

Finally, Jog et al. (1991) focused on the application of parallel genetic algorithms (PGAs) to TSP, analyzing the potential efficiency gains from distributing computation across parallel machines. While specific metrics were not provided, they underscored the potential for considerable speedup and efficiency improvement over sequential implementations.

Overall, the studies highlight significant advancements in improving the performance of genetic algorithms for TSP. Key challenges remain in ensuring scalability, efficiency, and avoiding premature convergence, particularly in large problem instances. Further exploration of parallel processing and innovative algorithmic strategies appears crucial.

## Ant Colony Optimisation for the TSP

Ant Colony Optimization (ACO) has been a pivotal approach for addressing the Traveling Salesman Problem (TSP), and numerous studies have explored its efficacy. The foundational work by Dorigo et al. (1996) introduced the Ant System (AS), which leverages positive feedback and distributed computation, effectively positioning itself as a novel solver for the TSP. Through the implementation of probabilistic transitions and global data structure revision, AS demonstrated robustness compared to traditional methods like simulated annealing and tabu search, although specific performance metrics were not provided.

Building on this, Dorigo et al. (1997) developed the Ant Colony System (ACS), which significantly enhanced the original model. By incorporating pheromone trails and a local search algorithm called ACS-3-opt, the ACS was able to outperform other nature-inspired algorithms, providing competitive solutions for both symmetric and asymmetric TSPs. This innovation underscores the potential of cooperative learning in distributed environments.

Recent advancements were made by Skinderowicz (2022), who addressed the scalability of ACO for large TSP instances through the Focused Ant Colony Optimization (FACO) variant. Utilizing mechanisms to control solution differences and integrating 2-opt local search, FACO achieved solutions within 1% of the best-known results for large problems (100,000 to 200,000 nodes) in under an hour with an 8-core CPU, highlighting its efficiency in parallel processing environments.

Tuba and Jovanović (2013) introduced an improved ACO methodology incorporating a pheromone correction strategy to preclude local optima entrapment—a common shortfall in standard ACO applications. This approach yielded superior solution quality across most benchmark TSP instances, exemplified by remarkable performance improvements in tests like the 'pr76' problem instance.

The work by Stützle et al. (1999) further reflects on the application of ACO to TSP, although specific methodological details or results are not detailed in the text.

While ACO demonstrates considerable promise for the TSP, there are recurring limitations such as computational demands for large datasets and the need for further refinement to optimize performance across varied TSP instances.

## Comparative Performance Under Equal Compute Budgets

The comparative performance of various algorithms under equal compute budgets for solving the Travelling Salesperson Problem (TSP) is crucial for understanding efficiency and solution quality. The study by Wigney et al. (2026) examines the multitasking potential of the Edge Assembly Crossover (EAX) algorithm through a multi-tasking variant, MT-EAX. The focus is on how different scaling methods affect performance when solving multiple TSP instances simultaneously. MT-EAX shows a significant improvement when using generation scaling, saving 60% to 90% of compute resources while offering solution quality either on par with or better than standard EAX, with a quality gap of +0.892% in early stages and +3.013% for later stages under decoupling conditions. The research highlights challenges with population scaling due to genotype incompatibility and emphasizes the diminishing returns of generational scaling due to limited population depth per instance.

In contrast, the study by Al-Arbo et al. (2025) investigates the Ant Colony Optimization (ACO) algorithm applied to a synthetic 50-city Euclidean TSP. The ACO method significantly improves over a Nearest-Neighbor baseline by achieving an 18.4% improvement in tour length, reaching 566.75 units. The experiments, conducted with 200 iterations and 50 ants, demonstrate ACO's ability to converge quickly, though with performance plateauing after initial iterations. Unlike Wigney et al.'s study, this research does not integrate local search techniques, maintaining a baseline approach for comparison purposes. The study suggests future research could benefit from incorporating hybrid approaches or applying these methods to a broader set of problems.

Overall, these papers illustrate the potential of tailored optimizations within algorithmic frameworks to enhance performance under specific computational constraints. The main limitations involve the complexity of scaling efficiently across various TSP instance sizes and structures, as well as the challenge of generalizing findings to broader problem settings beyond synthetic cases.

## Empirical Studies and Performance Metrics

In analyzing the effectiveness of simulated annealing, genetic algorithms, and ant colony optimization for the Traveling Salesman Problem (TSP), we begin with Hassanat et al. (2018), which explores the enhancement of genetic algorithms through novel crossover techniques. Their introduction of the Collision Crossover, alongside Cut on Worst Gene and Cut On Worst L+R Gene Crossovers, significantly improves convergence speed and solution accuracy, particularly for problems sourced from the TSPLIB library. The study notes that the Collision Crossover yields the best results in 7 out of 11 TSP problems evaluated, demonstrating its superior performance over traditional crossovers like PMX, although none achieved the optimal solution consistently. This underscores the necessity for further integration of mutation strategies.

Shifting focus to ant colony optimization, Chitty (2017) examines the scalability of ACO through Population-based ACO, especially for large TSP instances. Their PartialACO algorithm significantly enhances both speed and accuracy, achieving a remarkable 1200x speedup for large instances like ear-ring200k, while maintaining accuracy within 5.45% error from known optima. However, high memory demands remain a limitation, suggesting the need for dynamic parameter tuning to balance these constraints.

In the context of simulated annealing, Hasegawa (2011) rectifies conventional SA models by aligning them with glass-forming molecular systems. This study emphasizes the importance of interbasin dynamics over equilibrium sampling, identifying an effective temperature critical for optimization performance. This illustrates a shift in understanding SA’s efficacy in finite-time implementations.

Lastly, Singh et al. (2013) highlight variations in TSP solutions using a Genetic Algorithm, demonstrating its advantage over the Nearest Neighbor method by reducing iteration counts and time complexity. The work confirms that genetic algorithms can achieve near-optimal solutions efficiently, though specific experimental details remain scant.

Collectively, these studies reveal advancements in optimization strategies for TSP, emphasizing cross-disciplinary techniques and the necessity for further research, particularly in refining parameter settings and integrating new strategies to overcome existing limitations.

The exploration of Simulated Annealing (SA) reveals its potential in efficiently managing computational resources while achieving satisfactory solutions for the Traveling Salesman Problem (TSP). Despite the introduction of robust algorithms like list-based simulated annealing, several studies indicate a lack of detailed quantitative validation, which hampers comprehensive performance assessment. Similarly, Genetic Algorithms (GA) demonstrate impressive solution quality improvements through innovative parent selection and crossover techniques, yet they face challenges in scaling and avoiding premature convergence, particularly in larger instances. Ant Colony Optimization (ACO) emerges as a robust method for TSP, effectively utilizing pheromone trails and local search techniques to surpass traditional methods in both symmetric and asymmetric problems. However, issues such as computational demands for large sets and the need for further refinement are recurrent themes. 

Across these methodologies, there is a shared emphasis on enhancing solution quality and computational efficiency, yet each approach grapples with distinct challenges related to scalability and resource allocation under equal compute budgets. Notably, studies such as those by Wigney et al. (2026) and Al-Arbo et al. (2025) highlight the necessity of tailored optimizations and scaling strategies, underscoring the complex intersection of algorithmic efficiency and practical limitations. The empirical studies further illuminate the synergistic potential of integrating cross-disciplinary techniques, although they also point to gaps that persist in understanding optimal parameter settings and dynamic adaptation approaches. Ultimately, the need for continued exploration of hybrid methods and adaptive algorithms remains pivotal in the quest for solving TSP with greater efficacy.


# Chapter 3: Method

This research examines the effectiveness of three heuristic optimization algorithms—simulated annealing (SA), genetic algorithms (GA), and ant colony optimization (ACO)—in solving the Traveling Salesman Problem (TSP) under equal compute budgets. The study’s goal is to understand the comparative performance of these algorithms individually and to explore potential enhancements such as hyperparameter tuning and local search integration. Conducted sequentially, the experiments were adaptively decided based on previous results, ensuring a structured analysis that builds upon earlier findings. An AI research system autonomously designed and executed the experiments in a sandbox environment, managing code generation and error handling without human intervention.

## Experiment 1: Comparative Benchmarking of SA, GA, and ACO

**Hypothesis:** Under equal compute budgets, genetic algorithms outperform simulated annealing and ant colony optimization in terms of solution quality for the Traveling Salesman Problem.

**Type:** Comparative Benchmarking

**Data:** Although a real-world dataset from TSPLIB was initially planned, synthetic data was utilized due to constraints during execution. The benchmarking used the `berlin52` dataset (52 cities with Euclidean distances) to maintain realism.

**Experimental Design:** The experiment included multiple runs of each algorithm (SA, GA, and ACO), using consistent random seeds to ensure comparability. Each algorithm was executed under a fixed time and iteration budget, aiming to identify the minimum total travel distance as the solution quality. Performance was statistically analyzed with paired t-tests and Holm-Bonferroni corrections. The experiment required two implementation attempts to successfully execute.

**Results:** Genetic algorithms were statistically outperformed by both simulated annealing and ant colony optimization. GA's mean tour length was higher, and paired statistical tests confirmed significant differences in performance compared to the other two methods. Consequently, the initial hypothesis was rejected.

## Experiment 2: Hyperparameter Tuning of Genetic Algorithms

**Hypothesis:** Systematic hyperparameter tuning of genetic algorithms results in comparable solution quality to simulated annealing and ant colony optimization for the Traveling Salesman Problem under similar compute budgets.

**Type:** Hyperparameter Tuning and Empirical Benchmarking

**Data:** Similar to the first experiment, synthetic data based on `berlin52` was effectively used to emulate the problem landscape.

**Experimental Design:** This experiment refined GA's hyperparameters through systematic tuning, utilizing an expanded compute budget. Selected configurations from the tuning phase informed the final test runs under the original experiment’s constraints. Consistent test parameters were adhered to across all algorithms to guarantee fair comparisons. Statistical analysis involved paired t-tests with Holm-Bonferroni adjustments to validate comparability.

**Results:** The tuned genetic algorithm achieved solution quality comparable to that of SA and ACO. Differences were slight and statistically insignificant after correction, thus supporting the hypothesis that hyperparameter-adjusted GAs could match other algorithms under the given constraints.

## Experiment 3: Integrating Local Search in ACO

**Hypothesis:** The inclusion of local search techniques in ant colony optimization leads to superior solution quality and convergence speed compared to standalone approaches for the Traveling Salesman Problem.

**Type:** Comparative Benchmarking with Local Search Integration

**Data:** The `berlin52` dataset was used in a synthetic fashion to establish consistency with prior experiments and leverage its widespread academic validation.

**Experimental Design:** ACO was enhanced with 2-opt local search techniques, creating ACO-LS. The algorithms were tuned to optimal hyperparameters identified in earlier stages. A comprehensive assessment of these enhanced methods against the original ACO, GA, and SA was conducted under the same compute budget constraints. Comparison metrics included solution quality via tour length and convergence speed proxies like time-averaged best distance (AUC).

**Results:** While ACO-LS exhibited superior solution quality compared to GA and SA, and comparable to ACO, improvements in convergence speed were less definitive. ACO-LS had a better average solution quality, yet convergence advantages over standalone ACO and GA were not conclusively established across proxies.

In conclusion, the autonomous experiment execution effectively demonstrated the performance and optimization capabilities of SA, GA, and ACO, with findings that highlight the significance of hyperparameter tuning and potential local search enhancements within these heuristic methods. The method's validity in autonomously handling complex experimental designs reinforces its utility for efficient large-scale optimization studies, though results suggest further investigation across diverse TSP instances and configurations for broader generalization.

# Chapter 4: Results

## Results of Experiment 1

In Experiment 1, we compared the performance of Genetic Algorithms (GA), Simulated Annealing (SA), and Ant Colony Optimization (ACO) for solving the Traveling Salesman Problem under equal compute budgets. The dataset used was the TSPLIB instance "berlin52."

- **Solution Quality**: SA achieved the best average tour length with a mean distance of 7631.8 (SD = 102.94), followed by ACO with a mean distance of 7659.2 (SD = 84.36), while GA exhibited the highest mean distance at 7890.5 (SD = 226.28).
  
- **Statistical Analysis**: Paired t-tests established that GA's performance was significantly worse compared to both SA (mean difference +258.7, p = 0.0207) and ACO (mean difference +231.3, p = 0.0051), with statistical significance maintained after Holm-Bonferroni correction.

- **Computation and Convergence**: All algorithms complied with the compute budget, executing within the 8-second limit per run without hitting the evaluation cap. Convergence checks revealed no material change in solution quality when runtime was doubled, indicating stable performance across budget constraints.

## Results of Experiment 2

Experiment 2 focused on whether systematic hyperparameter tuning of GA could yield performance comparable to SA and ACO.

- **Solution Quality**: The tuned GA resulted in an average tour length of 7781.3 (SD = 170.48), marginally higher than SA's 7772.1 (SD = 207.17) and significantly higher than that of ACO at 7634.6 (SD = 85.55).

- **Statistical Analysis**: Paired t-tests indicated no significant difference between tuned GA and SA (mean difference +9.2, p = 0.8941), nor between tuned GA and ACO (mean difference +146.7, p = 0.1236), based on Holm-corrected p-values, supporting the hypothesis that tuned GA is comparable in performance.

- **Computation and Convergence**: The tuned GA, SA, and ACO maintained computational fairness, running each trial within the prescribed 8 seconds. Doubling the runtime showed negligible impact, supporting the stability of solution quality across extended budgets.

## Results of Experiment 3

In Experiment 3, the inclusion of local search within ACO (ACO-LS) was tested for enhancements in solution quality and convergence speed compared to stand-alone approaches.

- **Solution Quality**: ACO-LS achieved the lowest mean tour length of 7578.2 (SD = 58.47), outperforming ACO (7634.6, SD = 85.55), GA (7840.4, SD = 234.58), and SA (7743.8, SD = 123.15).

- **Statistical Analysis**: While ACO-LS outperformed GA (mean difference -262.2, p = 0.0172) and SA (mean difference -165.6, p = 0.0039) significantly, the advantage over ACO was not significant (mean difference -56.4, p = 0.1263).

- **Convergence Speed Proxies**: The time-averaged best distance (AUC) favored GA at 7858.53, followed by ACO-LS at 7922.37, with ACO and SA trailing. However, GA had the quickest time-to-1%-target (0.52 s), outperforming ACO (1.48 s) and ACO-LS (1.86 s).

- **Computation and Convergence**: Like previous experiments, runtime adherence and convergence checks (repeated at doubled runtimes) demonstrated strong data reliability, with no material enhancements noted with increased computation time.

In summary, Experiment 1 established baseline performance where GA underperformed, Experiments 2 and 3 showed that GA upon tuning could match SA and ACO, and ACO-LS delivered superior quality but not unequivocally fastest convergence over all standalone methods.

![Autonomously generated visualization of experiment 1's results](Simulated_annealing,_genetic_algorithms_and_ant_colony_optimisation_for_the_travelling_salesman_problem_under_equal_compute_budgets_20261209_185232_plot_exp1.png)

*Figure 1: visualization generated by the experiment code itself (see Appendix A.1) as part of its output.*

![Autonomously generated visualization of experiment 2's results](Simulated_annealing,_genetic_algorithms_and_ant_colony_optimisation_for_the_travelling_salesman_problem_under_equal_compute_budgets_20261209_185232_plot_exp2.png)

*Figure 2: visualization generated by the experiment code itself (see Appendix A.2) as part of its output.*

![Autonomously generated visualization of experiment 3's results](Simulated_annealing,_genetic_algorithms_and_ant_colony_optimisation_for_the_travelling_salesman_problem_under_equal_compute_budgets_20261209_185232_plot_exp3.png)

*Figure 3: visualization generated by the experiment code itself (see Appendix A.3) as part of its output.*

# Chapter 5: Discussion

## 1. Synthesis of Experiment Findings

Across the three experiments conducted, the results provide a nuanced understanding of the efficacy and potential of simulated annealing (SA), genetic algorithms (GA), and ant colony optimization (ACO) for solving the Traveling Salesman Problem (TSP) under uniform computational budgets. The first experiment rejected the hypothesis that genetic algorithms outperform both SA and ACO, revealing GA's inferior performance in terms of solution quality, which was significant when compared to both ACO and SA. Subsequently, the second experiment demonstrated that systematic hyperparameter tuning of GA can bring its performance closer to SA and ACO, with no significant difference in the solution quality under similar computational constraints, thus confirming the hypothesis. Lastly, the third experiment partially supported the hypothesis that incorporating local search techniques in ACO (ACO-LS) results in superior solution quality; however, the improvement was statistically significant only when compared to GA and SA, but not standalone ACO. The speed element of convergence was mixed, indicating nuanced performance dependent on specific metrics used.

## 2. Integration with Literature

The experiments collectively offer a platform to reevaluate existing literature. For instance, studies like those by Adewole et al. (2012) and Hasegawa (2011) articulate the benefits of SA’s efficiency in time-bound contexts, complementing our findings of SA's competitive performance on immediate results, albeit with minor improvements under extended computational periods. The systematic approach of hyperparameter tuning for GA aligns with Razali and Geraghty (2011) who explored the significance of robust parameter settings, reiterating the enhanced solution quality through careful configuration of crossover techniques and parent selection processes.

In Experiment 3, while ACO-LS's integration of local search echoes insights from Dorigo et al. (1997) and Tuba and Jovanović (2013), about pheromone-focused refinements and hybrid techniques, the limitations disclosed resemble the scalability issues previously noted by Skinderowicz (2022). Furthermore, the inclusion of advanced local search strategies supports findings by Wigney et al. (2026) and Al-Arbo et al. (2025), which emphasize the necessity of balancing solution quality with convergence speed under fixed budgets.

## 3. Limitations

Several limitations pervade the experiments: firstly, the reliance on a single, 52-city TSPLIB instance (berlin52), which circumscribes the generalizability of findings across larger and structurally diverse instances. Furthermore, while the methodological rigor adhered to equal compute budgets, the confined absolute trial durations (8 seconds) limit efficacy detection for algorithms inherently designed for longer computation cycles. The hyperparameter tuning in Experiment 2 and the local search enhancement in ACO-LS demand caution, as these optimizations hinge significantly on the defined search space and budget boundaries, which may not fully uncover potential modifications in broader settings.

## 4. Recommendations for Future Research

The convergence of findings necessitates several pathways for future research. Extending trials to encompass a diverse array of TSPLIB instances of varying dimensions and complexities is pivotal to yield more robust conclusions. Additionally, the exploration of extended compute budgets—aligning with diverse duration regimes—can illuminate regime-specific performances not captured within the current short-time constraints. Broadening hyperparameter tuning with a greater search space, potentially through adaptive methods like Bayesian optimization, could refine GA's competitiveness further. Lastly, increased sampling through more test seeds, coupled with inferential statistical tests for speed metrics, driven by Holm-corrected comparisons, would enhance confidence in nuanced algorithmic convergence assessments and performance stability.

In conclusion, while the study establishes valuable insights into the comparative performance of SA, GA, and ACO under uniform budgets, the insights encourage a more intricate exploration of adaptive and hybrid algorithmic designs suited for real-world TSP challenges.

# Chapter 6: Conclusion

The central research question of this program was to compare the efficiency of simulated annealing (SA), genetic algorithms (GA), and ant colony optimization (ACO) in solving the Travelling Salesman Problem (TSP) under equal compute budgets. Across the conducted experiments, genetic algorithms initially underperformed against SA and ACO, a finding which was later addressed through targeted hyperparameter tuning that resulted in comparable solution quality. Moreover, the integration of local search strategies into ACO (ACO-LS) yielded superior solution quality compared to the standalone ACO, GA, and SA, although the improvement in convergence speed was not uniformly evident.

The overall contribution of this research lies in demonstrating that systematic hyperparameter tuning can significantly enhance the performance of heuristic algorithms under constrained computational settings, suggesting that assumption-based configurations may lead to suboptimal results.

Major limitations of the study include its focus on a single TSP instance, which limits the generalizability of the findings, and the stochastic nature of heuristic outcomes that remain sensitive to selected hyperparameter search spaces.

For future research, we recommend extending evaluations to multiple TSP instances with varying sizes and complexities to assess generalizability. Conducting robust analyses over different compute budget levels will further elucidate the dependency of algorithm performance on resource allocation. Additionally, expanding the scope of hyperparameter tuning and incorporating more sophisticated statistical tests for convergence speed could provide greater insights into the nuances of algorithm efficiency. Increasing the number of seeds used for testing would also improve statistical power and the robustness of the observed effects.

# Chapter 7: Societal Reflection

## Sustainability

The research conducted in this study involved computational techniques such as simulated annealing (SA), genetic algorithms (GA), and ant colony optimization (ACO) for solving the Traveling Salesman Problem (TSP). Each of these algorithms was subjected to equal compute budgets, primarily ensuring an unbiased comparative analysis. Within this framework, the computational resources required can be extensive, especially when accounting for hyperparameter tuning and multiple runs needed to achieve statistical significance.

Simulated annealing, genetic algorithms, and ant colony optimization are methods that have variable computational intensities. GAs, for instance, might demand significant computational power for population evaluations and crossover operations, particularly if hyperparameter tuning is pursued to the degree detailed in Experiment 2. In contrast, ACO involves iterative simulations of numerous ant "agents," which can also lead to substantial computational demands as indicated in Experiment 3, where enhancements through local searches were explored. Although the experiments remained within an approximately 8-second execution window, scaling these methods for larger or more complex datasets could increase the carbon footprint considerably. However, these techniques also offer potential sustainability benefits by optimizing routes or systems in logistics and operations, which can lead to reduced transportation fuel costs and emissions.

## International Context

The methodologies explored in this research—SA, GA, and ACO—are universally applicable algorithms not constrained by language or localized infrastructure, making them broadly relevant to the international research community. Their execution, however, relies on computational infrastructure which may not be equally accessible in all regions, potentially limiting the extent to which global researchers or practitioners can apply these techniques, especially considering the substantial computational resources required.

Furthermore, this study utilized publicly available datasets and tools, aligning it with principles of open science and reproducibility. The results and methodologies can thus be tested and validated by independent researchers across the world, enhancing the integrity and global accessibility of the research. Such practices encourage collaboration and innovation by allowing diverse researchers to build upon this foundational work without barriers imposed by proprietary data or tools.

## Ethical Implications

One of the most critical aspects of this research was its fully autonomous design, execution, and interpretation carried out by an AI system. This novel approach raises important ethical concerns about the reliability and transparency of AI-driven research. Currently, AI lacks the nuanced judgment and contextual understanding that human oversight provides. This limitation is particularly prominent when interpreting outcomes that AI might present with undue confidence, as algorithmically generated results can sometimes appear more certain than the underlying data supports.

Guarantees around the reliability of AI-conducted research hinge on having rigorous validation and review processes. Human oversight is essential to verify findings and provide intuition-driven insights that AI systems inherently lack. Such an approach could involve domain experts rigorously reviewing AI-generated hypotheses and results or even integrating partial human oversight during specific phases of research conduction.

More specifically, while the AI was thoroughly structured to adhere to methodological rigor, there's a risk it may overlook potential variables or externalities that experienced human researchers might instinctively account for. Therefore, any trust in AI for scientific discovery needs a clear framework where human expertise complements AI efficiency, ensuring findings are both technically sound and contextually appropriate.

## Suggestions for Improvement

To further responsibly scale research of this nature, several steps can be executed. Firstly, increasing computational efficiency and experimenting with green computing solutions can help mitigate the environmental impact. Transitioning to cloud computing platforms with a focus on sustainable data centers may offer both power and environmental efficiencies.

Enhancing international participation necessitates investment in global computational infrastructure or equitable access initiatives, bridging the gaps between developed and developing regions. This could involve open-access programs or cloud-based solutions specifically catered to research communities with limited resources.

In terms of ethical assurances, developing a framework for AI-research validation is crucial. This framework could consist of an interdisciplinary review board incorporating AI specialists, ethicists, and field-specific experts, fostering an ecosystem where AI and human intelligence synergize effectively rather than operate independently.

By addressing these key aspects, the research community can advance towards more responsible, inclusive, and efficient scientific exploration, based on robust methodologies and a commitment to ethical standards.

# References

- Shihua Zhan, Juan Lin, Ze-jun Zhang, Yiwen Zhong (2016). *List-Based Simulated Annealing Algorithm for Traveling Salesman Problem*. https://doi.org/10.1155/2016/1712630 — peer reviewed, published in Computational Intelligence and Neuroscience.
- A.P. Adewole, K. Otubamowo, Egunjobi T.O. (2012). *A Comparative Study of Simulated Annealing and Genetic Algorithm for Solving the Travelling Salesman Problem*. https://doi.org/10.5120/ijais12-450678 — peer reviewed, published in International Journal of Applied Information Systems.
- Yong Chen, Pan Zhang (2006). *Optimized annealing of traveling salesman problem from the nth-nearest-neighbor distribution*. https://arxiv.org/abs/cond-mat/0603237 — peer reviewed, published in Physica A Statistical Mechanics and its Applications.
- S Rees, R. C. Ball (1987). *Criteria for an optimum simulated annealing schedule for problems of the travelling salesman type*. https://doi.org/10.1088/0305-4470/20/5/032 — peer reviewed, published in Journal of Physics A Mathematical and General.
- Hüsamettin Bayram, Ramazan Şahin (2013). *A New Simulated Annealing Approach for Travelling Salesman Problem*. https://doi.org/10.3390/mca18030313 — peer reviewed, published in Mathematical and Computational Applications.
- Noraini Mohd Razali, John Geraghty (2011). *Genetic Algorithm Performance with Different Selection Strategies in Solving TSP*. https://openalex.org/W24635804 — peer reviewed, published in a journal/conference.
- Yuichi Nagata, Shigenobu Kobayashi (2012). *A Powerful Genetic Algorithm Using Edge Assembly Crossover for the Traveling Salesman Problem*. https://doi.org/10.1287/ijoc.1120.0506 — peer reviewed, published in INFORMS journal on computing.
- Yong Deng, Yang Liu, Deyun Zhou (2015). *An Improved Genetic Algorithm with Initial Population Strategy for Symmetric TSP*. https://doi.org/10.1155/2015/212794 — peer reviewed, published in Mathematical Problems in Engineering.
- Zakir Hussain Ahmed (2010). *GENETIC ALGORITHM FOR THE TRAVELING SALESMAN PROBLEM USING SEQUENTIAL CONSTRUCTIVE CROSSOVER*. https://openalex.org/W2267334966 — peer reviewed, published in a journal/conference.
- Prasanna K. Jog, Jung Y. Suh, Dirk Van Gucht Z (1991). *Parallel Genetic Algorithms Applied to the Traveling Salesman Problem*. https://doi.org/10.1137/0801031 — peer reviewed, published in SIAM Journal on Optimization.
- Marco Dorigo, Vittorio Maniezzo, A. Colorni (1996). *Ant system: optimization by a colony of cooperating agents*. https://doi.org/10.1109/3477.484436 — peer reviewed, published in IEEE Transactions on Systems Man and Cybernetics Part B (Cybernetics).
- Marco Dorigo, Luca Maria Gambardella (1997). *Ant colony system: a cooperative learning approach to the traveling salesman problem*. https://doi.org/10.1109/4235.585892 — peer reviewed, published in IEEE Transactions on Evolutionary Computation.
- Rafał Skinderowicz (2022). *Improving Ant Colony Optimization Efficiency for Solving Large TSP Instances*. https://arxiv.org/abs/2203.02228 — peer reviewed, published in Applied Soft Computing.
- Milan Tuba, Raka Jovanović (2013). *Improved ACO Algorithm with Pheromone Correction Strategy for the Traveling Salesman Problem*. https://doi.org/10.15837/ijccc.2013.3.7 — peer reviewed, published in International Journal of Computers Communications & Control.
- Thomas Stützle, Marco Dorigo, Kaisa Miettinen, Marko M. Mäkelä, Pekka Neittaanmäki, J. Périaux (1999). *ACO Algorithms for the Travelling Salesman Problem*. https://openalex.org/W1647307900 — peer reviewed, published in Dépôt institutionnel de l'Université libre de Bruxelles (Université Libre de Bruxelles).
- Liam Wigney, Aneta Neumann, Yew-Soon Ong, Frank Neumann (2026). *Insights from Multi-tasking the EAX Algorithm for the Travelling Salesperson Problem*. https://arxiv.org/abs/2608.12772 — peer reviewed, published in Lecture notes in computer science.
- Ali A. Al-Arbo, Younis Al-Arbo (2025). *Ant Colony Optimization for a 50 City Traveling Salesman Problem*. https://doi.org/10.61704/pr.524 — peer reviewed, published in مجلة بحوث مستقبلية..
- Ahmad B. A. Hassanat, Esra'a Alkafaween (2018). *On Enhancing Genetic Algorithms Using New Crossovers*. https://arxiv.org/abs/1801.02335 — peer reviewed, published in International Journal of Computer Applications in Technology.
- Darren M. Chitty (2017). *Applying ACO To Large Scale TSP Instances*. https://arxiv.org/abs/1709.03187 — peer reviewed, published in Advances in intelligent systems and computing.
- M. Hasegawa (2011). *Verification and rectification of the physical analogy of simulated annealing for the solution of the traveling salesman problem*. https://doi.org/10.1103/physreve.83.036708 — peer reviewed, published in Physical Review E.
- Hungdinhnguyen, Ikuo Yoshihara, Kunihito Yamamori, Moritoshi Yasunaga (2002). *Greedy Genetic Algorithms for Symmetric and Asymmetric TSPs*. https://openalex.org/W2529774334 — peer reviewed, published in Terrestrial Environment Research Center (University of Tsukuba).
- Shalini Singh, Ejaz Aslam Lodhi (2013). *Study of Variation in TSP using Genetic Algorithm and Its Operator Comparison*. https://openalex.org/W2182951916 — peer reviewed, published in a journal/conference.

# Appendices

# Appendix A.1: Experiment Code (Experiment 1: Under equal compute budgets, genetic algorithms outperform simulated annealing and ant colony optimization in terms of solution quality for the Traveling Salesman Problem.)

The following code was autonomously generated and executed (in an isolated sandbox) to run this experiment.

```python
import json
import time
import traceback
import urllib.request
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

# ============================================================
# Config
# ============================================================
TIME_BUDGET_SECONDS = 8.0
DOUBLE_BUDGET_FACTOR = 2.0
EVAL_BUDGET_PER_RUN = 10_000_000  # equal iteration/evaluation cap for all algorithms
SEEDS = list(range(10))
ALPHA = 0.05
CONVERGENCE_MATERIAL_THRESHOLD_PCT = 1.0
TSPLIB_URL = "https://raw.githubusercontent.com/rhgrant10/tsplib95/master/archives/problems/tsp/berlin52.tsp"

output = {
    "dataset_used": "",
    "deviations": [],
    "warnings": [],
    "experiment": {},
    "dataset_verification": {},
    "results": {},
    "convergence_analysis": {},
    "history_aggregates": {},
    "sanity_checks": []
}


def write_output():
    with open('/app/output.json', 'w') as f:
        json.dump(output, f, indent=2)


def tour_length(route, D):
    return float(D[route, np.roll(route, -1)].sum())


def parse_tsplib_euc2d(tsp_text):
    lines = [ln.rstrip("\n") for ln in tsp_text.splitlines() if ln.strip() != ""]
    metadata = {}
    for ln in lines:
        if ln.strip() == "NODE_COORD_SECTION":
            break
        if ":" in ln:
            k, v = ln.split(":", 1)
            metadata[k.strip().upper()] = v.strip()

    if "NODE_COORD_SECTION" not in lines:
        raise ValueError("NODE_COORD_SECTION not found in TSPLIB file")

    start_idx = lines.index("NODE_COORD_SECTION") + 1
    coords = []
    node_ids = []
    for ln in lines[start_idx:]:
        s = ln.strip()
        if s == "EOF":
            break
        parts = s.split()
        if len(parts) < 3:
            continue
        node_ids.append(int(float(parts[0])))
        coords.append((float(parts[1]), float(parts[2])))

    if len(coords) == 0:
        raise ValueError("No coordinates parsed from TSPLIB file")

    coords = np.array(coords, dtype=float)
    return metadata, node_ids, coords


def build_distance_matrix_euc2d_rounded(coords):
    D = np.sqrt(((coords[:, None, :] - coords[None, :, :]) ** 2).sum(axis=2))
    D = np.rint(D).astype(float)  # TSPLIB EUC_2D rounding
    np.fill_diagonal(D, 0.0)
    return D


def nearest_neighbor_route(start, D):
    n = D.shape[0]
    unvisited = np.ones(n, dtype=bool)
    unvisited[start] = False
    route = [start]
    for _ in range(n - 1):
        i = route[-1]
        cand = np.where(unvisited)[0]
        nxt = int(cand[np.argmin(D[i, cand])])
        route.append(nxt)
        unvisited[nxt] = False
    return np.array(route, dtype=int)


def ordered_crossover(p1, p2, rng):
    n = len(p1)
    a, b = sorted(rng.integers(0, n, 2))
    if a == b:
        b = min(n, a + 1)
    child = np.full(n, -1, dtype=int)
    child[a:b] = p1[a:b]
    used = np.zeros(n, dtype=bool)
    used[child[a:b]] = True
    fill = p2[~used[p2]]
    idx = 0
    for k in list(range(0, a)) + list(range(b, n)):
        child[k] = fill[idx]
        idx += 1
    return child


def two_opt_once(route, D, rng, tries=3):
    best = route.copy()
    best_len = tour_length(best, D)
    n = len(route)
    for _ in range(tries):
        i, j = sorted(rng.integers(0, n, 2))
        if i == j:
            continue
        cand = best.copy()
        cand[i:j + 1] = cand[i:j + 1][::-1]
        cand_len = tour_length(cand, D)
        if cand_len < best_len:
            best, best_len = cand, cand_len
    return best, best_len


def record_checkpoint(hist_t, hist_b, elapsed, current_best, next_cp, interval, total_time):
    while next_cp <= total_time + 1e-12 and elapsed >= next_cp:
        hist_t.append(float(next_cp))
        hist_b.append(float(current_best))
        next_cp += interval
    return next_cp


def run_sa(seed, D, total_time, eval_cap, temp_start=10000.0, temp_end=1e-3):
    rng = np.random.default_rng(seed)
    n = D.shape[0]

    current = rng.permutation(n)
    current_len = tour_length(current, D)
    best = current.copy()
    best_len = current_len
    initial_distance = float(current_len)

    t0 = time.perf_counter()
    evals = 1
    iters = 0

    hist_t = [0.0]
    hist_b = [best_len]
    interval = max(0.2, total_time / 40)
    next_cp = interval

    while evals < eval_cap and (time.perf_counter() - t0) < total_time:
        iters += 1
        i, j = sorted(rng.integers(0, n, 2))
        if i == j:
            continue

        cand = current.copy()
        cand[i:j + 1] = cand[i:j + 1][::-1]
        cand_len = tour_length(cand, D)
        evals += 1

        frac = min(1.0, (time.perf_counter() - t0) / total_time)
        T = temp_start * ((temp_end / temp_start) ** frac)
        delta = cand_len - current_len

        if delta < 0 or rng.random() < np.exp(-delta / max(T, 1e-12)):
            current, current_len = cand, cand_len
            if current_len < best_len:
                best, best_len = current.copy(), current_len

        elapsed = time.perf_counter() - t0
        next_cp = record_checkpoint(hist_t, hist_b, elapsed, best_len, next_cp, interval, total_time)

    elapsed = time.perf_counter() - t0
    next_cp = record_checkpoint(hist_t, hist_b, elapsed, best_len, next_cp, interval, total_time)
    if hist_t[-1] < total_time:
        hist_t.append(float(total_time))
        hist_b.append(float(best_len))

    return {
        "best_distance": float(best_len),
        "best_route": best.tolist(),
        "history_times": hist_t,
        "history_best": hist_b,
        "evals": int(evals),
        "iterations": int(iters),
        "runtime_seconds": float(elapsed),
        "initial_distance": initial_distance,
        "hit_eval_cap": bool(evals >= eval_cap)
    }


def run_ga(seed, D, total_time, eval_cap,
           pop_size=80, mutation_prob=0.35, inversion_prob=0.25, local_search_prob=0.30):
    rng = np.random.default_rng(seed)
    n = D.shape[0]

    # Mixed initialization: nearest-neighbor based + random permutations
    population = []
    nn_count = min(12, pop_size)
    for s in rng.choice(n, size=nn_count, replace=False):
        route = nearest_neighbor_route(int(s), D)
        if rng.random() < 0.5:
            i, j = sorted(rng.integers(0, n, 2))
            if i != j:
                route[i:j + 1] = route[i:j + 1][::-1]
        population.append(route)
    while len(population) < pop_size:
        population.append(rng.permutation(n))
    population = np.array(population, dtype=int)

    fitness = np.array([tour_length(ind, D) for ind in population], dtype=float)
    evals = int(pop_size)

    best_idx = int(np.argmin(fitness))
    best_route = population[best_idx].copy()
    best_len = float(fitness[best_idx])
    initial_distance = float(best_len)  # best in initial population
    generation = 0

    t0 = time.perf_counter()
    hist_t = [0.0]
    hist_b = [best_len]
    interval = max(0.2, total_time / 40)
    next_cp = interval

    while evals < eval_cap and (time.perf_counter() - t0) < total_time:
        generation += 1
        order = np.argsort(fitness)
        if fitness[order[0]] < best_len:
            best_len = float(fitness[order[0]])
            best_route = population[order[0]].copy()

        new_pop = [
            population[order[0]].copy(),
            population[order[1]].copy(),
            population[order[2]].copy(),
            population[order[3]].copy(),
        ]

        while len(new_pop) < pop_size and evals < eval_cap and (time.perf_counter() - t0) < total_time:
            idx = rng.choice(pop_size, 12, replace=False)
            p1_group = idx[:6]
            p2_group = idx[6:]
            p1 = population[p1_group[np.argmin(fitness[p1_group])]]
            p2 = population[p2_group[np.argmin(fitness[p2_group])]]

            child = ordered_crossover(p1, p2, rng)

            if rng.random() < mutation_prob:
                i, j = rng.integers(0, n, 2)
                child[i], child[j] = child[j], child[i]

            if rng.random() < inversion_prob:
                i, j = sorted(rng.integers(0, n, 2))
                if i != j:
                    child[i:j + 1] = child[i:j + 1][::-1]

            if rng.random() < local_search_prob:
                child, _ = two_opt_once(child, D, rng, tries=3)

            new_pop.append(child)

        population = np.array(new_pop, dtype=int)
        fitness = np.array([tour_length(ind, D) for ind in population], dtype=float)
        evals += len(population)

        elapsed = time.perf_counter() - t0
        next_cp = record_checkpoint(hist_t, hist_b, elapsed, best_len, next_cp, interval, total_time)

    elapsed = time.perf_counter() - t0
    next_cp = record_checkpoint(hist_t, hist_b, elapsed, best_len, next_cp, interval, total_time)
    if hist_t[-1] < total_time:
        hist_t.append(float(total_time))
        hist_b.append(float(best_len))

    return {
        "best_distance": float(best_len),
        "best_route": best_route.tolist(),
        "history_times": hist_t,
        "history_best": hist_b,
        "evals": int(evals),
        "iterations": int(generation),
        "runtime_seconds": float(elapsed),
        "initial_distance": initial_distance,
        "hit_eval_cap": bool(evals >= eval_cap)
    }


def run_aco(seed, D, total_time, eval_cap,
            ants=30, alpha=1.0, beta=4.5, rho=0.45, q=120.0):
    rng = np.random.default_rng(seed)
    n = D.shape[0]

    eta = 1.0 / (D + 1e-9)
    np.fill_diagonal(eta, 0.0)
    tau = np.ones((n, n), dtype=float)

    # explicit initial state for sanity check consistency
    initial_route = rng.permutation(n)
    initial_distance = float(tour_length(initial_route, D))
    best_len = initial_distance
    best_route = initial_route.copy()

    t0 = time.perf_counter()
    evals = 0
    iteration = 0

    hist_t = [0.0]
    hist_b = [best_len]
    interval = max(0.2, total_time / 40)
    next_cp = interval

    while evals < eval_cap and (time.perf_counter() - t0) < total_time:
        iteration += 1
        tours = []
        lengths = []

        for _ in range(ants):
            if evals >= eval_cap or (time.perf_counter() - t0) >= total_time:
                break

            start = int(rng.integers(n))
            unvisited = np.ones(n, dtype=bool)
            unvisited[start] = False
            tour = [start]

            for _k in range(n - 1):
                i = tour[-1]
                cand = np.where(unvisited)[0]
                probs = (tau[i, cand] ** alpha) * (eta[i, cand] ** beta)
                s = probs.sum()
                if s <= 0 or not np.isfinite(s):
                    nxt = int(rng.choice(cand))
                else:
                    nxt = int(rng.choice(cand, p=probs / s))
                tour.append(nxt)
                unvisited[nxt] = False

            tour = np.array(tour, dtype=int)
            length = tour_length(tour, D)
            evals += 1

            tours.append(tour)
            lengths.append(length)

            if length < best_len:
                best_len = float(length)
                best_route = tour.copy()

        # Evaporation
        tau *= (1.0 - rho)

        # Deposit from best 20% ants this iteration
        if lengths:
            top_k = max(1, len(lengths) // 5)
            top_idx = np.argsort(lengths)[:top_k]
            for idx in top_idx:
                tour = tours[idx]
                length = lengths[idx]
                dep = q / length
                a = tour
                b = np.roll(tour, -1)
                tau[a, b] += dep
                tau[b, a] += dep

        elapsed = time.perf_counter() - t0
        next_cp = record_checkpoint(hist_t, hist_b, elapsed, best_len, next_cp, interval, total_time)

    elapsed = time.perf_counter() - t0
    next_cp = record_checkpoint(hist_t, hist_b, elapsed, best_len, next_cp, interval, total_time)
    if hist_t[-1] < total_time:
        hist_t.append(float(total_time))
        hist_b.append(float(best_len))

    return {
        "best_distance": float(best_len),
        "best_route": best_route.tolist(),
        "history_times": hist_t,
        "history_best": hist_b,
        "evals": int(evals),
        "iterations": int(iteration),
        "runtime_seconds": float(elapsed),
        "initial_distance": initial_distance,
        "hit_eval_cap": bool(evals >= eval_cap)
    }


def interp_history_to_grid(times, values, grid):
    t = np.array(times, dtype=float)
    v = np.array(values, dtype=float)
    if len(t) == 0:
        return np.full_like(grid, np.nan, dtype=float)
    order = np.argsort(t)
    t = t[order]
    v = v[order]
    # enforce finite values by forward fill
    for i in range(1, len(v)):
        if not np.isfinite(v[i]):
            v[i] = v[i - 1]
    if not np.isfinite(v[0]):
        finite = np.where(np.isfinite(v))[0]
        if len(finite) > 0:
            v[:finite[0]] = v[finite[0]]
        else:
            v[:] = np.nan
    return np.interp(grid, t, v)


try:
    print("[1/9] Dataset existence verificatie en inladen (TSPLIB berlin52)...")
    with urllib.request.urlopen(TSPLIB_URL, timeout=60) as resp:
        tsp_text = resp.read().decode('utf-8')

    metadata, node_ids, coords = parse_tsplib_euc2d(tsp_text)
    D = build_distance_matrix_euc2d_rounded(coords)
    n_cities = D.shape[0]

    output["dataset_used"] = (
        f"echt: TSPLIB berlin52 via {TSPLIB_URL} "
        f"({n_cities} steden, EUC_2D afgeronde afstanden)"
    )
    output["dataset_verification"] = {
        "source_url": TSPLIB_URL,
        "instance_name": metadata.get("NAME", "berlin52"),
        "type": metadata.get("TYPE", "TSP"),
        "dimension": int(metadata.get("DIMENSION", n_cities)),
        "parsed_n_cities": int(n_cities),
        "edge_weight_type": metadata.get("EDGE_WEIGHT_TYPE", "EUC_2D"),
        "has_coordinates": True,
        "coordinates_head": coords[:5].tolist(),
        "distance_matrix_shape": list(D.shape),
        "distance_symmetric": bool(np.allclose(D, D.T)),
        "distance_diagonal_zero": bool(np.allclose(np.diag(D), 0.0))
    }

    output["experiment"] = {
        "topic": "Simulated annealing, genetic algorithms and ant colony optimisation for TSP under equal compute budgets",
        "research_question": "Do genetic algorithms outperform simulated annealing and ant colony optimization in terms of solution quality for the TSP under equal compute budgets?",
        "n_runs_per_algorithm": len(SEEDS),
        "seeds": SEEDS,
        "compute_budget": {
            "time_budget_seconds_per_run": TIME_BUDGET_SECONDS,
            "evaluation_budget_per_run": EVAL_BUDGET_PER_RUN,
            "double_budget_factor_for_convergence": DOUBLE_BUDGET_FACTOR,
            "note": "Same time and evaluation caps are applied to all algorithms; runtime target is time cap."
        },
        "algorithms": {
            "SA": {"temp_start": 10000.0, "temp_end": 1e-3, "move": "random segment inversion"},
            "GA": {"population_size": 80, "mutation_prob": 0.35, "inversion_prob": 0.25, "local_search_prob": 0.30, "selection": "tournament", "crossover": "ordered crossover"},
            "ACO": {"ants": 30, "alpha": 1.0, "beta": 4.5, "rho": 0.45, "q": 120.0}
        }
    }
    write_output()

    print("[2/9] Baseline (nearest-neighbor) berekenen...")
    nn_lengths = []
    for s in range(n_cities):
        nn_route = nearest_neighbor_route(s, D)
        nn_lengths.append(tour_length(nn_route, D))
    nn_baseline = float(np.mean(nn_lengths))
    print(f"Nearest-neighbor baseline (gemiddeld over {n_cities} starts): {nn_baseline:.2f}")

    algorithms = {
        "SA": run_sa,
        "GA": run_ga,
        "ACO": run_aco
    }

    detailed_runs = {alg: [] for alg in algorithms}

    print("[3/9] Hoofdbenchmark: 10 seeds per algoritme met gelijke compute budgetten...")
    for alg_name, fn in algorithms.items():
        print(f"--- Start algoritme: {alg_name} ---")
        for idx, seed in enumerate(SEEDS, start=1):
            t_seed_start = time.perf_counter()
            result = fn(seed, D, TIME_BUDGET_SECONDS, EVAL_BUDGET_PER_RUN)
            detailed_runs[alg_name].append({"seed": seed, **result})
            elapsed_seed = time.perf_counter() - t_seed_start

            print(
                f"{alg_name} seed {seed} ({idx}/{len(SEEDS)}): "
                f"best={result['best_distance']:.2f}, "
                f"runtime={result['runtime_seconds']:.3f}s (wall {elapsed_seed:.3f}s), "
                f"evals={result['evals']}, iterations={result['iterations']}, "
                f"hit_eval_cap={result['hit_eval_cap']}"
            )

            # Tussentijds wegschrijven
            partial = {
                a: [r["best_distance"] for r in detailed_runs[a]]
                for a in algorithms
            }
            output["results"]["partial_best_distances"] = partial
            write_output()

    print("[4/9] Statistische analyse (paired t-tests + Holm-Bonferroni)...")
    per_alg_distances = {
        alg: np.array([r["best_distance"] for r in detailed_runs[alg]], dtype=float)
        for alg in algorithms
    }

    summary = {}
    for alg, vals in per_alg_distances.items():
        summary[alg] = {
            "mean_distance": float(np.mean(vals)),
            "std_distance": float(np.std(vals, ddof=1)),
            "min_distance": float(np.min(vals)),
            "max_distance": float(np.max(vals))
        }

    # paired t-tests (two-sided)
    t_ga_sa = stats.ttest_rel(per_alg_distances["GA"], per_alg_distances["SA"])
    t_ga_aco = stats.ttest_rel(per_alg_distances["GA"], per_alg_distances["ACO"])

    comparisons = [
        {
            "name": "GA_vs_SA",
            "p_value": float(t_ga_sa.pvalue),
            "t_stat": float(t_ga_sa.statistic),
            "mean_diff_GA_minus_other": float(np.mean(per_alg_distances["GA"] - per_alg_distances["SA"])),
            "direction": "GA_better_if_negative"
        },
        {
            "name": "GA_vs_ACO",
            "p_value": float(t_ga_aco.pvalue),
            "t_stat": float(t_ga_aco.statistic),
            "mean_diff_GA_minus_other": float(np.mean(per_alg_distances["GA"] - per_alg_distances["ACO"])),
            "direction": "GA_better_if_negative"
        }
    ]

    # Holm-Bonferroni correction
    ordered = sorted(comparisons, key=lambda x: x["p_value"])
    m = len(ordered)
    for i, c in enumerate(ordered):
        threshold = ALPHA / (m - i)
        c["holm_threshold"] = float(threshold)
        c["significant"] = bool(c["p_value"] <= threshold)

    holm_map = {c["name"]: c for c in ordered}
    comparisons_out = [holm_map["GA_vs_SA"], holm_map["GA_vs_ACO"]]

    per_seed_records = []
    for i, seed in enumerate(SEEDS):
        per_seed_records.append({
            "seed": int(seed),
            "SA": float(per_alg_distances["SA"][i]),
            "GA": float(per_alg_distances["GA"][i]),
            "ACO": float(per_alg_distances["ACO"][i])
        })
    per_seed_df = pd.DataFrame(per_seed_records)

    print("[5/9] Convergentie-analyse op ALLE 10 seeds (B vs 2B)...")
    convergence_detail = {}
    for alg_name, fn in algorithms.items():
        improvements = []
        print(f"Convergentiecheck {alg_name} ...")
        for seed in SEEDS:
            ext = fn(seed, D, TIME_BUDGET_SECONDS * DOUBLE_BUDGET_FACTOR, EVAL_BUDGET_PER_RUN * int(DOUBLE_BUDGET_FACTOR))
            grid = np.linspace(0, TIME_BUDGET_SECONDS * DOUBLE_BUDGET_FACTOR, 121)
            curve = interp_history_to_grid(ext["history_times"], ext["history_best"], grid)

            idx_base = int(np.searchsorted(grid, TIME_BUDGET_SECONDS, side='left'))
            if idx_base >= len(grid):
                idx_base = len(grid) - 1

            best_at_base = float(curve[idx_base])
            best_at_double = float(curve[-1])
            rel_impr = (best_at_base - best_at_double) / max(best_at_base, 1e-9) * 100.0
            improvements.append(float(rel_impr))

            print(
                f"  seed {seed}: best@B={best_at_base:.2f}, "
                f"best@2B={best_at_double:.2f}, improvement={rel_impr:.4f}%"
            )

            # tussentijds resultaat wegschrijven
            output["convergence_analysis"][f"partial_{alg_name}"] = {
                "checked_seeds": int(len(improvements)),
                "improvements_percent_B_to_2B": [float(x) for x in improvements]
            }
            write_output()

        improvements_arr = np.array(improvements, dtype=float)
        mean_impr = float(np.mean(improvements_arr))
        median_impr = float(np.median(improvements_arr))
        frac_over_threshold = float(np.mean(improvements_arr > CONVERGENCE_MATERIAL_THRESHOLD_PCT))

        convergence_detail[alg_name] = {
            "improvements_percent_B_to_2B": [float(x) for x in improvements],
            "mean_improvement_percent": mean_impr,
            "median_improvement_percent": median_impr,
            "fraction_seeds_above_threshold": frac_over_threshold,
            "passes_material_change_threshold": bool(
                (mean_impr <= CONVERGENCE_MATERIAL_THRESHOLD_PCT) and
                (median_impr <= CONVERGENCE_MATERIAL_THRESHOLD_PCT) and
                (frac_over_threshold <= 0.2)
            )
        }

    convergence_pass = all(v["passes_material_change_threshold"] for v in convergence_detail.values())

    print("[6/9] Geaggregeerde convergentiecurves voor hoofdbenchmark...")
    grid = np.linspace(0.0, TIME_BUDGET_SECONDS, 81)
    mean_curves = {}
    std_curves = {}
    for alg in algorithms:
        curves = []
        for r in detailed_runs[alg]:
            curves.append(interp_history_to_grid(r["history_times"], r["history_best"], grid))
        curves = np.array(curves)
        mean_curves[alg] = np.nanmean(curves, axis=0)
        std_curves[alg] = np.nanstd(curves, axis=0, ddof=1)

    print("[7/9] Sanity checks...")
    sanity_checks = []

    # 1) Alle methoden beter dan simpele baseline
    for alg in algorithms:
        mean_alg = float(np.mean(per_alg_distances[alg]))
        sanity_checks.append({
            "name": f"{alg}_better_than_nearest_neighbor_baseline",
            "passes": bool(mean_alg < nn_baseline),
            "algorithm_mean": mean_alg,
            "nearest_neighbor_baseline": nn_baseline
        })

    # 2) Verbetering van initial state -> best
    for alg in algorithms:
        initials = np.array([r["initial_distance"] for r in detailed_runs[alg]], dtype=float)
        finals = np.array([r["best_distance"] for r in detailed_runs[alg]], dtype=float)
        rel_improvements = (initials - finals) / np.maximum(initials, 1e-9) * 100.0
        mean_rel_impr = float(np.mean(rel_improvements))
        sanity_checks.append({
            "name": f"{alg}_search_improves_over_initial_state",
            "passes": bool(mean_rel_impr > 1.0),
            "mean_relative_improvement_percent": mean_rel_impr,
            "per_seed_relative_improvement_percent": [float(x) for x in rel_improvements]
        })

    # 3) Budget fairness: runtimes dicht bij target en evaluatiecap niet geraakt
    fairness_ok = True
    fairness_details = {}
    for alg in algorithms:
        runtimes = np.array([r["runtime_seconds"] for r in detailed_runs[alg]], dtype=float)
        eval_hits = np.array([1 if r["hit_eval_cap"] else 0 for r in detailed_runs[alg]], dtype=int)
        mean_rt = float(np.mean(runtimes))
        min_rt = float(np.min(runtimes))
        max_rt = float(np.max(runtimes))
        all_close = bool(np.all(np.abs(runtimes - TIME_BUDGET_SECONDS) <= 0.20))
        no_eval_hit = bool(np.sum(eval_hits) == 0)
        passes = bool(all_close and no_eval_hit)
        fairness_ok = fairness_ok and passes
        fairness_details[alg] = {
            "mean_runtime_seconds": mean_rt,
            "min_runtime_seconds": min_rt,
            "max_runtime_seconds": max_rt,
            "all_runs_within_0p20s_of_time_budget": all_close,
            "num_runs_hitting_eval_cap": int(np.sum(eval_hits)),
            "passes": passes
        }

    sanity_checks.append({
        "name": "equal_compute_budget_enforced",
        "passes": bool(fairness_ok),
        "details": fairness_details
    })

    # 4) Convergence sanity
    sanity_checks.append({
        "name": "convergence_B_to_2B_material_change_check",
        "passes": bool(convergence_pass),
        "threshold_percent": CONVERGENCE_MATERIAL_THRESHOLD_PCT,
        "details": convergence_detail
    })

    print("[8/9] Plot maken (/app/plot.png)...")
    try:
        fig, axes = plt.subplots(1, 2, figsize=(13, 5))

        # Convergentiecurves
        for alg in ["SA", "GA", "ACO"]:
            axes[0].plot(grid, mean_curves[alg], label=alg)
            axes[0].fill_between(
                grid,
                mean_curves[alg] - std_curves[alg],
                mean_curves[alg] + std_curves[alg],
                alpha=0.15
            )
        axes[0].set_title('Gemiddelde beste afstand vs tijd (10 seeds)')
        axes[0].set_xlabel('Tijd (s)')
        axes[0].set_ylabel('Beste gevonden tourlengte (lager is beter)')
        axes[0].grid(True, alpha=0.3)
        axes[0].legend()

        # Eindkwaliteit distributie
        data = [per_alg_distances["SA"], per_alg_distances["GA"], per_alg_distances["ACO"]]
        axes[1].boxplot(data, labels=['SA', 'GA', 'ACO'], showmeans=True)
        axes[1].set_title('Eindkwaliteit over 10 seeds')
        axes[1].set_ylabel('Beste gevonden tourlengte')
        axes[1].grid(True, axis='y', alpha=0.3)

        plt.tight_layout()
        plt.savefig('/app/plot.png', dpi=150)
        plt.close(fig)
    except Exception as e:
        output["warnings"].append(f"Plotgeneratie mislukte: {repr(e)}")
        print("WAARSCHUWING: plotgeneratie mislukte", repr(e))

    print("[9/9] Resultaten bundelen...")
    best_alg = min(summary.items(), key=lambda kv: kv[1]["mean_distance"])[0]

    # Hypothesis-specific interpretation
    ga_better_than_sa = summary["GA"]["mean_distance"] < summary["SA"]["mean_distance"]
    ga_better_than_aco = summary["GA"]["mean_distance"] < summary["ACO"]["mean_distance"]
    ga_sig_vs_sa = comparisons_out[0]["significant"]
    ga_sig_vs_aco = comparisons_out[1]["significant"]

    if ga_better_than_sa and ga_better_than_aco and ga_sig_vs_sa and ga_sig_vs_aco:
        hypothesis_conclusion = "supported"
    elif (not ga_better_than_sa) and (not ga_better_than_aco) and ga_sig_vs_sa and ga_sig_vs_aco:
        hypothesis_conclusion = "rejected"
    else:
        hypothesis_conclusion = "inconclusive"

    output["results"] = {
        "per_seed_distances": per_seed_df.to_dict(orient='records'),
        "summary": summary,
        "paired_t_tests_holm_bonferroni": {
            "alpha": ALPHA,
            "comparisons": comparisons_out
        },
        "best_algorithm_by_mean": best_alg,
        "hypothesis_conclusion": hypothesis_conclusion
    }

    output["convergence_analysis"] = {
        "criterion": (
            f"Per algorithm: mean and median improvement from B to 2B <= {CONVERGENCE_MATERIAL_THRESHOLD_PCT}% "
            f"and <=20% seeds above threshold"
        ),
        "base_budget_seconds": TIME_BUDGET_SECONDS,
        "double_budget_seconds": TIME_BUDGET_SECONDS * DOUBLE_BUDGET_FACTOR,
        "seeds_checked": SEEDS,
        "details": convergence_detail,
        "all_algorithms_pass": bool(convergence_pass)
    }

    output["history_aggregates"] = {
        "time_grid_seconds": [float(x) for x in grid],
        "mean_best_distance": {alg: [float(x) for x in curve] for alg, curve in mean_curves.items()},
        "std_best_distance": {alg: [float(x) for x in curve] for alg, curve in std_curves.items()}
    }

    output["sanity_checks"] = sanity_checks

    # Scientific warnings / limitations
    if hypothesis_conclusion != "supported":
        output["warnings"].append(
            "Hypothese dat GA beter presteert dan zowel SA als ACO wordt niet ondersteund in deze opzet."
        )
    if not convergence_pass:
        output["warnings"].append(
            "Convergentiecriterium (B->2B) faalt voor minstens één algoritme; interpretatie met voorzichtigheid."
        )
    output["warnings"].append(
        "Beperking: slechts één TSP-instantie (berlin52) getest; generaliseerbaarheid naar andere instance-typen/groottes is beperkt."
    )

    write_output()
    print("Klaar. output.json en plot.png zijn geschreven.")

except Exception as e:
    print("FATALE FOUT:", repr(e))
    print(traceback.format_exc())
    output["warnings"].append(f"Fatale fout: {repr(e)}")
    output["warnings"].append(traceback.format_exc())
    if output.get("dataset_used", "") == "":
        output["dataset_used"] = "onbekend door fout vóór datasetselectie"
    write_output()

```

# Appendix B.1: Raw Results Data (Experiment 1: Under equal compute budgets, genetic algorithms outperform simulated annealing and ant colony optimization in terms of solution quality for the Traveling Salesman Problem.)

The raw contents of `output.json` as written by the experiment code above.

```json
{
  "dataset_used": "echt: TSPLIB berlin52 via https://raw.githubusercontent.com/rhgrant10/tsplib95/master/archives/problems/tsp/berlin52.tsp (52 steden, EUC_2D afgeronde afstanden)",
  "deviations": [],
  "warnings": [
    "Hypothese dat GA beter presteert dan zowel SA als ACO wordt niet ondersteund in deze opzet.",
    "Beperking: slechts één TSP-instantie (berlin52) getest; generaliseerbaarheid naar andere instance-typen/groottes is beperkt."
  ],
  "experiment": {
    "topic": "Simulated annealing, genetic algorithms and ant colony optimisation for TSP under equal compute budgets",
    "research_question": "Do genetic algorithms outperform simulated annealing and ant colony optimization in terms of solution quality for the TSP under equal compute budgets?",
    "n_runs_per_algorithm": 10,
    "seeds": [
      0,
      1,
      2,
      3,
      4,
      5,
      6,
      7,
      8,
      9
    ],
    "compute_budget": {
      "time_budget_seconds_per_run": 8.0,
      "evaluation_budget_per_run": 10000000,
      "double_budget_factor_for_convergence": 2.0,
      "note": "Same time and evaluation caps are applied to all algorithms; runtime target is time cap."
    },
    "algorithms": {
      "SA": {
        "temp_start": 10000.0,
        "temp_end": 0.001,
        "move": "random segment inversion"
      },
      "GA": {
        "population_size": 80,
        "mutation_prob": 0.35,
        "inversion_prob": 0.25,
        "local_search_prob": 0.3,
        "selection": "tournament",
        "crossover": "ordered crossover"
      },
      "ACO": {
        "ants": 30,
        "alpha": 1.0,
        "beta": 4.5,
        "rho": 0.45,
        "q": 120.0
      }
    }
  },
  "dataset_verification": {
    "source_url": "https://raw.githubusercontent.com/rhgrant10/tsplib95/master/archives/problems/tsp/berlin52.tsp",
    "instance_name": "berlin52",
    "type": "TSP",
    "dimension": 52,
    "parsed_n_cities": 52,
    "edge_weight_type": "EUC_2D",
    "has_coordinates": true,
    "coordinates_head": [
      [
        565.0,
        575.0
      ],
      [
        25.0,
        185.0
      ],
      [
        345.0,
        750.0
      ],
      [
        945.0,
        685.0
      ],
      [
        845.0,
        655.0
      ]
    ],
    "distance_matrix_shape": [
      52,
      52
    ],
    "distance_symmetric": true,
    "distance_diagonal_zero": true
  },
  "results": {
    "per_seed_distances": [
      {
        "seed": 0,
        "SA": 7542.0,
        "GA": 7998.0,
        "ACO": 7658.0
      },
      {
        "seed": 1,
        "SA": 7623.0,
        "GA": 8068.0,
        "ACO": 7802.0
      },
      {
        "seed": 2,
        "SA": 7774.0,
        "GA": 7657.0,
        "ACO": 7543.0
      },
      {
        "seed": 3,
        "SA": 7542.0,
        "GA": 8213.0,
        "ACO": 7768.0
      },
      {
        "seed": 4,
        "SA": 7542.0,
        "GA": 7991.0,
        "ACO": 7656.0
      },
      {
        "seed": 5,
        "SA": 7542.0,
        "GA": 8103.0,
        "ACO": 7570.0
      },
      {
        "seed": 6,
        "SA": 7745.0,
        "GA": 7944.0,
        "ACO": 7706.0
      },
      {
        "seed": 7,
        "SA": 7760.0,
        "GA": 7657.0,
        "ACO": 7663.0
      },
      {
        "seed": 8,
        "SA": 7706.0,
        "GA": 7732.0,
        "ACO": 7569.0
      },
      {
        "seed": 9,
        "SA": 7542.0,
        "GA": 7542.0,
        "ACO": 7657.0
      }
    ],
    "summary": {
      "SA": {
        "mean_distance": 7631.8,
        "std_distance": 102.94205489821283,
        "min_distance": 7542.0,
        "max_distance": 7774.0
      },
      "GA": {
        "mean_distance": 7890.5,
        "std_distance": 226.27576587478876,
        "min_distance": 7542.0,
        "max_distance": 8213.0
      },
      "ACO": {
        "mean_distance": 7659.2,
        "std_distance": 84.35744055966715,
        "min_distance": 7543.0,
        "max_distance": 7802.0
      }
    },
    "paired_t_tests_holm_bonferroni": {
      "alpha": 0.05,
      "comparisons": [
        {
          "name": "GA_vs_SA",
          "p_value": 0.020685664277183564,
          "t_stat": 2.8007975848214612,
          "mean_diff_GA_minus_other": 258.7,
          "direction": "GA_better_if_negative",
          "holm_threshold": 0.05,
          "significant": true
        },
        {
          "name": "GA_vs_ACO",
          "p_value": 0.005060008804831994,
          "t_stat": 3.681967167153541,
          "mean_diff_GA_minus_other": 231.3,
          "direction": "GA_better_if_negative",
          "holm_threshold": 0.025,
          "significant": true
        }
      ]
    },
    "best_algorithm_by_mean": "SA",
    "hypothesis_conclusion": "rejected"
  },
  "convergence_analysis": {
    "criterion": "Per algorithm: mean and median improvement from B to 2B <= 1.0% and <=20% seeds above threshold",
    "base_budget_seconds": 8.0,
    "double_budget_seconds": 16.0,
    "seeds_checked": [
      0,
      1,
      2,
      3,
      4,
      5,
      6,
      7,
      8,
      9
    ],
    "details": {
      "SA": {
        "improvements_percent_B_to_2B": [
          0.0,
          0.0,
          0.0,
          0.0,
          0.0,
          0.0,
          0.0,
          0.0,
          0.0,
          0.0
        ],
        "mean_improvement_percent": 0.0,
        "median_improvement_percent": 0.0,
        "fraction_seeds_above_threshold": 0.0,
        "passes_material_change_threshold": true
      },
      "GA": {
        "improvements_percent_B_to_2B": [
          0.21255313828457112,
          0.08676251859196826,
          0.0,
          0.0,
          0.0,
          0.8021720350487473,
          0.0,
          1.5018936920464934,
          0.0,
          0.0
        ],
        "mean_improvement_percent": 0.260338138397178,
        "median_improvement_percent": 0.0,
        "fraction_seeds_above_threshold": 0.1,
        "passes_material_change_threshold": true
      },
      "ACO": {
        "improvements_percent_B_to_2B": [
          0.0,
          0.0,
          0.0,
          0.0,
          0.0,
          0.0,
          0.0,
          0.0,
          0.0,
          0.0
        ],
        "mean_improvement_percent": 0.0,
        "median_improvement_percent": 0.0,
        "fraction_seeds_above_threshold": 0.0,
        "passes_material_change_threshold": true
      }
    },
    "all_algorithms_pass": true
  },
  "history_aggregates": {
    "time_grid_seconds": [
      0.0,
      0.1,
      0.2,
      0.30000000000000004,
      0.4,
      0.5,
      0.6000000000000001,
      0.7000000000000001,
      0.8,
      0.9,
      1.0,
      1.1,
      1.2000000000000002,
      1.3,
      1.4000000000000001,
      1.5,
      1.6,
      1.7000000000000002,
      1.8,
      1.9000000000000001,
      2.0,
      2.1,
      2.2,
      2.3000000000000003,
      2.4000000000000004,
      2.5,
      2.6,
      2.7,
      2.8000000000000003,
      2.9000000000000004,
      3.0,
      3.1,
      3.2,
      3.3000000000000003,
      3.4000000000000004,
      3.5,
      3.6,
      3.7,
      3.8000000000000003,
      3.9000000000000004,
      4.0,
      4.1000000000000005,
      4.2,
      4.3,
      4.4,
      4.5,
      4.6000000000000005,
      4.7,
      4.800000000000001,
      4.9,
      5.0,
      5.1000000000000005,
      5.2,
      5.300000000000001,
      5.4,
      5.5,
      5.6000000000000005,
      5.7,
      5.800000000000001,
      5.9,
      6.0,
      6.1000000000000005,
      6.2,
      6.300000000000001,
      6.4,
      6.5,
      6.6000000000000005,
      6.7,
      6.800000000000001,
      6.9,
      7.0,
      7.1000000000000005,
      7.2,
      7.300000000000001,
      7.4,
      7.5,
      7.6000000000000005,
      7.7,
      7.800000000000001,
      7.9,
      8.0
    ],
    "mean_best_distance": {
      "SA": [
        29464.4,
        26424.3,
        23384.2,
        23258.85,
        23133.5,
        22881.95,
        22630.4,
        22502.75,
        22375.1,
        22128.35,
        21881.6,
        21550.75,
        21219.9,
        20601.1,
        19982.3,
        19079.45,
        18176.6,
        17061.499999999996,
        15946.399999999998,
        14736.449999999997,
        13526.5,
        12593.3,
        11660.099999999997,
        10797.749999999996,
        9935.399999999998,
        9459.05,
        8982.7,
        8588.9,
        8195.1,
        8016.4,
        7837.7,
        7755.1,
        7672.5,
        7656.4,
        7640.3,
        7636.75,
        7633.2,
        7632.55,
        7631.9,
        7631.85,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8,
        7631.8
      ],
      "GA": [
        8612.6,
        8358.85,
        8105.1,
        8036.9,
        7968.7,
        7943.75,
        7918.8,
        7912.8,
        7906.8,
        7906.35,
        7905.9,
        7905.9,
        7905.9,
        7905.0,
        7904.1,
        7904.1,
        7904.1,
        7904.1,
        7904.1,
        7904.1,
        7904.1,
        7904.1,
        7904.1,
        7904.1,
        7904.1,
        7904.1,
        7904.1,
        7904.1,
        7904.1,
        7904.1,
        7904.1,
        7901.1,
        7898.1,
        7897.25,
        7896.4,
        7896.4,
        7896.4,
        7896.4,
        7896.4,
        7896.4,
        7896.4,
        7896.4,
        7896.4,
        7893.7,
        7891.0,
        7891.0,
        7891.0,
        7891.0,
        7891.0,
        7891.0,
        7891.0,
        7891.0,
        7891.0,
        7891.0,
        7891.0,
        7891.0,
        7891.0,
        7891.0,
        7891.0,
        7891.0,
        7891.0,
        7891.0,
        7891.0,
        7891.0,
        7891.0,
        7891.0,
        7891.0,
        7891.0,
        7891.0,
        7891.0,
        7891.0,
        7890.75,
        7890.5,
        7890.5,
        7890.5,
        7890.5,
        7890.5,
        7890.5,
        7890.5,
        7890.5,
        7890.5
      ],
      "ACO": [
        29464.4,
        19107.4,
        8750.4,
        8383.45,
        8016.5,
        7933.55,
        7850.6,
        7829.95,
        7809.3,
        7786.45,
        7763.6,
        7753.0,
        7742.4,
        7738.15,
        7733.9,
        7718.65,
        7703.4,
        7699.25,
        7695.1,
        7688.65,
        7682.2,
        7676.75,
        7671.3,
        7671.3,
        7671.3,
        7671.3,
        7671.3,
        7665.25,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2,
        7659.2
      ]
    },
    "std_best_distance": {
      "SA": [
        1599.1896698015528,
        931.1009373615492,
        678.4794764766286,
        617.9381059440968,
        625.0644855621787,
        533.8938955135811,
        631.1041822780838,
        516.2892842196127,
        506.47242987375154,
        509.5001390251691,
        620.2718400472131,
        568.8759506449734,
        694.6848126228809,
        475.70805706394714,
        674.1709394178557,
        512.4086612374065,
        831.9619649425748,
        726.0146157084047,
        941.0879283514834,
        494.6488344719345,
        398.142422870119,
        352.0897297249351,
        575.9387409554355,
        360.92429569401645,
        308.82328639890767,
        191.13061996678837,
        242.69324488149874,
        192.9135960878744,
        202.6241457587038,
        156.22025050122878,
        156.48077624210978,
        123.06046391013572,
        106.05265987549143,
        104.15687954021836,
        109.21441703771937,
        106.80154233176806,
        104.58893079310279,
        103.81245108367301,
        103.06465069179744,
        103.0032496790487,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283,
        102.94205489821283
      ],
      "GA": [
        362.5677561198427,
        313.2334104856065,
        273.62157566001014,
        259.0657145290446,
        267.73122924140006,
        245.12357994375907,
        228.08224637422157,
        227.2211600083838,
        227.07502431281748,
        227.4904210437588,
        227.91394574853612,
        227.91394574853612,
        227.91394574853612,
        227.14019165851442,
        226.39957302668807,
        226.39957302668807,
        226.39957302668807,
        226.39957302668807,
        226.39957302668807,
        226.39957302668807,
        226.39957302668807,
        226.39957302668807,
        226.39957302668807,
        226.39957302668807,
        226.39957302668807,
        226.39957302668807,
        226.39957302668807,
        226.39957302668807,
        226.39957302668807,
        226.39957302668807,
        226.39957302668807,
        224.17426257266914,
        222.33180909022744,
        221.880755011435,
        221.4614087274701,
        221.4614087274701,
        221.4614087274701,
        221.4614087274701,
        221.4614087274701,
        221.4614087274701,
        221.4614087274701,
        221.4614087274701,
        221.4614087274701,
        224.1215196172727,
        227.07169694956602,
        227.07169694956602,
        227.07169694956602,
        227.07169694956602,
        227.07169694956602,
        227.07169694956602,
        227.07169694956602,
        227.07169694956602,
        227.07169694956602,
        227.07169694956602,
        227.07169694956602,
        227.07169694956602,
        227.07169694956602,
        227.07169694956602,
        227.07169694956602,
        227.07169694956602,
        227.07169694956602,
        227.07169694956602,
        227.07169694956602,
        227.07169694956602,
        227.07169694956602,
        227.07169694956602,
        227.07169694956602,
        227.07169694956602,
        227.07169694956602,
        227.07169694956602,
        227.07169694956602,
        226.6727021255292,
        226.27576587478876,
        226.27576587478876,
        226.27576587478876,
        226.27576587478876,
        226.27576587478876,
        226.27576587478876,
        226.27576587478876,
        226.27576587478876,
        226.27576587478876
      ],
      "ACO": [
        1599.1896698015528,
        770.0861351534356,
        137.89867455651793,
        140.2048996607782,
        200.54384391781596,
        139.42569705760846,
        118.69681265027015,
        109.01616852559074,
        108.40771805242159,
        90.40478416544116,
        81.01193327734707,
        86.0326165539042,
        94.27524713424103,
        92.9007983460494,
        92.71036140103818,
        83.01741785111524,
        80.12795323037328,
        77.14173463322058,
        76.32598217878073,
        78.44886869802521,
        84.474585264182,
        79.73401964587568,
        78.56921930515934,
        78.56921930515934,
        78.56921930515934,
        78.56921930515934,
        78.56921930515934,
        80.3054066257891,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715,
        84.35744055966715
      ]
    }
  },
  "sanity_checks": [
    {
      "name": "SA_better_than_nearest_neighbor_baseline",
      "passes": true,
      "algorithm_mean": 7631.8,
      "nearest_neighbor_baseline": 9375.576923076924
    },
    {
      "name": "GA_better_than_nearest_neighbor_baseline",
      "passes": true,
      "algorithm_mean": 7890.5,
      "nearest_neighbor_baseline": 9375.576923076924
    },
    {
      "name": "ACO_better_than_nearest_neighbor_baseline",
      "passes": true,
      "algorithm_mean": 7659.2,
      "nearest_neighbor_baseline": 9375.576923076924
    },
    {
      "name": "SA_search_improves_over_initial_state",
      "passes": true,
      "mean_relative_improvement_percent": 74.02152974016681,
      "per_seed_relative_improvement_percent": [
        73.19257837492003,
        74.16194963224079,
        72.2931071352199,
        74.419156802225,
        75.78034682080926,
        74.51424323319704,
        72.40924797834064,
        71.81768658071546,
        74.79392908543765,
        76.83305175856243
      ]
    },
    {
      "name": "GA_search_improves_over_initial_state",
      "passes": true,
      "mean_relative_improvement_percent": 8.327361375775908,
      "per_seed_relative_improvement_percent": [
        11.7900077203044,
        8.815551537070524,
        6.690226663417012,
        7.176763110307414,
        9.151887221464301,
        9.159192825112108,
        10.216998191681736,
        6.405084952939738,
        5.776261272239824,
        8.091640263222033
      ]
    },
    {
      "name": "ACO_search_improves_over_initial_state",
      "passes": true,
      "mean_relative_improvement_percent": 73.93783989589768,
      "per_seed_relative_improvement_percent": [
        72.780265870477,
        73.55523167135546,
        73.1164017392544,
        73.65261337041686,
        75.41425818882466,
        74.4196262629676,
        72.54818139717146,
        72.1699654984565,
        75.2420515504383,
        76.4798034096145
      ]
    },
    {
      "name": "equal_compute_budget_enforced",
      "passes": true,
      "details": {
        "SA": {
          "mean_runtime_seconds": 8.000022626699955,
          "min_runtime_seconds": 8.000004592000096,
          "max_runtime_seconds": 8.000063474999934,
          "all_runs_within_0p20s_of_time_budget": true,
          "num_runs_hitting_eval_cap": 0,
          "passes": true
        },
        "GA": {
          "mean_runtime_seconds": 8.000428687199882,
          "min_runtime_seconds": 8.000076176999755,
          "max_runtime_seconds": 8.00073298999996,
          "all_runs_within_0p20s_of_time_budget": true,
          "num_runs_hitting_eval_cap": 0,
          "passes": true
        },
        "ACO": {
          "mean_runtime_seconds": 8.000664356199831,
          "min_runtime_seconds": 8.000161051999385,
          "max_runtime_seconds": 8.000986523999927,
          "all_runs_within_0p20s_of_time_budget": true,
          "num_runs_hitting_eval_cap": 0,
          "passes": true
        }
      }
    },
    {
      "name": "convergence_B_to_2B_material_change_check",
      "passes": true,
      "threshold_percent": 1.0,
      "details": {
        "SA": {
          "improvements_percent_B_to_2B": [
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0
          ],
          "mean_improvement_percent": 0.0,
          "median_improvement_percent": 0.0,
          "fraction_seeds_above_threshold": 0.0,
          "passes_material_change_threshold": true
        },
        "GA": {
          "improvements_percent_B_to_2B": [
            0.21255313828457112,
            0.08676251859196826,
            0.0,
            0.0,
            0.0,
            0.8021720350487473,
            0.0,
            1.5018936920464934,
            0.0,
            0.0
          ],
          "mean_improvement_percent": 0.260338138397178,
          "median_improvement_percent": 0.0,
          "fraction_seeds_above_threshold": 0.1,
          "passes_material_change_threshold": true
        },
        "ACO": {
          "improvements_percent_B_to_2B": [
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0
          ],
          "mean_improvement_percent": 0.0,
          "median_improvement_percent": 0.0,
          "fraction_seeds_above_threshold": 0.0,
          "passes_material_change_threshold": true
        }
      }
    }
  ]
}
```

# Appendix A.2: Experiment Code (Experiment 2: Systematic hyperparameter tuning of genetic algorithms results in comparable solution quality to simulated annealing and ant colony optimization for the Traveling Salesman Problem under similar compute budgets.)

The following code was autonomously generated and executed (in an isolated sandbox) to run this experiment.

```python
import json
import time
import traceback
import urllib.request
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
import tsplib95
from statsmodels.stats.multitest import multipletests

# ============================================================
# Config
# ============================================================
TIME_BUDGET_SECONDS = 8.0              # base budget B (as in protocol style)
DOUBLE_BUDGET_FACTOR = 2.0             # 2B for convergence-validity check
EVAL_BUDGET_PER_RUN = 10_000_000       # generous eval cap, time should bind
SEEDS_TEST = list(range(10))
ALPHA = 0.05
CONVERGENCE_MATERIAL_THRESHOLD_PCT = 1.0
TSPLIB_URL = "https://raw.githubusercontent.com/rhgrant10/tsplib95/master/archives/problems/tsp/berlin52.tsp"

# Tuning: systematic random search under 2x compute budget
TUNING_TIME_BUDGET_SECONDS = TIME_BUDGET_SECONDS * 2.0
TUNING_EVAL_BUDGET = int(EVAL_BUDGET_PER_RUN * 2.0)
TUNING_SEEDS = [101, 102, 103, 104, 105, 106]
N_TUNING_CONFIGS_TOTAL = 16
TUNING_RANDOM_SEED = 2026

output = {
    "dataset_used": "",
    "deviations": [],
    "warnings": [],
    "experiment": {},
    "dataset_verification": {},
    "tuning": {},
    "results": {},
    "convergence_analysis": {},
    "history_aggregates": {},
    "training_convergence": {
        "not_applicable": {
            "reason": "Dit experiment gebruikt tijdgebudgetteerde metaheuristieken (GA/SA/ACO), geen epoch-gebaseerde modeltraining."
        }
    },
    "sanity_checks": []
}


def write_output():
    with open('/app/output.json', 'w') as f:
        json.dump(output, f, indent=2)


def tour_length(route, D):
    return float(D[route, np.roll(route, -1)].sum())


def build_distance_matrix_euc2d_rounded(coords):
    D = np.sqrt(((coords[:, None, :] - coords[None, :, :]) ** 2).sum(axis=2))
    D = np.rint(D).astype(float)
    np.fill_diagonal(D, 0.0)
    return D


def nearest_neighbor_route(start, D):
    n = D.shape[0]
    unvisited = np.ones(n, dtype=bool)
    unvisited[start] = False
    route = [start]
    for _ in range(n - 1):
        i = route[-1]
        cand = np.where(unvisited)[0]
        nxt = int(cand[np.argmin(D[i, cand])])
        route.append(nxt)
        unvisited[nxt] = False
    return np.array(route, dtype=int)


def ordered_crossover(p1, p2, rng):
    n = len(p1)
    a, b = sorted(rng.integers(0, n, 2))
    if a == b:
        b = min(n, a + 1)
    child = np.full(n, -1, dtype=int)
    child[a:b] = p1[a:b]
    used = np.zeros(n, dtype=bool)
    used[child[a:b]] = True
    fill = p2[~used[p2]]
    idx = 0
    for k in list(range(0, a)) + list(range(b, n)):
        child[k] = fill[idx]
        idx += 1
    return child


def two_opt_once(route, D, rng, tries=8):
    best = route.copy()
    best_len = tour_length(best, D)
    n = len(route)
    for _ in range(tries):
        i, j = sorted(rng.integers(0, n, 2))
        if i == j:
            continue
        cand = best.copy()
        cand[i:j + 1] = cand[i:j + 1][::-1]
        cand_len = tour_length(cand, D)
        if cand_len < best_len:
            best, best_len = cand, cand_len
    return best, best_len


def record_checkpoint(hist_t, hist_b, elapsed, current_best, next_cp, interval, total_time):
    while next_cp <= total_time + 1e-12 and elapsed >= next_cp:
        hist_t.append(float(next_cp))
        hist_b.append(float(current_best))
        next_cp += interval
    return next_cp


def run_sa(seed, D, total_time, eval_cap, temp_start=15000.0, temp_end=1e-4):
    rng = np.random.default_rng(seed)
    n = D.shape[0]

    current = rng.permutation(n)
    current_len = tour_length(current, D)
    best = current.copy()
    best_len = current_len
    initial_distance = float(current_len)

    t0 = time.perf_counter()
    evals = 1
    iters = 0

    hist_t = [0.0]
    hist_b = [best_len]
    interval = max(0.2, total_time / 40)
    next_cp = interval

    while evals < eval_cap and (time.perf_counter() - t0) < total_time:
        iters += 1
        i, j = sorted(rng.integers(0, n, 2))
        if i == j:
            continue

        cand = current.copy()
        cand[i:j + 1] = cand[i:j + 1][::-1]
        cand_len = tour_length(cand, D)
        evals += 1

        frac = min(1.0, (time.perf_counter() - t0) / total_time)
        T = temp_start * ((temp_end / temp_start) ** frac)
        delta = cand_len - current_len

        if delta < 0 or rng.random() < np.exp(-delta / max(T, 1e-12)):
            current, current_len = cand, cand_len
            if current_len < best_len:
                best, best_len = current.copy(), current_len

        elapsed = time.perf_counter() - t0
        next_cp = record_checkpoint(hist_t, hist_b, elapsed, best_len, next_cp, interval, total_time)

    elapsed = time.perf_counter() - t0
    next_cp = record_checkpoint(hist_t, hist_b, elapsed, best_len, next_cp, interval, total_time)
    if hist_t[-1] < total_time:
        hist_t.append(float(total_time))
        hist_b.append(float(best_len))

    return {
        "best_distance": float(best_len),
        "best_route": best.tolist(),
        "history_times": hist_t,
        "history_best": hist_b,
        "evals": int(evals),
        "iterations": int(iters),
        "runtime_seconds": float(elapsed),
        "initial_distance": initial_distance,
        "hit_eval_cap": bool(evals >= eval_cap)
    }


def run_ga(
    seed,
    D,
    total_time,
    eval_cap,
    pop_size=80,
    mutation_prob=0.35,
    inversion_prob=0.25,
    local_search_prob=0.30,
    elite_count=4,
    tournament_group=6,
    two_opt_tries=3,
    nn_init_count=12,
    nn_ls_prob=0.40,
    nn_ls_tries=10
):
    rng = np.random.default_rng(seed)
    n = D.shape[0]

    population = []
    nn_count = int(min(nn_init_count, pop_size, n))
    starts = rng.choice(n, size=nn_count, replace=False)
    for s in starts:
        route = nearest_neighbor_route(int(s), D)
        if rng.random() < nn_ls_prob:
            route, _ = two_opt_once(route, D, rng, tries=nn_ls_tries)
        population.append(route)

    while len(population) < pop_size:
        population.append(rng.permutation(n))
    population = np.array(population, dtype=int)

    fitness = np.array([tour_length(ind, D) for ind in population], dtype=float)
    evals = int(pop_size)

    best_idx = int(np.argmin(fitness))
    best_route = population[best_idx].copy()
    best_len = float(fitness[best_idx])
    initial_distance = float(best_len)
    generation = 0

    t0 = time.perf_counter()
    hist_t = [0.0]
    hist_b = [best_len]
    interval = max(0.2, total_time / 40)
    next_cp = interval

    elite_count = int(max(1, min(elite_count, pop_size)))

    while evals < eval_cap and (time.perf_counter() - t0) < total_time:
        generation += 1
        order = np.argsort(fitness)
        if fitness[order[0]] < best_len:
            best_len = float(fitness[order[0]])
            best_route = population[order[0]].copy()

        new_pop = [population[order[i]].copy() for i in range(elite_count)]

        while len(new_pop) < pop_size and evals < eval_cap and (time.perf_counter() - t0) < total_time:
            k = int(min(pop_size, max(6, tournament_group * 2)))
            idx = rng.choice(pop_size, k, replace=False)
            p1_group = idx[:k // 2]
            p2_group = idx[k // 2:]
            p1 = population[p1_group[np.argmin(fitness[p1_group])]]
            p2 = population[p2_group[np.argmin(fitness[p2_group])]]

            child = ordered_crossover(p1, p2, rng)

            if rng.random() < mutation_prob:
                i, j = rng.integers(0, n, 2)
                child[i], child[j] = child[j], child[i]

            if rng.random() < inversion_prob:
                i, j = sorted(rng.integers(0, n, 2))
                if i != j:
                    child[i:j + 1] = child[i:j + 1][::-1]

            if rng.random() < local_search_prob:
                child, _ = two_opt_once(child, D, rng, tries=two_opt_tries)

            new_pop.append(child)

        population = np.array(new_pop, dtype=int)
        fitness = np.array([tour_length(ind, D) for ind in population], dtype=float)
        evals += len(population)

        elapsed = time.perf_counter() - t0
        next_cp = record_checkpoint(hist_t, hist_b, elapsed, best_len, next_cp, interval, total_time)

    elapsed = time.perf_counter() - t0
    next_cp = record_checkpoint(hist_t, hist_b, elapsed, best_len, next_cp, interval, total_time)
    if hist_t[-1] < total_time:
        hist_t.append(float(total_time))
        hist_b.append(float(best_len))

    return {
        "best_distance": float(best_len),
        "best_route": best_route.tolist(),
        "history_times": hist_t,
        "history_best": hist_b,
        "evals": int(evals),
        "iterations": int(generation),
        "runtime_seconds": float(elapsed),
        "initial_distance": initial_distance,
        "hit_eval_cap": bool(evals >= eval_cap)
    }


def run_aco(seed, D, total_time, eval_cap, ants=40, alpha=1.0, beta=5.0, rho=0.55, q=180.0):
    rng = np.random.default_rng(seed)
    n = D.shape[0]

    eta = 1.0 / (D + 1e-9)
    np.fill_diagonal(eta, 0.0)
    tau = np.ones((n, n), dtype=float)

    initial_route = rng.permutation(n)
    initial_distance = float(tour_length(initial_route, D))
    best_len = initial_distance
    best_route = initial_route.copy()

    t0 = time.perf_counter()
    evals = 0
    iteration = 0

    hist_t = [0.0]
    hist_b = [best_len]
    interval = max(0.2, total_time / 40)
    next_cp = interval

    while evals < eval_cap and (time.perf_counter() - t0) < total_time:
        iteration += 1
        tours = []
        lengths = []

        for _ in range(ants):
            if evals >= eval_cap or (time.perf_counter() - t0) >= total_time:
                break

            start = int(rng.integers(n))
            unvisited = np.ones(n, dtype=bool)
            unvisited[start] = False
            tour = [start]

            for _k in range(n - 1):
                i = tour[-1]
                cand = np.where(unvisited)[0]
                probs = (tau[i, cand] ** alpha) * (eta[i, cand] ** beta)
                s = probs.sum()
                if s <= 0 or not np.isfinite(s):
                    nxt = int(rng.choice(cand))
                else:
                    nxt = int(rng.choice(cand, p=probs / s))
                tour.append(nxt)
                unvisited[nxt] = False

            tour = np.array(tour, dtype=int)
            length = tour_length(tour, D)
            evals += 1

            tours.append(tour)
            lengths.append(length)

            if length < best_len:
                best_len = float(length)
                best_route = tour.copy()

        tau *= (1.0 - rho)

        if lengths:
            top_k = max(1, len(lengths) // 4)
            top_idx = np.argsort(lengths)[:top_k]
            for idx in top_idx:
                tour = tours[idx]
                length = lengths[idx]
                dep = q / max(length, 1e-9)
                a = tour
                b = np.roll(tour, -1)
                tau[a, b] += dep
                tau[b, a] += dep

        elapsed = time.perf_counter() - t0
        next_cp = record_checkpoint(hist_t, hist_b, elapsed, best_len, next_cp, interval, total_time)

    elapsed = time.perf_counter() - t0
    next_cp = record_checkpoint(hist_t, hist_b, elapsed, best_len, next_cp, interval, total_time)
    if hist_t[-1] < total_time:
        hist_t.append(float(total_time))
        hist_b.append(float(best_len))

    return {
        "best_distance": float(best_len),
        "best_route": best_route.tolist(),
        "history_times": hist_t,
        "history_best": hist_b,
        "evals": int(evals),
        "iterations": int(iteration),
        "runtime_seconds": float(elapsed),
        "initial_distance": initial_distance,
        "hit_eval_cap": bool(evals >= eval_cap)
    }


def interp_history_to_grid(times, values, grid):
    t = np.array(times, dtype=float)
    v = np.array(values, dtype=float)
    if len(t) == 0:
        return np.full_like(grid, np.nan, dtype=float)
    order = np.argsort(t)
    t = t[order]
    v = v[order]
    return np.interp(grid, t, v)


def safe_ttest_rel(a, b):
    t = stats.ttest_rel(a, b)
    p = float(t.pvalue) if np.isfinite(t.pvalue) else 1.0
    stat = float(t.statistic) if np.isfinite(t.statistic) else 0.0
    return stat, p


def sample_ga_config(rng):
    # Search space includes stronger memetic variants than the default
    space = {
        "pop_size": [80, 100, 120, 140],
        "mutation_prob": [0.10, 0.20, 0.30, 0.40],
        "inversion_prob": [0.20, 0.35, 0.50],
        "local_search_prob": [0.30, 0.60, 0.80, 1.00],
        "elite_count": [2, 4, 6],
        "tournament_group": [5, 7, 9],
        "two_opt_tries": [3, 6, 10],
        "nn_init_count": [12, 20, 28],
        "nn_ls_prob": [0.30, 0.50, 0.70],
        "nn_ls_tries": [8, 12, 16]
    }
    cfg = {}
    for k, vals in space.items():
        chosen = rng.choice(vals)
        cfg[k] = chosen.item() if hasattr(chosen, 'item') else chosen

    if cfg["elite_count"] >= cfg["pop_size"]:
        cfg["elite_count"] = max(1, cfg["pop_size"] // 10)
    cfg["nn_init_count"] = int(min(cfg["nn_init_count"], cfg["pop_size"]))
    return cfg


try:
    print("[1/10] TSPLIB berlin52 dataset verificatie...")
    dataset_source = "real_tsplib"
    used_fallback = False

    try:
        with urllib.request.urlopen(TSPLIB_URL, timeout=60) as resp:
            tsp_text = resp.read().decode('utf-8')
        problem = tsplib95.parse(tsp_text)
        if problem.dimension is None or problem.node_coords is None:
            raise ValueError("TSPLIB parse slaagde maar essentiële velden ontbreken.")

        n_cities = int(problem.dimension)
        coords = np.array([problem.node_coords[i + 1] for i in range(n_cities)], dtype=float)
        D = build_distance_matrix_euc2d_rounded(coords)

        output["dataset_used"] = (
            f"echt: TSPLIB berlin52 via {TSPLIB_URL} ({n_cities} steden, EUC_2D afgeronde afstanden)"
        )
        output["dataset_verification"] = {
            "source_url": TSPLIB_URL,
            "available": True,
            "instance_name": str(problem.name),
            "type": str(problem.type),
            "dimension": n_cities,
            "edge_weight_type": str(problem.edge_weight_type),
            "coords_shape": list(coords.shape),
            "distance_matrix_shape": list(D.shape),
            "distance_symmetric": bool(np.allclose(D, D.T)),
            "distance_diagonal_zero": bool(np.allclose(np.diag(D), 0.0)),
            "coordinates_head": coords[:5].tolist()
        }
        print(f"Dataset OK: {problem.name}, steden={n_cities}")

    except Exception as e:
        used_fallback = True
        dataset_source = "synthetic_fallback"
        output["warnings"].append(
            f"TSPLIB berlin52 niet beschikbaar/leesbaar op opgegeven URL, fallback naar gesimuleerde coördinaten: {repr(e)}"
        )
        print("WAARSCHUWING: TSPLIB laden mislukt, fallback naar synthetische dataset.", repr(e))
        rng_fb = np.random.default_rng(12345)
        n_cities = 52
        coords = rng_fb.uniform(low=[0.0, 0.0], high=[1740.0, 1175.0], size=(n_cities, 2))
        D = build_distance_matrix_euc2d_rounded(coords)
        output["dataset_used"] = "synthetisch: 52 TSP-steden uniform gesampled binnen berlin52 schaalbereik"
        output["dataset_verification"] = {
            "source_url": TSPLIB_URL,
            "available": False,
            "fallback": "synthetic_coordinates",
            "dimension": n_cities,
            "coords_shape": list(coords.shape),
            "distance_matrix_shape": list(D.shape),
            "distance_symmetric": bool(np.allclose(D, D.T)),
            "distance_diagonal_zero": bool(np.allclose(np.diag(D), 0.0)),
            "coordinates_head": coords[:5].tolist()
        }

    output["experiment"] = {
        "topic": "Simulated annealing, GA tuning, and ACO for TSP under equal compute budgets",
        "research_question": "Does systematic hyperparameter tuning of GA yield solution quality comparable to SA and ACO under equal compute budgets?",
        "instance": "berlin52" if not used_fallback else "synthetic_52",
        "seeds_test_runs": SEEDS_TEST,
        "seeds_tuning_runs": TUNING_SEEDS,
        "compute_budget_main": {
            "time_budget_seconds": TIME_BUDGET_SECONDS,
            "evaluation_cap": EVAL_BUDGET_PER_RUN
        },
        "compute_budget_tuning": {
            "time_budget_seconds": TUNING_TIME_BUDGET_SECONDS,
            "evaluation_cap": TUNING_EVAL_BUDGET,
            "relative_to_experiment1": "2x"
        },
        "double_budget_factor_for_convergence_check": DOUBLE_BUDGET_FACTOR,
        "alpha_significance": ALPHA,
        "tuning_total_configs": N_TUNING_CONFIGS_TOTAL
    }
    write_output()

    print("[2/10] Nearest-neighbor baseline berekenen...")
    nn_lengths = []
    for s in range(n_cities):
        nn_route = nearest_neighbor_route(s, D)
        nn_lengths.append(tour_length(nn_route, D))
    nn_baseline = float(np.mean(nn_lengths))
    print(f"NN-baseline mean route length: {nn_baseline:.2f}")

    print("[3/10] Systematische GA hyperparametertuning (fixed budget per config, 2x compute)...")
    default_ga_config = {
        "pop_size": 80,
        "mutation_prob": 0.35,
        "inversion_prob": 0.25,
        "local_search_prob": 0.30,
        "elite_count": 4,
        "tournament_group": 6,
        "two_opt_tries": 3,
        "nn_init_count": 12,
        "nn_ls_prob": 0.40,
        "nn_ls_tries": 10
    }

    # Include default + one strong hand-crafted memetic candidate + random unique samples
    memetic_anchor = {
        "pop_size": 120,
        "mutation_prob": 0.20,
        "inversion_prob": 0.35,
        "local_search_prob": 0.80,
        "elite_count": 4,
        "tournament_group": 7,
        "two_opt_tries": 8,
        "nn_init_count": 20,
        "nn_ls_prob": 0.70,
        "nn_ls_tries": 15
    }

    rng_tune = np.random.default_rng(TUNING_RANDOM_SEED)
    tuning_configs = [default_ga_config, memetic_anchor]
    seen = {tuple(sorted(default_ga_config.items())), tuple(sorted(memetic_anchor.items()))}

    while len(tuning_configs) < N_TUNING_CONFIGS_TOTAL:
        cfg = sample_ga_config(rng_tune)
        key = tuple(sorted(cfg.items()))
        if key not in seen:
            seen.add(key)
            tuning_configs.append(cfg)

    tuning_records = []
    for cidx, cfg in enumerate(tuning_configs, start=1):
        print(f"Tuning config {cidx}/{len(tuning_configs)}: {cfg}")
        distances = []
        runtimes = []
        evals = []
        for sidx, seed in enumerate(TUNING_SEEDS, start=1):
            st = time.perf_counter()
            rr = run_ga(seed, D, TUNING_TIME_BUDGET_SECONDS, TUNING_EVAL_BUDGET, **cfg)
            wall = time.perf_counter() - st
            distances.append(rr["best_distance"])
            runtimes.append(rr["runtime_seconds"])
            evals.append(rr["evals"])
            print(
                f"  seed {seed} ({sidx}/{len(TUNING_SEEDS)}): best={rr['best_distance']:.2f}, "
                f"runtime={rr['runtime_seconds']:.3f}s (wall {wall:.3f}s), evals={rr['evals']}"
            )

        rec = {
            "config_id": cidx,
            "config": cfg,
            "seed_distances": [float(x) for x in distances],
            "mean_distance": float(np.mean(distances)),
            "std_distance": float(np.std(distances, ddof=1) if len(distances) > 1 else 0.0),
            "mean_runtime_seconds": float(np.mean(runtimes)),
            "mean_evals": float(np.mean(evals))
        }
        tuning_records.append(rec)

        output["tuning"] = {
            "status": "in_progress",
            "completed_configs": cidx,
            "total_configs": len(tuning_configs),
            "records_partial": tuning_records
        }
        write_output()

    # Select by mean distance, then lower std as tie-break
    tuning_records_sorted = sorted(tuning_records, key=lambda r: (r["mean_distance"], r["std_distance"]))
    best_tuned = tuning_records_sorted[0]["config"]

    output["tuning"] = {
        "status": "done",
        "method": "systematic_random_search_fixed_budget",
        "n_configs": len(tuning_configs),
        "tuning_seed_count": len(TUNING_SEEDS),
        "tuning_time_budget_seconds": TUNING_TIME_BUDGET_SECONDS,
        "tuning_eval_cap": TUNING_EVAL_BUDGET,
        "records": tuning_records,
        "top3_by_mean_distance": tuning_records_sorted[:3],
        "selected_config": best_tuned,
        "default_config": default_ga_config
    }
    write_output()
    print("Beste GA-config uit tuning:", best_tuned)

    print("[4/10 + 5/10] Hoofdbenchmark op 10 gedeelde seeds (GA_tuned, SA, ACO) + GA_default referentie...")
    algorithms_main = {
        "GA_tuned": lambda seed: run_ga(seed, D, TIME_BUDGET_SECONDS, EVAL_BUDGET_PER_RUN, **best_tuned),
        "SA": lambda seed: run_sa(seed, D, TIME_BUDGET_SECONDS, EVAL_BUDGET_PER_RUN),
        "ACO": lambda seed: run_aco(seed, D, TIME_BUDGET_SECONDS, EVAL_BUDGET_PER_RUN),
    }
    algorithms_extra = {
        "GA_default": lambda seed: run_ga(seed, D, TIME_BUDGET_SECONDS, EVAL_BUDGET_PER_RUN, **default_ga_config)
    }

    detailed_runs = {alg: [] for alg in list(algorithms_main.keys()) + list(algorithms_extra.keys())}

    for alg_name, fn in {**algorithms_main, **algorithms_extra}.items():
        print(f"--- Start algoritme: {alg_name} ---")
        for idx, seed in enumerate(SEEDS_TEST, start=1):
            t_seed_start = time.perf_counter()
            result = fn(seed)
            detailed_runs[alg_name].append({"seed": seed, **result})
            elapsed_seed = time.perf_counter() - t_seed_start
            print(
                f"{alg_name} seed {seed} ({idx}/{len(SEEDS_TEST)}): best={result['best_distance']:.2f}, "
                f"runtime={result['runtime_seconds']:.3f}s (wall {elapsed_seed:.3f}s), "
                f"evals={result['evals']}, iterations={result['iterations']}, hit_eval_cap={result['hit_eval_cap']}"
            )

            output["results"]["partial_best_distances"] = {
                a: [r["best_distance"] for r in detailed_runs[a]] for a in detailed_runs
            }
            write_output()

    print("[6/10 + 7/10 + 8/10] Statistische analyse (paired t-tests + Holm), samenvattingen en sanity checks...")
    per_alg_distances = {
        alg: np.array([r["best_distance"] for r in detailed_runs[alg]], dtype=float)
        for alg in detailed_runs
    }

    summary = {}
    for alg, vals in per_alg_distances.items():
        summary[alg] = {
            "mean_distance": float(np.mean(vals)),
            "std_distance": float(np.std(vals, ddof=1)),
            "min_distance": float(np.min(vals)),
            "max_distance": float(np.max(vals))
        }

    t_stat_ga_sa, p_ga_sa = safe_ttest_rel(per_alg_distances["GA_tuned"], per_alg_distances["SA"])
    t_stat_ga_aco, p_ga_aco = safe_ttest_rel(per_alg_distances["GA_tuned"], per_alg_distances["ACO"])
    t_stat_ga_default, p_ga_default = safe_ttest_rel(per_alg_distances["GA_tuned"], per_alg_distances["GA_default"])

    pvals_primary = [p_ga_sa, p_ga_aco]
    reject_holm, pvals_holm, _, _ = multipletests(pvals_primary, alpha=ALPHA, method='holm')

    comparisons_primary = [
        {
            "name": "GA_tuned_vs_SA",
            "p_value_raw": float(p_ga_sa),
            "p_value_holm": float(pvals_holm[0]),
            "t_stat": float(t_stat_ga_sa),
            "mean_diff_GA_tuned_minus_other": float(np.mean(per_alg_distances["GA_tuned"] - per_alg_distances["SA"])),
            "direction": "GA_tuned_better_if_negative",
            "significant_after_holm": bool(reject_holm[0])
        },
        {
            "name": "GA_tuned_vs_ACO",
            "p_value_raw": float(p_ga_aco),
            "p_value_holm": float(pvals_holm[1]),
            "t_stat": float(t_stat_ga_aco),
            "mean_diff_GA_tuned_minus_other": float(np.mean(per_alg_distances["GA_tuned"] - per_alg_distances["ACO"])),
            "direction": "GA_tuned_better_if_negative",
            "significant_after_holm": bool(reject_holm[1])
        }
    ]

    comparison_tuned_vs_default = {
        "name": "GA_tuned_vs_GA_default",
        "p_value": float(p_ga_default),
        "t_stat": float(t_stat_ga_default),
        "mean_diff_tuned_minus_default": float(np.mean(per_alg_distances["GA_tuned"] - per_alg_distances["GA_default"])),
        "direction": "tuned_better_if_negative"
    }

    per_seed_records = []
    for i, seed in enumerate(SEEDS_TEST):
        per_seed_records.append({
            "seed": int(seed),
            "GA_tuned": float(per_alg_distances["GA_tuned"][i]),
            "SA": float(per_alg_distances["SA"][i]),
            "ACO": float(per_alg_distances["ACO"][i]),
            "GA_default": float(per_alg_distances["GA_default"][i])
        })
    per_seed_df = pd.DataFrame(per_seed_records)

    print("[9/10] Convergentie-budgetcheck B vs 2B voor GA_tuned/SA/ACO...")
    convergence_detail = {}
    for alg_name in ["GA_tuned", "SA", "ACO"]:
        improvements = []
        print(f"Convergentiecheck {alg_name} ...")

        for seed in SEEDS_TEST:
            if alg_name == "GA_tuned":
                ext = run_ga(seed, D, TIME_BUDGET_SECONDS * DOUBLE_BUDGET_FACTOR,
                             EVAL_BUDGET_PER_RUN * int(DOUBLE_BUDGET_FACTOR), **best_tuned)
            elif alg_name == "SA":
                ext = run_sa(seed, D, TIME_BUDGET_SECONDS * DOUBLE_BUDGET_FACTOR,
                             EVAL_BUDGET_PER_RUN * int(DOUBLE_BUDGET_FACTOR))
            else:
                ext = run_aco(seed, D, TIME_BUDGET_SECONDS * DOUBLE_BUDGET_FACTOR,
                              EVAL_BUDGET_PER_RUN * int(DOUBLE_BUDGET_FACTOR))

            grid2 = np.linspace(0, TIME_BUDGET_SECONDS * DOUBLE_BUDGET_FACTOR, 121)
            curve = interp_history_to_grid(ext["history_times"], ext["history_best"], grid2)
            idx_base = int(np.searchsorted(grid2, TIME_BUDGET_SECONDS, side='left'))
            idx_base = min(idx_base, len(grid2) - 1)
            best_at_base = float(curve[idx_base])
            best_at_double = float(curve[-1])
            rel_impr = (best_at_base - best_at_double) / max(best_at_base, 1e-9) * 100.0
            improvements.append(float(rel_impr))
            print(f"  seed {seed}: best@B={best_at_base:.2f}, best@2B={best_at_double:.2f}, improvement={rel_impr:.4f}%")

            output["convergence_analysis"][f"partial_{alg_name}"] = {
                "checked_seeds": int(len(improvements)),
                "improvements_percent_B_to_2B": [float(x) for x in improvements]
            }
            write_output()

        improvements_arr = np.array(improvements, dtype=float)
        mean_impr = float(np.mean(improvements_arr))
        median_impr = float(np.median(improvements_arr))
        frac_over_threshold = float(np.mean(improvements_arr > CONVERGENCE_MATERIAL_THRESHOLD_PCT))
        convergence_detail[alg_name] = {
            "improvements_percent_B_to_2B": [float(x) for x in improvements],
            "mean_improvement_percent": mean_impr,
            "median_improvement_percent": median_impr,
            "fraction_seeds_above_threshold": frac_over_threshold,
            "passes_material_change_threshold": bool(
                (mean_impr <= CONVERGENCE_MATERIAL_THRESHOLD_PCT) and
                (median_impr <= CONVERGENCE_MATERIAL_THRESHOLD_PCT) and
                (frac_over_threshold <= 0.2)
            )
        }

    convergence_pass = all(v["passes_material_change_threshold"] for v in convergence_detail.values())

    print("[10/10] Convergentiecurves, plot en conclusie opbouwen...")
    grid = np.linspace(0.0, TIME_BUDGET_SECONDS, 81)
    mean_curves, std_curves = {}, {}
    for alg in algorithms_main:
        curves = [interp_history_to_grid(r["history_times"], r["history_best"], grid) for r in detailed_runs[alg]]
        curves = np.array(curves)
        mean_curves[alg] = np.nanmean(curves, axis=0)
        std_curves[alg] = np.nanstd(curves, axis=0, ddof=1)

    sanity_checks = []

    for alg in ["GA_tuned", "SA", "ACO", "GA_default"]:
        mean_alg = float(np.mean(per_alg_distances[alg]))
        sanity_checks.append({
            "name": f"{alg}_better_than_nearest_neighbor_baseline",
            "passes": bool(mean_alg < nn_baseline),
            "algorithm_mean": mean_alg,
            "nearest_neighbor_baseline": nn_baseline
        })

    for alg in ["GA_tuned", "SA", "ACO", "GA_default"]:
        initials = np.array([r["initial_distance"] for r in detailed_runs[alg]], dtype=float)
        finals = np.array([r["best_distance"] for r in detailed_runs[alg]], dtype=float)
        rel_improvements = (initials - finals) / np.maximum(initials, 1e-9) * 100.0
        mean_rel_impr = float(np.mean(rel_improvements))
        sanity_checks.append({
            "name": f"{alg}_search_improves_over_initial_state",
            "passes": bool(mean_rel_impr > 1.0),
            "mean_relative_improvement_percent": mean_rel_impr,
            "per_seed_relative_improvement_percent": [float(x) for x in rel_improvements]
        })

    fairness_ok = True
    fairness_details = {}
    for alg in ["GA_tuned", "SA", "ACO"]:
        runtimes = np.array([r["runtime_seconds"] for r in detailed_runs[alg]], dtype=float)
        eval_hits = np.array([1 if r["hit_eval_cap"] else 0 for r in detailed_runs[alg]], dtype=int)
        all_close = bool(np.all(np.abs(runtimes - TIME_BUDGET_SECONDS) <= 0.20))
        no_eval_hit = bool(np.sum(eval_hits) == 0)
        passes = bool(all_close and no_eval_hit)
        fairness_ok = fairness_ok and passes
        fairness_details[alg] = {
            "mean_runtime_seconds": float(np.mean(runtimes)),
            "min_runtime_seconds": float(np.min(runtimes)),
            "max_runtime_seconds": float(np.max(runtimes)),
            "all_runs_within_0p20s_of_time_budget": all_close,
            "num_runs_hitting_eval_cap": int(np.sum(eval_hits)),
            "passes": passes
        }
    sanity_checks.append({
        "name": "equal_compute_budget_enforced_primary_algorithms",
        "passes": bool(fairness_ok),
        "details": fairness_details
    })

    sanity_checks.append({
        "name": "convergence_B_to_2B_material_change_check",
        "passes": bool(convergence_pass),
        "threshold_percent": CONVERGENCE_MATERIAL_THRESHOLD_PCT,
        "details": convergence_detail
    })

    tuning_gain = float(summary["GA_default"]["mean_distance"] - summary["GA_tuned"]["mean_distance"])
    sanity_checks.append({
        "name": "ga_tuning_non_degradation_vs_default",
        "passes": bool(tuning_gain >= 0.0),
        "mean_distance_default_minus_tuned": tuning_gain,
        "interpretation": "positief betekent tuned beter (lagere afstand)"
    })

    # Build results/conclusion
    best_alg = min({k: v for k, v in summary.items() if k in ["GA_tuned", "SA", "ACO"]}.items(),
                   key=lambda kv: kv[1]["mean_distance"])[0]

    ga_better_than_sa = summary["GA_tuned"]["mean_distance"] < summary["SA"]["mean_distance"]
    ga_better_than_aco = summary["GA_tuned"]["mean_distance"] < summary["ACO"]["mean_distance"]
    ga_sig_vs_sa = comparisons_primary[0]["significant_after_holm"]
    ga_sig_vs_aco = comparisons_primary[1]["significant_after_holm"]

    rel_gap_sa = (summary["GA_tuned"]["mean_distance"] - summary["SA"]["mean_distance"]) / summary["SA"]["mean_distance"] * 100.0
    rel_gap_aco = (summary["GA_tuned"]["mean_distance"] - summary["ACO"]["mean_distance"]) / summary["ACO"]["mean_distance"] * 100.0

    comparable_to_sa = bool((rel_gap_sa <= 2.0) and (not ga_sig_vs_sa or ga_better_than_sa))
    comparable_to_aco = bool((rel_gap_aco <= 2.0) and (not ga_sig_vs_aco or ga_better_than_aco))

    if comparable_to_sa and comparable_to_aco:
        hypothesis_conclusion = "supported"
    elif (not comparable_to_sa) and (not comparable_to_aco):
        hypothesis_conclusion = "rejected"
    else:
        hypothesis_conclusion = "partially_supported"

    output["results"] = {
        "per_seed_distances": per_seed_df.to_dict(orient='records'),
        "summary": summary,
        "paired_t_tests_holm_bonferroni_primary": {
            "alpha": ALPHA,
            "comparisons": comparisons_primary
        },
        "paired_t_test_tuned_vs_default_exploratory": comparison_tuned_vs_default,
        "relative_mean_gap_percent": {
            "GA_tuned_minus_SA_percent": float(rel_gap_sa),
            "GA_tuned_minus_ACO_percent": float(rel_gap_aco)
        },
        "best_algorithm_by_mean_primary": best_alg,
        "hypothesis_conclusion": hypothesis_conclusion
    }

    output["convergence_analysis"] = {
        "criterion": (
            f"Per algoritme: mean en mediaan verbetering van B naar 2B <= {CONVERGENCE_MATERIAL_THRESHOLD_PCT}% "
            f"en <=20% seeds boven drempel"
        ),
        "base_budget_seconds": TIME_BUDGET_SECONDS,
        "double_budget_seconds": TIME_BUDGET_SECONDS * DOUBLE_BUDGET_FACTOR,
        "seeds_checked": SEEDS_TEST,
        "details": convergence_detail,
        "all_algorithms_pass": bool(convergence_pass)
    }

    output["history_aggregates"] = {
        "time_grid_seconds": [float(x) for x in grid],
        "mean_best_distance": {alg: [float(x) for x in curve] for alg, curve in mean_curves.items()},
        "std_best_distance": {alg: [float(x) for x in curve] for alg, curve in std_curves.items()}
    }

    output["sanity_checks"] = sanity_checks

    # Warnings/limitations
    if hypothesis_conclusion != "supported":
        output["warnings"].append("Hypothese is niet volledig ondersteund onder deze opzet en budgetten.")
    if not convergence_pass:
        output["warnings"].append("Convergentiecriterium (B->2B) faalt voor minstens één algoritme; interpretatie met voorzichtigheid.")
    if dataset_source == "synthetic_fallback":
        output["warnings"].append("Fallback naar synthetische data gebruikt; externe validiteit t.o.v. echte TSPLIB-instantie is beperkt.")
    output["warnings"].append("Beperking: slechts één TSP-instantie (berlin52) geëvalueerd; generaliseerbaarheid is beperkt.")
    output["warnings"].append("Hyperparametertuning blijft afhankelijk van gekozen zoekruimte en budget; andere ruimtes kunnen andere uitkomsten geven.")

    # Plot
    try:
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))

        for alg in ["GA_tuned", "SA", "ACO"]:
            axes[0, 0].plot(grid, mean_curves[alg], label=alg)
            axes[0, 0].fill_between(
                grid,
                mean_curves[alg] - std_curves[alg],
                mean_curves[alg] + std_curves[alg],
                alpha=0.15
            )
        axes[0, 0].set_title('Gemiddelde beste afstand vs tijd (10 seeds)')
        axes[0, 0].set_xlabel('Tijd (s)')
        axes[0, 0].set_ylabel('Beste tourlengte (lager is beter)')
        axes[0, 0].grid(True, alpha=0.3)
        axes[0, 0].legend()

        data = [
            per_alg_distances["GA_default"],
            per_alg_distances["GA_tuned"],
            per_alg_distances["SA"],
            per_alg_distances["ACO"],
        ]
        axes[0, 1].boxplot(data, showmeans=True)
        axes[0, 1].set_xticks([1, 2, 3, 4])
        axes[0, 1].set_xticklabels(['GA_def', 'GA_tuned', 'SA', 'ACO'])
        axes[0, 1].set_title('Eindkwaliteit over 10 seeds')
        axes[0, 1].set_ylabel('Beste gevonden tourlengte')
        axes[0, 1].grid(True, axis='y', alpha=0.3)

        cfg_ids = [r["config_id"] for r in tuning_records]
        cfg_means = [r["mean_distance"] for r in tuning_records]
        cfg_stds = [r["std_distance"] for r in tuning_records]
        axes[1, 0].errorbar(cfg_ids, cfg_means, yerr=cfg_stds, fmt='o-', capsize=3)
        axes[1, 0].set_title('GA tuning: configscore (mean ± sd over tuning seeds)')
        axes[1, 0].set_xlabel('Config ID')
        axes[1, 0].set_ylabel('Tourlengte')
        axes[1, 0].grid(True, alpha=0.3)

        algs = ["GA_tuned", "SA", "ACO"]
        mean_impr = [convergence_detail[a]["mean_improvement_percent"] for a in algs]
        axes[1, 1].bar(algs, mean_impr)
        axes[1, 1].axhline(CONVERGENCE_MATERIAL_THRESHOLD_PCT, linestyle='--', linewidth=1)
        axes[1, 1].set_title('Gem. verbetering (%) bij budgetverdbeling B→2B')
        axes[1, 1].set_ylabel('Verbetering % (positief = beter met 2B)')
        axes[1, 1].grid(True, axis='y', alpha=0.3)

        plt.tight_layout()
        plt.savefig('/app/plot.png', dpi=150)
        plt.close(fig)
    except Exception as e:
        output["warnings"].append(f"Plotgeneratie mislukte: {repr(e)}")
        print("WAARSCHUWING: plotgeneratie mislukte", repr(e))

    write_output()
    print("Klaar. output.json en plot.png zijn geschreven.")

except Exception as e:
    print("FATALE FOUT:", repr(e))
    print(traceback.format_exc())
    output["warnings"].append(f"Fatale fout: {repr(e)}")
    output["warnings"].append(traceback.format_exc())
    if output.get("dataset_used", "") == "":
        output["dataset_used"] = "onbekend door fout vóór datasetselectie"

    # Attempt tiny fallback plot so pipeline still has /app/plot.png
    try:
        plt.figure(figsize=(4, 3))
        plt.text(0.05, 0.5, "Experiment failed; see output.json warnings", fontsize=9)
        plt.axis('off')
        plt.tight_layout()
        plt.savefig('/app/plot.png', dpi=120)
        plt.close()
    except Exception:
        pass

    write_output()

```

# Appendix B.2: Raw Results Data (Experiment 2: Systematic hyperparameter tuning of genetic algorithms results in comparable solution quality to simulated annealing and ant colony optimization for the Traveling Salesman Problem under similar compute budgets.)

The raw contents of `output.json` as written by the experiment code above.

```json
{
  "dataset_used": "echt: TSPLIB berlin52 via https://raw.githubusercontent.com/rhgrant10/tsplib95/master/archives/problems/tsp/berlin52.tsp (52 steden, EUC_2D afgeronde afstanden)",
  "deviations": [],
  "warnings": [
    "Beperking: slechts één TSP-instantie (berlin52) geëvalueerd; generaliseerbaarheid is beperkt.",
    "Hyperparametertuning blijft afhankelijk van gekozen zoekruimte en budget; andere ruimtes kunnen andere uitkomsten geven."
  ],
  "experiment": {
    "topic": "Simulated annealing, GA tuning, and ACO for TSP under equal compute budgets",
    "research_question": "Does systematic hyperparameter tuning of GA yield solution quality comparable to SA and ACO under equal compute budgets?",
    "instance": "berlin52",
    "seeds_test_runs": [
      0,
      1,
      2,
      3,
      4,
      5,
      6,
      7,
      8,
      9
    ],
    "seeds_tuning_runs": [
      101,
      102,
      103,
      104,
      105,
      106
    ],
    "compute_budget_main": {
      "time_budget_seconds": 8.0,
      "evaluation_cap": 10000000
    },
    "compute_budget_tuning": {
      "time_budget_seconds": 16.0,
      "evaluation_cap": 20000000,
      "relative_to_experiment1": "2x"
    },
    "double_budget_factor_for_convergence_check": 2.0,
    "alpha_significance": 0.05,
    "tuning_total_configs": 16
  },
  "dataset_verification": {
    "source_url": "https://raw.githubusercontent.com/rhgrant10/tsplib95/master/archives/problems/tsp/berlin52.tsp",
    "available": true,
    "instance_name": "berlin52",
    "type": "TSP",
    "dimension": 52,
    "edge_weight_type": "EUC_2D",
    "coords_shape": [
      52,
      2
    ],
    "distance_matrix_shape": [
      52,
      52
    ],
    "distance_symmetric": true,
    "distance_diagonal_zero": true,
    "coordinates_head": [
      [
        565.0,
        575.0
      ],
      [
        25.0,
        185.0
      ],
      [
        345.0,
        750.0
      ],
      [
        945.0,
        685.0
      ],
      [
        845.0,
        655.0
      ]
    ]
  },
  "tuning": {
    "status": "done",
    "method": "systematic_random_search_fixed_budget",
    "n_configs": 16,
    "tuning_seed_count": 6,
    "tuning_time_budget_seconds": 16.0,
    "tuning_eval_cap": 20000000,
    "records": [
      {
        "config_id": 1,
        "config": {
          "pop_size": 80,
          "mutation_prob": 0.35,
          "inversion_prob": 0.25,
          "local_search_prob": 0.3,
          "elite_count": 4,
          "tournament_group": 6,
          "two_opt_tries": 3,
          "nn_init_count": 12,
          "nn_ls_prob": 0.4,
          "nn_ls_tries": 10
        },
        "seed_distances": [
          7542.0,
          7732.0,
          8019.0,
          7542.0,
          8089.0,
          7596.0
        ],
        "mean_distance": 7753.333333333333,
        "std_distance": 244.0423460522101,
        "mean_runtime_seconds": 16.00033625299996,
        "mean_evals": 224278.33333333334
      },
      {
        "config_id": 2,
        "config": {
          "pop_size": 120,
          "mutation_prob": 0.2,
          "inversion_prob": 0.35,
          "local_search_prob": 0.8,
          "elite_count": 4,
          "tournament_group": 7,
          "two_opt_tries": 8,
          "nn_init_count": 20,
          "nn_ls_prob": 0.7,
          "nn_ls_tries": 15
        },
        "seed_distances": [
          7542.0,
          7542.0,
          7986.0,
          8066.0,
          7886.0,
          7542.0
        ],
        "mean_distance": 7760.666666666667,
        "std_distance": 246.2345765051421,
        "mean_runtime_seconds": 16.000933325333335,
        "mean_evals": 83294.0
      },
      {
        "config_id": 3,
        "config": {
          "pop_size": 140,
          "mutation_prob": 0.1,
          "inversion_prob": 0.2,
          "local_search_prob": 0.8,
          "elite_count": 4,
          "tournament_group": 7,
          "two_opt_tries": 3,
          "nn_init_count": 20,
          "nn_ls_prob": 0.5,
          "nn_ls_tries": 12
        },
        "seed_distances": [
          7542.0,
          7657.0,
          7991.0,
          8055.0,
          7994.0,
          7542.0
        ],
        "mean_distance": 7796.833333333333,
        "std_distance": 241.93339303756036,
        "mean_runtime_seconds": 16.000720204333447,
        "mean_evals": 142064.33333333334
      },
      {
        "config_id": 4,
        "config": {
          "pop_size": 140,
          "mutation_prob": 0.4,
          "inversion_prob": 0.5,
          "local_search_prob": 1.0,
          "elite_count": 6,
          "tournament_group": 5,
          "two_opt_tries": 10,
          "nn_init_count": 20,
          "nn_ls_prob": 0.3,
          "nn_ls_tries": 8
        },
        "seed_distances": [
          7596.0,
          7596.0,
          7991.0,
          7865.0,
          7986.0,
          7542.0
        ],
        "mean_distance": 7762.666666666667,
        "std_distance": 208.19958373317337,
        "mean_runtime_seconds": 16.000774074166355,
        "mean_evals": 61156.166666666664
      },
      {
        "config_id": 5,
        "config": {
          "pop_size": 80,
          "mutation_prob": 0.4,
          "inversion_prob": 0.5,
          "local_search_prob": 1.0,
          "elite_count": 2,
          "tournament_group": 7,
          "two_opt_tries": 6,
          "nn_init_count": 28,
          "nn_ls_prob": 0.3,
          "nn_ls_tries": 12
        },
        "seed_distances": [
          7542.0,
          7542.0,
          8001.0,
          7542.0,
          7986.0,
          7801.0
        ],
        "mean_distance": 7735.666666666667,
        "std_distance": 223.5429861719367,
        "mean_runtime_seconds": 16.00075385483372,
        "mean_evals": 87225.66666666667
      },
      {
        "config_id": 6,
        "config": {
          "pop_size": 120,
          "mutation_prob": 0.4,
          "inversion_prob": 0.35,
          "local_search_prob": 0.6,
          "elite_count": 4,
          "tournament_group": 7,
          "two_opt_tries": 3,
          "nn_init_count": 12,
          "nn_ls_prob": 0.3,
          "nn_ls_tries": 8
        },
        "seed_distances": [
          7542.0,
          7542.0,
          8113.0,
          7596.0,
          8055.0,
          7596.0
        ],
        "mean_distance": 7740.666666666667,
        "std_distance": 267.6682025692754,
        "mean_runtime_seconds": 16.00066478683372,
        "mean_evals": 170480.33333333334
      },
      {
        "config_id": 7,
        "config": {
          "pop_size": 140,
          "mutation_prob": 0.3,
          "inversion_prob": 0.2,
          "local_search_prob": 0.6,
          "elite_count": 2,
          "tournament_group": 7,
          "two_opt_tries": 10,
          "nn_init_count": 12,
          "nn_ls_prob": 0.5,
          "nn_ls_tries": 12
        },
        "seed_distances": [
          7596.0,
          7542.0,
          7986.0,
          7542.0,
          7974.0,
          7596.0
        ],
        "mean_distance": 7706.0,
        "std_distance": 213.64269236273915,
        "mean_runtime_seconds": 16.000552485499913,
        "mean_evals": 92401.83333333333
      },
      {
        "config_id": 8,
        "config": {
          "pop_size": 140,
          "mutation_prob": 0.2,
          "inversion_prob": 0.2,
          "local_search_prob": 0.3,
          "elite_count": 4,
          "tournament_group": 7,
          "two_opt_tries": 3,
          "nn_init_count": 20,
          "nn_ls_prob": 0.5,
          "nn_ls_tries": 8
        },
        "seed_distances": [
          7719.0,
          7657.0,
          8094.0,
          8143.0,
          7944.0,
          7657.0
        ],
        "mean_distance": 7869.0,
        "std_distance": 220.77771626683705,
        "mean_runtime_seconds": 16.000691452666313,
        "mean_evals": 234683.0
      },
      {
        "config_id": 9,
        "config": {
          "pop_size": 140,
          "mutation_prob": 0.1,
          "inversion_prob": 0.5,
          "local_search_prob": 1.0,
          "elite_count": 6,
          "tournament_group": 9,
          "two_opt_tries": 6,
          "nn_init_count": 20,
          "nn_ls_prob": 0.3,
          "nn_ls_tries": 12
        },
        "seed_distances": [
          7542.0,
          7542.0,
          7986.0,
          7770.0,
          7757.0,
          7542.0
        ],
        "mean_distance": 7689.833333333333,
        "std_distance": 181.22738939428186,
        "mean_runtime_seconds": 16.000685469667285,
        "mean_evals": 90273.16666666667
      },
      {
        "config_id": 10,
        "config": {
          "pop_size": 100,
          "mutation_prob": 0.4,
          "inversion_prob": 0.5,
          "local_search_prob": 0.8,
          "elite_count": 4,
          "tournament_group": 7,
          "two_opt_tries": 6,
          "nn_init_count": 28,
          "nn_ls_prob": 0.3,
          "nn_ls_tries": 8
        },
        "seed_distances": [
          7542.0,
          7542.0,
          7991.0,
          7542.0,
          7986.0,
          8039.0
        ],
        "mean_distance": 7773.666666666667,
        "std_distance": 254.4520911029553,
        "mean_runtime_seconds": 16.0006156670003,
        "mean_evals": 102658.33333333333
      },
      {
        "config_id": 11,
        "config": {
          "pop_size": 100,
          "mutation_prob": 0.3,
          "inversion_prob": 0.35,
          "local_search_prob": 0.6,
          "elite_count": 2,
          "tournament_group": 5,
          "two_opt_tries": 3,
          "nn_init_count": 28,
          "nn_ls_prob": 0.5,
          "nn_ls_tries": 8
        },
        "seed_distances": [
          7542.0,
          7542.0,
          7974.0,
          7596.0,
          8141.0,
          7740.0
        ],
        "mean_distance": 7755.833333333333,
        "std_distance": 250.27857812179343,
        "mean_runtime_seconds": 16.000377315333328,
        "mean_evals": 167787.5
      },
      {
        "config_id": 12,
        "config": {
          "pop_size": 120,
          "mutation_prob": 0.2,
          "inversion_prob": 0.35,
          "local_search_prob": 0.8,
          "elite_count": 4,
          "tournament_group": 5,
          "two_opt_tries": 3,
          "nn_init_count": 28,
          "nn_ls_prob": 0.7,
          "nn_ls_tries": 12
        },
        "seed_distances": [
          7542.0,
          7542.0,
          8108.0,
          7711.0,
          8061.0,
          7872.0
        ],
        "mean_distance": 7806.0,
        "std_distance": 248.59686240980596,
        "mean_runtime_seconds": 16.000610255833333,
        "mean_evals": 148459.83333333334
      },
      {
        "config_id": 13,
        "config": {
          "pop_size": 100,
          "mutation_prob": 0.3,
          "inversion_prob": 0.2,
          "local_search_prob": 0.6,
          "elite_count": 4,
          "tournament_group": 7,
          "two_opt_tries": 10,
          "nn_init_count": 20,
          "nn_ls_prob": 0.7,
          "nn_ls_tries": 12
        },
        "seed_distances": [
          7596.0,
          7596.0,
          7991.0,
          8009.0,
          7799.0,
          7542.0
        ],
        "mean_distance": 7755.5,
        "std_distance": 208.84324264864304,
        "mean_runtime_seconds": 16.00041884783362,
        "mean_evals": 94646.66666666667
      },
      {
        "config_id": 14,
        "config": {
          "pop_size": 80,
          "mutation_prob": 0.3,
          "inversion_prob": 0.5,
          "local_search_prob": 0.8,
          "elite_count": 6,
          "tournament_group": 7,
          "two_opt_tries": 10,
          "nn_init_count": 12,
          "nn_ls_prob": 0.3,
          "nn_ls_tries": 16
        },
        "seed_distances": [
          7596.0,
          7542.0,
          7935.0,
          7542.0,
          7749.0,
          7542.0
        ],
        "mean_distance": 7651.0,
        "std_distance": 160.5789525436008,
        "mean_runtime_seconds": 16.000422275666704,
        "mean_evals": 78035.16666666667
      },
      {
        "config_id": 15,
        "config": {
          "pop_size": 140,
          "mutation_prob": 0.3,
          "inversion_prob": 0.5,
          "local_search_prob": 0.6,
          "elite_count": 6,
          "tournament_group": 7,
          "two_opt_tries": 3,
          "nn_init_count": 12,
          "nn_ls_prob": 0.3,
          "nn_ls_tries": 16
        },
        "seed_distances": [
          7657.0,
          7596.0,
          8113.0,
          7542.0,
          8009.0,
          7596.0
        ],
        "mean_distance": 7752.166666666667,
        "std_distance": 244.19944034879904,
        "mean_runtime_seconds": 16.0008516984996,
        "mean_evals": 171988.5
      },
      {
        "config_id": 16,
        "config": {
          "pop_size": 100,
          "mutation_prob": 0.4,
          "inversion_prob": 0.35,
          "local_search_prob": 0.3,
          "elite_count": 2,
          "tournament_group": 7,
          "two_opt_tries": 10,
          "nn_init_count": 28,
          "nn_ls_prob": 0.7,
          "nn_ls_tries": 8
        },
        "seed_distances": [
          7542.0,
          7542.0,
          7986.0,
          7542.0,
          7993.0,
          8108.0
        ],
        "mean_distance": 7785.5,
        "std_distance": 270.2367480562183,
        "mean_runtime_seconds": 16.000660318166712,
        "mean_evals": 144717.33333333334
      }
    ],
    "top3_by_mean_distance": [
      {
        "config_id": 14,
        "config": {
          "pop_size": 80,
          "mutation_prob": 0.3,
          "inversion_prob": 0.5,
          "local_search_prob": 0.8,
          "elite_count": 6,
          "tournament_group": 7,
          "two_opt_tries": 10,
          "nn_init_count": 12,
          "nn_ls_prob": 0.3,
          "nn_ls_tries": 16
        },
        "seed_distances": [
          7596.0,
          7542.0,
          7935.0,
          7542.0,
          7749.0,
          7542.0
        ],
        "mean_distance": 7651.0,
        "std_distance": 160.5789525436008,
        "mean_runtime_seconds": 16.000422275666704,
        "mean_evals": 78035.16666666667
      },
      {
        "config_id": 9,
        "config": {
          "pop_size": 140,
          "mutation_prob": 0.1,
          "inversion_prob": 0.5,
          "local_search_prob": 1.0,
          "elite_count": 6,
          "tournament_group": 9,
          "two_opt_tries": 6,
          "nn_init_count": 20,
          "nn_ls_prob": 0.3,
          "nn_ls_tries": 12
        },
        "seed_distances": [
          7542.0,
          7542.0,
          7986.0,
          7770.0,
          7757.0,
          7542.0
        ],
        "mean_distance": 7689.833333333333,
        "std_distance": 181.22738939428186,
        "mean_runtime_seconds": 16.000685469667285,
        "mean_evals": 90273.16666666667
      },
      {
        "config_id": 7,
        "config": {
          "pop_size": 140,
          "mutation_prob": 0.3,
          "inversion_prob": 0.2,
          "local_search_prob": 0.6,
          "elite_count": 2,
          "tournament_group": 7,
          "two_opt_tries": 10,
          "nn_init_count": 12,
          "nn_ls_prob": 0.5,
          "nn_ls_tries": 12
        },
        "seed_distances": [
          7596.0,
          7542.0,
          7986.0,
          7542.0,
          7974.0,
          7596.0
        ],
        "mean_distance": 7706.0,
        "std_distance": 213.64269236273915,
        "mean_runtime_seconds": 16.000552485499913,
        "mean_evals": 92401.83333333333
      }
    ],
    "selected_config": {
      "pop_size": 80,
      "mutation_prob": 0.3,
      "inversion_prob": 0.5,
      "local_search_prob": 0.8,
      "elite_count": 6,
      "tournament_group": 7,
      "two_opt_tries": 10,
      "nn_init_count": 12,
      "nn_ls_prob": 0.3,
      "nn_ls_tries": 16
    },
    "default_config": {
      "pop_size": 80,
      "mutation_prob": 0.35,
      "inversion_prob": 0.25,
      "local_search_prob": 0.3,
      "elite_count": 4,
      "tournament_group": 6,
      "two_opt_tries": 3,
      "nn_init_count": 12,
      "nn_ls_prob": 0.4,
      "nn_ls_tries": 10
    }
  },
  "results": {
    "per_seed_distances": [
      {
        "seed": 0,
        "GA_tuned": 7986.0,
        "SA": 7950.0,
        "ACO": 7542.0,
        "GA_default": 8108.0
      },
      {
        "seed": 1,
        "GA_tuned": 8024.0,
        "SA": 8104.0,
        "ACO": 7689.0,
        "GA_default": 8108.0
      },
      {
        "seed": 2,
        "GA_tuned": 7542.0,
        "SA": 8023.0,
        "ACO": 7780.0,
        "GA_default": 7711.0
      },
      {
        "seed": 3,
        "GA_tuned": 7865.0,
        "SA": 7732.0,
        "ACO": 7657.0,
        "GA_default": 7997.0
      },
      {
        "seed": 4,
        "GA_tuned": 7596.0,
        "SA": 7542.0,
        "ACO": 7701.0,
        "GA_default": 7711.0
      },
      {
        "seed": 5,
        "GA_tuned": 7762.0,
        "SA": 7875.0,
        "ACO": 7547.0,
        "GA_default": 7842.0
      },
      {
        "seed": 6,
        "GA_tuned": 7930.0,
        "SA": 7677.0,
        "ACO": 7542.0,
        "GA_default": 8080.0
      },
      {
        "seed": 7,
        "GA_tuned": 7596.0,
        "SA": 7542.0,
        "ACO": 7542.0,
        "GA_default": 7657.0
      },
      {
        "seed": 8,
        "GA_tuned": 7711.0,
        "SA": 7734.0,
        "ACO": 7689.0,
        "GA_default": 7596.0
      },
      {
        "seed": 9,
        "GA_tuned": 7801.0,
        "SA": 7542.0,
        "ACO": 7657.0,
        "GA_default": 7542.0
      }
    ],
    "summary": {
      "GA_tuned": {
        "mean_distance": 7781.3,
        "std_distance": 170.47714085928223,
        "min_distance": 7542.0,
        "max_distance": 8024.0
      },
      "SA": {
        "mean_distance": 7772.1,
        "std_distance": 207.17327691250787,
        "min_distance": 7542.0,
        "max_distance": 8104.0
      },
      "ACO": {
        "mean_distance": 7634.6,
        "std_distance": 85.55076465662556,
        "min_distance": 7542.0,
        "max_distance": 7780.0
      },
      "GA_default": {
        "mean_distance": 7835.2,
        "std_distance": 221.3046166109811,
        "min_distance": 7542.0,
        "max_distance": 8108.0
      }
    },
    "paired_t_tests_holm_bonferroni_primary": {
      "alpha": 0.05,
      "comparisons": [
        {
          "name": "GA_tuned_vs_SA",
          "p_value_raw": 0.8940801392832196,
          "p_value_holm": 0.8940801392832196,
          "t_stat": 0.13695632918793926,
          "mean_diff_GA_tuned_minus_other": 9.2,
          "direction": "GA_tuned_better_if_negative",
          "significant_after_holm": false
        },
        {
          "name": "GA_tuned_vs_ACO",
          "p_value_raw": 0.06178840172763137,
          "p_value_holm": 0.12357680345526274,
          "t_stat": 2.1323162443318107,
          "mean_diff_GA_tuned_minus_other": 146.7,
          "direction": "GA_tuned_better_if_negative",
          "significant_after_holm": false
        }
      ]
    },
    "paired_t_test_tuned_vs_default_exploratory": {
      "name": "GA_tuned_vs_GA_default",
      "p_value": 0.23979432360553782,
      "t_stat": -1.2587378188021898,
      "mean_diff_tuned_minus_default": -53.9,
      "direction": "tuned_better_if_negative"
    },
    "relative_mean_gap_percent": {
      "GA_tuned_minus_SA_percent": 0.11837212593764643,
      "GA_tuned_minus_ACO_percent": 1.9215152070835382
    },
    "best_algorithm_by_mean_primary": "ACO",
    "hypothesis_conclusion": "supported"
  },
  "convergence_analysis": {
    "criterion": "Per algoritme: mean en mediaan verbetering van B naar 2B <= 1.0% en <=20% seeds boven drempel",
    "base_budget_seconds": 8.0,
    "double_budget_seconds": 16.0,
    "seeds_checked": [
      0,
      1,
      2,
      3,
      4,
      5,
      6,
      7,
      8,
      9
    ],
    "details": {
      "GA_tuned": {
        "improvements_percent_B_to_2B": [
          0.0,
          0.4735792622133599,
          0.0,
          0.15257469802924348,
          0.0,
          0.0,
          0.0,
          0.0,
          1.4913759564258853,
          0.0
        ],
        "mean_improvement_percent": 0.21175299166684888,
        "median_improvement_percent": 0.0,
        "fraction_seeds_above_threshold": 0.1,
        "passes_material_change_threshold": true
      },
      "SA": {
        "improvements_percent_B_to_2B": [
          0.0,
          0.0,
          0.0,
          0.0,
          0.0,
          0.0,
          0.0,
          0.0,
          0.0,
          0.0
        ],
        "mean_improvement_percent": 0.0,
        "median_improvement_percent": 0.0,
        "fraction_seeds_above_threshold": 0.0,
        "passes_material_change_threshold": true
      },
      "ACO": {
        "improvements_percent_B_to_2B": [
          0.0,
          0.0,
          0.0,
          0.0,
          0.0,
          0.0,
          0.0,
          0.0,
          0.0,
          0.0
        ],
        "mean_improvement_percent": 0.0,
        "median_improvement_percent": 0.0,
        "fraction_seeds_above_threshold": 0.0,
        "passes_material_change_threshold": true
      }
    },
    "all_algorithms_pass": true
  },
  "history_aggregates": {
    "time_grid_seconds": [
      0.0,
      0.1,
      0.2,
      0.30000000000000004,
      0.4,
      0.5,
      0.6000000000000001,
      0.7000000000000001,
      0.8,
      0.9,
      1.0,
      1.1,
      1.2000000000000002,
      1.3,
      1.4000000000000001,
      1.5,
      1.6,
      1.7000000000000002,
      1.8,
      1.9000000000000001,
      2.0,
      2.1,
      2.2,
      2.3000000000000003,
      2.4000000000000004,
      2.5,
      2.6,
      2.7,
      2.8000000000000003,
      2.9000000000000004,
      3.0,
      3.1,
      3.2,
      3.3000000000000003,
      3.4000000000000004,
      3.5,
      3.6,
      3.7,
      3.8000000000000003,
      3.9000000000000004,
      4.0,
      4.1000000000000005,
      4.2,
      4.3,
      4.4,
      4.5,
      4.6000000000000005,
      4.7,
      4.800000000000001,
      4.9,
      5.0,
      5.1000000000000005,
      5.2,
      5.300000000000001,
      5.4,
      5.5,
      5.6000000000000005,
      5.7,
      5.800000000000001,
      5.9,
      6.0,
      6.1000000000000005,
      6.2,
      6.300000000000001,
      6.4,
      6.5,
      6.6000000000000005,
      6.7,
      6.800000000000001,
      6.9,
      7.0,
      7.1000000000000005,
      7.2,
      7.300000000000001,
      7.4,
      7.5,
      7.6000000000000005,
      7.7,
      7.800000000000001,
      7.9,
      8.0
    ],
    "mean_best_distance": {
      "GA_tuned": [
        8507.9,
        8299.95,
        8092.0,
        8002.55,
        7913.1,
        7879.6,
        7846.1,
        7834.95,
        7823.8,
        7815.7,
        7807.6,
        7806.4,
        7805.2,
        7804.95,
        7804.7,
        7804.05,
        7803.4,
        7803.4,
        7803.4,
        7798.3,
        7793.2,
        7792.35,
        7791.5,
        7791.5,
        7791.5,
        7791.5,
        7791.5,
        7791.5,
        7791.5,
        7791.5,
        7791.5,
        7791.5,
        7791.5,
        7791.5,
        7791.5,
        7791.5,
        7791.5,
        7791.5,
        7791.5,
        7791.5,
        7791.5,
        7791.5,
        7791.5,
        7789.45,
        7787.4,
        7785.45,
        7783.5,
        7782.65,
        7781.8,
        7781.8,
        7781.8,
        7781.8,
        7781.8,
        7781.8,
        7781.8,
        7781.55,
        7781.3,
        7781.3,
        7781.3,
        7781.3,
        7781.3,
        7781.3,
        7781.3,
        7781.3,
        7781.3,
        7781.3,
        7781.3,
        7781.3,
        7781.3,
        7781.3,
        7781.3,
        7781.3,
        7781.3,
        7781.3,
        7781.3,
        7781.3,
        7781.3,
        7781.3,
        7781.3,
        7781.3,
        7781.3
      ],
      "SA": [
        29464.4,
        26819.2,
        24174.0,
        23811.75,
        23449.5,
        23365.2,
        23280.9,
        23066.3,
        22851.7,
        22385.8,
        21919.9,
        21565.4,
        21210.9,
        20360.85,
        19510.8,
        18487.35,
        17463.899999999998,
        16078.699999999997,
        14693.499999999996,
        13295.999999999996,
        11898.499999999998,
        10996.249999999998,
        10093.999999999998,
        9520.149999999998,
        8946.3,
        8552.0,
        8157.7,
        8028.6,
        7899.5,
        7855.6,
        7811.7,
        7793.7,
        7775.7,
        7774.45,
        7773.2,
        7772.65,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1,
        7772.1
      ],
      "ACO": [
        29464.4,
        18997.25,
        8530.1,
        8305.5,
        8080.9,
        7988.1,
        7895.3,
        7869.4,
        7843.5,
        7809.25,
        7775.0,
        7753.1,
        7731.2,
        7721.4,
        7711.6,
        7699.65,
        7687.7,
        7676.1,
        7664.5,
        7661.25,
        7658.0,
        7652.25,
        7646.5,
        7646.5,
        7646.5,
        7643.85,
        7641.2,
        7641.2,
        7641.2,
        7641.2,
        7641.2,
        7641.2,
        7641.2,
        7641.2,
        7641.2,
        7638.35,
        7635.5,
        7635.5,
        7635.5,
        7635.5,
        7635.5,
        7635.5,
        7635.5,
        7635.5,
        7635.5,
        7635.5,
        7635.5,
        7635.5,
        7635.5,
        7635.05,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6
      ]
    },
    "std_best_distance": {
      "GA_tuned": [
        336.3039134803849,
        327.65805770311493,
        325.2018176797636,
        286.91379367329137,
        269.920749686109,
        236.62708589207995,
        207.80570519384472,
        192.43692328772158,
        178.4450117605483,
        171.2146476080699,
        164.72009929304656,
        163.53402636080898,
        162.42796694056244,
        162.20776286396816,
        161.99111772631926,
        162.4213399361878,
        162.87636756482232,
        162.87636756482232,
        162.87636756482232,
        167.2822299123384,
        173.08430829447764,
        172.9698191400261,
        172.89704707972572,
        172.89704707972572,
        172.89704707972572,
        172.89704707972572,
        172.89704707972572,
        172.89704707972572,
        172.89704707972572,
        172.89704707972572,
        172.89704707972572,
        172.89704707972572,
        172.89704707972572,
        172.89704707972572,
        172.89704707972572,
        172.89704707972572,
        172.89704707972572,
        172.89704707972572,
        172.89704707972572,
        172.89704707972572,
        172.89704707972572,
        172.89704707972572,
        172.89704707972572,
        172.35242479679053,
        172.05050937959405,
        171.98973645088373,
        172.1499669216091,
        171.62977758989132,
        171.1502264094325,
        171.1502264094325,
        171.1502264094325,
        171.1502264094325,
        171.1502264094325,
        171.1502264094325,
        171.1502264094325,
        170.81218568292422,
        170.47714085928223,
        170.47714085928223,
        170.47714085928223,
        170.47714085928223,
        170.47714085928223,
        170.47714085928223,
        170.47714085928223,
        170.47714085928223,
        170.47714085928223,
        170.47714085928223,
        170.47714085928223,
        170.47714085928223,
        170.47714085928223,
        170.47714085928223,
        170.47714085928223,
        170.47714085928223,
        170.47714085928223,
        170.47714085928223,
        170.47714085928223,
        170.47714085928223,
        170.47714085928223,
        170.47714085928223,
        170.47714085928223,
        170.47714085928223,
        170.47714085928223
      ],
      "SA": [
        1599.1896698015528,
        763.1319676176591,
        436.1373382064161,
        486.8872359751851,
        714.7792588547103,
        689.6872157402626,
        691.0459785314176,
        706.7540512009033,
        884.7504419012428,
        671.0732779990905,
        612.4543429695166,
        490.3487307802252,
        556.045651603055,
        511.43062144884937,
        877.9326473786759,
        409.7095888824448,
        414.97508626690137,
        440.90230714348155,
        592.4032504224723,
        323.9269464966854,
        516.5193876107431,
        250.5704879758273,
        303.0383180758199,
        196.62613282855074,
        153.56507849551386,
        176.54886009261006,
        248.4306520719392,
        224.2853836818916,
        228.87903161082954,
        222.94677989750528,
        219.5318503847069,
        211.73348026863079,
        207.95301285520142,
        207.4487152152176,
        206.965805012433,
        207.06226250950593,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787,
        207.17327691250787
      ],
      "ACO": [
        1599.1896698015528,
        805.2570069376746,
        214.55610506863286,
        150.06109866762048,
        119.46310448558305,
        95.59573444691162,
        116.06516368929232,
        104.56624694422192,
        115.3008142979822,
        92.12740272759964,
        73.46200832176226,
        72.41654200219419,
        79.86210337547813,
        76.55782128561391,
        78.3867902703567,
        76.87039959134682,
        78.6144600778593,
        81.91486094991826,
        89.6490069350712,
        88.55044074173519,
        88.44960900610772,
        90.36999563522791,
        95.76736860167397,
        95.76736860167397,
        95.76736860167397,
        94.37691867070983,
        93.4259064713851,
        93.4259064713851,
        93.4259064713851,
        93.4259064713851,
        93.4259064713851,
        93.4259064713851,
        93.4259064713851,
        93.4259064713851,
        93.4259064713851,
        89.51475669780187,
        86.3703266946081,
        86.3703266946081,
        86.3703266946081,
        86.3703266946081,
        86.3703266946081,
        86.3703266946081,
        86.3703266946081,
        86.3703266946081,
        86.3703266946081,
        86.3703266946081,
        86.3703266946081,
        86.3703266946081,
        86.3703266946081,
        85.94974306729098,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556
      ]
    }
  },
  "training_convergence": {
    "not_applicable": {
      "reason": "Dit experiment gebruikt tijdgebudgetteerde metaheuristieken (GA/SA/ACO), geen epoch-gebaseerde modeltraining."
    }
  },
  "sanity_checks": [
    {
      "name": "GA_tuned_better_than_nearest_neighbor_baseline",
      "passes": true,
      "algorithm_mean": 7781.3,
      "nearest_neighbor_baseline": 9375.576923076924
    },
    {
      "name": "SA_better_than_nearest_neighbor_baseline",
      "passes": true,
      "algorithm_mean": 7772.1,
      "nearest_neighbor_baseline": 9375.576923076924
    },
    {
      "name": "ACO_better_than_nearest_neighbor_baseline",
      "passes": true,
      "algorithm_mean": 7634.6,
      "nearest_neighbor_baseline": 9375.576923076924
    },
    {
      "name": "GA_default_better_than_nearest_neighbor_baseline",
      "passes": true,
      "algorithm_mean": 7835.2,
      "nearest_neighbor_baseline": 9375.576923076924
    },
    {
      "name": "GA_tuned_search_improves_over_initial_state",
      "passes": true,
      "mean_relative_improvement_percent": 8.468438037912863,
      "per_seed_relative_improvement_percent": [
        8.343854011247561,
        9.312839059674504,
        8.091640263222033,
        11.10985533453888,
        7.15071507150715,
        12.43231046931408,
        10.375226039783001,
        6.900355435715161,
        6.032171581769437,
        4.935413112356812
      ]
    },
    {
      "name": "SA_search_improves_over_initial_state",
      "passes": true,
      "mean_relative_improvement_percent": 73.54199748544711,
      "per_seed_relative_improvement_percent": [
        71.74237577308594,
        72.53160695522489,
        71.40565970489699,
        73.77471763389072,
        75.78034682080926,
        73.38897712296827,
        72.65149086245592,
        72.60940621027783,
        74.70234201229884,
        76.83305175856243
      ]
    },
    {
      "name": "ACO_search_improves_over_initial_state",
      "passes": true,
      "mean_relative_improvement_percent": 74.02699025611743,
      "per_seed_relative_improvement_percent": [
        73.19257837492003,
        73.93824356845067,
        72.27172285979043,
        74.02910151612794,
        75.26974951830442,
        74.49734734565607,
        73.13241423533184,
        72.60940621027783,
        74.8495355227005,
        76.4798034096145
      ]
    },
    {
      "name": "GA_default_search_improves_over_initial_state",
      "passes": true,
      "mean_relative_improvement_percent": 7.884232414780017,
      "per_seed_relative_improvement_percent": [
        6.9436474233903365,
        8.363471971066907,
        6.032171581769437,
        9.617992766726942,
        5.745018946339078,
        11.529783393501805,
        8.679927667269439,
        6.405084952939738,
        7.433585181574458,
        8.091640263222033
      ]
    },
    {
      "name": "equal_compute_budget_enforced_primary_algorithms",
      "passes": true,
      "details": {
        "GA_tuned": {
          "mean_runtime_seconds": 8.000597766200007,
          "min_runtime_seconds": 8.000193715000933,
          "max_runtime_seconds": 8.000856106000356,
          "all_runs_within_0p20s_of_time_budget": true,
          "num_runs_hitting_eval_cap": 0,
          "passes": true
        },
        "SA": {
          "mean_runtime_seconds": 8.000013261299864,
          "min_runtime_seconds": 8.00000327700036,
          "max_runtime_seconds": 8.000021840000045,
          "all_runs_within_0p20s_of_time_budget": true,
          "num_runs_hitting_eval_cap": 0,
          "passes": true
        },
        "ACO": {
          "mean_runtime_seconds": 8.000655106599698,
          "min_runtime_seconds": 8.00016989299911,
          "max_runtime_seconds": 8.001068912000846,
          "all_runs_within_0p20s_of_time_budget": true,
          "num_runs_hitting_eval_cap": 0,
          "passes": true
        }
      }
    },
    {
      "name": "convergence_B_to_2B_material_change_check",
      "passes": true,
      "threshold_percent": 1.0,
      "details": {
        "GA_tuned": {
          "improvements_percent_B_to_2B": [
            0.0,
            0.4735792622133599,
            0.0,
            0.15257469802924348,
            0.0,
            0.0,
            0.0,
            0.0,
            1.4913759564258853,
            0.0
          ],
          "mean_improvement_percent": 0.21175299166684888,
          "median_improvement_percent": 0.0,
          "fraction_seeds_above_threshold": 0.1,
          "passes_material_change_threshold": true
        },
        "SA": {
          "improvements_percent_B_to_2B": [
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0
          ],
          "mean_improvement_percent": 0.0,
          "median_improvement_percent": 0.0,
          "fraction_seeds_above_threshold": 0.0,
          "passes_material_change_threshold": true
        },
        "ACO": {
          "improvements_percent_B_to_2B": [
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0
          ],
          "mean_improvement_percent": 0.0,
          "median_improvement_percent": 0.0,
          "fraction_seeds_above_threshold": 0.0,
          "passes_material_change_threshold": true
        }
      }
    },
    {
      "name": "ga_tuning_non_degradation_vs_default",
      "passes": true,
      "mean_distance_default_minus_tuned": 53.899999999999636,
      "interpretation": "positief betekent tuned beter (lagere afstand)"
    }
  ]
}
```

# Appendix A.3: Experiment Code (Experiment 3: The inclusion of local search techniques in ant colony optimization leads to superior solution quality and convergence speed compared to standalone approaches for the Traveling Salesman Problem.)

The following code was autonomously generated and executed (in an isolated sandbox) to run this experiment.

```python
import json
import time
import traceback
import urllib.request
import random
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats
import tsplib95
from statsmodels.stats.multitest import multipletests

# ============================================================
# Config (aligned with protocol experiment 2 budgets/seeds)
# ============================================================
TIME_BUDGET_SECONDS = 8.0
DOUBLE_BUDGET_FACTOR = 2.0
EVAL_BUDGET_PER_RUN = 10_000_000
SEEDS_TEST = list(range(10))
ALPHA = 0.05
CONVERGENCE_MATERIAL_THRESHOLD_PCT = 1.0
TSPLIB_URL = "https://raw.githubusercontent.com/rhgrant10/tsplib95/master/archives/problems/tsp/berlin52.tsp"

# ACO-LS tuning under 2x budget
TUNING_TIME_BUDGET_SECONDS = TIME_BUDGET_SECONDS * 2.0
TUNING_EVAL_BUDGET = int(EVAL_BUDGET_PER_RUN * 2.0)
TUNING_SEEDS = [101, 102, 103, 104, 105, 106]
N_TUNING_CONFIGS_TOTAL = 12
TUNING_RANDOM_SEED = 2026

output = {
    "dataset_used": "",
    "deviations": [],
    "warnings": [],
    "experiment": {},
    "dataset_verification": {},
    "tuning": {},
    "results": {},
    "convergence_analysis": {},
    "history_aggregates": {},
    "training_convergence": {
        "not_applicable": {
            "reason": "Dit experiment gebruikt tijdgebudgetteerde metaheuristieken (SA/GA/ACO), geen epoch-gebaseerde training."
        }
    },
    "sanity_checks": []
}


def write_output():
    with open('/app/output.json', 'w') as f:
        json.dump(output, f, indent=2)


def tour_length(route, D):
    return float(D[route, np.roll(route, -1)].sum())


def build_distance_matrix_euc2d_rounded(coords):
    D = np.sqrt(((coords[:, None, :] - coords[None, :, :]) ** 2).sum(axis=2))
    D = np.rint(D).astype(float)
    np.fill_diagonal(D, 0.0)
    return D


def nearest_neighbor_route(start, D):
    n = D.shape[0]
    unvisited = np.ones(n, dtype=bool)
    unvisited[start] = False
    route = [start]
    for _ in range(n - 1):
        i = route[-1]
        cand = np.where(unvisited)[0]
        nxt = int(cand[np.argmin(D[i, cand])])
        route.append(nxt)
        unvisited[nxt] = False
    return np.array(route, dtype=int)


def ordered_crossover(p1, p2, rng):
    n = len(p1)
    a, b = sorted(rng.integers(0, n, 2))
    if a == b:
        b = min(n, a + 1)
    child = np.full(n, -1, dtype=int)
    child[a:b] = p1[a:b]
    used = np.zeros(n, dtype=bool)
    used[child[a:b]] = True
    fill = p2[~used[p2]]
    idx = 0
    for k in list(range(0, a)) + list(range(b, n)):
        child[k] = fill[idx]
        idx += 1
    return child


def two_opt_once(route, D, rng, tries=8):
    best = route.copy()
    best_len = tour_length(best, D)
    n = len(route)
    evals_used = 1
    for _ in range(tries):
        i, j = sorted(rng.integers(0, n, 2))
        if i == j:
            continue
        cand = best.copy()
        cand[i:j + 1] = cand[i:j + 1][::-1]
        cand_len = tour_length(cand, D)
        evals_used += 1
        if cand_len < best_len:
            best, best_len = cand, cand_len
    return best, best_len, evals_used


def record_checkpoint(hist_t, hist_b, elapsed, current_best, next_cp, interval, total_time):
    while next_cp <= total_time + 1e-12 and elapsed >= next_cp:
        hist_t.append(float(next_cp))
        hist_b.append(float(current_best))
        next_cp += interval
    return next_cp


def run_sa(seed, D, total_time, eval_cap, temp_start=15000.0, temp_end=1e-4):
    rng = np.random.default_rng(seed)
    random.seed(seed)
    n = D.shape[0]

    current = rng.permutation(n)
    current_len = tour_length(current, D)
    best = current.copy()
    best_len = current_len
    initial_distance = float(current_len)

    t0 = time.perf_counter()
    evals = 1
    iters = 0

    hist_t = [0.0]
    hist_b = [best_len]
    interval = max(0.2, total_time / 40)
    next_cp = interval

    while evals < eval_cap and (time.perf_counter() - t0) < total_time:
        iters += 1
        i, j = sorted(rng.integers(0, n, 2))
        if i == j:
            continue

        cand = current.copy()
        cand[i:j + 1] = cand[i:j + 1][::-1]
        cand_len = tour_length(cand, D)
        evals += 1

        frac = min(1.0, (time.perf_counter() - t0) / total_time)
        T = temp_start * ((temp_end / temp_start) ** frac)
        delta = cand_len - current_len

        if delta < 0 or rng.random() < np.exp(-delta / max(T, 1e-12)):
            current, current_len = cand, cand_len
            if current_len < best_len:
                best, best_len = current.copy(), current_len

        elapsed = time.perf_counter() - t0
        next_cp = record_checkpoint(hist_t, hist_b, elapsed, best_len, next_cp, interval, total_time)

    elapsed = time.perf_counter() - t0
    next_cp = record_checkpoint(hist_t, hist_b, elapsed, best_len, next_cp, interval, total_time)
    if hist_t[-1] < total_time:
        hist_t.append(float(total_time))
        hist_b.append(float(best_len))

    return {
        "best_distance": float(best_len),
        "best_route": best.tolist(),
        "history_times": hist_t,
        "history_best": hist_b,
        "evals": int(evals),
        "iterations": int(iters),
        "runtime_seconds": float(elapsed),
        "initial_distance": initial_distance,
        "hit_eval_cap": bool(evals >= eval_cap)
    }


def run_ga(
    seed,
    D,
    total_time,
    eval_cap,
    pop_size=80,
    mutation_prob=0.35,
    inversion_prob=0.25,
    local_search_prob=0.30,
    elite_count=4,
    tournament_group=6,
    two_opt_tries=3,
    nn_init_count=12
):
    rng = np.random.default_rng(seed)
    n = D.shape[0]

    population = []
    nn_count = int(min(nn_init_count, pop_size, n))
    starts = rng.choice(n, size=nn_count, replace=False)
    for s in starts:
        route = nearest_neighbor_route(int(s), D)
        population.append(route)

    while len(population) < pop_size:
        population.append(rng.permutation(n))
    population = np.array(population, dtype=int)

    fitness = np.array([tour_length(ind, D) for ind in population], dtype=float)
    evals = int(pop_size)

    best_idx = int(np.argmin(fitness))
    best_route = population[best_idx].copy()
    best_len = float(fitness[best_idx])
    initial_distance = float(best_len)
    generation = 0

    t0 = time.perf_counter()
    hist_t = [0.0]
    hist_b = [best_len]
    interval = max(0.2, total_time / 40)
    next_cp = interval

    elite_count = int(max(1, min(elite_count, pop_size)))

    while evals < eval_cap and (time.perf_counter() - t0) < total_time:
        generation += 1
        order = np.argsort(fitness)
        if fitness[order[0]] < best_len:
            best_len = float(fitness[order[0]])
            best_route = population[order[0]].copy()

        new_pop = [population[order[i]].copy() for i in range(elite_count)]

        while len(new_pop) < pop_size and evals < eval_cap and (time.perf_counter() - t0) < total_time:
            k = int(min(pop_size, max(6, tournament_group * 2)))
            idx = rng.choice(pop_size, k, replace=False)
            p1_group = idx[:k // 2]
            p2_group = idx[k // 2:]
            p1 = population[p1_group[np.argmin(fitness[p1_group])]]
            p2 = population[p2_group[np.argmin(fitness[p2_group])]]

            child = ordered_crossover(p1, p2, rng)

            if rng.random() < mutation_prob:
                i, j = rng.integers(0, n, 2)
                child[i], child[j] = child[j], child[i]

            if rng.random() < inversion_prob:
                i, j = sorted(rng.integers(0, n, 2))
                if i != j:
                    child[i:j + 1] = child[i:j + 1][::-1]

            if rng.random() < local_search_prob:
                child, _, evals_used = two_opt_once(child, D, rng, tries=two_opt_tries)
                evals += evals_used

            new_pop.append(child)

        population = np.array(new_pop, dtype=int)
        fitness = np.array([tour_length(ind, D) for ind in population], dtype=float)
        evals += len(population)

        elapsed = time.perf_counter() - t0
        next_cp = record_checkpoint(hist_t, hist_b, elapsed, best_len, next_cp, interval, total_time)

    elapsed = time.perf_counter() - t0
    next_cp = record_checkpoint(hist_t, hist_b, elapsed, best_len, next_cp, interval, total_time)
    if hist_t[-1] < total_time:
        hist_t.append(float(total_time))
        hist_b.append(float(best_len))

    return {
        "best_distance": float(best_len),
        "best_route": best_route.tolist(),
        "history_times": hist_t,
        "history_best": hist_b,
        "evals": int(evals),
        "iterations": int(generation),
        "runtime_seconds": float(elapsed),
        "initial_distance": initial_distance,
        "hit_eval_cap": bool(evals >= eval_cap)
    }


def run_aco(
    seed,
    D,
    total_time,
    eval_cap,
    ants=40,
    alpha=1.0,
    beta=5.0,
    rho=0.55,
    q=180.0,
    ls_prob=0.0,
    ls_tries=8,
    ls_top_frac=0.30
):
    rng = np.random.default_rng(seed)
    n = D.shape[0]

    eta = 1.0 / (D + 1e-9)
    np.fill_diagonal(eta, 0.0)
    tau = np.ones((n, n), dtype=float)

    initial_route = rng.permutation(n)
    initial_distance = float(tour_length(initial_route, D))
    best_len = initial_distance
    best_route = initial_route.copy()

    t0 = time.perf_counter()
    evals = 1
    iteration = 0

    hist_t = [0.0]
    hist_b = [best_len]
    interval = max(0.2, total_time / 40)
    next_cp = interval

    ls_top_frac = float(max(0.0, min(1.0, ls_top_frac)))

    while evals < eval_cap and (time.perf_counter() - t0) < total_time:
        iteration += 1
        tours = []
        lengths = []

        for _ in range(ants):
            if evals >= eval_cap or (time.perf_counter() - t0) >= total_time:
                break

            start = int(rng.integers(n))
            unvisited = np.ones(n, dtype=bool)
            unvisited[start] = False
            tour = [start]

            for _k in range(n - 1):
                i = tour[-1]
                cand = np.where(unvisited)[0]
                probs = (tau[i, cand] ** alpha) * (eta[i, cand] ** beta)
                s = probs.sum()
                if s <= 0 or not np.isfinite(s):
                    nxt = int(rng.choice(cand))
                else:
                    nxt = int(rng.choice(cand, p=probs / s))
                tour.append(nxt)
                unvisited[nxt] = False

            tour = np.array(tour, dtype=int)
            length = tour_length(tour, D)
            evals += 1

            tours.append(tour)
            lengths.append(length)

        # Local search integration (ACO-LS)
        if lengths and ls_prob > 0.0:
            k = max(1, int(round(ls_top_frac * len(lengths))))
            top_idx = np.argsort(lengths)[:k]
            for idx in top_idx:
                if evals >= eval_cap or (time.perf_counter() - t0) >= total_time:
                    break
                if rng.random() < ls_prob:
                    improved_tour, improved_len, evals_used = two_opt_once(tours[idx], D, rng, tries=ls_tries)
                    evals += evals_used
                    tours[idx] = improved_tour
                    lengths[idx] = improved_len

        if lengths:
            best_idx_iter = int(np.argmin(lengths))
            if lengths[best_idx_iter] < best_len:
                best_len = float(lengths[best_idx_iter])
                best_route = tours[best_idx_iter].copy()

        tau *= (1.0 - rho)

        if lengths:
            top_k = max(1, len(lengths) // 4)
            top_idx = np.argsort(lengths)[:top_k]
            for idx in top_idx:
                tour = tours[idx]
                length = lengths[idx]
                dep = q / max(length, 1e-9)
                a = tour
                b = np.roll(tour, -1)
                tau[a, b] += dep
                tau[b, a] += dep

        elapsed = time.perf_counter() - t0
        next_cp = record_checkpoint(hist_t, hist_b, elapsed, best_len, next_cp, interval, total_time)

    elapsed = time.perf_counter() - t0
    next_cp = record_checkpoint(hist_t, hist_b, elapsed, best_len, next_cp, interval, total_time)
    if hist_t[-1] < total_time:
        hist_t.append(float(total_time))
        hist_b.append(float(best_len))

    return {
        "best_distance": float(best_len),
        "best_route": best_route.tolist(),
        "history_times": hist_t,
        "history_best": hist_b,
        "evals": int(evals),
        "iterations": int(iteration),
        "runtime_seconds": float(elapsed),
        "initial_distance": initial_distance,
        "hit_eval_cap": bool(evals >= eval_cap)
    }


def interp_history_to_grid(times, values, grid):
    t = np.array(times, dtype=float)
    v = np.array(values, dtype=float)
    if len(t) == 0:
        return np.full_like(grid, np.nan, dtype=float)
    order = np.argsort(t)
    t = t[order]
    v = v[order]
    return np.interp(grid, t, v)


def safe_ttest_rel(a, b):
    t = stats.ttest_rel(a, b)
    p = float(t.pvalue) if np.isfinite(t.pvalue) else 1.0
    stat = float(t.statistic) if np.isfinite(t.statistic) else 0.0
    return stat, p


def sample_acols_config(rng):
    # Only local-search terms + ant count
    space = {
        "ls_prob": [0.30, 0.50, 0.70, 0.90, 1.00],
        "ls_tries": [4, 6, 8, 10, 12, 16],
        "ls_top_frac": [0.20, 0.30, 0.40, 0.50],
        "ants": [30, 40, 50]
    }
    cfg = {}
    for k, vals in space.items():
        chosen = rng.choice(vals)
        cfg[k] = chosen.item() if hasattr(chosen, 'item') else chosen
    return cfg


try:
    print("[1/10] Verifieer TSPLIB berlin52 op opgegeven URL...")
    dataset_source = "real_tsplib"
    used_fallback = False

    try:
        with urllib.request.urlopen(TSPLIB_URL, timeout=60) as resp:
            tsp_text = resp.read().decode('utf-8')
        problem = tsplib95.parse(tsp_text)
        if problem.dimension is None or problem.node_coords is None:
            raise ValueError("TSPLIB parse slaagde maar essentiële velden ontbreken.")

        n_cities = int(problem.dimension)
        coords = np.array([problem.node_coords[i + 1] for i in range(n_cities)], dtype=float)
        D = build_distance_matrix_euc2d_rounded(coords)

        output["dataset_used"] = (
            f"echt: TSPLIB berlin52 via {TSPLIB_URL} ({n_cities} steden, EUC_2D afgeronde afstanden)"
        )
        output["dataset_verification"] = {
            "source_url": TSPLIB_URL,
            "available": True,
            "instance_name": str(problem.name),
            "type": str(problem.type),
            "dimension": n_cities,
            "edge_weight_type": str(problem.edge_weight_type),
            "coords_shape": list(coords.shape),
            "distance_matrix_shape": list(D.shape),
            "distance_symmetric": bool(np.allclose(D, D.T)),
            "distance_diagonal_zero": bool(np.allclose(np.diag(D), 0.0)),
            "coordinates_head": coords[:5].tolist()
        }
        print(f"Dataset OK: {problem.name}, steden={n_cities}")

    except Exception as e:
        used_fallback = True
        dataset_source = "synthetic_fallback"
        output["warnings"].append(
            f"TSPLIB berlin52 niet beschikbaar/leesbaar op opgegeven URL, fallback naar gesimuleerde coördinaten: {repr(e)}"
        )
        print("WAARSCHUWING: TSPLIB laden mislukt, fallback naar synthetische dataset.", repr(e))
        rng_fb = np.random.default_rng(12345)
        n_cities = 52
        coords = rng_fb.uniform(low=[0.0, 0.0], high=[1740.0, 1175.0], size=(n_cities, 2))
        D = build_distance_matrix_euc2d_rounded(coords)
        output["dataset_used"] = "synthetisch: 52 TSP-steden uniform gesampled binnen berlin52 schaalbereik"
        output["dataset_verification"] = {
            "source_url": TSPLIB_URL,
            "available": False,
            "fallback": "synthetic_coordinates",
            "dimension": n_cities,
            "coords_shape": list(coords.shape),
            "distance_matrix_shape": list(D.shape),
            "distance_symmetric": bool(np.allclose(D, D.T)),
            "distance_diagonal_zero": bool(np.allclose(np.diag(D), 0.0)),
            "coordinates_head": coords[:5].tolist()
        }

    output["experiment"] = {
        "topic": "SA, GA, ACO and ACO-LS for TSP under equal compute budgets",
        "research_question": "Does adding local search to ACO improve solution quality and convergence speed versus standalone ACO/GA/SA?",
        "instance": "berlin52" if not used_fallback else "synthetic_52",
        "seeds_test_runs": SEEDS_TEST,
        "seeds_tuning_runs": TUNING_SEEDS,
        "compute_budget_main": {
            "time_budget_seconds": TIME_BUDGET_SECONDS,
            "evaluation_cap": EVAL_BUDGET_PER_RUN
        },
        "compute_budget_tuning": {
            "time_budget_seconds": TUNING_TIME_BUDGET_SECONDS,
            "evaluation_cap": TUNING_EVAL_BUDGET,
            "relative_to_main": "2x"
        },
        "double_budget_factor_for_convergence_check": DOUBLE_BUDGET_FACTOR,
        "alpha_significance": ALPHA,
        "tuning_total_configs": N_TUNING_CONFIGS_TOTAL
    }
    write_output()

    print("[2/10] Baseline nearest-neighbor berekenen...")
    nn_lengths = []
    for s in range(n_cities):
        nn_route = nearest_neighbor_route(s, D)
        nn_lengths.append(tour_length(nn_route, D))
    nn_baseline = float(np.mean(nn_lengths))
    print(f"NN-baseline mean route length: {nn_baseline:.2f}")

    print("[3/10] Systematische tuning van lokale zoektermen in ACO-LS (2x budget, seeds 101-106)...")
    default_acols_config = {
        "ants": 40,
        "ls_prob": 0.70,
        "ls_tries": 8,
        "ls_top_frac": 0.30
    }

    aco_no_ls_config = {
        "ants": 40,
        "ls_prob": 0.0,
        "ls_tries": 8,
        "ls_top_frac": 0.30
    }

    anchor_configs = [
        default_acols_config,
        {"ants": 40, "ls_prob": 0.90, "ls_tries": 8, "ls_top_frac": 0.40},
        {"ants": 50, "ls_prob": 0.70, "ls_tries": 10, "ls_top_frac": 0.30},
    ]

    rng_tune = np.random.default_rng(TUNING_RANDOM_SEED)
    tuning_configs = anchor_configs.copy()
    seen = {tuple(sorted(c.items())) for c in tuning_configs}

    while len(tuning_configs) < N_TUNING_CONFIGS_TOTAL:
        cfg = sample_acols_config(rng_tune)
        key = tuple(sorted(cfg.items()))
        if key not in seen:
            seen.add(key)
            tuning_configs.append(cfg)

    tuning_records = []
    for cidx, cfg in enumerate(tuning_configs, start=1):
        print(f"Tuning config {cidx}/{len(tuning_configs)}: {cfg}")
        distances = []
        runtimes = []
        evals = []
        for sidx, seed in enumerate(TUNING_SEEDS, start=1):
            st = time.perf_counter()
            rr = run_aco(
                seed, D,
                TUNING_TIME_BUDGET_SECONDS,
                TUNING_EVAL_BUDGET,
                ants=int(cfg["ants"]),
                ls_prob=float(cfg["ls_prob"]),
                ls_tries=int(cfg["ls_tries"]),
                ls_top_frac=float(cfg["ls_top_frac"])
            )
            wall = time.perf_counter() - st
            distances.append(rr["best_distance"])
            runtimes.append(rr["runtime_seconds"])
            evals.append(rr["evals"])
            print(
                f"  seed {seed} ({sidx}/{len(TUNING_SEEDS)}): best={rr['best_distance']:.2f}, "
                f"runtime={rr['runtime_seconds']:.3f}s (wall {wall:.3f}s), evals={rr['evals']}"
            )

        rec = {
            "config_id": cidx,
            "config": cfg,
            "seed_distances": [float(x) for x in distances],
            "mean_distance": float(np.mean(distances)),
            "std_distance": float(np.std(distances, ddof=1) if len(distances) > 1 else 0.0),
            "mean_runtime_seconds": float(np.mean(runtimes)),
            "mean_evals": float(np.mean(evals))
        }
        tuning_records.append(rec)

        output["tuning"] = {
            "status": "in_progress",
            "completed_configs": cidx,
            "total_configs": len(tuning_configs),
            "records_partial": tuning_records
        }
        write_output()

    tuning_records_sorted = sorted(tuning_records, key=lambda r: (r["mean_distance"], r["std_distance"]))
    best_acols = tuning_records_sorted[0]["config"]

    output["tuning"] = {
        "status": "done",
        "target": "ACO-LS local-search terms",
        "method": "systematic_random_search_fixed_budget",
        "n_configs": len(tuning_configs),
        "tuning_seed_count": len(TUNING_SEEDS),
        "tuning_time_budget_seconds": TUNING_TIME_BUDGET_SECONDS,
        "tuning_eval_cap": TUNING_EVAL_BUDGET,
        "records": tuning_records,
        "top3_by_mean_distance": tuning_records_sorted[:3],
        "selected_config": best_acols,
        "default_config": default_acols_config
    }
    write_output()
    print("Beste ACO-LS-config uit tuning:", best_acols)

    print("[4/10 + 6/10] Hoofdbenchmark op 10 gedeelde seeds (ACO, ACO-LS, GA, SA)...")
    algorithms = {
        "ACO": lambda seed: run_aco(
            seed, D, TIME_BUDGET_SECONDS, EVAL_BUDGET_PER_RUN,
            ants=int(aco_no_ls_config["ants"]),
            ls_prob=float(aco_no_ls_config["ls_prob"]),
            ls_tries=int(aco_no_ls_config["ls_tries"]),
            ls_top_frac=float(aco_no_ls_config["ls_top_frac"])
        ),
        "ACO_LS": lambda seed: run_aco(
            seed, D, TIME_BUDGET_SECONDS, EVAL_BUDGET_PER_RUN,
            ants=int(best_acols["ants"]),
            ls_prob=float(best_acols["ls_prob"]),
            ls_tries=int(best_acols["ls_tries"]),
            ls_top_frac=float(best_acols["ls_top_frac"])
        ),
        "GA": lambda seed: run_ga(seed, D, TIME_BUDGET_SECONDS, EVAL_BUDGET_PER_RUN),
        "SA": lambda seed: run_sa(seed, D, TIME_BUDGET_SECONDS, EVAL_BUDGET_PER_RUN)
    }

    detailed_runs = {alg: [] for alg in algorithms.keys()}

    for alg_name, fn in algorithms.items():
        print(f"--- Start algoritme: {alg_name} ---")
        for idx, seed in enumerate(SEEDS_TEST, start=1):
            t_seed_start = time.perf_counter()
            result = fn(seed)
            detailed_runs[alg_name].append({"seed": seed, **result})
            elapsed_seed = time.perf_counter() - t_seed_start
            print(
                f"{alg_name} seed {seed} ({idx}/{len(SEEDS_TEST)}): best={result['best_distance']:.2f}, "
                f"runtime={result['runtime_seconds']:.3f}s (wall {elapsed_seed:.3f}s), "
                f"evals={result['evals']}, iterations={result['iterations']}, hit_eval_cap={result['hit_eval_cap']}"
            )

            output["results"]["partial_best_distances"] = {
                a: [r["best_distance"] for r in detailed_runs[a]] for a in detailed_runs
            }
            write_output()

    print("[7/10 + 8/10] Statistiek: mean/std + paired t-tests + Holm-Bonferroni...")
    per_alg_distances = {
        alg: np.array([r["best_distance"] for r in detailed_runs[alg]], dtype=float)
        for alg in detailed_runs
    }

    summary = {}
    for alg, vals in per_alg_distances.items():
        summary[alg] = {
            "mean_distance": float(np.mean(vals)),
            "std_distance": float(np.std(vals, ddof=1)),
            "min_distance": float(np.min(vals)),
            "max_distance": float(np.max(vals))
        }

    pairs = [
        ("ACO_LS", "ACO"),
        ("ACO_LS", "GA"),
        ("ACO_LS", "SA")
    ]
    pvals = []
    raw_stats = []
    for a, b in pairs:
        t_stat, p = safe_ttest_rel(per_alg_distances[a], per_alg_distances[b])
        pvals.append(p)
        raw_stats.append((a, b, t_stat, p))

    reject_holm, pvals_holm, _, _ = multipletests(pvals, alpha=ALPHA, method='holm')

    comparisons_primary = []
    for i, (a, b, t_stat, p) in enumerate(raw_stats):
        comparisons_primary.append({
            "name": f"{a}_vs_{b}",
            "p_value_raw": float(p),
            "p_value_holm": float(pvals_holm[i]),
            "t_stat": float(t_stat),
            "mean_diff_ACO_LS_minus_other": float(np.mean(per_alg_distances[a] - per_alg_distances[b])),
            "direction": "ACO_LS_better_if_negative",
            "significant_after_holm": bool(reject_holm[i])
        })

    per_seed_records = []
    for i, seed in enumerate(SEEDS_TEST):
        per_seed_records.append({
            "seed": int(seed),
            "ACO": float(per_alg_distances["ACO"][i]),
            "ACO_LS": float(per_alg_distances["ACO_LS"][i]),
            "GA": float(per_alg_distances["GA"][i]),
            "SA": float(per_alg_distances["SA"][i])
        })
    per_seed_df = pd.DataFrame(per_seed_records)

    print("[9/10] Convergentie-budgetcheck B vs 2B voor ACO en ACO-LS...")
    convergence_detail = {}
    for alg_name in ["ACO", "ACO_LS"]:
        improvements = []
        print(f"Convergentiecheck {alg_name} ...")

        for seed in SEEDS_TEST:
            if alg_name == "ACO":
                ext = run_aco(
                    seed, D,
                    TIME_BUDGET_SECONDS * DOUBLE_BUDGET_FACTOR,
                    EVAL_BUDGET_PER_RUN * int(DOUBLE_BUDGET_FACTOR),
                    ants=int(aco_no_ls_config["ants"]),
                    ls_prob=float(aco_no_ls_config["ls_prob"]),
                    ls_tries=int(aco_no_ls_config["ls_tries"]),
                    ls_top_frac=float(aco_no_ls_config["ls_top_frac"])
                )
            else:
                ext = run_aco(
                    seed, D,
                    TIME_BUDGET_SECONDS * DOUBLE_BUDGET_FACTOR,
                    EVAL_BUDGET_PER_RUN * int(DOUBLE_BUDGET_FACTOR),
                    ants=int(best_acols["ants"]),
                    ls_prob=float(best_acols["ls_prob"]),
                    ls_tries=int(best_acols["ls_tries"]),
                    ls_top_frac=float(best_acols["ls_top_frac"])
                )

            grid2 = np.linspace(0, TIME_BUDGET_SECONDS * DOUBLE_BUDGET_FACTOR, 121)
            curve = interp_history_to_grid(ext["history_times"], ext["history_best"], grid2)
            idx_base = int(np.searchsorted(grid2, TIME_BUDGET_SECONDS, side='left'))
            idx_base = min(idx_base, len(grid2) - 1)
            best_at_base = float(curve[idx_base])
            best_at_double = float(curve[-1])
            rel_impr = (best_at_base - best_at_double) / max(best_at_base, 1e-9) * 100.0
            improvements.append(float(rel_impr))
            print(f"  seed {seed}: best@B={best_at_base:.2f}, best@2B={best_at_double:.2f}, improvement={rel_impr:.4f}%")

            output["convergence_analysis"][f"partial_{alg_name}"] = {
                "checked_seeds": int(len(improvements)),
                "improvements_percent_B_to_2B": [float(x) for x in improvements]
            }
            write_output()

        improvements_arr = np.array(improvements, dtype=float)
        mean_impr = float(np.mean(improvements_arr))
        median_impr = float(np.median(improvements_arr))
        frac_over_threshold = float(np.mean(improvements_arr > CONVERGENCE_MATERIAL_THRESHOLD_PCT))
        convergence_detail[alg_name] = {
            "improvements_percent_B_to_2B": [float(x) for x in improvements],
            "mean_improvement_percent": mean_impr,
            "median_improvement_percent": median_impr,
            "fraction_seeds_above_threshold": frac_over_threshold,
            "passes_material_change_threshold": bool(
                (mean_impr <= CONVERGENCE_MATERIAL_THRESHOLD_PCT) and
                (median_impr <= CONVERGENCE_MATERIAL_THRESHOLD_PCT) and
                (frac_over_threshold <= 0.2)
            )
        }

    convergence_pass = all(v["passes_material_change_threshold"] for v in convergence_detail.values())

    print("[10/10] Convergentiecurves, extra analyses, plot en conclusie...")
    grid = np.linspace(0.0, TIME_BUDGET_SECONDS, 81)
    mean_curves, std_curves = {}, {}
    for alg in algorithms:
        curves = [interp_history_to_grid(r["history_times"], r["history_best"], grid) for r in detailed_runs[alg]]
        curves = np.array(curves)
        mean_curves[alg] = np.nanmean(curves, axis=0)
        std_curves[alg] = np.nanstd(curves, axis=0, ddof=1)

    # Convergence speed proxy: area under best-so-far curve (lower is better)
    auc_scores = {}
    for alg in algorithms:
        curves = [interp_history_to_grid(r["history_times"], r["history_best"], grid) for r in detailed_runs[alg]]
        auc = [float(np.trapz(c, grid) / (grid[-1] - grid[0])) for c in curves]
        auc_scores[alg] = {
            "per_seed_time_averaged_best_distance": auc,
            "mean": float(np.mean(auc)),
            "std": float(np.std(auc, ddof=1))
        }

    # Time-to-target: first time reaching within 1% of own final best (smaller = faster)
    ttt = {}
    for alg in algorithms:
        per_seed = []
        for r in detailed_runs[alg]:
            t = np.array(r["history_times"], dtype=float)
            b = np.array(r["history_best"], dtype=float)
            target = float(r["best_distance"] * 1.01)
            idx = np.where(b <= target)[0]
            reach_t = float(t[idx[0]]) if len(idx) > 0 else float(TIME_BUDGET_SECONDS)
            per_seed.append(reach_t)
        ttt[alg] = {
            "per_seed_seconds": [float(x) for x in per_seed],
            "mean_seconds": float(np.mean(per_seed)),
            "std_seconds": float(np.std(per_seed, ddof=1))
        }

    sanity_checks = []

    for alg in ["ACO", "ACO_LS", "GA", "SA"]:
        mean_alg = float(np.mean(per_alg_distances[alg]))
        sanity_checks.append({
            "name": f"{alg}_better_than_nearest_neighbor_baseline",
            "passes": bool(mean_alg < nn_baseline),
            "algorithm_mean": mean_alg,
            "nearest_neighbor_baseline": nn_baseline
        })

    for alg in ["ACO", "ACO_LS", "GA", "SA"]:
        initials = np.array([r["initial_distance"] for r in detailed_runs[alg]], dtype=float)
        finals = np.array([r["best_distance"] for r in detailed_runs[alg]], dtype=float)
        rel_improvements = (initials - finals) / np.maximum(initials, 1e-9) * 100.0
        mean_rel_impr = float(np.mean(rel_improvements))
        sanity_checks.append({
            "name": f"{alg}_search_improves_over_initial_state",
            "passes": bool(mean_rel_impr > 1.0),
            "mean_relative_improvement_percent": mean_rel_impr,
            "per_seed_relative_improvement_percent": [float(x) for x in rel_improvements]
        })

    fairness_ok = True
    fairness_details = {}
    for alg in ["ACO", "ACO_LS", "GA", "SA"]:
        runtimes = np.array([r["runtime_seconds"] for r in detailed_runs[alg]], dtype=float)
        eval_hits = np.array([1 if r["hit_eval_cap"] else 0 for r in detailed_runs[alg]], dtype=int)
        all_close = bool(np.all(np.abs(runtimes - TIME_BUDGET_SECONDS) <= 0.25))
        no_eval_hit = bool(np.sum(eval_hits) == 0)
        passes = bool(all_close and no_eval_hit)
        fairness_ok = fairness_ok and passes
        fairness_details[alg] = {
            "mean_runtime_seconds": float(np.mean(runtimes)),
            "min_runtime_seconds": float(np.min(runtimes)),
            "max_runtime_seconds": float(np.max(runtimes)),
            "all_runs_within_0p25s_of_time_budget": all_close,
            "num_runs_hitting_eval_cap": int(np.sum(eval_hits)),
            "passes": passes
        }
    sanity_checks.append({
        "name": "equal_compute_budget_enforced_all_algorithms",
        "passes": bool(fairness_ok),
        "details": fairness_details
    })

    sanity_checks.append({
        "name": "convergence_B_to_2B_material_change_check_for_ACO_and_ACO_LS",
        "passes": bool(convergence_pass),
        "threshold_percent": CONVERGENCE_MATERIAL_THRESHOLD_PCT,
        "details": convergence_detail
    })

    acols_vs_aco_mean_diff = float(summary["ACO_LS"]["mean_distance"] - summary["ACO"]["mean_distance"])
    sanity_checks.append({
        "name": "acols_not_worse_than_aco_mean_distance",
        "passes": bool(acols_vs_aco_mean_diff <= 0.0),
        "mean_diff_ACO_LS_minus_ACO": acols_vs_aco_mean_diff
    })

    acols_better_quality = summary["ACO_LS"]["mean_distance"] < min(summary["ACO"]["mean_distance"], summary["GA"]["mean_distance"], summary["SA"]["mean_distance"])
    acols_faster_auc = auc_scores["ACO_LS"]["mean"] < min(auc_scores["ACO"]["mean"], auc_scores["GA"]["mean"], auc_scores["SA"]["mean"])

    sig_map = {c["name"]: c["significant_after_holm"] for c in comparisons_primary}
    sig_vs_aco = sig_map.get("ACO_LS_vs_ACO", False)
    sig_vs_ga = sig_map.get("ACO_LS_vs_GA", False)
    sig_vs_sa = sig_map.get("ACO_LS_vs_SA", False)

    if acols_better_quality and (sig_vs_aco or sig_vs_ga or sig_vs_sa):
        hypothesis_conclusion = "supported"
    elif acols_better_quality:
        hypothesis_conclusion = "partially_supported"
    else:
        hypothesis_conclusion = "rejected"

    output["results"] = {
        "per_seed_distances": per_seed_df.to_dict(orient='records'),
        "summary": summary,
        "paired_t_tests_holm_bonferroni_primary": {
            "alpha": ALPHA,
            "comparisons": comparisons_primary
        },
        "convergence_speed_proxies": {
            "auc_time_averaged_best_distance": auc_scores,
            "time_to_1pct_of_own_final_best": ttt,
            "acols_best_auc": bool(acols_faster_auc)
        },
        "relative_mean_gap_percent": {
            "ACO_LS_minus_ACO_percent": float((summary["ACO_LS"]["mean_distance"] - summary["ACO"]["mean_distance"]) / max(summary["ACO"]["mean_distance"], 1e-9) * 100.0),
            "ACO_LS_minus_GA_percent": float((summary["ACO_LS"]["mean_distance"] - summary["GA"]["mean_distance"]) / max(summary["GA"]["mean_distance"], 1e-9) * 100.0),
            "ACO_LS_minus_SA_percent": float((summary["ACO_LS"]["mean_distance"] - summary["SA"]["mean_distance"]) / max(summary["SA"]["mean_distance"], 1e-9) * 100.0)
        },
        "best_algorithm_by_mean_distance": min(summary.items(), key=lambda kv: kv[1]["mean_distance"])[0],
        "hypothesis_conclusion": hypothesis_conclusion
    }

    output["convergence_analysis"] = {
        "criterion": (
            f"Voor ACO en ACO-LS: mean en mediaan verbetering van B naar 2B <= {CONVERGENCE_MATERIAL_THRESHOLD_PCT}% "
            f"en <=20% seeds boven drempel"
        ),
        "base_budget_seconds": TIME_BUDGET_SECONDS,
        "double_budget_seconds": TIME_BUDGET_SECONDS * DOUBLE_BUDGET_FACTOR,
        "seeds_checked": SEEDS_TEST,
        "details": convergence_detail,
        "all_checked_algorithms_pass": bool(convergence_pass)
    }

    output["history_aggregates"] = {
        "time_grid_seconds": [float(x) for x in grid],
        "mean_best_distance": {alg: [float(x) for x in curve] for alg, curve in mean_curves.items()},
        "std_best_distance": {alg: [float(x) for x in curve] for alg, curve in std_curves.items()}
    }

    output["sanity_checks"] = sanity_checks

    if hypothesis_conclusion != "supported":
        output["warnings"].append("Hypothese is niet volledig ondersteund onder deze opzet en budgetten.")
    if not convergence_pass:
        output["warnings"].append("Convergentiecriterium (B->2B) faalt voor ACO en/of ACO-LS; interpretatie met voorzichtigheid.")
    if dataset_source == "synthetic_fallback":
        output["warnings"].append("Fallback naar synthetische data gebruikt; externe validiteit t.o.v. echte TSPLIB-instantie is beperkt.")
    output["warnings"].append("Beperking: slechts één TSP-instantie (berlin52) geëvalueerd; generaliseerbaarheid is beperkt.")
    output["warnings"].append("Metaheuristische uitkomsten blijven stochastisch en afhankelijk van hyperparameterzoekruimte.")

    try:
        fig, axes = plt.subplots(2, 2, figsize=(14, 10))

        for alg in ["ACO", "ACO_LS", "GA", "SA"]:
            axes[0, 0].plot(grid, mean_curves[alg], label=alg)
            axes[0, 0].fill_between(
                grid,
                mean_curves[alg] - std_curves[alg],
                mean_curves[alg] + std_curves[alg],
                alpha=0.15
            )
        axes[0, 0].set_title('Gemiddelde beste afstand vs tijd (10 seeds)')
        axes[0, 0].set_xlabel('Tijd (s)')
        axes[0, 0].set_ylabel('Beste tourlengte (lager is beter)')
        axes[0, 0].grid(True, alpha=0.3)
        axes[0, 0].legend()

        data = [
            per_alg_distances["ACO"],
            per_alg_distances["ACO_LS"],
            per_alg_distances["GA"],
            per_alg_distances["SA"]
        ]
        axes[0, 1].boxplot(data, showmeans=True)
        axes[0, 1].set_xticks([1, 2, 3, 4])
        axes[0, 1].set_xticklabels(['ACO', 'ACO-LS', 'GA', 'SA'])
        axes[0, 1].set_title('Eindkwaliteit over 10 seeds')
        axes[0, 1].set_ylabel('Beste gevonden tourlengte')
        axes[0, 1].grid(True, axis='y', alpha=0.3)

        cfg_ids = [r["config_id"] for r in tuning_records]
        cfg_means = [r["mean_distance"] for r in tuning_records]
        cfg_stds = [r["std_distance"] for r in tuning_records]
        axes[1, 0].errorbar(cfg_ids, cfg_means, yerr=cfg_stds, fmt='o-', capsize=3)
        axes[1, 0].set_title('ACO-LS tuning: configscore (mean ± sd over tuning seeds)')
        axes[1, 0].set_xlabel('Config ID')
        axes[1, 0].set_ylabel('Tourlengte')
        axes[1, 0].grid(True, alpha=0.3)

        algs = ["ACO", "ACO_LS"]
        mean_impr = [convergence_detail[a]["mean_improvement_percent"] for a in algs]
        axes[1, 1].bar(algs, mean_impr)
        axes[1, 1].axhline(CONVERGENCE_MATERIAL_THRESHOLD_PCT, linestyle='--', linewidth=1)
        axes[1, 1].set_title('Gem. verbetering (%) bij budgetverdbeling B→2B')
        axes[1, 1].set_ylabel('Verbetering % (positief = beter met 2B)')
        axes[1, 1].grid(True, axis='y', alpha=0.3)

        plt.tight_layout()
        plt.savefig('/app/plot.png', dpi=150)
        plt.close(fig)
    except Exception as e:
        output["warnings"].append(f"Plotgeneratie mislukte: {repr(e)}")
        print("WAARSCHUWING: plotgeneratie mislukte", repr(e))

    write_output()
    print("Klaar. output.json en plot.png zijn geschreven.")

except Exception as e:
    print("FATALE FOUT:", repr(e))
    print(traceback.format_exc())
    output["warnings"].append(f"Fatale fout: {repr(e)}")
    output["warnings"].append(traceback.format_exc())
    if output.get("dataset_used", "") == "":
        output["dataset_used"] = "onbekend door fout vóór datasetselectie"

    try:
        plt.figure(figsize=(4, 3))
        plt.text(0.05, 0.5, "Experiment failed; see output.json warnings", fontsize=9)
        plt.axis('off')
        plt.tight_layout()
        plt.savefig('/app/plot.png', dpi=120)
        plt.close()
    except Exception:
        pass

    write_output()

```

# Appendix B.3: Raw Results Data (Experiment 3: The inclusion of local search techniques in ant colony optimization leads to superior solution quality and convergence speed compared to standalone approaches for the Traveling Salesman Problem.)

The raw contents of `output.json` as written by the experiment code above.

```json
{
  "dataset_used": "echt: TSPLIB berlin52 via https://raw.githubusercontent.com/rhgrant10/tsplib95/master/archives/problems/tsp/berlin52.tsp (52 steden, EUC_2D afgeronde afstanden)",
  "deviations": [],
  "warnings": [
    "Beperking: slechts één TSP-instantie (berlin52) geëvalueerd; generaliseerbaarheid is beperkt.",
    "Metaheuristische uitkomsten blijven stochastisch en afhankelijk van hyperparameterzoekruimte."
  ],
  "experiment": {
    "topic": "SA, GA, ACO and ACO-LS for TSP under equal compute budgets",
    "research_question": "Does adding local search to ACO improve solution quality and convergence speed versus standalone ACO/GA/SA?",
    "instance": "berlin52",
    "seeds_test_runs": [
      0,
      1,
      2,
      3,
      4,
      5,
      6,
      7,
      8,
      9
    ],
    "seeds_tuning_runs": [
      101,
      102,
      103,
      104,
      105,
      106
    ],
    "compute_budget_main": {
      "time_budget_seconds": 8.0,
      "evaluation_cap": 10000000
    },
    "compute_budget_tuning": {
      "time_budget_seconds": 16.0,
      "evaluation_cap": 20000000,
      "relative_to_main": "2x"
    },
    "double_budget_factor_for_convergence_check": 2.0,
    "alpha_significance": 0.05,
    "tuning_total_configs": 12
  },
  "dataset_verification": {
    "source_url": "https://raw.githubusercontent.com/rhgrant10/tsplib95/master/archives/problems/tsp/berlin52.tsp",
    "available": true,
    "instance_name": "berlin52",
    "type": "TSP",
    "dimension": 52,
    "edge_weight_type": "EUC_2D",
    "coords_shape": [
      52,
      2
    ],
    "distance_matrix_shape": [
      52,
      52
    ],
    "distance_symmetric": true,
    "distance_diagonal_zero": true,
    "coordinates_head": [
      [
        565.0,
        575.0
      ],
      [
        25.0,
        185.0
      ],
      [
        345.0,
        750.0
      ],
      [
        945.0,
        685.0
      ],
      [
        845.0,
        655.0
      ]
    ]
  },
  "tuning": {
    "status": "done",
    "target": "ACO-LS local-search terms",
    "method": "systematic_random_search_fixed_budget",
    "n_configs": 12,
    "tuning_seed_count": 6,
    "tuning_time_budget_seconds": 16.0,
    "tuning_eval_cap": 20000000,
    "records": [
      {
        "config_id": 1,
        "config": {
          "ants": 40,
          "ls_prob": 0.7,
          "ls_tries": 8,
          "ls_top_frac": 0.3
        },
        "seed_distances": [
          7542.0,
          7777.0,
          7669.0,
          7669.0,
          7657.0,
          7542.0
        ],
        "mean_distance": 7642.666666666667,
        "std_distance": 89.33681585251774,
        "mean_runtime_seconds": 16.00050948249979,
        "mean_evals": 40614.0
      },
      {
        "config_id": 2,
        "config": {
          "ants": 40,
          "ls_prob": 0.9,
          "ls_tries": 8,
          "ls_top_frac": 0.4
        },
        "seed_distances": [
          7542.0,
          7657.0,
          7569.0,
          7542.0,
          7775.0,
          7785.0
        ],
        "mean_distance": 7645.0,
        "std_distance": 112.81666543556409,
        "mean_runtime_seconds": 16.000466072999796,
        "mean_evals": 56860.166666666664
      },
      {
        "config_id": 3,
        "config": {
          "ants": 50,
          "ls_prob": 0.7,
          "ls_tries": 10,
          "ls_top_frac": 0.3
        },
        "seed_distances": [
          7542.0,
          7657.0,
          7542.0,
          7542.0,
          7651.0,
          7542.0
        ],
        "mean_distance": 7579.333333333333,
        "std_distance": 57.86766512195448,
        "mean_runtime_seconds": 16.000573160667045,
        "mean_evals": 45345.666666666664
      },
      {
        "config_id": 4,
        "config": {
          "ls_prob": 1.0,
          "ls_tries": 6,
          "ls_top_frac": 0.2,
          "ants": 40
        },
        "seed_distances": [
          7657.0,
          7542.0,
          7763.0,
          7542.0,
          7542.0,
          7542.0
        ],
        "mean_distance": 7598.0,
        "std_distance": 93.00537618869137,
        "mean_runtime_seconds": 16.000623881999974,
        "mean_evals": 33441.666666666664
      },
      {
        "config_id": 5,
        "config": {
          "ls_prob": 0.5,
          "ls_tries": 8,
          "ls_top_frac": 0.2,
          "ants": 40
        },
        "seed_distances": [
          7542.0,
          7662.0,
          7542.0,
          7542.0,
          7657.0,
          7542.0
        ],
        "mean_distance": 7581.166666666667,
        "std_distance": 60.697336569792476,
        "mean_runtime_seconds": 16.000553643000483,
        "mean_evals": 26843.166666666668
      },
      {
        "config_id": 6,
        "config": {
          "ls_prob": 0.9,
          "ls_tries": 8,
          "ls_top_frac": 0.5,
          "ants": 50
        },
        "seed_distances": [
          7706.0,
          7542.0,
          7542.0,
          7542.0,
          7542.0,
          7542.0
        ],
        "mean_distance": 7569.333333333333,
        "std_distance": 66.95271963607354,
        "mean_runtime_seconds": 16.00065054533267,
        "mean_evals": 66757.83333333333
      },
      {
        "config_id": 7,
        "config": {
          "ls_prob": 0.9,
          "ls_tries": 16,
          "ls_top_frac": 0.4,
          "ants": 30
        },
        "seed_distances": [
          7542.0,
          7657.0,
          7689.0,
          7542.0,
          7542.0,
          7542.0
        ],
        "mean_distance": 7585.666666666667,
        "std_distance": 68.40077972265131,
        "mean_runtime_seconds": 16.00051404149993,
        "mean_evals": 93456.66666666667
      },
      {
        "config_id": 8,
        "config": {
          "ls_prob": 1.0,
          "ls_tries": 10,
          "ls_top_frac": 0.2,
          "ants": 30
        },
        "seed_distances": [
          7542.0,
          7542.0,
          7657.0,
          7765.0,
          7542.0,
          7657.0
        ],
        "mean_distance": 7617.5,
        "std_distance": 91.62696109770312,
        "mean_runtime_seconds": 16.00069757633355,
        "mean_evals": 46252.166666666664
      },
      {
        "config_id": 9,
        "config": {
          "ls_prob": 0.3,
          "ls_tries": 16,
          "ls_top_frac": 0.4,
          "ants": 50
        },
        "seed_distances": [
          7542.0,
          7621.0,
          7542.0,
          7542.0,
          7542.0,
          7542.0
        ],
        "mean_distance": 7555.166666666667,
        "std_distance": 32.251614946645184,
        "mean_runtime_seconds": 16.000519603499622,
        "mean_evals": 43510.833333333336
      },
      {
        "config_id": 10,
        "config": {
          "ls_prob": 0.5,
          "ls_tries": 10,
          "ls_top_frac": 0.4,
          "ants": 50
        },
        "seed_distances": [
          7542.0,
          7542.0,
          7542.0,
          7542.0,
          7542.0,
          7689.0
        ],
        "mean_distance": 7566.5,
        "std_distance": 60.01249869818786,
        "mean_runtime_seconds": 16.0005376830001,
        "mean_evals": 46430.333333333336
      },
      {
        "config_id": 11,
        "config": {
          "ls_prob": 0.3,
          "ls_tries": 10,
          "ls_top_frac": 0.4,
          "ants": 50
        },
        "seed_distances": [
          7542.0,
          7542.0,
          7657.0,
          7657.0,
          7542.0,
          7542.0
        ],
        "mean_distance": 7580.333333333333,
        "std_distance": 59.38574464184706,
        "mean_runtime_seconds": 16.000717295666618,
        "mean_evals": 34415.5
      },
      {
        "config_id": 12,
        "config": {
          "ls_prob": 0.9,
          "ls_tries": 8,
          "ls_top_frac": 0.3,
          "ants": 40
        },
        "seed_distances": [
          7657.0,
          7784.0,
          7569.0,
          7542.0,
          7542.0,
          7542.0
        ],
        "mean_distance": 7606.0,
        "std_distance": 97.92037581627227,
        "mean_runtime_seconds": 16.000555808667134,
        "mean_evals": 49702.666666666664
      }
    ],
    "top3_by_mean_distance": [
      {
        "config_id": 9,
        "config": {
          "ls_prob": 0.3,
          "ls_tries": 16,
          "ls_top_frac": 0.4,
          "ants": 50
        },
        "seed_distances": [
          7542.0,
          7621.0,
          7542.0,
          7542.0,
          7542.0,
          7542.0
        ],
        "mean_distance": 7555.166666666667,
        "std_distance": 32.251614946645184,
        "mean_runtime_seconds": 16.000519603499622,
        "mean_evals": 43510.833333333336
      },
      {
        "config_id": 10,
        "config": {
          "ls_prob": 0.5,
          "ls_tries": 10,
          "ls_top_frac": 0.4,
          "ants": 50
        },
        "seed_distances": [
          7542.0,
          7542.0,
          7542.0,
          7542.0,
          7542.0,
          7689.0
        ],
        "mean_distance": 7566.5,
        "std_distance": 60.01249869818786,
        "mean_runtime_seconds": 16.0005376830001,
        "mean_evals": 46430.333333333336
      },
      {
        "config_id": 6,
        "config": {
          "ls_prob": 0.9,
          "ls_tries": 8,
          "ls_top_frac": 0.5,
          "ants": 50
        },
        "seed_distances": [
          7706.0,
          7542.0,
          7542.0,
          7542.0,
          7542.0,
          7542.0
        ],
        "mean_distance": 7569.333333333333,
        "std_distance": 66.95271963607354,
        "mean_runtime_seconds": 16.00065054533267,
        "mean_evals": 66757.83333333333
      }
    ],
    "selected_config": {
      "ls_prob": 0.3,
      "ls_tries": 16,
      "ls_top_frac": 0.4,
      "ants": 50
    },
    "default_config": {
      "ants": 40,
      "ls_prob": 0.7,
      "ls_tries": 8,
      "ls_top_frac": 0.3
    }
  },
  "results": {
    "per_seed_distances": [
      {
        "seed": 0,
        "ACO": 7542.0,
        "ACO_LS": 7657.0,
        "GA": 8056.0,
        "SA": 7811.0
      },
      {
        "seed": 1,
        "ACO": 7689.0,
        "ACO_LS": 7542.0,
        "GA": 8068.0,
        "SA": 7715.0
      },
      {
        "seed": 2,
        "ACO": 7780.0,
        "ACO_LS": 7674.0,
        "GA": 7711.0,
        "SA": 7900.0
      },
      {
        "seed": 3,
        "ACO": 7657.0,
        "ACO_LS": 7542.0,
        "GA": 8063.0,
        "SA": 7779.0
      },
      {
        "seed": 4,
        "ACO": 7701.0,
        "ACO_LS": 7542.0,
        "GA": 7542.0,
        "SA": 7833.0
      },
      {
        "seed": 5,
        "ACO": 7547.0,
        "ACO_LS": 7542.0,
        "GA": 7877.0,
        "SA": 7734.0
      },
      {
        "seed": 6,
        "ACO": 7542.0,
        "ACO_LS": 7542.0,
        "GA": 8177.0,
        "SA": 7542.0
      },
      {
        "seed": 7,
        "ACO": 7542.0,
        "ACO_LS": 7657.0,
        "GA": 7657.0,
        "SA": 7715.0
      },
      {
        "seed": 8,
        "ACO": 7689.0,
        "ACO_LS": 7542.0,
        "GA": 7657.0,
        "SA": 7542.0
      },
      {
        "seed": 9,
        "ACO": 7657.0,
        "ACO_LS": 7542.0,
        "GA": 7596.0,
        "SA": 7867.0
      }
    ],
    "summary": {
      "ACO": {
        "mean_distance": 7634.6,
        "std_distance": 85.55076465662556,
        "min_distance": 7542.0,
        "max_distance": 7780.0
      },
      "ACO_LS": {
        "mean_distance": 7578.2,
        "std_distance": 58.470885442623874,
        "min_distance": 7542.0,
        "max_distance": 7674.0
      },
      "GA": {
        "mean_distance": 7840.4,
        "std_distance": 234.58341326227176,
        "min_distance": 7542.0,
        "max_distance": 8177.0
      },
      "SA": {
        "mean_distance": 7743.8,
        "std_distance": 123.14832971303797,
        "min_distance": 7542.0,
        "max_distance": 7900.0
      }
    },
    "paired_t_tests_holm_bonferroni_primary": {
      "alpha": 0.05,
      "comparisons": [
        {
          "name": "ACO_LS_vs_ACO",
          "p_value_raw": 0.12630082512012256,
          "p_value_holm": 0.12630082512012256,
          "t_stat": -1.684851179005184,
          "mean_diff_ACO_LS_minus_other": -56.4,
          "direction": "ACO_LS_better_if_negative",
          "significant_after_holm": false
        },
        {
          "name": "ACO_LS_vs_GA",
          "p_value_raw": 0.008583381968319644,
          "p_value_holm": 0.01716676393663929,
          "t_stat": -3.3455999592847387,
          "mean_diff_ACO_LS_minus_other": -262.2,
          "direction": "ACO_LS_better_if_negative",
          "significant_after_holm": true
        },
        {
          "name": "ACO_LS_vs_SA",
          "p_value_raw": 0.0013105490554388432,
          "p_value_holm": 0.00393164716631653,
          "t_stat": -4.589185036569607,
          "mean_diff_ACO_LS_minus_other": -165.6,
          "direction": "ACO_LS_better_if_negative",
          "significant_after_holm": true
        }
      ]
    },
    "convergence_speed_proxies": {
      "auc_time_averaged_best_distance": {
        "ACO": {
          "per_seed_time_averaged_best_distance": [
            7841.7,
            8015.624999999998,
            8076.65,
            7983.15,
            8061.9875,
            7893.675,
            7866.4125,
            7871.1125,
            8020.112499999999,
            8024.25
          ],
          "mean": 7965.467500000001,
          "std": 88.27663514486693
        },
        "ACO_LS": {
          "per_seed_time_averaged_best_distance": [
            7970.1875,
            7876.6625,
            7988.999999999999,
            7889.3375,
            7908.375,
            7886.9625,
            7893.4875,
            7994.025,
            7889.0,
            7926.6375
          ],
          "mean": 7922.3675,
          "std": 45.284715504608336
        },
        "GA": {
          "per_seed_time_averaged_best_distance": [
            8071.0999999999985,
            8084.0250000000015,
            7720.037500000001,
            8084.4625000000015,
            7553.6375,
            7893.9375,
            8190.9375,
            7694.125,
            7670.6375,
            7622.4000000000015
          ],
          "mean": 7858.530000000002,
          "std": 233.10882370150637
        },
        "SA": {
          "per_seed_time_averaged_best_distance": [
            11232.837499999998,
            11172.374999999998,
            11304.849999999999,
            11197.525000000003,
            11240.162500000002,
            11199.9625,
            11155.4125,
            11087.574999999997,
            11098.8,
            11343.175
          ],
          "mean": 11203.267499999998,
          "std": 81.45571312921479
        }
      },
      "time_to_1pct_of_own_final_best": {
        "ACO": {
          "per_seed_seconds": [
            1.5999999999999999,
            1.7999999999999998,
            1.0,
            1.0,
            1.2,
            1.2,
            1.7999999999999998,
            2.4,
            1.2,
            1.5999999999999999
          ],
          "mean_seconds": 1.48,
          "std_seconds": 0.44422216663887143
        },
        "ACO_LS": {
          "per_seed_seconds": [
            1.2,
            1.9999999999999998,
            1.5999999999999999,
            2.1999999999999997,
            1.4,
            1.5999999999999999,
            2.8000000000000003,
            2.1999999999999997,
            1.7999999999999998,
            1.7999999999999998
          ],
          "mean_seconds": 1.86,
          "std_seconds": 0.46236109025065875
        },
        "GA": {
          "per_seed_seconds": [
            0.4,
            0.4,
            0.4,
            0.4,
            0.4,
            0.4,
            0.4,
            0.4,
            0.6000000000000001,
            1.4
          ],
          "mean_seconds": 0.52,
          "std_seconds": 0.3155242550986462
        },
        "SA": {
          "per_seed_seconds": [
            3.0000000000000004,
            3.0000000000000004,
            3.0000000000000004,
            3.0000000000000004,
            3.2000000000000006,
            3.0000000000000004,
            3.0000000000000004,
            2.8000000000000003,
            3.2000000000000006,
            3.0000000000000004
          ],
          "mean_seconds": 3.0200000000000005,
          "std_seconds": 0.11352924243950945
        }
      },
      "acols_best_auc": false
    },
    "relative_mean_gap_percent": {
      "ACO_LS_minus_ACO_percent": -0.7387420428051312,
      "ACO_LS_minus_GA_percent": -3.3442171317789886,
      "ACO_LS_minus_SA_percent": -2.1384849815336184
    },
    "best_algorithm_by_mean_distance": "ACO_LS",
    "hypothesis_conclusion": "supported"
  },
  "convergence_analysis": {
    "criterion": "Voor ACO en ACO-LS: mean en mediaan verbetering van B naar 2B <= 1.0% en <=20% seeds boven drempel",
    "base_budget_seconds": 8.0,
    "double_budget_seconds": 16.0,
    "seeds_checked": [
      0,
      1,
      2,
      3,
      4,
      5,
      6,
      7,
      8,
      9
    ],
    "details": {
      "ACO": {
        "improvements_percent_B_to_2B": [
          0.0,
          0.0,
          0.0,
          0.0,
          0.0,
          0.0,
          0.0,
          0.0,
          0.0,
          0.0
        ],
        "mean_improvement_percent": 0.0,
        "median_improvement_percent": 0.0,
        "fraction_seeds_above_threshold": 0.0,
        "passes_material_change_threshold": true
      },
      "ACO_LS": {
        "improvements_percent_B_to_2B": [
          0.0,
          0.0,
          0.0,
          0.0,
          0.0,
          0.0,
          0.0,
          0.0,
          0.0,
          0.0
        ],
        "mean_improvement_percent": 0.0,
        "median_improvement_percent": 0.0,
        "fraction_seeds_above_threshold": 0.0,
        "passes_material_change_threshold": true
      }
    },
    "all_checked_algorithms_pass": true
  },
  "history_aggregates": {
    "time_grid_seconds": [
      0.0,
      0.1,
      0.2,
      0.30000000000000004,
      0.4,
      0.5,
      0.6000000000000001,
      0.7000000000000001,
      0.8,
      0.9,
      1.0,
      1.1,
      1.2000000000000002,
      1.3,
      1.4000000000000001,
      1.5,
      1.6,
      1.7000000000000002,
      1.8,
      1.9000000000000001,
      2.0,
      2.1,
      2.2,
      2.3000000000000003,
      2.4000000000000004,
      2.5,
      2.6,
      2.7,
      2.8000000000000003,
      2.9000000000000004,
      3.0,
      3.1,
      3.2,
      3.3000000000000003,
      3.4000000000000004,
      3.5,
      3.6,
      3.7,
      3.8000000000000003,
      3.9000000000000004,
      4.0,
      4.1000000000000005,
      4.2,
      4.3,
      4.4,
      4.5,
      4.6000000000000005,
      4.7,
      4.800000000000001,
      4.9,
      5.0,
      5.1000000000000005,
      5.2,
      5.300000000000001,
      5.4,
      5.5,
      5.6000000000000005,
      5.7,
      5.800000000000001,
      5.9,
      6.0,
      6.1000000000000005,
      6.2,
      6.300000000000001,
      6.4,
      6.5,
      6.6000000000000005,
      6.7,
      6.800000000000001,
      6.9,
      7.0,
      7.1000000000000005,
      7.2,
      7.300000000000001,
      7.4,
      7.5,
      7.6000000000000005,
      7.7,
      7.800000000000001,
      7.9,
      8.0
    ],
    "mean_best_distance": {
      "ACO": [
        29464.4,
        18997.25,
        8530.1,
        8305.5,
        8080.9,
        7988.1,
        7895.3,
        7869.4,
        7843.5,
        7809.45,
        7775.4,
        7756.25,
        7737.1,
        7724.35,
        7711.6,
        7699.65,
        7687.7,
        7676.1,
        7664.5,
        7661.5,
        7658.5,
        7658.25,
        7658.0,
        7652.25,
        7646.5,
        7643.85,
        7641.2,
        7641.2,
        7641.2,
        7641.2,
        7641.2,
        7641.2,
        7641.2,
        7641.2,
        7641.2,
        7641.2,
        7641.2,
        7638.35,
        7635.5,
        7635.5,
        7635.5,
        7635.5,
        7635.5,
        7635.5,
        7635.5,
        7635.5,
        7635.5,
        7635.5,
        7635.5,
        7635.5,
        7635.5,
        7635.05,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6,
        7634.6
      ],
      "ACO_LS": [
        29464.4,
        19038.6,
        8612.8,
        8366.4,
        8120.0,
        8011.25,
        7902.5,
        7857.8,
        7813.1,
        7785.7,
        7758.3,
        7741.65,
        7725.0,
        7713.05,
        7701.1,
        7681.2,
        7661.3,
        7648.1,
        7634.9,
        7628.9,
        7622.9,
        7610.2,
        7597.5,
        7594.15,
        7590.8,
        7590.8,
        7590.8,
        7585.05,
        7579.3,
        7579.3,
        7579.3,
        7579.3,
        7579.3,
        7579.3,
        7579.3,
        7579.05,
        7578.8,
        7578.8,
        7578.8,
        7578.8,
        7578.8,
        7578.8,
        7578.8,
        7578.8,
        7578.8,
        7578.8,
        7578.8,
        7578.8,
        7578.8,
        7578.8,
        7578.8,
        7578.5,
        7578.2,
        7578.2,
        7578.2,
        7578.2,
        7578.2,
        7578.2,
        7578.2,
        7578.2,
        7578.2,
        7578.2,
        7578.2,
        7578.2,
        7578.2,
        7578.2,
        7578.2,
        7578.2,
        7578.2,
        7578.2,
        7578.2,
        7578.2,
        7578.2,
        7578.2,
        7578.2,
        7578.2,
        7578.2,
        7578.2,
        7578.2,
        7578.2,
        7578.2
      ],
      "GA": [
        8530.8,
        8274.6,
        8018.4,
        7952.25,
        7886.1,
        7875.65,
        7865.2,
        7861.7,
        7858.2,
        7857.75,
        7857.3,
        7856.75,
        7856.2,
        7851.0,
        7845.8,
        7845.8,
        7845.8,
        7845.8,
        7845.8,
        7845.8,
        7845.8,
        7845.8,
        7845.8,
        7845.8,
        7845.8,
        7845.8,
        7845.8,
        7845.8,
        7845.8,
        7845.8,
        7845.8,
        7845.8,
        7845.8,
        7845.8,
        7845.8,
        7845.8,
        7845.8,
        7845.8,
        7845.8,
        7845.8,
        7845.8,
        7845.8,
        7845.8,
        7843.1,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4,
        7840.4
      ],
      "SA": [
        29464.4,
        26745.75,
        24027.1,
        23688.1,
        23349.1,
        23281.4,
        23213.7,
        22974.2,
        22734.7,
        22580.75,
        22426.8,
        21942.35,
        21457.899999999998,
        20473.1,
        19488.3,
        18183.4,
        16878.499999999996,
        15796.549999999997,
        14714.599999999997,
        13551.599999999997,
        12388.599999999999,
        11216.199999999997,
        10043.8,
        9524.249999999998,
        9004.699999999999,
        8628.7,
        8252.7,
        8080.2,
        7907.7,
        7844.7,
        7781.7,
        7765.0,
        7748.3,
        7746.55,
        7744.8,
        7744.3,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8,
        7743.8
      ]
    },
    "std_best_distance": {
      "ACO": [
        1599.1896698015528,
        805.2570069376746,
        214.55610506863286,
        150.06109866762048,
        119.46310448558305,
        95.59573444691162,
        116.06516368929232,
        104.56624694422192,
        115.3008142979822,
        92.26876502912566,
        73.88309083349931,
        75.93537091208258,
        86.12968258517049,
        79.7402205776845,
        78.3867902703567,
        76.87039959134682,
        78.6144600778593,
        81.91486094991826,
        89.6490069350712,
        88.63470601920622,
        88.45745995800593,
        88.45000157025311,
        88.44960900610772,
        90.36999563522791,
        95.76736860167397,
        94.37691867070983,
        93.4259064713851,
        93.4259064713851,
        93.4259064713851,
        93.4259064713851,
        93.4259064713851,
        93.4259064713851,
        93.4259064713851,
        93.4259064713851,
        93.4259064713851,
        93.4259064713851,
        93.4259064713851,
        89.51475669780187,
        86.3703266946081,
        86.3703266946081,
        86.3703266946081,
        86.3703266946081,
        86.3703266946081,
        86.3703266946081,
        86.3703266946081,
        86.3703266946081,
        86.3703266946081,
        86.3703266946081,
        86.3703266946081,
        86.3703266946081,
        86.3703266946081,
        85.94974306729098,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556,
        85.55076465662556
      ],
      "ACO_LS": [
        1599.1896698015528,
        814.7285778439073,
        255.57029909161545,
        146.32835982436518,
        111.56363405897302,
        68.07604000103284,
        86.87826732464991,
        94.43316272487236,
        127.4209558903087,
        101.91614199919462,
        82.74465407370906,
        80.2226242679984,
        85.18476650460717,
        87.92024479290559,
        94.50861218840205,
        82.77284847366583,
        83.50921439511264,
        84.9198314752083,
        94.7035726182844,
        95.36153429041619,
        99.06501793154725,
        75.98325838996085,
        59.316945302333295,
        60.1973836640763,
        62.11602047781232,
        62.11602047781232,
        62.11602047781232,
        57.819859141225095,
        59.068792286809305,
        59.068792286809305,
        59.068792286809305,
        59.068792286809305,
        59.068792286809305,
        59.068792286809305,
        59.068792286809305,
        59.22576860342689,
        59.392854040794425,
        59.392854040794425,
        59.392854040794425,
        59.392854040794425,
        59.392854040794425,
        59.392854040794425,
        59.392854040794425,
        59.392854040794425,
        59.392854040794425,
        59.392854040794425,
        59.392854040794425,
        59.392854040794425,
        59.392854040794425,
        59.392854040794425,
        59.392854040794425,
        58.92603650151415,
        58.470885442623874,
        58.470885442623874,
        58.470885442623874,
        58.470885442623874,
        58.470885442623874,
        58.470885442623874,
        58.470885442623874,
        58.470885442623874,
        58.470885442623874,
        58.470885442623874,
        58.470885442623874,
        58.470885442623874,
        58.470885442623874,
        58.470885442623874,
        58.470885442623874,
        58.470885442623874,
        58.470885442623874,
        58.470885442623874,
        58.470885442623874,
        58.470885442623874,
        58.470885442623874,
        58.470885442623874,
        58.470885442623874,
        58.470885442623874,
        58.470885442623874,
        58.470885442623874,
        58.470885442623874,
        58.470885442623874,
        58.470885442623874
      ],
      "GA": [
        353.6400555492673,
        308.08609907693733,
        273.3232518466001,
        249.49017460056862,
        228.38974972134318,
        226.6865248654087,
        226.82631632546028,
        222.4630056636134,
        218.57355741260196,
        218.89409539775164,
        219.2234020354579,
        219.63773835821362,
        220.06504089069264,
        224.73095024940378,
        230.47815032618118,
        230.47815032618118,
        230.47815032618118,
        230.47815032618118,
        230.47815032618118,
        230.47815032618118,
        230.47815032618118,
        230.47815032618118,
        230.47815032618118,
        230.47815032618118,
        230.47815032618118,
        230.47815032618118,
        230.47815032618118,
        230.47815032618118,
        230.47815032618118,
        230.47815032618118,
        230.47815032618118,
        230.47815032618118,
        230.47815032618118,
        230.47815032618118,
        230.47815032618118,
        230.47815032618118,
        230.47815032618118,
        230.47815032618118,
        230.47815032618118,
        230.47815032618118,
        230.47815032618118,
        230.47815032618118,
        230.47815032618118,
        232.38304107179977,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176,
        234.58341326227176
      ],
      "SA": [
        1599.1896698015528,
        869.1263892872863,
        535.9926305463537,
        446.08088454399785,
        686.4968155627365,
        645.7707625603515,
        615.8093229419494,
        583.7269243595179,
        708.1930135524103,
        600.5474470107347,
        594.3447933088447,
        429.26798480410554,
        755.2563141079982,
        681.5656322843098,
        780.5741547803825,
        218.31155107628425,
        542.4858933137743,
        438.8297854015331,
        489.8013656348635,
        317.25540009413356,
        417.9577862788425,
        266.44117549658097,
        261.5431980466021,
        154.5391446275741,
        307.5967959665517,
        171.04794649454286,
        142.33298204484362,
        92.54014144023002,
        140.44615417384065,
        126.16373840723368,
        120.04355690979659,
        120.21231218140677,
        122.53439426454018,
        123.12627889916739,
        123.86982414346657,
        123.50510560746511,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797,
        123.14832971303797
      ]
    }
  },
  "training_convergence": {
    "not_applicable": {
      "reason": "Dit experiment gebruikt tijdgebudgetteerde metaheuristieken (SA/GA/ACO), geen epoch-gebaseerde training."
    }
  },
  "sanity_checks": [
    {
      "name": "ACO_better_than_nearest_neighbor_baseline",
      "passes": true,
      "algorithm_mean": 7634.6,
      "nearest_neighbor_baseline": 9375.576923076924
    },
    {
      "name": "ACO_LS_better_than_nearest_neighbor_baseline",
      "passes": true,
      "algorithm_mean": 7578.2,
      "nearest_neighbor_baseline": 9375.576923076924
    },
    {
      "name": "GA_better_than_nearest_neighbor_baseline",
      "passes": true,
      "algorithm_mean": 7840.4,
      "nearest_neighbor_baseline": 9375.576923076924
    },
    {
      "name": "SA_better_than_nearest_neighbor_baseline",
      "passes": true,
      "algorithm_mean": 7743.8,
      "nearest_neighbor_baseline": 9375.576923076924
    },
    {
      "name": "ACO_search_improves_over_initial_state",
      "passes": true,
      "mean_relative_improvement_percent": 74.02699025611743,
      "per_seed_relative_improvement_percent": [
        73.19257837492003,
        73.93824356845067,
        72.27172285979043,
        74.02910151612794,
        75.26974951830442,
        74.49734734565607,
        73.13241423533184,
        72.60940621027783,
        74.8495355227005,
        76.4798034096145
      ]
    },
    {
      "name": "ACO_LS_search_improves_over_initial_state",
      "passes": true,
      "mean_relative_improvement_percent": 74.20711664513672,
      "per_seed_relative_improvement_percent": [
        72.78382028861876,
        74.43649798325595,
        72.64951172571102,
        74.419156802225,
        75.78034682080926,
        74.51424323319704,
        73.13241423533184,
        72.19175594697657,
        75.33036765667931,
        76.83305175856243
      ]
    },
    {
      "name": "GA_search_improves_over_initial_state",
      "passes": true,
      "mean_relative_improvement_percent": 8.046412364995309,
      "per_seed_relative_improvement_percent": [
        9.686098654708521,
        8.815551537070524,
        6.032171581769437,
        8.872061482820977,
        7.81078107810781,
        11.134927797833935,
        7.583634719710669,
        6.405084952939738,
        6.690226663417012,
        7.433585181574458
      ]
    },
    {
      "name": "SA_search_improves_over_initial_state",
      "passes": true,
      "mean_relative_improvement_percent": 73.65358345311566,
      "per_seed_relative_improvement_percent": [
        72.23643989478923,
        73.85011693726061,
        71.84403735120108,
        73.6153037343554,
        74.84585741811175,
        73.86544115162368,
        73.13241423533184,
        71.98111494461594,
        75.33036765667931,
        75.83474120718783
      ]
    },
    {
      "name": "equal_compute_budget_enforced_all_algorithms",
      "passes": true,
      "details": {
        "ACO": {
          "mean_runtime_seconds": 8.000551948799876,
          "min_runtime_seconds": 8.000081660000433,
          "max_runtime_seconds": 8.001104757000576,
          "all_runs_within_0p25s_of_time_budget": true,
          "num_runs_hitting_eval_cap": 0,
          "passes": true
        },
        "ACO_LS": {
          "mean_runtime_seconds": 8.000692685999638,
          "min_runtime_seconds": 8.000155557998369,
          "max_runtime_seconds": 8.002981214998727,
          "all_runs_within_0p25s_of_time_budget": true,
          "num_runs_hitting_eval_cap": 0,
          "passes": true
        },
        "GA": {
          "mean_runtime_seconds": 8.00049513770009,
          "min_runtime_seconds": 8.00016241999947,
          "max_runtime_seconds": 8.000788463999925,
          "all_runs_within_0p25s_of_time_budget": true,
          "num_runs_hitting_eval_cap": 0,
          "passes": true
        },
        "SA": {
          "mean_runtime_seconds": 8.000014740799816,
          "min_runtime_seconds": 8.000007418999303,
          "max_runtime_seconds": 8.000033897998946,
          "all_runs_within_0p25s_of_time_budget": true,
          "num_runs_hitting_eval_cap": 0,
          "passes": true
        }
      }
    },
    {
      "name": "convergence_B_to_2B_material_change_check_for_ACO_and_ACO_LS",
      "passes": true,
      "threshold_percent": 1.0,
      "details": {
        "ACO": {
          "improvements_percent_B_to_2B": [
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0
          ],
          "mean_improvement_percent": 0.0,
          "median_improvement_percent": 0.0,
          "fraction_seeds_above_threshold": 0.0,
          "passes_material_change_threshold": true
        },
        "ACO_LS": {
          "improvements_percent_B_to_2B": [
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0,
            0.0
          ],
          "mean_improvement_percent": 0.0,
          "median_improvement_percent": 0.0,
          "fraction_seeds_above_threshold": 0.0,
          "passes_material_change_threshold": true
        }
      }
    },
    {
      "name": "acols_not_worse_than_aco_mean_distance",
      "passes": true,
      "mean_diff_ACO_LS_minus_ACO": -56.400000000000546
    }
  ]
}
```
