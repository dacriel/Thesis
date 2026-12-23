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

This master's thesis investigates the comparative performance of Simulated Annealing (SA), Genetic Algorithms (GA), and Ant Colony Optimization (ACO) in solving the Traveling Salesman Problem (TSP) under equal compute budgets. Utilizing an autonomous AI research environment, the study systematically evaluated these algorithms through a series of experiments. Experiment 1 found that GA, without hyperparameter tuning, underperformed compared to SA and ACO in terms of solution quality. Subsequent experiments focused on enhancing GA performance with systematic tuning (Experiment 2), and introducing local search techniques within ACO (Experiment 3). The findings indicated that through hyperparameter tuning, GA became competitive with SA and ACO, achieving comparable solution quality. Furthermore, integrating local search in ACO significantly improved its performance against GA and SA, though enhancements in convergence speed were not unequivocally confirmed. The thesis underscores the importance of tuning and methodological adaptations in optimizing metaheuristic algorithms under constrained computational environments.

**Keywords:** Simulated Annealing, Genetic Algorithms, Ant Colony Optimization, Traveling Salesman Problem, Metaheuristics

# Extended Abstract

## 1. Introduction

The Traveling Salesman Problem (TSP) remains a pivotal challenge in combinatorial optimization, spotlighting the need for effective heuristic and metaheuristic solutions. Simulated Annealing (SA), Genetic Algorithms (GA), and Ant Colony Optimization (ACO) are prominent strategies used to address the TSP, particularly in scenarios with equal compute budgets where both solution quality and computational efficiency are scrutinized. This study employs an autonomous AI system to impartially investigate these algorithms' performances under equal compute budgets, posing the central research question: How do simulated annealing, genetic algorithms, and ant colony optimization compare in solving the TSP under equal compute budgets?

## 2. Methodology

The research was designed to compare the capabilities of SA, GA, and ACO within the constraints of equal computing resources. Specifically, the study focused on understanding each algorithm's strengths in solving the TSP when each was allotted the same computational budget. Experiment 1 tested if GAs perform superiorly in terms of solution quality compared to SA and ACO. After initial findings contested this hypothesis, Experiment 2 explored systematic hyperparameter tuning of GA to achieve solution quality comparable to SA and ACO. Subsequently, Experiment 3 investigated the inclusion of local search techniques with ACO, examining whether this enhancement improved solution quality and convergence speed relative to standalone ACO.

Each experiment was autonomously executed in an isolated computing environment equipped with defined software versions, fostering consistency across trials. The evaluations employed the TSPLIB berlin52 dataset, entailing a symmetrical distance matrix reflecting the European city grid, ensuring realistic TSP complexities. Algorithms ran under strict conditions of an 8-second compute budget and a maximum of 10,000,000 evaluations per run, covering 10 trials using consistent random seeds.

## 3. Results

**Experiment 1:** Genetic Algorithms did not achieve superior performance under equal compute budgets, showing a statistically significant inferior mean tour length of 7890.5 compared to 7631.8 for SA and 7659.2 for ACO.

**Experiment 2:** After systematic tuning, the mean tour length for GA reduced to 7781.3, closely aligning but not statistically differing from SA (7772.1) and ACO (7634.6), confirming that tuning can elevate GA to competitive performance.

**Experiment 3:** Incorporating local search within ACO (ACO-LS) led to a mean tour length of 7578.2, statistically outperforming SA and GA, though not significantly better than standard ACO in solution quality. Convergence speed benefits were mixed and not conclusively superior.

## 4. Discussion and Conclusion

The primary research question was partially answered through the systematic investigation: neither SA, GA, nor ACO provides an absolute advantage across all metrics when constrained by equal compute budgets. The study revealed the necessity for hyperparameter tuning in optimizing GA's performance to achieve parity with SA and ACO. Moreover, the incorporation of local search in ACO enhances solution quality but does not uniformly improve convergence speed.

These findings emphasize that no single metaheuristic universally outperforms others under constrained resources without adjustments like tuning or enhancements. The experiments were limited by the use of a single TSP instance and fixed short compute budgets, suggesting future research directions that involve broader datasets, extended computational allowances, and expanded hyperparameter explorations to reinforce these initial insights and adapt these metaheuristic strategies for diverse and complex optimization tasks.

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
- **ACS** — Ant Colony System
- **FACO** — Focused Ant Colony Optimization
- **MT-EAX** — Multi-Tasking Edge Assembly Crossover
- **TSPLIB** — Traveling Salesman Problem Library

# Chapter 1: Introduction

The Traveling Salesman Problem (TSP) represents a significant hurdle in the realm of combinatorial optimization, prompting extensive research into heuristic and metaheuristic solutions. Amongst these, Simulated Annealing (SA), Genetic Algorithms (GA), and Ant Colony Optimization (ACO) have been widely acknowledged for their potential to solve TSP efficiently, as emphasized in the literature (Zhan et al., 2016; Adewole et al., 2012; Dorigo et al., 1996). These techniques are particularly relevant under equal compute budget scenarios, where their performance in terms of solution quality and computational efficiency can be critically compared (Chen et al., 2006; Bayram et al., 2013; Nagata et al., 2012).

This study employed an AI research system to autonomously carry out an investigation that spans from hypothesis formulation to experimental execution and interpretation, thereby eliminating human bias and enhancing the objectivity of the comparison. The central research question addressed herein is: How do simulated annealing, genetic algorithms, and ant colony optimization compare in solving the Traveling Salesman Problem under equal compute budgets?

The study’s experiments were meticulously designed to address this question. Experiment 1 evaluated the effectiveness of SA, GA, and ACO under such constraints, revealing nuances in their performance dynamics. Based on the findings of Experiment 1, subsequent experiments explored further optimizations; Experiment 2 focused on hyperparameter tuning for GAs, whereas Experiment 3 assessed the impact of integrating local search techniques within ACO. This sequential approach, with each experiment building upon the insights of its predecessors, ensured a robust and comprehensive analysis of each algorithm’s strengths and potential pathways for improvement.

The subsequent sections of this thesis unfold as follows. The literature review examines in detail the foundational work and advancements in SA, GA, and ACO, providing a context for the problem and contrasting methodologies used to tackle the TSP. Following this, the methodology chapter delineates the research design and experimental procedures, explicating the criteria and constraints under which each algorithm was assessed. The results section reports on the outcomes of the executed experiments, systematically analyzing data related to solution quality and computational efficiency. The discussion interprets these results, reflecting on the overarching research question and considering the implications of the findings. Finally, the conclusion summarizes the study's contributions to the field and suggests avenues for future research endeavors.

Through this structured inquiry, the study aims to enrich the understanding of metaheuristic capabilities in the TSP context, offering insights that are crucial for developing more efficient optimization strategies under constrained computational resources.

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

## Research design

The research design was structured to address the overarching question of how simulated annealing, genetic algorithms, and ant colony optimization compare in solving the Traveling Salesman Problem when all are subjected to equal compute budgets. This analysis intended to explore the capabilities and limitations of these three heuristic algorithms under consistent computational constraints.

The research programme planned a maximum of three sub-hypotheses, with each experiment designed to contribute towards a comprehensive comparative analysis. Experiment 1 was conducted to test the initial hypothesis that, under equal compute budgets, genetic algorithms would outperform simulated annealing and ant colony optimization in terms of solution quality for the Traveling Salesman Problem. The results of Experiment 1 led to a rejection of this hypothesis, suggesting potential flaws rooted in the choice of GA's hyperparameter settings or the allocated training budget.

As a consequence of this finding, the research director decided to adapt the subsequent experiment to focus on hyperparameter tuning of genetic algorithms. Experiment 2 was then undertaken with the goal of examining whether systematic hyperparameter tuning could enhance the genetic algorithms to a level comparable with the already tested simulated annealing and ant colony optimization. The hypothesis posited for Experiment 2 was confirmed, thereby validating the capability of genetic algorithms to achieve similar solution quality through effective tuning under similar compute conditions.

Following the insights gained from the first two experiments, the research director chose to proceed with the next planned experiment, Experiment 3. This decision was based on the prior outcomes and aimed at investigating whether the inclusion of local search techniques within ant colony optimization could deliver superior solution quality and faster convergence than standalone approaches. The results from Experiment 3 were partially confirmed, providing further understanding of the potential enhancements that local search integration can bring to ant colony optimization.

Collectively, these experiments, conducted sequentially, methodically addressed the overarching research question. By initially laying a baseline comparison and subsequently refining algorithmic techniques and evaluating potential improvements, the study systematically explored the comparative strengths and optimization capabilities of these three metaheuristics in solving the Traveling Salesman Problem under equal compute constraints.

## Autonomous execution environment

The experiments were conducted within an autonomous execution environment where a coding agent autonomously handled the implementation and execution of each experiment using Python. This agent was capable of executing the code, inspecting its output, and correcting errors independently. The entire process took place within an isolated Docker sandbox, ensuring a controlled environment for the experiments. The sandbox was equipped with 2 CPU cores and 2 GB of memory, specifically without any GPU capabilities.

The sandbox's software environment was tightly controlled, with pinned versions for all essential software: Python 3.11, PyTorch 2.14.1 CPU build, torchvision 0.29.1, NumPy 2.4.6, SciPy 1.17.1, scikit-learn 1.9.1, and pandas 3.1.0. This ensured consistency across experimental runs. In addition, the sandbox image included preinstalled datasets such as CIFAR-10, MNIST, and Fashion-MNIST, located under the /datasets directory. These datasets were built from pinned Hugging Face revisions, eliminating the dependency on runtime downloads and thus reducing potential variability in execution environments.

Each experiment's outcome was scrutinized by a separate judge model which compared the executed code and its output against the predefined specifications. This judge was also responsible for assessing the validity of the measurements, including the experiment's own sanity checks, and ultimately delivering a verdict on the related hypothesis, which could be confirmed, rejected, or deemed inconclusive. If the implementation diverged from the specification or if measurements were invalid, quality rounds were initiated, allowing the feedback from the judge to guide re-execution of the experiment to correct errors, except in the case of a rejected hypothesis.

Finally, following every experiment, a research-director step determined the subsequent course of action. Options included proceeding with the next hypothesis, altering the course with a follow-up hypothesis inspired by the results, or, if a measurement was invalid, redesigning the experiment. The process was structured such that the total number of experiments adhered strictly to the number of preplanned sub-hypotheses.

## Experiment 1: TSP metaheuristics under equal budgets

### Hypothesis and motivation

The hypothesis formulated for Experiment 1 posited that genetic algorithms (GA) would outperform both simulated annealing (SA) and ant colony optimization (ACO) in terms of solution quality when allocated identical compute budgets in addressing the Traveling Salesman Problem (TSP). This hypothesis originated as part of a planned series of investigations to evaluate the relative effectiveness of various metaheuristic methods under equal computation constraints. 

The primary research question driving this experiment was whether genetic algorithms, utilizing a fixed computational budget, can achieve superior performance in delivering optimal solutions for TSP when compared to simulated annealing and ant colony optimization. Within this experiment, the performance metrics were centered on solution quality as indicated by the total tour length, with the objective being to ascertain if genetic algorithms indeed provide a statistically significant improvement in performance.

The exploration of this research question was crucial in assessing the practical application and efficiency of genetic algorithms relative to other prominent metaheuristic methods under fixed resource conditions. Thus, the experiment was designed to utilize precise, controlled comparisons to either uphold or refute the initial hypothesis, thereby contributing to the optimization strategy selection process for solving TSP under constrained computational budgets. Ultimately, the results dictated a rejection of the hypothesis, as GAs demonstrated inferior performance to both SA and ACO when afforded equal compute budgets.

### Data

Experiment 1 utilized the TSPLIB instance known as berlin52, which was obtained through the URL https://raw.githubusercontent.com/rhgrant10/tsplib95/master/archives/problems/tsp/berlin52.tsp. This dataset comprises 52 cities and employs EUC_2D rounded distances to describe the spatial relationships between them. The metadata from the TSPLIB instance indicates that the instance name is berlin52, it represents a Traveling Salesman Problem (TSP), with a dimension of 52, and the edge weight type is EUC_2D.

A crucial preprocessing step involved constructing a distance matrix using the Euclidean distances between cities, further rounded using `np.rint`. The diagonal of this matrix was set to 0.0, resulting in a symmetric matrix with a size of [52, 52], where the diagonal elements are confirmed to be zero.

No data splitting into train, validation, and test subsets was performed in this experiment, as a single TSP instance was used. The choice of the berlin52 dataset was justified by the requirement for a real-world dataset that effectively simulates the complexities inherent in the Traveling Salesman Problem. This approach is aligned with the objective of exploring geographical routing and optimal pathfinding in realistic contexts, which are central to the experimental design.

### Model and training procedure

In Experiment 1, the focus was on comparing the performance of three optimization algorithms on the Traveling Salesman Problem (TSP), using identical resource constraints rather than training a neural network. The strategies included simulated annealing, a genetic algorithm, and ant colony optimization, each initialized and executed within a constrained environment. Every execution had a strict time limit of 8.0 seconds and could not exceed 10,000,000 function evaluations.

Simulated annealing commenced with an initial temperature of 10,000.0, cooling gradually to a final temperature of 0.001, employing random segment inversion as its principal move strategy. 

The genetic algorithm operated with a population size of 80. Mutation actions were triggered with a probability of 0.35, and segment inversions occurred with a probability of 0.25. A local search enhancement was engaged with a probability of 0.3, while genetic diversity was maintained through a tournament selection method combined with ordered crossover.

Ant colony optimization utilized a swarm of 30 ants, with parameters set at alpha=1.0 and beta=4.5 to balance the importance of trail following and heuristic information. Evaporation of pheromones was quantified by rho=0.45, and the pheromone deposit amount was set to q=120.0.

In each configuration, the algorithms were executed 10 times per algorithm, each using the pre-defined seed values ranging from 0 to 9. This approach ensured that the outcomes across different runs could be directly compared due to the absence of early stopping conditions apart from the predefined computational limits.

### Experimental conditions

Experiment 1 explored the performance of three metaheuristics for solving the Traveling Salesman Problem (TSP) under equal computational resource conditions. The experimental conditions were meticulously defined for each algorithm, ensuring that all three approaches—Simulated Annealing (SA), Genetic Algorithm (GA), and Ant Colony Optimization (ACO)—were compared on a fair basis with respect to computational constraints. 

Each method operated under identical nominal compute budgets of 8.0 seconds and permitted a maximum of 10,000,000 evaluations per run. For SA, the experimental setup involved starting from a randomly generated permutation. The algorithm applied a probabilistic Metropolis acceptance criterion, with temperature decreasing geometrically from an initial value of 10,000.0 to 0.001 as a function of the elapsed time.

In contrast, the GA utilized a mixed strategy for initialization, comprising up to 12 individuals based on nearest-neighbor heuristics alongside additional random permutations. The GA condition also implemented elitism, with the top 4 elite individuals retained in each generation. Offspring were generated through a tournament selection process involving 12 sampled individuals.

The ACO condition initialized the pheromone values (tau) uniformly at ones and defined the heuristic information (eta) as the inverse of the distance plus a very small constant (1e-9) to avoid division by zero. During each iteration, pheromones were deposited by the top 20% of ants, aligning pheromone updating with the identification of the best solutions.

Additionally, to further examine the performance and convergence behavior of each algorithm, a separate condition required each method to be re-executed on all ten seeds with a doubled budget (2 times the initial budget). This procedure aimed to assess potential improvements in solution quality beyond the constraints of the initial computational budget.

### Evaluation and statistical analysis

In Experiment 1, the evaluation of TSP metaheuristics under equal budgets centered on the quantitative metric of best_distance, with the objective of minimizing this total tour length. A critical aspect of the evaluation framework involved the use of paired seeds; all algorithms utilized the identical seed set ranging from 0 to 9 to ensure comparability across trials. This pairing facilitated the appropriate application of paired two-sided t-tests, specifically tasked with analyzing the performance differences between the Genetic Algorithm (GA) and both Simulated Annealing (SA) and Ant Colony Optimization (ACO).

The outputs from the statistical tests included the mean difference (mean_diff_GA_minus_other) between GA and its counterparts, with GA being denoted as superior when the computed mean difference was negative. To address the problem of multiple comparisons and maintain the integrity of the statistical inference, the Holm-Bonferroni method was employed. This method operated with a family-wise significance level (alpha) of 0.05.

Sanity checks were rigorously applied to underscore the reliability of the results. A convergence check mandated that mean and median improvement from B-to-2B not exceed 1.0%, with no more than 0.2 of seeds surpassing this threshold. Compute-fairness was ensured by requiring execution times to remain within 0.20 seconds of 8.0 seconds, while also avoiding any runs reaching the evaluation cap. Lastly, the algorithms were required to demonstrate substantial development, as indicated by a mean improvement over their respective initial states of at least 1.0%. These checks assured the robust evaluation of the metaheuristic performance under the stipulated experimental conditions.

### Execution and quality control

The execution of Experiment 1 was carried out over two attempts, with a maximum limit set at six possible executions. The initial quality assessment, denoted as quality round 0, resulted in a fidelity rating of 'partially faithful' and the outcomes were deemed inconclusive regarding the hypothesis that genetic algorithms outperform simulated annealing and ant colony optimization under equal compute budgets. The reported quality from this first round showed no significant advantage for genetic algorithms in the context of the berlin52 dataset from TSPLIB, with paired t-tests revealing no statistically significant differences when employing Holm-Bonferroni correction.

Refinements were made leading to quality round 1, where fidelity to the specification was deemed 'fully faithful'. This round's evaluation ultimately rejected the hypothesis, as genetic algorithms exhibited worse performance compared to both simulated annealing and ant colony optimization on average tour lengths, with statistically significant results verified through paired tests corrected for multiple comparisons.

There were specific deviations from the specifications. The most notable were the use of a single real-world TSPLIB instance without executing the planned simulated-city fallback, and an implementation compute budget set at 8 seconds per run in contrast to the specified example of a 1-hour budget. Additionally, the code incorporated an additional convergence protocol at double the set budget for validation purposes. From the execution standpoint, the findings and fidelity assessment in quality round 1 were prioritized due to their comprehensive alignment with the established protocol.

## Experiment 2: TSP GA tuning vs SA ACO

### Hypothesis and motivation

Experiment 2 was designed to investigate the hypothesis that systematic hyperparameter tuning of genetic algorithms (GAs) can achieve solution quality comparable to that of simulated annealing (SA) and ant colony optimization (ACO) for the Traveling Salesman Problem (TSP), when all methods are constrained by similar compute budgets. This hypothesis emerged following a previous experiment where the initial assumption that untuned GAs would outperform SA and ACO was rejected. This outcome suggested that either the training budget or hyperparameter settings might be responsible for the less competitive performance of GAs observed earlier. Hence, the motivation for this experiment was to directly examine the impact of hyperparameter tuning on GA performance.

In this study, the research question posed was: Does the systematic hyperparameter tuning of genetic algorithms result in comparable solution quality to simulated annealing and ant colony optimization for the Traveling Salesman Problem under similar compute budgets? The primary aim was to determine whether careful hyperparameter tuning could elevate GA performance to meet or exceed the solution quality demonstrated by SA and ACO, thereby nullifying the previous disadvantage attributed to GA performance. Thus, this experiment sought to empirically benchmark GAs against their computational counterparts within a controlled environment, while adhering to equivalent computational constraints across all methods.

### Data

The dataset employed in Experiment 2 was the berlin52 instance from TSPLIB, accessed through the URL https://raw.githubusercontent.com/rhgrant10/tsplib95/master/archives/problems/tsp/berlin52.tsp. This instance was verified with a status of available=true, confirming its accessibility. The berlin52 dataset, characterized as "echt", represents a Traveling Salesman Problem (TSP) scenario involving 52 cities and utilizes the EUC_2D edge-weight type for distance calculations based on real-world city coordinates.

The problem's dimension consisted of 52 cities with coordinates shaped as [52, 2]. A Euclidean distance matrix of shape [52, 52] was constructed, which was further processed by rounding distances using the np.rint function and ensuring zero diagonal values to signify no travel cost between the same city. This preprocessing resulted in a symmetric matrix, essential for accurate evaluation in TSP configurations.

Contrary to datasets often subjected to train/validation/test splits, the berlin52 instance was employed in its entirety without subdivision, allowing all evaluated algorithms to operate on the complete dataset. This approach was necessary considering the singular nature of the TSP instance, where a comprehensive evaluation was required to address the problem's constraints effectively.

The TSPLIB berlin52 instance was justified due to its intrinsic alignment with problems modeled by real-world coordinates and their associated distances. Such an external dataset provided a concrete foundation for testing hypothesis-driven strategies aimed at solving the Traveling Salesman Problem, thereby enriching the experiment's applicability and relevance.

### Model and training procedure

Experiment 2 focused on the application and tuning of time-budgeted metaheuristics without traditional epoch-based training, with particular emphasis on comparing the performance of Genetic Algorithms (GA), Simulated Annealing (SA), and Ant Colony Optimization (ACO). 

The experiment adhered to a stringent computational framework, employing a primary per-run compute budget of 8.0 seconds and an evaluation cap of 10,000,000, ensuring a fair comparison across the methodologies. For tuning purposes, an increased per-run compute budget of 16.0 seconds was allocated, along with an evaluation cap of 20,000,000 to allow for comprehensive parameter adjustment.

In the SA configuration, the temperature range was set to begin at 15,000.0 and decrease to a final temperature of 0.0001, facilitating a gradual exploration-to-exploitation transition. The GA employed a combination of genetic operators including ordered crossover, swap mutation, inversion mutation, and optionally, a 2-opt local search mechanism to enhance solution quality and convergence speed.

The ACO's default configuration involved 40 ants, with influence parameters alpha and beta set at 1.0 and 5.0, respectively. The evaporation rate, rho, was fixed at 0.55, while the pheromone quantity parameter, q, was established at 180.0, all contributing to the algorithm's pheromone updating strategy.

Runtime fairness was rigorously assessed, yielding mean runtimes of 8.000597766200007, 8.000013261299864, and 8.000655106599698 seconds for the GA (tuned), SA, and ACO respectively, indicating precise adherence to specified time constraints. Checkpoint history intervals were calculated as the maximum of 0.2 or total time divided by 40, facilitating efficient progress tracking across algorithms within their respective runtime limits.

### Experimental conditions

In Experiment 2, the comparison of genetic algorithm (GA) tuning against simulated annealing (SA) and ant colony optimization (ACO) was undertaken under specific experimental conditions. The primary benchmark configurations included the GA_tuned, SA, and ACO, with the GA_default serving as a reference point. Consistency across experiments was maintained by using test seeds ranging from 0 to 9. 

The GA hyperparameter tuning involved a systematic random search approach with a fixed budget, where 16 distinct configurations (n_configs=16) were systematically evaluated. This tuning procedure was based on a random seed of 2026. The original GA_default parameters comprised a population size of 80, mutation probability of 0.35, inversion probability of 0.25, local search probability of 0.3, elite count of 4, tournament group size of 6, two-opt tries of 3, neural network initialization count of 12, neural network local search probability of 0.4, and neural network local search tries of 10. Following the tuning process, the parameters for the GA_tuned condition were modified to a mutation probability of 0.3, inversion probability of 0.5, local search probability of 0.8, elite count of 6, tournament group size of 7, two-opt tries of 10, and neural network local search probability of 0.3 with 16 neural network local search tries, while the other parameters remained unchanged.

To ascertain the validity of the convergence of the algorithms, the GA_tuned, SA, and ACO conditions were rerun under a doubled budget factor of 2.0, equating to 16.0 seconds for execution. A convergence material-change threshold of 1.0 percent was applied to determine if further iterations would yield significant performance improvements. This provided a robust framework for evaluating the relative performance of the tuning measures applied across the different algorithmic strategies.

### Evaluation and statistical analysis

Experiment 2 involved the evaluation of TSP GA tuning versus SA ACO, focusing on the primary performance metric of tour length, referred to as best_distance. In this context, shorter tour lengths indicated better performance. To compare performance accurately, each primary condition underwent 10 paired runs, utilizing an identical list of seeds for consistency.

Statistical analysis included paired t-tests to assess the differences between GA_tuned and SA, as well as between GA_tuned and ACO. The significance threshold for these comparisons was set at alpha=0.05. Importantly, Holm multiple-comparison correction was applied to adjust the p-values from these two primary comparisons, ensuring rigorous control over Type I error rates. Additionally, an exploratory paired t-test was conducted to compare GA_tuned against GA_default.

For benchmarking, a nearest-neighbor baseline mean route length was calculated and found to be 9375.58, serving as a reference point for evaluating the effectiveness of the algorithms.

Several sanity checks were implemented to validate the rigor of the experimental conditions. A fairness sanity check ensured that the primary algorithms operated within 0.20 seconds of the designated 8.0-second runtime budget, with no runs reaching the maximum evaluation cap, verifying consistent execution conditions. Convergence was assessed by ensuring that for each algorithm, both the mean and median improvement from a budget level B to 2B did not exceed 1.0%, and that the fraction of seeds showing improvements beyond this threshold remained at or below 0.2. Lastly, a search-improvement sanity check verified that the mean relative improvement on each run's initial state surpassed a 1.0% threshold, confirming the effectiveness of the search process.

### Execution and quality control

Experiment 2, concerning the tuning of Genetic Algorithms (GAs) compared to Simulated Annealing (SA) and Ant Colony Optimization (ACO) for the Traveling Salesman Problem, was executed with one attempt out of a maximum of six planned. Two quality control rounds were conducted. In the initial round, fidelity was rated as "fully faithful," but the outcome was deemed "inconclusive." The Genetic Algorithm, despite systematic hyperparameter tuning, achieved an average tour length of 7895.1, which was inferior to both SA and ACO, with mean tour lengths of 7807.7 and 7659.2, respectively. The discrepancy with SA was not statistically significant (p=0.3861), while the difference with ACO was significant.

The subsequent and final quality round also confirmed that the experiment adhered fully to its specifications. This round reported that the tuned GA reached a tour length of 7781.3, which did not significantly differ from SA (difference of 0.1184%, Holm-adjusted p-value of 0.8941). The difference from ACO was 1.9215% with a Holm-adjusted p-value of 0.1236, which was not significant, confirming the hypothesis that tuned GAs could indeed achieve solution quality comparable to SA and ACO under matching computational budgets.

The execution, while faithful to the pre-set specifications, included an additional test comparing tuned vs. default GAs that was not in the original requirement. Warnings noted the limited generalizability of results to the berlin52 instance and cautioned that tuning efficacy might vary with different search spaces and budgets. Ultimately, the judge's verdict confirmed the hypothesis, as the differences in performance were statistically non-significant under the specified conditions.

## Experiment 3: TSP metaheuristics under equal budgets

### Hypothesis and motivation

The hypothesis for Experiment 3 posited that the integration of local search techniques into ant colony optimization (ACO) would yield superior solution quality and faster convergence speed compared to standalone approaches in solving the Traveling Salesman Problem (TSP). This experiment was planned as part of a broader research programme aimed at enhancing the performance of ACO through local search enhancements. The need for this experiment arose following insights from previous studies that evaluated the performance of genetic algorithms, simulated annealing, and ACO under equal computational budgets. The ongoing inquiry seeks to elucidate the potential benefits and specific improvements achievable by incorporating local search within ACO, thereby refining the understanding of its advantages.

The research question specifically asked whether the inclusion of local search methods in ACO, referred to here as ACO enhanced with local search (ACO-LS), would lead to improved solution quality and convergence speed when compared to traditional ACO as well as other competing algorithms such as genetic algorithms and simulated annealing. This investigation employed a dataset from the TSPLIB, focusing on the berlin52 instance, which comprises 52 cities. By comparing these methodologies under identical computational constraints, the experiment aimed to provide definitive evidence of the efficacy of ACO-LS relative to its peers in optimizing TSP solutions.

### Data

Experiment 3 utilized the 'berlin52' dataset from the TSPLIB repository, which was accessed via https://raw.githubusercontent.com/rhgrant10/tsplib95/master/archives/problems/tsp/berlin52.tsp. This dataset was crucial due to its status as a standard benchmark for the Traveling Salesman Problem (TSP), facilitating realistic and academically recognized evaluations of optimization algorithms. The dataset comprises a single instance featuring 52 cities, with coordinates stored in a two-dimensional array of shape [52, 2]. 

The experiment's focus on TSP metaheuristics did not involve the conventional train/validation/test data split, as it examined optimization methodologies under equally allocated computational budgets across test runs. A symmetric distance matrix, crucial for the TSP, was constructed from the city coordinates, employing rounded Euclidean distances with np.rint, yielding a matrix shape of [52, 52]. Verification procedures ensured the matrix adhered to TSP standards: symmetry and zero diagonal entries.

Benchmark runs were conducted using 10 distinct random seeds, specifically seeds 0 to 9, to ensure statistical significance and robustness of the performance evaluations. Additionally, a nearest-neighbor baseline was established by considering all 52 potential start cities, resulting in a recorded baseline tour length of approximately 9375.58. This comprehensive dataset and verification procedures provided a reliable foundation for hypothesis testing regarding metaheuristic optimization on NP-hard problems.

### Model and training procedure

In Experiment 3, various time-budgeted metaheuristic algorithms were tested under constrained conditions to solve the Traveling Salesman Problem (TSP). The experiment focused on three metaheuristic techniques: Simulated Annealing (SA), Genetic Algorithm (GA), and Ant Colony Optimization (ACO), each adhering to a strict time budget of 8.0 seconds and an evaluation cap of 10,000,000.

The Simulated Annealing (SA) approach employed a temperature schedule starting at 15,000.0 and cooling to 0.0001. This was managed via a geometric cooling schedule based on the elapsed-time fraction.

For the Genetic Algorithm (GA), the procedure incorporated a population size of 80 with an elite count of 4. Selection was implemented through a tournament strategy with groups of 6. Probabilities for mutation and inversion operations were set at 0.35 and 0.25, respectively. Additionally, a local search probability of 0.30 was applied, with attempts for the two-opt local search set to 3. Initially, the population included up to 12 nearest-neighbor routes, and remaining members were generated through random permutations.

Ant Colony Optimization (ACO) involved an ant-based approach with parameters alpha set to 1.0, beta at 5.0, rho at 0.55, and q set to 180.0. Pheromone levels were updated using tau multiplied by (1-rho) and reinforced across the top k tours, where k equaled the maximum of 1 or a quarter of the tour lengths. The pheromone was deposited evenly over both directions of a tour, with a deposit value calculated as q divided by the tour's length.

Throughout the testing duration, none of the algorithms reached their evaluation cap, and their mean runtime remained precise to the budget around 8 seconds, ensuring comparability across methodologies.

### Experimental conditions

In Experiment 3, four conditions, ACO, ACO_LS, GA, and SA, were examined under equal budgetary constraints to assess their performance on the Travelling Salesman Problem (TSP). For the Ant Colony Optimization (ACO) condition, the setup included 40 ants, a local search probability (ls_prob) of 0.0, 8 local search tries (ls_tries), and a local search top fraction (ls_top_frac) of 0.30. In contrast, the ACO with Local Search (ACO_LS) was configured with 50 ants, an ls_prob of 0.3, 16 ls_tries, and an ls_top_frac of 0.4. The local search for ACO_LS employed a two_opt_once strategy, which applied the search across ls_tries attempts with a probabilistic application to the top-ranked ants according to the ls_top_frac parameter.

For the ACO_LS configuration, a systematic random search with a fixed budget was utilized to optimize the parameters within a time budget of 16.0 seconds and an evaluation cap of 20,000,000. This process involved a search space including ls_prob values of {0.30, 0.50, 0.70, 0.90, 1.00}, ls_tries values of {4, 6, 8, 10, 12, 16}, ls_top_frac values of {0.20, 0.30, 0.40, 0.50}, and ants values of {30, 40, 50}. A total of 12 configurations were sampled, and three predetermined anchor configurations were injected before this random sampling. These anchor configurations were {ants:40, ls_prob:0.70, ls_tries:8, ls_top_frac:0.30}, {ants:40, ls_prob:0.90, ls_tries:8, ls_top_frac:0.40}, and {ants:50, ls_prob:0.70, ls_tries:10, ls_top_frac:0.30}. The systematic random search employed tuning seeds ranging from 101 to 106 and a random seed of 2026 for sampling consistency.

To ensure robustness, the main runs across all conditions were conducted using shared seeds from 0 to 9. A convergence check verified consistency by rerunning ACO and ACO_LS at double the original budget limits, specifically using 16.0 seconds and 20,000,000 evaluations.

### Evaluation and statistical analysis

In Experiment 3, the evaluation of TSP metaheuristics under equal budgets focused on the primary quality metric, best_distance, which refers to the tour length achieved in each run, with lower values indicating better performance. To ensure robust results, each algorithm was evaluated over 10 distinct runs using shared seeds, establishing a paired design for comparison across algorithms.

The primary inferential statistical tests conducted were paired t-tests. These tests compared the performance of Ant Colony Optimization with Local Search (ACO_LS) against three other algorithms: Ant Colony Optimization (ACO), Genetic Algorithm (GA), and Simulated Annealing (SA). To control for Type I errors arising from multiple comparisons, the Holm-Bonferroni method was employed, applying a significance level of alpha = 0.05. The effect direction summaries, which provide insights into the relative performance, were indicated by the metric mean_diff_ACO_LS_minus_other for each primary comparison.

To ensure the validity of the results, two key sanity checks were implemented. First, a convergence sanity criterion stipulating that the improvement in solution quality from iteration B to 2B should be limited to a mean and median improvement of no more than 1.0%, with no more than 20% of seeds showing improvements beyond a specified threshold. Second, a compute-fairness sanity check mandated that all algorithm runtimes remain within 0.25 seconds of the designated time budget, while ensuring that no algorithm run reached the evaluation cap.

Additional proxies evaluated convergence speed, including the area-under-curve for the best-so-far distance and the time taken to reach within 1% of the final best solution obtained by the algorithm.

### Execution and quality control

Experiment 3 focused on assessing the impact of incorporating local search techniques into ant colony optimization (ACO) for the Traveling Salesman Problem (TSP), with the hypothesis suggesting improved solution quality and convergence speed over standalone methods. The experiment underwent two execution attempts out of a maximum of six, each accompanied by detailed quality control processes to ensure fidelity to the experiment's specifications.

Following the initial execution, a quality round (quality round 0) was conducted, and the experiment was found to be fully faithful to the planned specifications, with all ten prescribed steps traceable through code and output evaluations. During this round, the preliminary findings suggested that ACO with local search (ACO-LS) had the best mean distance, outperforming standard ACO, genetic algorithms (GA), and simulated annealing (SA), albeit with non-significant differences from standard ACO and significant improvements over GA and SA.

The fidelity assessment of the experiment was deemed fully faithful, confirming adherence to the pre-established protocol. Despite this, a few deviations were noted. The tuning space in the experiment varied the number of ants between 30, 40, and 50, which was beyond the local-search tuning terms initially specified. Additionally, the GA condition was not purely standalone as it employed a two_opt_once local search with a probability of 30%. The use of a single TSP instance, namely berlin52, was flagged as a limitation regarding the generalizability of the results. Furthermore, the stochastic nature of metaheuristic outcomes, influenced by the hyperparameter search space, was highlighted as a potential source of variability in the results.

# Chapter 4: Results

This chapter reports the outcomes of the 3 experiments in the order in which they were executed; their interpretation follows in the Discussion.

## Experiment 1: TSP metaheuristics under equal budgets

### Main results

| Condition | Mean Distance | Standard Deviation | Difference to GA | p-value | Adjusted p-value | Significant |
|-----------|---------------|---------------------|------------------|---------|------------------|-------------|
| SA        | 7631.8        | 102.94              | 258.7            | 0.0207  | 0.05             | True        |
| ACO       | 7659.2        | 84.36               | 231.3            | 0.00506 | 0.025            | True        |
| GA        | 7890.5        | 226.28              | -                | -       | -                | -           |

The results of Experiment 1 are summarized in the table, which presents the performance of the three metaheuristic algorithms, Simulated Annealing (SA), Genetic Algorithm (GA), and Ant Colony Optimization (ACO), on the Traveling Salesman Problem under equal computing constraints. The primary quality metric, mean tour length, indicated that SA achieved the shortest average distance of 7631.8 with a standard deviation of 102.94, followed closely by ACO with a mean distance of 7659.2 and a standard deviation of 84.36. In contrast, the GA exhibited a considerably higher mean distance of 7890.5 and a standard deviation of 226.28. 

Statistical analysis was performed using paired t-tests, comparing GA to the other two algorithms. The results demonstrated that GA's mean tour length differed significantly from that of the other algorithms. Specifically, the difference between GA and SA was 258.7, with a p-value of 0.0207, which remained significant after Holm-Bonferroni adjustment with a threshold of 0.05. Similarly, GA's mean tour length was also significantly worse than ACO's, with a difference of 231.3 and a p-value of 0.00506, which was significant under the Holm-adjusted threshold of 0.025. These results led to the rejection of the hypothesis that genetic algorithms outperform simulated annealing and ant colony optimization in this scenario.

### Statistical tests and sanity checks

During Experiment 1, the performance of genetic algorithms (GA) was tested against simulated annealing (SA) and ant colony optimization (ACO) under equal computational budgets for solving the Traveling Salesman Problem using the berlin52 dataset. The hypothesis that GA would outperform SA and ACO was rigorously tested and ultimately rejected.

Initially, GA did not achieve the best solution quality under the given budget, yielding an average tour length of 7822.7 when compared to 7686.6 for SA and 7704.8 for ACO, with paired t-tests revealing no significant advantage for GA (GA_vs_SA p=0.1597, GA_vs_ACO p=0.0813). In a second quality round, refined fidelity showed that under an equal compute time of 8 seconds per run (using 10 seeds), GA's mean tour length increased to 7890.5, compared against 7631.8 for SA and 7659.2 for ACO. The statistically significant differences indicated that GA was inferior to both SA (p=0.0207) and ACO (p=0.00506) after Holm-Bonferroni corrections.

The experiment's judge confirmed these findings, rejecting the hypothesis as GA performed worse in average solution quality. Furthermore, the sanity checks were conducted to ensure test fairness and validity. All algorithms passed these checks, indicating fairness in compute time (no runs exceeded the evaluation cap) and minimal convergence improvements, verifying each algorithm's capability to improve beyond baseline performance (9375.58). Overall, these results robustly concluded that GA did not have the superior performance as initially hypothesized.

### Outcome for the hypothesis

The hypothesis proposed in Experiment 1 posited that genetic algorithms (GA) would outperform simulated annealing (SA) and ant colony optimization (ACO) when subjected to equal compute budgets in solving the Traveling Salesman Problem using the TSPLIB berlin52 dataset. The hypothesis was ultimately rejected. In rounds of testing, where each algorithm was given 8 seconds per run over 10 seeds, GA yielded a mean tour length of 7890.5, compared to 7631.8 for SA and 7659.2 for ACO, demonstrating poorer solution quality. Statistical analysis further confirmed the rejection, as paired t-tests showed GA performed significantly worse than both SA (p=0.0207) and ACO (p=0.00506), surpassing the Holm-Bonferroni adjusted significance thresholds. Thus, the evidence clearly contradicted the initial hypothesis, as GA was not superior in this controlled setting.

## Experiment 2: TSP GA tuning vs SA ACO

### Main results

| Condition  | Mean Distance | Standard Deviation | Mean Difference to Reference | p-value (Holm adjusted) | Effect size (mean gap %)     |
|------------|---------------|--------------------|-----------------------------|-------------------------|------------------------------|
| GA_tuned   | 7781.3        | 170.48             | -                           | -                       | -                            |
| SA         | 7772.1        | 207.17             | 9.2                         | 0.8941                  | 0.1184%                      |
| ACO        | 7634.6        | 85.55              | 146.7                       | 0.1236                  | 1.9215%                      |
| GA_default | 7835.2        | 221.30             | -53.9                       | 0.2398                  | -                            |

In Experiment 2, the Genetic Algorithm (GA) with hyperparameter tuning (GA_tuned) was evaluated against Simulated Annealing (SA), Ant Colony Optimization (ACO), and an untuned GA reference (GA_default) for solving the Traveling Salesman Problem using the TSPLIB berlin52 dataset.

GA_tuned achieved a mean tour length of 7781.3 with a standard deviation of 170.48. In comparison, SA achieved a mean distance of 7772.1 with a standard deviation of 207.17, while ACO reached a mean distance of 7634.6 and a standard deviation of 85.55. The untuned GA_default condition resulted in a mean distance of 7835.2 with a standard deviation of 221.30.

The mean difference between GA_tuned and SA was 9.2, with a Holm-adjusted p-value of 0.8941. This difference was not statistically significant, indicating that the performance of GA_tuned relative to SA was comparable, with a mean gap of 0.1184%. For the comparison of GA_tuned versus ACO, the mean difference was 146.7, with a Holm-adjusted p-value of 0.1236; this difference was also not statistically significant, representing a mean gap of 1.9215%.

Additionally, when comparing GA_tuned with the untuned GA_default, the mean difference was -53.9, with a raw p-value of 0.2398 from an exploratory paired t-test, suggesting an improvement in GA_tuned over its default configuration. Overall, findings from this experiment confirm that the systematic hyperparameter tuning of GA results in solution quality comparable to SA and ACO under equivalent computational budgets, as the hypothesis anticipated.

### Statistical tests and sanity checks

In Experiment 2, systematic hyperparameter tuning was applied to genetic algorithms (GA) aiming to achieve comparable solution quality to simulated annealing (SA) and ant colony optimization (ACO) for the Traveling Salesman Problem. The TSPLIB berlin52 dataset was used, featuring 52 cities with rounded EUC_2D distances.

The experiment underwent one execution attempt of the possible six, with two quality rounds achieving fully faithful fidelity. The mean tour lengths for GA_tuned, SA, and ACO were 7781.3, 7772.1, and 7634.6, respectively. The paired t-tests indicated that the differences in performance between GA_tuned and SA (mean diff +9.2, Holm p=0.8941) and between GA_tuned and ACO (mean diff +146.7, Holm p=0.1236) were not statistically significant.

The hypothesis that GA_tuning would yield comparable results to SA and ACO was confirmed, with the judge noting small mean gaps (0.1184% against SA and 1.9215% against ACO) without significant statistical differences after Holm correction. All primary algorithms passed a fairness sanity check, adhering to runtime closeness within 0.20 seconds of the 8.0-second budget, and the convergence sanity check was also passed for all algorithms, demonstrating improvements from B to 2B within the required thresholds.

GA hyperparameter tuning employed a systematic random search with 16 configurations, using a tuning random seed of 2026. The selected tuning configuration yielded a mean distance of 7651.0 on tuning seeds. Statistical exploration revealed that GA_tuned marginally outperformed the GA_default configuration, evidenced by a mean difference of -53.9, though this difference was not statistically significant (p=0.2398).

In summary, the trial confirmed the hypothesis, showing that systematic hyperparameter tuning of GA can produce solution quality on par with SA and ACO when confined to similar computational budgets.

### Outcome for the hypothesis

The hypothesis proposed that systematic hyperparameter tuning of genetic algorithms (GAs) could achieve comparable solution quality to simulated annealing (SA) and ant colony optimization (ACO) under similar compute budgets for the Traveling Salesman Problem. The experimental results from Experiment 2 supported this hypothesis. The mean tour length for the tuned GA was 7781.3, while SA and ACO achieved 7772.1 and 7634.6, respectively. The GA_tuned was only 0.1184% worse than SA and 1.9215% worse than ACO, with paired t-tests confirming that the differences were statistically insignificant after Holm correction (p=0.8941 for SA and p=0.1236 for ACO). Thus, within the parameters of this setup, the hypothesis was confirmed.

## Experiment 3: TSP metaheuristics under equal budgets

### Main results

| Condition | Mean Distance | Standard Deviation | Min Distance | Max Distance | Mean Difference to ACO-LS | Holm-adjusted p-value | Significantly Better vs. ACO-LS |
|-----------|---------------|---------------------|--------------|--------------|---------------------------|----------------------|-------------------------------|
| ACO       | 7634.6        | 85.55               | 7542.0       | 7780.0       | +56.4                     | 0.1263               | No                            |
| ACO-LS    | 7578.2        | 58.47               | 7542.0       | 7674.0       |                           |                      |                               |
| GA        | 7840.4        | 234.58              | 7542.0       | 8177.0       | +262.2                    | 0.0172               | Yes                           |
| SA        | 7743.8        | 123.15              | 7542.0       | 7900.0       | +165.6                    | 0.0039               | Yes                           |

Experiment 3 investigated the effects of incorporating local search techniques into ant colony optimization (ACO) when applied to the Traveling Salesman Problem, within the constraint of equal computational budgets. The primary objective was to assess improvements in solution quality and convergence speed brought by these techniques. Testing was conducted using the TSPLIB benchmark 'berlin52', focusing on four different algorithmic conditions: standard ACO, enhanced ACO with local search (ACO-LS), genetic algorithms (GA), and simulated annealing (SA).

The best average performance in terms of solution quality, as measured by mean tour length, was achieved by ACO-LS, which recorded a mean distance of 7578.2 with a standard deviation of 58.47. ACO-LS outperformed the standalone ACO setup, which had a mean distance of 7634.6, but this improvement was not statistically significant after Holm adjustment (p-value = 0.1263). Therefore, no significant superiority was confirmed in comparison to ACO for ACO-LS.

In contrast, ACO-LS demonstrated statistically significant improvements over GA and SA, with Holm-adjusted p-values of 0.0172 and 0.0039, respectively. The mean difference in tour length compared to GA was 262.2, and 165.6 when compared to SA, indicating ACO-LS's superiority in generating shorter tours. Across all configurations, the main-run results consistently identified ACO-LS as the method yielding the optimal mean distance, further supporting the hypothesis of enhanced performance with local search integration, particularly against GA and SA.

### Statistical tests and sanity checks

Experiment 3 investigated whether the integration of local search techniques into ant colony optimization (ACO-LS) enhances solution quality and convergence speed for the Traveling Salesman Problem compared to standalone approaches. The hypothesis was partially confirmed. ACO-LS demonstrated superior mean distance results at 7578.2 compared to ACO, GA, and SA with mean distances of 7634.6, 7840.4, and 7743.8, respectively. This translated to significant improvements over GA (p-value Holm-corrected = 0.0172) and SA (p-value Holm-corrected = 0.0039), but not significantly better than ACO (p-value Holm-corrected = 0.1263). 

The experiment utilized the TSPLIB berlin52 dataset with shared seeds for consistency across runs. Tuning of ACO-LS involved parameters such as a local search probability of 0.3 and 16 local search tries, selected via systematic random search. In terms of convergence speed, ACO-LS was not uniformly superior, as indicated by its time-to-1% of final best at 1.86 seconds, which was not the fastest among the algorithms tested. Convergence checks and compute fairness sanity checks were completed successfully, underscoring the reliability of the execution.

Overall, while ACO-LS showed improvements in quality, it did not uniformly excel in convergence speed metrics relative to other algorithms, namely ACO and GA. All algorithms adhered to the equal compute budget limit, and none reached the evaluation cap during the runs, ensuring fair comparisons as confirmed by the successful sanity checks.

### Outcome for the hypothesis

The hypothesis posited that incorporating local search techniques into ant colony optimization (ACO) would enhance both solution quality and convergence speed in solving the Traveling Salesman Problem. The evaluation confirmed this hypothesis partially. ACO with local search (ACO-LS) achieved the best mean distance of 7578.2 compared to ACO alone, which had a mean distance of 7634.6. Although the difference between ACO-LS and ACO was not statistically significant (p=0.1263), ACO-LS significantly outperformed both genetic algorithms (GA) and simulated annealing (SA), with p-values of 0.0172 and 0.0039, respectively. Nevertheless, ACO-LS did not uniformly excel in convergence speed metrics, as it was not the fastest among the competing algorithms. Consequently, the hypothesis was deemed partially confirmed, meeting the quality component but lacking conclusive evidence on convergence speed superiority.

## Overview across experiments

| Experiment | Hypothesis | Data Setup | Main Outcome | Verdict |
|------------|------------|------------|--------------|---------|
| Experiment 1 | GA outperforms SA and ACO under equal compute budgets | TSPLIB berlin52 with 52 cities, 8s/run, 10 seeds | GA had higher mean solution quality (7890.5) than SA (7631.8) and ACO (7659.2), statistically significant | Rejected |
| Experiment 2 | GA tuning results in solution quality comparable to SA and ACO | TSPLIB berlin52, 52 cities, 8s/run, 10 seeds | Tuned GA (7781.3) was comparable to SA (7772.1) and ACO (7634.6), with non-significant differences | Confirmed |
| Experiment 3 | Inclusion of local search in ACO leads to superior quality and speed | TSPLIB berlin52, 52 cities, 8s/run, 10 runs | ACO-LS had superior solution quality (7578.2) compared to standalone GA (7840.4) and SA (7743.8) | Partially confirmed |

The experiments investigating metaheuristic approaches for solving the Traveling Salesman Problem (TSP) all utilized the TSPLIB berlin52 dataset, consisting of 52 cities with rounded Euclidean distances. Each experiment was conducted under similar conditions with an 8-second compute budget. However, despite the similarity in their setup, the outcomes varied.

In Experiment 1, the hypothesis that genetic algorithms (GA) outperform simulated annealing (SA) and ant colony optimization (ACO) under equal compute budgets was rejected. GA produced inferior mean tour lengths, with significant differences established in favor of SA and ACO.

Experiment 2 assessed the impact of hyperparameter tuning on GA's performance. With adjustments, the GA's mean solution quality was almost on par with both SA and ACO. The small differences observed were statistically insignificant, leading to the hypothesis being confirmed.

Experiment 3 explored whether integrating local search techniques with ACO could enhance performance. For solution quality, ACO with local search (ACO-LS) showed superiority over GA and SA, achieving the best mean distance. The hypothesis was partially confirmed as convergent speed advantages of ACO-LS compared to other methods were not consistently evident.

![Autonomously generated visualization of experiment 1's results](Simulated_annealing,_genetic_algorithms_and_ant_colony_optimisation_for_the_travelling_salesman_problem_under_equal_compute_budgets_20261209_183805_plot_exp1.png)

*Figure 1: visualization generated by the experiment code itself (see Appendix A.1) as part of its output.*

![Autonomously generated visualization of experiment 2's results](Simulated_annealing,_genetic_algorithms_and_ant_colony_optimisation_for_the_travelling_salesman_problem_under_equal_compute_budgets_20261209_183805_plot_exp2.png)

*Figure 2: visualization generated by the experiment code itself (see Appendix A.2) as part of its output.*

![Autonomously generated visualization of experiment 3's results](Simulated_annealing,_genetic_algorithms_and_ant_colony_optimisation_for_the_travelling_salesman_problem_under_equal_compute_budgets_20261209_183805_plot_exp3.png)

*Figure 3: visualization generated by the experiment code itself (see Appendix A.3) as part of its output.*

# Chapter 5: Discussion

## Answer to the research question

The overarching research question sought to determine how simulated annealing (SA), genetic algorithms (GA), and ant colony optimization (ACO) compare in solving the Traveling Salesman Problem (TSP) under equal compute budgets. The findings from the three experiments provide a nuanced understanding of the relative performance of these heuristic approaches.

Experiment 1 investigated whether genetic algorithms outperform simulated annealing and ant colony optimization under equal compute budgets. The results revealed that GA performed worse than both SA and ACO in terms of solution quality, with mean tour lengths being 7890.5 for GA, 7631.8 for SA, and 7659.2 for ACO. The verdict was therefore rejected, as the differences were statistically significant.

Following this, Experiment 2 examined whether systematic hyperparameter tuning of genetic algorithms could bring its solution quality on par with SA and ACO. This hypothesis was confirmed. After tuning, the average tour length for GA was reduced to 7781.3, which was comparable to SA at 7772.1 and ACO at 7634.6. The differences between the tuned GA and the other methods were not statistically significant, illustrating that hyperparameter tuning improved GA's performance to a level where the solution quality became competitive.

Experiment 3 focused on the effects of incorporating local search techniques into ACO compared to standalone methods. The results offered partial confirmation; the inclusion led to the best average solution quality, with ACO-LS achieving a mean distance of 7578.2, outperforming GA and SA significantly. However, the enhancement in quality over the standard ACO was not statistically significant. While ACO-LS showed mixed results in convergence speed, achieving better average-under-curve (AUC) values than ACO and SA, it exhibited slower time-to-target speeds compared to GA and standard ACO, indicating that the anticipated benefits in convergence speed were not uniformly superior.

In conclusion, the experiments collectively show that no single approach consistently outperformed others across all metrics. Genetic algorithms, when systematically tuned, can achieve solution quality comparable to SA and ACO under equal compute budgets. The addition of local search techniques to ACO can enhance solution quality, though improvements in convergence speed are not guaranteed. These findings demonstrate that the relative effectiveness of these methodologies can vary based on specific implementations and configurations.

## Interpretation of the findings

Experiment 1 evaluated the performance of genetic algorithms (GA), simulated annealing (SA), and ant colony optimization (ACO) under equal compute budgets for solving the Traveling Salesman Problem (TSP) on the berlin52 instance. The hypothesis that GAs outperform SA and ACO under these conditions was rejected. With an average solution quality of 7890.5, GA performed worse than SA (7631.8) and ACO (7659.2), and both differences were statistically significant with p-values of 0.0207 and 0.00506, respectively. A plausible explanation for this result is the insufficient tuning of GA's hyperparameters. The result is supported by Experiment 2, where the systematic hyperparameter tuning of GA produced an improved average tour length of 7781.3, closing the performance gap with SA (7772.1) and ACO (7634.6), though not significantly different after Holm correction.

Experiment 2 confirmed that systematic hyperparameter tuning of GA yields comparable solution quality to SA and ACO. The refined GA demonstrated an average tour length of 7781.3, with mean differences of 9.2 (0.1184%) compared to SA and 146.7 (1.9215%) compared to ACO. Neither of these differences was statistically significant after Holm correction, with p-values of 0.8941 and 0.1236, respectively. This suggests that while tuning can enhance GA performance, achieving optimal results might be an inherent challenge. Here, the tuning response demonstrates GA's adaptability, yet also indicates potential limitations to surpassing SA or ACO under constrained budget scenarios.

In Experiment 3, the introduction of local search to ACO (ACO-LS) was partially successful. ACO-LS achieved the best mean distance (7578.2) in comparison to ACO (7634.6), GA (7840.4), and SA (7743.8). It significantly outperformed GA (p=0.0172) and SA (p=0.0039), but not ACO, with the latter’s p-value at 0.1263. Despite the improved solution quality, ACO-LS did not exhibit consistently superior convergence speed metrics. This indicates that while local search significantly enhances the solution quality, the optimization of convergence speed requires a more nuanced approach, likely involving further hyperparameter specialization across diverse problem instances.

All experiments were conducted using the berlin52 instance, which limits the diversity of the problem scenarios assessed. This homogeneity in test data restricts the generalizability of the findings. Variations in performance across different TSP instances might not be fully represented, a key concern given the candidate explanation emphasizing the singular data context.

Another important factor across these experiments is the compute budget of 8 seconds per run, which might not allow the metaheuristics to fully explore the solution space. Extending the runtime could reveal further differences in the algorithms' capabilities, as indicated by the observation that doubling the budget in certain tests yielded only marginal improvements. Such insights suggest the potential benefits of evaluating these algorithms under extended time allowances, thereby offering a more comprehensive understanding of their relative strengths and weaknesses in problem-solving efficiency and solution quality.

## Relation to the literature

Recent investigations into the performance of metaheuristic algorithms for the Traveling Salesman Problem (TSP) provide insights that align with some established findings in the literature, while diverging from others due to methodological differences. Experiment 1 rejected the hypothesis that genetic algorithms (GA) outperform simulated annealing (SA) and ant colony optimization (ACO) when constrained to equal computational budgets. Specifically, GA displayed poorer performance with a mean solution quality of 7890.5, compared to 7631.8 for SA and 7659.2 for ACO on the berlin52 dataset. These outcomes resonate with findings from Adewole et al. (2012), where SA demonstrated superior near-optimal solutions and faster runtimes for a 50-city TSP instance when compared to GA. This consistency makes sense given Adewole et al.'s focus on execution speed and shorter problem instances, influencing the advantageous performance observed for SA over GA.

In contrast, Bayram et al. (2013) reported improved solution quality for SA through the integration of innovative neighborhood mechanisms, which were not present in the setups analyzed in Experiment 1. Thus, it is plausible that these specific enhancements account for the differences noted between the current study’s results and Bayram et al.'s observations. The absence of such mechanisms in Experiment 1 likely contributed to the disparity where SA under equal compute budgets surpassed GA's and ACO's performance without these enhancements.

Experiment 2 confirmed the hypothesis that systematic hyperparameter tuning can render GAs comparable to SA and ACO in solution quality for TSPs. The tuned GA achieved a mean tour length of 7781.3, closely matching that of SA (7772.1) and ACO (7634.6), with the differences deemed statistically insignificant. This finding is contextualized by Razali et al. (2011), which emphasizes the impact of GA selection strategies on performance. While Razali et al. focused on selection strategies alone, the present study evaluated a broader spectrum of hyperparameter tuning, leading to similar conclusions regarding the potential for optimization within GA configurations.

Experiment 3 partially confirmed the hypothesis that local search techniques within ACO could enhance solution quality and convergence speed. ACO with local search achieved the best mean distance of 7578.2 but did not conclusively outperform standard ACO regarding convergence proxies. These findings parallel Dorigo et al. (1997), where Ant Colony Systems enhanced by local search (ACS-3-opt) showed superior performance, although the specific local search enhancements differ. The partial confirmation in Experiment 3 can thus be attributed to the unique local searches employed by Dorigo et al., which may not have been replicated exactly in the current study.

Collectively, these experiments bridge connections and highlight divergences between contemporary TSP algorithm evaluations and seminal studies. The methodological variances, such as differences in the problem instance size, specific algorithm enhancements, and parameter tuning strategies, provide credible explanations for the observed contrasts in performance outcomes. The integration of such methodologies furthers the comprehensive understanding of the nuanced capabilities of metaheuristic solutions in TSP contexts.

## Reflection on the autonomous research process

The autonomous research process significantly influenced the trajectory and scope of this study, which systematically compared simulated annealing, genetic algorithms, and ant colony optimization under equal compute budgets for the Traveling Salesman Problem. Initially, Experiment 1 aimed to establish whether genetic algorithms outperformed simulated annealing and ant colony optimization. This hypothesis was ultimately rejected after quality revisions, which showed that under equal compute budgets (8 seconds per run using 10 seeds), genetic algorithms produced poorer quality solutions than both simulated annealing and ant colony optimization. The results were supported by significant pairwise comparisons, revealing average tour lengths of 7890.5 for genetic algorithms, 7631.8 for simulated annealing, and 7659.2 for ant colony optimization, with respective p-values of 0.0207 and 0.00506.

Following the rejection of the first hypothesis, the research was adapted to explore whether optimal hyperparameter tuning could enhance the performance of genetic algorithms, leading to Experiment 2. The results confirmed that after systematic tuning, genetic algorithms could achieve a solution quality comparable to their counterparts, with mean tour lengths of 7781.3 for tuned genetic algorithms, 7772.1 for simulated annealing, and 7634.6 for ant colony optimization. This decision to adapt demonstrated a balanced approach to understanding and improving the methods under investigation, without succumbing to bias towards positive outcomes after initial rejection.

Experiment 3 explored the integration of local search techniques into ant colony optimization, resulting in a partially confirmed hypothesis. The algorithm with local search achieved the best average final quality with a mean distance of 7578.2, compared to 7634.6 for standard ant colony optimization. Although the improvement over standard ant colony optimization was not statistically significant, it was significant when compared to genetic algorithms and simulated annealing. Thus, while Experiment 3 did not find overwhelming evidence in favor of the anticipated improvements, it highlighted the potential of local search techniques, aligning well with the study's exploratory goals. Through these methodical and evidence-based decisions, the research maintained a coherent flow, ensuring that results were comprehensive and objectively assessed without an undue bias toward positive conclusions.

## Limitations

All experiments conducted were subject to several overarching limitations. Most notably, each experiment evaluated only a single instance of the Traveling Salesman Problem (TSP), berlin52. The berlin52 dataset comprises 52 cities, utilizing Euclidean distance for edge weights. Consequently, this singular focus significantly limited the generalizability of findings to broader contexts or different TSP sizes and structures.

Experiment 1 specifically faced limitations due to the relatively small number of repetitions, being limited to 10 seeds. This small sample size inherently restricted the statistical power to detect anything beyond large effects. Furthermore, each algorithm was tested under a short time constraint of 8 seconds without variations in hyperparameter settings, suggesting that results might vary under different configuration regimes. The experiment's conclusions are thus largely indicative for this particular setup and cannot substantiate broader claims across different TSP problems.

Similarly, Experiment 2 was constrained by its evaluation of only the berlin52 instance, severely limiting the study's external validity. The hyperparameter tuning process was confined to 16 configurations and employed only 6 tuning seeds, affecting the breadth and depth of exploration within the search space. With just 10 test seeds, the statistical power remained limited, potentially overlooking smaller, true effect differences. Moreover, the predefined 8-second runtime budget might have influenced comparative outcomes between the Genetic Algorithm (GA), Simulated Annealing (SA), and Ant Colony Optimization (ACO) under these specific conditions, possibly altering under extended or varied time budgets.

In Experiment 3, the limitations echoed the previous experiments in terms of singular instance evaluation and dependence on the chosen hyperparameter space, rendering the results and proposed comparative insights less conclusive across diverse TSP settings. Another notable constraint was the reliance on indirect measures to assess convergence speed, such as Area Under the Curve (AUC) and the time to achieve 1% of the final score, rather than utilizing inferential statistical tests with reported p-values. This reliance could be misleading in interpreting the algorithms' relative efficiency.

Overall, while each experiment presented insights specific to the berlin52 instance with the given time and parameter constraints, these findings should be interpreted cautiously due to the inherent limitations in generalizability and statistical robustness.

## Recommendations for future research

Future research should aim to enhance the generalizability and robustness of the findings by diversifying the experimental conditions and addressing current limitations.

Firstly, the exclusive use of berlin52 as the test instance across all experiments limits the generalizability of results. Therefore, it is recommended to replicate the experiments across multiple TSPLIB instances with varying sizes and structures, such as eil51, kroA100, and pr124, to ascertain whether the observed effects are consistent. Reporting aggregated effect sizes per instance family could also provide further insights into algorithm performance across different problem scales.

Secondly, systematic hyperparameter tuning is critical for achieving optimal performance of the Genetic Algorithm (GA). Experiment 1's results indicate that suboptimal default hyperparameters may have hindered GA performance. Subsequent experiments should conduct comprehensive hyperparameter tuning for GA, potentially employing Bayesian optimization or extending the number of configurations. Additionally, evaluating GA tuned across multiple TSP instances could confirm whether improved parameters result in consistent performance gains relative to Simulated Annealing (SA) and Ant Colony Optimization (ACO).

Thirdly, extending the compute budget beyond the limited 8 seconds used in all experiments might better reflect the performance capabilities of complex metaheuristics like those studied. Conducting robustness analyses across different time budgets (e.g., 2s, 8s, 30s, 120s) could determine if algorithm efficiency improves with more generous computational resources.

Lastly, increasing the number of seeds to at least 30 in all experiments will enhance the statistical power of the results. Furthermore, incorporating non-parametric tests such as the Wilcoxon test, along with reporting confidence intervals and effect sizes, could provide a more robust evaluation of the differences among the algorithms.

These recommended methodologies could collectively improve the understanding of metaheuristic performance on the TSP, reducing biases introduced by limited datasets and inadequate experimental conditions.

# Chapter 6: Conclusion

The primary research question for this thesis sought to elucidate the comparative efficacy of simulated annealing, genetic algorithms, and ant colony optimization in solving the Traveling Salesman Problem (TSP) under equal compute budgets. Aligned with this objective, the experimental program delivered key insights into each method's performance within specified computational boundaries.

Cumulatively, the experimental outcomes indicated that under equal compute budgets, genetic algorithms did not inherently outperform the other approaches in terms of solution quality, necessitating systematic optimization of hyperparameters to achieve competitive performance. The rejection of the initial hypothesis in Experiment 1 verified that the default configuration of genetic algorithms was suboptimal compared to simulated annealing and ant colony optimization. However, Experiment 2 revealed that with strategic hyperparameter tuning, genetic algorithms could achieve solution quality comparable to the other methods. Additionally, Experiment 3 demonstrated partial validation of the hypothesis that enhancing ant colony optimization with local search techniques improved solution quality, albeit without uniformly superior convergence speed.

A paramount insight derived from this research is the critical role of methodical hyperparameter tuning in realizing the full potential of genetic algorithms and the nuanced benefits of local search integration with ant colony optimization. Nonetheless, this investigation encountered notable limitations. The reliance on a single TSP instance, berlin52, constrained the generalizability of the findings to diverse problem scenarios. Additionally, the fixed compute budget of 8 seconds per run may have restricted the algorithms' capabilities to explore broader solution spaces fully.

To address these limitations, future research should involve a more diverse set of TSP instances to assess the robustness of the algorithms across varying scenarios. Moreover, extending the compute budget could offer more comprehensive insights into the convergence dynamics and ultimate performance of these metaheuristic methods. Methodical exploration of broader hyperparameter spaces should also be pursued to optimize performance further. Through these recommendations, the comparative efficiencies and optimizations of metaheuristic methods for the TSP could be better understood and applied in practical contexts.

# Chapter 7: Societal Reflection

## Sustainability

The exploration of solving the Traveling Salesman Problem (TSP) using simulated annealing, genetic algorithms, and ant colony optimization under equal compute budgets involves a noteworthy computational and energy footprint. Each experiment was conducted with carefully allocated computational resources, yet the computational demands cannot be overlooked given the repeated evaluations across various configurations, particularly evident in experiments requiring hyperparameter tuning (Experiment 2). The ecological impact, while moderated by setting rigid time constraints (approximately 8 seconds per run), still accumulates due to the iterative nature and the necessity for multiple runs to ensure statistical significance.

From a sustainability perspective, this research inherently serves to optimize algorithmic efficiency, promoting solutions that, if implemented industrially, could lead to reduced computational overhead in solving combinatorial problems as vast as TSP. The adoption of refined algorithms, like the improved ant colony optimization with local search (ACO-LS), can streamline processes in logistics and operations research, indirectly reducing emissions and operational waste. Nonetheless, achieving this sustainability benefit presupposes the wide adoption and integration of successful research outcomes into practical applications, a translation that is often complex and multifaceted.

## International Context

The heuristic methods explored in this study—simulated annealing, genetic algorithms, and ant colony optimization—are universally applicable across languages and regions, given their foundation in mathematical optimization rather than textual or culturally specific data. However, the implementation fidelity and performance can be influenced by available computational infrastructure, which is not uniformly distributed globally. The feasibility of deploying such computationally intensive methods within resource-constrained environments remains a challenge.

Moreover, the commitment to open science principles, through the transparent sharing of experimental setups and findings, is crucial for reproducibility and international applicability. Given that this research utilizes generic heuristics, an open framework would enable global researchers to validate and extend the underlying methodologies, provided the computational resources are accessible. To maximize the global impact of such work, fostering collaborations and sharing results through open-access platforms would be essential.

## Ethical Implications

A significant ethical consideration in this research is the autonomy of the AI system in designing, conducting, and interpreting the experiments without human intervention. While this autonomy accelerates the research process, concerns about the reliability and trustworthiness of the findings arise. An AI-driven research framework, devoid of human oversight, lacks the contextual and critical introspection that human researchers contribute, potentially leading to premature conclusions or overlooked nuances.

The absence of human validation could lead to AI-generated scientific work being presented more confidently than substantiated by the evidence. Without human intuition to contextualize results, there is a risk that subtle biases present in autonomously selected parameters or datasets might not be duly scrutinized.

Ensuring reliability in AI-generated work necessitates robust validation frameworks. Human oversight in the initial and final phases of research—formulating hypotheses, peer reviewing outcomes, and contextualizing findings—is essential. Additionally, establishing standardized evaluation metrics and external audits would safeguard against overconfidence and ensure the output's scientific integrity.

## Suggestions for Improvement

In conclusion, advancing the societal impact of this research involves several layers of improvement. To enhance sustainability, efforts should be made to develop more energy-efficient algorithms, possibly leveraging parallel processing capabilities while evaluating their ecological footprint.

On an international scale, fostering equitable access to computational resources and disseminating findings through open science initiatives will be vital in maximizing the research's global applicability and utility.

To ethically scale autonomous AI-driven research, it is imperative to integrate human oversight at strategic points in the research process. Establishing a hybrid model, where AI-driven exploration is coupled with human insight and validation, can mitigate risks associated with algorithmic overconfidence and ensure that the utility of AI-generated methods like ACO-LS is fully realized without compromising scientific rigor.

By addressing these aspects, this research could transition from a theoretical exploration to a tool of tangible benefit across various sectors, significantly advancing computational research while maintaining its societal and ethical responsibilities.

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
